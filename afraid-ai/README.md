# Afraid AI Ltd, an ISO/IEC 27001:2022 ISMS and internal audit file

A complete information security management system for a fictional 200-person IT consulting services
company in Dublin, built against ISO/IEC 27001:2022 and then audited against it. The point of the project
is to show both sides of the work: the person who implements a control, and the person who tests whether
it is actually operating.

**The interactive version is at [shubhamvir.github.io/afraid-ai](https://shubhamvir.github.io/afraid-ai/).**
Everything it shows is generated from the data files in this folder, so the figures on the page and the
figures in the documents cannot disagree.

> **Afraid AI Ltd does not exist.** Every client, engagement, person, metric, incident and audit finding
> here was invented for this case study. It is not a certified implementation and it is not professional
> advice. The ISO standard itself is not reproduced: Annex A controls appear by number and title only, and
> every requirement is paraphrased.

## The scenario

| | |
|---|---|
| **Company** | Afraid AI Ltd, Dublin, founded 2019, 200 staff |
| **What it sells** | IT consulting and advisory, managed services, and custom software development and support |
| **Clients** | Six live engagements, including managed services for two Irish retail banks |
| **The defining fact** | Its consultants hold privileged credentials inside client production systems, so its security posture is a component of six other organisations' security postures |
| **Obligations** | GDPR as both controller and processor, NIS2 flowed down by contract from the two banks, and client contractual terms on notification, retention and subcontractor disclosure |
| **Where it stands** | ISMS operating since March 2026. A rolling programme of six themed internal audits through 2026 raised nine findings. Seven are open, two are past due. Certification stage 1 is planned for Q2 2027 |

The name is a joke the founders have had to explain ever since. The company does not build artificial
intelligence. It is an IT consultancy that picked a name during a funding round when every name had to
have AI in it, and kept it.

> "I'm sorry, Dave. I'm afraid I can't do that."
> HAL 9000, 2001: A Space Odyssey (1968)

## What is in the kit

| Deliverable | Clause | Document |
|---|---|---|
| Company profile, background rather than a controlled document | | [docs/isms/00-company-profile.md](docs/isms/00-company-profile.md) |
| Context of the organisation: issues, interested parties, ISMS processes | 4.1, 4.2, 4.4 | [AAI-ISMS-01](docs/isms/AAI-ISMS-01-context.md) |
| ISMS scope statement, boundaries, interfaces, exclusions | 4.3 | [AAI-ISMS-02](docs/isms/AAI-ISMS-02-scope.md) |
| Risk assessment and treatment methodology, 5 by 5, appetite, acceptance | 6.1.2, 6.1.3, 8.2 | [AAI-RSK-01](docs/isms/AAI-RSK-01-methodology.md) |
| Information asset inventory, 15 groups | A.5.9 | [AAI-RSK-02](docs/registers/AAI-RSK-02-asset-inventory.md) · [CSV](docs/registers/asset-inventory.csv) |
| Risk register, 25 risks, inherent and residual | 6.1.2, 8.2 | [AAI-RSK-03](docs/registers/AAI-RSK-03-risk-register.md) · [CSV](docs/registers/risk-register.csv) |
| Risk treatment plan and risk acceptance | 6.1.3, 8.3 | [AAI-RSK-04](docs/registers/AAI-RSK-04-treatment-plan.md) |
| Statement of Applicability, all 93 Annex A controls | 6.1.3 d) | [AAI-SOA-01](docs/registers/AAI-SOA-01-statement-of-applicability.md) · [CSV](docs/registers/statement-of-applicability.csv) |
| Fourteen policies | 5.2 and Annex A | [docs/policies/](docs/policies/) |
| Ten procedures | Annex A | [docs/procedures/](docs/procedures/) |
| Security RACI, legal register, record of processing, SoA exclusions, objectives and metrics | 5.3, 4.2, 6.2, 9.1 | [docs/governance/](docs/governance/) |
| Zone architecture | 8.1 | [docs/architecture/zones.md](docs/architecture/zones.md) |
| Internal audit programme and the plan for each audit | 9.2.1 | [AAI-AUD-01](docs/audit/AAI-AUD-01-programme.md) |
| Completed audit checklist, 78 requirements tested | 9.2 | [AAI-AUD-02](docs/audit/AAI-AUD-02-checklist.md) · [CSV](docs/registers/audit-checklist.csv) |
| Internal audit report | 9.2.2 | [AAI-AUD-03](docs/audit/AAI-AUD-03-report.md) |
| Nonconformity and corrective action log, with a file per finding | 10.2 | [AAI-AUD-04](docs/audit/AAI-AUD-04-nonconformity-log.md) · [CSV](docs/registers/nonconformity-log.csv) |
| Access review evidence pack, Q4 2026, re-performable | 9.1, A.5.18 | [docs/audit/evidence/](docs/audit/evidence/access-review-2026-Q4.md) |
| Document register, generated from the documents | 7.5 | [docs/document-register.md](docs/document-register.md) · [CSV](docs/document-register.csv) |

