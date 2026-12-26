# AAI-ISMS-01 Context of the Organisation

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | AAI-ISMS-01 Context of the Organisation |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-11-18 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clauses 4.1, 4.2, 4.4 |
| **Related documents** | AAI-ISMS-02 Scope; legal-register.md; AAI-RSK-03 Risk register |

## 1. Purpose
To determine the internal and external issues and the interested parties relevant to the ISMS, as clauses 4.1
and 4.2 require, so that the risk assessment addresses the company Afraid AI actually is.

## 2. External issues
| Ref | Issue | Effect on the ISMS |
|---|---|---|
| EX-01 | Clients increasingly make ISO 27001 certification a condition of tender | Certification is a commercial requirement, not a hygiene exercise; drives the 2027 timetable |
| EX-02 | Two clients are NIS2 regulated entities and flow obligations down by contract | Afraid AI must meet NIS2-derived terms it is not itself regulated for; see CO-01, CO-02 |
| EX-03 | Attackers target IT service providers as a route to their clients | The threat model is supply chain compromise, not opportunistic crime; drives the zone and gate architecture |
| EX-04 | Tight Irish security labour market | A five-person security function must operate through control owners in the business; see raci.md |
| EX-05 | Client security questionnaires and annual client audits | Evidence must be re-performable by an outsider, not merely held internally |
| EX-06 | Generative AI tooling is now in general use by consultants | Client material must be kept out of consumer AI services; see P-02 section 6 |
| EX-07 | GDPR enforcement and data subject rights | Dual controller and processor roles must be kept distinct; see ropa.md |

## 3. Internal issues
| Ref | Issue | Effect on the ISMS |
|---|---|---|
| IN-01 | Consultants hold privileged credentials in client production systems | The central risk of the business; drives Gate C, session recording and PR-03 |
| IN-02 | Delivery uses associates and subcontractors to flex capacity | Associates are not in the HR system, so controls driven from it miss them; cause of NC-03 and NC-08 |
| IN-03 | Engineers want realistic data to develop against | Creates pressure at Gate B; cause of NC-04 |
| IN-04 | Engagements end on a date but client-side access does not end by itself | Cause of NC-01, the major finding; drives PR-02 step 3 |
| IN-05 | Revenue depends on billable utilisation | Security work competes with billable time; corrective actions slip, visible as OBJ-10 at 22% |
| IN-06 | Fully distributed workforce, one office, no client data on premises | Physical controls are mostly inherited; see soa-exclusions.md |
| IN-07 | The ISMS is nine months old | Controls exist but evidence of operation over time is thin; the reason two controls were overstated in NC-06 |

## 4. Interested parties and their requirements
| Party | Requirements | How determined | Met by |
|---|---|---|---|
| Clients | Confidentiality of their data, no cross-client exposure, notification within contract windows, right to audit, no use of their material for anything else | Contracts, questionnaires, client audits | P-07, P-11, PR-02, legal-register.md |
| Bank clients specifically | NIS2-derived terms, 24-hour notification, 24-month recording retention, enhanced screening | Security schedules | CO-01, CO-02, CO-06 |
| Employees and associates | Clear rules, proportionate monitoring, no blame for reporting | Engagement surveys, consultation | P-02, P-09 section 3, P-12 |
| Board and shareholders | Certification achieved, client contracts retained, no material incident | Board meetings | Clause 9.3 management review |
| Data subjects | Rights under GDPR, lawful processing | Statute | P-14, ropa.md |
| Data Protection Commission | Lawful processing, breach notification | Statute | LR-01, PR-08 step 6 |
| Suppliers and subprocessors | Clear security requirements, workable terms | Contract negotiation | P-08 |
| Certification body | A conforming ISMS with evidence of operation | ISO/IEC 27001:2022 | This ISMS |

## 5. Requirements that are not in scope
Afraid AI is not a payment institution, holds no cardholder data, and operates no critical national
infrastructure in its own right. PCI DSS, DORA and NIS2 as a regulated entity are therefore outside the
ISMS, and stating so here prevents the register being padded with obligations the company does not owe.

## 6. The ISMS and its processes, clause 4.4
The ISMS covers: context and scope, risk assessment and treatment, the Statement of Applicability, the policy
and procedure set, operational controls, performance measurement, internal audit, management review, and
corrective action. Their interactions and sequence are shown in the lifecycle view of the case study, and
each has a named owner in raci.md.

## 7. Review
Reviewed annually and whenever a new client contract, service line or obligation changes the picture above.
