# AAI-RSK-03 Risk Register

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-RSK-03 Risk Register |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-02-15 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clauses 6.1.2, 8.2 |
| **Related documents** | AAI-RSK-01 Methodology; AAI-RSK-04 Treatment plan |

## 1. Method

Likelihood and impact are each scored 1 to 5 against defined criteria. Inherent score assumes no controls. Residual score reflects controls assessed as effective by internal audit, not controls merely documented. Every risk names the asset groups it bears on. Reviewed quarterly and on any significant change.

**Appetite.** The board accepts residual risk scored 9 or below. Anything above 9 requires either further treatment or a dated, named risk acceptance recorded at the management review.

## 2. Summary

| | |
|---|---|
| Risks | 25 |
| Above appetite | 3 |
| Treated by Modify | 21 |
| Treated by Share | 1 |
| Treated by Retain | 2 |
| Treated by Avoid | 1 |

### Above appetite

| Risk | Residual | Owner | Action | Due | Status |
|---|---|---|---|---|---|
| R-03 Client access outlives the engagement that justified it | 12 High | Head of Consulting Delivery | Entitlements derive from the engagement register and expire on the statement of work end date without anyone acting. Monthly reconciliation reports every entitlement with no live engagement behind it. | 2027-04-30 | overdue |
| R-01 Client privileged credentials misused or disclosed | 10 High | Head of Managed Services | Vault checkout is the only route that works: client systems reject credentials presented from anywhere but a jump host, so the supported path is also the only functioning one. | 2027-02-28 | on-track |
| R-02 Client production data copied into a build environment | 10 High | Head of Software Engineering | Build zone storage refuses unmasked data: Gate B records the masking state and an expiry, and environments mount nothing without that record. | 2027-03-31 | on-track |

## 3. The register

### R-01 Client privileged credentials misused or disclosed

A credential held on a client's behalf is used outside the engagement that authorised it, or leaves the vault.

| | |
|---|---|
| **Category** | Access |
| **Owner** | Head of Managed Services |
| **Departments** | Managed Services, IT |
| **Assets** | A-01 |
| **Threat** | Not malice in most cases. A consultant under pressure keeps a working credential in a password manager because checking out through the vault each time is slower. |
| **Inherent** | 4 x 5 = **20** Critical |
| **Controls** | Gate C · A.8.2 · A.5.17 · A.8.24 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 5 = **10** High, above appetite |
| **Action** | Vault checkout is the only route that works: client systems reject credentials presented from anywhere but a jump host, so the supported path is also the only functioning one. |
| **Due** | 2027-02-28 |
| **Status** | on-track |
| **Last reviewed** | 2027-01-31 |

Impact stays at 5 after treatment. Reducing how often it happens does not reduce what it costs when it does.

### R-02 Client production data copied into a build environment

Live client records are used as test data, landing in environments that carry none of production's controls.

| | |
|---|---|
| **Category** | Data protection |
| **Owner** | Head of Software Engineering |
| **Departments** | Software Engineering, Consulting Delivery |
| **Assets** | A-02, A-07 |
| **Threat** | A developer needs realistic data, the client has a database, and copying it is five minutes of work with nobody to say no. |
| **Inherent** | 4 x 5 = **20** Critical |
| **Controls** | Gate B · A.8.33 · A.8.11 · A.5.34 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 5 = **10** High, above appetite |
| **Action** | Build zone storage refuses unmasked data: Gate B records the masking state and an expiry, and environments mount nothing without that record. |
| **Due** | 2027-03-31 |
| **Status** | on-track |
| **Audit findings** | NC-04 |
| **Last reviewed** | 2027-01-31 |

The risk the whole architecture exists to treat. Raised once already as NC-04, which is why it is not recorded as fully treated.

### R-03 Client access outlives the engagement that justified it

Accounts and entitlements created for a project stay live after it ends, at the client and at Afraid AI.

