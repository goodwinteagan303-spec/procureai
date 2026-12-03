# Launch playbook: a Canadian Shopify dropshipping store

## Read this first

No store is guaranteed to make money, and dropshipping is not passive at the start. Most new stores
lose money, usually because:

- the product has thin margins once ad costs are counted,
- shipping is slow, which leads to refunds and chargebacks,
- the store looks like a thousand others selling the same item.

A store **can** become *mostly* hands-off (roughly 3–8 hours a week). That only happens after you've
found a product that sells profitably and automated the work around it. Plan on 3–6 months of active
work and a **testing budget of $1,000–$3,000 CAD** you can afford to lose.

This playbook is built to cut those odds of failure. It can't remove them.

---

## Phase 0: Decide before you spend (week 1)

### 1. Pick a niche, not a product

A niche gives you repeat customers, email subscribers and several products to test. A single
"winning product" is gone the moment competitors copy it.

Good niches for Canada share three traits: a **Canadian-specific need**, an **enthusiast audience**
and **light, unbreakable products**.

| Niche idea | Canadian angle | Peak season |
|---|---|---|
| Winter driving & cold-weather gear (ice scrapers, traction aids, heated insoles) | Long winters everywhere | Oct–Feb |
| Cottage, camping & dock life | Cottage culture in ON/QC/BC | Apr–Aug |
| Ice fishing & hunting accessories | Huge hobby base on the Prairies, in ON and in QC | Nov–Mar / Sep–Nov |
| Dog gear for cold climates (boots, coats, paw balm) | Pet ownership plus salted sidewalks | Oct–Mar |
| Small-space home organisation | Condo living in Toronto/Vancouver/Montréal | Year-round |
| Hockey training aids (non-protective) | Self-explanatory | Aug–Mar |

Seasonal niches sell hard and then go quiet, so pair one with a year-round niche or plan a second
seasonal line (winter + cottage covers most of the year).

### 2. Product scorecard (keep products scoring 7+/10)

Score each 0–1:

1. Solves a clear problem or creates a "wow" in a 5-second video
2. Sells for **$30–$90 CAD** (enough for ads, low enough for impulse buys)
3. Landed cost (product + shipping) is **under one third of the price**
4. Light (under 1 kg) and not fragile
5. Supplier stock ships from **Canada or the US**, delivered in 10 business days or less
6. No sizing headaches (or a simple size chart)
7. Not sold for less at Canadian Tire, Walmart.ca or Amazon.ca with Prime shipping
8. Easy to bundle or upsell (2-packs, accessories)
9. Doesn't need certification you can't verify (see "Never sell" below)
10. You can make or get original photos and video

### 3. Never sell these as a beginner

- **Uncertified electrical items.** Anything that plugs into a wall needs a CSA, cUL or cETL mark
  to be sold in Canada. Many cheap gadgets lack one.
- **Children's products and toys** (strict rules on lead, small parts and labelling), **cosmetics**
  (these must be notified to Health Canada), and **supplements** (need a Natural Product Number).
- **Prohibited weapons.** Pepper spray meant for people, brass knuckles and switchblades are
  prohibited in Canada.
- **Knock-offs or anything using a brand's name or logo.** Shopify takes these stores down, and
  payouts get frozen.
- Heavy, bulky or fragile items: shipping kills the margin and breakage kills refunds.

### 4. Run the numbers before ads

```bash
python3 tools/profit_calculator.py --price 44.99 --cost 9 --usd-rate 1.38 \
  --supplier-shipping 5 --cpa 15 --orders-per-month 100 --fixed-monthly 95 --target-profit 8
```

Rules of thumb:

- **Break-even CPA** is the most you can pay in ads per order. If you don't believe you can
  acquire customers well below it, drop the product.
- Aim for a **margin before ads of 50% or more** and a **break-even ROAS of 2.0 or less**.
- Raise average order value (AOV) with bundles ("2 for $69.99"), a free-shipping threshold set just
  above one item's price, and post-purchase upsells.

---

## Phase 1: Build the store (weeks 1–2)

### Accounts and setup

1. **Shopify account.** Start on the Basic plan. Set store currency to **CAD** and store address to
   your Canadian address.
2. **Domain.** Buy a `.ca` domain if your brand name is available as one. You must be Canadian
   or have a Canadian presence; Canadians trust `.ca`.
3. **Shopify Payments.** Use it to avoid Shopify's extra transaction fee on third-party gateways.
   Turn on Shop Pay, Apple Pay and Google Pay.
4. **Markets.** Primary market Canada. Add English **and French** (Settings → Languages); you can
   use the free *Translate & Adapt* app to translate content. The theme already ships with full
   French interface text.
5. **Taxes** (Settings → Taxes and duties). See [CANADA_COMPLIANCE.md](CANADA_COMPLIANCE.md).
   Under $30k in sales you can stay a small supplier, but registering early lets you claim back the
   GST/HST you pay on business expenses.

### Install this theme

```bash
./scripts/package-theme.sh            # creates dist/northbound-theme.zip
```

Then Shopify admin → **Online Store → Themes → Add theme → Upload zip file** →
`dist/northbound-theme.zip` → **Customize**.

