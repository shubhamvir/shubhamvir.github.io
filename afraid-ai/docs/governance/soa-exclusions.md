# Statement of Applicability Exclusions and Inherited Controls

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | Statement of Applicability Exclusions and Inherited Controls |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-11-18 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 6.1.3 d), Annex A |
| **Related documents** | AAI-SOA-01 Statement of Applicability; P-13 |

## Purpose
Clause 6.1.3 d) requires the Statement of Applicability to justify both inclusions and exclusions. This
document holds the justification for every control not recorded as Implemented, so that the reasoning is
written down rather than implied by a status field.

## Excluded, 1 control
| Control | Title | Justification |
|---|---|---|
| A.7.6 | Working in secure areas | Afraid AI operates no secure area. It occupies part of one floor of a managed Dublin building, holds no client data on the premises in any form including printed, and runs no server room or data centre; all production compute is in cloud regions. There is therefore no secure area in which to define working procedures. Reviewed annually, and the exclusion lapses immediately if the company takes on premises of its own or begins to hold client data on site. |

## Inherited, 6 controls
These are operated by a third party and Afraid AI's role is to hold and review the assurance. Recording them
as Implemented would claim work the company does not do.

| Control | Title | Operated by | Afraid AI's role |
|---|---|---|---|
| A.7.1 | Physical security perimeters | Building managing agent; cloud providers | Hold assurance reports, review annually |
| A.7.2 | Physical entry | Building managing agent | Maintain and review the authorised badge list quarterly |
| A.7.4 | Physical security monitoring | Building managing agent | Review incident reports |
| A.7.5 | Protecting against physical and environmental threats | Building; cloud providers | Review the building's assessment; rely on cloud region design |
| A.7.12 | Cabling security | Building managing agent | None. Structured cabling belongs to the building, on a floor Afraid AI does not solely occupy, and no client data traverses it unencrypted in any case |
| A.7.11 | Supporting utilities | Building; cloud providers | Review provider assurance |

## Temporary, 5 controls
A temporary control is working now by an arrangement that is known not to be durable. Recording it as
Implemented would hide a dependency that will fail at a known date.

| Control | Title | Arrangement | Expires |
|---|---|---|---|
| A.5.7 | Threat intelligence | Weekly review is performed by one person with no documented deputy | On appointment of a second reviewer, Q1 2027 |
| A.8.8 | Management of technical vulnerabilities | Build tooling is scanned by a trial licence of a scanner not yet procured | Trial ends 31 March 2027 |
| A.8.11 | Data masking | The verification job runs on a build agent rather than as a managed service | On migration, Q2 2027 |
| A.8.16 | Monitoring activities | Out-of-hours triage is provided by a managed detection supplier under a 6-month arrangement | 30 April 2027 |
| A.8.30 | Outsourced development | Associate code is reviewed by employees, which does not scale past the current associate count | On the next intake, reviewed quarterly |

## Partial, 10 controls
A partial control is operating but not across its full scope. Each has a named gap, an owner and a date, and
each gap appears either in the risk register or in the nonconformity log.

| Control | Gap | Tracked as |
|---|---|---|
| A.5.13 | Labelling is applied in the document system but not to data in client-facing stores | R-16 |
| A.5.18 | Delivery zone reconciliation is monthly; client-side revocation was not tracked to confirmation | NC-01 |
| A.5.21 | ICT supply chain assessment covers purchased platforms, not all associate-supplied tooling | NC-03, R-11 |
| A.6.3 | The training matrix did not include associates | NC-08 |
| A.6.5 | Leaver notification to clients was not tracked to written confirmation | NC-01 |
| A.8.10 | Deletion is evidenced at engagement closure, not yet for derivative copies in all build workspaces | NC-04 |
| A.8.15 | Session recording retention was configured below two client contracts | NC-05 |
| A.8.25 | Threat modelling covers delivered applications, not the build tooling | OFI-01 |
| A.8.28 | Secure coding standard is applied to client code, not to internal automation | NC-06, R-19 |
| A.8.33 | Masked test data verification existed only from November 2026 | NC-04 |

## Honesty of status
Audit IA-03, in June 2026, found two controls recorded as Implemented that the evidence did not support, raised as
NC-06. Both were moved to Partial and the Statement of Applicability was reissued at v1.2. That correction is
the reason this document exists in its current form.

## Review
Reviewed with every reissue of the Statement of Applicability and at least annually.
