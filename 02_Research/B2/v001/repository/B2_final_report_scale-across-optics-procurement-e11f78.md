# Zhongji InnoLight • B2 • International connectivity decision

**Defer new spending and exclude incremental sales from the base case. Ask the current international team to review one wholesale carrier’s next metro upgrade and the equipment maker’s optics approval.** Start with two 400 Gigabit Ethernet (400GE) services sharing an 800 Gbit/s line. No reviewed segment shows unmet demand, a qualified product, an open purchase and a defensible advantage together.

Ciena reports that EXATEL chose Ciena’s 400G coherent modules across router brands [1]. The Optical Internetworking Forum (OIF) separately demonstrated TeraHop at 800G [2]. Operator choice and the test configuration support this priority with moderate confidence. Access to an actual purchase remains unknown.

## 1. Demand causality

A data center interconnect (DCI) carries traffic between facilities. Software controls update frequency. A shortfall arises when traffic exceeds usable capacity.

### 1.1 E8.4 • From workload to required capacity

| Workload and boundary | Observed behavior | Commercial test |
|---|---|---|
| Intra-building training | Meta put eight pods of 3,072 accelerators in one building with 400 Gbit/s links [3]. | Exclude local exchanges. |
| Synchronous inter-building or campus training | Google synchronized Gemini Ultra across facilities, overlapping communication with computing [4]. | Measure bytes per step, residual waiting and actual route. |
| Infrequent updates across regions | Four OpenDiLoCo workers in three countries used 500 local steps with 127–935 Mbit/s between them [5]. | Test quality and training duration before changing update intervals. |
| Inference | DistServe estimates 1.13 GB of cached state per 512-token request in one model [6]. | At ten requests/s, estimate 90.4 Gbit/s × remote fraction [6]. Co-location can eliminate this transfer. |
| Storage, recovery and replication | Meta’s MAST study reports migration size and time percentiles separately [7]. | Match changed bytes to each deadline. Test rescheduling. |
| Conventional DCI, gaming and video | Ciena reports EdgeUno raised capacity per channel from 200 to 400 Gbit/s using an integrated optical system [8]. | Ordinary traffic can justify a purchase the incumbent already covers. |
| Regional or long-haul backbone | CoreWeave reports training, inference and replication on its network [9]. | Locate operator, terminals and spare capacity. |

### 1.2 Identify a purchase trigger

- **Measure traffic.** Align simultaneous flows by direction and failure state. Payload Gbit/s = 8 × decimal GB crossing ÷ available seconds. Count replication, retries, overhead and reserve once.
- **Size the shortfall.** Subtract usable installed and committed headroom. Size symmetric service to the larger directional shortfall. Without measurements, demand is unknown.
- **Check for a separate purchase trigger.** A documented replacement or second-source requirement can qualify even at flat load.

OIF’s path measurements imply about 5 microseconds/km one way or 1 ms round trip on symmetric 100 km fiber [10]. Multiply by sequential exchanges, adding serialization, queuing, error correction and switching. More bandwidth cannot overcome excessive propagation delay.

For Direct Connect, Amazon Web Services counts bonded ports as one connection and applies a 120-second complete-failure test [11]. A shorter interruption could stop a job. Verify shared ducts, power, alternate capacity and actual frame loss through recovery [12, 10].

## 2. Architecture alternatives

Direct detection reads light intensity. Coherent receivers also recover phase. ZR and extended-reach ZR+ are coherent transport profiles. Shorter-reach coherent-lite must beat existing campus equipment on equivalent service.

### 2.1 E8.4 • Match both endpoints

B1 pairs service cases M with product families P. InnoLight reports 400G coherent mass production, 400ZR development and separate supplier and product-code approvals [13, 14, 15]. Customer-specific releases and unallocated qualified units remain unknown.

Native 800GE serves one indivisible client. An aggregate combines separate clients that can fail together [19]. Passive links here use no optical amplifier. A decibel (dB) measures a ratio such as loss. A dBm reading gives absolute optical power relative to one milliwatt.

