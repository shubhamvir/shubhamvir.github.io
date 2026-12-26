# Access Review Evidence Pack, Q4 2026

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | Access Review Evidence Pack, Q4 2026 |
| **Owner** | IT Lead |
| **Approved by** | CISO |
| **Approved** | 2026-12-12 |
| **Next review** | 2027-03-31 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 9.1, A.5.18, A.5.15, A.8.2 |
| **Related documents** | PR-07 Access Review Procedure; AAI-AUD-02 Checklist |

## 1. What this pack is
A complete, re-performable record of the Q4 2026 quarterly corporate access review and the December monthly
delivery zone reconciliation. An auditor should be able to take the extracts in section 3, apply the stated
criteria, and arrive at the same conclusions without asking anyone a question. That is the test this pack is
built to pass.

Period: 1 October to 31 December 2026. Review performed 8 to 12 December 2026.

## 2. Scope and criteria
| | |
|---|---|
| **Systems in scope** | Identity provider, credential vault, cloud accounts for all three zones, source control, CRM and PSA, finance, HR, collaboration suite |
| **Populations** | 211 identities (200 staff, 11 active associates), 34 service accounts, 6 live engagements |
| **Criterion, corporate** | An entitlement is justified if it derives from the current role in the HR system. Anything else is an exception. |
| **Criterion, privileged** | A privileged entitlement additionally requires a written reason from the system owner. Absence of a reason is an exception regardless of whether the entitlement is appropriate. |
| **Criterion, delivery zone** | An entitlement is justified if it maps to an engagement that is open and within its end date. Anything else is an exception. |
| **Criterion, service accounts** | A service account requires a named human owner. Absence of one is an exception. |

## 3. Source extracts
Extracts are held alongside this pack. Each was taken by the stated command or export, timestamped, and
hashed so that the review can be shown to have been performed against that exact data.

| Ref | Extract | Taken | Rows | Method |
|---|---|---|---|---|
| EX-A | Identity provider entitlement export, all systems | 2026-12-08 09:14 UTC | 3,418 | Admin API export, full entitlement graph |
| EX-B | HR system active roster | 2026-12-08 09:16 UTC | 200 | Scheduled report, active employees |
| EX-C | Engagement register, open engagements with team members | 2026-12-08 09:17 UTC | 6 engagements, 74 assignments | Register export |
| EX-D | Credential vault entitlements and checkout history for the quarter | 2026-12-08 09:20 UTC | 61 entitlements, 287 checkouts | Vault audit export |
| EX-E | Service account inventory with declared owners | 2026-12-08 09:22 UTC | 34 | Cloud inventory, tag query |

Reconciliation EX-A against EX-B and EX-C was performed by script, not by eye. The script, its input hashes
and its output are retained with the extracts. A reviewer re-running it against the same inputs obtains the
same exception list, which is what makes this pack evidence rather than assertion.

## 4. Review decisions
Each system owner reviewed their own list. IT performed the extraction and the reconciliation but made no
keep or remove decision, because IT is not in a position to know whether a Finance entitlement is still
needed.

| System | Owner | Entitlements | Keep | Remove | Change | Privileged kept with a reason |
|---|---|---|---|---|---|---|
| Identity provider | IT Lead | 211 | 203 | 6 | 2 | 4 of 4 |
| Credential vault | Security Operations | 61 | 55 | 6 | 0 | 27 of 27 |
| Cloud, build zone | Head of Software Engineering | 34 | 31 | 3 | 0 | 9 of 9 |
| Cloud, delivery zone | Head of Managed Services | 112 | 104 | 8 | 0 | 18 of 18 |
| Cloud, corporate | IT Lead | 48 | 45 | 3 | 0 | 6 of 6 |
| Source control | Head of Software Engineering | 97 | 89 | 7 | 1 | 5 of 5 |
| CRM and PSA | Head of Consulting Delivery | 86 | 80 | 6 | 0 | 3 of 3 |
| Finance | CFO | 19 | 17 | 2 | 0 | 5 of 5 |
| HR | People Lead | 14 | 13 | 1 | 0 | 3 of 3 |
| Collaboration | IT Lead | 211 | 208 | 3 | 0 | 2 of 2 |
| **Total** | | **893** | **845** | **45** | **3** | **82 of 82** |

