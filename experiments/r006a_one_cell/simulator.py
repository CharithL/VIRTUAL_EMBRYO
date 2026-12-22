"""Deterministic WT lineage clocks and recursive 3-D nuclear trajectories."""
from collections import defaultdict
from dataclasses import dataclass
import numpy as np
from scipy.spatial.distance import pdist
from inputs import CASES, FOUR, WT, SCALE, check, hit, parent, require

HORIZON = 240
MODELS = ("atlas", "recursive", "local_clock", "persistence")
Q = (np.arange(19) + 1) / 20


def geometry(x):
    # Rotation- and translation-invariant. A singleton has no pair distances.
    if len(x) == 1:
        return np.zeros(len(Q))
    return np.quantile(pdist(x), Q, method="linear")


def unit(u):
    require(np.linalg.norm(u) > 1e-9, "Degenerate WT training frame")
    return u / np.linalg.norm(u)


def orient(training):
    """Uses the training movie's first recorded exact four only."""
    f4 = hit(training, 4)
    require(f4 is not None and set(training[f4]) == FOUR, "Missing WT four")
    loc = {n: np.array(v)*SCALE for n, v in training[f4].items()}
    x = unit(loc["ABa"]-loc["P2"])
    z = unit(np.cross(x, loc["ABp"]-loc["EMS"]))
    basis = np.column_stack([x, np.cross(z, x), z])
    origin = np.mean([loc[k] for k in sorted(loc)], axis=0)
    return [{n: (np.array(v)*SCALE-origin) @ basis for n, v in row.items()}
            for row in training], f4


def centre(values):
    return np.median(np.asarray(values), axis=0)


def rounded(values):
    return int(np.floor(centre(values)+0.5))


@dataclass
class Rule:
    absolute: int
    lifetime: int
    daughters: tuple
    path: np.ndarray
    drift: np.ndarray
    offsets: dict


def learn(blocks):
    """Time zero is the first P0 or the first observed four, depending on block."""
    paths, cuts, offsets = defaultdict(list), defaultdict(list), defaultdict(list)
    for frames in blocks:
        trace = defaultdict(list)
        births = {}
        for t, frame in enumerate(frames):
            for n, pos in frame.items():
                births.setdefault(n, t)
                trace[n].append(pos)
            if not t:
                continue
            old = frames[t-1]
            additions = defaultdict(list)
            for n in sorted(frame.keys() - old.keys()):
                additions[parent(n)].append(n)
            require(set(additions) == old.keys() - frame.keys(), "Non-binary training transition")
            for p, kids in additions.items():
                require(len(kids) == 2, "Expected two daughters")
                cuts[p].append((t, t-births[p], tuple(kids)))
                for n in kids:
                    offsets[p, n].append(frame[n] - old[p])
        for n, a in trace.items():
            paths[n].append(np.asarray(a))
    rules = {}
    for n, traces in sorted(paths.items()):
        ev = cuts[n]
        kids = ()
        absolute = life = HORIZON + 1
        if len(ev) >= 2:
            require(len({r[2] for r in ev}) == 1, "Ambiguous sister names")
            kids = ev[0][2]
            absolute = rounded([r[0] for r in ev])
            life = rounded([r[1] for r in ev])
        # Use all observed ages, including right-censored fragments.
        by_age = defaultdict(list)
        for a in traces:
            for i, xyz in enumerate(a):
                by_age[i].append([xyz, xyz-a[0]])
        curves = np.array([centre(by_age[i]) for i in range(len(by_age))])
        rules[n] = Rule(absolute, life, kids, curves[:, 0], curves[:, 1],
                        {k: centre(offsets[n, k]) for k in kids})
    return rules


def fit(training):
    before, after = [], []
    for name in sorted(training):
        movie = training[name]
        end = hit(movie, 350)
        require(end is not None, "Short WT fit movie")
        status = check(movie)
        require(not status["bad_transitions"] and not status["track_gaps"], "Incomplete WT lineage")
        frames, t = orient(movie[:end+1])
        if set(frames[0]) == {"P0"}:
            require(status["eligible"], "Invalid WT P0")
            before.append(frames[:t+1])
        after.append(frames[t:])
    require(len(before) >= 2, "Insufficient P0 training")
    return learn(before), learn(after)


def rollout(fitted, model, steps=HORIZON):
    """No target object, embryo identifier, genotype, or true event time accepted."""
    require(model in MODELS, "Unknown model")
    pre, post = fitted
    absolute = model == "atlas"
    drift = model == "recursive"
    live = {"P0": (0, np.zeros(3))}
    phase = pre
    t = 0
    for _ in range(steps+1):
        if phase is pre and set(live) == FOUR:
            phase, t = post, 0
            live = {n: (0, xyz) for n, (_, xyz) in live.items()}
        current = {}
        future = {}
        for n, (born, origin) in sorted(live.items()):
            r = phase[n]
            age = t-born
            j = min(age, len(r.path)-1)
            if model == "persistence":
                pos = np.zeros(3)
            elif drift:
                pos = origin + r.drift[j]
            else:
                pos = r.path[j]
            current[n] = pos
            due = (t+1 >= r.absolute) if absolute else (age+1 >= r.lifetime)
            if r.daughters and due and model != "persistence":
                for k in r.daughters:
                    require(k not in future and k in phase, "Unexpected branch")
                    future[k] = (t+1, pos+r.offsets[k])
            else:
                future[n] = (born, origin)
        require(len(current) <= 1000 and np.isfinite(list(current.values())).all(), "Invalid state")
        yield current
        live, t = future, t+1


def forecast(training):
    rules = fit(training)
    result = {}
    for model in MODELS:
        rows = []
        for fr in rollout(rules, model):
            # Canonical coordinates are private. Retain names to audit lineage coverage.
            xyz = np.stack(list(fr.values()))
            xyz = np.round(xyz - xyz.mean(axis=0), 8)
            rows.append([list(fr), xyz.tolist()])
        result[model] = rows
    return result


def split(wt):
    expected = {f"WT-EMB{i:02}" for i in range(1, 29)}
    require(set(wt) == expected, "Wrong training pool")
    return {target: sorted(expected-{target}) for target in CASES[WT]} | {"transfer": sorted(expected)}


def predict(wt):
    ids = split(wt)
    return {k: {"training": train, "models": forecast({n: wt[n] for n in train})}
            for k, train in ids.items()}
