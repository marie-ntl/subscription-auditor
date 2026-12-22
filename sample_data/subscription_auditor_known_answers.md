# Known answers: synthetic test data

What the Subscription Auditor **should** find in each sample statement. Use this to check results in Modules 3 and 4.

All data is synthetic. Amounts are in AUD and do not reflect real prices.

---

## statement.csv (3 months: Sep–Nov 2026)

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

## statement_12_months.csv (12 months: Dec 2025–Nov 2026)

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

## Not yet covered (add later if needed)

- **Duplicate tools** (e.g. two file-storage services): not in this data. Add a second hosting or streaming service to test duplicate detection in Module 4.
- **Receipt emails**: still to be created (5 synthetic `.txt` files).
