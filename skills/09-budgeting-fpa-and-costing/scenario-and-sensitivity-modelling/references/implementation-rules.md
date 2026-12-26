# Implementation Rules - Scenario And Sensitivity Modelling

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

## Challenge a forecast before using it

- Tie one real unit to capacity, paid volume, gross bill, indirect tax, contribution, collections and cash available for debt. Name the term for each customer and supplier group, including immediate settlement. Reconcile opening claims plus billings less receipts and authorised adjustments to closing claims. Change timing once. A later receipt alone must leave income unchanged and affect cash and debtors by equal, opposite amounts.
- Show the first month and amount of minimum unrestricted cash including opening, the protected amount, the actual shortfall and the first full repayment. For one unrestricted cash injection satisfying overlapping tests, take the largest simultaneous requirement across periods. Keep legally separate pools and cumulative spending distinct. Bridge earnings to money available to withdraw in ordinary words.
- Test the specific promise on which repayment depends. Hold a delayed expansion at launch volume and remove only avoidable step costs, or test the price customers actually accepted. Do not silently add seats, turns, headcount or margin to rescue a weak case. Expose the decision that changes.
- Cross-check instalments by discounting their dated cash flows, including a zero-rate case. Verify a replacement allowance against a dated quote, available earmark, timing and supported yield. Keep transfers separate from expenses and supplier payments. If quotes are missing, report the policy as unproven.
- Freeze the dated base, distinguish model revisions from input scenarios, then rerun the same cases after changing logic. Save, reopen, edit and recalculate the delivered workbook. Record an independently derived expectation and the observed effect downstream. Refresh all dependent plan and deck numbers or mark the old snapshots stale.

Method references by supplied PDF page are Tom Y. Sawyer, *Financial Modeling for Business Owners and Entrepreneurs*, 91–99, 120, 230–242 and 259, Neil Hogg, *Business Forecasting Using Financial Models*, 113–115, 169–175 and 225, and the IBP Research and Editorial Staff, *Business and Financial Planning Tables Desk Book*, 25, 35–38 and 88–89. Derive the arithmetic afresh. Historical examples do not establish local terms, current tax law or accounting policy.

**Exception exercise.** With no tax or costs in this isolated example, bill 100 and defer 25% of the receipt one month. Show 100 revenue, 75 cash received and 25 receivable. With no further billings collect 25 next month and close at zero. Restoring immediate payment must unwind the scenario without changing historical postings. If a credit note or bad debt occurs, route it separately for evidence and approval. A term loan of 120 over twelve equal monthly payments at zero interest repays 10 each month. Fail the review if either control cannot be reproduced.

## Review the first worksheet and financing summary

For a plan model, reconcile every displayed funding amount, liquidity minimum and coverage ratio on its opening sheet to the dated schedules. Display units, case, horizon and cash definition alongside the numbers. The opening sheet should link directly to inputs, debt, cash and exceptions. Keep artwork separate from formula cells. Confirm the selected case, loan amount and warning level update after editing a saved copy. Distinguish a normal operating month from the opening year, interest-only cover from full repayment and bank cash from funds available after commitments. Reconcile these distinctions to the lender presentation and printed plan. Formatting cannot substitute for an evidenced financial review.

## Release Gate

The skill can support internal doctrine, design, and testing after this closure pass. Client-facing release requires current source checks, unresolved-gap review, and named human sign-off according to the review metadata in SKILL.md.

Last reviewed: 2026-05-25.
