import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "tools"), os.path.join(ROOT, "hardware", "press")]
import nomgr_offer as nomgr, press, tier

class TierTest(unittest.TestCase):
    def setUp(self):
        self.d = tier.load(os.path.join(ROOT, "data", "tier-10k.json"))

    def test_upfront_fits(self):
        self.assertGreaterEqual(tier.upfront(self.d)["margin"], 0)

    def test_month_fits_money_and_hours(self):
        self.assertGreaterEqual(min(tier.monthly(self.d).values()), 0)
        self.assertLessEqual(tier.hours(self.d), self.d["hours_month"])

    def test_floor_prices_cover_everything(self):
        d, w = self.d, tier.work(self.d)
        income = sum(tier.floor_price(d, k) * v["make"] for k, v in w.items())
        cost = tier.materials(d) + tier.hours(d) * d["wage_for_pricing"] + sum(tier.overhead(d).values())
        self.assertAlmostEqual(income, cost, places=6)

    def test_two_circuits_hold_and_one_does_not(self):
        for s in self.d["schedules"].values():
            self.assertEqual(tier.check_circuits(self.d, s["runs"])[1], [])
            self.assertTrue(tier.check_circuits(self.d, s["runs"], merge=True)[1])

class NomgrTest(unittest.TestCase):
    def test_gold_rounds_up_and_covers_the_price(self):
        for usd in (0.01, 185, 1e4, 1e12):
            mg = nomgr.milligrams(usd, 3600.41)
            self.assertGreaterEqual(mg / nomgr.MG_PER_OZT * 3600.41, usd * (1 - 1e-12))
            self.assertLess((mg - 1) / nomgr.MG_PER_OZT * 3600.41, usd)

    def test_offers_balance(self):
        for t in nomgr.TIERS:
            self.assertTrue(nomgr.balanced(nomgr.package(t, 3600.41)))
        self.assertTrue(nomgr.balanced(nomgr.commission("skirt", 185, 3600.41, 7)))

    def test_bad_prices_refused(self):
        for bad in (0, -1, float("nan"), float("inf")):
            self.assertRaises(ValueError, nomgr.milligrams, 100, bad)

class PressTest(unittest.TestCase):
    def test_platen(self):
        p = press.platen()
        self.assertAlmostEqual(p["area_m2"], 0.2065, places=3)
        self.assertAlmostEqual(p["mass_kg"], 10.6, places=1)

if __name__ == "__main__":
    unittest.main()