| | |
|---|---|
| **Category** | Access |
| **Owner** | Head of Consulting Delivery |
| **Departments** | Consulting Delivery, Managed Services, IT |
| **Assets** | A-01, A-04 |
| **Threat** | Nobody owns the closing step. The project ends, the team moves on, and the access has no expiry attached to it. |
| **Inherent** | 5 x 4 = **20** Critical |
| **Controls** | A.5.18 · A.5.15 · Engagement register |
| **Treatment** | Modify (mitigate) |
| **Residual** | 3 x 4 = **12** High, above appetite |
| **Action** | Entitlements derive from the engagement register and expire on the statement of work end date without anyone acting. Monthly reconciliation reports every entitlement with no live engagement behind it. |
| **Due** | 2027-04-30 |
| **Status** | overdue |
| **Audit findings** | NC-01 |
| **Last reviewed** | 2027-01-31 |

Residual 12, above appetite. NC-01 is open, so the register records what internal audit found rather than what the design intends. The single most common serious finding in a consultancy audit.

### R-04 Client source code exfiltrated

A client's application code leaves the build zone through a developer, a dependency or a misconfigured repository.

| | |
|---|---|
| **Category** | Data protection |
| **Owner** | Head of Software Engineering |
| **Departments** | Software Engineering |
| **Assets** | A-03 |
| **Threat** | A departing engineer with broad repository access, or a compromised package reaching outward from a build. |
| **Inherent** | 3 x 4 = **12** High |
| **Controls** | A.8.4 · Egress proxy · A.8.20 · A.8.23 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 4 = **4** Low |
| **Action** | Repository access granted per engagement, single inspected egress path with allowlisted registries, and full logging of what left. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

Client intellectual property rather than personal data, so the consequence is commercial and contractual rather than regulatory.

### R-05 Unreviewed or unsigned release reaches client production

Code that has not been reviewed, tested or signed is delivered into a client's live environment.

| | |
|---|---|
| **Category** | Change |
| **Owner** | Head of Software Engineering |
| **Departments** | Software Engineering, Managed Services |
| **Assets** | A-06 |
| **Threat** | An urgent fix during an incident, when the pressure to skip the gate is highest and the justification sounds best. |
| **Inherent** | 4 x 4 = **16** Critical |
| **Controls** | Gate A · A.8.32 · A.8.29 · A.8.25 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 4 = **8** Medium |
| **Action** | Releases are deliverable only as signed artifacts through the handover route, with an emergency path that still requires a second approver and produces the same record retrospectively. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-03-31 |

The emergency path matters. A gate with no break-glass route gets bypassed entirely the first time it is genuinely urgent.

### R-06 Cross-client exposure in the delivery zone

One client's material becomes reachable from another client's engagement workspace.

| | |
|---|---|
| **Category** | Data protection |
| **Owner** | Head of Consulting Delivery |
| **Departments** | Consulting Delivery, IT |
| **Assets** | A-02 |
| **Threat** | A shared service, a misapplied permission, or a consultant staffed on two engagements whose access was never separated. |
| **Inherent** | 3 x 5 = **15** Critical |
| **Controls** | A.8.3 · A.8.24 · A.8.22 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 5 = **5** Medium |
| **Action** | Per-client encryption keys and per-engagement workspaces, with an automated test that a consultant staffed on two engagements cannot reach one from the other. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

For a consultancy this is the extinction-level case: it breaches several clients at once and every one of them hears about all the others.

### R-07 Consultant laptop compromised on a client site or public network

A device is compromised while working outside any network Afraid AI controls.

| | |
|---|---|
| **Category** | Endpoint |
| **Owner** | IT Lead |
| **Departments** | Consulting Delivery, IT |
| **Assets** | A-09 |
| **Threat** | Staff work permanently from client offices, homes and airports. There is no office perimeter to rely on and there never was. |
| **Inherent** | 3 x 4 = **12** High |
| **Controls** | A.8.1 · A.8.7 · A.6.7 · ZTNA |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 3 = **6** Medium |
| **Action** | Managed devices with disk encryption and endpoint detection, per-application access rather than network access, and no client credentials held on the device. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

Impact falls from 4 to 3 because the zone separation means a compromised laptop is a corporate problem, not a client one.

### R-08 Privileged internal account compromised by phishing

An administrator credential is captured and used against identity, device management or cloud administration.

