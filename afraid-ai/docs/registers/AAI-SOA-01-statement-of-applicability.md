# AAI-SOA-01 Statement of Applicability

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-SOA-01 Statement of Applicability, version 1.2 |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-11-18 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 6.1.3 d) |
| **Related documents** | AAI-RSK-03 Risk register; governance/soa-exclusions.md |

## 1. Basis

A status of Implemented requires a named evidence artifact. Partial means the control operates but internal audit found it incomplete or ineffective, and every Partial here traces to a finding. Temporary means a deliberate interim arrangement with a dated plan to replace it, recorded so that an auditor sees the decision rather than discovering the gap. Inherited means another party operates the control and Afraid AI holds their assurance. Not applicable requires a justification recorded in the exclusions note and reviewed annually.

The ISO/IEC 27001:2022 standard is not reproduced here. Annex A controls appear by number and title only, and every requirement is paraphrased.

## 2. Status definitions

| Status | Meaning |
|---|---|
| Impl | Implemented |
| Partial | Partial |
| Temporary | Temporary |
| Inherited | Inherited |
| Na | Not applicable |

## 3. Summary

| | |
|---|---|
| Implemented | 71 |
| Partial | 10 |
| Temporary | 5 |
| Inherited | 6 |
| Not applicable | 1 |
| **Total** | **93** |

| Theme | Controls |
|---|---|
| A.5 Organizational | 37 |
| A.6 People | 8 |
| A.7 Physical | 14 |
| A.8 Technological | 34 |

## 4. Governing documents

| Ref | Document |
|---|---|
| P-01 | Information Security Policy |
| P-02 | Acceptable Use Policy |
| P-03 | Access Control Policy |
| P-04 | Asset Management and Classification Policy |
| P-05 | Cryptography and Key Management Policy |
| P-06 | Secure Development Policy |
| P-07 | Client Engagement Security Policy |
| P-08 | Supplier and Subcontractor Security Policy |
| P-09 | Incident Response Policy |
| P-10 | Business Continuity and Disaster Recovery Policy |
| P-11 | Logging and Monitoring Policy |
| P-12 | Human Resources Security Policy |
| P-13 | Physical and Environmental Security Policy |
| P-14 | Compliance and Legal Policy |

## 5. The Statement of Applicability

### A.5 Organizational controls

#### A.5.1 Policies for information security

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CISO |
| **Governing document** | P-01 |
| **Risks treated** | None directly |
| **Evidence** | docs/policies/ |

Fourteen policies and ten procedures, each with a named owner, an approval date and an annual review. Approved by the board and published in the handbook every employee and associate must acknowledge.

#### A.5.2 Information security roles and responsibilities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CISO |
| **Governing document** | P-01 |
| **Risks treated** | R-17 |
| **Evidence** | docs/governance/raci.md |

A five-person security function with a RACI naming control owners outside the team. Delivery and Engineering own their own controls; Security owns the standard and the assurance.

#### A.5.3 Segregation of duties

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CISO |
| **Governing document** | P-03, P-06 |
| **Risks treated** | R-05, R-09 |
| **Evidence** | evidence/annex-a/5.3/ |

Nobody approves their own change, access request or release. In Finance no one person can both create a payee and release a payment.

#### A.5.4 Management responsibilities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CEO |
| **Governing document** | P-01 |
| **Risks treated** | R-22 |
| **Evidence** | audit/management-review/ |

Security objectives written into departmental goals, with the quarterly management review a standing board item rather than a security meeting.

#### A.5.5 Contact with authorities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-09 |
| **Risks treated** | None directly |
| **Evidence** | docs/procedures/PR-08.md |

Named contacts at the Data Protection Commission and the NCSC, with the 72-hour notification path written into the incident playbooks rather than worked out during an incident.

#### A.5.6 Contact with special interest groups

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CISO |
| **Governing document** | P-01 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/5.6/ |

Membership of Cyber Ireland and the local ISACA chapter, with sector intelligence fed into the quarterly risk review.

#### A.5.7 Threat intelligence

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | temporary |
| **Owner** | Security Operations |
| **Governing document** | P-11 |
| **Risks treated** | R-16 |
| **Evidence** | evidence/annex-a/5.7/ |