### 4.1 Reviews returned and rejected
Two reviews were returned to the reviewer before being accepted:

- **CRM and PSA**, first submission marked all 86 entitlements keep with no reason recorded against any of
  the three privileged ones. Rejected under PR-07 step 3 and returned. The resubmission removed six and
  gave reasons for all three privileged entitlements.
- **Source control**, first submission gave a reason of "needed" against two privileged entitlements.
  Rejected as not a reason. The resubmission identified one as genuinely required for release signing
  administration and one as a legacy grant, which was removed.

Recording rejected submissions is deliberate. A review in which every reviewer approved everything first
time is usually a review that did not happen, and an auditor is entitled to see which ones were sent back.

## 5. Exceptions found by reconciliation
| Ref | Exception | Count | Disposition |
|---|---|---|---|
| EXC-01 | Entitlement with no matching current role in EX-B | 6 | All six were movers whose previous role access had not been removed. All removed by 2026-12-15. Cause referred to PR-06 mover handling. |
| EXC-02 | Delivery zone entitlement with no open engagement in EX-C | 2 | Both related to an engagement closed 2026-11-28 where expiry had been extended manually during handover. Both removed 2026-12-10. Manual extension capability removed from the register on 2026-12-18. |
| EXC-03 | Service account with no named human owner in EX-E | 3 | Two were assigned owners. One could not be attributed to any current purpose and was disabled on 2026-12-11, then deleted on 2026-12-18 after seven days with no failures observed. |
| EXC-04 | Vault entitlement held by a leaver | 0 | None. |
| EXC-05 | Privileged entitlement kept without a reason, after resubmission | 0 | None. Five were present in first submissions, all resolved as described in 4.1. |

## 6. Actions and verification
| Action | Owner | Target | Completed | Verified by |
|---|---|---|---|---|
| Remove 45 entitlements agreed for removal | IT Lead | 2026-12-17 | 2026-12-15 | Re-extract EX-A on 2026-12-16, all 45 absent |
| Apply 3 entitlement changes | IT Lead | 2026-12-17 | 2026-12-16 | Re-extract, all 3 reflect the agreed scope |
| Assign or retire 3 unowned service accounts | IT Lead | 2026-12-17 | 2026-12-18 | EX-E re-extract, 34 accounts all owned, one deleted |
| Remove manual expiry extension from the engagement register | Head of Consulting Delivery | 2026-12-19 | 2026-12-18 | Attempted extension on a test engagement, refused |

### 6.1 Post-review reconciliation
EX-A was re-extracted on 2026-12-16 at 10:02 UTC and reconciled against the decisions. The post-review state
matches the decision record exactly: 845 entitlements remain, 45 are gone, 3 are changed. The reconciliation
output is retained with the extracts.

This step is the one most often missing from an access review. A review that records decisions but never
confirms that the system matches them afterwards evidences an intention, not a control.

## 7. Relationship to the audit findings
This review is not evidence that NC-01 is closed. NC-01 concerns access **at the client**, which no Afraid AI
extract can see. This pack covers access **at Afraid AI** only, and says so explicitly so that it cannot be
offered as closure evidence for a finding it does not address. EXC-02 is adjacent to NC-01 and shows the
internal side of the same engagement closure working as intended once the manual extension path was removed.

## 8. Metrics produced
| Measure | Objective | Result |
|---|---|---|
| Delivery zone entitlements without an open engagement, December | OBJ-01, target 0 | 2 |
| Reviews requiring resubmission | Not an objective | 2 of 10 |
| Privileged entitlements kept with a recorded reason | Internal target 100% | 82 of 82 after resubmission |
| Days from decision to verified removal, longest | Internal target 5 working days | 3 |

OBJ-01 was not met in December. The count fell across the quarter from 7 in October to 4 in November to 2 in
December, and the manual extension path that caused both December cases has since been removed, so the
expectation is 0 in January. That expectation is recorded here so the Q1 review can test it.

## 9. Sign-off
| | |
|---|---|
| **Prepared by** | IT Lead, extraction and reconciliation |
| **Decisions by** | The ten system owners named in section 4 |
| **Reviewed by** | CISO, 2026-12-12 |
| **Next review** | Corporate, Q1 2027 by 2027-03-31. Delivery zone, monthly, next January 2027. |
