#!/usr/bin/env python3
"""Dropshipping unit-economics calculator for Canadian Shopify stores.

Answers the only question that matters before you spend on ads:
"After every fee, how much can I pay to acquire a customer and still make money?"

All amounts are CAD. Run with --help for options, e.g.:

    python3 tools/profit_calculator.py --price 39.99 --cost 11.50 --supplier-shipping 6 \
        --province ON --collect-tax --cpa 14 --orders-per-month 150

Rates below are defaults as of late 2026 -- confirm current Shopify plan and
payment rates in your admin, and tax rates with the CRA / your province.
"""
from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass, field

# Combined sales-tax rate a GST/HST registrant charges, by destination province.
# GST/HST only: PST/QST registration is a separate obligation (see docs/CANADA_COMPLIANCE.md),
# so it is not included by default.
GST_HST_RATES = {
    "AB": 0.05, "BC": 0.05, "MB": 0.05, "NB": 0.15, "NL": 0.15, "NS": 0.14,
    "NT": 0.05, "NU": 0.05, "ON": 0.13, "PE": 0.15, "QC": 0.05, "SK": 0.05, "YT": 0.05,
}


@dataclass
class Inputs:
    price: float                      # what the customer pays for the product (pre-tax)
    cost: float                       # supplier product cost per unit
    supplier_shipping: float = 0.0    # what the supplier charges you to ship it
    shipping_charged: float = 0.0     # what you charge the customer for shipping
    province: str = "ON"
    collect_tax: bool = False         # True once registered for GST/HST
    payment_rate: float = 0.029       # Shopify Payments online card rate (Basic plan)
    payment_fixed: float = 0.30
    third_party_fee_rate: float = 0.0  # extra Shopify fee if NOT using Shopify Payments (e.g. 0.02)
    refund_rate: float = 0.04         # share of orders refunded/charged back (lose product + shipping)
    app_fees_per_order: float = 0.0   # per-order app costs (e.g. supplier app order fees)
    cpa: float | None = None          # cost per acquisition from ads (per order)
    orders_per_month: int = 0
    fixed_monthly: float = 0.0        # Shopify plan + subscription apps + domain, etc.


@dataclass
class Result:
    revenue: float
    tax_collected: float
    payment_fees: float
    cogs: float
    refund_allowance: float
    contribution_before_ads: float
    margin_before_ads: float
    break_even_cpa: float
    break_even_roas: float
    profit_per_order: float | None = None
    monthly_profit: float | None = None
    warnings: list[str] = field(default_factory=list)


def calculate(i: Inputs) -> Result:
    if i.price <= 0:
        raise ValueError("price must be positive")
    province = i.province.upper()
    if province not in GST_HST_RATES:
        raise ValueError(f"unknown province code {i.province!r}")

    revenue = i.price + i.shipping_charged
    tax = revenue * GST_HST_RATES[province] if i.collect_tax else 0.0
    # Card fees are charged on the full amount the customer pays, tax included.
    payment_fees = (revenue + tax) * (i.payment_rate + i.third_party_fee_rate) + i.payment_fixed
    cogs = i.cost + i.supplier_shipping + i.app_fees_per_order
    # A refunded dropship order usually costs you the product and shipping you already paid for.
    refund_allowance = i.refund_rate * (cogs + i.payment_fixed)
    lost_revenue = i.refund_rate * revenue

    contribution = revenue - lost_revenue - payment_fees - cogs - refund_allowance
    break_even_cpa = max(contribution, 0.0)
    break_even_roas = revenue / contribution if contribution > 0 else math.inf

    r = Result(
        revenue=revenue,
        tax_collected=tax,
        payment_fees=payment_fees,
        cogs=cogs,
        refund_allowance=refund_allowance + lost_revenue,
        contribution_before_ads=contribution,
        margin_before_ads=contribution / revenue,
        break_even_cpa=break_even_cpa,
        break_even_roas=break_even_roas,
    )

    if i.cpa is not None:
        r.profit_per_order = contribution - i.cpa
        if i.orders_per_month:
            r.monthly_profit = r.profit_per_order * i.orders_per_month - i.fixed_monthly

    if revenue < 3 * cogs:
        r.warnings.append(
            "Price is under 3x landed cost. Paid ads rarely work below ~3x; aim for 3-4x or raise AOV with bundles."
        )
    if r.margin_before_ads < 0.4:
        r.warnings.append("Margin before ads is under 40%: very little room for ad spend.")
    if i.cpa is not None and r.profit_per_order is not None and r.profit_per_order < 0:
        r.warnings.append("You LOSE money on every order at this CPA. Lower CPA, raise price, or raise AOV.")
    return r


