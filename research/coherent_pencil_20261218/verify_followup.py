"""Fast consistency tests for the published certificates ."""
from pathlib import Path
import json
import unittest
root=Path(__file__).resolve().parent
def data(name):return json.loads((root/(name+'.json')).read_text())
class Results(unittest.TestCase):
    def test_window(self):
        for r,s in zip(data('joint_3')[:2],data('refit_3'),strict=True):
            for a in (r,s):
                assert 180<a['delta']<210 and a.get('mass',a.get('total'))<70
            self.assertLess(abs(r['chi2']-s['chi2']),.02)
    def test_tensor(self):
        rows=data('inverse_tensor')['rows']
        s=[z for r in rows for z in r['solutions']]
        self.assertTrue(any(207<z['delta']<208 and z['mass']<66 for z in s))
        self.assertGreater(min(z['cancellation'] for z in s),5000)
    def test_signed(self):
        a=data('signed_branch')
        self.assertEqual(sum(map(sum,a['dims'])),196883)
        self.assertTrue(all(not x['shared'] for x in a['witnesses']))
        b=data('little_groups')['2']
        self.assertEqual(sum(d*d for d,m in b['block']),32)
        self.assertTrue(all(m==768*d for d,m in b['block']))
    def test_oscillator(self):
        for r in data('cavity_route'):
            self.assertAlmostEqual(r['filtered']['conditional_process'],1)
    def test_gravity(self):
        a=data('adm_probe')
        self.assertLess(max(a['spectral']['128']),1e-10)
        self.assertGreater(max(a['spectral_high']['128']),1)
        self.assertGreater(max(a['trace_deformation']['0.49']),.001)
    def test_clock(self):
        a=data('cubic_clock')['actions']
        self.assertEqual(a['combined']['adjoint'],[24,27,27])
        self.assertNotEqual(a['cycle']['adjoint'],a['combined']['adjoint'])
        for s in data('geometry_link').values():self.assertAlmostEqual(1-3*s['metric'],s['overlap'])
if __name__=='__main__':unittest.main()