| Case and matching service | Competitor or physical condition | InnoLight position |
|---|---|---|
| M01 amplified metro, 400GE over 100 km | At 100 GHz spacing, 400ZR requires 26 dB optical signal-to-noise ratio (OSNR) per 12.5 GHz before route penalties at −12 to 0 dBm receiver input [16]. | Audit P01 order code and existing sales. |
| M02 regional 400GE | OpenZR+ tests found startup failures in short trials. Separate routes covered 75 km and 430 km, the latter with two optical switches and five inline amplifiers [17]. | P02 400G ZR+ offered [13]. Verify coding, filters and restart. |
| M03 aggregate 100 km | OIF shows TeraHop 2×400GE and separately 8×100GE on Juniper QFX5241-32OD with Cisco 1001 line equipment [2]. | P03 800ZR offered [13, 18]. Verify physical ports separately. |
| M04 native 800GE at 100 or 120 km | OIF distinguishes native and multiplexed clients within a single amplified 80–120 km span without optical add/drop [19]. | P03 native support unknown. Reject transfer from M03 [2]. |
| M05 campus at 10 km | Matched Cisco LR4 direct detection allows 6.3 dB loss at 10 km. Mixing with LR4-6 limits reach to 6 km [20]. OIF 800LR separately supports 1×800GE or 2×400GE [21]. | P04 LR2 demonstrated [18, 15]. Check client mapping and displacement of InnoLight optics. |
| M06 campus at 20 km | Cisco coherent ER1 claims 45 km and over 12.5 dB without amplification [22]. Compare split circuits on two pairs against passive 800ZR advertised to 75 km [23]. | TeraHop announced LR2 beyond 20 km [24]. Verify simultaneous split clients on one pair for each alternative. |
| Long haul | Cisco quotes over 1,000 km for a different ZR+ mode [23]. | Compare managed wavelengths with supported transport systems and regeneration. Do not transfer that reach to P03. |

The 2018 ER8 direct-detection proposal used a 10 dB minimum insertion loss in its 30 km and 40 km budgets [43]. Check minimum loss separately for M06 at 20 km. Price ER8 only if an approved part meets loss, overload, fiber and support requirements. Cisco ER1 is coherent [22].

- **Passive routes.** Check receiver sensitivity after worst loss and repair reserve, then check overload at minimum loss.
- **Amplified 800ZR.** Verify receiver input of −9 to 0 dBm, 150 GHz spacing and 27 dB OSNR per 12.5 GHz before route penalties [19].
- **Endpoint pairing.** OIF measured 28.0 versus 24.8 dB across transmitters for one anonymous native receiver under a 30-second error-free criterion [25]. Recheck actual peers, operating temperature and end-of-life margin under full load.
- **Latency.** Measure each product code. For a single 400GE client, Cisco lists round-trip delays of 7.9 and 4.7 microseconds for its legacy ZR-S and ZRP-S respectively [26].

Junos 25.4R1 restricts 8×100GE to even ports and limits the next odd port to at most 2×400G and 2×100G [27]. This post-demonstration release documents host features only [2, 27]. The 32-port model has 16 even positions [27]. Usable high-power capacity remains unknown. Price only actual displaced services. Prefer the two-client test when demand is comparable.

### 2.2 E8.6 • Buyer economics

With one module per endpoint per line, unprotected M03 uses four split or two aggregate modules (B2-ASM-003, 005). Fully independent duplication doubles both counts. One module failure could interrupt both clients. Equalize protection first. Accelink ceilings imply 4 × 18 = 72 W versus 2 × 29.5 = 59 W across endpoints [28]. Operating savings and P03 watts remain unknown.

Compare initial outlay plus 2027–2031 nominal annual costs in one transaction currency without discounting. Include nonrecoverable taxes and duties once in delivered prices. Exclude financing, recoverable taxes and income tax. Count commissioning, displaced ports, fiber, software, spares, service, remediation and exit net of recoveries once. Annual electricity cost = measured average watts × energized hours × facility multiplier × tariff per kWh ÷ 1,000.

**Unit price ceiling = (lowest total cost among compliant alternatives − candidate costs excluding module purchases) ÷ candidate modules purchased.** A negative ceiling rules out positive prices.

The Buyer cost tab tests M03 against two 400ZR lines only. Accelink advertises 1×800G, 2×400G and 8×100G electrical interfaces on its 800G module [28]. Other participants also demonstrated aggregate mappings [2]. Verify their releases and performance, then reprice against supported aggregates and reuse before crediting savings. Marvell’s comparison with traditional racks cannot establish savings against existing modules [29].

