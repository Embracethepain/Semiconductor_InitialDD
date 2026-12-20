# Which lasers could constrain InnoLight deliveries in 2027–2031?

## Provisional decision

**Test two requirements in parallel.** For silicon photonics (SiPh), measure the continuous-wave (CW) light reaching the weakest path at each wavelength, at maximum operating temperature and end of life. For orders requiring an electroabsorption-modulated laser (EML), check the approved 200 Gb/s device by customer code, wavelength, electrical drive and delivery date. The reported SiPh ramp gives CW the broader priority. An EML order takes precedence when its window for approving alternatives closes first [1, 2, 18].

**Defer any decision on additional strategic control.** In its Q3 2026 review InnoLight said advance purchases, long-term agreements, prepayments and new suppliers had eased material shortages [40]. Its 2027 customer orders establish demand. The review does not identify which laser grades benefited or which customer codes have secured supply [40]. Compare that continuing plan with the fastest approved second source or alternative build. A3 needs evidence of consequential orders still uncovered after both responses. Exact component lists, yields by grade and protected quantities remain unknown [3, 4, 17].

## 1. Optical architectures and product evidence

Direct detection reads changes in light intensity. An EML changes intensity through an integrated absorber. SiPh can split steady light across independently driven modulators [8, 10]. Coherent receivers use a reference laser to recover phase as well as amplitude [13, 29].

### 1.1 Product evidence and comparable interfaces

InnoLight reports that 400G, 800G and 1.6T transceivers together generated 94.6% of group revenue in the first quarter of 2026 [3]. G and T denote nominal gigabits and terabits per second. The combined figure cannot establish revenue by laser technology. Power in dBm is relative to one milliwatt.

InnoLight identifies TeraHop Pte as its Singapore subsidiary and overseas hub [3]. TeraHop’s product sheets describe specific offerings [53, 54, 55]. Neither the sheets nor the order disclosure links the integrated 6.4T design to reported NPO orders [6, 54].

| Local product | Reported stage | Engineering implication |
|---|---|---|
| 800G | InnoLight lists 8×100G and 4×200G, with EML and SiPh across the family [1]. It also lists vertical-cavity surface-emitting laser (VCSEL) products [2]. | Parallel DR optics use separate paths. FR4 combines four wavelengths per fiber direction [32, 35]. For a multimode VCSEL link, verify fiber and receiver compatibility [30, 35]. |
| 1.6T | DR8 and dual FR4 use eight 200G lanes [1]. First-half 2026 disclosures report DR8 shipments and a SiPh volume ramp [2, 16]. | Both reports cover the same issuer and period. The overlap by customer revision remains unknown. |
| Optical engine | Near-package optics (NPO) sits beside the host chip. Co-packaged optics (CPO) shares a substrate. TeraHop specifies integrated light for its 6.4T 4×DR8 engine [2, 54]. | This design needs zero separate external laser small form factor pluggables (ELSFPs). TeraHop separately lists eight outputs at 24 dBm without a guaranteed test plane [54]. |
| Coherent | InnoLight reports 400G production, a wavelength-selectable 800G coherent link (800ZR) and a separate 800G coherent-lite demonstration (LR2) [2, 3, 53]. | Verify simultaneous carriers, tuning range and receiver reference for each mode. |

Cisco's historical 400G DR4 comparison shows its SiPh splitter alongside an InnoLight four-EML design [37]. At 800G, use Cisco's 500 m, 1310 nm DR8 as the parallel comparator and its 2 km dual 400G FR4 only for two four-color groups [35]. Single 800G FR4 doubles the per-lane rate [32, 35].

For 800ZR in the C-band optical wavelength range, Cisco's DP08SFP8-ZRA-A2 and TeraHop's full-band tunable module advertise up to 120 km subject to link design [36, 53]. TeraHop quotes up to +1 dBm transmit power, Cisco above +1 dBm at family level [36, 53]. Preserve those different limits in the [E3.4 requirements](EXHIBITS/E3.4_data.csv) and [matched comparisons](EXHIBITS/E3.4_comparators.csv).