| | |
|---|---|
| **Category** | Access |
| **Owner** | IT Lead |
| **Departments** | IT, Security |
| **Assets** | A-08 |
| **Threat** | Phishable second factors on exactly the accounts that matter most. |
| **Inherent** | 3 x 5 = **15** Critical |
| **Controls** | A.5.17 · A.8.5 · A.8.2 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 5 = **5** Medium |
| **Action** | Passkeys or FIDO2 mandatory for IT, Security, Engineering leads, Finance and the executive team, with no standing administrative rights. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

Everything downstream of identity depends on this holding, which is why it is treated to the lowest practical likelihood rather than an acceptable one.

### R-09 Business email compromise causes a fraudulent payment

A spoofed or compromised sender persuades Finance to redirect a payment or change supplier bank details.

| | |
|---|---|
| **Category** | Finance |
| **Owner** | CFO |
| **Departments** | Finance, IT |
| **Assets** | A-10, A-12 |
| **Threat** | The highest-frequency real loss event at this size. Consultancies are a good target because invoice traffic with clients is constant and expected. |
| **Inherent** | 4 x 4 = **16** Critical |
| **Controls** | A.5.14 · A.6.3 · A.5.3 · A.8.12 |
| **Treatment** | Share (transfer) |
| **Residual** | 2 x 4 = **8** Medium |
| **Action** | Out-of-band verbal verification mandatory for any bank detail change, DMARC at enforcement, external sender marking, and segregation of duties between creating a payee and releasing a payment. Residual financial loss is transferred under the crime section of the cyber policy with a 25,000 euro excess retained. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

The callback procedure is what actually works here. The insurance covers what the procedure misses, and the retained excess is stated rather than implied.

### R-10 Leaver retains access at Afraid AI or at a client

Someone leaves and their access is not revoked everywhere, including the client environments they worked in.

| | |
|---|---|
| **Category** | Access |
| **Owner** | IT Lead |
| **Departments** | IT, People, Managed Services |
| **Assets** | A-01, A-08, A-13 |
| **Threat** | Revocation at Afraid AI is automated. Revocation at a client depends on the client acting on a notification, which nobody tracks to completion. |
| **Inherent** | 4 x 5 = **20** Critical |
| **Controls** | A.5.18 · A.6.5 · A.5.16 · Engagement register |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 4 = **8** Medium |
| **Action** | Leaver process raises a tracked client notification per live engagement and stays open until the client confirms revocation in writing. |
| **Due** | 2027-03-31 |
| **Status** | on-track |
| **Audit findings** | NC-01 |
| **Last reviewed** | 2027-03-31 |

The hard half is the client side, which is outside Afraid AI's control. The treatment is therefore tracking to confirmation rather than assuming.

### R-11 Subcontractor processes client data without a DPA

An associate or subcontractor on an engagement handles client data outside a data processing agreement or without client consent to their involvement.

| | |
|---|---|
| **Category** | Supply chain |
| **Owner** | Legal and DPO |
| **Departments** | Legal and Compliance, Consulting Delivery |
| **Assets** | A-02 |
| **Threat** | Associates are onboarded by delivery leads under time pressure to staff a project, not by procurement. |
| **Inherent** | 3 x 4 = **12** High |
| **Controls** | A.5.19 · A.5.20 · A.5.21 · A.6.6 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 4 = **4** Low |
| **Action** | No associate receives an engagement record without an executed DPA and NDA, and client contracts require named disclosure of subcontractors before they start. |
| **Due** | Complete |
| **Status** | complete |
| **Audit findings** | NC-03 |
| **Last reviewed** | 2027-06-30 |

Closed through NC-03. The control that stops recurrence is that the engagement register will not accept an associate without the paperwork attached.

### R-12 Release signing key compromised

The key used to sign client releases is stolen or misused, letting an attacker produce artifacts a client would accept as genuine.

| | |
|---|---|
| **Category** | Supply chain |
| **Owner** | Head of Software Engineering |
| **Departments** | Software Engineering, Security |
| **Assets** | A-06 |
| **Threat** | Low likelihood, severe consequence. The realistic path is a compromised pipeline runner rather than the key store itself. |
| **Inherent** | 2 x 5 = **10** High |
| **Controls** | A.8.24 · A.8.2 · A.5.21 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 5 = **5** Medium |
| **Action** | Hardware-backed key store, signing only from ephemeral pipeline identities, annual rotation, and a published revocation procedure clients can act on. |
| **Due** | 2027-04-30 |
| **Status** | on-track |
| **Last reviewed** | 2027-04-30 |