**Campus cost, M06 (B2-ASM-014).** If LR2 carries two 400GE clients on one fiber pair at 20 km, compare it with two fixed-wavelength ER1 pairs at equal protection [22, 24]. In the same currency over 2027–2031, LR2 beats split only if **R > (K − F) ÷ 5**.

- **K** is the five-year cost of LR2 minus the split design, excluding fiber from both.
- **F** is the avoidable upfront cost of the second pair.
- **R** is its constant avoidable annual rent.

Sunk costs yield no saving. An unavailable pair eliminates that split design. Check every compliant one-pair alternative separately [23].

## 3. Purchasing behavior

Customers can specify a carrier’s service while the original equipment manufacturer (OEM) retains part approval. Verify who buys and replaces failed modules.

### 3.1 E8.6 • Purchasing chains

Solid arrows document only the stated duty or process. Dashed chains are generic hypotheses.

| Chain | Responsibility | Evidence still needed |
|---|---|---|
| C01 filed agreement | Microsoft ━▶ CoreWeave reserved services. CoreWeave ━▶ diverse fiber to agreed edge locations and vendor negotiations. Effective 22 February 2023 [30]. Filed 3 March 2025 [32]. | Line buyer and order terms unknown. |
| C02 published process | Customer ━▶ facility cross-connect. Under separate hyperscaler authorization CoreWeave ━▶ facility with cost pass-through. Dedicated 400G uses LR4 [31]. Virtual access can reuse ports [31]. | No connection to C01 established. |
| C03 direct | Network operator ┄▶ procurement desk ┄▶ approved optics seller | Title, replacement liability and independent lot. |
| C04 OEM design-in | Operator ┄▶ OEM ┄▶ approved supplier through OEM or appointed manufacturer | Released parts list and component order. |
| C05 managed | Tenant ┄▶ carrier ┄▶ equipment provider | New physical requirement after capacity reuse. |
| C06 public | Authority ┄▶ prime contractor ┄▶ eligible supplier | Funded network lot and substitution authority. |

InnoLight cites customary credit of 30–75 days direct and 30–100 days for distributors [13]. Verify actual payment and cancellation terms. Microsoft represented 62% of CoreWeave’s 2024 revenue [32]. CoreWeave’s top two customers accounted for approximately 30% and 24% of Q3 2026 revenue, compared with one at 67% in Q3 2025 [44]. The quarterly figures omit names. Verify the debtor and recourse on each order. Anchor customers offer no automatic guarantee.

## 4. Attractiveness, product fit, procurement access, incrementality and differentiation

Multiple intermediaries can claim the same service. Match the operator, unordered endpoints, contractual service obligation and overlapping dates (B2-ASM-001). Keep directions, routes, client mappings and alternative protection designs under that service. Split only separately contracted concurrent obligations. Count shared equipment once. Reject any route without product fit, a plausible buyer or permission to supply.

### 4.1 E8.5 • Slide 8 investigation priorities

**A** means attractive, **C** conditional, **U** unknown and **X** unattractive. Overall A requires evidence on every dimension. C permits inquiry only. Actual optics purchasers and existing channel ownership remain unknown for open rows. Claims use B2-CLM IDs.

| Generic segment | Demand | Fit | Access | Increment | Edge | Overall | Authority, buyer hypothesis and objection | Claims |
|---|---|---|---|---|---|---|---|---|
| S01 open wholesale carrier | A | C | C | U | U | C | Carrier specifies, operator or OEM buys. Price outage exposure. | 040,055 |
| S02 networking OEM | C | C | C | U | U | C | Platform team approves. OEM or factory buys. Own-brand margin can block change. | 006,014 |
| S03 independent neocloud | C | C | C | U | U | C | Specialized computing cloud buys terminals. Confirm terminal control and financing. | 041,058 |
| S04 hyperscaler-backed neocloud | C | U | C | U | U | C | Operator or anchor controls changes. Verify operator mandate and payment risk. | 031,059 |
| S05 regional cloud | C | C | C | U | U | C | Cloud owns recovery network. Small orders may not pay for support. | 027,056 |
| S06 active colocation network | C | C | C | U | U | C | Network affiliate buys only for an uncovered backbone upgrade. | 032,053 |
| S07 passive landlord | X | X | X | X | X | X | Follow the tenant or carrier. | 039 |
| S08 sovereign AI | U | U | U | U | U | U | Public compute selection leaves prime contractor, security and network scope open [33]. | 048,052 |
| S09 authorized integrator | C | C | C | U | U | C | Prime buys if authorized. Check acceptance holdbacks. | 009,047 |
| S10 service-only tenant | C | X | X | X | X | X | Redirect to transport provider. | 039,053 |
| S11 closed or fully captured supply | A | C | X | X | X | X | Reopen only on a changed lot or incremental value. | 044 |

