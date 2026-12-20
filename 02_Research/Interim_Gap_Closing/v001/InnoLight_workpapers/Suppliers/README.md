# Supplier evidence and exposure tests

InnoLight • 19 December 2026 information cutoff • retrieved 20 December 2026

These working papers accompany A1-01 through A1-11 and A3-03 through A3-08. The primary decision is whether a promised laser can be delivered, accepted and used in a specific customer build. No free allocation to InnoLight can be verified from these records. Treat unknown amounts as missing. Do not book them as guaranteed volume or assume actual deliveries were zero.

## Reading the files

1. **01_Fab_review.csv** preserves the original 41 A3 record identifiers, project descriptions, grades and denominators from E3.7 in the InitialDD review baseline. The next fields add checks, stress tests, exclusions and evidence needed. The 19 physical-pool labels are working groups from that exhibit. They do not prove 19 independent factories. Several rows count different stages of the same chain, different mixes of one line or future scenarios. Never sum this column.
2. **02_Exposure_tests.csv** gives 58 calculations with units and interpretation. The calculation column is plain text to make assumptions visible. Values are rounded to six decimal places or fewer. A hypothetical loss, yield change, deadline or share is an input for sensitivity testing. It carries no probability estimate. A conditional bound depends on the assumptions shown.
3. **03_Supplier_sources.csv** resolves the source IDs in both tables and the relevant report entries. The table includes four additional identity and timing checks below. Its SHA256 field identifies the retrieved bytes. Mirrors and changing websites may serve different bytes on later visits. Undated product pages support alias checks only. Later corporate events may alter historical ownership or relationships.

Open files as UTF-8 comma-delimited text. For lookups, split multiple source IDs at the vertical bar. CNY and RMB denote Chinese yuan. CW means continuous wave, DFB distributed feedback, EML electro-absorption modulated laser and InP indium phosphide. Output, design rates, converted test workloads, contractual quantities and accepted deliveries have distinct units and denominators.

## Three disclosed contracts show why delivery rights require clause-level review

**Coherent and AXT, LAXC §§3–4 and 10–11.** Six-inch substrate development was still at the pilot stage. The agreement calls for USD22.2885m within 30 days. A capacity shortfall after 31 December 2026 allows a 60-day cure. For an uncured shortfall, AXT must refund the remaining attributable prepayment within ten business days after the cure period. A Chinese export licence failure is excluded from force majeure. An offshore contingency plan and rights to first offers do not certify alternative production.

**Lumentum and AXT group, LAXL §§2–6.** A six-year agreement reserves capacity. The initial USD43.5m is due in 30 business days. The agreement addresses a further USD43.5m in the context of a 2028 review. A nonbinding monthly rolling 12-month forecast coexists with an annual commitment of 100% of Table A, subject to exceptions. Delivery is FCA at the supplier’s China facility. Read this alongside the Coherent contract before assigning independence to two merchant suppliers. Shared AXT exposure is established, while a common factory and downstream approved lots are unverified.

**Nanjing Casela and Tongmei, LAXN §§2 and 5–6.** The 2027 purchase is CNY173m including tax, half due in 15 working days and the balance by year-end 2026. Falling below 80% of locked quantity triggers a charge of 15% on the unpurchased amount plus potential additional remedies. Government controls can excuse delay. Production losses are excluded from delay damages. The tests illustrate the asymmetry between monetary remedies and getting replacement material on time.

The three examples cover upstream buyers with distinct products, rights and obligations. Payment dates are obligations. They provide no evidence that specific deposits cleared or that these terms apply to InnoLight.

## Additional cross-checks

- **A1-05, S081 pp. 166–167 and H45 note 28 pp. 79–80.** The PRC and HK disclosures each list six associates in the same sequence, with the longer Changrui name and Toptrans occupying matching positions. Both show the 30 June 2026 loss of influence over company B. Associate purchases reconcile exactly after rounding. CNY514,728,002.59 in goods plus CNY4,182,234.70 of services gives CNY518,910,237.29, consistent with the English report’s CNY518,910 thousand. These matches strengthen the alias case. In the PRC related-party lease note, the shorter Changrui name accounts for CNY175,749.97 of equipment rental income. The notes still give no legal identifier or separate Toptrans chip purchases. Group totals are unusable as a named supplier’s laser sales.
- **A1-09, LIR Q4 and Q10.** On 3 November management described supply improving gradually and some inputs remaining tight. It expected further marginal improvement over the following quarters. That outlook supplies no shipment-level history or premium by part.
- **A1-10, LZ24 p. 78 and LZ26 pp. 4–5.** The rename from 成都旭创科技有限公司 to 成都智禾光通科技有限公司 is supported. A 22 January 2021 formation date also matches LZH. The extra 光通 in LZH’s former name prevents an unconditional code match without a registration extract.
- **A1-11, LNB pp. 1–2.** Board approval on 26 March 2018 and partnership registration on 29 March provide plausible explanations for two reported dates. An actual contribution date requires the bank record.
- **A3-05, LY4 p. 33, LY5 pp. 32–33 and A2-SRC-008.** Yuanjie’s reported physical categories add to 35.14m + 2.30m in 2024 and 31.12m + 19.26m + 0.02m in 2025. Equivalent DFB workload divided by those physical totals rises from about 1.19 to 2.06 per chip, assuming comparable reporting scope. The conversion is mix-sensitive. It cannot certify output from one wavelength or predict release timing.
