# AAI-AUD-02 Completed Internal Audit Checklist

> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a portfolio
> artefact and describes no real organisation. Generated from the site data files by `tools/build_docs.py`;
> do not edit by hand.

| | |
|---|---|
| **Document** | AAI-AUD-02 Completed Internal Audit Checklist |
| **Owner** | Internal Audit |
| **Approved by** | CISO |
| **Approved** | 2026-12-15 |
| **Next review** | 2027-12-15 |
| **Classification** | Internal |
| **ISO 27001 reference** | Clause 9.2; ISO 19011 |
| **Related documents** | AAI-AUD-01 Programme; AAI-AUD-03 Report |

## 1. How to read this

Each line records one requirement, the method used to test it, the population and the sample drawn from it, the evidence actually examined, and the result. Where the result is a nonconformity the finding reference is given and the full finding is in `findings/`.

Some lines carry an auditor comment. A comment is something observed that did not meet the threshold for a graded finding, and it is deliberately not counted as one. Recording them keeps the audit trail honest without inflating the finding count, and several of them explain why a later audit found something this one did not.

The ISO/IEC 27001:2022 standard is not reproduced here. Requirements are paraphrased and Annex A controls appear by number and title only.

## 2. Coverage

| | |
|---|---|
| Checklist lines | 78 |
| Conforms | 64 |
| Nonconformity | 13 |
| Improvement | 1 |
| Lines carrying an auditor comment | 35 |

A nonconformity count above the number of findings is expected: one finding can be raised against more than one requirement. NC-01 is raised against both A.5.18 and A.6.5, NC-03 against A.5.19, A.5.21 and A.6.6, NC-04 against A.8.33 and A.8.11, and NC-06 against clause 6.1.3 and A.8.28.

| Audit | Lines |
|---|---|
| IA-01 ISMS core clauses | 25 |
| IA-02 Access control and the engagement lifecycle | 11 |
| IA-03 Build zone, secure development and test data | 12 |
| IA-04 Suppliers, associates and subcontracting | 6 |
| IA-05 Logging, monitoring and incident response | 10 |
| IA-06 People, physical and continuity | 14 |

## 3. The checklist

### IA-01 ISMS core clauses, February 2026

*Scope: Clauses 4 to 10. Context, leadership, planning, support, operation, evaluation, improvement.*

#### Clause 4.1 Understanding the organisation and its context

**Result: Conforms**

| | |
|---|---|
| **Requirement** | External and internal issues relevant to the ISMS purpose and outcomes are determined. |
| **Method** | Document review; interview with the CISO and the Head of Consulting Delivery |
| **Population** | One context document, AAI-ISMS-01 |
| **Sample** | Whole document, plus seven issues traced to risks |

AAI-ISMS-01 lists seven external and seven internal issues. Traced IN-01 privileged client credentials to R-01 and to the Gate C design; traced EX-02 NIS2 flow-down to CO-01 and CO-02 in the legal register.

> **Auditor comment.** The issues are specific to an IT consultancy rather than generic. IN-05, billable utilisation competing with security work, is an unusually candid entry and is borne out by the corrective action timeliness measured later in the year.

#### Clause 4.2 Needs and expectations of interested parties

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Interested parties relevant to the ISMS and their relevant requirements are determined. |
| **Method** | Document review; sampling of client contracts against the stated requirements |
| **Population** | Eight interested parties; six live client engagements |
| **Sample** | Three client contracts, the two bank security schedules and one software client agreement |

Each sampled contract's security requirements appear in the legal register as CO-01, CO-02 and CO-07. The bank schedules' 24 hour notification and 24 month recording retention are both recorded.

> **Auditor comment.** Requirements of employees as an interested party were determined by engagement survey rather than formal consultation. Acceptable, and the method is stated.

#### Clause 4.3 Determining the scope of the ISMS

**Result: Conforms**

| | |
|---|---|
| **Requirement** | The scope is determined considering the issues, the requirements of interested parties, and the interfaces and dependencies with other organisations, and is available as documented information. |
| **Method** | Document review; interview; comparison of the scope against the engagement register |
| **Population** | One scope statement |
| **Sample** | Whole document, with all seven interfaces tested against the register |

AAI-ISMS-02 names seven interfaces including client production environments, client change processes and associates. The dependency on the client acting to revoke access is stated explicitly rather than assumed away.

> **Auditor comment.** The original March 2026 draft did not place associates inside the organisational boundary. The version audited does. The audit team noted at the time that controls driven from the HR system would therefore miss them, which is the condition that later produced NC-03 and NC-08.

#### Clause 4.4 Information security management system

**Result: Conforms**

| | |
|---|---|
| **Requirement** | The ISMS and its processes are established, implemented, maintained and continually improved. |
| **Method** | Document review; walkthrough of the ISMS process sequence |
| **Population** | Nine ISMS processes |
| **Sample** | All nine, with owners traced to the RACI |

Each of the nine processes in AAI-ISMS-01 section 6 has an accountable role in the RACI. Walkthrough from risk identification to treatment to Statement of Applicability to audit was coherent.

#### Clause 5.1 Leadership and commitment

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Top management demonstrates leadership and commitment to the ISMS. |
| **Method** | Interview with the CEO and CFO; review of board minutes; review of resourcing decisions |
| **Population** | Four board meetings in the period since March 2026 |
| **Sample** | All four |

Security appears as a standing board item in all four sets of minutes. The board approved the five-person security function and the certification budget. The CISO reports to the CEO.

> **Auditor comment.** Commitment is evidenced in resourcing and in the policy approval, which is the substantive test. Note that the absence of a management review, raised as NC-02 below, is a conformity failure against clause 9.3 rather than against this clause.

#### Clause 5.2 Policy

**Result: Conforms**

| | |
|---|---|
| **Requirement** | An information security policy is established, appropriate to the purpose, includes a commitment to requirements and to continual improvement, is documented, communicated and available to interested parties. |
| **Method** | Document review; test of communication by sampling acknowledgement records |
| **Population** | 200 staff and 11 associates active in the period |
| **Sample** | 20 staff and 4 associates |