### 4.2 Source tensions

#### 1. Open routers can still carry bundled optics

Ciena reports that EXATEL chose modules across router brands [1] and regional cloud provider EdgeUno used an integrated Ciena platform [8]. Ciena also reports that Momentum used its 400ZR on existing third-party routers alongside Ciena line equipment and its management controller [45]. Router diversity can leave one optical supplier in place. These accounts leave purchase lots and replacement terms unknown.

Telecom Infra Project’s MANTRA group seeks multiple optical suppliers. Dedicated metro links simplify control. In MANTRA’s shared design with reconfigurable optical add/drop equipment, troubleshooting requires correlating module and line alarms [46]. A separate MANTRA trial integrated two different 400G ZR+ modules but encountered limits on monitoring [47]. Test a dedicated route first. Require fault isolation across layers before advancing shared transport.

Public tender coverage was limited and Juniper’s compatibility tool returned only a menu. Juniper withholds support for modules it neither qualifies nor supplies, while unrelated host troubleshooting can remain available [34]. Put direct sales ahead of OEM design-in only if an independent lot permits substitution and assigns equivalent replacement support.

#### 2. Distributed training has radically different network demands

Google kept model parallelism within SuperPods and synchronized data across them [4]. The cited OpenDiLoCo run spent about 67.5 minutes computing locally between exchanges [5]. Its collective exchange averaged 300 seconds [5]. Estimate transfer load over that shorter window. At identical site counts, frequent synchronization and infrequent updates can require different bandwidth [4, 5].

#### 3. Passive reach alone cannot carry the economics

A passive alternative can also avoid amplifier costs [22, 23]. Ciena reports Lightpath halved handoffs with optical protection while meeting a sub-50 ms switching requirement [35]. Price only genuinely avoidable physical resources.

#### 4. Hardware responsibility can coexist with restricted switching

Obtain the controlling order. Microsoft retains change rights [30]. CoreWeave’s separate OpenAI agreement permits equivalent substitutions without delay, adverse service impact or change to the order’s technical specifications [36]. Actual or reasonably expected specification changes require prior written consent [36]. Assess service subcontracting consent separately from hardware sourcing.

InnoLight disputes its 8 June 2026 US listing under §1260H, published 10 June [13, 37]. Two later removal excerpts concern other firms [38]. Defense procurement §805 distinguishes covered direct contracts from 30 June 2026 and included goods or services from 30 June 2027 [39]. Later law addresses financing and commercial clauses [40]. Hold exposed purchases for counsel on current listing, control, contract date, component and connection exceptions, clauses and relief. Exclude confirmed prohibitions without inferring a private-market ban.

#### 5. An apparent new sale may be captured already

Management reported overseas coherent DCI sales in April 2024 [41]. In the first quarter of 2026 distribution-sector Customer D generated CNY 1,401.0 million against group distributor revenue of CNY 288.5 million [13]. At displayed precision and common scope, even assigning all distributor sales to D leaves CNY 1,112.5 million classified direct [13]. The ultimate user, coherent content and resale remain unknown.

InnoLight describes TeraHop Pte and its subsidiaries as its international hub for manufacturing and some sales, marketing and research functions [13]. Verify the seller, approved factory and warranty obligor on the actual bid.

## 5. Account-screening criteria for B4a and B4b

Keep unverified opportunities outside the cash-flow forecast.

