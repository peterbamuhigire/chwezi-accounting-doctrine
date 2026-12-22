# IFRS for SMEs Third Edition Transition

This reference controls IFRS for SMEs outputs around the 2025 third edition and its 2027 effective-date trigger. It should be read with `standards-transition-2027.md` and `ifrs-for-smes-default.md`.

## Official Source

IFRS for SMEs official page: https://www.ifrs.org/content/ifrs/home/issued-standards/ifrs-for-smes/

The page, read on 2026-12-22, states that the Standard was updated in February 2025, that the new edition is effective for periods beginning on or after 2027-01-01, and that the new edition was amended in November 2026. An entity either adopts the new edition early, including the November 2026 amendments, or keeps applying the 2015 edition until the effective date. Archive capture and technical reviewer sign-off are still required before final release.

The edition differences below come from the IFRS Foundation's public mark-up of the third edition against the second: https://www.ifrs.org/content/dam/ifrs/supporting-implementation/smes/2025/ifrs-for-smes-standard-markup.pdf (read 2026-12-22). The Foundation says IASB members have not reviewed the mark-up, so confirm a cited paragraph in the issued Standard before final output.

## Trigger

Apply this transition check when:

- Framework is IFRS for SMEs.
- Reporting period begins on or after 2027-01-01.
- Early application of the third edition is elected for an earlier period.
- A proposal, SRS, report pack, or accounting policy note covers future SME reporting periods.

## What Changes Between The Editions

Fix the edition before using any section number. Two section titles changed meaning, and the revenue model was replaced.

| Topic | 2015 edition | 2025 third edition | Build or policy effect |
|---|---|---|---|
| Consolidation (Section 9) | Control is the power to govern financial and operating policies so as to obtain benefits. | Control follows the IFRS 10 principle: power over the investee through rights that direct the relevant activities. | Re-assess each investee; transition paragraphs A5 to A10 apply. |
| Financial instruments (Sections 11 and 12) | Section 11 basic instruments; Section 12 other instruments; option to use IAS 39 recognition and measurement. | One Section 11, Financial Instruments, in two parts. The IAS 39 option is removed. | Move Section 12 instrument references to Section 11; apply A11 where IAS 39 was used. |
| Impairment of financial assets | Incurred loss (objective evidence, 11.21 to 11.26). | Incurred loss is **retained**, and also covers contract assets (11.7A). An ageing disclosure is added for assets at amortised cost. | Do not introduce IFRS 9 ECL staging into an SME book under either edition. |
| Fair value measurement | Guidance inside Section 11. | New Section 12, Fair Value Measurement, with Level 1 to 3 hierarchy and disclosures. | Prospective from initial application (A12). "Section 12" now means fair value. |
| Joint arrangements (Section 15) | Joint ventures. | Joint arrangements; still jointly controlled operations, assets and entities. | Update policy wording. |
| Business combinations (Section 19) | Purchase method. | Revised to align with IFRS 3 (2008). Goodwill is still amortised, for at most ten years where the life cannot be established reliably. | Prospective for new combinations (A21). |
| Revenue (Section 23) | Risks and rewards for goods; stage of completion for services and construction. | Five-step model for contracts with customers (23.3). Costs to obtain a contract are expensed. | Choose retrospective application (A27(a), exemptions in A28) or prospective application to contracts that begin after initial application (A27(b), A32). |
| Bearer plants (Sections 17 and 34) | Inside Section 34. | Section 17 where the plant is separately measurable at initial recognition without undue cost or effort. | Split the plant from its produce in the asset register. |
| Leases, government grants, borrowing costs (Sections 20, 24, 25) | Finance or operating lease; single grant model; all borrowing costs expensed. | Recognition and measurement unchanged. | None beyond wording. |

This table covers the differences that change postings or policies. It is not a paragraph-by-paragraph adoption assessment.

### Consolidation exception issued on 30 November 2026

The IASB amended the third edition so that an SME need not present consolidated financial statements when its ultimate or intermediate parent is an investment entity that does not present consolidated financial statements and instead measures its subsidiaries at fair value through profit or loss under IFRS 10. The amendment is effective for periods beginning on or after 2027-01-01. Source: https://www.ifrs.org/projects/completed-projects/2026/ifrs-for-smes-accounting-standard-consolidation-exception/ (read 2026-12-22).

The issued text and its paragraph numbers were not read. A preparer relying on the exception must open the issued amendment, evidence the parent's investment-entity status and obtain reviewer approval.

## Required Checks

| Area | Doctrine check | Blocker condition |
|---|---|---|
| Basis label | Output states whether it uses the 2015 edition, the 2025 third edition, or a transition assumption. | Output says only `IFRS for SMEs` for 2027+ periods. |
| Entity eligibility | Public accountability assessment remains current. | SME framework applied to an entity requiring full IFRS. |
| Transition assessment | Third-edition impact review is listed for accounting policies, reports, and disclosures. | Old-edition treatment applied silently for 2027+ periods. |
| Section references | Every section number is tied to an edition. | Section 12 or Section 23 is cited without an edition. |
| Early application | Client instruction, jurisdiction support, and reviewer approval are attached. | Early application claimed without evidence. |
| Country overlay | Local reporting framework source state is visible. | Country framework is draft or missing while final statutory compliance is claimed. |

## Implementation Consequences

- Existing SME templates remain usable for 2026 periods, subject to issued-not-yet-effective disclosure where relevant.
- 2027+ SME outputs must carry a third-edition transition block until reviewed.
- Client onboarding must record whether the entity remains eligible for IFRS for SMEs.
- Proposal and SRS templates must not promise final 2027 SME reporting without the transition caveat.

## Required Acceptance Evidence

| Evidence | Minimum requirement |
|---|---|
| Source evidence | Official IFRS Foundation URL, archive snapshot, access date, reviewer name. |
| Fixture | `../examples/reporting-basis-2027-smes-third-edition.md`. |
| Reviewer note | Technical reviewer confirms transition assumptions and early-application treatment if relevant. |
| Validator rule | Old-edition SME wording in 2027+ output is flagged unless caveated. |

## Caveat Text

Use this caveat until review evidence exists:

```text
IFRS for SMEs third edition transition source identified from the IFRS Foundation official page. This output is not final SME reporting advice until archive evidence and technical reviewer approval are attached.
```

Last reviewed: 2026-12-22. Next review due: 2027-03-22.
