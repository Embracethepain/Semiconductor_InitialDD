# Review methods and calculation record

**20 December 2026 · A2 and B2 v001 · PMO testing only**

## Provenance and reproduction

The PMO compared the two research prompts with the Slide 3 and Slide 8 requirements, the prior [integrated review](../INTEGRATED_REVIEW.md), [A2 launch](../LAUNCH_A2_v001.md), [B2 launch](../LAUNCH_B2_v001.md) and [shared financial definitions](../../04_Financial_Models/MODEL_DICTIONARY.md). Both packages include the report, handover, tables, specifications, questions, quality record, model and visual exhibits. The scope includes the six-page A2 brief and five-page B2 exhibit PDF. The specialist reports and their standalone copies are identical.

- A separate checkout of the original launch tree at `bad4f349c4e271d1c458c37c9b08e606a9741993` reproduced both [launch fingerprints](../START_A2_B2_v001.md). The launch manifests still match 28 A2 and 30 B2 files. B2's input review has the same 30 hashes. This establishes file identity. It cannot establish exactly what a researcher read. Later tracker and change-log updates change the live fingerprint by design.
- All 23 uploads, 58 extracted archive members and B2's 27 additional checksums matched. The A2 validator passed. In a separate copy its recalculation reproduced all four generated CSVs byte for byte. B2's verifier passed on the 28 original archive members. Running it with the extra intake folder included fails a relative-link check in the preserved standalone handover. Use [the extracted B2 handover](../../02_Research/B2/v001/HANDOVER.md). Preserve the upload copies as receipts.
- The [independent check](check_review.py) tests source, claim, calendar and assumption links, AR and control references, physical calculations, benchmark quantities, stored workbook results and the two derived CSVs. From the project root run `python3 05_Quality_Control/WAVE2_REVIEW/check_review.py`. It never executes a submitted script. It verifies local notice hashes where available. Copies without the four PDFs report that explicitly.
- The [original checks](ORIGINAL_CHECKS.csv) record the exact artifact reviewed and locator. The [four notices](FEDERAL_REGISTER.csv) were checked separately. Public URLs may change. The source and inference labels in the submissions remain the authors' assessments. Material undated evidence is limited to the supported event or technical example. Controls B2-SRC-015–018 supply project definitions only. The H1 index and signature date difference remains unresolved.
- The [source map](A2_SOURCE_LINKS.csv) compares two citation paths. In 25 of 27 architecture rows and 19 of 22 criticality rows the direct citations differ from the union of attached claim citations. All rows have overlap. The same 25 route differences recur on 375 of 405 annual rows. These are repeated design mappings. Keep the calendar references separately. A difference alone does not invalidate a row. Check the original locator for the parameter used. All B2 exhibit source sets match their linked claims. Matching sets cannot establish that the text supports an inference.

| Submitted labels | Sources and controls | Assumptions | Substantiated | Conditional | Insufficient | Contradicted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A2 | 67 | 20 | 81 | 14 | 3 | 2 |
| B2 | 67 | 14 | 54 | 10 | 2 | 2 |

The [claim scope table](CLAIM_SCOPE.csv) gives each claim a proposed use based on its submitted status and a PMO limit. Original limitations remain in force. This table is a review aid and grants no release. Keep A2-CLM-028/084 and B2-CLM-038/039 as rejected propositions. Do not feed A2-CLM-029/031/083 or B2-CLM-011/042 into a positive case. The latter records an evidence gap. No inference of zero demand follows. The [13 shared sources](COMMON_ORIGINS.csv) match by exact URL or local path. Additional documents can still repeat the same issuer assertion.

## A2-M01 and the physical boundary

Read the [case inputs](../../02_Research/A2/v001/MODELS/case_inputs.csv) and [coverage fields](../../02_Research/A2/v001/MODELS/coverage_fields.csv) with the [engineering specification](../../02_Research/A2/v001/EXHIBITS/E3.6_spec.md).

1. For equally sized color groups use `colors × ceil((lanes / colors) / supported split)`. Count isolated banks separately. For modeled carrier designs multiply carriers by oscillators per carrier. For a dedicated external pack round active outputs divided by usable pack outputs up. No implicit pooling across systems. Keep sites, emitters, oscillators, arrays, packages, tested die and wafers distinct.
2. Keep each substitution as a removal and an addition in its own unit. One qualifying reference DR8 change removes eight EML sites and adds four CW emitters. Require engineering and customer approval by the change date. Gross need is conditional on the yield stage and spare definition. An illustrative `ceil((accepted products × intensity + good-unit spares) / net yield)` is valid only when spares use the same output unit and losses have not already been counted. A missing input propagates as unknown.
3. Independently recomputed all 81 physical cases and checked the Routes formula caches, all 405 annual records, 21 migrations, ten CW budgets and four external cases. The submitted workbooks had 130 A2 and 135 B2 formula caches and no stored cell errors. Cache existence and a tie to a static table do not guarantee safe editing.