**G01–G04, B4a.** Require dated scope, an open purchasing window, a compatible mode and a plausible buyer and approver. G02 accepts residual demand or separate dated evidence of a replacement or required second source on an existing service. Spare capacity rules out a growth claim where it covers the full requirement. Follow S01/S02 with S03–S05 controlling terminals. Trace S06/S09 upstream.

**G05–G08, B4b.**

- **G05.** Confirm the legal buyer, rights and eligibility.
- **G06.** Confirm the approved part, firmware, port, peer, approved factory and uncommitted qualified units. Find the latest start by working back from the required date along the qualification and delivery critical path.
- **G07.** Reconcile partner and internal orders for growth, replacement and second sourcing alike.
- **G08.** Obtain matched bids and buyer evidence of a delivery, recovery or cost advantage.

Stop for incompatibility, late delivery, prohibited supply, full capture or a superior incumbent.

**G09, GB2.** Reassess after B3 geographic and B4b purchasing checks. The forward baseline (SQ) includes existing teams, commitments and planned overseas engineering and customer support where funding and timing are credible [13]. InnoLight describes supplier and product-code certification as its usual process [15]. Verify both approvals even for existing customers. Separate orders from indications. Broad order commentary cannot allocate coherent units [42].

Compare proposed additional coverage (INIT) against SQ and the best feasible alternative (ALT), including a new supported partner route if available. Require positive value for INIT − SQ and INIT − ALT using B6 annual cash after displacement, qualification, support, investment, tax and working capital. Incremental supplier cash remains unknown.

## Sources

[1] Ciena. “EXATEL Selects Ciena’s WaveLogic 5 Nano ZR+ Pluggables for Multi-vendor Network.” 2025-04-30, Key Facts, especially second bullet and CTO quote. (B2-SRC-023) https://www.ciena.com/about/newsroom/press-releases/exatel-selects-cienas-wavelogic-5-nano-zr-pluggables-for-multi-vendor-network

[2] OIF. “400ZR, 800ZR, Multi-span Coherent Pluggables Interoperability Demo.” event 2025-09-29, publication date unresolved, Slide 9 upper diagram position 6 and lower 11. (B1-S19) https://www.oiforum.com/wp-content/uploads/400ZR-and-more-ECOC-25-booth-slides-final.pdf

[3] Llama Team, Meta. “The Llama 3 Herd of Models.” 2024-11-23, §3.3.1 p9, §3.3.3 p12. (B2-SRC-001) https://arxiv.org/abs/2407.21783

[4] Gemini Team, Google. “Gemini. A Family of Highly Capable Multimodal Models.” 2025-05-09, §3 Training Infrastructure, first four paragraphs. (B2-SRC-026) https://arxiv.org/html/2312.11805v5

[5] Jaghouar, Ong and Hagemann. “OpenDiLoCo. An Open-Source Framework for Globally Distributed Low-Communication Training.” 2024-07-10, pp5–6 Globally Distributed Training Setting and Fig 8, Table 2. (B2-SRC-020) https://arxiv.org/abs/2407.07852

[6] Zhong et al., USENIX. “DistServe. Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving.” 2024-07, OSDI pp198–201 §§3.3,4.2,6.1. (B2-SRC-019) https://www.usenix.org/system/files/osdi24-zhong-yinmin.pdf

[7] Choudhury et al., USENIX. “MAST. Global Scheduling of ML Training across Geo-Distributed Datacenters at Hyperscale.” 2024-07, pp565,567,569. (B2-SRC-003) https://www.usenix.org/system/files/osdi24-choudhury.pdf

[8] Ciena. “EdgeUno Improves Network Connectivity in Brazil and Mexico with Ciena’s WaveLogic 5 Nano 400ZR Pluggables.” 2023-09-13, Opening four paragraphs. (B2-SRC-024) https://www.ciena.com/about/newsroom/press-releases/edgeuno-improves-network-connectivity-in-brazil-and-mexico-with-cienas-wavelogic-5-nano-400zr-pluggables

[9] CoreWeave, SEC. “Form 10-K.” 2026-03-02, pp6–7 Networking Backbone and Foundational Infrastructure. (B2-SRC-027) https://www.sec.gov/Archives/edgar/data/1769628/000176962826000104/crwv-20251231.htm

