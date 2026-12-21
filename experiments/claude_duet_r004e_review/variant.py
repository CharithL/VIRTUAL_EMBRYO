"""Claude Duet sensitivity runs for R004E: other seeds or a longer training budget.

Runs the author's unmodified study_e.py from its folder with module constants patched
in memory only. Usage:
  python variant.py --seed 4006 [--epochs 8] -- freeze IN WORK R004D --workers 4
With --epochs 8 each of the author's four learning rates is used for two epochs.
"""
import argparse, os, platform, runpy, sys
p = argparse.ArgumentParser()
p.add_argument('--seed', type=int, required=True)
p.add_argument('--epochs', type=int, choices=(4, 8), default=4)
p.add_argument('rest', nargs=argparse.REMAINDER)
a = p.parse_args()
platform.python_version = lambda: '3.12.16'   # machine has 3.12.3; libraries match the lock
folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'r004e_architectures')
os.chdir(folder); sys.path.insert(0, os.getcwd())
import numpy as np
import networks, trajectories
from sources import require
networks.SEED = trajectories.SEED = a.seed
if a.epochs != 4:
    rates = tuple(r for r in (.002, .002, .001, .0005) for _ in range(a.epochs // 4))
    def train(arm, path, blocks, num):
        table = np.memmap(path/'training.bin', mode='r', dtype=trajectories.ROW)
        rng = np.random.default_rng(a.seed)
        net = networks.Net(arm); optim = networks.Adam(net); losses = []
        for epoch in range(a.epochs):
            loss = 0.
            for j in rng.permutation(len(blocks['fit'])):
                cost, grad = networks.block_loss(net, trajectories.fetch(table, blocks['fit'][j]))
                optim.apply(net, grad, rates[epoch]); loss += float(cost)
            losses.append(loss/len(blocks['fit']))
            require(np.isfinite(losses[-1]), 'Nonfinite training loss')
            print('epoch', epoch+1, 'fold', num, arm, 'training loss', round(losses[-1], 5), flush=True)
        shift = trajectories.calibrate(table, blocks['cal'], net)
        return net, shift, dict(epochs=a.epochs, parameters=sum(w.size for w in net.w.values()),
                                losses=losses, updates=optim.step, shift=shift)
    trajectories.train = train
print(f'[claude-duet] seed {a.seed} epochs {a.epochs}', flush=True)
args = a.rest[1:] if a.rest and a.rest[0] == '--' else a.rest
sys.argv = ['study_e.py'] + args
runpy.run_path('study_e.py', run_name='__main__')