An interim arrangement: a weekly manual review of vendor advisories and sector feeds by the detection team, minuted and fed to the risk review. A platform purchase is approved for Q2 2027 to replace it.

#### A.5.8 Information security in project management

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Consulting Delivery |
| **Governing document** | P-07 |
| **Risks treated** | R-03 |
| **Evidence** | docs/procedures/PR-01.md |

Every client engagement passes a security review at kickoff covering data to be held, access required and the closure plan, before any access is provisioned.

#### A.5.9 Inventory of information and other associated assets

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-04 |
| **Risks treated** | R-03 |
| **Evidence** | afraid-ai/asset-data.js |

Fifteen asset groups with an owner, a custodian, a classification and a retention rule each, reviewed quarterly and reconciled monthly against the engagement register.

#### A.5.10 Acceptable use of information and other associated assets

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CISO |
| **Governing document** | P-02 |
| **Risks treated** | R-20 |
| **Evidence** | docs/policies/P-02.md |

Covers client material explicitly, including which AI tools may be used with it. Distinguishes the approved enterprise service from consumer tools rather than banning the category, because a ban would simply be ignored.

#### A.5.11 Return of assets

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | People Lead |
| **Governing document** | P-12 |
| **Risks treated** | R-10 |
| **Evidence** | docs/procedures/PR-06.md |

Offboarding checklist tied to the HR system, with device return tracked and non-return escalated at day five. Mostly by courier, since staff are rarely in the office.

#### A.5.12 Classification of information

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-04 |
| **Risks treated** | R-06 |
| **Evidence** | docs/policies/P-04.md |

Four levels: Restricted, Client confidential, Confidential and Internal. Client material is Client confidential at minimum, which is what drives the per-client key requirement.

#### A.5.13 Labelling of information

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | Head of Consulting Delivery |
| **Governing document** | P-04 |
| **Risks treated** | R-06 |
| **Evidence** | evidence/annex-a/5.13/ |

Enforced in the document platform and in repositories. Material held inside per-client delivery stores carries its classification in the asset register rather than on the object, which is weaker and recorded as such.

#### A.5.14 Information transfer

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-02 |
| **Risks treated** | R-09, R-20 |
| **Evidence** | evidence/annex-a/5.14/ |

DMARC at enforcement, external senders marked, data loss prevention on outbound attachments, and named approved channels for sending client material.

#### A.5.15 Access control

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-03 |
| **Risks treated** | R-01, R-03 |
| **Evidence** | docs/policies/P-03.md |

Least privilege by default across all three zones. Delivery zone entitlements derive from the engagement register, so access with no live engagement behind it is an exception by construction.

#### A.5.16 Identity management

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-03 |
| **Risks treated** | R-10 |
| **Evidence** | evidence/annex-a/5.16/ |

One identity provider as the single source, with joiner, mover and leaver driven automatically from the HR system rather than from tickets.

#### A.5.17 Authentication information

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-03, P-05 |
| **Risks treated** | R-01, R-08 |
| **Evidence** | evidence/annex-a/5.17/ |

Passkeys or FIDO2 mandatory for IT, Security, Engineering leads, Finance and the executive team. Client credentials are never held by individuals, only checked out of the vault.

#### A.5.18 Access rights

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | IT Lead |
| **Governing document** | P-03 |
| **Risks treated** | R-03, R-10 |
| **Evidence** | audit/nonconformities/NC-01.md |

Quarterly recertification is evidenced for corporate systems. Client-side entitlements depend on the client acting on a revocation notice, and that was not being tracked to completion. Raised as NC-01.

#### A.5.19 Information security in supplier relationships

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-08 |
| **Risks treated** | R-11, R-23 |
| **Evidence** | docs/policies/P-08.md |

Suppliers and associates tiered by data access rather than by procurement route, so a contractor onboarded by a delivery lead enters the same assessment path as a purchased service.

#### A.5.20 Addressing information security within supplier agreements

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-08 |
| **Risks treated** | R-11, R-25 |
| **Evidence** | evidence/annex-a/5.20/ |

Security schedules and DPAs executed before any associate or vendor receives client material, with breach notification timelines flowed down to match client commitments.