## 2. Laser requirements and value chain

Epitaxy grows active layers on an indium phosphide (InP) substrate. A distributed feedback (DFB) laser uses a grating to select its lasing mode. A CW DFB can illuminate a separate modulator. EML also requires an electrically fast absorber, so changing platforms can preserve the upstream material dependency [8, 9].

### 2.1 Identify where devices fail

Trace substrate and growth lots through grating formation, contacts, facet coating, chip screening, attachment and final release. Check EML regrowth defects, drive compatibility and parasitic capacitance. For CW, measure wavelength drift, reflection tolerance, intensity noise and coupled power after aging [3, 8].

A discrete chip permits screening before attachment. For heterogeneous integration, Intel bonds InP-grown active material to silicon and screens at wafer scale. It reports no significant bias drift in 14 units of 400G DR4 after 15,000 hours at 80°C and maximum specified bias [38]. Its separate three-year field study covered 6.16 million lasers, assumed deployment and spare rates and excluded non-laser failures [38]. Check wafer screening, bond defects, common scrap, recovery and accelerated-life results for the actual process. TeraHop’s integrated 6.4T design needs its own process and lifetime evidence [54].

Yuanjie reports volume delivery of uncooled 70 and 100 mW CW products in the first half of 2026, with 120, 300 and 400 mW devices grouped under development or validation [9]. DFB-equivalent test capacity masks usable chip counts by grade [8]. Electrical consumption alone cannot establish optical efficiency. TeraHop quotes about 10, 17 and 26 W for linear, transmitter-retimed and fully retimed variants of its 1.6T dual DR4 SiPh module [55].

### 2.2 Measure the weakest optical path

Yuanjie's commissioned industry example uses four CW sources at 1.6T [8]. InnoLight declined to confirm its own rating [17]. For this engineering test only, assume 70 or 100 mW guaranteed at the hot, aged laser facet [8, 9]. Decibels (dB) measure ratios. Outer modulation amplitude is the difference between outer power levels. At 2.5 dB assumed eye closure, the March draft comparison implies minima of 1.5 dBm on DR and 2.4 dBm on FR4 [59].

The [split test](EXHIBITS/E3.6_split.csv) allows total loss in dB of `10 log10(facet mW ÷ paths per emitter) − required amplitude in dBm`. For DR8, four 70 mW emitters feeding two paths each leave 13.94 dB [8, 59]. Two 100 mW emitters feeding four each leave 12.48 dB [8, 59]. **Halving the count requires 1.46 dB of unused margin or lower loss** because doubling the split costs 3.01 dB and higher power recovers 1.55 dB [8, 9]. Include coupling, split imbalance and excess loss, routing, modulation conversion, multiplexing and reserve once per branch. Test average launch, peak, dispersion and errors separately.

### 2.3 Match both ends of an external light path

The Optical Internetworking Forum (OIF) 3.2T co-packaged engine serves eight 400G interfaces with 32 transmitters [27]. The [external power test](EXHIBITS/E3.6_power.csv) compares one wavelength per core at source plane TPL2 with each polarization-maintaining fiber at engine plane TPL3. Both four and eight feeds support DR4 at 1311 nm or FR4 at 1271, 1291, 1311 and 1331 nm [21, 27]. Reconcile test-fiber calibration before subtracting additional installed loss.

| Feeds × paths | TPL2 class | TPL3 required high and low settings | Allowable loss at nominal / low edge |
|---|---|---|---|
| 4×8 | Ultra-high, 23 ±1.5 dBm | ≥22 and ≤18 dBm | 1 / −0.5 dB [21, 27] |
| 8×4 | Very high, 20 ±1.5 dBm | ≥18.5 and ≤15 dBm | 1.5 / 0 dB [21, 27] |

Both cases supply about 0.8 W nominal in total, yet neither guarantees room for additional loss per fiber [21, 27]. At the four-feed high edge, 24.5 dBm exceeds the engine maximum by 0.5 dB before loss [21, 27]. Fixed attenuation worsens the low-edge deficit. For eight feeds at 23 ±1.5 dBm each, calculated static loss must be at least 0.5 dB to stay within 24 dBm and at most 3.0 dB to deliver 18.5 dBm [21, 27].

