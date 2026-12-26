# Zone Architecture

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation.

| | |
|---|---|
| **Document** | Zone Architecture |
| **Owner** | CISO |
| **Approved by** | CISO |
| **Approved** | 2026-11-18 |
| **Next review** | 2027-11-18 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 8.1, A.8.20, A.8.22 |
| **Related documents** | P-06; PR-03, PR-04, PR-05 |

## Purpose
To describe how Afraid AI separates the environments it operates, and why the separation is drawn where it
is. The interactive version of this document is the architecture view of the case study.

## The problem being solved
A consultancy's architecture has one job above all others: make it structurally difficult for one client's
material to reach another client, or for the company's own build environment to reach a client's production
systems. Afraid AI's consultants hold privileged credentials at banks. If a developer laptop can reach a
client's production estate, then every phishing email sent to Afraid AI is a phishing email sent to that
bank.

## Three zones
| Zone | Population | Holds | Reaches |
|---|---|---|---|
| Build | 34 engineers | Source code, pipelines, masked test data | Nothing in Delivery except through Gate A |
| Delivery | 100 consultants and managed services staff | Client data under engagement, client credentials, session recordings | Client environments, through jump hosts only |
| Corporate | All 200 staff | Email, collaboration, CRM, finance, HR | Nothing in Delivery except through Gate C |

Each zone is a separate cloud account boundary with its own identity trust, not a network segment. A network
segment can be bridged by a misconfiguration; an account boundary requires a deliberate grant.

## Three gates
A gate is a one-way, recorded, approved crossing. The default answer at every gate is no.

**Gate A, release promotion, Build into Delivery.** Signed artifacts only, never source and never a developer
identity. Governed by PR-05. This gate exists so that the path from a developer's keyboard to a client's
production estate passes through code review, scanning, signing and the client's own change approval.

**Gate B, test data promotion, Delivery into Build.** Masked datasets only, verified by an automated job that
fails closed, tagged to an engagement and expiring with it. Governed by PR-04. This gate exists so that
realistic development does not require real client data in the build zone.

**Gate C, privileged access, Corporate into Delivery.** Time boxed credentials issued from the vault against
a live engagement, with phishing-resistant authentication, approval by someone other than the requester, and
full session recording. Governed by PR-03. This gate exists so that a compromised laptop does not become a
compromised client.

## Per-client separation inside Delivery
The Delivery zone is not one space. Each engagement has its own store with its own encryption key, and
entitlements are issued per engagement. Cross-client exposure therefore requires a failure of the key
boundary rather than a failure of application authorisation, which is a much narrower and more testable
thing. This is the control for R-02.

## What is deliberately not here
There is no trusted office network. The Dublin office network is treated exactly like a coffee shop, because
most staff are at client sites and a trusted office network would protect almost nobody while providing a
path for anybody who reached it.

There is no standing administrative access anywhere, internal or client-side. Every privilege is issued, time
boxed and recorded.

There is no route from Build to a client environment. Not a restricted one, not an approved one: the account
boundary provides none, and Gate A promotes artifacts rather than access.

## Residual weaknesses
The honest ones, each tracked: client-side revocation depends on the client acting, which no architecture can
enforce (NC-01, R-03); the Gate B verification job is young and ran after two promotions had already happened
(NC-04); and threat modelling has not yet been applied to the build tooling that enforces Gate A (OFI-01).

## Review
Reviewed annually and on any change to the zone or gate design.