[10] OIF. “Interoperability With Optical Protection Switch • ECOC 2025 Plugfest.” 2025-09, p6 path difference. (B1-S67) https://www.oiforum.com/wp-content/uploads/ECOC-2025-OPS-White-Paper-Final.pdf

[11] Amazon Web Services. “AWS Direct Connect Service Level Agreement.” 2026-07-24, Multi-Site Redundant SLA, Exclusions and Definitions. (B2-SRC-022) https://aws.amazon.com/directconnect/sla/

[12] IETF, Kompella and Rekhter. “Routing Extensions in Support of Generalized Multi-Protocol Label Switching (GMPLS).” 2005-10, §2.3 p9. (B2-SRC-005) https://www.rfc-editor.org/rfc/rfc4202.html

[13] Zhongji InnoLight. “GLOBAL OFFERING.” 2026-07-22, pp37–38,47,153,166–167,169,172,181–184,229,274,I-29(c). (H82) https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0722/2026072200013.pdf

[14] Zhongji InnoLight. “中际旭创股份有限公司投资者关系活动记录表 • 2025-008.” 2025-08-27, Q12 pp4–5. (B1-S07) https://pdf.dfcfw.com/pdf/H2_AN202508271735519389_1.pdf

[15] Zhongji InnoLight. “2026 INTERIM REPORT.” 2026-09-11, pp7–9, 14. (H45) https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0911/2026091100356.pdf

[16] OIF. “OIF-400ZR-03.0 Implementation Agreement.” 2024-10-08, pp63,72. (B1-S25) https://www.oiforum.com/wp-content/uploads/OIF-400ZR-03.0.1.pdf

[17] OpenZR+ MSA. “Multi-Vendor 400G Coherent Optical Transceiver Interoperability Testing.” 2023-12, pp8,11,14–16. (B1-S30) https://openzrplus.org/wp-content/uploads/2024/04/openzrplus_whitepaper_rev0_92_2023-12-19_final.pdf

[18] Zhongji InnoLight. “中际旭创:2026年半年度报告.” 2026-08-22, pp10–12, 14, 24, 31, 184. (S081) https://static.cninfo.com.cn/finalpage/2026-08-22/1225491753.PDF

[19] OIF. “OIF-800ZR-01.0 Implementation Agreement.” 2024-10-08, pp9,20–21,55,60,63,65. (B1-S24) https://www.oiforum.com/wp-content/uploads/OIF-800ZR-01.0.pdf

[20] Cisco. “Cisco 400G QSFP-DD Cable and Transceiver Modules Data Sheet.” 2026-03-03, QDD-400G-LR4-S, Tables 2 and 8, optical and reach tables. (B1-S69) https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/datasheet-c78-743172.html

[21] OIF. “OIF-800LR-01.0 Implementation Agreement.” 2025-04-01, pp9–10,25–26,31. (B1-S26) https://www.oiforum.com/wp-content/uploads/OIF-800LR-01.0.pdf

[22] Cisco. “Cisco 400G QSFP-DD ER1 Optical Module Data Sheet.” 2023-12-05, Tables 1–2 and unamplified description. (B1-S70) https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/nb-06-400g-qsfp-dd-er1-opti-mod-ds-cte-en.html

[23] Cisco. “Cisco QSFP-DD and OSFP 800G ZR/ZR+ Coherent Optics Modules Data Sheet.” 2026-07-13, Platform support and Tables 1–3. (B1-S31) https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/qsfp-dd-osfp-800g-zr-zr-plus-coherent-optics.html

[24] TeraHop. “TeraHop to Show Case Advanced Optical Transceiver Solutions for AI/DC at ECOC 2025.” 2025-09-26, Main booth list item 3. (B1-S15) https://terahop.com/newsinfo/143.html

[25] OIF. “OIF 800ZR Plugfest Measurements White Paper OFC 2026.” 2026-03, pp1–3 §2–4 Table 1, receiver G. (B1-S23) https://www.oiforum.com/wp-content/uploads/OFC-2026-800ZR-Plugfest-White-Paper-Final.pdf

[26] Cisco. “Cisco 400G Digital Coherent Optics QSFP-DD Optical Modules Data Sheet.” 2021-10-15, Physical specs, latency rows. (B1-S33) https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/datasheet-c78-744377.html

