# C2-M01 | Conditional cost of changing ownership

**Diagnostic only • v001.** [Decision workbook](../C2_Exhibits.xlsx) shows the separate proposed hour caps and four isolated mechanisms. It reproduces C1 parity arithmetic and displays the dated reversal for a short shift. It does not replace C1-M01 v002. There is no live return, salary, spending, forecast or hiring model. A separate live model would duplicate the controlled comparison without signed inputs.

In Decision, C5:C6 are the proposed independent caps. D5 and D6 sum the matching Hours lines. E5:E6 are the arithmetic margin before unitemized effort. F:I are evidence labels at issuance. Changing a sensitivity grants no authority. B9:B11 accept a positive hypothetical cost in nominal CNY million PV, positive annual nominal CNY rate as a decimal and 1–365 whole calendar days. Blue cells are sensitivities. The signed case, company hurdle and approved materiality floor are unknown.

For valuation date 19 Dec 2026, discount factor DF(t) = (1 + r) raised to minus actual days from valuation to t divided by 365. Let t be 31 Dec 2027, u be 31 Dec 2028 and d be the days advanced. K is the excess full present cost against one comparator. Repeat with the other comparator. Separate benefits must not be added for the same cash flow.

| Decision row | Nominal incremental group FCFF in CNY million at parity | Schedule |
|---|---|---|
| 16 | K / DF(t) | Restore a permanent loss at t. |
| 17 | K / [DF(t − d) − DF(t)] | Collect early and reverse at t. |
| 18 | K / [DF(t) − DF(u)] | Collect at t and reverse at u. |
| 19 | K / sum of year-end factors 2027–31 | Receive equal amounts at each year-end. |

[Parity](parity.csv) and [cash schedule](annual.csv) supply four rate cases at K = 1 and d = 10. C2-ASM-006–008. Values of zero outside the named movements are deliberate in isolated examples. CNY million nominal FCFF is net operating cash after tax and reinvestment. No residual or other cash is included. Column I sums discounted amounts with an inception outflow of K. Equality fails. The controlled comparison must test full SQ, ALT and INIT paths with an independently signed case, dates and amounts under a common scenario. Preserve DN, REF and UP as separate cases. Use both PV differences, displacement, legal payer’s gross and loss limits, cash floors and the entire tail per the report. See C2-P06 and C2-P07.

To rebuild, start in v001 with Python 3 and the supplied Node runtime with @oai/artifact-tool. Provide an empty temporary working directory with its node_modules symlink pointing to the runtime modules. Run `python3 MODELS/prepare.py TEMP`, copy `MODELS/build.mjs` to TEMP and run the runtime Node binary there on `build.mjs OUTPUT` with an absolute output directory. Review the rendered decision.png in TEMP. Run `python3 REVIEW/verify.py` from v001. An optional first argument points to an independently recalculated copy of the workbook. Use `python3 REVIEW/brief.py` from v001 to regenerate the PDF with ReportLab and Liberation Sans. Inputs and evidence registers are static as of issuance.