#### A.5.21 Managing information security in the ICT supply chain

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-08, P-06 |
| **Risks treated** | R-11, R-12, R-16 |
| **Evidence** | evidence/annex-a/5.21/ |

Bills of materials generated per build and dependencies pinned. Coverage of the tooling the build zone itself depends on is incomplete, so the control is not claimed in full.

#### A.5.22 Monitoring, review and change management of supplier services

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-08 |
| **Risks treated** | R-11 |
| **Evidence** | evidence/annex-a/5.22/ |

Tier one suppliers reviewed quarterly against their own assurance reports, with any change to a subprocessor treated as a change event requiring client notification.

#### A.5.23 Information security for use of cloud services

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-08 |
| **Risks treated** | R-18, R-20, R-23, R-25 |
| **Evidence** | docs/policies/P-08.md |

One cloud organisation with service control policies and account separation per zone and environment. Procurement rejects any service whose terms permit training on customer inputs.

#### A.5.24 Information security incident management planning and preparation

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-09 |
| **Risks treated** | R-13 |
| **Evidence** | docs/procedures/PR-08.md |

Incident response plan with named roles, severity definitions, an out-of-hours path, and a client notification path separate from the internal one because the contractual clocks differ.

#### A.5.25 Assessment and decision on information security events

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-09 |
| **Risks treated** | None directly |
| **Evidence** | docs/procedures/PR-08.md |

Triage criteria distinguish event from incident, with a specific trigger for anything touching a client environment that escalates immediately regardless of apparent severity.

#### A.5.26 Response to information security incidents

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-09 |
| **Risks treated** | R-01, R-02, R-05 |
| **Evidence** | docs/procedures/PR-08.md |

Six playbooks, three of them consultancy-specific: client credential compromise, client data found outside its engagement, and a release defect reaching client production.

#### A.5.27 Learning from information security incidents

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-09 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/5.27/ |

Blameless post-incident reviews feeding the risk register and the detection backlog. Two current detections originated from tabletop exercises rather than real incidents.

#### A.5.28 Collection of evidence

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-09 |
| **Risks treated** | R-13, R-21 |
| **Evidence** | docs/procedures/PR-08.md |

Forensic readiness covering cloud snapshots, session recordings and endpoint images, with chain of custody and a retention hold that overrides normal deletion schedules.

#### A.5.29 Information security during disruption

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-10 |
| **Risks treated** | R-14, R-24 |
| **Evidence** | docs/policies/P-10.md |

Continuity plans keep controls in force during degraded operation, including the rule that Gate C approval still applies during a client incident, when the pressure to bypass it is highest.

#### A.5.30 ICT readiness for business continuity

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-10 |
| **Risks treated** | R-24 |
| **Evidence** | evidence/annex-a/5.30/ |

Recovery objectives agreed per service with the business and tested. Client-facing managed services carry tighter objectives than internal systems because the contracts say so.

#### A.5.31 Legal, statutory, regulatory and contractual requirements

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-14 |
| **Risks treated** | R-15 |
| **Evidence** | docs/governance/legal-register.md |

Register covering GDPR, NIS2 flow-down through client contracts, sector obligations from the two bank clients, and the specific retention terms each engagement imposes.

#### A.5.32 Intellectual property rights

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-14 |
| **Risks treated** | R-04 |
| **Evidence** | evidence/annex-a/5.32/ |

Dependency licence scanning in the pipeline, and client intellectual property handled under the engagement terms with ownership of delivered code stated in every statement of work.

#### A.5.33 Protection of records

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-14, P-04 |
| **Risks treated** | R-15 |
| **Evidence** | docs/policies/P-14.md |

Retention schedule per record type, with audit and incident records held for the certification cycle and client records held for the contractual period and no longer.

#### A.5.34 Privacy and protection of PII

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-14 |
| **Risks treated** | R-02, R-15, R-25 |
| **Evidence** | docs/governance/ropa.md |

Records of processing covering both Afraid AI as controller and as processor for clients, DPIAs where engagements involve personal data, and the Gate B masking requirement.

#### A.5.35 Independent review of information security

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CEO |
| **Governing document** | P-01 |
| **Risks treated** | R-19 |
| **Evidence** | audit/external/ |

