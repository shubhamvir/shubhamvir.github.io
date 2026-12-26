# AAI-AUD-01 Internal Audit Programme and Audit Plans

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-AUD-01 Internal Audit Programme |
| **Owner** | Internal Audit |
| **Approved by** | CISO |
| **Approved** | 2026-01-20 |
| **Next review** | 2027-01-20 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 9.2.1, 9.2.2; ISO 19011 |
| **Related documents** | AAI-AUD-02 Completed checklist; AAI-AUD-03 Audit report |

## 1. Purpose

Clause 9.2 requires internal audits at planned intervals under a programme that takes account of the importance of the processes concerned and the results of previous audits. This document is that programme, together with the plan for each audit in it.

## 2. Why six audits rather than one

A single annual audit of a nine-month-old ISMS would test most controls at a point when they had barely operated, and would report findings up to twelve months after the condition arose. Afraid AI therefore runs six themed audits a year, each scoped to a part of the ISMS and timed close to when that part is actually being exercised. The cost is more audit overhead; the benefit is that NC-01 was raised in April rather than in December, and that the Statement of Applicability was substantively tested in June rather than taken on trust until the certification audit.

## 3. Weighting

Scopes are weighted by consequence rather than spread evenly across Annex A. The engagement lifecycle and the build zone receive the most attention because a failure in either reaches a client directly. Physical controls, which are mostly inherited, receive the least.

## 4. Criteria

ISO/IEC 27001:2022 clauses 4 to 10 and the controls of Annex A as recorded in the Statement of Applicability, together with Afraid AI's own policies and procedures and the contractual obligations in the legal register. A control that meets the standard but breaches a client contract is a finding.

## 5. Method

Conducted in accordance with ISO 19011. Methods used across the programme are document review, interview, observation, record sampling, re-performance and technical verification. Where a control can be tested rather than described, it is tested: a blocking rule is verified by attempting the thing it should block.

## 6. Independence

The auditor holds no operational responsibility in any area audited in the 2026 programme, and the declaration is recorded in AAI-AUD-03. The security function itself is scheduled for audit in 2027 by an external auditor, because internal independence for that scope is not achievable in a company of this size. Stating the limitation is preferred to claiming an independence that does not exist.

## 7. The 2026 programme

| Audit | Month | Theme | Findings |
|---|---|---|---|
| IA-01 | February 2026 | ISMS core clauses | NC-02 |
| IA-02 | April 2026 | Access control and the engagement lifecycle | NC-01 |
| IA-03 | June 2026 | Build zone, secure development and test data | NC-04, NC-06, OFI-01 |
| IA-04 | August 2026 | Suppliers, associates and subcontracting | NC-03 |
| IA-05 | October 2026 | Logging, monitoring and incident response | NC-05, NC-07 |
| IA-06 | December 2026 | People, physical and continuity | NC-08 |

## 8. Audit plans

### IA-01 ISMS core clauses, February 2026

| | |
|---|---|
| **Scope** | Clauses 4 to 10. Context, leadership, planning, support, operation, evaluation, improvement. |
| **Checklist lines** | 25 |
| **Findings raised** | NC-02 |
| **Graded results** | 1 of 25 lines carried a finding |

| Finding | Grade | Clause or control | Status |
|---|---|---|---|
| [NC-02](findings/NC-02.md) | major | Clause 9.3 Management review | closed |

### IA-02 Access control and the engagement lifecycle, April 2026

| | |
|---|---|
| **Scope** | A.5.15 to A.5.18, A.8.2 to A.8.5, A.6.5. Engagement onboarding and closure, Gate C, joiner mover leaver at Afraid AI and at the client. |
| **Checklist lines** | 11 |
| **Findings raised** | NC-01 |
| **Graded results** | 2 of 11 lines carried a finding |

| Finding | Grade | Clause or control | Status |
|---|---|---|---|
| [NC-01](findings/NC-01.md) | major | A.5.18 Access rights, A.6.5 Responsibilities after termination | open |

### IA-03 Build zone, secure development and test data, June 2026

| | |
|---|---|
| **Scope** | A.8.25 to A.8.33, A.8.11, Gate A and Gate B. Masking, release signing, handover, and the Statement of Applicability itself. |
| **Checklist lines** | 12 |
| **Findings raised** | NC-04, NC-06, OFI-01 |
| **Graded results** | 5 of 12 lines carried a finding |

| Finding | Grade | Clause or control | Status |
|---|---|---|---|
| [NC-04](findings/NC-04.md) | minor | A.8.33, A.8.11 Test information and data masking | open |
| [NC-06](findings/NC-06.md) | minor | Clause 6.1.3, A.8.28 Secure coding | open |
| [OFI-01](findings/OFI-01.md) | ofi | A.8.25 Secure development life cycle | open |

### IA-04 Suppliers, associates and subcontracting, August 2026

| | |
|---|---|
| **Scope** | A.5.19 to A.5.23, A.6.6, A.8.30. Associate onboarding, DPAs, client disclosure obligations, cloud service terms. |
| **Checklist lines** | 6 |
| **Findings raised** | NC-03 |
| **Graded results** | 3 of 6 lines carried a finding |

| Finding | Grade | Clause or control | Status |
|---|---|---|---|
| [NC-03](findings/NC-03.md) | minor | A.5.19, A.5.21, A.6.6 Supplier relationships, ICT supply chain and confidentiality agreements | closed |

### IA-05 Logging, monitoring and incident response, October 2026

| | |
|---|---|
| **Scope** | A.8.15 to A.8.17, A.5.7, A.5.24 to A.5.28. Detection coverage, session recording, evidence handling, client notification paths. |
| **Checklist lines** | 10 |
| **Findings raised** | NC-05, NC-07 |
| **Graded results** | 2 of 10 lines carried a finding |

| Finding | Grade | Clause or control | Status |
|---|---|---|---|
| [NC-05](findings/NC-05.md) | minor | A.8.15 Logging | open |
| [NC-07](findings/NC-07.md) | minor | A.5.7 Threat intelligence | open |

### IA-06 People, physical and continuity, December 2026

| | |
|---|---|
| **Scope** | A.6 and A.7 in full, A.5.29 to A.5.30. Screening, training, the office, restore testing. |
| **Checklist lines** | 14 |
| **Findings raised** | NC-08 |
| **Graded results** | 1 of 14 lines carried a finding |

| Finding | Grade | Clause or control | Status |
|---|---|---|---|
| [NC-08](findings/NC-08.md) | minor | A.6.3 Awareness, education and training | open |

## 9. The 2027 and 2028 programme

The same six themes recur, with two changes. The security function and the ISMS governance process are audited by an external auditor in Q2 2027 for the independence reason above. Follow-up of the 2026 findings is a standing scope item in every 2027 audit rather than a separate exercise, since seven of the nine remain open and the effectiveness of their corrective actions is the single most important thing to test.
