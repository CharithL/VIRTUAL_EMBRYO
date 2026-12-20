"""Synthetic software checks only. No reference data or field observations."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import numpy as np
from audit import clock, extract, audit
from forecast import predict, freeze
from common import SPEC, GRID, check_keys, digest, save, load
from score import evaluate, paired, verified, plot


class Validation(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.keys = [["b1","f1","a"],["b1","f1","b"],["b2","f2","a"]]

    def test_constant(self):
        for m in predict([[7]*5]).values():
            np.testing.assert_allclose(m,7)

    def test_linear(self):
        d = predict([[1,3,5,7,9],[8,6,4,2,0]])
        np.testing.assert_allclose(d["M1"], [[11,13,15,17],[0]*4])
        np.testing.assert_equal(d["M0"], [[9]*4,[0]*4])

    def test_slowing(self):
        # Independent scalar covariance formula, signed decreasing trend.
        y = [40,35,31,28,26]
        x = [1-2**(-t/24) for t in GRID]
        a = sum(x[:5])/5
        b = sum(y)/5
        slope = sum((u-a)*(v-b) for u,v in zip(x,y))/sum((u-a)**2 for u in x[:5])
        np.testing.assert_allclose(predict([y])["M2"][0],[b+slope*(u-a) for u in x[5:]])

    def test_late_leak_and_invalid_inputs(self):
        for r in ([0]*6, [0]*4, [0]*4+[-1], [None]*5):
            with self.assertRaises(ValueError):
                predict([r])

    def test_grid(self):
        self.assertEqual(list(clock(["h"]+[str(t)+"h" for t in range(0,49,3)])),
                         [list(range(1,18,2))])
        self.assertEqual(list(clock(["0-6h","6-12h"])),[])

    def test_missing_and_dense(self):
        f = self.root/"data.csv"
        lines = ["cluster,fish,arbor,hour,count"]+[f"a,f,c,{t},{t}" for t in range(49)]
        f.write_text("\n".join(lines+["a,f,d,0,"]))
        d, _, absent = extract(f)
        self.assertEqual(absent,1)
        self.assertEqual(list(d.values()),[tuple(GRID)])
        f.write_text("\n".join(lines+[lines[-1]]))
        with self.assertRaises(ValueError):
            extract(f)

    def test_grouping(self):
        p = np.zeros((3,3,4))
        p[2,2] = 9
        r = evaluate(p,np.zeros((3,4)),self.keys,"internal")
        self.assertEqual(r["fish_weighted"]["all"]["mae"]["M2"],4.5)
        self.assertEqual(r["arbor_weighted"]["all"]["mae"]["M2"],3)
        self.assertIsNone(r["fish_weighted"]["all"]["M2_minus_M1"]["improvement_pct"])
        self.assertIsNone(r["fish_weighted"]["all"]["M2_minus_M1"]["ci95"])
        with self.assertRaises(ValueError):
            check_keys(self.keys+[["other","f1","d"]])

    def test_bootstrap_and_transfer(self):
        keys = [[str(i),str(i),"a"] for i in range(12)]
        p = np.zeros((3,12,4))
        p[:2] = np.arange(1,13)[:,None]
        y = np.zeros((12,4))
        self.assertTrue(evaluate(p,y,keys,"external_lab")["supports_both"])
        self.assertFalse(evaluate(p,y,keys,"transfer")["supports_both"])
        self.assertIsNone(paired(p.transpose(1,0,2),["same"]*12))
        p[:2] = 1
        self.assertFalse(evaluate(p,y,keys,"external_lab")["supports_both"])

    def test_private_split_and_blocking(self):
        incoming = self.root/"data.csv"
        incoming.write_text("cluster,fish,arbor,hour,count\n"+
                            "".join(f"u,f,a,{t},{t}\n" for t in GRID))
        entry = dict(id="fixture", tier="internal", accession="test", ids_namespace="test",
                     raw_sha256=digest(incoming), csv_sha256=digest(incoming))
        out = self.root/"split"
        with patch.dict(SPEC,approved_cohorts=[entry]),patch("audit.admission",return_value=incoming):
            with patch("audit.workbook",return_value=({tuple(GRID)},{})):
                self.assertEqual(audit(None,self.root,out)["eligible"],[])
                self.assertFalse(out.exists())
            with patch("audit.workbook",return_value=(set(),{})):
                self.assertEqual(audit(None,self.root,out)["eligible"],["fixture"])
                e = load(out/"fixture"/"early.json")
                self.assertEqual(e["counts"],[GRID[:5]])
                self.assertEqual(e["late_sha256"],digest(out/"fixture"/"late.json"))
                self.assertEqual(load(out/"fixture"/"late.json")["counts"],[GRID[5:]])

    def test_lock_tampering_and_plot(self):
        d = dict(cohort="unit",keys=self.keys,hours=GRID[:5],counts=[[5]*5]*3,
                 source="a"*64,export="b"*64,late_sha256="c"*64)
        save(self.root/"early.json",d)
        c = dict(id="unit",forecasts_public=True,raw_sha256=d["source"],csv_sha256=d["export"])
        folder = self.root/"locks"/"unit"
        with patch.dict(SPEC,approved_cohorts=[c]),patch("score.ROOT",self.root):
            with patch("builtins.print"):
                freeze(self.root/"early.json","0"*40,folder)
            path = folder/"forecast.json"
            self.assertEqual(digest(path),load(folder/"lock.json")["sha256"])
            expected = digest(path)
            path.write_text("changed")
            with patch("score.subprocess.check_output",return_value=b""),self.assertRaises(ValueError):
                verified("unit","1"*40,expected,self.root,"origin/main")
        plot(self.root/"example.svg",d["counts"],np.ones((3,4)),np.ones((3,3,4)))
        self.assertTrue((self.root/"example.svg").is_file())


if __name__ == "__main__":
    unittest.main()