P-01 is board approved and dated 18 November 2026. All 20 sampled staff had acknowledged it. Three of four sampled associates had acknowledged it; the fourth acknowledged on request during the audit.

> **Auditor comment.** One associate acknowledgement missing out of four sampled. Below the threshold for a finding on its own, and the underlying cause, associates sitting outside HR-driven processes, is captured by NC-03 and NC-08.

#### Clause 5.3 Organisational roles, responsibilities and authorities

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Responsibilities and authorities for information security roles are assigned and communicated. |
| **Method** | Document review; interview with four named control owners outside the security function |
| **Population** | Eleven roles; 93 control assignments |
| **Sample** | Four control owners interviewed: IT Lead, Head of Software Engineering, Head of Consulting Delivery, People Lead |

All four could state which controls they own and what evidence they are expected to produce. The RACI assigns risk treatment decisions to business owners rather than to Security.

> **Auditor comment.** That control owners outside Security could state their own obligations without prompting is the strongest single piece of evidence seen in this audit, and is the design decision that makes a five-person function viable.

#### Clause 6.1.1 Actions to address risks and opportunities

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Risks and opportunities that need to be addressed are determined, considering the issues and requirements determined under 4.1 and 4.2. |
| **Method** | Document review; tracing of context issues into the risk register |
| **Population** | Fourteen context issues |
| **Sample** | All fourteen |

Thirteen of fourteen trace to at least one risk. EX-04, the labour market, is addressed by the RACI design rather than by a risk entry, which the CISO explained and the auditor accepted.

#### Clause 6.1.2 Information security risk assessment

**Result: Conforms**

| | |
|---|---|
| **Requirement** | A risk assessment process is defined and applied, with criteria including risk acceptance criteria, producing consistent, valid and comparable results, and identifying risk owners. |
| **Method** | Document review; re-performance of scoring on a sample of risks |
| **Population** | 25 risks |
| **Sample** | Eight risks re-scored independently against the criteria in AAI-RSK-01 |

Seven of eight re-scored to the same value. The eighth, R-14, differed by one on impact and the owner's reasoning was accepted on discussion. Every risk has a named business owner. Acceptance criteria are stated as a residual score of 9 or below, which places the appetite boundary exactly on the Medium to High band edge rather than part way through a band.

> **Auditor comment.** The likelihood bands are expressed as time horizons and the impact bands include a client dimension, which makes independent re-performance possible. This is the reason seven of eight matched.

#### Clause 6.1.3 Information security risk treatment

**Result: Conforms**

| | |
|---|---|
| **Requirement** | A risk treatment process selects options, determines necessary controls, compares them with Annex A, produces a Statement of Applicability with justification for inclusions and exclusions, formulates a treatment plan, and obtains risk owner approval of residual risk. |
| **Method** | Document review of the Statement of Applicability and the treatment plan |
| **Population** | 93 controls; 25 risk treatments |
| **Sample** | Whole Statement of Applicability; 10 treatments |

All 93 controls are present once each. The single exclusion, A.7.6, is justified. Four treatment options are in use rather than only Modify. Residual risk above appetite is not accepted and carries plans.

> **Auditor comment.** This audit tested the Statement of Applicability as documented information. Audit IA-03 in June tested two of its statuses against operating evidence and found them overstated, raised as NC-06. The sequence is recorded here deliberately: a document review cannot substitute for substantive testing of the same control, and this checklist should not be read as the Statement of Applicability having been verified in February.

#### Clause 6.2 Information security objectives and planning

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Objectives are established at relevant functions, consistent with the policy, measurable, monitored, communicated and updated, with plans stating what will be done, by whom and when. |
| **Method** | Document review; interview |
| **Population** | Ten objectives |
| **Sample** | All ten |

Each objective in governance/metrics.md has a measure, a target, an owner and a reported actual.

> **Auditor comment.** At the time of IA-01 the objectives had targets but only two had a reported actual, the measurement having only just begun. By the December reporting cycle all ten carried actuals, four of them missing target. The auditor regards publishing missed targets as evidence of a working measurement system rather than of a failing one.

#### Clause 6.3 Planning of changes

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Changes to the ISMS are carried out in a planned manner. |
| **Method** | Document review of ISMS changes in the period |
| **Population** | Six ISMS changes |
| **Sample** | All six, including the scope change that brought associates inside the boundary |

Each change has a rationale, an approval and a revision. The Statement of Applicability reissue to v1.2 following NC-06 is recorded with its reason.

#### Clause 7.1 Resources

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Resources needed for the ISMS are determined and provided. |
| **Method** | Interview; review of the security budget and headcount against the plan |
| **Population** | One function |
| **Sample** | Budget and headcount for 2026 |

Five security staff against 200, with tooling budget approved. The RACI distributes control ownership to the business, which the CISO identified as the deliberate compensation for the ratio.

> **Auditor comment.** A five to 200 ratio is thin for a company holding privileged access at two banks. It is viable only while control owners in the business continue to operate their own controls, which clause 5.3 testing above supports. The auditor recorded this as a dependency to re-test in 2027 rather than as a finding, since the standard requires resources to be adequate for the ISMS as designed, and on the evidence they currently are.

#### Clause 7.2 Competence

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Necessary competence is determined, people are competent on the basis of education, training or experience, actions are taken where needed, and evidence is retained. |
| **Method** | Document review; sampling of training and screening records |
| **Population** | 200 staff |
| **Sample** | 20 staff records |

All 20 had current security awareness training and screening appropriate to their role. Role-specific secure coding training was present for all five sampled engineers.

> **Auditor comment.** The sample was drawn from the HR system and therefore contained no associates. The auditor noted the sampling limitation at the time. Audit IA-06 in December sampled from the engagement register instead and raised NC-08. The limitation of this test is stated rather than left implicit.

#### Clause 7.3 Awareness

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Persons doing work under the organisation's control are aware of the policy, their contribution to the ISMS, and the implications of not conforming. |
| **Method** | Interview with eight staff across four functions |
| **Population** | 200 staff |
| **Sample** | Eight interviews |

