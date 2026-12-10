---
name: consumer-claim
description: >-
  Work a warranty, refund, recall, or goodwill claim on something the user already bought, from
  proof of purchase to a sendable letter, follow-ups, and escalation. Use when a purchase broke,
  arrived defective, or wasn't as described (even if the user never says "warranty"), or when
  they ask "is this covered?", "help me get a refund or replacement", "file a warranty claim", or
  "they denied my claim, what now?". Not for deciding what to buy, cancelling a subscription, or
  disputes that are already in court.
---

# Consumer Claim

A claim succeeds or fails on two things:

- **Proof:** can the user show what they bought, when, and that it's covered or defective?
- **Framing:** does the ask match their actual standing? Entitlement when in warranty, goodwill
  when out of it.

This skill's job is to find the records, get the terms right, and write an ask that lands. Don't
improvise any of it from memory.

## The Arc

1. **Locate proof of purchase:** order number, date, price, payment method, seller contact.
2. **Determine coverage:** in warranty? Component or extended coverage? Recall? Legal rights?
3. **Pick the angle:** entitlement or goodwill. They are different letters.
4. **Draft the outreach:** right channel, order number, proof and photos attached, right tone.
5. **Track and escalate:** record the claim, set a follow-up date, know the next rung.
6. **Log the outcome:** write the result back to the claim record.

Work the steps in order. A great letter with the wrong warranty read, or a strong claim with no
order number, gets denied.

---

## Step 1: Locate the Proof of Purchase

Search the user's own records before asking them for a receipt. Ask the user where they keep
things if you don't know, then search those places. Typical sources, richest first:

- **A household records folder or spreadsheet,** if the user keeps one (warranty packets, manuals,
  serial numbers).
- **Email.** Order confirmations, shipping notices, receipts, earlier support tickets. Search by
  seller, product name, model number, and order number. If the user has more than one email
  account, search each one.
- **The retailer's order history.** Most large retailers let you download it or view it online.
- **Card or bank statements.** The authoritative record of what was charged, when, and to which
  card. Use it to prove payment when the email shows only an order, and later to confirm a refund
  posted.
- **Earlier claims on this same item.** Search explicitly for past case numbers, return
  authorizations, or goodwill exceptions. A prior exception reframes the ask ("you replaced this
  part for me in 2024"), and an open case changes what's owed. This is often the biggest lever,
  and it's the easiest to skip.

Capture the results in the claim record (`assets/claim-record-template.md`): item (model and
serial), seller and contact, order number, purchase and delivery dates, price, payment method,
and where each proof file lives.

**If something isn't found, say what you searched.** "No receipt found in email (searched
'<seller>' and '<model>' in both accounts) or in the card statements for March to May" is
useful. "No receipt exists" is a guess. Never fabricate an order number, serial, price, or date.

## Step 2: Determine Coverage

Get the actual terms; the angle in Step 3 depends on them.

