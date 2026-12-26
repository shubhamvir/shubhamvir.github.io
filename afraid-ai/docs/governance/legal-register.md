# Legal and Contractual Register

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | Legal and Contractual Register |
| **Owner** | Legal and DPO |
| **Approved by** | CISO |
| **Approved** | 2026-12-01 |
| **Next review** | 2027-03-01 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 4.2, A.5.31, A.5.32, A.5.33, A.5.34 |
| **Related documents** | P-14 Compliance and Legal Policy |

## Purpose
To hold the obligations Afraid AI must meet, their source, their owner, and the controls that meet them.
Reviewed quarterly by the DPO. Last reviewed 1 December 2026.

## Statutory and regulatory
| Ref | Obligation | Source | Owner | Met by |
|---|---|---|---|---|
| LR-01 | Lawful processing, data subject rights, breach notification within 72 hours as controller | GDPR, Regulation (EU) 2016/679; Data Protection Act 2018 | Legal and DPO | P-14, P-09, PR-08, ropa.md |
| LR-02 | Processor obligations: act on controller instruction, assist with requests, notify without undue delay, subprocessor consent | GDPR Article 28 | Legal and DPO | P-07, P-08, PR-08 |
| LR-03 | Employee monitoring proportionality, notice before monitoring | Data Protection Act 2018; employment law | People Lead | P-02 section 10, P-11 section 3 |
| LR-04 | Transfers outside the EEA on a lawful basis | GDPR Chapter V | Legal and DPO | P-14 section 3.3 |
| LR-05 | Records retention for statutory periods, including employment and tax | Irish statute | CFO | P-04 section 6, P-14 section 4 |
| LR-06 | Dependency licence compliance in delivered software | Copyright and licence terms | Head of Software Engineering | P-14 section 5, PR-05 |

### NIS2
Afraid AI is not itself in scope of NIS2 as an entity. Its two banking clients are, and they have flowed down
security and incident reporting obligations through contract. Those obligations are therefore recorded as
contractual entries CO-01 and CO-02 below rather than as regulatory ones, which is the honest position:
compliance is owed to the client, not to the regulator, and the client is the party that will audit it.

## Contractual
| Ref | Obligation | Source | Owner | Met by |
|---|---|---|---|---|
| CO-01 | Incident notification to client within 24 hours of declaration | Bank client A, security schedule | Head of Managed Services | P-09 section 6, PR-08 step 5 |
| CO-02 | Incident notification within 24 hours; annual client-led audit; 24-month retention of privileged session recordings | Bank client B, security schedule | Head of Managed Services | P-11 section 4, P-07 section 7 |
| CO-03 | Notification within 72 hours for all other clients unless their statement of work says otherwise | Standard terms | Head of Consulting Delivery | P-09 section 6 |
| CO-04 | Subcontractor and associate disclosure before engagement | Four client framework agreements | Head of Consulting Delivery | P-08 section 3, PR-01 step 5 |
| CO-05 | Return or destruction of client data within 30 days of engagement end, with certificate | Standard terms | Head of Consulting Delivery | PR-02 |
| CO-06 | Background screening to a stated standard for staff with production access | Bank clients A and B | People Lead | P-12 section 3 |
| CO-07 | Software bill of materials with every release | Three software clients | Head of Software Engineering | PR-05 step 4 |
| CO-08 | Vulnerability disclosure in delivered software within 5 business days of confirmation | Three software clients | Head of Software Engineering | PR-10 step 6 |
| CO-09 | No use of client data or code for training, demonstration or marketing | All clients | Head of Consulting Delivery | P-02 section 5, P-08 section 6 |

## Retention obligations derived
Log and recording retention is set per client from CO-02 and CO-03 and written to the engagement record at
onboarding, from where the monthly check in P-11 section 4 reads it. The divergence this register was
created to prevent is NC-05.

## Review
Quarterly by the DPO, and whenever a new client contract introduces an obligation not already listed. The
next review is due 1 March 2027.