All eight could state the position on client data and on consumer AI tools without prompting. Six of eight could state how to report an incident. Two named their line manager instead of the reporting channel.

> **Auditor comment.** Two of eight naming a manager rather than the channel is a reasonable outcome and not a nonconformity, since reporting to a manager still results in a report. The awareness campaign now states the channel explicitly each quarter.

#### Clause 7.4 Communication

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Internal and external communications relevant to the ISMS are determined, including what, when, with whom and how. |
| **Method** | Document review; test against the incident notification path |
| **Population** | Communication matrix |
| **Sample** | Client notification path and regulator notification path |

P-09 separates the client liaison path from the internal escalation path and names the DPO for regulatory assessment. Notification windows are read per client from the engagement register.

#### Clause 7.5 Documented information

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Documented information required by the standard and determined as necessary is available, suitable, protected, controlled, identified, reviewed and approved. |
| **Method** | Document review; test of the document register against the repository |
| **Population** | All controlled documents |
| **Sample** | Full reconciliation, automated |

The document register is generated from the documents themselves and is checked on every change by tools/validate.py, so a document that exists and is unlisted cannot occur. Each document carries an owner, an approver, an approval date and a review date.

> **Auditor comment.** Generating the register from the documents, rather than maintaining it alongside them, removes the commonest cause of document control findings. Noted as good practice.

#### Clause 8.1 Operational planning and control

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Processes needed to meet requirements and to implement the actions from clause 6 are planned, implemented and controlled, with documented information kept as necessary, and externally provided processes controlled. |
| **Method** | Walkthrough of the engagement lifecycle end to end |
| **Population** | Six live engagements |
| **Sample** | Two walkthroughs, one managed services and one software |

Both walkthroughs followed PR-01 through to live access, with the engagement register as the control point. Associate-provided processes are controlled through P-08, with the register blocking access where an NDA or DPA is absent.

#### Clause 8.2 Information security risk assessment performance

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Risk assessments are performed at planned intervals or when significant changes occur, and documented information of the results is retained. |
| **Method** | Document review of assessment records |
| **Population** | Four quarterly reviews planned, one annual assessment |
| **Sample** | All records available at the time of audit |

The annual assessment is dated and the quarterly review cadence is defined. Review dates are recorded per risk.

> **Auditor comment.** At IA-01 only one quarterly review had fallen due. Audit IA-05 in October tested whether threat intelligence was actually reaching those reviews and raised NC-07.

#### Clause 8.3 Information security risk treatment performance

**Result: Conforms**

| | |
|---|---|
| **Requirement** | The risk treatment plan is implemented and documented information of the results is retained. |
| **Method** | Document review; sampling of treatment actions against evidence of implementation |
| **Population** | 25 treatments |
| **Sample** | Six actions |

Five of six sampled actions were implemented as described. The sixth, the Gate B verification job for R-07, was described as implemented but was not yet operating.

> **Auditor comment.** The sixth item was in progress with a future due date at the time of IA-01 and was therefore not a failure to implement the plan. It became NC-04 at IA-03 in June, when two datasets were found to have been promoted in the intervening period.

#### Clause 9.1 Monitoring, measurement, analysis and evaluation

**Result: Conforms**

| | |
|---|---|
| **Requirement** | What needs to be monitored and measured is determined, together with methods, when it is performed and when results are analysed, and documented information is retained as evidence. |
| **Method** | Document review; re-performance of two measures from source data |
| **Population** | Ten objectives and six operational metrics |
| **Sample** | Two measures re-performed, OBJ-01 and OBJ-03 |

OBJ-01, entitlements without a matching open engagement, re-performed from the register extract and matched the reported figure. OBJ-03, Gate C sessions with valid approval, re-performed from the vault log and matched to within rounding.

> **Auditor comment.** Re-performance from source was possible without assistance, which is the practical test of whether a metric is evidence or an assertion.

#### Clause 9.2 Internal audit

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Internal audits are conducted at planned intervals under a programme that considers importance and previous results, with defined criteria and scope, auditors selected to ensure objectivity and impartiality, results reported to relevant management, and documented information retained. |
| **Method** | Document review of the programme; review of the independence declaration |
| **Population** | One programme covering 2026 to 2028 |
| **Sample** | Whole programme |

AAI-AUD-01 defines six themed audits a year with scopes weighted toward the engagement lifecycle and the build zone, which are the areas of highest consequence. The auditor holds no operational responsibility in the audited areas and the declaration is recorded.

> **Auditor comment.** The programme audits the security function itself in 2027 using an external auditor, since internal independence is not achievable for that scope in a company of this size. Recording that limitation rather than claiming independence is the correct treatment.

#### Clause 9.3 Management review

**Result: Nonconformity NC-02**

| | |
|---|---|
| **Requirement** | Top management reviews the ISMS at planned intervals, covering the status of previous actions, changes in issues, feedback on performance including nonconformities, monitoring results, audit results, fulfilment of objectives, interested party feedback, risk assessment results, and opportunities for improvement, with documented information retained. |
| **Method** | Request for management review records; interview with the CEO and CISO |
| **Population** | Expected: at least one review since the ISMS was established in March 2026 |
| **Sample** | All available records |

No management review had been held. Security was discussed at four board meetings, but the minutes do not address the required inputs: no audit results, no objective fulfilment, no risk assessment results and no interested party feedback were tabled as a review of the ISMS. The CEO confirmed that no review had taken place.

#### Clause 10.1 Continual improvement

**Result: Conforms**

| | |
|---|---|
| **Requirement** | The suitability, adequacy and effectiveness of the ISMS are continually improved. |
| **Method** | Document review; interview |
| **Population** | ISMS changes in the period |
| **Sample** | Six changes |

Improvements traced to incidents and to audit findings, including the Statement of Applicability reissue and the addition of the per-client encryption key design.

#### Clause 10.2 Nonconformity and corrective action

**Result: Conforms**

