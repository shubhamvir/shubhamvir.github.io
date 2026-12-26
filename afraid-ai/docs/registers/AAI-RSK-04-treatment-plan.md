# AAI-RSK-04 Risk Treatment Plan and Risk Acceptance

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-RSK-04 Risk Treatment Plan |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-02-15 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clauses 6.1.3, 8.3 |
| **Related documents** | AAI-RSK-03 Risk register; AAI-SOA-01 Statement of Applicability |

## 1. Purpose

Clause 6.1.3 requires a treatment plan and clause 8.3 requires it to be implemented. This document holds, for every risk, the option chosen, the controls that deliver it, the owner, the date and the current state.

## 2. Plan by treatment option

### Avoid, stop doing the thing (1)

| Risk | Residual | Owner | Controls | Action | Due | Status |
|---|---|---|---|---|---|---|
| R-25 Client material used to train a vendor's models | 5 | CEO | A.5.23 · A.5.20 · A.5.34 · Contract terms | The board decided not to accept any service whose terms permit training on client inputs. Procurement rejects them at onboarding, the approved enterprise tooling carries contractual terms forbidding it, and client contracts commit Afraid AI to the same position in writing. | Complete | complete |

### Modify, mitigate with controls (21)

| Risk | Residual | Owner | Controls | Action | Due | Status |
|---|---|---|---|---|---|---|
| R-01 Client privileged credentials misused or disclosed | 10 | Head of Managed Services | Gate C · A.8.2 · A.5.17 · A.8.24 | Vault checkout is the only route that works: client systems reject credentials presented from anywhere but a jump host, so the supported path is also the only functioning one. | 2027-02-28 | on-track |
| R-02 Client production data copied into a build environment | 10 | Head of Software Engineering | Gate B · A.8.33 · A.8.11 · A.5.34 | Build zone storage refuses unmasked data: Gate B records the masking state and an expiry, and environments mount nothing without that record. | 2027-03-31 | on-track |
| R-03 Client access outlives the engagement that justified it | 12 | Head of Consulting Delivery | A.5.18 · A.5.15 · Engagement register | Entitlements derive from the engagement register and expire on the statement of work end date without anyone acting. Monthly reconciliation reports every entitlement with no live engagement behind it. | 2027-04-30 | overdue |
| R-04 Client source code exfiltrated | 4 | Head of Software Engineering | A.8.4 · Egress proxy · A.8.20 · A.8.23 | Repository access granted per engagement, single inspected egress path with allowlisted registries, and full logging of what left. | Complete | complete |
| R-05 Unreviewed or unsigned release reaches client production | 8 | Head of Software Engineering | Gate A · A.8.32 · A.8.29 · A.8.25 | Releases are deliverable only as signed artifacts through the handover route, with an emergency path that still requires a second approver and produces the same record retrospectively. | Complete | complete |
| R-06 Cross-client exposure in the delivery zone | 5 | Head of Consulting Delivery | A.8.3 · A.8.24 · A.8.22 | Per-client encryption keys and per-engagement workspaces, with an automated test that a consultant staffed on two engagements cannot reach one from the other. | Complete | complete |
| R-07 Consultant laptop compromised on a client site or public network | 6 | IT Lead | A.8.1 · A.8.7 · A.6.7 · ZTNA | Managed devices with disk encryption and endpoint detection, per-application access rather than network access, and no client credentials held on the device. | Complete | complete |
| R-08 Privileged internal account compromised by phishing | 5 | IT Lead | A.5.17 · A.8.5 · A.8.2 | Passkeys or FIDO2 mandatory for IT, Security, Engineering leads, Finance and the executive team, with no standing administrative rights. | Complete | complete |
| R-10 Leaver retains access at Afraid AI or at a client | 8 | IT Lead | A.5.18 · A.6.5 · A.5.16 · Engagement register | Leaver process raises a tracked client notification per live engagement and stays open until the client confirms revocation in writing. | 2027-03-31 | on-track |
| R-11 Subcontractor processes client data without a DPA | 4 | Legal and DPO | A.5.19 · A.5.20 · A.5.21 · A.6.6 | No associate receives an engagement record without an executed DPA and NDA, and client contracts require named disclosure of subcontractors before they start. | Complete | complete |
| R-12 Release signing key compromised | 5 | Head of Software Engineering | A.8.24 · A.8.2 · A.5.21 | Hardware-backed key store, signing only from ephemeral pipeline identities, annual rotation, and a published revocation procedure clients can act on. | 2027-04-30 | on-track |
| R-13 Privileged session evidence missing when it is needed | 6 | Security Operations | A.8.15 · A.8.16 · A.5.28 | Retention set from the contractual requirement per client, with an automated monthly check comparing configured retention against the engagement terms. | 2027-01-31 | on-track |
| R-14 Ransomware on the corporate estate | 6 | IT Lead | A.8.7 · A.8.13 · A.8.22 · A.5.29 | Immutable backups on a separate credential path with quarterly restore testing, endpoint detection everywhere, and no network route from the corporate zone into delivery. | Complete | complete |
| R-15 Client data retained beyond the contractual period | 6 | Head of Consulting Delivery | A.8.10 · A.5.33 · A.5.34 | Deletion scheduled from the engagement end date automatically, with a certificate of destruction issued to the client as a closing deliverable rather than an internal task. | 2027-03-31 | on-track |
| R-16 Compromised dependency reaches a client application | 8 | Head of Software Engineering | A.5.21 · A.8.28 · A.8.29 · Gate A | Dependency scanning and a generated bill of materials on every build, pinned versions, and the bill of materials handed to the client so they can act on a future disclosure. | 2027-04-30 | on-track |
| R-18 Cloud misconfiguration exposes a delivery data store | 5 | IT Lead | A.8.9 · A.5.23 · A.8.20 · A.8.24 | Infrastructure defined as code with policy-as-code gates, continuous posture monitoring for drift, and console write access removed in favour of break-glass. | Complete | complete |
| R-20 Staff put client material into unapproved AI tools | 9 | CISO | A.5.10 · A.8.12 · A.6.3 · A.5.23 | An approved enterprise service with contractual terms that forbid training on inputs, data loss prevention on the unapproved ones, and training that explains the distinction rather than banning the category. | 2027-01-31 | overdue |
| R-21 Logging insufficient to reconstruct an incident | 6 | Security Operations | A.8.15 · A.8.16 · A.8.17 · A.5.28 | Coverage mapped against the incident playbooks rather than against the system list, append-only storage nobody can edit, and clock synchronisation from a common source. | Complete | complete |
| R-22 Certification not achieved or lost at surveillance | 6 | CISO | Clause 9.2 · Clause 9.3 · Clause 10.2 | Nonconformity register reviewed at every quarterly management review, with the verification method fixed when the action is agreed rather than when it is checked. | 2027-01-31 | on-track |
| R-23 CRM or PSA account takeover exposes the client base | 3 | CFO | A.5.23 · A.8.2 · A.8.5 · A.5.19 | Single sign-on enforced with no local accounts, admin roles inventoried and recertified quarterly, and export activity alerted on. | Complete | complete |
| R-24 Backup restore fails when it is needed | 5 | IT Lead | A.8.13 · A.5.30 · A.5.29 | Quarterly restore testing against the agreed recovery objectives, with the test result as the evidence rather than the backup job log. | Complete | complete |

