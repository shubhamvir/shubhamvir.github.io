# AAI-AUD-03 Internal Audit Report, 2026 Programme

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-AUD-03 Internal Audit Report |
| **Owner** | Internal Audit |
| **Approved by** | CISO |
| **Approved** | 2026-12-15 |
| **Next review** | 2027-12-15 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 9.2.2 |
| **Related documents** | AAI-AUD-01 Programme; AAI-AUD-02 Checklist; AAI-AUD-04 Nonconformity log |

## 1. Audit identification

| | |
|---|---|
| **Audits** | IA-01 to IA-06, the 2026 programme |
| **Period** | February to December 2026 |
| **Auditee** | Afraid AI Ltd, whole ISMS scope |
| **Criteria** | ISO/IEC 27001:2022 clauses 4 to 10 and Annex A as recorded in AAI-SOA-01 v1.2, Afraid AI policies and procedures, and the contractual obligations in the legal register |
| **Method** | ISO 19011. Document review, interview, observation, record sampling, re-performance and technical verification |
| **Checklist lines** | 78, recorded in AAI-AUD-02 |
| **Report date** | 15 December 2026 |

## 2. Independence

The auditor holds no operational responsibility in any area audited in this programme and had no part in designing, implementing or operating the controls tested. The security function itself and the ISMS governance process were not audited in 2026 for that reason, and are scheduled for external audit in Q2 2027. This is a stated limitation of the programme's coverage, not an omission.

## 3. Opinion

The ISMS is established and is operating. Its design is sound and, in the areas that matter most for an IT consultancy, better than the standard requires: the zone and gate architecture makes the worst outcomes structurally difficult rather than procedurally discouraged, control ownership genuinely sits with the business, and the Statement of Applicability distinguishes Partial and Temporary from Implemented instead of rounding everything up.

It is not yet ready for certification. Two things stand in the way. The first is NC-01: client side access revocation is requested but not confirmed, which means the company cannot currently demonstrate that access to client systems ends when an engagement or an employment does. That is the single most important claim an IT consultancy makes about itself. The second is the rate at which findings are being closed. Seven of nine remain open and two are past due, which is a performance problem in the improvement process rather than in any individual control, and it is the reason objective OBJ-10 reports 22 per cent.

A recurring pattern across the programme is worth naming: where a control failed, the cause was usually that associates and subcontractors sit outside processes driven from the HR system. NC-03 and NC-08 are both instances of it, and the single associate policy acknowledgement missing at clause 5.2 is a third, smaller one. Treating each as a separate corrective action would fix the symptoms. The programme recommends that the engagement register, which already holds every person with client access regardless of contract type, becomes the authoritative source for every people control rather than only for access.

## 4. Findings

| | |
|---|---|
| Major nonconformities | 2 |
| Minor nonconformities | 6 |
| Opportunities for improvement | 1 |
| **Total** | **9** |
| Open | 7 |
| Closed | 2 |
| Past due, as at 2026-12-26 | 2 |

### 4.1 Major nonconformities

#### NC-01 Client-side access revocation is not tracked to completion

**A.5.18 Access rights, A.6.5 Responsibilities after termination. Raised 2026-04-22 in IA-02 Access control and the engagement lifecycle. Owner IT Lead. Due 2026-11-30. Status open.**

*Requirement.* A.5.18 Access rights, A.6.5 Responsibilities after termination.

*Sample.* All 11 leavers traced end to end. 12 of the 38 closed engagements sampled, weighted toward the longest running. from a population of 38 engagements closed in the period, and 11 leavers who held client access at the time they left..

*Finding.* Revocation of Afraid AI's own access is automated and reliable. Revocation at the client is notified by email and then assumed. For 7 of 11 leavers no confirmation of revocation was held, and in 3 cases the client confirmed on request during the audit that the account was still active, the oldest 94 days after the leaving date. Two closed engagements still had live Afraid AI accounts in the client's environment.

*Root cause.* The leaver procedure treats sending the notification as the completion of the step, so the process closes while the risk is still open. The underlying cause is that the control was designed around what Afraid AI can do unilaterally rather than around the outcome it needs, and nothing in the engagement register distinguishes notified from revoked.

*Why major.* A major nonconformity is a failure that creates a significant doubt that the ISMS can achieve its intended outcomes. Access to client production systems persisting after an engagement ends defeats the purpose of the access model, and was confirmed to have actually occurred rather than merely being possible.

Full detail: [NC-01](findings/NC-01.md)

#### NC-02 No management review performed since the ISMS was established

