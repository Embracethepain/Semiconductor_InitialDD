# A5a-M01 · Reproduce the static screen

**v001.** This is a reconstruction of categorical judgments and an illustrative component-balance test. It has no live order, supply, financing, price or valuation input. The Excel workbook recalculates the funnel and set example. The signed decision perimeter remains held.

## Rebuild locally

Run from the root of an extracted copy of v001. The main build and independent checks use Python 3 standard libraries. Do not run with assertions disabled.

    python3 MODELS/build.py
    python3 MODELS/supplement.py
    python3 MODELS/verify.py

To verify the project inputs as well, use the authorized release root with the approved 104 files and 11 navigation or trace files. These are deliberately excluded from the delivery package.

    python3 MODELS/verify.py --release /path/to/approved/project

The optional PDF build uses Python ReportLab and Liberation Sans. Edit the font location for a different operating system. The optional workbook build needs Node with @oai/artifact-tool resolvable in the project. Build on a copy. The renderer writes review images and the spreadsheet exporter may write inspection diagnostics.

    python3 MODELS/brief.py
    mkdir -p .private/book
    python3 MODELS/book_input.py .private/book
    cp MODELS/book.mjs .private/book/book.mjs
    (cd .private/book && node book.mjs ../..)
    python3 MODELS/verify.py

The formula cache check compares 120 count cells, 480 status cells and 30 scenario cells against an independent reconstruction. It checks every rollup by original route order and stored letters. Set test cells B5:E5 are beginning emitters, F5 is orders and B8:F13 are the six changes and independent limits. For manual sensitivity use nonnegative integer stock, order and test counts. Never remove more emitters than are available. Each row resets to B5:F5. The Decision sheet counts the surviving P/C letters. Paths G:K hold the underlying ratings. The comparison text and records queue are frozen judgments. Editing cells alone does not update the written assessment.

## Frozen inputs and joins

- observations.csv contains public source observations. Its order reserves public claim numbers starting at 101, including gaps for excluded records. groups.psv, paths.psv and queue.psv are UTF-8 with a tilde separator. Never reorder frozen path rows. Groups use 01–24. A path's row number, starting at one, becomes PATH-01…38. CP01 and P01 in Excel expand to A5a-CP-01 and A5a-PATH-01.
- profiles.csv, rights.csv and mechanisms.csv are condensed mappings from the scoped A4 extracts. Preserve the A2 and A3 keys. Source I04 leads to the full A4 criteria. I05 and I06 lead to the rights and mechanism originals. The later scoped decision I01 controls authorization.
- build.py produces core E5.1–3, source, claim and assumption registers. supplement.py adds regional provenance, sensitivities, hypotheses, inherited treatments and the proposed decision. verify.py is independent of the build helpers. Assertions deliberately pin the submitted universe and outcomes. A changed universe or newly verified exposure needs a new controlled version.
- Read pipe-separated IDs as a set, never as independent confirmations. Evidence keys such as JP13 expand to A5a-SRC-JP13. Use the source locator, date, issuer and supporting record. An inherited source alias points to discovery history. It does not supply independent corroboration.

## Hyperresearch evidence checks

Used the local Hyperresearch v0.13.3 CLI. The optional command below indexes only the 117 eligible public observations into a separate local vault, runs text searches and compares literal matches. The supplied SEARCH_AUDIT.csv records both sets. No semantic provider or private project documents are required.

    python3 MODELS/evidence_search.py

The 15-source marker test can be run against the original local fetch cache if present. To recreate it in a fresh copy, the following optional command requests only public source URLs via Hyperresearch. Web content and extracted text can change, so preserve the original audit and compare changes with the issuer originals. A phrase match alone does not validate facts, stage, applicability, priority or dates.

    python3 MODELS/retrieval_check.py --fetch

Use the original signed tables for interpretation. MANIFEST.sha256 checks the delivered copy before any rebuild. A render may change timestamps. The ZIP excludes original reports, retrieval caches, working notes and private intake.