Or with the Shopify CLI: `cd theme && shopify theme push --unpublished`.

In the theme editor:

- **Header:** upload your logo and pick your main menu.
- **Theme settings → Prices & cart:** set the free-shipping threshold to match your shipping
  rates exactly.
- **Home page:** hero image (lifestyle photo of the product in use), featured collection and FAQ.
  Replace every placeholder and only promise what you actually deliver.
- **Product template → Delivery estimate:** set the supplier's real handling time plus carrier
  days, and add a buffer.
- **Testimonials:** this section is turned off by default. Turn it on only once you have *real*
  reviews, or better, install a reviews app (Judge.me's free tier works). The theme's star-rating
  block reads the standard `reviews.rating` metafield those apps write.

### Supplier apps

Pick suppliers with **Canadian or US warehouses**. Shipping from China takes 2–4 weeks to Canada and
drives refunds and chargebacks. Options to evaluate (check current warehouse locations and fees
yourself, as they change):

- **Spocket / Syncee:** marketplaces with filters for US- and Canada-based suppliers.
- **CJdropshipping / Zendrop:** cheaper; use their **US warehouse** stock, not China stock.
- **Print-on-demand** (Printify, Printful, Gelato): pick print providers located in Canada where
  available. Margins are lower, but there's no inventory risk and the designs are original.
- **Canadian wholesalers who dropship.** Email small Canadian brands in your niche and ask.
  They're slower to set up but give you a real moat and genuinely Canadian shipping.

**Always order samples to your own address first.** Check quality, packaging, real delivery time,
and whether there's a supplier invoice or Chinese branding in the box.

### Pages every store needs (Canadian consumers and payment processors check)

- **Shipping policy:** processing time, delivery estimates by region (the North and remote areas
  are slower) and carriers.
- **Refund policy:** 30 days is the norm. Say who pays return shipping. Many dropship stores offer
  "keep it, here's a refund" on low-cost items, since return shipping to an overseas supplier costs
  more than the item.
- **Privacy policy** (PIPEDA; Quebec's Law 25 if you sell to Quebec), **Terms of service** and a
  **Contact page** (`page.contact` template included) with a real email address.
- **About page:** your real story.

Shopify can generate policy templates (Settings → Policies). Edit them to match what you actually do.

---

## Phase 2: Test products (weeks 3–8)

### Organic first (free)

Post 1–3 short videos a day on TikTok, Instagram Reels and YouTube Shorts: the product solving the
problem, with no store link in the first second. Videos that go viral tell you which products have
demand before you pay for ads.

### Paid testing

- **Meta (Facebook/Instagram) ads**, Canada-only targeting. Use a broad audience with Advantage+ and
  let the creative do the targeting.
- Budget per product test: about **$30–50 CAD/day for 3–5 days** with 3–5 different video ads.
- **Kill rule:** if spend reaches 1.5× your break-even CPA with no purchase, turn it off.
  If CPA is under break-even, scale the budget by roughly 20% every 2–3 days.
- **Google Shopping** via the *Google & YouTube* app: free listings plus Performance Max once the
  product is proven. Shoppers searching for a product often buy at higher margins.

Expect most products you test to fail. That's normal; each test is buying information.

### Email (your highest-margin channel)

Use Shopify Email or Klaviyo. Turn on these flows:

1. **Welcome series** (the theme's signup offers 10% off): 3 emails over 5 days.
2. **Abandoned checkout:** at 1 hour, 24 hours and 72 hours.
3. **Post-purchase:** shipping update, how-to-use tips, review request at delivery plus 7 days.
4. **Win-back:** 60 days after purchase, with your seasonal line.

Every email must identify you, include a mailing address and have a working unsubscribe link.
That's CASL (see the compliance doc).

---

## Phase 3: Make it as hands-off as possible (month 3 onwards)

Once one product is profitable, automate the busywork:

| Task | How to automate | Your remaining time |
|---|---|---|
| Fulfilment | Supplier app auto-fulfil and auto-sync tracking | Check exceptions weekly |
| Customer emails | Help-centre FAQ, order-tracking page, canned replies; later a virtual assistant (~$5–10 USD/hr) | 1–2 hrs/week |
| Marketing | Email flows (always on); ads on automated rules | 1–3 hrs/week reviewing |
| Fraud and chargebacks | Shopify fraud analysis plus Shopify Flow to hold high-risk orders | Minutes per dispute |
| Bookkeeping | Shopify and payout exports into accounting software (Wave, QuickBooks) | 1 hr/month |
| New product tests | Batch monthly | A few hours/month |

That's the realistic version of "passive": a small business you supervise, not one you ignore.
Stores that are fully ignored decline as ads fatigue and competitors copy the product.

---

## Monthly health check

- [ ] Margin before ads is still 50% or more (supplier prices creep up; recheck with the calculator)
- [ ] Blended CPA is below break-even (total ad spend ÷ total orders, not just what the ad platform reports)
- [ ] Refund and chargeback rate is under 5% (above 1% chargebacks puts your Shopify Payments account at risk)
- [ ] Average delivery time matches what the product page promises
- [ ] GST/HST: are your total sales approaching $30k over 4 quarters? Register in time.
- [ ] Set aside about 25–30% of profit for income tax
