import unittest
from axiom_lab.core import *

class ReferenceTests(unittest.TestCase):
    def test_score(self):
        self.assertAlmostEqual(residual_score([2.,3.],[1.,1.],[[1.,.5],[0.,2.]]),20.)
    def test_missing(self):
        with self.assertRaises(ValueError): residual_score([None],[1],[[1]])
    def test_factor(self):
        with self.assertRaises(ValueError): residual_score([1,1],[0,0],[[1,0],[1,1]])
    def test_dimensions(self):
        with self.assertRaises(ValueError): residual_score([1],[0,0],[[1]])
    def test_decisions(self):
        self.assertEqual([decision(v,2,4) for v in [0,2,4,None,float('nan')]],['PASS','RETEST','ANOMALY','INCONCLUSIVE','INCONCLUSIVE'])
    def test_thresholds(self):
        with self.assertRaises(ValueError): decision(1,2,2)
    def test_plan(self):
        p = [Probe('K1',2),Probe('K2',4),Probe('K3',1)]
        self.assertEqual(plan_probes(p,100,.05,consent=True,mode='PREFLIGHT'),[p[0],p[2]])
        self.assertEqual(plan_probes(p,100,.05,mode='PREFLIGHT'),[])
        self.assertEqual(plan_probes(p,100,.05,consent=True,mode='LIVE'),[])
    def test_invalid_budget(self):
        with self.assertRaises(ValueError): plan_probes([],100,2)
    def test_bound(self):
        self.assertAlmostEqual(zero_cluster_upper(20),.13910834)
        with self.assertRaises(ValueError): zero_cluster_upper(0)
    def test_split(self):
        self.assertTrue(check_group_split(['a'],['b']))
        with self.assertRaises(ValueError): check_group_split(['a'],['a'])
        with self.assertRaises(ValueError): check_group_split(['a'],[None])
    def test_metrics(self):
        result = metrics([('matched','PASS'),('matched','INCONCLUSIVE'),('mismatched','RETEST')])
        self.assertEqual(result['far'],0)
        self.assertEqual(result['matched_non_admission'],.5)
        self.assertAlmostEqual(result['coverage'],1/3)
        self.assertIsNone(metrics([])['far'])

if __name__ == '__main__': unittest.main()
