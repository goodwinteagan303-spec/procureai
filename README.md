# Northbound: a Canadian dropshipping store kit for Shopify

Everything needed to launch a Shopify dropshipping store aimed at Canadian shoppers:

| Path | What it is |
|---|---|
| [`theme/`](theme) | A Shopify Online Store 2.0 theme ready to upload, built for conversion and for Canada |
| [`tools/profit_calculator.py`](tools/profit_calculator.py) | Unit-economics calculator (CAD, GST/HST, Shopify fees, refunds, break-even ad cost) |
| [`docs/LAUNCH_PLAYBOOK.md`](docs/LAUNCH_PLAYBOOK.md) | Step-by-step plan: niche, products, suppliers, setup, ads, email, automation |
| [`docs/CANADA_COMPLIANCE.md`](docs/CANADA_COMPLIANCE.md) | GST/HST, customs, Competition Act, CASL, privacy, Quebec French, product safety |

> **Honest expectations:** nothing here guarantees income. Most dropshipping stores lose money, and
> none are passive at the start. This kit removes the technical work and the common Canadian
> mistakes. Finding a profitable product and marketing it is still the job. Start with the playbook.

## Quick start

```bash
# 1. Check a product's numbers before spending on ads
python3 tools/profit_calculator.py --price 44.99 --cost 9 --usd-rate 1.38 \
  --supplier-shipping 5 --cpa 15 --orders-per-month 100 --fixed-monthly 95

# 2. Build the theme zip
./scripts/package-theme.sh        # -> dist/northbound-theme.zip
```

Then in Shopify admin: **Online Store → Themes → Add theme → Upload zip file**, then **Customize**.
Or use the Shopify CLI: `cd theme && shopify theme dev` (preview) / `shopify theme push --unpublished`.

## Theme features

- **Built for Canada:** prices shown with the currency code ("$29.99 CAD"), GST/HST notes on product
  and cart pages, complete **English and French** interface text, a country and language selector
  driven by Shopify Markets, and delivery dates estimated in business days.
- **Conversion basics:** sticky header, rotating announcement bar, free-shipping progress bar,
  add-to-cart without a page reload with a cart count, express checkout buttons (Shop Pay, Apple Pay,
  Google Pay), trust badges, product and home FAQ with FAQ structured data, savings badge, and a
  hover image on product cards.
- **Product page:** image, video and 3D gallery, pill-style variant picker that greys out
  unavailable options, quantity stepper, delivery estimate, collapsible shipping and returns tabs,
  review stars from any app that writes the standard `reviews.rating` metafield, `@app` block
  support, and Product structured data.
- **Compliance built in:** an email signup consent statement for Canada's anti-spam law (CASL), the
  testimonials section turned off until you have real reviews, and admin hints warning against
  misleading shipping or "Canadian" claims.
- **Fast:** system fonts, no jQuery and no frameworks. One CSS file and one deferred JS file;
  responsive images throughout.
- **Templates:** home, product, collection, collections list, cart, page, contact page, search,
  blog, article, 404, password and gift card. Customer account pages are handled by Shopify's
  (new) customer accounts.

Validated with Shopify's official `theme-check` linter (0 offenses).

## Development

```bash
python3 -m unittest discover -s tests -t .     # calculator tests
npx @shopify/cli theme check --path theme      # theme lint
```
