import unittest
from extract import nominations,core

class CueTests(unittest.TestCase):
    def test_no_signal(self):
        self.assertEqual(list(nominations('We imaged retinal ganglion axons in the optic tectum.')),[])
    def test_qualified(self):
        r,=nominations('BDNF did not increase dendritic length.')
        self.assertIn('null_or_qualified',r['cues'])
        self.assertEqual(r['status'],'candidate_only')
        self.assertIn('neurotrophin',r['local_topics'])
    def test_offsets(self):
        s='At 1.5 h, fewer new branches formed.  More synaptic sites appeared.'
        a,b=nominations(s)
        self.assertEqual(a['sentence'],1)
        self.assertEqual(s[b['start']:b['stop']],'More synaptic sites appeared.')
        self.assertEqual(a['clause_hash'],core.sha(s[:a['stop']]))
    def test_mixed_endpoints(self):
        r,=nominations('More branch addition but less retraction.')
        self.assertIn('loss',r['outcomes'])
        self.assertIn('formation',r['outcomes'])
        self.assertIn('null_or_qualified',r['cues'])