The revocation procedure is the part usually missing. A compromised key with no way to tell clients is a much worse day.

### R-13 Privileged session evidence missing when it is needed

A client asks what a consultant did during an incident and the recording is absent, incomplete or already expired.

| | |
|---|---|
| **Category** | Monitoring |
| **Owner** | Security Operations |
| **Departments** | Security, Managed Services |
| **Assets** | A-05 |
| **Threat** | Retention set once at rollout and never checked against what the client contracts actually require. |
| **Inherent** | 3 x 4 = **12** High |
| **Controls** | A.8.15 · A.8.16 · A.5.28 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 3 = **6** Medium |
| **Action** | Retention set from the contractual requirement per client, with an automated monthly check comparing configured retention against the engagement terms. |
| **Due** | 2027-01-31 |
| **Status** | on-track |
| **Audit findings** | NC-05 |
| **Last reviewed** | 2027-01-31 |

Raised as NC-05. The failure mode is quiet: nothing looks wrong until the day somebody needs the recording.

### R-14 Ransomware on the corporate estate

Malware encrypts corporate systems and backups, stopping the business from delivering.

| | |
|---|---|
| **Category** | Resilience |
| **Owner** | IT Lead |
| **Departments** | IT, Security |
| **Assets** | A-09, A-10 |
| **Threat** | Phishing or a compromised endpoint, then lateral movement. |
| **Inherent** | 3 x 4 = **12** High |
| **Controls** | A.8.7 · A.8.13 · A.8.22 · A.5.29 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 3 = **6** Medium |
| **Action** | Immutable backups on a separate credential path with quarterly restore testing, endpoint detection everywhere, and no network route from the corporate zone into delivery. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

Impact drops because zone separation means a corporate ransomware event does not reach client environments. Billing stops; clients are not breached.

### R-15 Client data retained beyond the contractual period

Material is held after an engagement closes, past what the statement of work permits.

| | |
|---|---|
| **Category** | Compliance |
| **Owner** | Head of Consulting Delivery |
| **Departments** | Consulting Delivery, Legal and Compliance |
| **Assets** | A-02 |
| **Threat** | Closing an engagement is administrative work nobody is measured on, and deletion is the last step of it. |
| **Inherent** | 4 x 3 = **12** High |
| **Controls** | A.8.10 · A.5.33 · A.5.34 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 3 = **6** Medium |
| **Action** | Deletion scheduled from the engagement end date automatically, with a certificate of destruction issued to the client as a closing deliverable rather than an internal task. |
| **Due** | 2027-03-31 |
| **Status** | on-track |
| **Last reviewed** | 2027-03-31 |

Making the certificate a client deliverable is what gets it done. An internal checklist item at project close reliably does not.

### R-16 Compromised dependency reaches a client application

A third-party package with a vulnerability or a backdoor is built into software delivered to a client.

| | |
|---|---|
| **Category** | Supply chain |
| **Owner** | Head of Software Engineering |
| **Departments** | Software Engineering |
| **Assets** | A-03, A-06 |
| **Threat** | Modern applications carry hundreds of transitive dependencies, and the client inherits every one of them from Afraid AI. |
| **Inherent** | 4 x 4 = **16** Critical |
| **Controls** | A.5.21 · A.8.28 · A.8.29 · Gate A |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 4 = **8** Medium |
| **Action** | Dependency scanning and a generated bill of materials on every build, pinned versions, and the bill of materials handed to the client so they can act on a future disclosure. |
| **Due** | 2027-04-30 |
| **Status** | on-track |
| **Audit findings** | NC-06, OFI-01 |
| **Last reviewed** | 2027-04-30 |

Giving the client the bill of materials shifts this from a problem you hide to a service you provide. It is also what a bank client increasingly asks for by contract.

### R-17 Key person dependency in a five-person security team

Capability sits with individuals, so an absence removes a control rather than slowing it.

