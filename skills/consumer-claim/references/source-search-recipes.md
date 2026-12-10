# Source-Search Recipes

Search patterns for **Step 1 (proof of purchase)** and **Step 2 (warranty research)**. Start
with the cheapest, richest source and stop once you have the order number, date, price, payment
method, and seller contact. Record every source you searched, including the ones that came up
empty.

## Email

Use whatever email access you have in this session (a connector, a command-line client, or the
user pasting results). Search terms that work, roughly in order:

- The order number, if the user has it.
- The seller's name or sending domain, plus words like `order`, `receipt`, `invoice`, `shipped`.
- The model number (more precise than the product name).
- For earlier claims: the seller's name plus `case`, `ticket`, `RMA`, `return authorization`,
  `replacement`.

Search every email account the user has. Receipts often go to an old or secondary address, and a
household member sometimes forwards them.

## Retailer Order History

Most large retailers show order history in the account page and some offer a downloadable export
(often in privacy or data-request settings). If the user has an export on disk, search it as a
file instead of browsing:

```bash
grep -i "<model or product>" /path/to/order-history-export.csv
```

## Card and Bank Statements

The authoritative record of what was charged, when, and to which card. Search exported statements
for the seller name and the amount. Seller names on statements are often abbreviated or use a
parent company's name, so search for a short fragment.

```bash
grep -i "<seller fragment>" /path/to/statements/*.csv
```

## Household Records

If the user keeps a warranty folder, a home-inventory spreadsheet, or scanned manuals, search those
for the model and serial. These often hold the serial number, which email rarely does.

## Step 2: Warranty Research Checklist

1. Check the user's records first. They may already hold the expiry, a component term, or an
   earlier claim.
2. Read the live policy page (the manufacturer's "warranty," "returns," or "support" page) and
   record the link and the date. If the purchase was a while ago, check an archived copy from
   around the purchase date as well; the terms in force then are the ones that apply.
3. Establish:
   - the base term and its start date (usually purchase or delivery; check for installation-date or
     registration-required terms);
   - component or extended coverage that outlives the base term;
   - transferability (a second owner often isn't covered);
   - exclusions and denial language ("normal wear," "misuse," "improper installation").
4. Search the official recall database for the country and product type by model number, and
   record the result with the date. Also search `<brand> <model> recall` and
   `<brand> <model> class action settlement` on the web.

## Gotchas

- Registration usually doesn't start the warranty; purchase or delivery does. Exceptions exist:
  some installed equipment (often HVAC) starts at installation, and some longer terms require
  registration within a set time. Read the terms.
- Items that came with a house or a car often have no separate receipt. Proof of purchase is then
  the closing or sale documents, and many manufacturers accept that.
- A missing result is "not found in <sources>," never "doesn't exist."
