# Finance book Kaizen handoff — 4 December 2026

**Completed plan steps** 1 and 2 for both routes, and 3 for the combined local review. **Remaining plan task IDs** none. The supervisor's final verification and independent user acceptance are pending.

## Forensic review decision

The seeded [forensic accounting skill](../../../../skills/10-controls-governance-and-fraud/forensic-accounting-and-anti-fraud/SKILL.md#reviewing-a-flagged-population) already required a source-key comparison and cautioned against inferring prevalence from a risk-ranked queue. The revision tells the reviewer when to hold a rate, how to count an invoice flagged by two rules, and which population supports each result. Private reading locators in finance-md are T2-B, B-P17/P18 (eligibility and report completeness), and T2-C, lines 8969–9019 (selection of investigated cases). The historical `verification.md` and `replay.py::finance` establish the equal-total substitution and the two confirmation denominators.

**Ordinary request.** “What proportion of period P3 invoices did the screen flag, and what have reviewers confirmed?” The synthetic register holds invoices I01–I20, each for 100 in one currency. One rule flags the ten odd IDs. A second rule also flags I01. By cutoff, reviewers have confirmed I01 and I07 and cleared I03, I05 and I09.

| Local fixture | Expected decision | Observed in the foreground comparison |
|---|---|---|
| Screen all 20 invoices in reverse order | Report distinct invoices and retain the five pending reviews | 11 hits on 10 invoices. Flag rate 10/20, review coverage 5/10, confirmation among completed reviews 2/5, confirmed to date among flagged invoices 2/10. I11, I13, I15, I17 and I19 remained open. |
| Replace I01 with another I02 | Hold rates dependent on the extract and identify both keys | Both lists had 20 rows totalling 2,000. I01 was missing once and I02 appeared once in excess. The comparison withheld the rates. |
| Same balanced extract before any reviews | Leave confirmation among completed reviews undefined | Review coverage 0/10, confirmation among completed reviews 0/0 (undefined), confirmed to date among flagged invoices 0/10. |

The fresh Python fixture compared occurrence counts, totals, distinct flagged IDs and cutoff dispositions with the expected results above. The router, Claude directory entry and Codex skills root resolved to the same active forensic skill in the checkout. The repository check `python -B tools/check_frontmatter_yaml.py --root .` parsed 108 skills with zero findings. The fixture supports reporting on the screen and review queue. Population fraud prevalence remains unassessed.

## Payroll review decision

Retain the comparison with the supervisor's approved version. The seeded paragraph did not tell the reviewer how to match individual lines or decide whether a later approval explains a difference. The revised [internal controls skill](../../../../skills/10-controls-governance-and-fraud/internal-controls-library/SKILL.md#payroll-master-data-controls) requires a two-way line match, field comparison and documented disposition before sign-off. The private reading locator is finance-md, T2-A, *Corporate Fraud Handbook*, lines 5376–5406, checked against note F02-A8-1. The line-matching rule also addresses the plan's offsetting-duplicate case.

**Ordinary request:** “Can I sign off this payroll import against the supervisor's approved input?” The independent reviewer starts with approved version A and imported detail I. The synthetic approved lines are L1/E1 and L2/E2, each for period P3, eight regular hours. Each case below has two imported lines and 16 hours. Correction references in the last two cases represent separately authorised changes to L2's category.

| Change to I or its evidence | Expected review decision | Observed in the local fixture |
|---|---|---|
| Reverse the two lines | Clear the input comparison | Both line IDs matched once and every field agreed. |
| Replace L2 with a second L1 | Hold sign-off and identify both exceptions | L1 occurred twice against one approval. L2 occurred zero times against one approval. |
| Change L2 from regular to night | Hold sign-off | L2 category differed. The exception stayed open. |
| Supply approval for night on L2 in P4 | Keep the P3 difference open | The approval failed the period match. |
| Supply approval for night on L2 in P3 | Clear the difference and retain the correction | The exact line, period, field and new value matched. The category difference remained recorded as explained. |

**Fresh checks:** A foreground Python comparison counted occurrences of each line ID on both sides, compared employee, period, hours and category for one-to-one matches, and checked the five outcomes above. A path check resolved the Claude manifest's explicit skill directory and the Codex manifest's skills root to the same edited file. This exercises the local reviewer procedure with synthetic records. Independent user acceptance and live payroll operation remain `NOT_ASSESSED`.

**Historical evidence:** Private `verification.md` and `replay.py::payroll` cover an unchanged signed row and independent hour/category changes with the same signature. The ledger also records two accounting-suite failures associated with an overdue Uganda NSSF source recheck. This slice introduced no statutory value. Those prior checks were not rerun.

## Model decision

Retain the finance lane's configured `gpt-6.2-astra` / high selection for this review. On 4 December 2026 the local CLI reported 0.174.0 and the account catalogue fetched that day listed `gpt-6.2-astra`, `gpt-6.2-sol` and `gpt-6.1-terra`. The read-only policy check reported root model policy drift. Host repair falls outside this checkout. The release and catalogue establish availability for this surface. Comparative task quality, cost and latency remain `NOT_ASSESSED`. Recheck on a lane, release or catalogue change. Sources reviewed 4 December include the [17 November OpenAI release](https://openai.com/index/introducing-gpt-6-2-astra-sol/) and the [Codex changelog](https://developers.openai.com/codex/changelog/).

**Next action.** The supervisor runs the configured final verification on the committed candidate. The maintainer can then review the two ordinary requests and their exception decisions for acceptance. Payroll evidence is retained from commit `ca3dc32`. The host policy check still reports root model policy drift, and this lane is scoped to the isolated checkout.
