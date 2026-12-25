import unittest
from movoa_ugc import build_ugc_campaign


class TestMovoaUgc(unittest.TestCase):
    def test_build_ugc_campaign_returns_three_timed_beats(self):
        res = build_ugc_campaign(product="Portable espresso press", total_seconds=15)
        self.assertEqual(len(res["beats"]), 3)
        self.assertEqual(res["total_seconds"], 15)
        self.assertIn("Portable espresso press", res["prompt"])

    def test_empty_product_raises(self):
        with self.assertRaises(ValueError):
            build_ugc_campaign(product="   ")


if __name__ == "__main__":
    unittest.main()