| | |
|---|---|
| **Category** | People |
| **Owner** | CISO |
| **Departments** | Security, People |
| **Assets** | A-14 |
| **Threat** | Five people covering governance, detection, application security and audit for 200 staff and dozens of client engagements. |
| **Inherent** | 4 x 3 = **12** High |
| **Controls** | A.5.2 · A.5.37 · A.6.5 |
| **Treatment** | Retain (accept) |
| **Residual** | 3 x 2 = **6** Medium |
| **Action** | Runbooks for every operation the team performs, managed detection for out-of-hours cover, and named deputies per control area. The remaining residual of 6 is accepted by the board: a five-person function cannot be made fully redundant at this headcount, and the acceptance is re-dated at each annual review. |
| **Due** | 2027-05-31 |
| **Status** | on-track |
| **Last reviewed** | 2027-05-31 |

Likelihood stays at 3. Pretending otherwise would make the register less useful, not more reassuring.

### R-18 Cloud misconfiguration exposes a delivery data store

An infrastructure change leaves client material reachable from outside its intended boundary.

| | |
|---|---|
| **Category** | Technology |
| **Owner** | IT Lead |
| **Departments** | IT, Software Engineering |
| **Assets** | A-02 |
| **Threat** | A manual change in a console bypassing the reviewed pipeline, usually to fix something quickly. |
| **Inherent** | 3 x 5 = **15** Critical |
| **Controls** | A.8.9 · A.5.23 · A.8.20 · A.8.24 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 5 = **5** Medium |
| **Action** | Infrastructure defined as code with policy-as-code gates, continuous posture monitoring for drift, and console write access removed in favour of break-glass. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

Per-client keys mean a boundary failure still does not produce a cross-client exposure, which is the difference between an incident and R-06.

### R-19 Client security review failure costs a contract

A prospect's or an existing client's security assessment cannot be satisfied, delaying or losing work.

| | |
|---|---|
| **Category** | Commercial |
| **Owner** | CISO |
| **Departments** | Sales and Bids, Security |
| **Assets** | A-04, A-11, A-14 |
| **Threat** | Evidence that exists but cannot be produced quickly reads to a buyer exactly like evidence that does not exist. |
| **Inherent** | 4 x 3 = **12** High |
| **Controls** | Clause 6.1.3 · A.5.36 · Evidence index |
| **Treatment** | Retain (accept) |
| **Residual** | 2 x 2 = **4** Low |
| **Action** | Statement of Applicability and evidence index maintained as the answer library, with certification as the structural fix. The residual of 4 is within appetite and accepted rather than treated further, because the next increment of effort buys very little. |
| **Due** | 2027-03-31 |
| **Status** | on-track |
| **Last reviewed** | 2027-03-31 |

For a consultancy this is a revenue risk with a security cause, which is the framing that gets it funded at board level.

### R-20 Staff put client material into unapproved AI tools

Client code, documents or data are pasted into consumer AI services outside any contract, DPA or log.

| | |
|---|---|
| **Category** | Data protection |
| **Owner** | CISO |
| **Departments** | Consulting Delivery, Software Engineering, People |
| **Assets** | A-02, A-03, A-10 |
| **Threat** | People will use these tools either way. The only question is whether they use a route the company can account for. |
| **Inherent** | 4 x 4 = **16** Critical |
| **Controls** | A.5.10 · A.8.12 · A.6.3 · A.5.23 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 3 x 3 = **9** Medium |
| **Action** | An approved enterprise service with contractual terms that forbid training on inputs, data loss prevention on the unapproved ones, and training that explains the distinction rather than banning the category. |
| **Due** | 2027-01-31 |
| **Status** | overdue |
| **Audit findings** | NC-08 |
| **Last reviewed** | 2027-01-31 |

Residual 9, at the edge of appetite. Behavioural risks do not reduce to 1, and several clients now ask about this specific control by name in their security reviews.

### R-21 Logging insufficient to reconstruct an incident

An incident occurs and the records needed to establish what happened are missing, incomplete or not retained.

| | |
|---|---|
| **Category** | Monitoring |
| **Owner** | Security Operations |
| **Departments** | Security, IT |
| **Assets** | A-15 |
| **Threat** | Log sources added as systems are adopted, with nobody checking coverage against the incidents the company would actually have to investigate. |
| **Inherent** | 3 x 4 = **12** High |
| **Controls** | A.8.15 · A.8.16 · A.8.17 · A.5.28 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 3 = **6** Medium |
| **Action** | Coverage mapped against the incident playbooks rather than against the system list, append-only storage nobody can edit, and clock synchronisation from a common source. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

