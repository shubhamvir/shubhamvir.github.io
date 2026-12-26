# OFI-01 Threat modelling does not extend to internal build tooling

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Reference** | OFI-01 |
| **Grade** | ofi |
| **Clause or control** | A.8.25 Secure development life cycle |
| **Audit** | IA-03 Build zone, secure development and test data |
| **Raised** | 2026-06-20 |
| **Auditor** | Internal Audit |
| **Owner** | Head of Software Engineering |
| **Due** | 2027-03-31 |
| **Status** | open |

## Requirement

A.8.25 Secure development life cycle.

## Sampling

Population: 17 design reviews held in the period.

Sample: All 17 examined for an accompanying threat model.

## Evidence examined

Design review records, threat model repository, P-06.

## Finding

All 12 client-facing application design reviews were accompanied by a threat model. None of the 5 covering internal build tooling were. This is not a nonconformity: P-06 scopes threat modelling to systems processing client data, which the tooling does not. It is raised as an improvement opportunity because that tooling builds and signs everything the clients receive, so its compromise would reach them regardless of what it processes.

## Root cause

Not required. Recorded as an improvement opportunity rather than a nonconformity.

## Correction

None required.

## Corrective action

Proposed: extend threat modelling to any system that produces or signs a client deliverable, whether or not it processes client data. To be considered at the next management review.

## Verification

Not applicable. Progress reviewed at the next management review.