For each wavelength, verify that guaranteed hot, aged high output less worst installed loss and measurement reserve meets the required minimum. Test the low setting at minimum loss and cap every peak including overshoot at 24 dBm per fiber. Check polarization, reflection and the specified ≤2 MHz linewidth condition at the engine [27]. OIF's ELSFP management agreement caps output at 15 dBm per core while the fiber-check flag remains clear [42].

Lumentum reports over 350 mW at 50°C for a 1311 nm laser [44]. It describes a production ultra-high-power platform but expects initial availability of its eight-wavelength OCI ELSFP in H1 2027, with up to 24 dBm per wavelength at fiber [46]. Neither result establishes an approved substitute in this single-line test.

### 2.4 Verify tunability by service

A fixed source forfeits wavelength selection on TeraHop's 800ZR [53]. OIF requires ±1.8 GHz frequency accuracy for the transmitter and receiver local oscillator (LO) in both 800ZR and 1600ZR [13, 28].

| Noise specification | 800ZR | 1600ZR |
|---|---|---|
| Linewidth corresponding to high-frequency noise [13, 28] | 500 kHz | 150 kHz |
| One-sided frequency noise limit at 100 MHz offset | 160,000 Hz²/Hz | 47,800 Hz²/Hz |
| One-sided frequency noise limit at 10 kHz offset [13, 28] | 10⁹ Hz²/Hz | 10¹¹ Hz²/Hz |

The order of the limits reverses at 10 kHz. Passing one mask cannot establish compliance with the other. Verify the full mask, separate spur limits, calibrated output, drift and lock.

Fixed-channel 800LR allows shared or separate sources with distinct ±40 GHz acquisition and ±0.9 GHz tracking tests [29]. LR2's carrier plan remains unknown [2].

The group’s disclosed tunable cavity uses a gain chip and tunable filtering [3, 41]. Verify the chip supplier. An earlier OIF Type 1 assembly splits one input between the modulator and LO, so count that source once. Type 2 integrates the laser [43]. These precedents leave the actual 800ZR and LR2 builds open.

## 3. Substitution pathways and constraints

InnoLight distinguishes supplier approval from product-code certification [1, 16]. A Suzhou InnoLight project begun in 2018 passed preliminary internal sample checks in 2019. Downstream certification delays and market changes contributed to its termination [10]. This case cannot establish current lead times.

| [Change](EXHIBITS/E3.4_substitution.csv) | Engineering and rights review | Release evidence |
|---|---|---|
| Supplier | Part, grade, site, process and warranty | Permitted change and uncommitted conforming lots [3] |
| Device | Drive, coupling, heat, licensed tooling and lifetime | Revalidated assembly and aged link [8, 9] |
| Architecture | Circuit rights, masks, foundry, attachment, firmware and test | Both directions at full load against installed receivers with equivalent reach, host, breakout and forward error correction (FEC) [3, 17, 18] |

Both margins must be nonnegative in calendar days.

- **Customer clearance margin** = change cutoff − customer clearance date.
- **Delivery margin** = delivery deadline − attainable arrival date.

Include the longest path through lot, rights and tooling readiness, then dependent build, tests, release and logistics. An already approved SiPh build can beat a new EML supplier. A directly modulated substitute needs separate bandwidth and dispersion tests at the target reach.

The [cost comparison](EXHIBITS/E3.4_spec.md) uses variable spend per attempt net of recoveries divided by acceptance yield, plus fixed cost divided by accepted volume. Include test, scrap, electronics and warranty consistently. For positive recurring savings, break-even accepted volume equals incremental qualification and tooling cost in CNY divided by savings in CNY per accepted module. Management attributes margin gains jointly to mix, SiPh and yield. Individual effects remain unknown [18].

## 4. Technical criticality and competing explanations

A critical function can stop a build if it fails. High exposure requires shipment or production evidence for a relevant family. The [E3.5 heat map](EXHIBITS/E3.5_data.csv) and [rubric](EXHIBITS/E3.5_spec.md) keep necessity, exposure, substitution difficulty, qualification complexity, future relevance and consequence separate. No scores are added.

