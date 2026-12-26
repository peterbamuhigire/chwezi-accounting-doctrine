# Implementation Rules - Budgeting And Rolling Forecasts

## Doctrine Boundary

This skill covers budget ownership, forecast cadence, variance explanation, scenario evidence, cost behaviour, and management-reporting tie-outs. It defines how the finance engine should ask the question, collect evidence, produce a controlled artefact, and reject unsafe output. It does not replace the full source standard, local law, contract, tax ruling, professional advice, or reviewer sign-off.

## Minimum Workpaper

| Section | Required content |
|---|---|
| Question | The accounting, reporting, controls, tax, systems, or sector decision being made. |
| Framework | Applicable framework or authority, with source ID from source-basis.md. |
| Evidence | Source documents, source-register entries, contracts, reconciliations, assumptions, and unresolved gaps. |
| Decision | The selected treatment, control, posting, report, disclosure, or workflow. |
| Alternatives | At least one rejected treatment or route where judgement is material. |
| Ledger impact | Account, dimension, period, currency, posting command, or explicit statement that no posting is required. |
| Review | Owner, reviewer role, exception status, and release caveat. |

## Control Rules

1. Keep facts, assumptions, estimates, and inferences in separate fields.
2. Store every external-source claim with source ID, accessed date, and reviewer route.
3. Block final output when the source-register entry is stale, absent, or not applicable to the entity.
4. Require controller approval for manual override of account mapping, period state, currency, tax treatment, or evidence sufficiency.
5. Require reviewer approval for framework selection, material estimates, disclosures, related-party items, covenant matters, public-sector restrictions, or AI-generated accounting suggestions.
6. Preserve an immutable audit trail for approvals, rejections, reversals, and reopened-period adjustments.

## Data Contract

Minimum fields: entity_id, period_id, framework, jurisdiction, functional_currency, source_id, source_document_ref, event_date, posting_date, account_code, dimension_set, amount, currency, evidence_ref, policy_ref, judgement_ref, review_status, exception_status.

## Rejection Rules

Reject or hold the artefact when:

- source evidence is missing or contradictory;
- the period is locked and no governed reopen approval exists;
- debits and credits would not balance by book and currency;
- a statutory value is not verified-current in the source register;
- a disclosure, policy, estimate, or judgement lacks reviewer routing;
- an integration event lacks an idempotency key or source checksum;
- AI or automation attempts to approve, post, or release without human approval where judgement is involved.

## Preserve the forecast that informed the decision

Keep the approved budget, each forecast as issued, actuals and the next decision case separately identifiable. Tag each with its cutoff, owner, data version, formula version and open assumptions. A changed calculation requires rerunning comparable cases. Never relabel the original forecast as revised actuals.

For the first material variance, split price, volume, mix, timing and one-off effects without overlap. Reconcile the bridge to the total change. Roll opening receivables, inventory and payables forward and reconcile collections and disbursements to the bank forecast. Sum flows and carry closing balances. Show the lowest available cash and its date against the minimum. Record the action, approver, deadline and next forecast check. If evidence is absent keep the value unknown and the decision conditional.

Method pointers by supplied PDF page are Neil Hogg, *Business Forecasting Using Financial Models*, 113–115 and 169–175, and Tom Y. Sawyer, *Financial Modeling for Business Owners and Entrepreneurs*, 91–99, 120 and 259. These support planning technique only. Retain applicable standards, source checks and approval controls.

## Release Gate

The skill can support internal doctrine, design, and testing after this closure pass. Client-facing release requires current source checks, unresolved-gap review, and named human sign-off according to the review metadata in SKILL.md.

Last reviewed: 2026-05-25.