| | |
|---|---|
| **Requirement** | On a nonconformity, the organisation reacts, evaluates the need for action to eliminate the cause, implements action, reviews effectiveness, makes changes to the ISMS if necessary, and retains documented information on the nature of the nonconformity and the results. |
| **Method** | Document review of the nonconformity log and its procedure |
| **Population** | Log structure and process |
| **Sample** | Whole process; two incident-derived entries available at the time |

The log records correction separately from corrective action, and requires root cause. Verification is defined as evidence that the cause no longer produces the effect, not as the action having been performed.

> **Auditor comment.** The process is sound. Whether it operates in practice is a different question and is answered by objective OBJ-10, which reported 22 per cent of findings closed by their due date in Q4. That is a performance problem rather than a process nonconformity, and it is the principal input to the Q1 2027 management review.

### IA-02 Access control and the engagement lifecycle, April 2026

*Scope: A.5.15 to A.5.18, A.8.2 to A.8.5, A.6.5. Engagement onboarding and closure, Gate C, joiner mover leaver at Afraid AI and at the client.*

#### A.5.8 Information security in project management

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Information security is integrated into project management. |
| **Method** | Walkthrough; sampling of engagement records against PR-01 |
| **Population** | Eleven engagements started in the period |
| **Sample** | Four engagement records |

All four had a kickoff security review recording the data position, the access requirement and the closing method. Two had the client's security contact named; two recorded a generic client mailbox.

> **Auditor comment.** A generic mailbox satisfies the control but weakens the notification path tested at clause 7.4. PR-01 step 1 now asks for a named contact. Not graded.

#### A.5.15 Access control

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Rules to control physical and logical access are established and implemented based on business and information security requirements. |
| **Method** | Document review; technical verification in the identity provider |
| **Population** | All access rules |
| **Sample** | Corporate role model and delivery zone entitlement model |

Corporate access derives from the role held in the HR system; delivery entitlements derive from the engagement register. No role grants standing privilege. Verified in the identity provider that no account held a permanent administrative role.

#### A.5.16 Identity management

**Result: Conforms**

| | |
|---|---|
| **Requirement** | The full life cycle of identities is managed. |
| **Method** | Technical verification; reconciliation of the identity provider against the HR system and the engagement register |
| **Population** | 211 identities, being 200 staff and 11 active associates |
| **Sample** | Full automated reconciliation |

No local accounts found on any integrated system. Three identities existed without a matching HR or engagement record; all three were service accounts with a named human owner, correctly excluded from the staff reconciliation.

#### A.5.17 Authentication information

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Allocation and management of authentication information is controlled by a management process, including advising personnel on appropriate handling. |
| **Method** | Technical verification; interview |
| **Population** | 211 identities; 6 client credential sets in the vault |
| **Sample** | All privileged roles; all 6 credential sets |

Phishing-resistant authentication enforced for all 27 accounts in roles eligible for Gate C. No individual holds a client credential; all 6 sets are vault-held and issued per checkout. No credential export permission exists on any account.

> **Auditor comment.** That no individual can export a credential, rather than being instructed not to, is the control that makes the rest of the model hold.

#### A.5.18 Access rights

**Result: Nonconformity NC-01**

| | |
|---|---|
| **Requirement** | Access rights are provisioned, reviewed, modified and removed in accordance with the access control policy. |
| **Method** | Record sampling; reconciliation of client-side revocation requests against client confirmations |
| **Population** | Nine engagements closed and four leavers who held client access, in the twelve months to April 2026 |
| **Sample** | All thirteen |

Afraid AI side revocation operated correctly in all thirteen: entitlements expired at the engagement end date and internal access was revoked on the leaving date. Client side, revocation requests were sent in eleven of thirteen. Written confirmation of revocation was held for four of thirteen. For the remaining nine, no record existed of whether the client had acted, and in two of those nine the accounts were confirmed during this audit to be still active, 94 and 147 days after the engagement ended.

#### A.5.11 Return of assets

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Personnel and other interested parties return organisational assets in their possession on change or termination. |
| **Method** | Record sampling |
| **Population** | Fourteen leavers in the period |
| **Sample** | Six leaver records |

All six had device return confirmed against the asset record. Two returned after the leaving date, at three and nine days, with internal access already revoked.

#### A.6.5 Responsibilities after termination or change of employment

**Result: Nonconformity NC-01**

| | |
|---|---|
| **Requirement** | Responsibilities and duties that remain valid after termination or change of employment are defined, enforced and communicated. |
| **Method** | Record sampling; interview with the People Lead |
| **Population** | Fourteen leavers, four of whom held client access |
| **Sample** | All four client-access leavers |

Confidentiality reminders were issued in all four cases. Client notification of the leaver was issued in three of four. In none of the four was the client's written confirmation of revocation obtained, and the leaver checklist treated notification as the closing step.

#### A.8.2 Privileged access rights

**Result: Conforms**

| | |
|---|---|
| **Requirement** | The allocation and use of privileged access rights is restricted and managed. |
| **Method** | Technical verification; sampling of Gate C checkouts |
| **Population** | 312 Gate C checkouts in the period |
| **Sample** | 40 checkouts |

All 40 had an approval recorded. Thirty-nine had an approver different from the requester. One was approved by the requester during an out-of-hours incident; the session was recorded and the work was legitimate, and the approval gap was itself reported by the engineer the following morning.

> **Auditor comment.** One self-approval in 40, self-reported, with the session recorded. The condition is addressed by PR-03's provision that during an incident any member of the incident management team may approve, which removes the reason to self-approve. Not graded.

#### A.8.3 Information access restriction

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Access to information and other associated assets is restricted in accordance with the access control policy. |
| **Method** | Technical verification of cross-engagement access in the delivery zone |
| **Population** | Six live engagements, each with its own store |
| **Sample** | Attempted cross-engagement access from four accounts |

All four attempts failed at the key boundary rather than at application authorisation. Each engagement store has its own encryption key and no account held key usage rights on more than its own engagements.

#### A.8.5 Secure authentication

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Secure authentication technologies and procedures are implemented based on access restrictions and the access control policy. |
| **Method** | Technical verification |
| **Population** | All authentication paths |
| **Sample** | Single sign-on, vault checkout, jump host access |