### Share, transfer by contract or insurance (1)

| Risk | Residual | Owner | Controls | Action | Due | Status |
|---|---|---|---|---|---|---|
| R-09 Business email compromise causes a fraudulent payment | 8 | CFO | A.5.14 · A.6.3 · A.5.3 · A.8.12 | Out-of-band verbal verification mandatory for any bank detail change, DMARC at enforcement, external sender marking, and segregation of duties between creating a payee and releasing a payment. Residual financial loss is transferred under the crime section of the cyber policy with a 25,000 euro excess retained. | Complete | complete |

### Retain, accept (2)

| Risk | Residual | Owner | Controls | Action | Due | Status |
|---|---|---|---|---|---|---|
| R-17 Key person dependency in a five-person security team | 6 | CISO | A.5.2 · A.5.37 · A.6.5 | Runbooks for every operation the team performs, managed detection for out-of-hours cover, and named deputies per control area. The remaining residual of 6 is accepted by the board: a five-person function cannot be made fully redundant at this headcount, and the acceptance is re-dated at each annual review. | 2027-05-31 | on-track |
| R-19 Client security review failure costs a contract | 4 | CISO | Clause 6.1.3 · A.5.36 · Evidence index | Statement of Applicability and evidence index maintained as the answer library, with certification as the structural fix. The residual of 4 is within appetite and accepted rather than treated further, because the next increment of effort buys very little. | 2027-03-31 | on-track |

## 3. Risk acceptance

Residual risk within appetite, a score of 9 or below, is accepted by the risk owner at the quarterly review. Residual risk above appetite requires board acceptance with a date, or a plan that brings it within appetite.

### Above appetite, requiring board attention (3)

| Risk | Residual | Position |
|---|---|---|
| R-03 Client access outlives the engagement that justified it | 12 | Treatment plan in force, target 2027-04-30, status overdue. Not accepted. |
| R-01 Client privileged credentials misused or disclosed | 10 | Treatment plan in force, target 2027-02-28, status on-track. Not accepted. |
| R-02 Client production data copied into a build environment | 10 | Treatment plan in force, target 2027-03-31, status on-track. Not accepted. |

None of the three is accepted. All carry a treatment plan. R-03 has passed its due date and is the subject of the major nonconformity NC-01, which is why it appears in the Q1 2027 management review as a standing item rather than as a report.

## 4. Open actions

25 of 25 risks carry an open action. Progress against due dates is reported quarterly under governance/metrics.md, objective OBJ-10.
