"""Run with python -m unittest -v from this directory."""
from unittest import TestCase
import numpy as np
from inputs import HERE, checked_files, train_inputs, matrix, transform
from run import LAMBDA, ridge_loo, standardize, predict


class Audit(TestCase):
    def test_leave_one_out(self):
        rng = np.random.default_rng(17)
        x = standardize(rng.normal(size=(15,4)))
        y = rng.normal(size=len(x))
        got = ridge_loo(x,y)
        a = np.column_stack([np.ones(len(x)),x])
        for j in range(len(x)):
            f = np.arange(len(x)) != j
            penalty = np.diag([0.] + [LAMBDA*len(x)]*4)
            beta = np.linalg.solve(a[f].T @ a[f] + penalty, a[f].T @ y[f])
            self.assertAlmostEqual(got[j], float(a[j] @ beta), places=10)

    def test_human_identity(self):
        rng = np.random.default_rng(91)
        t = rng.normal(size=(40,4))
        blocks = {k:rng.normal(size=(40,3)) for k in 'MOG'}
        pred = predict(t, blocks, mix=0)
        for v in pred.values():
            np.testing.assert_allclose(v,pred['H'])

    def test_held_out_isolation(self):
        from unittest.mock import patch
        paths = checked_files(HERE/'inputs')
        genes, anchors, blocks, counts, test = train_inputs(paths)
        def changed(path, k):
            ids, names, x, days = matrix(path, k)
            if k == 'H':
                x = x.copy()
                x[:, names.index('CS13_emb2')] = 1.
            return ids,names,x,days
        with patch('inputs.matrix', side_effect=changed):
            genes2, anchors2, blocks2, counts2, test2 = train_inputs(paths)
        self.assertEqual(genes,genes2)
        self.assertEqual(counts,counts2)
        np.testing.assert_array_equal(anchors,anchors2)
        for key in blocks:
            np.testing.assert_array_equal(blocks[key],blocks2[key])
        self.assertFalse(np.allclose(test(),test2()))
        self.assertEqual(len(genes),len(set(genes)))
        self.assertEqual(counts,{'M':[12,15,11],'O':[4,5,10],'G':[1]*7})

    def test_library_size(self):
        a = np.array([[1,2],[2,20],[4,8]])
        np.testing.assert_allclose(transform(a),transform(a*[7,13]))
