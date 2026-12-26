# Record of Processing Activities

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | Record of Processing Activities |
| **Owner** | Legal and DPO |
| **Approved by** | CISO |
| **Approved** | 2026-12-01 |
| **Next review** | 2027-06-01 |
| **Classification** | Confidential |
| **ISO 27001 reference** | GDPR Article 30, A.5.34 |
| **Related documents** | P-14, legal-register.md |

## Purpose
Afraid AI processes personal data in two capacities and this record keeps them apart, because the obligations
differ and conflating them is how a processor ends up answering a data subject request it has no right to
answer.

## As controller
| Ref | Processing | Data subjects | Categories | Lawful basis | Retention | Recipients |
|---|---|---|---|---|---|---|
| C-01 | Employment administration | Employees | Identity, contact, contract, payroll | Contract; legal obligation | 7 years after leaving | Payroll provider, Revenue |
| C-02 | Recruitment | Candidates | Identity, contact, CV, references | Legitimate interest; consent for retention | 12 months | Applicant tracking provider |
| C-03 | Background screening | Employees, associates | Identity, right to work, references, criminal record check where a client contract requires it | Legal obligation; contract | Result only, 3 years | Screening provider |
| C-04 | Associate and contractor administration | Associates | Identity, contact, contract, insurance | Contract | 6 years after last engagement | None |
| C-05 | Access and security logging | Employees, associates | Account identifiers, access events, device identifiers | Legitimate interest, balanced in LR-03 | 12 months hot, 24 cold | None |
| C-06 | Privileged session recording | Employees, associates | Screen and keystroke content of client sessions | Legitimate interest and contract CO-02 | Per client contract, 12 to 24 months | Affected client on request |
| C-07 | Client relationship management | Client staff | Name, role, business contact | Legitimate interest | Duration of relationship plus 2 years | None |
| C-08 | Training records | Employees, associates | Identity, completion dates | Legal obligation; contract | 3 years | Training platform |

## As processor
| Ref | Engagement type | Controller | Categories | Instruction | Retention | Subprocessors |
|---|---|---|---|---|---|---|
| P-01 | Managed services operation | Bank client A | As held in the client's systems, accessed not copied | Statement of work and security schedule | No copy retained; recordings per CO-02 | None |
| P-02 | Managed services operation | Bank client B | As above | As above | As above | None |
| P-03 | Application development and support | Three software clients | Client application data, masked for development under PR-04 | Statement of work | Engagement term plus support period | Cloud hosting provider, disclosed |
| P-04 | Advisory and assessment | Various | Documents and extracts provided by the client | Statement of work | 30 days after closure, then destroyed under PR-02 | None |

## Transfers
No transfer of client personal data outside the EEA. Corporate systems are EU-hosted. Where a supplier
processes data outside the EEA, the transfer is recorded against that supplier with its lawful basis; there
are currently two, both for support access only.

## Data subject requests
Requests about Afraid AI's own processing are handled by the DPO within one month. Requests concerning data
processed for a client are passed to that client as controller without undue delay and are not answered by
Afraid AI.

## A note on section C-06
Session recording is both a security control and the processing of employee personal data. Both are stated
rather than one being allowed to obscure the other. The balancing test for LR-03 is held with this record.

## Review
Reviewed every six months and whenever a new engagement type is taken on.
