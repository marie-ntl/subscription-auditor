# SaaS Subscription Auditor

A small tool that helps small businesses find and review their software subscriptions. It reads a bank statement (CSV) and receipt emails, uses the **Claude API** to identify recurring subscriptions, and flags **price increases**, **possible overlaps** and the **total yearly cost**.

> **Status: in progress.** The API connection and test data are done; the data pipeline is being built now. See [Progress](#progress).

> ⚠️ **Synthetic data only.** Every statement and email in this repo is made up for testing. No real financial or personal information is used.

---

## Progress

| Module | What it covers | Status |
| --- | --- | --- |
| 0 | Setup and first API calls (curl and Python SDK) | ✅ Done |
| 1 | Synthetic test data: 3- and 12-month statements, 5 receipt emails, answer key | ✅ Done |
| 2 | Load, clean, redact and pre-filter the data locally | 🔄 In progress |
| 3 | Extract subscriptions with Claude (tool use, structured JSON) | ⬜ Planned |
| 4 | Validate the output and analyse it (price rises, overlaps, yearly cost) | ⬜ Planned |
| 5 | Error handling: friendly messages and retries for 400, 401, 429, 529 | ⬜ Planned |
| 6 | Streamlit web interface | ⬜ Planned |
| 7 | Support docs: troubleshooting guide, FAQ, known issues, SECURITY.md | ⬜ Planned |

_Last updated: [DD Mon 2026]_

---

## How it works

Most of the work happens **on the user's device**. Only filtered, redacted data is sent to Claude.

1. **Load** the bank statement CSV and receipt emails
2. **Clean** dates and amounts, and keep only money going out
3. **Redact** names, emails, addresses, card numbers and account IDs *(local)*
4. **Pre-filter** to likely subscriptions, so one-off purchases never leave the device *(local)*
5. **Ask Claude** to identify subscriptions, returned as structured JSON via tool use
6. **Validate** the JSON before using it
7. **Analyse** in plain Python: price increases, overlaps, yearly cost
8. **Display** the results in a Streamlit page

---

## Privacy and security

- **Privacy by design:** personal data is redacted and irrelevant transactions are filtered out *before* anything is sent to the API. Redaction is tested against known fake personal data.
- **Prompt-injection protection:** statement and email content is wrapped in tags and treated as data, not instructions. The model has no tools that take actions.
- **API key safety:** the key lives in a local `.env` file, which is excluded from Git. It is never in code, commits or screenshots.
- **Cost control:** a dedicated Claude Console workspace with a monthly spend limit.

---

## Test data

```
sample_data/
├── test_statement_3_months.csv     # Sep–Nov 2026
├── test_statement_12_months.csv    # Dec 2025–Nov 2026
├── emails/                         # 5 synthetic receipt emails
└── known_answers.md                # what the app should find
```

The data includes deliberate traps: a **price increase** (Netflix), an **annual** charge that appears once (Claude Pro), an **overseas charge** with a separate fee (Cloudflare), and regular spending that **shouldn't** be flagged (groceries, café, a one-off Amazon order). `known_answers.md` lists the expected results and pass criteria.

---

## Getting started

**Requirements:** Python 3.14, an Anthropic API key, Git.

```
git clone https://github.com/[your-username]/subscription-auditor.git
cd subscription-auditor
python -m venv .venv
.venv\Scripts\Activate.ps1          # Windows PowerShell
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your key:

```
ANTHROPIC_API_KEY=your-key-here
```

Test the connection:

```
python first_call.py
```

You should see a short reply from Claude, the token counts and a request ID.

---

## Built with

- [Claude API](https://platform.claude.com/docs) (Claude Haiku 5.5)
- Python, pandas, python-dotenv
- Streamlit (planned interface)

---

## About

Built by Marie Nguyen-Khuong as a hands-on learning project in API integration, privacy-by-design and technical support documentation.
