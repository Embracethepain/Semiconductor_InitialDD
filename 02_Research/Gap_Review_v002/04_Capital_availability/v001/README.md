# 04  |  Capital availability  |  19 December 2026

**No positive unrestricted draw can be certified. Actual headroom is unknown.**

Start with [Decision_memo.pdf](Decision_memo.pdf), then [REPORT.md](REPORT.md) and [VERDICTS.csv](VERDICTS.csv). [Funding_checks.xlsx](Funding_checks.xlsx) provides four compact formula sheets. CSVs carry the complete evidence and schedules. Import UTF-8 data with the first row as headers. Keep tokens as text and unknowns distinct from zero.

| Question | Files |
|---|---|
| Who holds and can move the cash? | EXHIBITS/ENTITIES, CASH_MAP, ROUTES, LAW_routes, FX_STOCK, HEADROOM |
| How did balances move? | SOURCES_USES, H_ISSUE, H_USES, BALANCE_MOVEMENTS, RECONCILIATION, POST_SEP and POST_ATTRIBUTION in EXHIBITS |
| What else has a claim? | EXHIBITS/LIABILITY_CONTROL, CAP_actions, CAP_trades, CAP_funds, CAP_capital and RED tables |
| What converts to cash? | EXHIBITS/OPERATING, EARNINGS_CASH |
| What dates can be tested? | EXHIBITS/WEEK_13, MONTH_61, TAIL for unresolved actuals. WEEK_STRESS, LOW_STRESS, CALL_STRESS, FX_STRESS, PAYER_STRESS, COMBINED_EVENTS, COMBINED_PERIODS, BINDING_STRESS and ROUTE_FRONTIER for conditional calculations |
| How can another reviewer rerun it? | MODEL/METHOD.md, rebuild.py, frontier.py, test.py, check.py and blank input schemas |
| What can 08 receive? | HANDOVER.md, FUNDING_08.csv and the empty MODEL/PORTFOLIO_JOIN.csv |
| What supports the findings? | CLAIMS, SOURCES, ORIGINAL_INDEX, ASSUMPTIONS, PROJECT_READS, EXHIBITS/GAP_MAP and CAP, RED, LAW source registers. SEARCH_LOG.md, OPEN_QUESTIONS.md and QA_REPORT.md document limitations. |

All amounts in illustrative stresses have conditional meaning only. Filings, legal screens and control interpretations have separate source IDs. The package excludes the underlying restricted project and any private identity or account material.