| Scope | When to accept or escalate |
|---|---|
| direct detection/EML | Count a replacement only after customer approval and confirmation of on-time delivery [1, 18]. |
| InP substrates | Trace wafer lots across suppliers. Escalate a common dependency if it limits both routes [8, 9]. |
| CW/DFB | Allow greater sharing only if the weakest branch passes at maximum temperature and end of life [8, 59]. |
| high/ultra-high-power CW | Verify guaranteed coupled power at each wavelength before using a higher chip rating [21, 44, 46]. |
| external laser sources/modules | Require a selected host, a passing installed power range and working safety controls [21, 27, 42]. |
| tunable coherent devices | Check tuning range and the full noise mask for each selected line mode [13, 28, 53]. |
| competitor products | Match lane rate, reach and wavelength plan before comparing launch power [32, 35]. |

### 4.1 SiPh growth can leave EML orders exposed

Management reported SiPh above half for 800G and 1.6T without clear individual denominators [19]. Equipment reuse and a lower SiPh dispersion penalty in TeraHop's FR4 comparison with the same processor vendor support substitution trials [17, 57]. Customers can still specify EML [18].

### 4.2 Splitting preserves wavelength

A 400G example divides one source four ways [10]. Dual FR4 still needs four distinct wavelengths even if each single-line source feeds both groups [32]. One weak color can demand a fifth emitter if routing permits independent duplication, or eight with symmetric duplication. A qualified multiline source requires a new calculation.

### 4.3 Installed receivers limit power savings

TeraHop tested 1.6T SiPh 2×DR4 and 2×FR4-500 receivers using a pre-FEC bit error ratio proxy of 2×10⁻⁵. Test transmitter eye closure (TECQ) was 2.4–2.9 and 2.3–2.7 dB respectively [39].

A separate DR engineering example assumes TECQ ≤0.9 dB. Here, moving transmitter and receiver limits from −0.1 and −3.4 to −0.7 and −4.0 dBm preserves 3.3 dB [39]. Pairing the weaker transmitter with the original receiver leaves 2.7 dB [39]. Both figures are differences between limits before other penalties. The receiver tests establish no additional DR8 splitting margin. Aging and receiver diversity reduce confidence in that trade [56]. Initial IEEE draft responses rejected 0.6 dB DR and 0.8 dB FR4-500 reductions [60]. Credit no reduction before installed tests and effective customer specifications confirm it. Evaluate 2 km FR4 separately [39, 59].

Semtech’s lowest eye closure and best error floor did not always coincide [51]. In the Ethernet Alliance subset with block-error measurements, eye closure tracked block errors directionally but failed to predict pass or fail [58]. Before an EML-to-SiPh transfer, test post-FEC block errors with the installed host and receiver.

### 4.4 External lasers simplify service but add optical losses

External lasers can simplify replacement and improve thermal isolation at the cost of higher insertion loss [30]. With a split or comb source, disabling one lane may affect others [42]. Open CPX specifies the host interface for optical engines and leaves external power vendor-specific. Test fit and full-load yield under its engineering conditions of 52°C coolant inlet and 85°C host substrate [26]. Keep the older OIF power example separate.

TeraHop cites about 36 W typical for its integrated engine [54]. InnoLight reports NPO samples and orders but pools CNY 2 million revenue across high-density XPO, NPO and CPO through 14 July 2026 [3, 6]. Management describes built-in light for NPO and identifies external sources as a near-term CPO opportunity [4, 5]. Prioritize integrated yield for NPO and test external light if a customer selects it. Escalate only if approved alternatives also fail installed requirements or miss the deadline.

### 4.5 Replicate the closest 3.2T experiment first

InnoLight names 400G EML and SiPh with thin-film lithium niobate (TFLN) modulation, distinguishing four lanes demonstrated from eight in development [7, 24]. The source in InnoLight’s four-lane demonstration remains unknown.

