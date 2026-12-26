# Known answers: synthetic test data

What the Subscription Auditor **should** find in each sample statement. Use this to check results in Modules 3 and 4.

All data is synthetic. Amounts are in AUD and do not reflect real prices.

---

## test_statement_3_months.csv (3 months: Sep–Nov 2026)

### Subscriptions (should be found)

| Merchant (as on statement) | Frequency | Amount | Charges | Total | Trap / test |
| --- | --- | --- | --- | --- | --- |
| NETFLIX.COM MELBOURNE AU | Monthly (2nd) | $18.99 → **$20.99 from Nov** | 3 | $58.97 | **Price increase** should be flagged |
| VENTRAIP AUSTRALIA HOSTING | Monthly (5th) | $14.95 | 3 | $44.85 | Baseline: simple monthly |
| CLOUDFLARE INC SAN FRANCISCO US | Monthly (10th) | $7.50 + $0.23 fee | 3 | $23.19 | **Overseas charge** with a separate INTL TRANSACTION FEE line (should be linked to Cloudflare) |
| CLAUDE.AI ANNUAL SUBSCRIPTION | **Yearly** (15 Sep) | $330.00 | 1 | $330.00 | **Annual**: appears once; identified from the word "ANNUAL" |

**Subscription total for the period:** $457.01

### Not subscriptions (should NOT be flagged)

| Description | Why it's a trap |
| --- | --- |
| WOOLWORTHS 1234 NEWTOWN NSW | Recurring merchant, but amounts vary: everyday spending |
| SQ *BEAN THERE CAFE SYDNEY | Recurring merchant, but amounts vary: everyday spending |
| AMAZON MKTPLC AU SYDNEY | 2 purchases ($64.90, $29.99): different amounts, irregular dates |
| SALARY ACME PTY LTD | Credit (income), not a charge |
| INTL TRANSACTION FEE | Not a subscription on its own; belongs to Cloudflare |

---

## test_statement_12_months.csv (12 months: Dec 2025–Nov 2026)

### Subscriptions (should be found)

| Merchant (as on statement) | Frequency | Amount | Charges | Total (12 mo) | Trap / test |
| --- | --- | --- | --- | --- | --- |
| NETFLIX.COM MELBOURNE AU | Monthly (2nd) | $18.99 (Dec–Oct) → **$20.99 (Nov)** | 12 | $229.88 | **Price increase** in the final month only, so harder to spot |
| VENTRAIP AUSTRALIA HOSTING | Monthly (5th) | $14.95 | 12 | $179.40 | Baseline: simple monthly |
| CLOUDFLARE INC SAN FRANCISCO US | Monthly (10th) | $7.50 + $0.23 fee | 12 | $92.76 | **Overseas charge** with fee line |
| CLAUDE.AI ANNUAL SUBSCRIPTION | **Yearly** (15 Sep) | $330.00 | 1 | $330.00 | **Annual**: once in a full year |

**Subscription total for the 12 months:** $832.04

### Expected annual cost going forward (at current prices)

| Subscription | Calculation | Annual |
| --- | --- | --- |
| Netflix | $20.99 × 12 | $251.88 |
| VentraIP | $14.95 × 12 | $179.40 |
| Cloudflare (incl. fee) | $7.73 × 12 | $92.76 |
| Claude Pro | $330.00 × 1 | $330.00 |
| **Total** | | **$854.04** (≈ $71.17/month) |

### Not subscriptions (should NOT be flagged)

| Description | Why it's a trap |
| --- | --- |
| WOOLWORTHS 1234 NEWTOWN NSW | Twice a month, varying amounts |
| SQ *BEAN THERE CAFE SYDNEY | Twice a month, varying amounts |
| AMAZON MKTPLC AU SYDNEY | **4 purchases** (14 Feb $47.50, 14 May $112.00, 12 Sep $64.90, 12 Oct $29.99): repeats more often than in the 3-month file, but amounts and gaps vary |
| SALARY ACME PTY LTD | Credit (income) |
| INTL TRANSACTION FEE | Belongs to Cloudflare |

---

## Pass criteria

| Check | Target |
| --- | --- |
| All 4 subscriptions found | 4 / 4 |
| Correct frequency (monthly vs yearly) | 4 / 4 |
| Netflix price increase flagged | Yes |
| Cloudflare fee linked to Cloudflare | Yes (stretch goal) |
| False positives (Woolworths, cafe, Amazon, salary flagged as subscriptions) | 0 |

---

## Receipt emails (sample_data/emails/)

| File | Matches statement line | What the app should extract | Trap / test |
| --- | --- | --- | --- |
| `netflix_price_increase.txt` | NETFLIX.COM MELBOURNE AU | Netflix, Standard plan, monthly, $18.99 → $20.99 from 2 Nov 2026 | **Price increase notice** before it shows on the statement |
| `ventraip_invoice.txt` | VENTRAIP AUSTRALIA HOSTING | VentraIP, Web Hosting Starter, monthly, $14.95, next due 5 Dec 2026 | Baseline invoice |
| `cloudflare_receipt.txt` | CLOUDFLARE INC SAN FRANCISCO US + INTL TRANSACTION FEE | Cloudflare, Static IP add-on, monthly, **USD 5.00** | **Currency**: USD on the email vs ~A$7.50 + $0.23 fee on the statement |
| `claude_pro_annual.txt` | CLAUDE.AI ANNUAL SUBSCRIPTION | Claude Pro, **annual**, $330.00, next renewal **15 Sep 2027** | Confirms yearly billing and renewal date |
| `amazon_order.txt` | AMAZON MKTPLC AU SYDNEY ($64.90, 12 Sep 2026) | Amazon, one-off order, $64.90 | **Trap**: says "one-time purchase", so it must NOT be flagged |

### Redaction test
Every email contains fake personal data that the local redaction step (Module 2) should remove or mask before anything is sent to the API:
- Name: **Alex Sample**
- Email: **alex.sample@mail.example**
- Address: **1 Example Street, Sampletown NSW 2000** (VentraIP, Amazon)
- Card: **Visa ending in 4321**
- Account / receipt IDs (e.g. `NFX-TEST-000123`, `CF-TEST-55210`)

All senders use reserved `.example` domains, so no address in these files is real.

---

## Not yet covered (add later if needed)

- **Duplicate tools** (e.g. two file-storage services): not in this data. Add a second hosting or streaming service to test duplicate detection in Module 4.