**Clause 9.3 Management review. Raised 2026-02-12 in IA-01 ISMS core clauses. Owner CEO. Due 2026-03-31. Status closed.**

*Requirement.* Clause 9.3 Management review.

*Sample.* Complete population examined. No records existed. from a population of All management review records for the 14 months since the ISMS was established..

*Finding.* No management review had been held in the 14 months since the ISMS was established, against a policy commitment of quarterly review. Security appeared in board minutes three times but without the clause 9.3 inputs and with no recorded outputs in the form of decisions, resources or improvement actions.

*Root cause.* The review was written into policy but never assigned an owner or a calendar entry. Nobody was accountable for convening it and nobody noticed its absence, because the ISMS had no mechanism for detecting its own missing processes. The deeper cause is that the system was documented before it was operated.

*Why major.* A major nonconformity is a failure that creates a significant doubt that the ISMS can achieve its intended outcomes, or the absence of a required process. No management review had been held at all, which is the absence of a required process rather than a weakness in one.

Full detail: [NC-02](findings/NC-02.md)

### 4.2 Minor nonconformities

| Ref | Clause or control | Finding | Owner | Due | Status |
|---|---|---|---|---|---|
| [NC-03](findings/NC-03.md) | A.5.19, A.5.21, A.6.6 Supplier relationships, ICT supply chain and confidentiality agreements | Associate consultants onboarded without data processing agreements | Legal and DPO | 2026-09-30 | closed |
| [NC-04](findings/NC-04.md) | A.8.33, A.8.11 Test information and data masking | Unmasked client data found in a build environment | Head of Software Engineering | 2026-10-31 | open |
| [NC-05](findings/NC-05.md) | A.8.15 Logging | Session recording retention below the contractual requirement | Security Operations | 2027-01-31 | open |
| [NC-06](findings/NC-06.md) | Clause 6.1.3, A.8.28 Secure coding | Statement of Applicability records a control as implemented without supporting evidence | CISO | 2027-01-31 | open |
| [NC-07](findings/NC-07.md) | A.5.7 Threat intelligence | Threat intelligence does not reach the risk assessment | CISO | 2027-02-28 | open |
| [NC-08](findings/NC-08.md) | A.6.3 Awareness, education and training | Associate consultants are outside the training matrix | People Lead | 2027-01-31 | open |

### 4.3 Opportunities for improvement

**[OFI-01](findings/OFI-01.md), A.8.25 Secure development life cycle.** All 12 client-facing application design reviews were accompanied by a threat model. None of the 5 covering internal build tooling were. This is not a nonconformity: P-06 scopes threat modelling to systems processing client data, which the tooling does not. It is raised as an improvement opportunity because that tooling builds and signs everything the clients receive, so its compromise would reach them regardless of what it processes.

## 5. Positive findings

Clause 9.2.2 requires results to be reported, which includes what was found to be working. The following were tested and held:

- Control owners outside the security function could state their own obligations without prompting, which is what makes a five-person function viable at 200 staff.
- Cross-engagement access in the delivery zone failed at the encryption key boundary rather than at application authorisation, tested from four accounts.
- The secret scanning block was verified by committing a synthetic credential, which was blocked.
- Gate C approval was followed during the one S1 incident of the year, at the point where bypassing it would have been most convenient.
- Backup retention locks could not be shortened by an operational credential, tested by attempting it.
- Two requests for consumer AI tooling were refused at procurement on contractual terms, with the refusals recorded.

## 6. Scope limitations

The security function and ISMS governance were not audited, for the independence reason at section 2. At IA-01 the competence sample was drawn from the HR system and therefore contained no associates; the limitation was recorded at the time and the condition was found at IA-06 once the sampling frame changed. At IA-01 the Statement of Applicability was reviewed as a document and not tested against operating evidence; that test happened at IA-03 and produced NC-06. Both are recorded because a checklist line marked Conforms is only as strong as the method behind it.

## 7. Conclusion and next steps

1. Close NC-01. It is the gating item for certification and it is past due.
2. Make the engagement register the authoritative source for every people control, which addresses the common cause behind NC-03, NC-08 and the clause 5.2 comment.
3. Bring corrective action closure rates to target. The Q1 2027 management review should treat OBJ-10 as its principal agenda item rather than as a report.
4. Re-test the two Statement of Applicability statuses corrected after NC-06, to confirm the correction holds.
5. Proceed to stage 1 certification in Q2 2027 only once item 1 is verified effective, not merely actioned.

## 8. Distribution

CEO, CISO, the board, and each finding owner. Available to the certification body and, on request under their contracts, to clients.