Single sign-on in use across the approved estate. Jump host access requires phishing-resistant authentication and a live vault issuance. Direct network paths from endpoints to client environments were tested and blocked.

#### A.8.18 Use of privileged utility programs

**Result: Conforms**

| | |
|---|---|
| **Requirement** | The use of utility programs capable of overriding system and application controls is restricted and tightly controlled. |
| **Method** | Technical verification; log review |
| **Population** | Administrative tooling across the three zones |
| **Sample** | All tooling with override capability |

Such tooling is available only from jump hosts under a live checkout and its use is within the recorded session. No installation of override tooling on endpoints was found in the device management inventory.

### IA-03 Build zone, secure development and test data, June 2026

*Scope: A.8.25 to A.8.33, A.8.11, Gate A and Gate B. Masking, release signing, handover, and the Statement of Applicability itself.*

#### Clause 6.1.3 Information security risk treatment, substantive test of the Statement of Applicability

**Result: Nonconformity NC-06**

| | |
|---|---|
| **Requirement** | The Statement of Applicability contains the necessary controls and justification for inclusions and exclusions, and reflects whether those controls are implemented. |
| **Method** | Substantive testing of recorded statuses against operating evidence, in contrast to the document review at IA-01 |
| **Population** | 93 controls |
| **Sample** | Twelve controls tested against evidence, selected from those recorded as Implemented |

Ten of twelve were supported by the evidence. Two were not: A.8.28 secure coding, recorded as Implemented, applied to client code but not to internal automation, and A.8.33 test information, recorded as Implemented, had no verification step until November. Both statuses overstated the position.

#### A.8.25 Secure development life cycle

**Result: Improvement OFI-01**

| | |
|---|---|
| **Requirement** | Rules for the secure development of software and systems are established and applied. |
| **Method** | Document review; sampling of design reviews and threat models |
| **Population** | Seven application design reviews in the period |
| **Sample** | Four design reviews |

All four had a threat model covering the application's data and trust boundaries. None covered the build pipeline and signing infrastructure that enforces Gate A, which is itself a trust boundary and the one whose compromise would reach every client at once.

#### A.8.26 Application security requirements

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Information security requirements are identified, specified and approved when developing or acquiring applications. |
| **Method** | Document review of statements of work |
| **Population** | Five software engagements |
| **Sample** | Three statements of work |

All three carried security requirements as contractual terms, including the bill of materials obligation and the vulnerability disclosure window.

> **Auditor comment.** Writing security requirements into the statement of work makes them enforceable by the client rather than dependent on internal discipline. Noted as good practice.

#### A.8.27 Secure system architecture and engineering principles

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Principles for engineering secure systems are established, documented, maintained and applied. |
| **Method** | Document review; interview with two engineering leads |
| **Population** | Engineering standard |
| **Sample** | Whole standard; two interviews |

The standard addresses input handling, authentication, secrets, error handling and dependency use, and both leads could state how the zone model constrains their designs.

#### A.8.28 Secure coding

**Result: Nonconformity NC-06**

| | |
|---|---|
| **Requirement** | Secure coding principles are applied to software development. |
| **Method** | Technical verification; repository sampling |
| **Population** | Nineteen repositories, of which six are internal automation |
| **Sample** | Eight repositories, including three internal |

All five client repositories sampled enforced review, secret scanning and dependency scanning through branch protection. Of the three internal automation repositories, none enforced review and two had no secret scanning configured. One of those two builds and deploys the masking job that Gate B depends on.

#### A.8.29 Security testing in development and acceptance

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Security testing processes are defined and implemented in the development life cycle. |
| **Method** | Technical verification of pipeline configuration; review of test results |
| **Population** | All client release pipelines |
| **Sample** | Four pipelines |

Static analysis, dependency scanning and secret scanning run on every build in all four. Secret detection blocks the build; verified by a test commit containing a synthetic credential, which was blocked.

> **Auditor comment.** The block was verified by test rather than by reading the configuration. This is the standard this checklist tries to hold throughout.

#### A.8.30 Outsourced development

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Outsourced system development is directed, monitored and reviewed. |
| **Method** | Record sampling |
| **Population** | Four associates contributing code in the period |
| **Sample** | All four |

All four worked through the same pipeline and review controls as employees. All four pull requests sampled had an employee reviewer.

> **Auditor comment.** Recorded as Temporary in the Statement of Applicability because employee review of all associate code does not scale past the current associate count. The status is honest rather than optimistic.

#### A.8.31 Separation of development, test and production environments

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Development, test and production environments are separated and secured. |
| **Method** | Technical verification |
| **Population** | Three zones |
| **Sample** | All boundaries and all three gates |

Separate cloud accounts with separate identity trust. No network path from the build zone to any client environment. Gate A promotes signed artifacts and not identities; verified that the pipeline identity holds no permission in the delivery zone beyond artifact publication.

#### A.8.32 Change management

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Changes to information processing facilities and information systems are subject to change management procedures. |
| **Method** | Record sampling |
| **Population** | 148 client releases in the period |
| **Sample** | 20 releases, including all 4 emergency releases |

All 20 were built in the pipeline from a tagged commit, signed, and accompanied by a bill of materials. All 20 had a client change approval reference. Three of the four emergency releases were reconciled to a full record within one working day; the fourth took four days.

> **Auditor comment.** One emergency release reconciled in four days against a one day requirement. PR-05 now states that a release not reconciled within one working day is raised as a nonconformity, which did not exist as a rule at the time. Not graded retrospectively.

#### A.8.24 Use of cryptography

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Rules for the effective use of cryptography, including key management, are defined and implemented. |
| **Method** | Technical verification |
| **Population** | All key types in P-05 |
| **Sample** | All four key types |

Release signing uses a hardware-backed key available only to the pipeline identity. Client data keys are per client. No account holds export permission on any key. The release key revocation procedure is published to clients.

#### A.8.11 Data masking

**Result: Nonconformity NC-04**

