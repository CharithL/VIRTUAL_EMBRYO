import unittest
import numpy as np
from scipy import sparse
import score

class Tests(unittest.TestCase):
    def test_spatial_denominators(self):
        x=sparse.csr_matrix([[1,1],[0,1],[1,0],[0,0]])
        labels=np.array(['Spinal Cord','Spinal Cord','Brain','Somite'])
        a,b,n,m=score.fractions(x,labels,'primary')
        np.testing.assert_allclose(a-b,[50,100])
        self.assertEqual((n,m),(2,1))
        c,d,_,_=score.fractions(x,labels,'all_others')
        np.testing.assert_allclose(c-d,[0,100])

    def test_matching(self):
        x=np.arange(1000)
        ids=[1,2,931]
        p=score.panels(x,ids,ids,100)
        self.assertTrue((p//50==[0,0,18]).all())
        self.assertFalse(np.isin(p,ids).any())
        self.assertFalse((p[:,0]==p[:,1]).any())
        np.testing.assert_equal(p,score.panels(x,ids,ids,100))
        self.assertFalse(score.evaluate(x*0,ids,p)['passes'])
        x[ids]=2000
        self.assertTrue(score.evaluate(x,ids,p)['passes'])

    def test_images(self):
        self.assertEqual(len(set(score.GENES)),28)
        pixels=np.array([[[180,180,180],[0,35,0]]],dtype='uint8')
        self.assertEqual(score.colors(pixels,35),50.)
        self.assertEqual(score.colors(pixels,50),0.)
        self.assertIsNone(score.rho([1,1,1],[1,2,3]))

if __name__=='__main__':unittest.main()
