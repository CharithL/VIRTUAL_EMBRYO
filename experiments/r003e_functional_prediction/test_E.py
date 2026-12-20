"""Software invariants only. Fixtures never enter the biological analysis."""
import unittest
import numpy as np
from openpyxl import Workbook
import E


class Tests(unittest.TestCase):
    def test_identity_and_missingness(self):
        sheet = Workbook().active
        sheet.append(['Mouse-Cell', 'D1 ', 'D5', 'D10'])
        sheet.append(["'BM012-Cell1'", 0, None, 'NaN'])
        values = E.panel(sheet, 1)['BM012-Cell1']
        self.assertEqual(values[0], 0)
        self.assertTrue(np.isnan(values[1:]).all())
        sheet.append(['BM012-Cell1', 2, 3, 4])
        with self.assertRaises(ValueError):
            E.panel(sheet, 1)

    def test_holdout(self):
        mouse = np.array(['a', 'a', 'b', 'c', 'c'])
        x = np.array([[0, 3, 2], [1, 4, 2], [0, 0, 1], [1, 2, 3], [1, 5, 5]], float)
        y = np.arange(len(x), dtype=float)
        first = E.predict_target(mouse, x, y, E.ANAT)
        y[:2] += 100
        again = E.predict_target(mouse, x, y, E.ANAT)
        for model in E.MODELS:
            np.testing.assert_allclose(first[model][:2], again[model][:2])
        np.testing.assert_allclose(first['F0'], x[:, E.ANAT])

    def test_weight_and_bias(self):
        m = np.array(['a', 'b', 'b'])
        v, _ = E.metrics(np.array([-2., 0., 0.]), m)
        np.testing.assert_allclose(v, [1., np.sqrt(2), -1.])
        np.testing.assert_allclose(E.weights(m), [1, .5, .5])
        self.assertEqual(E.pct(1, 0), '')

    def test_constant_column(self):
        m = np.array(['a', 'b', 'b'])
        x = np.ones((3, 1))
        out = E.ridge(x, np.array([0., 4., 4.]), x[:1], m)
        np.testing.assert_allclose(out, [2.])


if __name__ == '__main__':
    unittest.main()