| | |
|---|---|
| **Requirement** | Data masking is used in accordance with the access control policy and business requirements, taking applicable legislation into account. |
| **Method** | Technical verification; re-performance of masking on a sample |
| **Population** | Eleven datasets promoted through Gate B in the period |
| **Sample** | Five datasets |

Three of five were correctly masked with referential integrity preserved. Two contained unmasked direct identifiers. Both predated the verification job and had been promoted on a manual sign-off. The masking job itself, when re-performed on a known input, produced correct output.

#### A.8.33 Test information

**Result: Nonconformity NC-04**

| | |
|---|---|
| **Requirement** | Test information is appropriately selected, protected and managed. |
| **Method** | Technical verification; reconciliation of build zone datasets against engagement records |
| **Population** | Eleven datasets in the build zone |
| **Sample** | All eleven |

Nine carried an engagement tag and an expiry. Two carried neither and contained unmasked client data from an engagement that had closed in March. Both were removed during the audit and the affected client was notified under PR-08.

### IA-04 Suppliers, associates and subcontracting, August 2026

*Scope: A.5.19 to A.5.23, A.6.6, A.8.30. Associate onboarding, DPAs, client disclosure obligations, cloud service terms.*

#### A.5.19 Information security in supplier relationships

**Result: Nonconformity NC-03**

| | |
|---|---|
| **Requirement** | Processes and procedures are defined and implemented to manage the information security risks associated with the use of supplier products or services. |
| **Method** | Record sampling; reconciliation of the supplier register against actual access |
| **Population** | Twenty-three suppliers and eleven associates with access in the period |
| **Sample** | Eight suppliers and all eleven associates |

All eight purchased suppliers were tiered and assessed, with tier 1 assurance reports held. Of the eleven associates, seven had a completed assessment and an executed NDA before access. Four did not: they were engaged by delivery leads against an existing framework agreement and were treated as resourcing rather than as suppliers, so no assessment was performed and in three cases no data processing agreement existed, though all four had access to client data.

#### A.5.20 Addressing information security within supplier agreements

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Relevant information security requirements are established and agreed with each supplier based on the type of supplier relationship. |
| **Method** | Contract review |
| **Population** | Twenty-three suppliers |
| **Sample** | Eight supplier agreements |

All eight carried security requirements, breach notification timelines aligned to Afraid AI's own client obligations, subprocessor disclosure and return or destruction at termination.

> **Auditor comment.** Notification timelines are set to match the tightest client obligation, 24 hours, rather than to a market default. Without that alignment the company could meet its supplier terms and still breach CO-01.

#### A.5.21 Managing information security in the ICT supply chain

**Result: Nonconformity NC-03**

| | |
|---|---|
| **Requirement** | Processes and procedures are defined and implemented to manage the information security risks associated with the ICT supply chain. |
| **Method** | Document review; sampling of associate-supplied tooling |
| **Population** | ICT supply chain including associate-supplied tooling |
| **Sample** | Purchased platforms plus tooling introduced by four associates |

Assessment covered purchased platforms comprehensively. Tooling introduced by associates onto engagements was not within the assessment process. Two instances were found of associates using their own licensed tooling on client work without that tooling having been assessed.

#### A.5.22 Monitoring, review and change management of supplier services

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Supplier service delivery, including information security practices and service levels, is regularly monitored, reviewed, evaluated and changes managed. |
| **Method** | Record review of supplier reviews in the period |
| **Population** | Four tier 1 suppliers |
| **Sample** | All four |

All four had a quarterly review recorded against their assurance report. One subprocessor change by the managed detection supplier was identified, assessed and notified to the two bank clients as CO-04 requires.

#### A.5.23 Information security for use of cloud services

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Processes for acquisition, use, management and exit from cloud services are established in accordance with information security requirements. |
| **Method** | Document review; terms review of the approved cloud and AI estate |
| **Population** | Thirty-one approved services |
| **Sample** | All services processing client material, being nine |

None of the nine permits training on customer inputs under its contracted terms. Two requests for consumer AI tools were refused at procurement in the period on exactly this ground, with the refusals recorded.

> **Auditor comment.** Refusals recorded with their reason are better evidence of a working gate than approvals are.

#### A.6.6 Confidentiality or non-disclosure agreements

**Result: Nonconformity NC-03**

| | |
|---|---|
| **Requirement** | Confidentiality or non-disclosure agreements reflecting the organisation's needs are identified, documented, regularly reviewed and signed. |
| **Method** | Record sampling |
| **Population** | 211 staff and associates |
| **Sample** | 20 staff and all 11 associates |

All 20 staff had executed agreements. Eight of eleven associates had an NDA in place before access; three were executed after access had been granted, by between 4 and 19 days.

### IA-05 Logging, monitoring and incident response, October 2026

*Scope: A.8.15 to A.8.17, A.5.7, A.5.24 to A.5.28. Detection coverage, session recording, evidence handling, client notification paths.*

#### A.5.7 Threat intelligence

**Result: Nonconformity NC-07**

| | |
|---|---|
| **Requirement** | Information relating to information security threats is collected and analysed to produce threat intelligence. |
| **Method** | Document review; interview; tracing of intelligence into risk reviews and the detection backlog |
| **Population** | Thirty-eight weekly intelligence reviews in the period |
| **Sample** | Twelve reviews, and the three quarterly risk reviews they should have fed |

All twelve reviews were performed and recorded, and nine had produced an item on the detection backlog. None of the three quarterly risk reviews recorded threat intelligence as an input, and no risk had been reassessed as a result of intelligence in the period. The reviews are also performed by one person with no documented deputy, and six weeks of 2026 have no review recorded, corresponding to that person's leave.

#### A.8.15 Logging

**Result: Nonconformity NC-05**

| | |
|---|---|
| **Requirement** | Logs recording activities, exceptions, faults and other relevant events are produced, stored, protected and analysed. |
| **Method** | Technical verification; reconciliation of configured retention against contractual retention |
| **Population** | Log sources across three zones; six client engagements |
| **Sample** | All sources; all six engagements |

