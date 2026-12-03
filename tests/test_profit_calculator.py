import math
import unittest

from tools.profit_calculator import Inputs, calculate, main, suggest_price


class CalculateTests(unittest.TestCase):
    def test_basic_contribution_no_tax(self):
        r = calculate(Inputs(price=40, cost=10, supplier_shipping=5, refund_rate=0))
        # fees = 40 * 0.029 + 0.30 = 1.46
        self.assertAlmostEqual(r.payment_fees, 1.46)
        self.assertAlmostEqual(r.contribution_before_ads, 40 - 15 - 1.46)
        self.assertAlmostEqual(r.break_even_cpa, 23.54)
        self.assertAlmostEqual(r.break_even_roas, 40 / 23.54)
        self.assertEqual(r.tax_collected, 0)

    def test_tax_increases_card_fees_only(self):
        no_tax = calculate(Inputs(price=100, cost=20, refund_rate=0, province="ON"))
        tax = calculate(Inputs(price=100, cost=20, refund_rate=0, province="ON", collect_tax=True))
        self.assertAlmostEqual(tax.tax_collected, 13.0)
        self.assertAlmostEqual(tax.payment_fees - no_tax.payment_fees, 13 * 0.029)

    def test_refunds_reduce_contribution(self):
        base = calculate(Inputs(price=50, cost=10, refund_rate=0))
        with_refunds = calculate(Inputs(price=50, cost=10, refund_rate=0.1))
        self.assertLess(with_refunds.contribution_before_ads, base.contribution_before_ads)

    def test_profit_and_monthly(self):
        r = calculate(Inputs(price=40, cost=10, supplier_shipping=5, refund_rate=0, cpa=20,
                             orders_per_month=100, fixed_monthly=100))
        self.assertAlmostEqual(r.profit_per_order, 3.54)
        self.assertAlmostEqual(r.monthly_profit, 254.0)

    def test_unprofitable_warns_and_infinite_roas(self):
        r = calculate(Inputs(price=10, cost=12, cpa=5))
        self.assertEqual(r.break_even_cpa, 0)
        self.assertTrue(math.isinf(r.break_even_roas))
        self.assertTrue(any("LOSE money" in w for w in r.warnings))

    def test_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            calculate(Inputs(price=0, cost=1))
        with self.assertRaises(ValueError):
            calculate(Inputs(price=10, cost=1, province="XX"))

    def test_suggest_price_hits_target_and_ends_in_99(self):
        base = Inputs(price=1, cost=12, supplier_shipping=6)
        price = suggest_price(base, target_profit_per_order=8, cpa=15)
        self.assertAlmostEqual(price % 1, 0.99, places=2)
        r = calculate(Inputs(**{**base.__dict__, "price": price, "cpa": 15}))
        self.assertGreaterEqual(r.profit_per_order, 8)
        # One dollar cheaper should miss the target.
        cheaper = calculate(Inputs(**{**base.__dict__, "price": price - 1, "cpa": 15}))
        self.assertLess(cheaper.profit_per_order, 8)

    def test_cli_runs(self):
        self.assertEqual(main(["--price", "39.99", "--cost", "8", "--usd-rate", "1.38",
                               "--supplier-shipping", "4", "--cpa", "15", "--target-profit", "6",
                               "--orders-per-month", "120", "--fixed-monthly", "90"]), 0)


if __name__ == "__main__":
    unittest.main()