## The architecture, in one paragraph

Three zones as separate cloud account boundaries with separate identity trust: **Build** (34 engineers,
client code, no client production data), **Delivery** (100 staff, client credentials and client data under
contract), and **Corporate** (all 200 staff, no client data, no production credentials). Movement between
them is not prevented, because delivery needs it. It is forced through three gates, and each gate is four
things at once, a control, an approval, a log source and a detection use case:

- **Gate A, release promotion**, build into delivery. Signed artifacts only, never source and never a
  developer identity.
- **Gate B, test data promotion**, delivery into build. Masked datasets only, verified by a job that fails
  closed, expiring with the engagement.
- **Gate C, privileged access**, corporate into delivery. Time boxed credentials from the vault against a
  live engagement, approved by someone other than the requester, recorded in full.

There is no route from Build to a client environment. Not a restricted one: the account boundary provides
none, and Gate A promotes artifacts rather than access.

## How the pieces fit together

Each asset names the risks it carries. Each risk names the assets it affects, the controls that treat it,
and any audit finding against it. Each Statement of Applicability row names the risks that control treats
and the document that governs it. Each audit finding cites a clause or control, the population it was drawn
from and the sample actually examined, and carries a root cause, a correction, a corrective action and a
verification standard. Each completed checklist line names the method behind its result.

The Statement of Applicability is the authoritative risk to control mapping. The risk register's control
column is a readable summary of the principal controls, so it may name fewer controls than the Statement of
Applicability links, but it may not name more: every control a risk names must acknowledge that risk.

## Honesty about status

The Statement of Applicability uses five statuses rather than two, because rounding everything up to
Implemented is how a Statement of Applicability becomes useless:

| Status | Count | Meaning |
|---|---|---|
| Implemented | 71 | Operating, with evidence |
| Partial | 10 | Operating but not across its full scope, with a named gap, an owner and a date |
| Temporary | 5 | Working now by an arrangement known not to be durable, with an expiry |
| Inherited | 6 | Operated by the building or a cloud provider; Afraid AI holds and reviews the assurance |
| Not applicable | 1 | A.7.6, no secure areas exist. Tested by site visit at IA-06 rather than accepted |

Audit IA-03 found two controls recorded as Implemented that the evidence did not support, raised as NC-06.
Both moved to Partial and the Statement of Applicability was reissued at v1.2. That correction is why the
exclusions document exists in its current form.

## The findings

Nine from the 2026 programme: two major, six minor, one opportunity for improvement. Seven still open, two
past due.

| Ref | Grade | Clause or control | Finding | Status |
|---|---|---|---|---|
| [NC-01](docs/audit/findings/NC-01.md) | Major | A.5.18, A.6.5 | Client-side access revocation requested but never confirmed. Two accounts still active 94 and 147 days after the engagement ended | Open, past due |
| [NC-02](docs/audit/findings/NC-02.md) | Major | Clause 9.3 | No management review had been held | Closed |
| [NC-03](docs/audit/findings/NC-03.md) | Minor | A.5.19, A.5.21, A.6.6 | Associates engaged against framework agreements bypassed supplier assessment; three held client data access with no DPA | Closed |
| [NC-04](docs/audit/findings/NC-04.md) | Minor | A.8.33, A.8.11 | Unmasked client data in the build zone from an engagement closed in March | Open |
| [NC-05](docs/audit/findings/NC-05.md) | Minor | A.8.15 | Session recording retention configured below two client contracts; 41 recordings already deleted | Open |
| [NC-06](docs/audit/findings/NC-06.md) | Minor | Clause 6.1.3, A.8.28 | Two Statement of Applicability statuses overstated; secure coding not applied to internal automation | Open |
| [NC-07](docs/audit/findings/NC-07.md) | Minor | A.5.7 | Threat intelligence collected weekly but never reaching a risk review | Open |
| [NC-08](docs/audit/findings/NC-08.md) | Minor | A.6.3 | Associates absent from the training matrix while holding client access | Open |
| [OFI-01](docs/audit/findings/OFI-01.md) | Improvement | A.8.25 | Threat modelling does not cover the build tooling that enforces Gate A | Open |

A pattern runs through them: where a control failed, the cause was usually that associates and
subcontractors sit outside processes driven from the HR system. NC-03 and NC-08 are both instances, and the
audit report recommends fixing the common cause rather than the three symptoms.

## Checks that run on every change

