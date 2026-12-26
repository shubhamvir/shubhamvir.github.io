# AAI-ISMS-02 ISMS Scope Statement

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | AAI-ISMS-02 ISMS Scope Statement |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-11-18 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 4.3 |
| **Related documents** | AAI-ISMS-01 Context; architecture/zones.md; soa-exclusions.md |

## 1. Scope statement
> The Information Security Management System of Afraid AI Ltd covers the provision of IT consulting and
> advisory services, managed services, and custom software development and support, to clients from its
> Dublin office and from client and remote locations, including the information assets, people, processes
> and technology of the Build, Delivery and Corporate zones. In accordance with the Statement of
> Applicability, version 1.2 dated 18 November 2026.

That paragraph is what would appear on a certificate. The rest of this document says what it means.

## 2. Organisational boundaries
All of Afraid AI Ltd: all 200 staff across the ten functions in the company profile, and all associates and
subcontractors engaged on client work. Associates are explicitly inside the scope. They were not inside the
original draft, which is one of the reasons NC-03 and NC-08 were raised.

## 3. Physical boundaries
| In scope | Out of scope |
|---|---|
| The Dublin office floor occupied by Afraid AI | The rest of the building, operated by the managing agent |
| Managed endpoints wherever they are used, including client sites and homes | Client premises themselves |
| Cloud regions hosting the three zones, EU only | Cloud provider physical infrastructure, inherited |

## 4. Technology boundaries
In scope: the Build, Delivery and Corporate zones as described in architecture/zones.md, their gates, the
identity provider, the credential vault, the jump host estate, the central log store, the build pipeline and
artifact signing, and the approved SaaS estate.

Out of scope: client-owned systems themselves. Afraid AI's ISMS governs how its people access those systems,
not how the systems are built. Where a client requires otherwise, that requirement is handled under that
engagement's contract, not by extending this scope.

## 5. Interfaces and dependencies
Clause 4.3 requires interfaces with other organisations to be identified, and for a consultancy this is the
substance of the scope rather than a footnote.

| Interface | Nature | Dependency | Governed by |
|---|---|---|---|
| Client production environments | Afraid AI staff hold privileged access | The client must revoke access when asked; Afraid AI cannot enforce it | PR-02 step 3, PR-03, NC-01, R-03 |
| Client change processes | Releases require client approval | Client change windows and approvers | PR-05 step 6 |
| Client incident contacts | Notification obligations | Contact remaining current | PR-08 step 5, CO-01 to CO-03 |
| Associates and subcontractors | Perform client work using Afraid AI access | Contractual, not employment, controls | P-08, PR-01 step 5 |
| Cloud providers | Host all three zones | Physical and environmental controls inherited | soa-exclusions.md |
| Managed detection supplier | Out-of-hours triage | Currently a 6-month arrangement | A.8.16, recorded Temporary |
| Building managing agent | Physical access and monitoring | Inherited controls | P-13, soa-exclusions.md |

## 6. Justification for exclusions
One Annex A control, A.7.6 Working in secure areas, is excluded. Six are inherited and five are temporary.
All are justified individually in soa-exclusions.md as clause 6.1.3 d) requires. No clause of the standard
is excluded; clauses 4 to 10 apply in full.

## 7. Availability
This scope statement is available to interested parties on request, which clause 4.3 requires as documented
information.

## 8. Review
Reviewed annually, on any change to the service lines or the zone architecture, and before the certification
audit.