Mapping coverage to playbooks rather than to systems is the part that makes this work. It is also the part that is almost always skipped.

### R-22 Certification not achieved or lost at surveillance

Open majors or unverified corrective actions prevent certification, or cost it at the next surveillance audit.

| | |
|---|---|
| **Category** | Compliance |
| **Owner** | CISO |
| **Departments** | Security, Executive |
| **Assets** | A-14 |
| **Threat** | Corrective actions agreed and then not resourced, which is how most of these fail. |
| **Inherent** | 3 x 4 = **12** High |
| **Controls** | Clause 9.2 · Clause 9.3 · Clause 10.2 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 2 x 3 = **6** Medium |
| **Action** | Nonconformity register reviewed at every quarterly management review, with the verification method fixed when the action is agreed rather than when it is checked. |
| **Due** | 2027-01-31 |
| **Status** | on-track |
| **Audit findings** | NC-01, NC-02, NC-07 |
| **Last reviewed** | 2027-01-31 |

Commercially this is a revenue risk: two bank clients require certification by contract, so losing it closes accounts rather than embarrassing anyone.

### R-23 CRM or PSA account takeover exposes the client base

A compromised sales or operations account exports the client list, pipeline, rates and utilisation.

| | |
|---|---|
| **Category** | Commercial |
| **Owner** | CFO |
| **Departments** | Sales and Bids, IT |
| **Assets** | A-11 |
| **Threat** | SaaS admin consoles are where theft actually happens at this size, and each system was bought by a different department. |
| **Inherent** | 3 x 3 = **9** Medium |
| **Controls** | A.5.23 · A.8.2 · A.8.5 · A.5.19 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 3 = **3** Low |
| **Action** | Single sign-on enforced with no local accounts, admin roles inventoried and recertified quarterly, and export activity alerted on. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

Commercially sensitive rather than regulated, which is exactly why it tends to be under-protected relative to what it is worth to a competitor.

### R-24 Backup restore fails when it is needed

Backups exist but cannot be restored within the agreed objective, or at all.

| | |
|---|---|
| **Category** | Resilience |
| **Owner** | IT Lead |
| **Departments** | IT, Software Engineering |
| **Assets** | A-09, A-15 |
| **Threat** | Backup jobs reporting success while nobody has ever tested a restore. |
| **Inherent** | 2 x 5 = **10** High |
| **Controls** | A.8.13 · A.5.30 · A.5.29 |
| **Treatment** | Modify (mitigate) |
| **Residual** | 1 x 5 = **5** Medium |
| **Action** | Quarterly restore testing against the agreed recovery objectives, with the test result as the evidence rather than the backup job log. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

An untested backup is a control that exists on paper only. The test is the control.

### R-25 Client material used to train a vendor's models

Client code or documents are processed by a service whose terms permit training on customer inputs, so one client's material improves a product sold to everyone.

| | |
|---|---|
| **Category** | Data protection |
| **Owner** | CEO |
| **Departments** | Legal and Compliance, Software Engineering, Executive |
| **Assets** | A-02 |
| **Threat** | Default terms on developer tooling often permit it, and nobody reads them before a team adopts the tool. |
| **Inherent** | 3 x 5 = **15** Critical |
| **Controls** | A.5.23 · A.5.20 · A.5.34 · Contract terms |
| **Treatment** | Avoid |
| **Residual** | 1 x 5 = **5** Medium |
| **Action** | The board decided not to accept any service whose terms permit training on client inputs. Procurement rejects them at onboarding, the approved enterprise tooling carries contractual terms forbidding it, and client contracts commit Afraid AI to the same position in writing. |
| **Due** | Complete |
| **Status** | complete |
| **Last reviewed** | 2027-06-30 |

The only risk here treated by avoidance. It is in the register because a decision not to do something is a risk decision, and an auditor should be able to see it was taken deliberately rather than never considered.

## 4. Machine-readable version

`registers/risk-register.csv`