Annual external penetration test, plus an internal audit function reporting to the board rather than to the CISO, and client-led audits accepted under the engagement terms.

#### A.5.36 Compliance with policies, rules and standards

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | CISO |
| **Governing document** | P-01 |
| **Risks treated** | R-19, R-22 |
| **Evidence** | docs/governance/metrics.md |

Measured rather than asserted: pipeline gate pass rates, posture findings, access recertification completion and engagement closure timeliness reported to the management review.

#### A.5.37 Documented operating procedures

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-01 |
| **Risks treated** | R-17 |
| **Evidence** | docs/procedures/ |

Ten procedures covering the operations the company actually performs, kept beside the policies and referenced directly from the controls that depend on them.

### A.6 People controls

#### A.6.1 Screening

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | People Lead |
| **Governing document** | P-12 |
| **Risks treated** | R-01 |
| **Evidence** | evidence/annex-a/6.1/ |

Background and reference checks proportionate to role, with enhanced screening for anyone eligible for Gate C access to a client environment, and repeat screening where a client contract requires it.

#### A.6.2 Terms and conditions of employment

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | People Lead |
| **Governing document** | P-12 |
| **Risks treated** | R-11, R-20 |
| **Evidence** | evidence/annex-a/6.2/ |

Security responsibilities in every contract, including the explicit position on client material and on the use of AI tools with it. Associates sign equivalent terms before onboarding.

#### A.6.3 Information security awareness, education and training

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | People Lead |
| **Governing document** | P-12 |
| **Risks treated** | R-09, R-20 |
| **Evidence** | audit/nonconformities/NC-08.md |

Onboarding and annual training complete for employees, with role-specific modules for Engineering and Delivery. Associates working on engagements were outside the training matrix entirely. Raised as NC-08.

#### A.6.4 Disciplinary process

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | People Lead |
| **Governing document** | P-12 |
| **Risks treated** | None directly |
| **Evidence** | docs/policies/P-12.md |

Defined, proportionate and documented, with Security advising rather than deciding, and a separate contractual route for associates.

#### A.6.5 Responsibilities after termination or change of employment

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | People Lead |
| **Governing document** | P-12 |
| **Risks treated** | R-10, R-17 |
| **Evidence** | audit/nonconformities/NC-01.md |

Confidentiality survives termination and internal access is revoked at the identity provider. Client-side revocation is notified but was not tracked to confirmation, which is the same root as NC-01.

#### A.6.6 Confidentiality or non-disclosure agreements

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Legal and DPO |
| **Governing document** | P-12, P-08 |
| **Risks treated** | R-11 |
| **Evidence** | evidence/annex-a/6.6/ |

NDAs for staff, associates and suppliers, reviewed where a client contract imposes stricter terms than the standard template, which the bank clients both do.

#### A.6.7 Remote working

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-02 |
| **Risks treated** | R-07 |
| **Evidence** | docs/policies/P-02.md |

Remote and client-site work is the default, so the controls assume it: managed device as the condition of access, per-application access rather than network access, and no client credentials stored locally.

#### A.6.8 Information security event reporting

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-09 |
| **Risks treated** | None directly |
| **Evidence** | docs/governance/metrics.md |

One reporting channel promoted quarterly, with an explicit no-blame commitment and a specific prompt to report anything noticed inside a client environment.

### A.7 Physical controls

#### A.7.1 Physical security perimeters

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | inherited |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/7.1/ |

The Dublin office building's managing agent operates the perimeter. Afraid AI holds the building's security arrangements and reviews them annually rather than operating the control.

#### A.7.2 Physical entry

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | inherited |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/7.2/ |

Badge access to the floor is managed by the building, with Afraid AI maintaining the authorised list and reviewing it quarterly against current staff.

#### A.7.3 Securing offices, rooms and facilities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | docs/policies/P-13.md |

One Dublin office with no client data held on site and no server room. The office is explicitly not a trusted network, which is what makes the rest of the physical controls proportionate.

#### A.7.4 Physical security monitoring

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | inherited |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/7.1/ |

CCTV and alarm monitoring in common areas under the building's contract. Afraid AI operates none of its own.

