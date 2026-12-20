import unittest
import numpy as np
from tempfile import TemporaryDirectory
from pathlib import Path
from source import dailykey,norm,save
from geometry import tree,extract
from forecast import predict,hours
from score import summary,results,gate


class Checks(unittest.TestCase):
    def test_tree(self):
        a = tree("3 0 0 0 12 1 1\n1 0 0 0 0 1 -1\n2 0 3 4 0 1 1")
        self.assertEqual(a,dict(length=17,tips=2,roots=1))

    def test_bad_geometry(self):
        for p in ["1 0 1 2 3 1 1","2 0 0 1 3 1 5","2 0 1 nan 2 3 1",
                  "2 0 1 1 3 1 3\n3 0 1 1 3 1 2"]:
            with self.assertRaises(ValueError):
                tree("1 0 0 0 0 1 -1\n"+p)

    def test_id(self):
        self.assertEqual(dailykey("20170228__Tubular_Baboo_Days3startpswc.swc"),"baboo")
        self.assertEqual(dailykey("20180208_HLi-Yuan_Day3-x.swc"),"li-yuan")
        self.assertEqual(norm("Z_1.swc "),norm("Z_1coorUm.swc"))

    def test_days(self):
        self.assertEqual(hours("daily"),[[0,24,48],[72]])
        self.assertEqual(hours("fast"),[[0,.5,1,1.5,2],[2.5,3,3.5,4]])
        self.assertAlmostEqual(predict([2,4,6],"daily")["M1"][0],8)
        self.assertAlmostEqual(predict([2,6,8],"daily")["M2"][0],9)
        self.assertEqual(predict([15,7,0],"daily")["M1"][0],0)
        self.assertEqual(predict([15,7,0],"daily")["M0"][0],0)

    def test_no_future_input(self):
        with self.assertRaises(ValueError):
            predict([1,2,3,4],"daily")
        with TemporaryDirectory() as tmp:
            folder=Path(tmp)
            save(folder/"predictions.json",{})
            with self.assertRaisesRegex(ValueError,"lock mismatch"):
                gate(folder,"1"*40,"f"*64,"0"*40)

    def test_bootstrap(self):
        e = np.array([[3,2,1],[4,3,1]]*6)
        d = summary(e,True)
        self.assertEqual(d,summary(e,True))
        self.assertEqual(d["M2_minus_M1"]["decision"],"supports slowing")
        self.assertEqual(d["M2_minus_M1"]["delta"],-1.5)
        self.assertEqual(summary(e[:4],True)["M2_minus_M0"]["decision"],"descriptive")

    def test_horizon_aggregation(self):
        x = [dict(kind="fast",metric="tips",id=i,hour=t,group="g",max_roots=1,
                  M0_ae=t,M1_ae=t+1,M2_ae=t-1) for t in [2.5,3,3.5,4] for i in ("a","b")]
        stats = results(x)["fast_tips_all"]
        self.assertEqual(stats["n"],2)
        self.assertEqual(stats["mae"]["M0"],3.25)


if __name__=="__main__":
    unittest.main()
