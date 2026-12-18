# CDI methodology (v0.1)

The index is a discussion aid, not a validated metric. Score a named component and record the assessment date, participants and evidence. Use the same scope when comparing assessments. Do not compare teams as a performance ranking.

## Dimensions

- `architecture`: explain boundaries, ownership and dependencies using a current diagram and code walkthrough.
- `invariants`: identify business guarantees and demonstrate relevant tests.
- `failure_modes`: explain expected failure behavior and demonstrate fault tests.
- `decision_traceability`: link consequential decisions to rationale, alternatives and constraints.
- `knowledge_distribution`: demonstrate that more than one maintainer can explain and change the component.
- `operational_readiness`: demonstrate detection, containment and recovery procedures.

## Anchors

0 = absent or unknown; 1 = anecdotal or held by one individual; 2 = partially documented but not demonstrated; 3 = documented and demonstrated for normal cases; 4 = demonstrated for important failure cases by relevant maintainers; 5 = current evidence, independently reproduced, and reviewed after consequential changes.

Apply the anchors separately to each dimension; when evidence is missing, record the uncertainty rather than inventing a score. A score of zero can represent unknown understanding, not proof of failure.

## Calculation

CDI = 100 × (1 − sum(scores)/30). Round half up to an integer, then classify: 0–20 low, 21–40 moderate, 41–60 high, 61–100 critical. The bands are proposed conventions. Any dimension scoring 0 or 1 is separately flagged for review. A low aggregate is not release authorization.

Equal weights are an initial design choice; the method does not estimate probability, financial loss or causal impact. No empirical validation has been performed. Review critical gaps and agree on owners and evidence of closure.