- **TFLN at 500 m.** Test this route first for a 500 m target. An external research abstract reports eight 448 Gb/s paths, or 3.584 Tb/s gross and 3.2 Tb/s net [61]. The abstract leaves CW grade, emitter count, silicon integration and simultaneous hot operation unresolved.
- **EML signal traces and 500 m test.** EML results include 413 Gb/s signal traces. A separate 500 m test used four-level modulation at 160 billion symbols per second, or 320 Gb/s gross [63, 64].
- **EML at 2 km.** A title reports 400 Gb/s over 2 km with payload and simultaneity unresolved [65].

Reverse test priority if EML passes matched net payload, all-lane load, FEC, thermal and aging limits sooner.

### 4.6 Existing arrangements could suffice

InnoLight reports at least three qualified suppliers per key category, domestic and international CW sourcing and proprietary coherent laser capability [3, 4]. Yuanjie distinguishes 100G EML shipments from 200G validation [9]. Cross grade and lot with assembly line and circuit revision. If losses follow electronics or attachment, redirect the investigation there. Management flags both manufacturing and electronics yield alongside higher-power CW for NPO [5]. Monitor legacy DFB, multimode and generic wafer capacity until a specific common dependency or dated gap emerges.

## 5. Architecture scenarios for 2027–2031

Choose one route per local product for each customer. The [E3.6 tree](EXHIBITS/E3.6_tree.csv) and [annual inputs](EXHIBITS/E3.6_annual.csv) cover 27 routes × three sharing cases × five years, or 405 conditional records without adoption weights.

| Selected build | Modeled intensity per accepted local product |
|---|---|
| 800G 4×200G | Four EML sites, one to four parallel CW emitters or four single-line colors [1, 32] |
| 800G 8×100G or 1.6T 8×200G | Eight EML sites. A DR8 transfer replaces these with eight, four or two CW emitters under restricted, reference or greater sharing. Dual FR4 needs four to eight [1, 8, 32]. |
| Future 3.2T 8×400G pluggable | Eight advanced EML sites or two, four or eight parallel CW emitters after revalidation [7, 24] |
| Integrated 6.4T 4×DR8 | 32, 16 or eight emitters assuming one, two or four paths per source [54] |
| External Open CPX, 32 channels | At most eight feed fibers, at least four paths per input and vendor-specific power [26] |
| Single coherent carrier | One shared or two separate oscillators. Assuming two LR2 carriers gives two to four as a sensitivity only [29]. |

- **Count emitters.** Sum `ceil(lanes ÷ qualified paths per emitter)` across colors and isolated banks.
- **Count external sources.** Divide external feeds by compatible outputs and round up by failure group.
- **Verify purchase units.** Map active sources to dies, arrays or assemblies before applying [A2-M01](MODELS/A2_sensitivity.xlsx).

Gross purchases equal `ceil((accepted products × installed purchase units per product + same-unit spares) ÷ net downstream yield)`. Missing inputs leave demand unknown.

Match 2027 orders to releases. Management expects a second-half 2027 NPO ramp, broader 2028 deployment and continuing 200G lanes [4, 5]. Keep 2028 guidance separate from orders and revisit 3.2T readiness in 2028 and 2029 [3, 40]. Revalidate grades and approvals in 2030 and 2031.

## Sources

[1] Zhongji InnoLight. 中际旭创股份有限公司 2025 年年度报告 (2026-020), 2026-03-31, pp.11–12, 20. https://pdf.dfcfw.com/pdf/H2_AN202603301820868469_1.pdf

[2] Zhongji InnoLight. 中际旭创股份有限公司 2026 年半年度报告 (2026-081), 2026-08 (indexed 22nd, signed 24th), pp.10–11, 22–25. https://pdf.dfcfw.com/pdf/H2_AN202608211828276722_1.pdf

[3] Zhongji InnoLight Co., Ltd. Global Offering, HKEX, 2026-07-22, pp.39–40, 153 corporate structure note (5), 162, 168–180, 233, 271, Appendix IV patents 22–23. https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0722/2026072200013.pdf

