"""ZEUS-HYBRID numerical and conservation-of-energy tests."""
import unittest
from math import isclose
from zeus.hybrid_model import Params, energy_budget, solar_gross_w, indoor_gross_w, inertial_dc_w, airflow_gross_w, standard_scenarios


class TestZeusHybrid(unittest.TestCase):
    def setUp(self): self.p = Params()

    def test_solar_nominal_gross(self):
        self.assertTrue(isclose(solar_gross_w(1000,self.p),1.76,rel_tol=1e-12))

    def test_one_hour_sun_wh(self):
        r=energy_budget(self.p,pv_gross_w=1.76,pv_h=1)
        self.assertAlmostEqual(r['usb_available_wh'],.969248268,places=8)

    def test_stationary_dark_is_negative(self):
        r=energy_budget(self.p)
        self.assertLess(r['stored_net_wh'],0)
        self.assertEqual(r['usb_available_wh'],0)

    def test_motion_mechanics(self):
        r=inertial_dc_w(.010,.005,4,.020,.45)
        self.assertAlmostEqual(r['power_dc_w']*1e6,71.061151,places=4)
        self.assertAlmostEqual(r['kinetic_peak_j']*1e6,78.956835,places=4)

    def test_indoor_is_not_lux_conversion(self):
        self.assertAlmostEqual(indoor_gross_w(2,self.p)*1e6,160,places=8)

    def test_cover_reduces_pv(self):
        self.assertEqual(solar_gross_w(1000,self.p,1),0)
        self.assertAlmostEqual(indoor_gross_w(2,self.p,.75)*1e6,40,places=8)

    def test_airflow_zero_stationary(self):
        self.assertEqual(airflow_gross_w(0),0)
        self.assertAlmostEqual(airflow_gross_w(2)*1e6,192,places=6)

    def test_usb_never_exceeds_stored(self):
        for s in standard_scenarios().values():
            r=s['results']
            self.assertLessEqual(r['usb_available_wh'],max(0,r['stored_net_wh'])+1e-14)


if __name__=='__main__': unittest.main()
