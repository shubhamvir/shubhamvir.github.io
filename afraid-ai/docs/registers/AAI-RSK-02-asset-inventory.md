# AAI-RSK-02 Information Asset Inventory

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-RSK-02 Information Asset Inventory |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-02-15 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 6.1.2, A.5.9, A.5.12 |
| **Related documents** | AAI-RSK-03 Risk register; P-04 Asset Management and Classification |

## 1. Basis

Asset groups, not individual items. ISO 27001 asks for an inventory of information and associated assets, and the useful level is the one at which an owner, a classification and a risk can actually be assigned. A register of 210 laptop serial numbers answers no question that A-09 does not answer better.

Reviewed quarterly by each asset owner and on any significant change, with the engagement register reconciled against live access monthly.

## 2. Classification scheme

Four classification levels. Restricted: compromise would directly harm a client or the company's ability to operate. Client confidential: client material held under contract. Confidential: internal commercial or personal data. Internal: everything else that is not public.

### Assets by classification

| Level | Assets |
|---|---|
| Restricted | 5 |
| Client confidential | 2 |
| Confidential | 5 |
| Internal | 3 |
| **Total** | **15** |

## 3. The inventory

### A-01 Client privileged credentials

| | |
|---|---|
| **Type** | Information |
| **Zone** | Delivery |
| **Classification** | Restricted |
| **Owner** | Head of Managed Services |
| **Custodian** | IT |
| **Location** | Credential vault, delivery zone |
| **Retention** | Destroyed at engagement close, within 5 working days |
| **Risks** | R-01, R-03, R-10 |
| **Key controls** | A.5.17 · A.8.2 · A.8.5 · A.8.24 |

The most sensitive asset the company holds, and the one most consultancies never inventory because the credentials belong to someone else. Every item is checked out against a live engagement and expires with it.

### A-02 Client data held under engagement

| | |
|---|---|
| **Type** | Information |
| **Zone** | Delivery |
| **Classification** | Client confidential |
| **Owner** | Head of Consulting Delivery |
| **Custodian** | Engagement lead |
| **Location** | Per-client stores, delivery zone |
| **Retention** | Per the statement of work, default 30 days after close then certified destruction |
| **Risks** | R-02, R-06, R-11, R-15, R-18, R-20, R-25 |
| **Key controls** | A.5.33 · A.5.34 · A.8.3 · A.8.10 · A.8.24 |

Carries the most risk entries of any asset. Retention is contractual rather than chosen, which means the register has to track it per engagement rather than as one company-wide rule.

### A-03 Client application source code

| | |
|---|---|
| **Type** | Information |
| **Zone** | Build |
| **Classification** | Client confidential |
| **Owner** | Head of Software Engineering |
| **Custodian** | Engineering leads |
| **Location** | Source repositories, build zone |
| **Retention** | Held for the support term, then transferred to the client and deleted |
| **Risks** | R-04, R-16, R-20 |
| **Key controls** | A.8.4 · A.5.32 · A.8.31 |

Client intellectual property. Separated per client so the answer to who at Afraid AI can read a given codebase is a list rather than a shrug.

### A-04 Engagement register and statements of work

| | |
|---|---|
| **Type** | Information |
| **Zone** | Delivery |
| **Classification** | Confidential |
| **Owner** | Head of Consulting Delivery |
| **Custodian** | Delivery operations |
| **Location** | PSA system |
| **Retention** | 7 years after close, for contractual and tax purposes |
| **Risks** | R-03, R-19 |
| **Key controls** | A.5.15 · A.5.18 · A.5.20 · A.5.31 |

Not obviously a security asset, but every access decision in the delivery zone derives from it. If the register is wrong, access control is wrong by construction.

### A-05 Privileged session recordings

| | |
|---|---|
| **Type** | Information |
| **Zone** | Delivery |
| **Classification** | Restricted |
| **Owner** | Security Operations |
| **Custodian** | Security Operations |
| **Location** | Write-once store, logging account |
| **Retention** | 12 months, or the contractual period where a client requires longer |
| **Risks** | R-13 |
| **Key controls** | A.8.15 · A.8.16 · A.5.28 · A.5.33 |

Also personal data about staff, so it is access-restricted to Security and disclosed to clients only under the engagement terms. Two interests meet here and the policy has to name both.

### A-06 Build artifacts and signing keys

| | |
|---|---|
| **Type** | Information |
| **Zone** | Build |
| **Classification** | Restricted |
| **Owner** | Head of Software Engineering |
| **Custodian** | Platform engineering |
| **Location** | Artifact registry, hardware-backed key store |
| **Retention** | Artifacts for the support term, keys rotated annually |
| **Risks** | R-05, R-12, R-16 |
| **Key controls** | A.8.24 · A.8.32 · A.5.21 |

The signing key is what makes Gate A mean anything. Its compromise would let an attacker produce releases a client would accept as genuine.

### A-07 Masked test datasets

