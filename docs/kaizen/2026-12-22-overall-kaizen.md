# Overall Kaizen, 22 December 2026

One cycle over the whole engine, requested by the owner and run unattended by Claude Code (Opus 5.6) on `main`. It started from commit `d6a1c90` with a clean tree. The method is the engine's [Kaizen skill](../../skills/10-controls-governance-and-fraud/kaizen-engine-and-product-improvement/SKILL.md).

## Outcome

- The engine held a wrong accounting rule: it let an SME elect an "accrual model" for government grants. It is corrected and guarded.
- Its default IFRS for SMEs tables did not say they described the 2015 edition, ten days before the 2025 edition becomes mandatory. They now do.
- The unit suite went from 64 of 66 to 75 of 75. The strict gate went from `fail` to `pass`.
- Uganda Revenue Authority sources could not be read, so every URA entry keeps its old dates.

## Scope and currentness gate

Audited: routing, skills, doctrine references, source register, tools, tests, hooks, packaging, CI and documentation. The Development engine's `research-currentness`, `source-evaluation` and `source-verification` skills were read before any edit.

| Source (read 2026-12-22) | Used for | Result |
|---|---|---|
| IFRS Foundation, [IFRS for SMEs page](https://www.ifrs.org/issued-standards/ifrs-for-smes/) | Edition dates | Third edition effective for periods beginning on or after 2027-01-01; amended November 2026. |
| IFRS Foundation, [Consolidation Exception project](https://www.ifrs.org/projects/completed-projects/2026/ifrs-for-smes-accounting-standard-consolidation-exception/) | New exception | Issued 2026-11-30, effective 2027-01-01. The issued text needs a sign-in and was not read. |
| IFRS Foundation, [third edition mark-up](https://www.ifrs.org/content/dam/ifrs/supporting-implementation/smes/2025/ifrs-for-smes-standard-markup.pdf) | Edition differences; Sections 16, 17, 24 and 25 | Read by paragraph. SHA-256 begins `35432b4136e5`. The Foundation says IASB members have not reviewed it. |
| IFRS Foundation, [project summary](https://www.ifrs.org/content/dam/ifrs/project/2019-comprehensive-review-of-the-ifrs-for-smes-standard/ifrs-standard/project-summary.pdf) | Impairment and revenue simplifications | Incurred-loss model retained; costs to obtain a contract expensed. |
| 15 IFRS Standard pages | Register rechecks | Summaries do not contradict the entries. The Standards' text was not opened. |
| NSSF Uganda, [membership page](https://www.nssfug.org/about-us/membership/) | NSSF entry | 5%, 10%, ages 16 to 55 and the 15th-day due date unchanged. |
| Kenya Revenue Authority, VAT and eTIMS pages | Kenya skeletons | Observations recorded; entries stay `draft`. |
| Uganda Revenue Authority, six URLs | PAYE, VAT, WHT, EFRIS, handbook | The site closed every connection without a reply, by two routes. `NOT_ASSESSED`; nothing changed. |

Model names: a search of the engine outside `auto-agents/` found one dated evidence record that names a model version, which is history. No active file pins a Claude model version. Anthropic currency check 2026-12-22: no change needed; the model facts were supplied in the owner's brief and were not checked separately.

## Baseline (before any edit)

| Command | Result |
|---|---|
| `python -m unittest discover -s tests -p 'test_*.py'` | 66 run, 2 failed (NSSF recheck lapsed on 2026-12-20) |
| `powershell -NoProfile -ExecutionPolicy Bypass -File tools/validate-doctrine.ps1 -Strict` | `fail`: 16 of 17 checks pass; `SRC-005` on NSSF |
| `python tools/source_register_integrity.py` | Exit 1: 1 error, 10 attention items |
| `node hooks/test-destructive-bash-gate.js` | 17 of 61 |
| `node scripts/generate-plugin-manifest.js --engine . --check` | Exit 1: `plugin.json is stale` |
| `node hooks/test-plugin-hook-config.js` | 7 of 7 |
| `check_frontmatter_yaml.py`, `check_machine_paths.py`, agent contract, both `route_proxy.py` fixtures | Pass (108 skills; 12 of 12 routing cases) |
| `auto-agents/tests` (bundled runner) | 252 pass, 1 skipped |

## Findings and fixes

| # | Finding | Root cause | Fix | Commit |
|---|---|---|---|---|
| F1 | Seven files offered a Section 24 "accrual model". Paragraph 24.4 has one performance-conditions model, and the third edition did not amend it. | No check compares a rule with the Standard. | Rule, register schema, worked example and donor pattern corrected; blocker added; wording test. | `2a78932` |
| F2 | The SME tables did not name their edition. From 2027-01-01, Section 23 is a five-step model and Section 12 means fair value measurement. | The transition reference named a trigger but not the content. | Edition note on the tables; table of differences; revenue, instruments and agriculture skills updated. | `2a78932` |
| F3 | Section 16 was a free choice in one file and conditional in another. | Duplicate guidance. | Aligned to 16.7. | `2a78932` |
| F4 | The register said the consolidation exception was not issued. | Recheck lapsed on 2026-11-29. | Entry updated from the project page. | `943a5c5` |
| F5 | NSSF recheck lapsed, which failed the suite and the gate. | A 30-day interval with no scheduled owner. | Page re-read; new dated snapshot; next recheck 2027-01-21. | `943a5c5` |
| F6 | `plugin.json` had duplicate `description` and `author` keys since `28804b0`. | Parsers keep the last key silently; CI did not run the manifest check. | One set of keys; duplicate-key test; check added to CI. | `9efde9d`, `b6239df` |
| F7 | The hook tests failed on a host that exports `CHWEZI_GATEGUARD=off`. The gate itself was sound. | The test inherited host settings. | The test drops those settings; cases that set them still do. | `b6239df` |
| F8 | The path scan missed forward-slash drive paths, and `AGENTS.md` had an unused allowance of two lines. | Recorded in October, not done. | Pattern and test added; allowance removed. | `b6239df` |
| F9 | The frontmatter wrapper failed where only `python3` exists, and `install.sh` was not executable. | Recorded in October, not done. | Fallback that still fails closed; mode 100755. | `b6239df` |
| F10 | The Kaizen skill named one research engine that the routing table no longer selects by default. | Consolidation on 2026-11-15. | It follows the routing table; four missed-check lessons added. | `bf1e432` |

The new tests were run against the old content first. The packaging and path tests gave four failures and the edition tests gave seven; all pass now.

No check was loosened. F8 removes an allowance, and F7 changes only the environment the test starts from.

## Scorecard

An evidence-bounded maintainer assessment, not an independent audit. `Start` was scored after the audit found the defects, so it was not frozen before editing.

| Dimension | 31 Oct | Start | End | Reason |
|---|---:|---:|---:|---|
| Doctrine | 58 | 50 | 57 | F1 to F3 corrected from issuer material. The other table rows and the skills behind them were not compared, and no professional has reviewed the change. |
| Taxonomy and routing | 63 | 63 | 63 | 12 of 12 proxy cases; live routing not run. |
| Skill depth | 61 | 60 | 61 | No third-edition worked example yet. |
| Applied proof | 64 | 64 | 65 | 75 tests; new guards seen to fail first. |
| Standards currency | 48 | 42 | 52 | 19 entries re-read; URA entries not. |
| Output readiness | 54 | 54 | 54 | No output pack changed. |
| Accessibility and inclusion | 50 | 50 | 50 | Not assessed. |
| Production and handoff | 61 | 59 | 64 | Whole gate run on Windows PowerShell 5.1; hook and manifest checks in CI. |
| Hygiene | 62 | 59 | 63 | Packaging and path gaps closed; 201 review dates remain overdue. |
| Safety and integrity | 61 | 60 | 62 | Gate test dependable; the NSSF reviewer decision is still open. |

**Start:** raw 56.1, capped 56.1. **End:** raw 59.1, capped 59.1 (`min(raw, 65)`). The score clears no source, reviewer, legal or release blocker.

## Results after

| Command | Result |
|---|---|
| Unit suite | 75 run, 75 pass |
| Strict gate, Windows PowerShell 5.1.26100 | `pass`: 17 of 17 checks, 0 findings |
| `source_register_integrity.py` | Exit 0: 0 errors, 7 attention items |
| Hook tests | 61 of 61 and 7 of 7 |
| Manifest check | Current, 108 skills |
| Frontmatter, machine paths, agent contract, routing fixtures | Pass; 12 of 12 routing cases |

## Plan towards 95

| Work | Owner | Acceptance evidence | Stop or rollback |
|---|---|---|---|
| Name an NSSF reviewer, or demote the entry to `verified-with-caveat` | Peter Bamuhigire | `ATT-002` clears | Final use stays refused if the date lapses |
| Recheck the URA entries when the site answers; start with PAYE (due 2026-12-26) | Doctrine maintainer | Dated page reads; archive for each entry | Leave dates unchanged if a page cannot be read |
| Compare every row of the SME tables with the issued Standard | IFRS reviewer | Paragraph reference per row, signed | Revert a row that the reviewer rejects |
| Add a third-edition worked example (revenue transition, A27 to A36) | Doctrine maintainer | Balanced journals and a test | Keep it out of the skill until reviewed |
| Re-review skills with overdue dates, highest consequence first | Doctrine maintainer | Content read before a date moves | Never move dates in bulk |
| Run live routing and an accessibility assessment | Portfolio owner | Dated run records | Scores stay as they are without evidence |

Residual risk: other rules copied into the SME tables may be wrong in the same way as F1. **Re-audit date:** 2027-01-21, with the NSSF recheck.

## NOT_ASSESSED

- All URA pages, the current EFRIS handbook, and Local Service Tax law (ULII also refused access).
- The issued text of the November 2026 amendment, and the full text of any IFRS Standard.
- Professional IFRS, tax or controller review of any change in this cycle.
- Live-model routing, Tier 3 behaviour, accessibility, and a public marketplace install.
- The unit suite and gate on Linux in this cycle.
- Client work already produced with the old grant wording. This repository holds no record of it.

## Left for others

- `AGENTS.md` names the Digital Research and design engines in blocks that the portfolio package maintains. They were not edited. The machine's routing table sends research and design to the Development engine by default.
- The on-demand community engine `chwezi-dev-engine` holds alias copies of the grant and SME skills with the old "accrual model" wording. That repository was read only.
- `.skills-engine/engine-manifest.yaml` still registers only the Windows gate; the portfolio package reads that file.
