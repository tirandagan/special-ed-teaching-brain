# Release Checklist

State as of 2026-12-08 for release 0.2.0 (maturity `market-ready`). A box is checked only where the item was verified; unchecked items carry a note saying what is missing. The 0.2.0 results below were reproduced on the downloaded GitHub assets, not only on the working tree.

## Release 0.2.0 Record

- [x] Audit 100/100, SSS+, no critical failures (`brainstein audit-brain`): run on the unzipped published source package; categories adapters 4/4, brand 10/10, demo 8/8, release 10/10, sources 14/14, spec 6/6, substance 36/36, vault 12/12. Freshness is fresh with no stale sources.
- [x] Declarative evals 19/19 (`brainstein eval . --json`): 3 scaffold cases and 16 domain cases, all passing, on the same package.
- [x] Strict validation (`brainstein validate . --strict-vault`): passes with no warnings on the unzipped source package.
- [x] Package built from commit `4bd75c6` with `scripts/package_release.py --version 0.2.0`: three zips (template, sample vault, source), `RELEASE_MANIFEST.json`, and `SHA256SUMS`. The manifest records these checks: tracked files clean, untracked drift rejected, source scan, zip entry scan, zip content secret scan, zip content local-path scan, deterministic zip metadata, checksums validated.
- [x] Checksums verified: `SHA256SUMS` matches the four files it lists in `dist/`, and the five assets downloaded from the GitHub release are byte-identical to `dist/`, so the published files match `SHA256SUMS` too.
- [x] GitHub release `v0.2.0` published (not a draft, not a prerelease) with five assets: `RELEASE_MANIFEST.json`, `SHA256SUMS`, and the template, sample-vault, and source zips.
- [ ] Post-release changes are not in the published package: the assets were built from `4bd75c6`, and the repository has since gained a README refactor and research-brief status banners, plus an uncommitted pass that replaces leftover placeholder text in vault notes and reference files. Shipping them needs a new version and a rebuilt package, and `tests/fixtures/sample-vault.sha256` must be regenerated after any rebuild of `examples/sample-vault/` (the audit's demo determinism check fails on a stale hash).

## Product

- [x] README states buyer, promise, outputs, boundaries, and quick start (sections What it does, Quick start, Buyer, Outputs, Boundaries, Maturity gates, Research policy, Release).
- [ ] `SKILL.md` maps commands accurately. Not checked command by command in this pass; the audit's installability category is 100.
- [x] License and distribution stance is explicit: Apache-2.0 in `LICENSE`, and `PUBLISHING_NOTICE.md` states the rights boundary and the public-content policy (summaries, links, and short verified quotes only; no re-hosted books or student data).
- [ ] Third-party notices are current. `THIRD_PARTY_NOTICES.md` states it was reviewed 2026-12-08 for release 0.2.0 (no third-party runtime dependencies; works are cited, not re-hosted), but nobody re-read it against the final source list in this pass.

## Research

- [x] Maturity is documented and not overstated: the README status line and maturity gates match the audit (`market-ready`, score 100), `SKILL.md` says a scaffold is not a finished brain, and open evidence gaps are listed in `references/research-plan.md`.
- [x] `references/current-requirements.md` has dated official/primary sources: status researched 2026-12-08, with a table of federal sources (eCFR text current to 2026-12-04, Supreme Court opinions, the 2026-12-04 rescission notice) and a watch list for the 2027-01-07 refresh.
- [x] `references/source-ledger.json` lists dated official/primary sources, refresh dates, source types, and supported claims: 459 entries, all retrieved 2026-12-08 and verified; 307 evergreen, 54 due 2027-01-07, 98 due 2027-03-08. `references/claim-ledger.md` records 40 key claims with second-source marks.
- [ ] `references/source-map.md` explains import strategy and source schemas. It explains the import strategy; the ledger entry schema is documented in `.raw/research/BRIEF.md` and `references/source-manifest-template.md`, not in `source-map.md`.
- [x] `references/safety-gates.md` lists refusal rules and failure paths: sections Refusal Rules (13), Safety Risks, and Release-Blocking Gates.
- [x] Stale source claims were browsed and refreshed before release: every ledger entry was retrieved on 2026-12-08, the release date, and the audit reports no stale sources. Four entries (`t12-x-03`, `t12-x-04`, `t12-x-06`, `t12-x-14`) are due again 2027-01-07 and the CDC vaccine page is on the watch list.

## Vault

- [ ] Template vault opens in Obsidian. `scripts/lint_vault.py --template` passes on the packaged template, but the vault was not opened in the Obsidian app in this pass.
- [x] Hot/Index/Wiki notes and hubs are connected: strict vault validation passes on the packaged source, and the concepts hub lists all 78 notes (QA report, `.raw/research/qa-report.md`).
- [ ] Raw sources stay immutable under `.raw/`. No hash manifest of `.raw/` exists to compare against, and the research briefs under `.raw/research/` were edited after the release tag.
- [ ] Deliverables cite source notes or raw-file hashes. The sample deliverables link source notes, but the sample Health Scorecard still lists source provenance as "Needs source intake"; the audit's source citation category is 100.
- [ ] `PUBLISHING_NOTICE.md` has been reviewed before public publish or ZIP release. The GitHub release is public, but no record shows the notice was reviewed first, and it still says the brain "is not public-ready until source review, rights review, vault lint, audit, and release packaging pass" although those now pass.

## Verification

- [x] `python3 -m compileall scripts special_ed_teaching_brain tests`: passes on the unzipped v0.2.0 source package.
- [x] `python3 tests/test_pipeline.py`: passes. Re-run on 2026-12-08 through `brainstein validate . --run-tests --strict-vault` and `brainstein audit-brain . --run-tests --strict` on `main` after the post-release fill work (it now includes `tests/test_banner.py`); the v0.2.0 package itself was built from `4bd75c6`.
- [x] `python3 scripts/build_demo_vault.py`: re-run on 2026-12-08 on `main` (via `brainstein demo`) after the post-release fill work, and `tests/fixtures/sample-vault.sha256` was updated to the rebuilt tree; the audit's sample-vault hash check (C5.2) passes.
- [x] `python3 scripts/package_release.py --version 0.2.0`: run for the release, with the checks listed in the record above.
- [x] No secrets, private client data, or local absolute paths in artifacts: the zip content secret scan and local-path scan passed, and strict validation of the extracted source package reports no local-path warnings. The brain stores no student data and no credentials.
- [x] Market-ready release is blocked unless audit score is at least 90 with no critical failures: the gate was met (score 100, no critical failures).
- [ ] `references/adapter-manifest.json` names real schemas, importer paths, synthesis modules, report renderers, fixtures, and tests before domain-adapted or market-ready release. Not done and not required for a knowledge brain, where the 16 domain declarative evals replace importers (see `references/adapter-plan.md`). The manifest still reads `status: scaffold` and `generic_only: true` with empty lists.