Logs are written to an append-only store and clock synchronisation is in place across all zones. Session recording retention was configured at a uniform 12 months. Two client contracts, CO-02 and one software client, require 24 months. For those two clients, recordings between 12 and 24 months old had already been deleted, 41 recordings in total.

#### A.8.16 Monitoring activities

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Networks, systems and applications are monitored for anomalous behaviour and appropriate actions taken to evaluate potential incidents. |
| **Method** | Technical verification; review of detection coverage against the playbooks |
| **Population** | Six incident playbooks |
| **Sample** | All six |

Each playbook has at least one corresponding detection. Out-of-hours triage is provided by a managed detection supplier under a six-month arrangement expiring 30 April 2027, which is recorded as Temporary in the Statement of Applicability.

> **Auditor comment.** Mapping detections to the playbooks rather than to the system inventory means coverage is measured against what would actually have to be investigated. The dependency on a six-month supplier arrangement is correctly disclosed rather than presented as a permanent capability.

#### A.8.17 Clock synchronisation

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Clocks of information processing systems are synchronised to approved time sources. |
| **Method** | Technical verification |
| **Population** | All systems in the three zones |
| **Sample** | Sampled across all three zones |

All sampled systems synchronise to a common source. Timestamps in the central store were consistent across zones to within one second, tested on a correlated event.

#### A.8.12 Data leakage prevention

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Data leakage prevention measures are applied to systems, networks and devices that process, store or transmit sensitive information. |
| **Method** | Technical verification |
| **Population** | Egress paths from the build and delivery zones |
| **Sample** | All egress paths; four test transfers |

Removable media is blocked at the device level with no exception path. Four attempted transfers of tagged client material to personal storage were blocked and alerted during the test.

#### A.5.24 Information security incident management planning and preparation

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Information security incident management is planned and prepared by defining, establishing and communicating processes, roles and responsibilities. |
| **Method** | Document review; interview with the incident manager rotation |
| **Population** | One procedure; six playbooks; four people on rotation |
| **Sample** | All four interviewed |

All four could state the severity model and the separation between the incident manager, the technical lead and the client liaison. Two tabletop exercises were held in the period with findings recorded.

#### A.5.25 Assessment and decision on information security events

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Information security events are assessed and it is decided whether they are to be categorised as incidents. |
| **Method** | Record sampling |
| **Population** | Ninety-four reported events in the period |
| **Sample** | Twenty events |

All 20 had a triage decision within 30 minutes with the reasoning recorded. Three events touching a client environment were correctly started at S2 and one was escalated to S1 on confirmation.

#### A.5.26 Response to information security incidents

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Information security incidents are responded to in accordance with documented procedures. |
| **Method** | Record review of incidents in the period |
| **Population** | Seven incidents, of which one S1 |
| **Sample** | The S1 and three S2 incidents |

The S1, a phished credential on a corporate laptop, was contained in 38 minutes. Gate C approval was observed to have been followed during containment rather than bypassed. The client was notified within 19 hours against a 24 hour obligation.

> **Auditor comment.** That the access gate held during the one incident where bypassing it would have been convenient is the most useful evidence in this audit.

#### A.5.27 Learning from information security incidents

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Knowledge gained from incidents is used to strengthen and improve controls. |
| **Method** | Record review of post-incident reviews |
| **Population** | Seven incidents |
| **Sample** | Four reviews |

All four produced a root cause and at least one change to a control or to detection. The S1 review produced the phishing-resistant authentication mandate for Gate C eligible roles, which was in force by the time of IA-02.

#### A.5.28 Collection of evidence

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Procedures for the identification, collection, acquisition and preservation of evidence are established and implemented. |
| **Method** | Document review; test of the retention hold mechanism |
| **Population** | Evidence handling procedure |
| **Sample** | One live test of a retention hold |

A hold applied to a log source during the test correctly overrode the configured deletion schedule, verified by attempting deletion of an in-scope record.

> **Auditor comment.** The hold was tested rather than described. Note that the hold mechanism working does not remedy NC-05, where the retention configuration itself was below the contractual period and no hold had been applied.

### IA-06 People, physical and continuity, December 2026

*Scope: A.6 and A.7 in full, A.5.29 to A.5.30. Screening, training, the office, restore testing.*

#### A.6.1 Screening

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Background verification checks are carried out in accordance with laws, regulations and ethics, proportionate to the business requirements and the risks. |
| **Method** | Record sampling |
| **Population** | Twenty-eight joiners and eleven associates in the period |
| **Sample** | Twelve joiners and all eleven associates |

All twelve joiners had identity, right to work and references verified before the start date. Enhanced checks were present for all five sampled who were eligible for Gate C, as CO-06 requires. Nine of eleven associates had equivalent checks evidenced; two had checks performed by the supplying agency with the result asserted but no evidence held by Afraid AI.

> **Auditor comment.** Two associate checks asserted rather than evidenced. The supplying agency's attestation is contractually acceptable under P-08 and the evidence was obtained during the audit. Below the threshold for a finding, and the underlying associate-process weakness is already captured by NC-03.

#### A.6.2 Terms and conditions of employment

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Employment agreements state the personnel's and the organisation's responsibilities for information security. |
| **Method** | Contract review |
| **Population** | 211 staff and associates |
| **Sample** | Fifteen agreements including four associate contracts |

All fifteen state security responsibilities, the position on client material and the position on AI tooling. Associate contracts carry equivalent terms by contract where employment law provisions do not apply.

#### A.6.3 Information security awareness, education and training

**Result: Nonconformity NC-08**

| | |
|---|---|
| **Requirement** | Personnel and relevant interested parties receive appropriate information security awareness, education and training and regular updates relevant to their job function. |
| **Method** | Record sampling drawn from the engagement register rather than from the HR system |
| **Population** | Everyone with client access in the period: 164 staff and 11 associates |
| **Sample** | Thirty records, deliberately weighted to associates |

All 19 staff sampled had current awareness training and, where relevant, role-specific training. Of the 11 associates, 3 had completed awareness training. The training matrix is generated from the HR system, which does not contain associates, so no associate appeared on any completion report and none was chased. All 11 nonetheless held live client access.