A kit this size cannot be kept consistent by reading it. `tools/validate.py` uses only the Python standard
library and runs 2,692 checks:

- the Statement of Applicability holds exactly the 93 Annex A controls, each once, 37 organisational, 8
  people, 14 physical and 34 technological, every one with an implementation statement, an owner from the
  RACI and an evidence reference;
- every control not recorded as Implemented has its justification written down, which is what clause
  6.1.3 d) asks for;
- every risk score equals likelihood times impact, every rating matches the published bands, residual never
  exceeds inherent, and nothing above appetite is marked accepted;
- every asset, risk, control, finding, department and document referenced anywhere exists, and asset to
  risk links resolve in both directions;
- every finding has a population, a sample, evidence, a root cause, a correction, a corrective action and a
  verification standard, and a root cause that reads "human error" is rejected as a symptom;
- every graded checklist line names a real finding that covers that exact requirement, every finding
  appears on at least one line, and every published headline figure matches the data;
- every document carries an owner, an approval date and a review date, and the document register matches
  what is actually on disk in both directions.

```
python3 tools/validate.py      # the cross-reference and consistency checks
python3 tools/build_docs.py    # regenerate the registers, the audit file and the document register
python3 tests/test_validate.py # inject 21 known defects and confirm each one is caught
```

[`.github/workflows/validate-isms.yml`](../.github/workflows/validate-isms.yml) runs all three on every push
and pull request, and additionally fails the build if the committed documents are not byte-identical to what
the data produces, so a register cannot be hand-edited into disagreeing with the site.

The tests matter as much as the validator. A validator that always passes is worse than none, because it
produces false confidence, so `tests/test_validate.py` introduces each defect in turn into a copy of the kit
and asserts that the build fails with the expected message.

## Repository layout

```
afraid-ai/
├── index.html                  the interactive case study
├── architecture-data.js        3 zones, 3 gates, 15 components
├── asset-data.js               15 asset groups
├── risk-data.js                25 risks, 10 departments, the method and appetite
├── controls-data.js            93 Annex A controls, 14 policies, 4 themes
├── audit-data.js               9 findings, the 6-audit programme, the clause 10.2 lifecycle
├── checklist-data.js           78 completed checklist lines
└── docs/
    ├── document-register.md    clause 7.5, generated
    ├── isms/                   clauses 4 to 10 and the risk methodology
    ├── registers/              asset inventory, risk register, treatment plan, SoA, and CSVs
    ├── policies/               P-01 to P-14
    ├── procedures/             PR-01 to PR-10
    ├── governance/             RACI, legal register, ROPA, SoA exclusions, metrics
    ├── architecture/           the zone and gate design
    └── audit/                  programme, checklist, report, NC log, findings, evidence pack
tools/
├── export_data.js              dumps the data files to JSON for the Python tooling
├── build_docs.py               generates the registers and the audit file from the data
└── validate.py                 the consistency checks
tests/
└── test_validate.py            proves the validator catches what it claims to
```

## What this project is meant to demonstrate

Interpreting clauses 4 to 10 and the restructured Annex A. Building a risk method whose results another
person can reproduce, which is why seven of eight risks re-scored to the same value under independent
re-performance. Writing a Statement of Applicability that is honest about what is only partly working.
Writing policies and procedures that someone could actually follow, tied to real contractual obligations
rather than to a template. Planning and running internal audits under ISO 19011, including choosing sampling
frames, recording the limitations of a test, and writing findings as requirement, evidence and gap. Root
cause analysis that reaches the cause rather than stopping at the correction. And designing an architecture
where the worst outcomes are structurally difficult rather than procedurally discouraged.

## Limitations

The evidence is simulated. Screenshots, tickets and system exports are described rather than attached, and
the access review evidence pack describes extracts and hashes that do not exist as files. A real ISMS would
hold far more operational records than this.

Regulatory references were correct to the best of my knowledge in December 2026. Check the current text
before relying on any of it.

Clause references use ISO/IEC 27001:2022 numbering and Annex A controls are written A.x.y.

Written by Shubham Virkar, Dublin, as portfolio work.

## Licence

The Afraid AI case study is released under the [MIT Licence](LICENSE). Reuse and adapt the documents,
the registers and the tooling, including as templates for your own ISMS work, provided the copyright and
licence notice are kept.

The licence covers this folder only, meaning the case study material in `afraid-ai/` together with the
`tools/` and `tests/` directories that build and check it. The rest of this repository, which is a personal
portfolio site, is not covered.

ISO/IEC 27001 is copyrighted by ISO and IEC and is not reproduced here. Annex A controls appear by number
and title only and every requirement is paraphrased, so buy the standard to read the actual requirement and
control text.