[4] 中际旭创. 投资者关系活动记录表20261029, 2026-10-29, Q8, 10, 13–17. https://pdf.dfcfw.com/pdf/H2_AN202610291831188830_1.pdf

[5] 中际旭创. 投资者关系活动记录表20261103, 2026-11-03, Q7–8, 12, 14–15. https://pdf.dfcfw.com/pdf/H2_AN202611031831382786_1.pdf

[6] 中际旭创. 投资者关系活动记录表20260823, 2026-08-23, Q3, 5, 12, 18–19. https://pdf.dfcfw.com/pdf/H2_AN202608231828345475_1.pdf

[7] 中际旭创. 投资者关系活动记录表20260330, 2026-03-30, Q12, 14. https://pdf.dfcfw.com/pdf/H2_AN202603301820884446_1.pdf

[8] Yuanjie Semiconductor Technology Co., Ltd. Application Proof, HKEX draft, 2026-03-25, pp.89–90, 133–135, 146–147, 153–157. https://www1.hkexnews.hk/app/sehk/2026/108326/documents/sehk26032500810.pdf

[9] 源杰科技. 陕西源杰半导体科技股份有限公司2026年半年度报告, 2026-08-29, pp.11–17, 22. https://pdf.dfcfw.com/pdf/H2_AN202608281828631602_1.pdf

[10] 源杰科技. 源杰科技首次公开发行股票并在科创板上市招股说明书, 2022-12-16, 1-1-113, 123, 147, 283. https://pdf.dfcfw.com/pdf/H2_AN202212151581123827_1.pdf

[13] OIF. Implementation Agreement for 800ZR Coherent Interfaces, 01.0, 2024-10-08, §6.1.2 pp.57–58, ref. 6.1.210a, Table 30. https://www.oiforum.com/wp-content/uploads/OIF-800ZR-01.0.pdf

[16] Zhongji InnoLight. Interim Report 2026, HKEX, 2026-09-11, pp.7, 9–10, 14–15. https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0911/2026091100356.pdf

[17] 中际旭创. 300308中际旭创投资者关系管理信息20241023, 2024-10-23, Q1, 8, 17. https://pdf.dfcfw.com/pdf/H2_AN202410231640422434_1.pdf

[18] 中际旭创. 投资者关系活动记录表20250715, 2025-07-16, Q4–6. https://pdf.dfcfw.com/pdf/H2_AN202507161709775275_1.pdf

[19] 中际旭创. 投资者关系活动记录表20260424, 2026-04-24, Q15, 18, 23. https://pdf.dfcfw.com/pdf/H2_AN202604241821557866_1.pdf

[21] OIF. External Laser Small Form Factor Pluggable (ELSFP) Implementation Agreement, 02.0, 2025-01-08, Table 6, §§6, 10–11. https://www.oiforum.com/wp-content/uploads/OIF-ELSFP-02.0-1.pdf

[24] 中际旭创. 投资者关系活动记录表20260712, 2026-07-12, Q15, 19. https://pdf.dfcfw.com/pdf/H2_AN202607121826913971_1.pdf

[26] Open CPX MSA. Open CPX Specification 1.0, 2026-09-16, §§4–6, 10–11, Appendix C. https://www.opencpxmsa.org/wp-content/uploads/OpenCPX-Specification-v1.0.pdf

[27] OIF. Implementation Agreement for a 3.2Tb/s Co-Packaged (CPO) Module, 01.0, 2023-03-29, Tables 1–2, 7, §6.1. https://www.oiforum.com/wp-content/uploads/OIF-Co-Packaging-3.2T-Module-01.0.pdf

[28] OIF. Implementation Agreement for 1600ZR Coherent Interfaces, 01.0, 2026-09-01, Tables 20–22, 33, ref. 6.1.210a. https://www.oiforum.com/wp-content/uploads/OIF-1600ZR-01.0.pdf

[29] OIF. Implementation Agreement for 800LR Coherent Interface, 01.0, 2025-04-01, Tables 8–13, §8.7. https://www.oiforum.com/wp-content/uploads/OIF-800LR-01.0.pdf

