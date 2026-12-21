# Working across Codex threads with GitHub

**The private repository’s main branch is the authoritative shared record.** Cloud tasks have independent files. New threads see committed changes after the branch has been pushed, reviewed and merged and their checkout has been refreshed. Use a fresh thread per assignment and the same thread for its revisions.

## Before launch

PMO records Franz’s decision and the exact released input versions in the tracker, gate log and change log. PMO prepares `05_Quality_Control/INPUTS_<ID>_<version>.csv` with columns `path,sha256` for the authorized handover files, supporting sources and release note. Use project-relative paths and include conditions. Never distribute restricted originals or private links in a release. Record a narrowly approved alternative separately if an input was deferred or stopped.

After the release is merged, PMO runs `python3 05_Quality_Control/thread_check.py <ID> --version <version>` on that clean revision. Preview mode prints the input fingerprint and stops. Give the specialist the full main commit SHA, fingerprint, exact prompt, version and conditions. An upstream change requires PMO to check scope and refresh affected inputs.

## Copy into a fresh thread

> Use the private Embracethepain/Semiconductor_InitialDD checkout. Read AGENTS.md and the project controls. Fetch origin/main and compare it with the release commit supplied by PMO. Verify the approved assignment, version, gate and fingerprint before research. If the checkout, permission or release differs, report the discrepancy to PMO. Work only in your assigned output folder on a new branch. After review, return the commit SHA, pull request link, validation results and unresolved questions. Do not edit the shared registers or launch other assignments.

## Specialist procedure

Select the repository and main in the cloud task. If the repository is unavailable, stop at setup and restore access. Protect existing local work by using a fresh checkout when the current one is dirty. Substitute the actual values supplied by PMO for the placeholders below.

```sh
git remote get-url origin
git status --short --branch
git fetch origin main
git rev-parse origin/main
```

Confirm the owner and repository, a clean tree and the full release SHA. Keep credential-bearing URLs out of messages. In the clean checkout, use the approved release.

```sh
git switch -c assignment/<ID>-<version> origin/main
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py <ID> --version <version> --expect <fingerprint>
```

If GitHub is available only through the connector, use the same release commit and a branch from that commit. If validation reports HOLD, resolve the named issue before starting. Check the active version in the gate log separately. Neither fingerprint nor branch access grants authorization.

## Submit for review

Write the Section 6 deliverables, preserving prior accepted versions. Stage specific approved files. Review the content including embedded links and PDF annotations. The index check covers common risks and cannot establish redistribution rights or find every possible secret.

```sh
git add -- <reviewed-paths>
git diff --cached --stat
git diff --cached --check
python3 05_Quality_Control/review_index.py
git commit -m "<ID> <version> submit evidence and handover"
git push -u origin assignment/<ID>-<version>
```

Open a pull request to main with the [review checklist](../.github/pull_request_template.md). Inspect the actual proposed files and changes against the original prompt, exact inputs and acceptance criteria. Request targeted corrections in the same assignment thread. Record the approved disposition, scope and any downstream changes separately. PMO manages shared records through a separate `pmo/<topic>` branch. Review and merge only after resolving material issues or documenting approved conditions.

If a task cannot push, preserve its completed output and transfer a reviewed, sanitized ZIP to PMO with its base SHA and a file manifest. PMO checks and imports it on the assignment branch. The transfer itself does not update main.