[27] Juniper Networks. “Junos OS Evolved Release 25.4R1.” 2026-12-13, Cover 13 Dec, rev 13 dated 14 Dec, pp152,179 Interfaces and pp195–196 high power mode. (B2-SRC-030) https://www.juniper.net/documentation/us/en/software/junos/release-notes/25.4/junos-evo-release-notes-25.4r1/junos-evo-release-notes-25.4r1.pdf

[28] Accelink via OIF. “Accelink products at OIF booth • ECOC 2026.” event 2026-09-21, publication date unresolved, p2 OSFP and QSFP-DD feature lists. (B1-S43) https://www.oiforum.com/wp-content/uploads/OIF_Demo_ECOC26_Promo_Material_CICT-Accelink_final.pdf

[29] Marvell. “Marvell Launches Industry’s First 800G ZR/ZR+ Modules for Data Center Interconnects.” 2023-08-23, COLORZ 800 economics, notes 1–2. (B1-S37) https://www.marvell.com/company/newsroom/marvell-launches-industrys-first-800G-zr-zr-plus-modules-for-data-center-interconnects.html

[30] CoreWeave and Microsoft, SEC. “Master Services Agreement, Exhibit 10.23.” 2025-03-03, §§1(h), 2(c)–(h), 5(a), 11(b), 12, 13(e), signature p13. (B2-SRC-007) https://www.sec.gov/Archives/edgar/data/1769628/000119312525044231/d899798dex1023.htm

[31] CoreWeave. “Direct Connect.” 2026-12-14, Network requirements, Provisioning workflow, Billing. (B2-SRC-009) https://docs.coreweave.com/docs/products/networking/direct-connect

[32] CoreWeave, SEC. “Form S-1.” 2025-03-03, cover, pp27–28,98–99,135,149,152, Item 16, Exhibit 10.23 index entry. (B2-SRC-006) https://www.sec.gov/Archives/edgar/data/1769628/000119312525044231/d899798ds1.htm

[33] European Commission. “AI Factories.” 2026-11-25, Opening, Bridging AI Innovation and Trust, Background. (B2-SRC-021) https://digital-strategy.ec.europa.eu/en/policies/ai-factories

[34] Juniper Networks. “QFX5241-32OD Switch Hardware Guide.” 2026-11-21, p62 Transceiver support caution. (B1-S71) https://www.juniper.net/documentation/us/en/hardware/qfx5241-32od/qfx5241-32od.pdf

[35] Ciena. “Lightpath Deploys Industry’s First 400G Protected Circuit Utilizing Power-Efficient Ciena WaveLogic 5 Nano Coherent Optics.” 2024-09-25, Opening and Key Facts on handoffs. (B2-SRC-025) https://www.ciena.com/about/newsroom/press-releases/lightpath-deploys-industrys-first-400g-protected-circuit-utilizing-power-efficient-ciena-wavelogic-5-nano-coherent-optics

[36] CoreWeave and OpenAI OpCo LLC, SEC. “Master Services Agreement – Bare Metal Environment, Exhibit 10.1.” 2025-09-25, §2(a)–(c) pp2–3, §13(e),(h). (B2-SRC-028) https://www.sec.gov/Archives/edgar/data/1769628/000119312525216497/d17274dex101.htm

[37] US Department of Defense, Federal Register. “Notice 2026-11571, Chinese military companies under §1260H (official index excerpt).” 2026-06-10, Supplementary information, name entry via Federal Register API excerpt. (B2-SRC-032) https://www.federalregister.gov/api/v1/documents.json?conditions%5Bterm%5D=%22Zhongji%22&conditions%5Bagencies%5D%5B%5D=defense-department&order=newest&per_page=3

[38] US Department of Defense, Federal Register. “Notices of Removal of Designated Chinese Military Companies, 2026-25537 and 2026-22840.” 2026-12-16, Supplementary excerpts Nov 10 and Dec 16. (B2-SRC-033) https://www.federalregister.gov/api/v1/documents.json?conditions%5Bterm%5D=%22delist%20the%20following%20entity%22&conditions%5Bagencies%5D%5B%5D=defense-department&order=newest&per_page=3

[39] US Congress • GovInfo. “FY2024 National Defense Authorization Act, Public Law 118-31.” 2023-12-22, §805(a)–(c), 137 Stat. 315–317. (B1-S83) https://www.govinfo.gov/content/pkg/PLAW-118publ31/html/PLAW-118publ31.htm

