#!/usr/bin/env python3
"""Generates the registers and the document register from the site's data files.

The .js data files under afraid-ai/ are the single source of truth. This script
emits the Markdown and CSV versions so they can never drift from the website.
Run: node tools/export_data.js > /tmp/kit.json && python3 tools/build_docs.py
Standard library only.
"""
import csv, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, 'afraid-ai', 'docs')

def load():
    out = subprocess.run(['node', os.path.join(HERE, 'export_data.js')],
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout)

def w(path, text):
    p = os.path.join(DOCS, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        f.write(text)
    return p

def wcsv(path, header, rows):
    p = os.path.join(DOCS, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', newline='') as f:
        c = csv.writer(f)
        c.writerow(header)
        c.writerows(rows)
    return p

HEAD = ("> **Fictional case study.** Afraid AI Ltd is an invented company. This document was written as a "
        "portfolio\n> artefact and describes no real organisation. Generated from the site data files by "
        "`tools/build_docs.py`;\n> do not edit by hand.\n\n")

def meta(doc, owner, approved, review, ref, related, cls='Internal'):
    return ("| | |\n|---|---|\n"
            f"| **Document** | {doc} |\n| **Owner** | {owner} |\n| **Approved by** | CISO |\n"
            f"| **Approved** | {approved} |\n| **Next review** | {review} |\n"
            f"| **Classification** | {cls} |\n| **ISO 27001 reference** | {ref} |\n"
            f"| **Related documents** | {related} |\n\n")

APPETITE = 9       # board appetite: residual 9 or below is accepted; see AAI-RSK-01
AS_AT = '2026-12-26'  # the date the ISMS was last reviewed. Registers are stated as at a
                      # date rather than against today, so the documents do not silently
                      # change meaning as time passes.


def band(score):
    if score <= 4: return 'Low'
    if score <= 9: return 'Medium'
    if score <= 14: return 'High'
    return 'Critical'


def assets(d):
    A = d['ASSETS']; M = d['ASSETMETA']
    rows = [[a['i'], a['n'], a['t'], a['z'], a['cls'], a['own'], a['cust'], a['loc'],
             a['ret'], ' '.join(a['risks']), a['ctl']] for a in A]
    wcsv('registers/asset-inventory.csv',
         ['id','asset','type','zone','classification','owner','custodian','location',
          'retention','risks','key_controls'], rows)

    by_cls = {}
    for a in A:
        by_cls[a['cls']] = by_cls.get(a['cls'], 0) + 1

    t = ["# AAI-RSK-02 Information Asset Inventory\n\n", HEAD,
         meta('AAI-RSK-02 Information Asset Inventory', 'CISO', '2026-11-18', '2027-02-15',
              'Clause 6.1.2, A.5.9, A.5.12',
              'AAI-RSK-03 Risk register; P-04 Asset Management and Classification'),
         "## 1. Basis\n\n", M['scope'], "\n\n", M['review'], "\n\n## 2. Classification scheme\n\n",
         M['scheme'], "\n\n### Assets by classification\n\n| Level | Assets |\n|---|---|\n"]
    for k in ['Restricted', 'Client confidential', 'Confidential', 'Internal']:
        if k in by_cls: t.append(f"| {k} | {by_cls[k]} |\n")
    t.append(f"| **Total** | **{len(A)}** |\n\n## 3. The inventory\n\n")

    for a in A:
        t.append(f"### {a['i']} {a['n']}\n\n")
        t.append("| | |\n|---|---|\n")
        t.append(f"| **Type** | {a['t']} |\n| **Zone** | {a['z']} |\n"
                 f"| **Classification** | {a['cls']} |\n| **Owner** | {a['own']} |\n"
                 f"| **Custodian** | {a['cust']} |\n| **Location** | {a['loc']} |\n"
                 f"| **Retention** | {a['ret']} |\n| **Risks** | {', '.join(a['risks'])} |\n"
                 f"| **Key controls** | {a['ctl']} |\n\n")
        t.append(a['note'] + "\n\n")
    t.append("## 4. Machine-readable version\n\n`registers/asset-inventory.csv`\n")
    w('registers/AAI-RSK-02-asset-inventory.md', ''.join(t))


def risks(d):
    R = d['RISKS']; M = d['RISKMETA']
    rows = [[r['i'], r['cat'], r['t'], r['d'], '; '.join(r['dept']), r['own'],
             ' '.join(r['ass']), r['thr'], r['iL'], r['iI'], r['iL']*r['iI'],
             band(r['iL']*r['iI']), r['ctl'], r['tr'], r['rL'], r['rI'], r['rL']*r['rI'],
             band(r['rL']*r['rI']), r['act'], r['due'], r['st'], ' '.join(r['fnd']), r['rev']]
            for r in R]
    wcsv('registers/risk-register.csv',
         ['id','category','title','description','departments','owner','assets','threat',
          'inherent_likelihood','inherent_impact','inherent_score','inherent_rating',
          'controls','treatment','residual_likelihood','residual_impact','residual_score',
          'residual_rating','action','due','status','findings','last_reviewed'], rows)

    above = [r for r in R if r['rL']*r['rI'] > APPETITE]
    tr = {}
    for r in R: tr[r['tr'].split(' ')[0]] = tr.get(r['tr'].split(' ')[0], 0) + 1

    t = ["# AAI-RSK-03 Risk Register\n\n", HEAD,
         meta('AAI-RSK-03 Risk Register', 'CISO', '2026-11-18', '2027-02-15',
              'Clauses 6.1.2, 8.2', 'AAI-RSK-01 Methodology; AAI-RSK-04 Treatment plan'),
         "## 1. Method\n\n", M['method'], "\n\n**Appetite.** ", M['appetite'], "\n\n",
         "## 2. Summary\n\n",
         f"| | |\n|---|---|\n| Risks | {len(R)} |\n| Above appetite | {len(above)} |\n"]
    for k in ['Modify', 'Share', 'Retain', 'Avoid']:
        if k in tr: t.append(f"| Treated by {k} | {tr[k]} |\n")
    t.append("\n### Above appetite\n\n| Risk | Residual | Owner | Action | Due | Status |\n|---|---|---|---|---|---|\n")
    for r in sorted(above, key=lambda x: -(x['rL']*x['rI'])):
        t.append(f"| {r['i']} {r['t']} | {r['rL']*r['rI']} {band(r['rL']*r['rI'])} | {r['own']} "
                 f"| {r['act']} | {r['due']} | {r['st']} |\n")
    t.append("\n## 3. The register\n\n")
    for r in R:
        iS, rS = r['iL']*r['iI'], r['rL']*r['rI']
        t.append(f"### {r['i']} {r['t']}\n\n{r['d']}\n\n")
        t.append("| | |\n|---|---|\n")
        t.append(f"| **Category** | {r['cat']} |\n| **Owner** | {r['own']} |\n"
                 f"| **Departments** | {', '.join(r['dept'])} |\n| **Assets** | {', '.join(r['ass'])} |\n"
                 f"| **Threat** | {r['thr']} |\n"
                 f"| **Inherent** | {r['iL']} x {r['iI']} = **{iS}** {band(iS)} |\n"
                 f"| **Controls** | {r['ctl']} |\n| **Treatment** | {r['tr']} |\n"
                 f"| **Residual** | {r['rL']} x {r['rI']} = **{rS}** {band(rS)}"
                 f"{', above appetite' if rS > APPETITE else ''} |\n"
                 + f"| **Action** | {r['act']} |\n| **Due** | {r['due']} |\n| **Status** | {r['st']} |\n"
                 + (f"| **Audit findings** | {', '.join(r['fnd'])} |\n" if r['fnd'] else "")
                 + f"| **Last reviewed** | {r['rev']} |\n\n")
        if r.get('note'): t.append(r['note'] + "\n\n")
    t.append("## 4. Machine-readable version\n\n`registers/risk-register.csv`\n")
    w('registers/AAI-RSK-03-risk-register.md', ''.join(t))


def treatment(d):
    R = d['RISKS']
    open_act = [r for r in R if r['st'].lower() != 'closed']
    t = ["# AAI-RSK-04 Risk Treatment Plan and Risk Acceptance\n\n", HEAD,
         meta('AAI-RSK-04 Risk Treatment Plan', 'CISO', '2026-11-18', '2027-02-15',
              'Clauses 6.1.3, 8.3', 'AAI-RSK-03 Risk register; AAI-SOA-01 Statement of Applicability'),
         "## 1. Purpose\n\nClause 6.1.3 requires a treatment plan and clause 8.3 requires it to be "
         "implemented. This document holds, for every risk, the option chosen, the controls that deliver "
         "it, the owner, the date and the current state.\n\n",
         "## 2. Plan by treatment option\n\n"]
    for opt, head in [('Avoid', 'Avoid, stop doing the thing'),
                      ('Modify', 'Modify, mitigate with controls'),
                      ('Share', 'Share, transfer by contract or insurance'),
                      ('Retain', 'Retain, accept')]:
        sel = [r for r in R if r['tr'].startswith(opt)]
        if not sel: continue
        t.append(f"### {head} ({len(sel)})\n\n")
        t.append("| Risk | Residual | Owner | Controls | Action | Due | Status |\n|---|---|---|---|---|---|---|\n")
        for r in sel:
            rS = r['rL']*r['rI']
            t.append(f"| {r['i']} {r['t']} | {rS} | {r['own']} | {r['ctl']} | {r['act']} "
                     f"| {r['due']} | {r['st']} |\n")
        t.append("\n")
    t.append("## 3. Risk acceptance\n\n"
             "Residual risk within appetite, a score of 9 or below, is accepted by the risk owner at the "
             "quarterly review. Residual risk above appetite requires board acceptance with a date, or a "
             "plan that brings it within appetite.\n\n")
    above = [r for r in R if r['rL']*r['rI'] > APPETITE]
    t.append(f"### Above appetite, requiring board attention ({len(above)})\n\n")
    t.append("| Risk | Residual | Position |\n|---|---|---|\n")
    for r in sorted(above, key=lambda x: -(x['rL']*x['rI'])):
        t.append(f"| {r['i']} {r['t']} | {r['rL']*r['rI']} | Treatment plan in force, "
                 f"target {r['due']}, status {r['st']}. Not accepted. |\n")
    t.append("\nNone of the three is accepted. All carry a treatment plan. R-03 has passed its due date and "
             "is the subject of the major nonconformity NC-01, which is why it appears in the Q1 2027 "
             "management review as a standing item rather than as a report.\n\n")
    t.append(f"## 4. Open actions\n\n{len(open_act)} of {len(R)} risks carry an open action. "
             "Progress against due dates is reported quarterly under governance/metrics.md, objective "
             "OBJ-10.\n")
    w('registers/AAI-RSK-04-treatment-plan.md', ''.join(t))


def soa(d):
    C = d['CONTROLS']; P = d['POLICIES']; S = d['SOAMETA']
    rows = [[c['i'], c['n'], 'A.5 Organizational' if c['i'].startswith('5.') else
             'A.6 People' if c['i'].startswith('6.') else
             'A.7 Physical' if c['i'].startswith('7.') else 'A.8 Technological',
             'No' if c['s'] == 'na' else 'Yes', c['s'], c['o'], c['p'],
             ' '.join(c['r']), c['x'], c['e']] for c in C]
    wcsv('registers/statement-of-applicability.csv',
         ['control','title','theme','applicable','status','owner','governing_document',
          'risks_treated','implementation','evidence'], rows)

    counts = {}
    for c in C: counts[c['s']] = counts.get(c['s'], 0) + 1
    themes = {'A.5 Organizational': 0, 'A.6 People': 0, 'A.7 Physical': 0, 'A.8 Technological': 0}
    for c in C:
        k = ('A.5 Organizational' if c['i'].startswith('5.') else 'A.6 People'
             if c['i'].startswith('6.') else 'A.7 Physical' if c['i'].startswith('7.')
             else 'A.8 Technological')
        themes[k] += 1

    t = ["# AAI-SOA-01 Statement of Applicability\n\n", HEAD,
         meta('AAI-SOA-01 Statement of Applicability, version 1.2', 'CISO', '2026-11-18',
              '2027-11-18', 'Clause 6.1.3 d)',
              'AAI-RSK-03 Risk register; governance/soa-exclusions.md'),
         "## 1. Basis\n\n", S['note'], "\n\n"
         "The ISO/IEC 27001:2022 standard is not reproduced here. Annex A controls appear by number and "
         "title only, and every requirement is paraphrased.\n\n"
         "## 2. Status definitions\n\n| Status | Meaning |\n|---|---|\n"]
    for k, v in S['statuses'].items():
        t.append(f"| {k.title()} | {v} |\n")
    t.append("\n## 3. Summary\n\n| | |\n|---|---|\n")
    for k in ['impl', 'partial', 'temporary', 'inherited', 'na']:
        if k in counts: t.append(f"| {S['statuses'].get(k, k).split(',')[0][:40]} | {counts[k]} |\n")
    t.append(f"| **Total** | **{len(C)}** |\n\n| Theme | Controls |\n|---|---|\n")
    for k, v in themes.items(): t.append(f"| {k} | {v} |\n")
    t.append("\n## 4. Governing documents\n\n| Ref | Document |\n|---|---|\n")
    for k in sorted(P): t.append(f"| {k} | {P[k]} |\n")
    t.append("\n## 5. The Statement of Applicability\n\n")
    last = None
    for c in C:
        th = c['i'].split('.')[0]
        if th != last:
            names = {'5': 'A.5 Organizational controls', '6': 'A.6 People controls',
                     '7': 'A.7 Physical controls', '8': 'A.8 Technological controls'}
            t.append(f"### {names[th]}\n\n")
            last = th
        t.append(f"#### A.{c['i']} {c['n']}\n\n")
        t.append("| | |\n|---|---|\n")
        t.append(f"| **Applicable** | {'No' if c['s'] == 'na' else 'Yes'} |\n"
                 f"| **Status** | {c['s']} |\n| **Owner** | {c['o']} |\n"
                 f"| **Governing document** | {c['p']} |\n"
                 f"| **Risks treated** | {', '.join(c['r']) if c['r'] else 'None directly'} |\n"
                 f"| **Evidence** | {c['e']} |\n\n{c['x']}\n\n")
    t.append("## 6. Machine-readable version\n\n`registers/statement-of-applicability.csv`\n")
    w('registers/AAI-SOA-01-statement-of-applicability.md', ''.join(t))


def findings(d):
    F = d['FINDINGS']
    rows = [[f['r'], f['sev'], f['cl'], f['t'], f['audit'], f['date'], f['by'], f['pop'],
             f['sam'], f['ev'], f['f'], f['rc'], f['cor'], f['ca'], f['own'], f['due'],
             f['ver'], f['st']] for f in F]
    wcsv('registers/nonconformity-log.csv',
         ['ref','severity','clause_or_control','title','audit','date','auditor','population',
          'sample','evidence','finding','root_cause','correction','corrective_action','owner',
          'due','verification','status'], rows)

    for f in F:
        t = [f"# {f['r']} {f['t']}\n\n", HEAD,
             "| | |\n|---|---|\n"
             f"| **Reference** | {f['r']} |\n| **Grade** | {f['sev']} |\n"
             f"| **Clause or control** | {f['cl']} |\n| **Audit** | {f['audit']} |\n"
             f"| **Raised** | {f['date']} |\n| **Auditor** | {f['by']} |\n"
             f"| **Owner** | {f['own']} |\n| **Due** | {f['due']} |\n| **Status** | {f['st']} |\n\n",
             f"## Requirement\n\n{f['cl']}.\n\n",
             f"## Sampling\n\nPopulation: {f['pop']}\n\nSample: {f['sam']}\n\n",
             f"## Evidence examined\n\n{f['ev']}\n\n",
             f"## Finding\n\n{f['f']}\n\n",
             f"## Root cause\n\n{f['rc']}\n\n",
             f"## Correction\n\n{f['cor']}\n\n",
             f"## Corrective action\n\n{f['ca']}\n\n",
             f"## Verification\n\n{f['ver']}\n"]
        w(f"audit/findings/{f['r']}.md", ''.join(t))

    openf = [f for f in F if f['st'].lower() != 'closed']
    t = ["# AAI-AUD-04 Nonconformity and Corrective Action Log\n\n", HEAD,
         meta('AAI-AUD-04 Nonconformity and Corrective Action Log', 'CISO', '2026-11-18',
              '2027-02-15', 'Clause 10.2', 'AAI-AUD-03 Internal audit report'),
         f"## 1. Summary\n\n| | |\n|---|---|\n| Findings | {len(F)} |\n"
         f"| Open | {len(openf)} |\n| Closed | {len(F) - len(openf)} |\n"
         f"| Major | {len([f for f in F if f['sev'].lower() == 'major'])} |\n"
         f"| Minor | {len([f for f in F if f['sev'].lower() == 'minor'])} |\n"
         f"| Improvement | {len([f for f in F if 'improve' in f['sev'].lower() or f['r'].startswith('OFI')])} |\n\n",
         "## 2. The log\n\n| Ref | Grade | Clause or control | Finding | Owner | Due | Status |\n"
         "|---|---|---|---|---|---|---|\n"]
    for f in F:
        t.append(f"| [{f['r']}](findings/{f['r']}.md) | {f['sev']} | {f['cl']} | {f['t']} "
                 f"| {f['own']} | {f['due']} | {f['st']} |\n")
    t.append(f"\n## 3. Overdue, as at {AS_AT}\n\n")
    od = [f for f in F if f['st'].lower() != 'closed' and f['due'] < AS_AT]
    if od:
        t.append("| Ref | Due | Owner | Position |\n|---|---|---|---|\n")
        for f in od:
            t.append(f"| {f['r']} | {f['due']} | {f['own']} | Past due. Escalated to the Q1 2027 "
                     f"management review. |\n")
    else:
        t.append("None.\n")
    t.append("\n## 4. Effectiveness review\n\nClause 10.2 f) requires the effectiveness of each corrective "
             "action to be reviewed. Verification for each finding is recorded in its own file and is not "
             "marked complete on the strength of the action being performed; it requires evidence that the "
             "cause no longer produces the effect.\n\n"
             "## 5. Machine-readable version\n\n`registers/nonconformity-log.csv`\n")
    w('audit/AAI-AUD-04-nonconformity-log.md', ''.join(t))


def register(d):
    """The document register, clause 7.5."""
    import re
    rows, seen = [], []
    for sub, kind in [('isms', 'ISMS core'), ('registers', 'Register'), ('policies', 'Policy'),
                      ('procedures', 'Procedure'), ('governance', 'Governance'),
                      ('architecture', 'Architecture'), ('audit', 'Audit')]:
        base = os.path.join(DOCS, sub)
        if not os.path.isdir(base): continue
        for dirpath, _, files in os.walk(base):
            for fn in sorted(files):
                if not fn.endswith('.md'): continue
                p = os.path.join(dirpath, fn)
                rel = os.path.relpath(p, DOCS)
                txt = open(p).read()
                title = txt.split('\n', 1)[0].lstrip('# ').strip()
                def grab(label):
                    m = re.search(r'\|\s*\*\*' + label + r'\*\*\s*\|\s*([^|]*?)\s*\|', txt)
                    return m.group(1).strip() if m else ''
                rows.append([rel, kind, title, grab('Owner'), grab('Approved by'),
                             grab('Approved'), grab('Next review'),
                             grab('Classification') or 'Internal'])
                seen.append(rel)
    wcsv('document-register.csv',
         ['path','type','title','owner','approved_by','approved','next_review','classification'], rows)

    t = ["# Document Register\n\n", HEAD,
         meta('Document Register', 'CISO', '2026-11-18', '2027-02-15', 'Clause 7.5',
              'All controlled documents'),
         "## 1. Purpose\n\nClause 7.5 requires documented information to be identified, approved, "
         "available and controlled. This register lists every controlled document in the ISMS with its "
         "owner, approval and review date. It is generated from the documents themselves, so a document "
         "that exists and is not listed here is not possible, and a listed document that does not exist "
         "fails the validator.\n\n",
         f"## 2. Register, {len(rows)} documents\n\n",
         "| Document | Type | Owner | Approved | Next review | Classification |\n|---|---|---|---|---|---|\n"]
    for r in rows:
        t.append(f"| [{r[2]}]({r[0]}) | {r[1]} | {r[3]} | {r[5]} | {r[6]} | {r[7]} |\n")
    t.append("\n## 3. Control of documents\n\nDocuments are version controlled in git. A change requires a "
             "pull request, review by the document owner, and a passing validator run. The approval date in "
             "each document is the date the board or the CISO approved its current content, not the date of "
             "the last commit.\n\n"
             "## 4. Machine-readable version\n\n`document-register.csv`\n")
    w('document-register.md', ''.join(t))
    return len(rows)




# ---------------------------------------------------------------- audit set

def programme(d):
    P = d['PROGRAMME']; F = d['FINDINGS']
    fby = {f['r']: f for f in F}
    t = ["# AAI-AUD-01 Internal Audit Programme and Audit Plans\n\n", HEAD,
         meta('AAI-AUD-01 Internal Audit Programme', 'Internal Audit', '2026-01-20',
              '2027-01-20', 'Clause 9.2.1, 9.2.2; ISO 19011',
              'AAI-AUD-02 Completed checklist; AAI-AUD-03 Audit report'),
         "## 1. Purpose\n\nClause 9.2 requires internal audits at planned intervals under a programme that "
         "takes account of the importance of the processes concerned and the results of previous audits. "
         "This document is that programme, together with the plan for each audit in it.\n\n"
         "## 2. Why six audits rather than one\n\nA single annual audit of a nine-month-old ISMS would "
         "test most controls at a point when they had barely operated, and would report findings up to "
         "twelve months after the condition arose. Afraid AI therefore runs six themed audits a year, each "
         "scoped to a part of the ISMS and timed close to when that part is actually being exercised. The "
         "cost is more audit overhead; the benefit is that NC-01 was raised in April rather than in "
         "December, and that the Statement of Applicability was substantively tested in June rather than "
         "taken on trust until the certification audit.\n\n"
         "## 3. Weighting\n\nScopes are weighted by consequence rather than spread evenly across Annex A. "
         "The engagement lifecycle and the build zone receive the most attention because a failure in "
         "either reaches a client directly. Physical controls, which are mostly inherited, receive the "
         "least.\n\n"
         "## 4. Criteria\n\nISO/IEC 27001:2022 clauses 4 to 10 and the controls of Annex A as recorded in "
         "the Statement of Applicability, together with Afraid AI's own policies and procedures and the "
         "contractual obligations in the legal register. A control that meets the standard but breaches a "
         "client contract is a finding.\n\n"
         "## 5. Method\n\nConducted in accordance with ISO 19011. Methods used across the programme are "
         "document review, interview, observation, record sampling, re-performance and technical "
         "verification. Where a control can be tested rather than described, it is tested: a blocking rule "
         "is verified by attempting the thing it should block.\n\n"
         "## 6. Independence\n\nThe auditor holds no operational responsibility in any area audited in the "
         "2026 programme, and the declaration is recorded in AAI-AUD-03. The security function itself is "
         "scheduled for audit in 2027 by an external auditor, because internal independence for that scope "
         "is not achievable in a company of this size. Stating the limitation is preferred to claiming an "
         "independence that does not exist.\n\n"
         "## 7. The 2026 programme\n\n"
         "| Audit | Month | Theme | Findings |\n|---|---|---|---|\n"]
    for a in P:
        t.append(f"| {a['r']} | {a['m']} 2026 | {a['t']} | {', '.join(a['fnd']) if a['fnd'] else 'None'} |\n")
    t.append("\n## 8. Audit plans\n\n")
    for a in P:
        sel = [c for c in d['CHECKLIST'] if c['a'] == a['r']]
        ncs = [c for c in sel if c['res'] in ('nc', 'ofi')]
        t.append(f"### {a['r']} {a['t']}, {a['m']} 2026\n\n")
        t.append("| | |\n|---|---|\n")
        t.append(f"| **Scope** | {a['sc']} |\n"
                 f"| **Checklist lines** | {len(sel)} |\n"
                 f"| **Findings raised** | {', '.join(a['fnd']) if a['fnd'] else 'None'} |\n"
                 f"| **Graded results** | {len(ncs)} of {len(sel)} lines carried a finding |\n\n")
        if a['fnd']:
            t.append("| Finding | Grade | Clause or control | Status |\n|---|---|---|---|\n")
            for r in a['fnd']:
                f = fby[r]
                t.append(f"| [{r}](findings/{r}.md) | {f['sev']} | {f['cl']} | {f['st']} |\n")
            t.append("\n")
    t.append("## 9. The 2027 and 2028 programme\n\n"
             "The same six themes recur, with two changes. The security function and the ISMS governance "
             "process are audited by an external auditor in Q2 2027 for the independence reason above. "
             "Follow-up of the 2026 findings is a standing scope item in every 2027 audit rather than a "
             "separate exercise, since seven of the nine remain open and the effectiveness of their "
             "corrective actions is the single most important thing to test.\n")
    w('audit/AAI-AUD-01-programme.md', ''.join(t))


def checklist(d):
    C = d['CHECKLIST']; P = d['PROGRAMME']; CT = {c['i']: c for c in d['CONTROLS']}
    rows = [[c['a'], c['k'], c['ref'],
             c.get('t') or CT.get(c['ref'], {}).get('n', ''),
             c['req'], c['m'], c['pop'], c['s'], c['ev'], c['res'], c.get('f', ''),
             c.get('c', '')] for c in C]
    wcsv('registers/audit-checklist.csv',
         ['audit','kind','clause_or_control','title','requirement','method','population',
          'sample','evidence_examined','result','finding','auditor_comment'], rows)

    res = {}
    for c in C: res[c['res']] = res.get(c['res'], 0) + 1

    t = ["# AAI-AUD-02 Completed Internal Audit Checklist\n\n", HEAD,
         meta('AAI-AUD-02 Completed Internal Audit Checklist', 'Internal Audit', '2026-12-15',
              '2027-12-15', 'Clause 9.2; ISO 19011', 'AAI-AUD-01 Programme; AAI-AUD-03 Report'),
         "## 1. How to read this\n\nEach line records one requirement, the method used to test it, the "
         "population and the sample drawn from it, the evidence actually examined, and the result. Where "
         "the result is a nonconformity the finding reference is given and the full finding is in "
         "`findings/`.\n\n"
         "Some lines carry an auditor comment. A comment is something observed that did not meet the "
         "threshold for a graded finding, and it is deliberately not counted as one. Recording them keeps "
         "the audit trail honest without inflating the finding count, and several of them explain why a "
         "later audit found something this one did not.\n\n"
         "The ISO/IEC 27001:2022 standard is not reproduced here. Requirements are paraphrased and Annex A "
         "controls appear by number and title only.\n\n"
         f"## 2. Coverage\n\n| | |\n|---|---|\n| Checklist lines | {len(C)} |\n"
         f"| Conforms | {res.get('conforms', 0)} |\n"
         f"| Nonconformity | {res.get('nc', 0)} |\n"
         f"| Improvement | {res.get('ofi', 0)} |\n"
         f"| Lines carrying an auditor comment | {len([c for c in C if c.get('c')])} |\n\n"
         "A nonconformity count above the number of findings is expected: one finding can be raised "
         "against more than one requirement. NC-01 is raised against both A.5.18 and A.6.5, NC-03 against "
         "A.5.19, A.5.21 and A.6.6, NC-04 against A.8.33 and A.8.11, and NC-06 against clause 6.1.3 and "
         "A.8.28.\n\n"
         "| Audit | Lines |\n|---|---|\n"]
    for a in P:
        t.append(f"| {a['r']} {a['t']} | {len([c for c in C if c['a'] == a['r']])} |\n")
    t.append("\n## 3. The checklist\n\n")
    for a in P:
        sel = [c for c in C if c['a'] == a['r']]
        if not sel: continue
        t.append(f"### {a['r']} {a['t']}, {a['m']} 2026\n\n")
        t.append(f"*Scope: {a['sc']}*\n\n")
        for c in sel:
            label = (f"Clause {c['ref']} {c.get('t', '')}" if c['k'] == 'clause'
                     else f"A.{c['ref']} {CT.get(c['ref'], {}).get('n', '')}")
            badge = {'conforms': 'Conforms', 'nc': f"Nonconformity {c.get('f', '')}",
                     'ofi': f"Improvement {c.get('f', '')}"}[c['res']]
            t.append(f"#### {label}\n\n")
            t.append(f"**Result: {badge}**\n\n")
            t.append("| | |\n|---|---|\n")
            t.append(f"| **Requirement** | {c['req']} |\n| **Method** | {c['m']} |\n"
                     f"| **Population** | {c['pop']} |\n| **Sample** | {c['s']} |\n\n")
            t.append(f"{c['ev']}\n\n")
            if c.get('c'):
                t.append(f"> **Auditor comment.** {c['c']}\n\n")
    t.append("## 4. Machine-readable version\n\n`registers/audit-checklist.csv`\n")
    w('audit/AAI-AUD-02-checklist.md', ''.join(t))


def report(d):
    F = d['FINDINGS']; P = d['PROGRAMME']; C = d['CHECKLIST']
    major = [f for f in F if f['sev'].lower() == 'major']
    minor = [f for f in F if f['sev'].lower() == 'minor']
    ofi = [f for f in F if f['r'].startswith('OFI')]
    openf = [f for f in F if f['st'].lower() != 'closed']
    overdue = [f for f in openf if f['due'] < AS_AT]

    t = ["# AAI-AUD-03 Internal Audit Report, 2026 Programme\n\n", HEAD,
         meta('AAI-AUD-03 Internal Audit Report', 'Internal Audit', '2026-12-15',
              '2027-12-15', 'Clause 9.2.2', 'AAI-AUD-01 Programme; AAI-AUD-02 Checklist; '
              'AAI-AUD-04 Nonconformity log'),
         "## 1. Audit identification\n\n| | |\n|---|---|\n"
         "| **Audits** | IA-01 to IA-06, the 2026 programme |\n"
         "| **Period** | February to December 2026 |\n"
         "| **Auditee** | Afraid AI Ltd, whole ISMS scope |\n"
         "| **Criteria** | ISO/IEC 27001:2022 clauses 4 to 10 and Annex A as recorded in AAI-SOA-01 v1.2, "
         "Afraid AI policies and procedures, and the contractual obligations in the legal register |\n"
         "| **Method** | ISO 19011. Document review, interview, observation, record sampling, "
         "re-performance and technical verification |\n"
         f"| **Checklist lines** | {len(C)}, recorded in AAI-AUD-02 |\n"
         "| **Report date** | 15 December 2026 |\n\n"
         "## 2. Independence\n\nThe auditor holds no operational responsibility in any area audited in this "
         "programme and had no part in designing, implementing or operating the controls tested. The "
         "security function itself and the ISMS governance process were not audited in 2026 for that "
         "reason, and are scheduled for external audit in Q2 2027. This is a stated limitation of the "
         "programme's coverage, not an omission.\n\n"
         "## 3. Opinion\n\nThe ISMS is established and is operating. Its design is sound and, in the areas "
         "that matter most for an IT consultancy, better than the standard requires: the zone and gate "
         "architecture makes the worst outcomes structurally difficult rather than procedurally "
         "discouraged, control ownership genuinely sits with the business, and the Statement of "
         "Applicability distinguishes Partial and Temporary from Implemented instead of rounding "
         "everything up.\n\n"
         "It is not yet ready for certification. Two things stand in the way. The first is NC-01: client "
         "side access revocation is requested but not confirmed, which means the company cannot currently "
         "demonstrate that access to client systems ends when an engagement or an employment does. That is "
         "the single most important claim an IT consultancy makes about itself. The second is the rate at "
         "which findings are being closed. Seven of nine remain open and two are past due, which is a "
         "performance problem in the improvement process rather than in any individual control, and it is "
         "the reason objective OBJ-10 reports 22 per cent.\n\n"
         "A recurring pattern across the programme is worth naming: where a control failed, the cause was "
         "usually that associates and subcontractors sit outside processes driven from the HR system. "
         "NC-03 and NC-08 are both instances of it, and the single associate policy acknowledgement "
         "missing at clause 5.2 is a third, smaller one. Treating each as a separate corrective action "
         "would fix the symptoms. The programme recommends that the engagement register, which already "
         "holds every person with client access regardless of contract type, becomes the authoritative "
         "source for every people control rather than only for access.\n\n"
         f"## 4. Findings\n\n| | |\n|---|---|\n| Major nonconformities | {len(major)} |\n"
         f"| Minor nonconformities | {len(minor)} |\n| Opportunities for improvement | {len(ofi)} |\n"
         f"| **Total** | **{len(F)}** |\n| Open | {len(openf)} |\n| Closed | {len(F) - len(openf)} |\n"
         f"| Past due, as at {AS_AT} | {len(overdue)} |\n\n"
         "### 4.1 Major nonconformities\n\n"]
    for f in major:
        t.append(f"#### {f['r']} {f['t']}\n\n")
        t.append(f"**{f['cl']}. Raised {f['date']} in {f['audit']}. Owner {f['own']}. "
                 f"Due {f['due']}. Status {f['st']}.**\n\n")
        t.append(f"*Requirement.* {f['cl']}.\n\n*Sample.* {f['sam']} from a population of "
                 f"{f['pop']}.\n\n*Finding.* {f['f']}\n\n*Root cause.* {f['rc']}\n\n"
                 f"*Why major.* ")
        t.append("A major nonconformity is a failure that creates a significant doubt that the ISMS can "
                 "achieve its intended outcomes, or the absence of a required process. "
                 if f['r'] == 'NC-02' else
                 "A major nonconformity is a failure that creates a significant doubt that the ISMS can "
                 "achieve its intended outcomes. ")
        t.append(("No management review had been held at all, which is the absence of a required process "
                  "rather than a weakness in one.\n\n" if f['r'] == 'NC-02' else
                  "Access to client production systems persisting after an engagement ends defeats the "
                  "purpose of the access model, and was confirmed to have actually occurred rather than "
                  "merely being possible.\n\n"))
        t.append(f"Full detail: [{f['r']}](findings/{f['r']}.md)\n\n")
    t.append("### 4.2 Minor nonconformities\n\n| Ref | Clause or control | Finding | Owner | Due | Status |\n"
             "|---|---|---|---|---|---|\n")
    for f in minor:
        t.append(f"| [{f['r']}](findings/{f['r']}.md) | {f['cl']} | {f['t']} | {f['own']} "
                 f"| {f['due']} | {f['st']} |\n")
    t.append("\n### 4.3 Opportunities for improvement\n\n")
    for f in ofi:
        t.append(f"**[{f['r']}](findings/{f['r']}.md), {f['cl']}.** {f['f']}\n\n")
    t.append("## 5. Positive findings\n\nClause 9.2.2 requires results to be reported, which includes what "
             "was found to be working. The following were tested and held:\n\n"
             "- Control owners outside the security function could state their own obligations without "
             "prompting, which is what makes a five-person function viable at 200 staff.\n"
             "- Cross-engagement access in the delivery zone failed at the encryption key boundary rather "
             "than at application authorisation, tested from four accounts.\n"
             "- The secret scanning block was verified by committing a synthetic credential, which was "
             "blocked.\n"
             "- Gate C approval was followed during the one S1 incident of the year, at the point where "
             "bypassing it would have been most convenient.\n"
             "- Backup retention locks could not be shortened by an operational credential, tested by "
             "attempting it.\n"
             "- Two requests for consumer AI tooling were refused at procurement on contractual terms, with "
             "the refusals recorded.\n\n"
             "## 6. Scope limitations\n\nThe security function and ISMS governance were not audited, for the "
             "independence reason at section 2. At IA-01 the competence sample was drawn from the HR system "
             "and therefore contained no associates; the limitation was recorded at the time and the "
             "condition was found at IA-06 once the sampling frame changed. At IA-01 the Statement of "
             "Applicability was reviewed as a document and not tested against operating evidence; that test "
             "happened at IA-03 and produced NC-06. Both are recorded because a checklist line marked "
             "Conforms is only as strong as the method behind it.\n\n"
             "## 7. Conclusion and next steps\n\n"
             "1. Close NC-01. It is the gating item for certification and it is past due.\n"
             "2. Make the engagement register the authoritative source for every people control, which "
             "addresses the common cause behind NC-03, NC-08 and the clause 5.2 comment.\n"
             "3. Bring corrective action closure rates to target. The Q1 2027 management review should "
             "treat OBJ-10 as its principal agenda item rather than as a report.\n"
             "4. Re-test the two Statement of Applicability statuses corrected after NC-06, to confirm the "
             "correction holds.\n"
             "5. Proceed to stage 1 certification in Q2 2027 only once item 1 is verified effective, not "
             "merely actioned.\n\n"
             "## 8. Distribution\n\nCEO, CISO, the board, and each finding owner. Available to the "
             "certification body and, on request under their contracts, to clients.\n")
    w('audit/AAI-AUD-03-report.md', ''.join(t))

if __name__ == '__main__':
    d = load()
    assets(d); risks(d); treatment(d); soa(d); findings(d)
    programme(d); checklist(d); report(d)
    n = register(d)
    print("built: asset inventory, risk register, treatment plan, SoA, audit programme, "
          "completed checklist (%d lines), audit report, %d findings, NC log, "
          "document register (%d documents)" % (len(d['CHECKLIST']), len(d['FINDINGS']), n))
