# AAI-RSK-01 Risk Assessment and Treatment Methodology

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | AAI-RSK-01 Risk Assessment and Treatment Methodology |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-11-18 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clauses 6.1.2, 6.1.3, 8.2, 8.3 |
| **Related documents** | AAI-RSK-02 Assets; AAI-RSK-03 Risk register; AAI-RSK-04 Treatment plan |

## 1. Purpose
To define how Afraid AI identifies, analyses, evaluates and treats information security risk, so that the
results are repeatable and comparable between assessments, as clause 6.1.2 a) requires.

## 2. Scope and frequency
All information assets within the ISMS scope. Full reassessment annually. Review of the register quarterly.
Reassessment on a trigger: a new engagement type, a material architecture change, a significant incident, an
audit finding, or a new obligation.

## 3. Identification
Risk is identified asset first. Each asset group in AAI-RSK-02 is examined for threats and vulnerabilities,
and each identified risk is expressed as a scenario rather than as a topic, so that likelihood and impact
can actually be judged. "Client access outlives the engagement" is a scenario. "Access management" is not.

Inputs: the asset inventory, the architecture, threat intelligence under P-11, incidents, audit findings,
client questionnaires, and the judgement of the risk owners.

## 4. Analysis
Risk is analysed on a 5 by 5 likelihood and impact matrix. Score equals likelihood multiplied by impact.

### Likelihood
| Score | Band | Meaning |
|---|---|---|
| 1 | Rare | Not expected within 5 years |
| 2 | Unlikely | Possible within 3 to 5 years |
| 3 | Possible | Expected within 1 to 3 years |
| 4 | Likely | Expected within 12 months |
| 5 | Almost certain | Expected within 3 months, or already occurring |

### Impact
Impact is assessed against the worst of the four dimensions, not an average of them, because a client
notification obligation is triggered by the worst thing that happened and not by the mean.

| Score | Band | Client | Financial | Regulatory | Reputational |
|---|---|---|---|---|---|
| 1 | Negligible | No client effect | Under 10k | None | None |
| 2 | Minor | Single client inconvenienced | 10k to 50k | Internal record only | Internal |
| 3 | Moderate | One client's data or service affected | 50k to 250k | Notifiable to client | Client escalation |
| 4 | Major | One client materially harmed, or several affected | 250k to 1m | Regulator notification | Client loss, press interest |
| 5 | Severe | Client production compromised through Afraid AI | Over 1m | Enforcement likely | Loss of multiple clients, viability affected |

### Rating bands
| Score | Rating |
|---|---|
| 1 to 4 | Low |
| 5 to 9 | Medium |
| 10 to 14 | High |
| 15 to 25 | Critical |

## 5. Inherent and residual
Each risk is scored twice: inherent, before the controls Afraid AI has chosen, and residual, with those
controls operating as they currently are. Residual is scored against the control as it actually works, not
as the policy describes it. A control recorded Partial or Temporary in the Statement of Applicability cannot
support the same residual reduction as one recorded Implemented, and the quarterly review checks exactly
this.

Residual can never exceed inherent. The validator enforces it.

## 6. Risk appetite
The board's appetite is a residual score of **9 or below**. This places the boundary exactly on the edge
between the Medium and High bands, so that a risk's rating and its acceptability never disagree. A risk
scored 10 or above requires either a treatment plan that brings it within appetite by a stated date, or
explicit, dated, written acceptance by the board.

Appetite is lower for anything that could reach a client environment: for risks whose impact score is 5, the
board requires treatment regardless of likelihood, and acceptance is not available.

## 7. Treatment
Options are the four in ISO 31000 terms, with the plain word beside each because an auditor and a consultant
use different vocabulary:

| Option | Plain meaning | When used |
|---|---|---|
| Modify | Mitigate with controls | The default |
| Share | Transfer, by insurance or contract | Where another party is better placed to bear it |
| Retain | Accept | Where residual is within appetite and further treatment is disproportionate |
| Avoid | Stop doing the thing | Where the activity cannot be made safe enough to be worth it |

Each risk has a named owner who is accountable for the decision, an action, a due date and a status. The
owner is a business role, never Security, because Security does not own the activity that creates the risk.

## 8. Acceptance
Retained risks are accepted in writing by the risk owner where residual is within appetite, and by the board
where it is not. An acceptance has a review date. An acceptance without one is not an acceptance; it is a
risk that has stopped being managed.

## 9. Competence
Risk assessment is facilitated by Security and performed with the risk owners. Owners are briefed on these
criteria before their first assessment, because a 5 by 5 matrix applied inconsistently is worse than no
matrix.

## 10. Review
Reviewed annually and whenever the appetite or the bands change.