#### A.7.5 Protecting against physical and environmental threats

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | inherited |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/7.1/ |

Fire detection, suppression and power protection are building services. Compute runs in cloud regions whose providers evidence the equivalent controls.

#### A.7.6 Working in secure areas

| | |
|---|---|
| **Applicable** | No |
| **Status** | na |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | docs/governance/soa-exclusions.md |

Not applicable. Afraid AI operates no secure areas: there is no data centre, no server room and no restricted zone in the office, and no client data is held on the premises. Reviewed annually in case the position changes.

#### A.7.7 Clear desk and clear screen

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-02 |
| **Risks treated** | R-07 |
| **Evidence** | evidence/annex-a/7.7/ |

Screen lock enforced by device management at five minutes. Clear desk matters less than screen lock for a workforce that works from client offices and cafes, and the policy says so rather than pretending otherwise.

#### A.7.8 Equipment siting and protection

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/7.8/ |

No equipment of consequence is sited anywhere Afraid AI controls. The office holds workstations and a network switch, neither of which carries client material.

#### A.7.9 Security of assets off-premises

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-13, P-02 |
| **Risks treated** | R-07 |
| **Evidence** | evidence/annex-a/7.9/ |

Every laptop is off premises by definition. Full disk encryption, remote wipe, device management enrolment and a reporting obligation within 24 hours of loss are what make that acceptable.

#### A.7.10 Storage media

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-04 |
| **Risks treated** | R-04 |
| **Evidence** | evidence/annex-a/7.10/ |

Removable media blocked by device management on all endpoints, with no business exception process, because the supported transfer routes cover every legitimate case.

#### A.7.11 Supporting utilities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | inherited |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/7.1/ |

Power and connectivity redundancy are building and cloud provider responsibilities, evidenced through their respective assurance reports.

#### A.7.12 Cabling security

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | inherited |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/7.1/ |

Structured cabling is the building's, within a floor Afraid AI does not solely occupy. No client data traverses it unencrypted in any case.

#### A.7.13 Equipment maintenance

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | R-07 |
| **Evidence** | evidence/annex-a/7.13/ |

Endpoint maintenance through the managed device programme, with repairs requiring a wipe first because a repair vendor is not an approved processor.

#### A.7.14 Secure disposal or re-use of equipment

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-13 |
| **Risks treated** | R-07 |
| **Evidence** | evidence/annex-a/7.14/ |

Certified destruction for drives, cryptographic erasure for cloud volumes, and laptops wiped and re-enrolled before reissue, with certificates retained.

### A.8 Technological controls

#### A.8.1 User endpoint devices

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-02 |
| **Risks treated** | R-07 |
| **Evidence** | evidence/annex-a/8.1/ |

Device management enrolment is the condition of access. Encryption, CIS baseline and endpoint detection on every device, including the Linux workstations engineering prefers.

#### A.8.2 Privileged access rights

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-03 |
| **Risks treated** | R-01, R-08, R-12, R-23 |
| **Evidence** | docs/procedures/PR-03.md |

No standing administrative rights anywhere, internally or at a client. Elevation is just in time, approved by a second person, time boxed and session recorded. This is Gate C.

#### A.8.3 Information access restriction

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Consulting Delivery |
| **Governing document** | P-03, P-05 |
| **Risks treated** | R-06 |
| **Evidence** | evidence/annex-a/8.3/ |

Enforced at the data layer, not only in application code: per-client keys on delivery stores and per-engagement workspaces that cannot see one another.

#### A.8.4 Access to source code

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-04 |
| **Evidence** | evidence/annex-a/8.4/ |

Repository access granted per engagement rather than organisation-wide, with branch protection and two-person review on anything that reaches a client release.

#### A.8.5 Secure authentication

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-03 |
| **Risks treated** | R-08, R-23 |
| **Evidence** | evidence/annex-a/8.5/ |

Single sign-on everywhere with no local accounts, phishing-resistant factors for privileged roles, and conditional access evaluating device posture before granting a session.

#### A.8.6 Capacity management

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-10 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/8.6/ |

Capacity planned against the engagement pipeline rather than reactively, since delivery load is known months ahead from the PSA system.