def suggest_price(i: Inputs, target_profit_per_order: float, cpa: float) -> float:
    """Smallest price (to the cent, rounded up to .99) that hits the target profit at a given CPA."""
    lo, hi = 0.01, 10_000.0
    for _ in range(60):
        mid = (lo + hi) / 2
        trial = Inputs(**{**i.__dict__, "price": mid, "cpa": cpa})
        if calculate(trial).contribution_before_ads - cpa >= target_profit_per_order:
            hi = mid
        else:
            lo = mid
    # Round up to the next "charm" price ending in .99.
    return round(math.ceil(hi - 0.99 - 1e-9) + 0.99, 2)


def _money(x: float) -> str:
    return f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}"


def report(i: Inputs, r: Result) -> str:
    lines = [
        "Unit economics per order (CAD)",
        "-" * 40,
        f"Revenue (product + shipping charged) {_money(r.revenue):>12}",
        f"Supplier cost + shipping + app fees  {_money(-r.cogs):>12}",
        f"Payment processing fees              {_money(-r.payment_fees):>12}",
        f"Refunds / chargebacks allowance      {_money(-r.refund_allowance):>12}",
        "-" * 40,
        f"Contribution before ads              {_money(r.contribution_before_ads):>12}  ({r.margin_before_ads:.0%} margin)",
        f"Break-even CPA (max ad cost/order)   {_money(r.break_even_cpa):>12}",
        f"Break-even ROAS                      {r.break_even_roas:>12.2f}",
    ]
    if r.tax_collected:
        lines.append(f"(GST/HST collected and remitted, not yours: {_money(r.tax_collected)})")
    if r.profit_per_order is not None:
        lines += ["", f"At a CPA of {_money(i.cpa)}: profit per order {_money(r.profit_per_order)}"]
    if r.monthly_profit is not None:
        lines.append(
            f"At {i.orders_per_month} orders/month with {_money(i.fixed_monthly)} fixed costs: "
            f"monthly profit {_money(r.monthly_profit)}"
        )
    if r.warnings:
        lines += [""] + [f"WARNING: {w}" for w in r.warnings]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--price", type=float, required=True, help="selling price of the product, CAD, pre-tax")
    p.add_argument("--cost", type=float, required=True, help="supplier product cost, CAD")
    p.add_argument("--usd-rate", type=float, default=None,
                   help="if --cost and --supplier-shipping are in USD, CAD per 1 USD (e.g. 1.38)")
    p.add_argument("--supplier-shipping", type=float, default=0.0)
    p.add_argument("--shipping-charged", type=float, default=0.0)
    p.add_argument("--province", default="ON", choices=sorted(GST_HST_RATES))
    p.add_argument("--collect-tax", action="store_true", help="you are registered for GST/HST")
    p.add_argument("--payment-rate", type=float, default=0.029)
    p.add_argument("--payment-fixed", type=float, default=0.30)
    p.add_argument("--third-party-fee-rate", type=float, default=0.0)
    p.add_argument("--refund-rate", type=float, default=0.04)
    p.add_argument("--app-fees-per-order", type=float, default=0.0)
    p.add_argument("--cpa", type=float, default=None, help="ad cost per acquisition (per order)")
    p.add_argument("--orders-per-month", type=int, default=0)
    p.add_argument("--fixed-monthly", type=float, default=0.0, help="Shopify plan + apps + domain, per month")
    p.add_argument("--target-profit", type=float, default=None,
                   help="with --cpa, suggest the price needed for this profit per order")
    a = p.parse_args(argv)

    cost, ship = a.cost, a.supplier_shipping
    if a.usd_rate:
        cost, ship = cost * a.usd_rate, ship * a.usd_rate

    i = Inputs(
        price=a.price, cost=cost, supplier_shipping=ship, shipping_charged=a.shipping_charged,
        province=a.province, collect_tax=a.collect_tax, payment_rate=a.payment_rate,
        payment_fixed=a.payment_fixed, third_party_fee_rate=a.third_party_fee_rate,
        refund_rate=a.refund_rate, app_fees_per_order=a.app_fees_per_order, cpa=a.cpa,
        orders_per_month=a.orders_per_month, fixed_monthly=a.fixed_monthly,
    )
    print(report(i, calculate(i)))
    if a.target_profit is not None:
        if a.cpa is None:
            p.error("--target-profit needs --cpa")
        print(f"\nSuggested price for {_money(a.target_profit)} profit/order at CPA {_money(a.cpa)}: "
              f"{_money(suggest_price(i, a.target_profit, a.cpa))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