> **Auditor comment.** IA-01 tested this clause in February using a sample drawn from the HR system and found no exception. The sampling frame was the defect, not the control, and the limitation was recorded at the time. Changing the frame to the engagement register found the condition immediately.

#### A.6.4 Disciplinary process

**Result: Conforms**

| | |
|---|---|
| **Requirement** | A disciplinary process is formalised and communicated for personnel and other relevant interested parties who have committed an information security policy violation. |
| **Method** | Document review; interview with the People Lead |
| **Population** | One process |
| **Sample** | Whole process; two cases in the period |

The process is documented, communicated and proportionate, with Security advising rather than deciding. Neither of the two cases in the period concerned a report made in good faith.

> **Auditor comment.** P-09 section 3 states that reporting a mistake is never itself a disciplinary matter. The two cases were consistent with that.

#### A.6.7 Remote working

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Security measures are implemented when personnel are working remotely. |
| **Method** | Technical verification; interview |
| **Population** | All 200 staff, all of whom work remotely at times |
| **Sample** | Device management configuration; eight interviews |

Encryption, screen lock at five minutes and remote wipe enforced across the fleet with no exempt devices. All eight interviewed knew the 24 hour loss reporting obligation.

#### A.7.6 Working in secure areas

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Security measures for working in secure areas are designed and implemented. Recorded in the Statement of Applicability as not applicable. |
| **Method** | Verification of the exclusion by site visit and by review of the cloud estate |
| **Population** | One office; three cloud regions |
| **Sample** | Full site walkthrough; cloud estate review |

No server room, data centre or restricted zone exists. No client data was found on the premises in any form, and there is no printer. All production compute is in cloud regions operated by the provider. The exclusion is supported.

> **Auditor comment.** Exclusions are tested rather than accepted. The exclusion lapses if the company takes on premises of its own or begins to hold client data on site, and soa-exclusions.md states that condition.

#### A.7.7 Clear desk and clear screen

**Result: Conforms**

| | |
|---|---|
| **Requirement** | A clear desk rule for papers and removable storage media and a clear screen rule are defined and appropriately enforced. |
| **Method** | Observation; technical verification |
| **Population** | One office floor |
| **Sample** | Unannounced walkthrough on two occasions; device management configuration |

No client material, papers or removable media found on either walkthrough. Screen lock enforced by policy at five minutes across the fleet.

#### A.7.9 Security of assets off-premises

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Assets off premises are protected. |
| **Method** | Technical verification; record review of losses |
| **Population** | 214 managed endpoints |
| **Sample** | Full fleet configuration; three loss reports in the period |

All 214 encrypted and enrolled. All three losses were reported within 24 hours and remotely wiped, two confirmed wiped and one wiped on next check-in after 6 days. No client data was held locally on any of the three.

#### A.7.10 Storage media

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Storage media are managed through their life cycle of acquisition, use, transportation and disposal. |
| **Method** | Record review of disposals |
| **Population** | Thirty-one devices disposed of in the period |
| **Sample** | All thirty-one |

Certificates of destruction held for all 31. Cryptographic erasure evidenced for the cloud volumes decommissioned with two closed engagements.

#### A.7.14 Secure disposal or re-use of equipment

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Items of equipment containing storage media are verified to ensure that sensitive data and licensed software have been removed or securely overwritten prior to disposal or reuse. |
| **Method** | Record review; interview with IT |
| **Population** | Thirty-one disposals and four repairs |
| **Sample** | All four repairs |

All four devices were wiped before release to the repair vendor, as P-13 requires on the basis that a repair vendor is not an approved processor.

#### A.5.29 Information security during disruption

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Information security is maintained at an appropriate level during disruption. |
| **Method** | Document review; exercise observation |
| **Population** | One continuity plan |
| **Sample** | One annual exercise observed |

The exercise scenario required degraded operation of the managed services platform. Access approval, release signing and session recording all remained in force during the exercise, and the one control that could not operate was suspended under a time-boxed CISO approval with a risk entry, as P-10 section 5 requires.

#### A.5.30 ICT readiness for business continuity

**Result: Conforms**

| | |
|---|---|
| **Requirement** | ICT readiness is planned, implemented, maintained and tested based on business continuity objectives and ICT continuity requirements. |
| **Method** | Document review; test record review |
| **Population** | Five services with stated objectives |
| **Sample** | All five |

Objectives are set with the business and with clients rather than by IT. The annual end-to-end recovery included the identity dependency, on the basis that restoring a service whose authentication is unavailable restores nothing.

#### A.8.13 Information backup

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Backup copies of information, software and systems are maintained and regularly tested in accordance with the agreed topic-specific policy on backup. |
| **Method** | Technical verification; restore test record review |
| **Population** | Four quarterly restore tests planned in 2026 |
| **Sample** | All four |

Immutability is enabled on every backup target with a retention lock that no operational credential can shorten, verified by attempting to shorten it. Three of four quarterly restore tests were completed with evidence. The Q3 test was not performed; it was deferred during the October incident and not rescheduled.

> **Auditor comment.** Three of four restore tests completed, the fourth deferred during an incident. P-10 permits deferral by up to two weeks with CISO approval and this deferral was approved, though it then ran past that window without being rescheduled. The shortfall is reported against objective OBJ-08 as 3 of 4 rather than graded as a nonconformity, since the control requires regular testing and three tests in a year with a documented approved deferral meets it. The auditor flagged the rescheduling gap to the IT Lead.

#### A.8.14 Redundancy of information processing facilities

**Result: Conforms**

| | |
|---|---|
| **Requirement** | Information processing facilities are implemented with redundancy sufficient to meet availability requirements. |
| **Method** | Document review; technical verification |
| **Population** | Five services with stated objectives |
| **Sample** | Managed services platform and the credential vault |

Both are deployed across availability zones with recovery objectives met in the annual test. Supplier concentration is recorded as a single point of failure where it cannot be removed, with the degraded mode documented.

## 4. Machine-readable version

`registers/audit-checklist.csv`
