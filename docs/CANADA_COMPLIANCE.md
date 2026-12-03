# Canadian compliance checklist for a dropshipping store

This is a practical summary, **not legal or tax advice**. Rules and thresholds change, so confirm
each item with the CRA, your province, or an accountant before relying on it. Rates are as known in
late 2026.

## 1. Business registration and income tax

- **Sole proprietor** is the simplest start. Profit is reported on form **T2125** with your personal
  return. Consider incorporating once profit is steady and significant; ask an accountant.
- Get a **CRA Business Number** (free) when you register for GST/HST or hire anyone.
- A provincial business name registration is needed if you operate under a name other than your own
  (rules vary by province).
- Keep records (invoices, supplier receipts, ad invoices, payouts) for **6 years**.
- Set aside about 25–30% of profit for income tax. Nothing is withheld for you.

## 2. Sales tax (GST/HST, PST, QST)

**Small supplier rule.** You don't have to register for GST/HST until your worldwide taxable sales
exceed **$30,000 in any four consecutive calendar quarters**. Once you cross it, you must register
and start charging tax.

Voluntary early registration lets you claim back the GST/HST you pay on business expenses (input
tax credits). The trade-off is that you must charge tax from day one.

Once registered, you charge tax based on **where the customer is**:

| Province/territory | Rate you charge as a GST/HST registrant |
|---|---|
| ON | 13% HST |
| NS | 14% HST |
| NB, NL, PE | 15% HST |
| AB, BC, MB, SK, QC, NT, NU, YT | 5% GST |

Provincial sales taxes are **separate registrations**: BC PST 7%, Manitoba RST 7%, Saskatchewan
PST 6%, Quebec QST 9.975%. Several provinces now require out-of-province online sellers to
register once they pass a sales threshold into that province. Quebec's simplified QST
registration, for example, applies above $30k of sales to Quebec consumers. Check each province
you sell into as your volume grows.

In Shopify (Settings → Taxes and duties → Canada), enter your registration numbers; Shopify
calculates tax at checkout. The theme's product and cart pages show "GST/HST calculated at checkout".

## 3. Customs and duties: why supplier location matters

If your supplier ships from outside Canada, **your customer is the importer**. They may get a bill
for GST/HST and duty at the door, plus a courier brokerage fee. Many refuse the parcel and file a
chargeback.

- **From the US or Mexico by courier** (CUSMA): no duty up to **$150 CAD** and no tax up to **$40 CAD**.
- **From anywhere else**, such as China: tax and duty can apply above **$20 CAD**.
- Canada–US tariffs changed repeatedly during 2025. Check the CBSA's current rules for your product
  category before using US-warehouse suppliers.

**Best practice:** use Canadian-warehouse suppliers, or suppliers who ship "delivered duty paid"
(DDP). Say clearly in your shipping policy whether duties can apply. **Never** claim "no duties"
or "ships from Canada" unless it's true.

## 4. Advertising and consumer protection (Competition Act)

- **No fake reviews or testimonials**, including "sample" ones left on a live store. The theme's
  testimonials section ships turned off for this reason.
- **No drip pricing.** The advertised price must include all mandatory fees except sales tax.
- **No fake "was" prices or countdown timers.** A compare-at price must be a real price the item
  genuinely sold at for a substantial period, or a real prevailing market price.
- **"Made in Canada" / "Product of Canada" claims** have strict Competition Bureau and CFIA
  guidelines. A dropshipped import is not Canadian-made. "Canadian-owned" is fine if true.
- **Environmental claims** ("eco-friendly", "sustainable") must be backed by testing or recognised
  methods under the 2024 amendments.
- **Provincial consumer protection acts** (Ontario, Quebec, BC, Alberta and others) set rules for
  internet sales. You must disclose your business name, address and contact details, total price,
  delivery date and refund policy before purchase. Customers may cancel if delivery is more than
  30 days late in several provinces. Shopify checkout plus accurate policies cover most of this.

## 5. Email marketing (CASL)

Canada's Anti-Spam Legislation applies to every commercial email or SMS. Penalties go up to
$10 million per violation for businesses.

- **Consent.** Express consent (a newsletter signup) is the safe default. A purchase gives *implied*
  consent for 2 years only. The theme's signup form includes an editable consent statement.
- **Identification.** Every message must name your business and give a mailing address plus email
  or phone or web contact.
- **Unsubscribe.** It must work, be free, and be processed within 10 business days. Shopify Email
  and Klaviyo handle this.
- Never buy email lists.

## 6. Privacy

- **PIPEDA** (federal) applies to customer data collected in commercial activity. You need a
  privacy policy that explains what you collect and why, and you must keep data secure.
- **Quebec's Law 25** (if you sell to Quebec): name a person responsible for personal information,
  publish their contact details, and get consent for non-essential cookies and tracking. Use
  Shopify's Customer Privacy / cookie banner settings.

## 7. Language (Quebec)

Quebec's **Charter of the French Language** (as amended by Bill 96) requires businesses selling to
Quebec consumers to make their website, product information, contracts and invoices available in
French, at least as prominently as any other language. Product packaging and labels have their own
rules.

This theme includes complete French interface translations (`theme/locales/fr.json`). Add French
in Settings → Languages, and translate product and page content with *Translate & Adapt* or a
human translator. Machine translation alone often reads poorly to Quebec shoppers.

## 8. Product safety

- **Canada Consumer Product Safety Act:** don't sell products that are dangerous, recalled or
  banned. Check Health Canada's recalls database for your products.
- **Electrical products** must carry a recognised certification mark (CSA, cUL, cETL, etc.).
- **Children's products, toys, cribs, car seats, cosmetics and natural health products** have
  specific regulations. Avoid them as a dropshipper unless you can verify compliance documents.
- **Textile labelling:** apparel and textiles must show fibre content in English and French plus a
  CA identification number or dealer name and address.

## 9. Payments and chargebacks

- Shopify Payments monitors chargeback rates. Staying under about 1% keeps your account healthy.
- Most dropshipping chargebacks are "item not received". Prevent them with accurate delivery
  estimates (set them in the theme's Delivery estimate block), tracking numbers, and fast replies.