For CW, allowed debit = `10 log10(facet mW / fan-out) − draft OMAouter minimum in dBm`. At Q = 2.5 dB, compare 1.5 dBm DRx and 2.4 dBm FR4. FR4-500 is a different draft column. Use validated hot, aged measurements and negotiated limits before treating a branch as viable.

For each external feed, the static attenuation floor is `max(0, nominal + tolerance − absolute maximum)`. The ceiling is `nominal − tolerance − capability`. Here tolerance is 1.5 dB and the absolute maximum is 24 dBm. The capability checks use 22 dBm for four feeds and 18.5 for eight, distinct from minimum set points of 18 and 15 dBm.

| Case | TPL2 per feed | Static floor / ceiling in dB | Floor with full 1 dB peak | Consequence |
| --- | --- | --- | ---: | --- |
| A2-PWR-01 | 4 × 23 dBm | 0.5 / −0.5 | 1.5 | Empty |
| A2-PWR-02 | 8 × 20 dBm | 0 / 0 | 0 | Zero loss only |
| A2-PWR-03 | 4 × 26 dBm | 3.5 / 2.5 | 4.5 | Empty |
| A2-PWR-04 | 8 × 23 dBm | 0.5 / 3.0 | 1.5 | Further testing only |

The extra column stresses a simultaneous full peak and high tolerance corner under A2-SRC-021 §3.5. It is an assumption. Active controls, timing and actual transmitter and receiver data may alter the result. No qualification is asserted.

## B2-M01 and economic limits

The [benchmarks](../../02_Research/B2/v001/EXHIBITS/E8.6_benchmarks.csv) all reconcile to `ceil(800 / line Gbit/s) × 2 ends × fully equipped paths` under their stated mappings. Route-only round trip is 10 µs/km. A 100 km route therefore consumes about 1 ms before equipment and queuing. One watt continuously energized over 2027–31 consumes 43.824 kWh before site overhead, including leap year 2028.

**Controlled tests.** Imported the original workbook into the artifact-tool spreadsheet engine. Recalculated in memory without saving. These are synthetic inputs in a single test currency. No customer prices are implied. Native Microsoft Excel was not tested.

| Test | Reproduction inputs | Observed |
| --- | --- | --- |
| Blank baseline | Original workbook | Buyer C6/C7 and Campus C17–19 show Unknown |
| Buyer parity | Buyer cost C8 YES, E8 USD, G8 1, C11 10, C12 18. Zero D11:E12. Annual C:G row 16 = 1 and rows 17, 18, 20–22, 26, 28–30 = 0. | Four versus two modules. C6 = 20, C7 = 4, C38 = 0 |
| Two paths | Change G8 to 2 and G30 to 4 | Eight versus four. C6 = 19, C7 = 4, C38 = 0 |
| Campus parity | Campus cost C6 YES, E6 USD, C7 60, C8 10. Annual C:G rows 11, 12 and 13 = 2, 0 and 13 respectively. | C17 = 70, C18 = 12 annual rent, C19 = 5, C20 = 0 |
| No avoided fiber | Change Campus C8 and row 13 to zero | Annual parity 14. Saving −70 |
| Service equivalence fails | Set Buyer C8 and Campus C6 to NO after the two-path and no-avoidance tests | Headline outputs suppressed. Buyer G32 and Campus C15 still show −4 and −2. Suppress or clearly isolate these intermediates. |
| Invalid currency | Restore YES and enter ??? as both currency labels | Numeric outputs persist. Three characters pass the formulas. |
| Invalid service size | Restore USD. Overwrite fixed Link cases B20 with zero. | Module counts fall to zero and Buyer C6 returns #DIV/0!. This changes a fixed premise outside the supported case. |

For a matched service, the buyer's maximum price per P03 = (cost of the cheapest feasible alternative − all candidate costs except P03 modules) / accepted candidate modules. Both cost totals need the same scope and time horizon. Changing path count changes module counts automatically. Refresh installation, total measured IT power, rent, protection, support and non-module charges separately. The campus test compares the five-year nonfiber premium with avoidable pair costs. A supported one-pair incumbent can eliminate the entire fiber benefit.

The [common dictionary](../../04_Financial_Models/MODEL_DICTIONARY.md) governs any later supplier valuation. Carry native amounts and dated FX into nominal CNY million. Compare INIT less SQ and INIT less best feasible ALT under the same shocks. Discount from 19 December 2026 at ACT/365 fixed, including 377/365 for 31 December 2027. Keep buyer savings out of supplier receipts. Do not multiply benefits for jointly claimed sales, cost savings or recovered capacity. No budget, forecast, hurdle or return is supplied.