| | |
|---|---|
| **Type** | Information |
| **Zone** | Build |
| **Classification** | Internal |
| **Owner** | Head of Software Engineering |
| **Custodian** | Engineering leads |
| **Location** | Build zone data stores |
| **Retention** | Expires with the engagement that authorised it |
| **Risks** | R-02 |
| **Key controls** | A.8.11 · A.8.33 · A.5.34 |

Classified Internal only because masking has been applied and verified. An unmasked set would inherit A-02's classification, which is why Gate B records the masking state rather than assuming it.

### A-08 Identity directory and authentication data

| | |
|---|---|
| **Type** | Information |
| **Zone** | Corporate |
| **Classification** | Restricted |
| **Owner** | IT Lead |
| **Custodian** | IT |
| **Location** | Identity provider |
| **Retention** | Account records 2 years after leaving, authentication logs 12 months |
| **Risks** | R-08, R-10 |
| **Key controls** | A.5.16 · A.5.17 · A.5.18 · A.8.5 |

The control point the whole architecture depends on. Everything else enforces a decision made here.

### A-09 Managed endpoint fleet

| | |
|---|---|
| **Type** | Hardware |
| **Zone** | Corporate |
| **Classification** | Internal |
| **Owner** | IT Lead |
| **Custodian** | IT |
| **Location** | With staff, mostly off premises |
| **Retention** | 4-year refresh, certified wipe or destruction at disposal |
| **Risks** | R-07, R-14, R-24 |
| **Key controls** | A.8.1 · A.8.7 · A.7.9 · A.7.14 |

210 devices for 200 staff. Almost all of them spend their working life on client sites, home networks and public wifi, so the device is the perimeter.

### A-10 Email and collaboration content

| | |
|---|---|
| **Type** | Information |
| **Zone** | Corporate |
| **Classification** | Confidential |
| **Owner** | IT Lead |
| **Custodian** | IT |
| **Location** | Microsoft 365 |
| **Retention** | 7 years, with legal hold where applicable |
| **Risks** | R-09, R-14, R-20 |
| **Key controls** | A.5.14 · A.8.12 · A.6.3 |

Holds client material in practice however often policy says it should not, which is why data loss prevention sits on outbound rather than relying on instruction.

### A-11 CRM and professional services automation records

| | |
|---|---|
| **Type** | Information |
| **Zone** | Corporate |
| **Classification** | Confidential |
| **Owner** | CFO |
| **Custodian** | Sales operations |
| **Location** | SaaS, EU region |
| **Retention** | 7 years after relationship end |
| **Risks** | R-19, R-23 |
| **Key controls** | A.5.19 · A.5.23 · A.8.2 |

The commercial shape of every client relationship: pipeline, rates, utilisation and time records. Valuable to a competitor and rarely protected like it.

### A-12 Finance and payroll systems

| | |
|---|---|
| **Type** | Service |
| **Zone** | Corporate |
| **Classification** | Confidential |
| **Owner** | CFO |
| **Custodian** | Finance |
| **Location** | SaaS, EU region |
| **Retention** | 7 years, statutory |
| **Risks** | R-09 |
| **Key controls** | A.5.3 · A.8.2 · A.5.14 |

Segregation of duties matters more here than technology. No one person can both create a payee and release a payment.

### A-13 HR and recruitment records

| | |
|---|---|
| **Type** | Information |
| **Zone** | Corporate |
| **Classification** | Confidential |
| **Owner** | People Lead |
| **Custodian** | People team |
| **Location** | HRIS, EU region |
| **Retention** | 7 years after leaving, candidates 12 months |
| **Risks** | R-10 |
| **Key controls** | A.6.1 · A.6.2 · A.5.34 · A.5.33 |

Drives joiner mover leaver automation, so its accuracy is an access control dependency and not only a people matter.

### A-14 ISMS documentation and audit evidence

| | |
|---|---|
| **Type** | Information |
| **Zone** | Corporate |
| **Classification** | Internal |
| **Owner** | CISO |
| **Custodian** | Security |
| **Location** | Document repository and the case study repository |
| **Retention** | Full certification cycle, minimum 3 years |
| **Risks** | R-17, R-19, R-22 |
| **Key controls** | A.5.1 · A.5.36 · A.5.37 · Clause 7.5 |

The asset that proves every other asset is managed. Its loss would not breach a client, but it would cost the certification the client contracts depend on.

### A-15 Central log store and monitoring data

| | |
|---|---|
| **Type** | Information |
| **Zone** | Corporate |
| **Classification** | Restricted |
| **Owner** | Security Operations |
| **Custodian** | Security Operations |
| **Location** | Append-only logging account |
| **Retention** | 12 months hot, 24 months cold |
| **Risks** | R-21, R-24 |
| **Key controls** | A.8.15 · A.8.16 · A.8.17 · A.5.28 |

Nobody outside Security can write to it, including administrators, because a log an administrator can edit is not evidence.

## 4. Machine-readable version

`registers/asset-inventory.csv`
