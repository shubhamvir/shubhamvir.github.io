# AAI-AUD-04 Nonconformity and Corrective Action Log

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-AUD-04 Nonconformity and Corrective Action Log |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-02-15 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 10.2 |
| **Related documents** | AAI-AUD-03 Internal audit report |

## 1. Summary

| | |
|---|---|
| Findings | 9 |
| Open | 7 |
| Closed | 2 |
| Major | 2 |
| Minor | 6 |
| Improvement | 1 |

## 2. The log

| Ref | Grade | Clause or control | Finding | Owner | Due | Status |
|---|---|---|---|---|---|---|
| [NC-01](findings/NC-01.md) | major | A.5.18 Access rights, A.6.5 Responsibilities after termination | Client-side access revocation is not tracked to completion | IT Lead | 2026-11-30 | open |
| [NC-02](findings/NC-02.md) | major | Clause 9.3 Management review | No management review performed since the ISMS was established | CEO | 2026-03-31 | closed |
| [NC-03](findings/NC-03.md) | minor | A.5.19, A.5.21, A.6.6 Supplier relationships, ICT supply chain and confidentiality agreements | Associate consultants onboarded without data processing agreements | Legal and DPO | 2026-09-30 | closed |
| [NC-04](findings/NC-04.md) | minor | A.8.33, A.8.11 Test information and data masking | Unmasked client data found in a build environment | Head of Software Engineering | 2026-10-31 | open |
| [NC-05](findings/NC-05.md) | minor | A.8.15 Logging | Session recording retention below the contractual requirement | Security Operations | 2027-01-31 | open |
| [NC-06](findings/NC-06.md) | minor | Clause 6.1.3, A.8.28 Secure coding | Statement of Applicability records a control as implemented without supporting evidence | CISO | 2027-01-31 | open |
| [NC-07](findings/NC-07.md) | minor | A.5.7 Threat intelligence | Threat intelligence does not reach the risk assessment | CISO | 2027-02-28 | open |
| [NC-08](findings/NC-08.md) | minor | A.6.3 Awareness, education and training | Associate consultants are outside the training matrix | People Lead | 2027-01-31 | open |
| [OFI-01](findings/OFI-01.md) | ofi | A.8.25 Secure development life cycle | Threat modelling does not extend to internal build tooling | Head of Software Engineering | 2027-03-31 | open |

## 3. Overdue, as at 2026-12-26

| Ref | Due | Owner | Position |
|---|---|---|---|
| NC-01 | 2026-11-30 | IT Lead | Past due. Escalated to the Q1 2027 management review. |
| NC-04 | 2026-10-31 | Head of Software Engineering | Past due. Escalated to the Q1 2027 management review. |

## 4. Effectiveness review

Clause 10.2 f) requires the effectiveness of each corrective action to be reviewed. Verification for each finding is recorded in its own file and is not marked complete on the strength of the action being performed; it requires evidence that the cause no longer produces the effect.

## 5. Machine-readable version

`registers/nonconformity-log.csv`