[40] US Congress, GovInfo. “FY2026 National Defense Authorization Act, Public Law 119-60.” 2025-12-18, §845 at 139 Stat 977 and §1821 at 139 Stat 1245–46. (B2-SRC-031) https://www.govinfo.gov/content/pkg/PLAW-119publ60/html/PLAW-119publ60.htm

[41] Zhongji InnoLight. “投资者关系活动记录表 • 2024-003.” 2024-04-30, Q3 p2. (B1-S66) https://pdf.dfcfw.com/pdf/H2_AN202404301632070948_1.pdf

[42] Zhongji InnoLight. “中际旭创:投资者关系活动记录表20261029.” 2026-10-29, Q13 and Q17–18 pp7–8. (S036) https://pdf.dfcfw.com/pdf/H2_AN202610291831188830_1.pdf

[43] Chang, Wang and Liu, IEEE P802.3cn. “400GBASE-ER8 40km SMF PMD Preliminary Specification Proposal.” 2018-11, slides 5, 8–9, 13 and 15. (B2-SRC-036) https://www.ieee802.org/3/cn/public/18_11/chang_3cn_01b_1118.pdf

[44] CoreWeave, SEC. “Form 10-Q.” 2026-11-12, Q3 2026, p16 Note 2 Significant Customers, p65 Risk Factors. (B2-SRC-029) https://www.sec.gov/Archives/edgar/data/1769628/000176962826000465/crwv-20260930.htm

[45] Ciena. “Momentum Deploys Ciena’s 400ZR Technology for High-speed Cloud On-ramps.” 2023-11-02, opening four paragraphs. (B2-SRC-035) https://www.ciena.com/about/newsroom/press-releases/momentum-deploys-cienas-400zr-technology-for-high-speed-cloud-on-ramps

[46] Telecom Infra Project. “MANTRA. IPoDWDM Use Cases Definition v1.0.” 2024-04, pp16–17. (B2-SRC-014) https://cdn.mediavalet.com/usva/telecominfraproject/NE6PpV3_AEeHUcO9e_xU_Q/JEX4aliyIU6ShT8RT90Bsg/Original/TIP_OOPT_MANTRA_IPoDWDM_Use_Cases_Definition_v1.0%20-%20FINAL%20GREEN%20DOCUMENT.pdf

[47] Telecom Infra Project. “MANTRA. IPoDWDM PoC 2024 results readout v1.0.” 2024-12, pp17,47,51–52. (B1-S75) https://www.telecominfraproject.com/_files/ugd/46d7b6_c61d2e6d25034bcea9973c852eeece6a.pdf

## B2 v001 handover

**Brief 2.0 • prepared 20 December 2026 • through 19 December 2026 • provisional.** Reviewed scoped 00 and B1 controls, mode definitions and reconciliation, technical standards, demonstrations, contracts, operating studies and Chinese and English company disclosures. Later internal instructions govern method only. B3 and B4b outcomes are unavailable. B2 adds purchasing and substitution screens. The investment thesis remains insufficiently evidenced.

- Slide 8 pairs S01/S02 once. B2-CLM-040–042, 055, 066. Use EXHIBITS/E8.5_segments.csv and E8.6_edges.csv.
- Slide 9 tests purchasing rights and timing. B2-CLM-031, 059–060, 065. Use E8.4_applications.csv, E8.4_modes.csv and E8.6_gates.csv.
- Slide 11 compares delivered cost and incremental cash. B2-CLM-008, 011, 037, 044, 067–068. Use E8.6_benchmarks.csv and MODELS/B2_buyer_tests.xlsx.

First request the order, buyer rights and recourse. R07 needs channel coverage and contribution. R06 needs available qualified lots.

COR1 extends 00-CLM-007 with historical sales. COR2 narrows 00-CLM-007/014 by service. COR3 restricts modeling use of 00-CLM-011/013 under B1-CLM-046. Exclude aggregate margins. Use CLAIMS.csv for classifications, SOURCES.csv for original locators and ASSUMPTIONS.csv for B2-ASM-001–014. B6 receives eligible architectures only after GB2.
