"""Fold assignment, prefix histories, timing ablation and deterministic pairing."""
from collections import defaultdict
from functools import lru_cache
import numpy as np
from atlas import Atlas, infer, named_pose, template_for
from models import Network, features, targets
from movies import XYZ, parent, prefix_frames
from sources import require

ARMS = ('M6_5', 'M7_5', 'M6_9', 'M7_9')


def folds(split):
    keys = split['fit']
    require(len(set(keys)) == len(keys) == 84 and not set(keys) & set(split['evaluation']),
            'Expected the original disjoint fit roster')
    for j in range(3):
        yield keys[:28*j]+keys[28*(j+1):], keys[28*j:28*(j+1)]


def pairing(records, limit):
    """Pair on count and pace only. A minimum-cost 1D matching can use adjacent pairs."""
    groups = defaultdict(list)
    for key, (count, pace) in records.items():
        groups[count].append((pace, key))
    answer = []
    for count in sorted(groups):
        seq = sorted(groups[count])

        @lru_cache(None)
        def best(i):
            if i+1 >= len(seq):
                return 0, 0., ()
            res = best(i+1)
            gap = seq[i+1][0] - seq[i][0]
            if gap <= limit:
                n, cost, pairs = best(i+2)
                pair = (seq[i][1], seq[i+1][1])
                res = min(res, (n-1, cost+gap, (pair,)+pairs))
            return res

        answer.extend(best(0)[2])
    return answer


def history(prefix, s):
    require(prefix.time.max() == s.t, 'Prefix required')
    frames = prefix_frames(prefix, s.t)
    require(all(t in frames for t in range(s.t-8, s.t+1)), 'Incomplete time grid')
    hist = np.repeat(s.x[:, None], 9, axis=1)
    mask = np.ones(hist.shape[:2])
    for i, name in enumerate(s.names):
        node = name
        for k in range(7, -1, -1):
            frame = frames[s.t-8+k]
            if node not in frame.index:
                node = parent(node)
            if node not in frame.index:
                hist[i, :k+1] = hist[i, k+1]
                mask[i, :k+1] = -1
                break
            hist[i, k] = frame.loc[node, XYZ].to_numpy(float)
            mask[i, k] = node == name
    require(np.array_equal(hist[:, -5:], s.hist) and np.array_equal(mask[:, -5:], s.same),
            'Five-frame history mismatch')
    return hist, mask


def tokens(s, r, full_history, steps, timing):
    hist, mask = full_history
    x = (s.x-s.x.mean(0)) @ r
    d = (hist[:, -steps:]-s.x[:, None]) @ r
    if timing:
        d = np.zeros_like(d)
    time = np.arange(1-steps, 1)
    def repeat(a):
        return np.broadcast_to(a, d.shape[:2])
    scalars = np.stack([mask[:, -steps:], (s.age[:, None]+time)/10,
                        repeat(time/4), repeat(s.size[:, None]/5),
                        repeat(s.pace/20), repeat(len(x)/50.), repeat(1.)], axis=2)
    z = np.concatenate([(x[:, None]+d)/12, d/3, scalars], axis=2)
    base, adj, _ = features(s, r)
    if not timing:
        require(np.allclose(z[:, -5:], base, atol=1e-12, rtol=0), 'Altered tokens')
    return z, adj, np.zeros_like(x)


def network(family, steps):
    model = Network(family)
    if family == 'M6' and steps == 9:
        n = 13*steps
        model.w['inp'] = np.random.default_rng(4004).normal(0, .65/np.sqrt(n), (n, 24))
    return model


def predict(train, cases, held):
    """Outcomes are present in train only. Cases contain snapshots and past tracks."""
    fit = [(cases[key][0], y) for key, y in train.items()]
    template = template_for(fit)
    atlas = Atlas(fit, template)
    require(not set(train) & set(held), 'Self training')
    poses = {key: infer(cases[key][0], template) for key in [*train, *held]}
    labels = {key: targets(cases[key][0], poses[key][0], y) for key, y in train.items()}
    forecasts = {}
    for key in held:
        s, _ = cases[key]
        r, ids = poses[key]
        nr = named_pose(s, template)
        def points(pose, names, retain):
            return np.array([g.mean(0) for g in atlas.predict(s, pose, names, retain)])
        forecasts[key] = dict(names=s.names, t=s.t, pose=nr, pace=s.pace,
                              pred=dict(M0=s.x, M2=points(nr, s.names, 0.),
                                        M2_offset=points(nr, s.names, 1.),
                                        M3_shrink=points(r, ids, atlas.rho)),
                              splits={})
    for arm in ARMS:
        family, width = arm.split('_')
        steps = int(width)
        for timing in (False, True):
            label = arm + ('_timing' if timing else '')
            def data(key):
                s, h = cases[key]
                return tokens(s, poses[key][0], h, steps, timing)
            examples = [(data(key), *labels[key]) for key in train]
            net = network(family, steps).fit(examples)
            for key in held:
                out, _ = net.forward(data(key))
                forecasts[key]['pred'][label] = cases[key][0].x + out[:, :3] @ poses[key][0].T
                forecasts[key]['splits'][label] = out[:, 6] >= 0.
    return forecasts, set(atlas.pools)


def exchange(a, b, ia, ib, model, base, centered=False):
    """Transform only the donor correction, never the donor's absolute origin."""
    source = model+'_timing' if base == 'timing' else base
    keep = a['pred'][source][ia]
    delta = b['pred'][model][ib]-b['pred'][source][ib]
    moved = delta @ b['pose'] @ a['pose'].T
    if centered:
        own = a['pred'][model][ia]-keep
        moved = moved - moved.mean(0) + own.mean(0)
    return keep+moved


def assignments(a, b, support):
    lookup = {n: i for i, n in enumerate(b['names'])}
    ia = [i for i, n in enumerate(a['names']) if n in lookup and n in support]
    ib = [lookup[a['names'][i]] for i in ia]
    require(len(ia) > 0, 'No shared supported identities')
    protocol = [(arm, ref) for arm in ARMS for ref in ('M2', 'M2_offset', 'timing', 'centered')]
    protocol += [('M0','M2'), ('M2_offset','M2')]
    swaps = {}
    for model, ref in protocol:
        base = 'timing' if ref == 'centered' else ref
        swaps[model+'|'+ref] = [
            exchange(a, b, ia, ib, model, base, ref == 'centered'),
            exchange(b, a, ib, ia, model, base, ref == 'centered')]
    return dict(indices=[ia, ib], swapped=swaps)