#### A.8.7 Protection against malware

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-06, P-02 |
| **Risks treated** | R-07, R-14 |
| **Evidence** | evidence/annex-a/8.7/ |

Endpoint detection on all devices and servers, container image scanning in the pipeline, and mail filtering with attachment detonation.

#### A.8.8 Management of technical vulnerabilities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | temporary |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-16 |
| **Evidence** | docs/procedures/PR-10.md |

Interim: corporate and build zones are covered by the automated programme, while delivery zone infrastructure is scanned manually each month pending the asset onboarding gate landing in Q2 2027. The gap is recorded with a dated risk acceptance.

#### A.8.9 Configuration management

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-18 |
| **Evidence** | evidence/annex-a/8.9/ |

Everything defined as code with policy-as-code gates in the pipeline and continuous posture monitoring to detect drift from the committed state.

#### A.8.10 Information deletion

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | Head of Consulting Delivery |
| **Governing document** | P-14, P-07 |
| **Risks treated** | R-15 |
| **Evidence** | docs/procedures/PR-02.md |

Deletion is scheduled automatically from the engagement end date, but the certificate of destruction issued to the client is still produced manually and has lagged. Treatment in progress under R-15.

#### A.8.11 Data masking

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | temporary |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-07 |
| **Risks treated** | R-02 |
| **Evidence** | docs/procedures/PR-04.md |

Interim: masking is applied per engagement by scripts reviewed at Gate B, rather than by a central masking service. It works and is evidenced, but it depends on the reviewer. The central service is scheduled for Q3 2027.

#### A.8.12 Data leakage prevention

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-11 |
| **Risks treated** | R-04, R-09, R-20, R-23 |
| **Evidence** | evidence/annex-a/8.12/ |

Egress allowlisting from the build zone, data loss prevention on outbound mail and attachments, and alerting on bulk export from the CRM and delivery stores.

#### A.8.13 Information backup

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-10 |
| **Risks treated** | R-14, R-24 |
| **Evidence** | docs/procedures/PR-09.md |

Immutable backups on a separate credential path, with restores tested quarterly. The test result is the evidence, not the backup job's success message.

#### A.8.14 Redundancy of information processing facilities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-10 |
| **Risks treated** | R-24 |
| **Evidence** | evidence/annex-a/8.14/ |

Multi-zone deployment for the managed services platform, with recovery objectives matching the tightest client contract rather than an internal average.

#### A.8.15 Logging

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | Security Operations |
| **Governing document** | P-11 |
| **Risks treated** | R-13, R-21 |
| **Evidence** | audit/nonconformities/NC-05.md |

All zones ship to an append-only logging account. Session recording retention was set once at rollout and did not match what several client contracts require. Raised as NC-05.

#### A.8.16 Monitoring activities

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | temporary |
| **Owner** | Security Operations |
| **Governing document** | P-11 |
| **Risks treated** | R-13, R-21 |
| **Evidence** | evidence/annex-a/8.16/ |

Interim: a curated detection set runs in house during business hours, with out-of-hours triage provided by a managed detection supplier under a contract renewed quarterly while the in-house rota is built.

#### A.8.17 Clock synchronisation

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-11 |
| **Risks treated** | R-21 |
| **Evidence** | evidence/annex-a/8.17/ |

A common time source across all zones, which is what makes a cross-zone incident timeline reconstructable at all.

#### A.8.18 Use of privileged utility programs

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-03 |
| **Risks treated** | R-01 |
| **Evidence** | docs/procedures/PR-03.md |

Restricted to approved tooling invoked through the jump hosts, with the session recorded and the tool inventory reviewed quarterly.

#### A.8.19 Installation of software on operational systems

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-06 |
| **Risks treated** | R-05 |
| **Evidence** | evidence/annex-a/8.19/ |

Client systems are changed only through the client's own change control. Internal endpoints run an application allowlist with a request route rather than local administrator rights.

#### A.8.20 Networks security

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-06 |
| **Risks treated** | R-04, R-18 |
| **Evidence** | evidence/annex-a/8.20/ |

No flat networks. Private subnets by default, no public addresses on compute, and all egress through a central inspection point.