- **Find the warranty or return policy** on the manufacturer's or retailer's site, or in the
  manual. Record the link and the date you read it. Terms change: if the purchase was a while
  ago, the version in force on the purchase date is the one that counts. An archived copy (for
  example, from the Internet Archive's Wayback Machine) can show what the page said then.
- **Establish:** the base term and its start date, any component or extended coverage that
  outlives the base term, whether coverage transfers to a second owner, and the exclusions
  (the denial language they'll use: "normal wear," "misuse," "improper installation").
- **Check the payment card's benefits.** Some credit cards extend the manufacturer's warranty or
  add purchase protection for items bought with them. If the card's benefit terms cover the item,
  that's a second claim path when the manufacturer's term has run out.
- **Anchor dates to purchase or delivery by default, not registration.** Registering a product
  later usually doesn't move the warranty start. Read the terms for exceptions: some warranties
  (often HVAC and other installed equipment) start at installation, and some offer a longer term
  only if the product was registered within a set time.
- **Compute the standing honestly:** in warranty, out of warranty, or out of the base term but
  covered by a component term. State the expiry date. If you couldn't read the terms, the
  standing is "unknown," not "out of warranty."
- **Check recalls.** Search the official recall database for the product's country and type by
  model number. In the US: [CPSC recalls](https://www.cpsc.gov/Recalls) for consumer products,
  [NHTSA recalls](https://www.nhtsa.gov/recalls) for vehicles, car seats, and tires, and
  [FDA recalls](https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts) for food,
  drugs, and devices. Record "no recall found in <database>, searched <date> by <model>," or
  "recall: not checked." Never write "no recall" without a search behind it. A recall means a
  free remedy and a clean opening line.
- **Note any legal rights** the user mentions or that obviously apply (a statutory return window,
  an implied warranty, a class-action settlement). Mark each one verified (with a primary source)
  or unverified. Don't cite an unverified rule in the letter.

## Step 3: Pick the Angle

This is the highest-leverage decision. An ask that doesn't match the user's standing backfires.

- **In warranty: entitlement, politely specific.** Name the coverage, the order number, and the
  defect; ask for the remedy the warranty promises. Confident, not aggressive.
- **Out of the base term but component-covered: cite the specific component term.** "The one-year
  warranty has expired, but the compressor carries a ten-year parts warranty, and this is a
  compressor failure." Still entitlement, just narrower.
- **Out of the written warranty: goodwill plus defect framing, not warranty entitlement.** Don't
  claim the expired written warranty. (A separate legal right, such as an implied warranty or the
  card route in Step 5, is a different basis: cite it only once it's verified, and usually only
  after the goodwill ask fails.) Lead with: a satisfied
  customer, what failed, why it reads as a materials or construction defect rather than normal
  wear, and "what can you do?" (a repair, a replacement part, a partial credit). Don't demand.
  The leverage is the seller's reputation and the fact that genuine defects reflect on them.
- **Recall or settlement: cite it directly** and ask for the published remedy.

Match the channel and tone to the seller. A small business usually responds to warmth and a fair,
modest ask. A large manufacturer usually responds to the model number, serial, order number, and
the exact coverage clause.

## Step 4: Draft the Outreach

Write a letter the user can send as written. Scaffolds for both angles are in
`assets/outreach-email-skeleton.md`.

- **Subject:** `<Product> (<model>) <issue>: Order #<number>`
- **Open** with the order context: what, when, and (if true) that they've been happy with it.
- **State the issue** plainly, and refer to the attached photos.
- **Make the ask** that matches the Step 3 angle.
- **Close** with the proof attached, a contact block, and the order number.

Keep it human and specific: no "I hope this email finds you well," no inflated lists. Tell the
user exactly what to attach and where those files are. If photos are needed and not yet taken,
list the shots; the close-up of the defect is the one that carries the claim. Attach evidence
rather than offering it "on request," which only adds a round trip.

**Before sending a claim that matters** (a large amount, a second attempt after a denial, or any
letter that mentions legal rights), run the `counterparty-desk` agent on the draft
(`dispute-kit:counterparty-desk` when installed as a plugin). It reads the
letter as the seller's claims desk would and flags lines that could cost the user money.

## Step 5: Track and Escalate

A claim is a small project, not a single email. Keep the claim record open as a working file.

- **Record:** what was sent, the date, and a follow-up date. Sellers go quiet; a polite nudge
  after 7 to 10 days is normal. If the user keeps a reminder app or calendar, put the follow-up
  date there.
- **Watch for deadlines that run while you wait.** In the US, a *written* card billing-error
  notice is due within 60 days after the charge appeared on the statement; a phone call alone
  doesn't preserve the right
  ([CFPB](https://www.consumerfinance.gov/ask-cfpb/how-do-i-dispute-a-charge-on-my-credit-card-bill-en-61/)).
  Statutory return windows and warranty expiry dates can also pass during a slow exchange. Put
  the earliest one in the claim record.
- **The 60-day window is not the only card route.** For defective goods or services bought with a
  US credit card, Regulation Z §1026.12(c) lets the cardholder assert against the card issuer the
  same claims and defenses they have against the seller
  ([12 CFR 1026.12](https://www.consumerfinance.gov/rules-policy/regulations/1026/12/)). Its text
  sets no 60-day window. The conditions:
  - The user made a good-faith attempt to resolve it with the seller first (no special
    procedure; they don't have to go to the manufacturer).
  - The purchase was over $50 and made in the same state as the cardholder's current designated
    address or within 100 miles of it (where an online or phone order "occurs" is a question of
    state law). Both limits are waived when the seller is the card issuer, controls it, is
    controlled by it or under common control with it, is a franchised dealer in the issuer's
    products or services, or got the order through a mail solicitation the issuer made or took
    part in.
  - It covers only the amount of credit outstanding for that purchase when the user first notifies
    the issuer or seller. For this right, payments and credits count first against amounts other
    than the disputed purchase (official comment 12(c)-4), so a carried balance can leave the
    purchase outstanding even after months of payments. Ask the issuer for the figure. A user who
    has already paid the disputed amount loses this right (official comment 12(c)-1).
  - It applies to credit cards, not debit cards, and the underlying claim (for example, an implied
    warranty) must be valid under state law.

  So for an older purchase, don't tell the user the card route is closed because 60 days have
  passed. Check whether any of that purchase is still unpaid on the card. If it is, this route is
  open; if the user pays in full every month, it's probably paid and this right won't help (some
  issuers still take the dispute voluntarily, so it costs little to ask).
- **Escalation ladder** (one rung at a time, always polite): (1) a follow-up email; (2) phone the
  claim line and get a case number; (3) ask for a supervisor or escalations team; (4) the card
  issuer: a billing-error dispute inside the 60-day window, or a §1026.12(c) claim if the
  conditions above hold; (5) a complaint to the relevant regulator or consumer agency, or the
  Better Business Bureau where the business cares about its rating; (6) a fair, factual public
  review; (7) small claims court, or the settlement administrator for a class-action-eligible
  item. Most claims resolve at rung 1 or 2.

This is not legal advice. For anything that involves a court filing, a release, or a large sum,
suggest the user check the rules for their jurisdiction or talk to a professional.

## Step 6: Log the Outcome

When it resolves, write the result into the claim record and wherever the user keeps records for
the item: what was asked, what was granted, any reference number, and the date. That makes the
next claim faster, and a granted goodwill exception becomes evidence for the next one.

---

## Files

- `assets/claim-record-template.md`: the per-claim tracking record (proof, coverage, angle,
  outreach log, escalation, outcome).
- `assets/outreach-email-skeleton.md`: letter scaffolds for the entitlement and goodwill angles.
- `references/source-search-recipes.md`: where proof of purchase usually lives and how to search
  it, plus the warranty-research checklist for Step 2.

## Principles

- **Proof before prose.** Find the order number and the charge first; the letter is easy after.
- **Match the ask to the standing.** Entitlement when covered, goodwill when not. Mixing them up
  is the most common way to get denied or to leave money on the table.
- **Anchor warranty dates to purchase, delivery, or installation as the terms say, not to a later
  registration.**
- **"Not found" and "not checked" are different results.** Report which one you have.
- **Never fabricate** an order number, serial, price, warranty term, or legal rule.