[30] OIF. Co-Packaging Framework Document, 01.0, 2022-02-03, §§7.3.1, 7.8. https://www.oiforum.com/wp-content/uploads/OIF-Co-Packaging-FD-01.0.pdf

[32] Welch. Baseline proposal for 200G/L PMD specification for 4 wavelengths over a single SMF in each direction with lengths up to at least 2km, IEEE P802.3dj, 2023-05-18, slides 14, 16. https://www.ieee802.org/3/dj/public/23_05/welch_3dj_02a_2305.pdf

[35] Cisco. Cisco OSFP 800G Transceiver Modules Data Sheet, 2026-01-05, Tables 2, 3, 5. https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/osfp-800g-transceiver-modules-ds.html

[36] Cisco. Cisco QSFP-DD and OSFP 800G ZR/ZR+ Coherent Optics Modules Data Sheet, 2026-07-13, Overview, Tables 2–3. https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/qsfp-dd-osfp-800g-zr-zr-plus-coherent-optics.html

[37] De Dobbelaere, Cisco. Advanced Packaging Technology for High Density Silicon Photonics Transceiver Engines, IMAPS, 2022-03, pp.00431–432. https://imapsource.org/article/91145.pdf

[38] Vallini et al., Intel. Reliability of III-V/Si heterogeneously integrated lasers, SPIE, 2025-03-20, Fig. 4(b), §§2.2–4.2. https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-09/spie-pw-2025-hybrid-laser-rel-published-1-.pdf

[39] He et al., TeraHop. Refine the Rx Sensitivity/Tx OMA for DR/FR4-500/FR4, IEEE P802.3dj, 2026-03-05, slides 4–6, 8–13. https://www.ieee802.org/3/dj/public/26_03/he_3dj_01_2603.pdf

[40] Zhongji InnoLight. Announcement in relation to the repurchase of shares, HKEX, 2026-11-06, §II p.2. https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1106/2026110600267.pdf

[41] Narrow-linewidth tunable external cavity laser, US11171463B2, US patent via Justia, 2021-11-09, claim 1. https://patents.justia.com/patent/11171463

[42] OIF. CMIS for External Laser Small Form Factor Pluggable, 01.0, 2024-09-04, §§8.9–8.11. https://www.oiforum.com/wp-content/uploads/OIF-ELSFP-CMIS-01.0.pdf

[43] OIF. Implementation Agreement for Integrated Coherent Transmit-Receive Optical Sub Assembly, 01.0, 2019-08-20, §2.1 pp.10–11. https://www.oiforum.com/wp-content/uploads/OIF-IC-TROSA-01.0.pdf

[44] Naren Idnani, Lumentum. Where the Light Comes From: NPO, CPO, and the Choice for External Laser, 2026-12-10, “What Separates One ELSFP from Another”. https://www.lumentum.com/en/newsroom

[46] Lumentum. Lumentum to Demonstrate DWDM ELSFP Laser Module for OCI MSA Applications at ECOC 2026, 2026-09-21, opening and availability. https://investor.lumentum.com/financial-news-releases/news-details/2026/Lumentum-to-Demonstrate-DWDM-ELSFP-Laser-Module-for-OCI-MSA-Applications-at-ECOC-2026/default.aspx

[51] Kimber et al., Semtech. Transmitter Optimization, TDECQ and Inter-op, IEEE P802.3dj, 2025-05-13, slides 29, 31–32, 38. https://www.ieee802.org/3/dj/public/25_05/kimber_3dj_01a_2505.pdf

[53] TeraHop. A World Leader of High-speed Optical Solutions for AI and Data Center Networking, ECOC via OIF, 2025-09, pp.1–2. https://www.oiforum.com/wp-content/uploads/OIF_PLL_Demo_promo_ECOC2025_Terahop.pdf

[54] TeraHop. A World Leader of High-speed Optical Solutions Scaling AI Infrastructures, ECOC via OIF, 2026-09, pp.1–2. https://www.oiforum.com/wp-content/uploads/TERAHOP-OIF_Demo_ECOC26_Promo_final.pdf

