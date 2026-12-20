import unittest
from screen import classify
class Tests(unittest.TestCase):
    def test_direct(self):
        p,t,im,x=classify("Xenopus retinotectal axons and BDNF, time-lapse")
        self.assertEqual(p,'priority_visual')
        self.assertIn('neurotrophin',t)
        self.assertTrue(im and x)
    def test_oocyte(self):
        self.assertEqual(classify("GABA receptors expressed in Xenopus oocytes")[0],"oocyte_check")
    def test_empty(self):
        self.assertEqual(classify("")[0],"missing_text")
    def test_other(self):
        self.assertEqual(classify("Morphology of tadpole hindlimb")[0],"background")
    def test_null(self):
        self.assertIn('timing',classify("No effect of synchronous input on tectal dendrites")[1])
