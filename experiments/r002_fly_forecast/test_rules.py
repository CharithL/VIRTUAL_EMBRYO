"""Synthetic cases only. Run after publishing implementation."""
import tempfile
import unittest
from pathlib import Path

from forecast import predict, read_split
from score import contrasts, decision, errors


class Rules(unittest.TestCase):
    def test_two_rates(self):
        p = predict([4, 8], [8, 4], 96)
        self.assertEqual(p["M0"], [8, 4])
        self.assertEqual(p["M1"], [12, 0])
        self.assertEqual(p["M2"], [8, 4])
        self.assertAlmostEqual(p["M3"][0], 16)
        self.assertAlmostEqual(p["M3"][1], 2)
        self.assertAlmostEqual(predict([4, 8], [8, 4], 84)["M3"][0], 8*2**0.5)

    def test_domain(self):
        self.assertEqual(predict([1, 0], [0, 2], 96), {"M0":[0,2], "M1":[0,4]})
        for h in (71, 97):
            with self.assertRaises(ValueError):
                predict([1, 1], [2, 2], h)

    def test_scoring(self):
        s = errors({"M0":[8,2], "M1":[7,3], "M2":[6,4], "M3":[5,5]}, [5,5])
        self.assertEqual(s["M0"]["mae"], 3)
        self.assertEqual(s["M0"]["contrast_error"], 6)
        self.assertEqual(contrasts(s)["best_simple_minus_M3"], 2)
        self.assertFalse(decision(s, {"paired_percentile_95":{}})["advance_M3"])
        ci = {"best_simple_minus_M3":[0.1,3], "M2_minus_M3":[0.1,1]}
        self.assertTrue(decision(s, {"paired_percentile_95":ci})["advance_M3"])

    def test_future_row_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/"t.csv"
            path.write_text("cell,h_apf,group,volume_um3\nE2,96,WT,8\n")
            with self.assertRaisesRegex(ValueError, "Unexpected"):
                read_split(path, "train")


if __name__ == "__main__":
    unittest.main()