#### A.8.21 Security of network services

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-08 |
| **Risks treated** | None directly |
| **Evidence** | evidence/annex-a/8.21/ |

Security requirements agreed with cloud and connectivity suppliers and verified against their assurance reports rather than taken on trust.

#### A.8.22 Segregation of networks

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-06, R-14 |
| **Evidence** | docs/architecture/zones.md |

The three zones are the segregation. Separate cloud accounts under service control policies, with no network route from corporate into delivery other than through the jump hosts.

#### A.8.23 Web filtering

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | IT Lead |
| **Governing document** | P-02 |
| **Risks treated** | R-04, R-20 |
| **Evidence** | evidence/annex-a/8.23/ |

DNS filtering on endpoints and registry allowlisting on the build zone egress proxy, the latter being the stricter because that zone holds client source.

#### A.8.24 Use of cryptography

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-05 |
| **Risks treated** | R-01, R-06, R-12, R-18 |
| **Evidence** | docs/policies/P-05.md |

Documented key hierarchy with per-client keys for delivery stores, hardware-backed release signing keys, managed rotation, and no key material in source or configuration.

#### A.8.25 Secure development life cycle

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-05, R-16 |
| **Evidence** | audit/nonconformities/OFI-01.md |

Threat modelling at design, security gates in the pipeline and signed artifacts. Coverage is complete for client-facing applications but not for the internal build zone tooling itself. Raised as OFI-01.

#### A.8.26 Application security requirements

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06, P-07 |
| **Risks treated** | R-05 |
| **Evidence** | evidence/annex-a/8.26/ |

Security requirements defined per engagement and written into the statement of work, so they are contractual obligations to the client rather than internal aspirations.

#### A.8.27 Secure system architecture and engineering principles

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | None directly |
| **Evidence** | docs/architecture/zones.md |

The three-zone model, documented with architecture decision records that record the options rejected and why, not only what was chosen.

#### A.8.28 Secure coding

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-16 |
| **Evidence** | audit/nonconformities/NC-06.md |

Static analysis and secret scanning run on every commit. The Statement of Applicability claimed this as implemented before a coding standard existed and before training records were held. Raised as NC-06.

#### A.8.29 Security testing in development and acceptance

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Security Operations |
| **Governing document** | P-06 |
| **Risks treated** | R-05, R-16 |
| **Evidence** | docs/procedures/PR-05.md |

Static analysis, dependency scanning and dynamic testing against staging, with the results attached to the release handover so the client receives the evidence rather than an assurance.

#### A.8.30 Outsourced development

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | temporary |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-08, P-06 |
| **Risks treated** | R-11, R-16 |
| **Evidence** | evidence/annex-a/8.30/ |

Interim: associates who write code work under the same pipeline, review and signing controls as employees, but their vetting is handled case by case by delivery leads rather than through a standing process. Formal process due Q2 2027.

#### A.8.31 Separation of development, test and production environments

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-02, R-05 |
| **Evidence** | docs/architecture/zones.md |

Separate accounts per environment, client production never reachable from the build zone, and Gate A the only route by which a build becomes a client release.

#### A.8.32 Change management

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-06 |
| **Risks treated** | R-05 |
| **Evidence** | docs/procedures/PR-05.md |

All changes through the pipeline with review, approval and rollback. Client-facing changes additionally enter the client's own change control at handover, with both records retained.

#### A.8.33 Test information

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | partial |
| **Owner** | Head of Software Engineering |
| **Governing document** | P-07 |
| **Risks treated** | R-02 |
| **Evidence** | audit/nonconformities/NC-04.md |

Masked or synthetic data is the rule and Gate B enforces it. An unmasked extract was nonetheless found in a build environment during the June audit, so the control is not claimed as fully effective. Raised as NC-04.

#### A.8.34 Protection of information systems during audit testing

| | |
|---|---|
| **Applicable** | Yes |
| **Status** | impl |
| **Owner** | Internal Audit |
| **Governing document** | P-01 |
| **Risks treated** | None directly |
| **Evidence** | audit/internal/audit-plan.md |

Audit activity scoped and scheduled with the system owner, read-only where possible, and any testing against a client system agreed with that client in advance.

## 6. Machine-readable version

`registers/statement-of-applicability.csv`
