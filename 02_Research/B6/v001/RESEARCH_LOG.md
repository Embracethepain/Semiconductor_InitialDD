# B6 · Source review and HyperResearch setup · v001

**Web search is active for this project.** Verified 20 December 2026 UTC on HyperResearch v0.13.3. The executable is /home/agent/.local/bin/hyperresearch. The project vault is /workspace/InnoLight_InitialDD. Its .hyperresearch/config.toml has web.provider set to keenable. Running from a nested B6 folder resolves the same vault. No account connection, key, new dependency or modification of installed code was required.

## Why the original search failed and what was verified

The installed hyperresearch/web/builtin.py implements URL retrieval. Its search method raises NotImplementedError. The research command in cli/research.py translates that into NO_SEARCH. The included web/keenable_provider.py supplies web results and fetch via the external Keenable service. Public keyless use is rate limited. The CLI's local note search is a separate command. Queries and retrieval targets sent to any external provider should consist only of public information. Do not pass private notes, proposals, file paths or account data.

The active checkout initially lacked a vault. I initialized a local research vault without installing platform integrations and set web.provider in it. The ordinary command below returned three OIF URLs plus a generated local synthesis on 20 December at 22:52 UTC. I verified the provider again from the assignment folder. The short receipt is [REVIEW/search_check.json](REVIEW/search_check.json). Generated notes are leads. Consult the original OIF document for technical facts.

~~~sh
cd /workspace/InnoLight_InitialDD
hyperresearch config get web.provider --json
hyperresearch research "OIF 800ZR implementation agreement 2024" --max 3 --json
~~~

**Persistence.** The active project's .hyperresearch/ and research/ are ignored by Git. This is a local vault setting. A new clone or unrelated vault may have different settings. For an existing vault on this installation, the setting is restored by running the following command at that vault's root.

~~~sh
hyperresearch config set web.provider keenable --json
~~~

For a fresh clone only, to recreate the same local setup without adding platform instructions, run the following from the intended project root with this v0.13.3 installation. The existence guard leaves any existing vault intact. No setup step is outstanding in the current project.

~~~sh
if [ ! -e .hyperresearch ]; then
  /home/agent/.local/share/venvs/hyperresearch/bin/python -c 'from pathlib import Path; from hyperresearch.core.vault import Vault; Vault.init(Path.cwd(), name="Public research", platforms=()).close()'
fi
hyperresearch config set web.provider keenable --json
hyperresearch config get web.provider --json
~~~

## Evidence process and limits

Market evidence ends on 19 December 2026 inclusive. All retrievals, calculations, review status and controls on 20 December are administrative. Search and synthesis metadata never determine an event date. No later operating information contributes to the case.

| Work | Originals and verification | Treatment |
|---|---|---|
| Project review | Controlling brief, blueprint, plan, prompt, PMO records, dictionary, nine shared CSV registers, 00 and B1–B4b handovers, keys, gates, links, classifications and named filing pages. [INPUTS.csv](INPUTS.csv) identifies 52 checkout files with use boundaries. | At commit 7080f7c86941264a8ab175a406e486f46c153fe6. Selected passages and relevant structured records, with no claim of reviewing every original in the project. |
| Missing local B5 | Read-only retrieval of 22 working files from assignment/B5-v001. Verified their Git blob IDs and recorded SHA-256. | Included handover, report, E10.2 and E10.3 route, eligibility and timing tables, methodology and registers. No formal acceptance found. No material was pushed. |
| HyperResearch retrieval | Before search was enabled, direct URL batch retrieval returned ten of twelve initial documents, including original Neos, Ciena, SURF and TenderNed texts. Checked H82 and H45 passages against public reports. | URL retrieval initially refused the two CNINFO report hosts. Direct HTTPS copies matched supplied S081 and S034 bytes by SHA-256. Primary passages and URLs in [SOURCES.csv](SOURCES.csv). |
| 中文 | Public searches for 中际旭创 相干 海外 DCI 销售 on CNINFO and for 12月18日 在岸人民币 收盘. Read 2024-003, 2026-010, H1 and Q3 originals and RTHK onshore close. | B6-SRC-001 confirms one management answer under different question numbering. B6-SRC-005 speaks to margin drivers. The onshore close is a secondary FX input under MD02. Use the same-day spot definition when replacing it. |
| English | Public OIF 800ZR, manufacturer 400G coherent QSFP-DD and Salumanus equipment-cost queries. Confirmed seller's calculation and site metadata, and checked technical sources, operator statements and procurement records. | 400G article has no firm publication date. English URL last modification on 14 Nov 2026 and page build marker 3 Dec support separate use as an illustration only. Search snippets, consumer listings and post-cutoff results excluded. |
| Conflicting access and dates | Direct access to the Neos and Ciena pages failed in an independent check. Their bodies were available through HyperResearch URL retrieval. The Neos body is dated 9 Dec 2026. Preserve conflicting page metadata as unresolved. | Do not multiply the issuer statement by republications. Direct routes for L01, L02 and C23 were unavailable in that check. The InnoLight product website did not supply usable new release evidence. No inference from missing pages. |
| Independent controls | [Engineering checks](subagents/engineering/Primary_checks.csv), [filings](subagents/filings/filing_checks.md) and [cash review](subagents/cashcheck/README.md). | The engineering file records that reviewer's access only. B6 cross-checked the decisive facts and performed separate integer, dated cash and source joins. |

H1 archive index and signature dates differ. Both precede the cutoff. The OIF demo's event date is known, exact web posting unknown. B1-S66 and B6-SRC-001 are a single meeting. All B6-CTL entries dated 20 December refer to project administration, definitions or analysis. Upstream locators are available separately in [UPSTREAM_SOURCES.csv](UPSTREAM_SOURCES.csv). Retained inherited company and account assessments are conditional. Restricted candidate records, private CRM, unreleased contracts, design files and management forecasts were not used. No counterparty was contacted.