[55] TeraHop. A World Leader of High-speed Optical Solutions Scaling AI Infrastructures, OFC via OIF, 2026-03, p.1. https://www.oiforum.com/wp-content/uploads/OIF_PLL_Demo_promo_OFC2026_Terahop_v1.pdf

[56] Welch and Kimber. Rebuttal to Proposals to Shift 802.3dj TX/RX OMA Requirements, IEEE, 2026-05, slides 4–7. https://www.ieee802.org/3/dj/public/26_05/welch_3dj_01a_2605.pdf

[57] He, Xu and Yu, TeraHop. Transmitter Spec. with Tx_DP, IEEE, 2025-11, slides 4–8. https://www.ieee802.org/3/dj/public/25_11/he_3dj_01b_2511.pdf

[58] Ethernet Alliance. High Speed Networking December 2025 224G Plugfest Report, IEEE P802.3dj, 2026-01-22, slides 7, 12–14, 18. https://www.ieee802.org/3/dj/public/26_01/calvin_3dj_01a_2601.pdf

[59] Fan and Bernier. Consideration on Tx/Rx OMAouter for DR4 and FR4, IEEE, 2026-03, slides 4–6. https://www.ieee802.org/3/dj/public/26_03/fan_3dj_01a_2603.pdf

[60] IEEE P802.3dj. IEEE P802.3dj D3.0 Initial SA ballot comments, 2026-05-18, p.21 I-72–73. https://www.ieee802.org/3/dj/comments/D3p0/8023dj_D3p0_comments_final_id.pdf

[61] St-Arnault et al. Driverless Net 3.2 Tbps (8×448 Gbps) PAM4 Transmission at 500m Using a Chirped Differential MZM DR8 PIC on TFLN, Optica, deposited 2026-11-18, Mo4.P.64 abstract. https://api.crossref.org/works/10.1364/eceoc.2026.mo4_p_64

[63] Bhasker et al. 400G per lane Differential Drive Electroabsorption Modulated Lasers (EML) with 99GHz 6-dB EO BW for next generation 3.2T IM-DD Applications, Optica, deposited 2026-11-18, Tu3J.6 abstract. https://api.crossref.org/works/10.1364/ofc.2026.tu3j.6

[64] Bhasker et al. 413 Gbits/s PAM-6 O-band CWDM Electroabsorption Modulated Lasers for 400G per lane IM-DD Applications, Optica, deposited 2025-06-03, Tu2J.2 abstract. https://api.crossref.org/works/10.1364/ofc.2025.tu2j.2

[65] Terao et al. 400 Gbps transmission over 2 km single-mode fiber using a differentially driven EML, IEEE, deposited 2026-12-17, title only. https://api.crossref.org/works/10.1109/islc68227.2026.11823884

## A2 v001 handover

**20 December 2026 · evidence through 19 December 2026 · provisional.** Inherited inputs comprise scoped 00 and A1 v001 extracts released under G0-D02 and A1-D01, filtered E3.1 and the common dictionary. PMO-012 exclusions remain. The [slide inputs](EXHIBITS/Slide_inputs.csv), [handover](HANDOVER.md), [claims](CLAIMS.csv), [sources](SOURCES.csv) and [assumptions](ASSUMPTIONS.csv) preserve evidence and status.

- **Slide 3** uses A2-CLM-030, 031 and 084 for conditional priorities, missing exposure and the rejection of automatic substitution by speed.
- **Slide 5** uses A2-CLM-069. A5 screens specific capabilities.
- **Slide 6** uses A2-CLM-082 for the 1.46 dB sensitivity. A6 compares continuing plans, best alternative and initiative at equal demand, counting savings once.
- **Slide 13** uses A2-CLM-070, 071 and 085. C5 should map A1-R028 to integrated A2-AR-14 despite its external-source label. Keep A1-R027 separate [4, 5, 54].

Obtain approved codes, deadlines, lots and rights under R05, then yields and failure causes under R06. Resolve placement under R08. A1 verifies enforceable rights. A3 reconciles timely approved quantities without overlapping allocations. A2-CLM-029 remains insufficiently evidenced.
