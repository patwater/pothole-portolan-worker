# Proposal 2026-12-13-001: let the kind_units check accept currencies other than US dollars

**Problem it relieves.** `checks/run_checks.py` decides whether a `spending` claim carries a currency
with `CURRENCY_UNIT = re.compile(r"(USD|\$|dollar)", re.I)`. Every city outside the United States
fails it. London's Extract on 2026-12-13 found five spending figures in its archives (City of London
and Lambeth highway spending, Lambeth's reactive repair spending, TfL's proposed carriageway
renewals), all in pounds, and the check refused each one with "unit 'GBP' is not a currency". The
same will happen for Bogotá (COP), Mexico City (MXN), Johannesburg (ZAR), Mumbai (INR), Auckland
(NZD), Helsinki (EUR), Edmonton (CAD) and the rest of the queue.

**Proposed change (supervisor-owned path).** In `checks/run_checks.py`, widen the pattern to ISO 4217
codes and the common symbols and names, for example:

```python
CURRENCY_UNIT = re.compile(
    r"\b[A-Z]{3}\b(?<!\bPCI\b)|[$£€¥₹₩₱₦₪]|\b(dollar|pound|euro|peso|rand|rupee|yen|won|real|franc|krona|krone|zloty|lira|shilling)s?\b",
    re.I,
)
```

The bare three-letter match is broad, so a tighter version is an explicit list of the ISO codes the
agenda uses (USD, GBP, EUR, CAD, AUD, NZD, MXN, COP, BRL, ZAR, INR, JPY, KRW, CHF, SEK, NOK, DKK,
PLN, TRY, KES, NGN, PHP). Either way, add one passing and one failing case to the checks' tests
(`unit: million GBP` passes as spending; `unit: blocks` still fails).

**Done now without it.** `scripts/extract_common.py` holds back any spending claim whose unit the
check does not yet read as a currency, prints it as HELD, and leaves it out of `claims.yaml`. It asks
the check's own pattern, so once the pattern is widened the next Extract writes those claims with
no other change. London's held figures are listed in `cities/london/notes.md`.
