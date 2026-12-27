#!/usr/bin/env python3
"""Consistency checks for the Afraid AI ISMS kit. Standard library only.

The .js data files under afraid-ai/ are the single source of truth for the website,
the registers and the generated documents. This script checks that they agree with
each other and with the documents on disk, so that a change to one cannot silently
contradict another.

    python3 tools/validate.py

Exit status 0 if every check passes, 1 otherwise.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AI   = os.path.join(ROOT, 'afraid-ai')
DOCS = os.path.join(AI, 'docs')

APPETITE = 9          # residual 9 or below is within appetite, per AAI-RSK-01
AS_AT = '2026-12-26'  # registers are stated as at this date, not against today
HEADCOUNT = 200       # per the company profile and AAI-ISMS-02
THEME_COUNTS = {'5': 37, '6': 8, '7': 14, '8': 34}   # ISO/IEC 27001:2022 Annex A
STATUSES = {'impl', 'partial', 'temporary', 'inherited', 'na'}
ROLES = {'CEO', 'CFO', 'CISO', 'IT Lead', 'Internal Audit', 'Legal and DPO', 'People Lead',
         'Security Operations', 'Head of Consulting Delivery', 'Head of Managed Services',
         'Head of Software Engineering'}
RISK_STATUS = {'complete', 'on-track', 'overdue'}
CLASSES = {'Restricted', 'Client confidential', 'Confidential', 'Internal'}

errors, checks = [], 0


def check(ok, msg):
    global checks
    checks += 1
    if not ok:
        errors.append(msg)
    return ok


def load():
    out = subprocess.run(['node', os.path.join(HERE, 'export_data.js')],
                         capture_output=True, text=True)
    if out.returncode != 0:
        print('FATAL: could not load the data files.\n' + out.stderr)
        sys.exit(1)
    return json.loads(out.stdout)


# --------------------------------------------------------------- 1. the SoA

def soa(d):
    C = d['CONTROLS']
    ids = [c['i'] for c in C]
    check(len(C) == 93, f'Annex A must hold 93 controls, found {len(C)}')
    check(len(set(ids)) == len(ids),
          f'duplicate control ids: {[i for i in set(ids) if ids.count(i) > 1]}')
    got = {}
    for c in C:
        got[c['i'].split('.')[0]] = got.get(c['i'].split('.')[0], 0) + 1
    for theme, n in THEME_COUNTS.items():
        check(got.get(theme) == n,
              f'theme A.{theme} must hold {n} controls, found {got.get(theme, 0)}')
    for c in C:
        check(c['s'] in STATUSES, f'{c["i"]}: unknown status {c["s"]!r}')
        check(c['o'] in ROLES, f'{c["i"]}: owner {c["o"]!r} is not a role in the RACI')
        check(bool(c['x'].strip()),
              f'{c["i"]}: no implementation statement, which clause 6.1.3 d) requires')
        check(bool(c['e'].strip()), f'{c["i"]}: no evidence reference')
        check(bool(c['n'].strip()), f'{c["i"]}: no title')
    # every non-Implemented control must be justified in soa-exclusions.md
    excl = os.path.join(DOCS, 'governance', 'soa-exclusions.md')
    if check(os.path.exists(excl), 'governance/soa-exclusions.md is missing'):
        text = open(excl).read()
        for c in C:
            if c['s'] != 'impl':
                check(f'A.{c["i"]} ' in text or f'| A.{c["i"]} ' in text,
                      f'A.{c["i"]} is recorded {c["s"]} but is not justified in '
                      f'governance/soa-exclusions.md, which clause 6.1.3 d) requires')


# ------------------------------------------------------------- 2. the risks

def risks(d):
    R = d['RISKS']
    ids = [r['i'] for r in R]
    cids = {c['i'] for c in d['CONTROLS']}
    aids = {a['i'] for a in d['ASSETS']}
    fids = {f['r'] for f in d['FINDINGS']}
    depts = {x['n'] for x in d['DEPTS']}

    check(len(set(ids)) == len(ids),
          f'duplicate risk ids: {[i for i in set(ids) if ids.count(i) > 1]}')
    total = sum(x['h'] for x in d['DEPTS'])
    check(total == HEADCOUNT,
          f'department headcount sums to {total}, the company profile says {HEADCOUNT}')

    for r in R:
        iS, rS = r['iL'] * r['iI'], r['rL'] * r['rI']
        for k in ('iL', 'iI', 'rL', 'rI'):
            check(1 <= r[k] <= 5, f'{r["i"]}: {k} is {r[k]}, outside the 1 to 5 scale')
        check(rS <= iS, f'{r["i"]}: residual {rS} exceeds inherent {iS}, '
                        f'which treatment cannot do')
        check(r['own'] in ROLES or r['own'] in {'CEO', 'CFO'},
              f'{r["i"]}: owner {r["own"]!r} is not a role in the RACI')
        check(r['st'] in RISK_STATUS, f'{r["i"]}: unknown status {r["st"]!r}')
        check(re.match(r'^(Modify|Share|Retain|Avoid)', r['tr']),
              f'{r["i"]}: treatment {r["tr"]!r} is not one of the four options in AAI-RSK-01')
        check(bool(r['cat'].strip()), f'{r["i"]}: no category')
        check(re.match(r'^\d{4}-\d{2}-\d{2}$', r['rev']),
              f'{r["i"]}: review date {r["rev"]!r} is not a date')
        if r['st'] == 'overdue':
            check(r['due'] < AS_AT,
                  f'{r["i"]}: status is overdue but the action is not due until {r["due"]}')
        elif r['st'] == 'on-track' and r['due'] != 'Complete':
            check(r['due'] >= AS_AT,
                  f'{r["i"]}: status is on-track but the action was due on {r["due"]}')
        if r['st'] == 'complete':
            check(r['due'] == 'Complete',
                  f'{r["i"]}: status is complete but the due date is {r["due"]!r}')
        else:
            check(re.match(r'^\d{4}-\d{2}-\d{2}$', r['due']),
                  f'{r["i"]}: due date {r["due"]!r} is not a date')
            check(r['due'] != 'Complete',
                  f'{r["i"]}: due date says Complete but the status is {r["st"]!r}')
        # appetite
        if rS > APPETITE:
            check(not r['tr'].startswith('Retain'),
                  f'{r["i"]}: residual {rS} is above the appetite of {APPETITE} and cannot '
                  f'be Retained without board acceptance')
            check(bool(r['act'].strip()),
                  f'{r["i"]}: residual {rS} is above appetite but has no action')
        # the extra rule in AAI-RSK-01 section 6
        if r['rI'] == 5:
            check(not r['tr'].startswith('Retain'),
                  f'{r["i"]}: residual impact is 5, which AAI-RSK-01 says may not be Retained')
        # references
        for a in r['ass']:
            check(a in aids, f'{r["i"]}: references asset {a} which does not exist')
        for f in r['fnd']:
            check(f in fids, f'{r["i"]}: references finding {f} which does not exist')
        for dp in r['dept']:
            check(dp in depts, f'{r["i"]}: references department {dp!r} which does not exist')
        for m in re.findall(r'A\.(\d+\.\d+)', r['ctl']):
            check(m in cids, f'{r["i"]}: names control A.{m} which is not in Annex A')
            if m in cids:
                st = [c for c in d['CONTROLS'] if c['i'] == m][0]['s']
                check(st != 'na', f'{r["i"]}: is treated by A.{m}, which the Statement of '
                                  f'Applicability records as not applicable')


# ------------------------------------- 3. risks and controls link both ways

def links(d):
    R = {r['i']: r for r in d['RISKS']}
    C = {c['i']: c for c in d['CONTROLS']}
    # The Statement of Applicability is the authoritative risk to control mapping. The risk
    # register's control column is a readable summary of the principal controls, so it may
    # name fewer controls than the SoA links. It may not name more: every control a risk
    # names must acknowledge that risk in the SoA.
    for c in d['CONTROLS']:
        for r in c['r']:
            check(r in R, f'A.{c["i"]}: links to risk {r} which does not exist')
    for r in d['RISKS']:
        for m in re.findall(r'A\.(\d+\.\d+)', r['ctl']):
            if m in C:
                check(r['i'] in C[m]['r'],
                      f'{r["i"]} names A.{m} among its controls, but A.{m} does not link '
                      f'back to {r["i"]}')
    unref = [r['i'] for r in d['RISKS']
             if not any(r['i'] in c['r'] for c in d['CONTROLS'])]
    check(not unref, f'risks treated by no control in the Statement of Applicability: {unref}')


# ------------------------------------------------------------- 4. the assets

def assets(d):
    A = d['ASSETS']
    rids = {r['i'] for r in d['RISKS']}
    zones = {k for k in d['ARCH']}
    ids = [a['i'] for a in A]
    check(len(set(ids)) == len(ids),
          f'duplicate asset ids: {[i for i in set(ids) if ids.count(i) > 1]}')
    for a in A:
        check(a['cls'] in CLASSES, f'{a["i"]}: unknown classification {a["cls"]!r}')
        check(a['own'] in ROLES, f'{a["i"]}: owner {a["own"]!r} is not a role in the RACI')
        check(bool(a['ret'].strip()),
              f'{a["i"]}: no retention rule, which P-04 section 6 requires')
        check(bool(a['cust'].strip()), f'{a["i"]}: no custodian')
        for r in a['risks']:
            check(r in rids, f'{a["i"]}: references risk {r} which does not exist')
            if r in rids:
                back = [x for x in d['RISKS'] if x['i'] == r][0]['ass']
                check(a['i'] in back,
                      f'{a["i"]} links to {r}, but {r} does not link back to {a["i"]}')
    norisk = [a['i'] for a in A if not a['risks']]
    check(not norisk, f'assets with no identified risk: {norisk}')
    noasset = [r['i'] for r in d['RISKS'] if not r['ass']]
    check(not noasset, f'risks affecting no asset: {noasset}')


# ------------------------------------------------------- 5. the audit set

def audit(d):
    F = d['FINDINGS']
    P = d['PROGRAMME']
    CL = d['CHECKLIST']
    cids = {c['i'] for c in d['CONTROLS']}
    rids = {r['i'] for r in d['RISKS']}
    refs = [f['r'] for f in F]
    check(len(set(refs)) == len(refs),
          f'duplicate finding refs: {[r for r in set(refs) if refs.count(r) > 1]}')

    for f in F:
        check(f['sev'].lower() in {'major', 'minor', 'ofi'},
              f'{f["r"]}: unknown grade {f["sev"]!r}')
        check(f['st'].lower() in {'open', 'closed'}, f'{f["r"]}: unknown status {f["st"]!r}')
        check(f['own'] in ROLES, f'{f["r"]}: owner {f["own"]!r} is not a role in the RACI')
        for k, label in [('rc', 'root cause'), ('cor', 'correction'),
                         ('ca', 'corrective action'), ('ver', 'verification'),
                         ('ev', 'evidence'), ('pop', 'population'), ('sam', 'sample')]:
            check(bool(f[k].strip()),
                  f'{f["r"]}: no {label}, which clause 10.2 requires')
        check(not re.match(r'^(human error|carelessness|lack of care)',
                           f['rc'].strip().lower()),
              f'{f["r"]}: root cause {f["rc"][:40]!r} states a symptom rather than a cause')
        for m in re.findall(r'A\.(\d+\.\d+)', f['cl']):
            check(m in cids, f'{f["r"]}: cites control A.{m} which is not in Annex A')
        for m in re.findall(r'[Cc]lause (\d+)', f['cl']):
            check(4 <= int(m) <= 10,
                  f'{f["r"]}: cites clause {m}, outside clauses 4 to 10')
        # a finding must be raised by an audit in the programme
        check(any(f['audit'].startswith(a['r']) for a in P),
              f'{f["r"]}: raised by {f["audit"]!r}, which is not in the audit programme')

    # programme and findings agree in both directions
    for a in P:
        for r in a['fnd']:
            check(r in refs, f'{a["r"]}: lists finding {r} which does not exist')
            if r in refs:
                f = [x for x in F if x['r'] == r][0]
                check(f['audit'].startswith(a['r']),
                      f'{a["r"]} lists {r}, but {r} says it was raised by {f["audit"]!r}')
    for f in F:
        a = [x for x in P if f['audit'].startswith(x['r'])]
        if a:
            check(f['r'] in a[0]['fnd'],
                  f'{f["r"]} says it was raised by {a[0]["r"]}, but {a[0]["r"]} does not '
                  f'list it')

    # the completed checklist
    check(bool(CL), 'the completed checklist is empty')
    seen = set()
    for c in CL:
        key = (c['a'], c['k'], c['ref'])
        check(key not in seen, f'{c["a"]}: duplicate checklist line for {c["ref"]}')
        seen.add(key)
        check(any(c['a'] == a['r'] for a in P),
              f'checklist line for {c["ref"]} cites audit {c["a"]}, not in the programme')
        check(c['res'] in {'conforms', 'nc', 'ofi'},
              f'{c["a"]} {c["ref"]}: unknown result {c["res"]!r}')
        for k, label in [('req', 'requirement'), ('m', 'method'), ('pop', 'population'),
                         ('s', 'sample'), ('ev', 'evidence examined')]:
            check(bool(c[k].strip()),
                  f'{c["a"]} {c["ref"]}: no {label}, so the result cannot be relied on')
        if c['k'] == 'control':
            check(c['ref'] in cids,
                  f'{c["a"]}: checklist line A.{c["ref"]} is not an Annex A control')
            if c['ref'] in cids:
                st = [x for x in d['CONTROLS'] if x['i'] == c['ref']][0]['s']
                if st == 'na':
                    check(c['res'] == 'conforms',
                          f'{c["a"]} A.{c["ref"]}: the control is excluded, so only a test of '
                          f'the exclusion itself can be recorded here')
        else:
            head = c['ref'].split('.')[0]
            check(head.isdigit() and 4 <= int(head) <= 10,
                  f'{c["a"]}: checklist clause {c["ref"]} is outside clauses 4 to 10')
            check(bool(c.get('t', '').strip()),
                  f'{c["a"]} clause {c["ref"]}: no clause title')
        # a graded line must name a real finding, and that finding must cite this requirement
        if c['res'] in ('nc', 'ofi'):
            f = c.get('f', '')
            if check(f in refs, f'{c["a"]} {c["ref"]}: result is {c["res"]} but finding '
                                f'{f!r} does not exist'):
                cl = [x for x in F if x['r'] == f][0]['cl']
                needle = f'A.{c["ref"]}' if c['k'] == 'control' else c['ref']
                check(needle in cl,
                      f'{c["a"]} {c["ref"]}: cites {f}, but {f} does not list {needle} '
                      f'among its clauses or controls')
        else:
            check(not c.get('f'),
                  f'{c["a"]} {c["ref"]}: result is conforms but a finding is attached')
    cited = {c.get('f') for c in CL if c.get('f')}
    missing = [f['r'] for f in F if f['r'] not in cited]
    check(not missing,
          f'findings raised but never recorded against a checklist line: {missing}')

    # the published counts
    S = d['AUDITSTATS']
    pairs = [('open', len([f for f in F if f['st'].lower() != 'closed'])),
             ('overdue', len([f for f in F if f['st'].lower() != 'closed'
                              and f['due'] < AS_AT])),
             ('closed', len([f for f in F if f['st'].lower() == 'closed'])),
             ('major', len([f for f in F if f['sev'].lower() == 'major'])),
             ('minor', len([f for f in F if f['sev'].lower() == 'minor'])),
             ('ofi', len([f for f in F if f['sev'].lower() == 'ofi'])),
             ('controls', len(d['CONTROLS'])),
             ('assets', len(d['ASSETS'])),
             ('risks', len(d['RISKS']))]
    for k, n in pairs:
        check(S.get(k) == n, f'the published figure for {k} is {S.get(k)}, the data holds {n}')


# ------------------------------------------- 6. documents referenced actually exist

def documents(d):
    POL = d['POLICIES']
    referenced = set()
    for c in d['CONTROLS']:
        for m in re.findall(r'(P-\d\d|PR-\d\d)', c['p']):
            referenced.add(m)
        for m in re.findall(r'docs/([a-z/]*[a-zA-Z0-9-]+\.md)', c['e']):
            referenced.add('path:' + m)
        for m in re.findall(r'(P-\d\d|PR-\d\d)', c['e']):
            referenced.add(m)
    # every governing-document reference must resolve to a name, or the panel prints
    # "undefined" beside the control. This was a live defect on 11 controls.
    for c in d['CONTROLS']:
        for tok in [x.strip() for x in c['p'].split(',') if x.strip()]:
            if tok.startswith('P-'):
                check(tok in POL,
                      f'A.{c["i"]}: governing document {tok} is not in the policy index, so '
                      f'the control panel would show no name for it')
            else:
                check(re.match(r'^(PR-\d\d|Clause [\d.]+)$', tok),
                      f'A.{c["i"]}: governing document {tok!r} is neither a policy, a '
                      f'procedure nor a clause reference')

    for ref in sorted(referenced):
        if ref.startswith('path:'):
            rel = ref[5:]
            check(os.path.exists(os.path.join(DOCS, rel)),
                  f'the Statement of Applicability cites docs/{rel}, which does not exist')
        else:
            sub = 'policies' if ref.startswith('P-') else 'procedures'
            check(os.path.exists(os.path.join(DOCS, sub, ref + '.md')),
                  f'the Statement of Applicability cites {ref}, but '
                  f'docs/{sub}/{ref}.md does not exist')
    for k in POL:
        check(os.path.exists(os.path.join(DOCS, 'policies', k + '.md')),
              f'the policy index lists {k}, but docs/policies/{k}.md does not exist')
    for fn in sorted(os.listdir(os.path.join(DOCS, 'policies'))):
        if fn.endswith('.md'):
            check(fn[:-3] in POL,
                  f'docs/policies/{fn} exists but is not in the policy index')
    # every finding has its own file
    for f in d['FINDINGS']:
        check(os.path.exists(os.path.join(DOCS, 'audit', 'findings', f['r'] + '.md')),
              f'{f["r"]} has no file at docs/audit/findings/{f["r"]}.md')
    # the document register matches what is on disk
    reg = os.path.join(DOCS, 'document-register.csv')
    if check(os.path.exists(reg), 'docs/document-register.csv is missing'):
        import csv as _csv
        listed = {row['path'] for row in _csv.DictReader(open(reg))}
        on_disk = set()
        for dirpath, _, files in os.walk(DOCS):
            for fn in files:
                if fn.endswith('.md') and fn != 'document-register.md' and fn != 'README.md':
                    on_disk.add(os.path.relpath(os.path.join(dirpath, fn), DOCS))
        for p in sorted(on_disk - listed):
            check(False, f'{p} exists but is not in the document register')
        for p in sorted(listed - on_disk):
            check(False, f'the document register lists {p}, which does not exist')
    # every document carries an owner and an approval date
    for dirpath, _, files in os.walk(DOCS):
        for fn in sorted(files):
            if not fn.endswith('.md') or fn == 'README.md':
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, DOCS)
            txt = open(p).read()
            if rel.startswith('audit/findings/'):
                check('**Status**' in txt, f'{rel}: no status')
                continue
            check('**Owner**' in txt, f'{rel}: no owner, which clause 7.5 requires')
            check('**Next review**' in txt, f'{rel}: no review date')
            check('Fictional case study' in txt,
                  f'{rel}: no fictional case study notice')
    # the objectives metrics page: the stated miss count must match the Met column.
    # metrics.md is hand written, so nothing else keeps its prose in step with its table.
    met_p = os.path.join(DOCS, 'governance', 'metrics.md')
    if check(os.path.exists(met_p), 'docs/governance/metrics.md is missing'):
        mt = open(met_p).read()
        marks = re.findall(r'^\|\s*(OBJ-\d\d)\s*\|.*\|\s*(Yes|No)\s*\|\s*$', mt, re.M)
        total, missed = len(marks), sum(1 for _, v in marks if v == 'No')
        check(total > 0, 'metrics.md: no objective rows carry a Met value')
        said = re.search(r'(\w+) of (\w+) objectives were missed', mt)
        if check(bool(said), 'metrics.md no longer states how many objectives were missed; '
                             'the check needs updating'):
            check(num(said.group(1)) == missed,
                  f'metrics.md says {said.group(1)} objectives were missed, '
                  f'the Met column shows {missed}')
            check(num(said.group(2)) == total,
                  f'metrics.md says there are {said.group(2)} objectives, '
                  f'the table holds {total}')
        open_f = [f for f in d['FINDINGS'] if f['st'] == 'open']
        said_open = re.search(r'(\w+) of the (\w+) findings raised[^.]*are still open', mt)
        if check(bool(said_open), 'metrics.md no longer states how many findings are open; '
                                  'the check needs updating'):
            check(num(said_open.group(1)) == len(open_f),
                  f'metrics.md says {said_open.group(1)} findings are open, '
                  f'the data holds {len(open_f)}')
            check(num(said_open.group(2)) == len(d['FINDINGS']),
                  f'metrics.md says {said_open.group(2)} findings were raised, '
                  f'the data holds {len(d["FINDINGS"])}')

    # architecture referenced by the site
    for k in d['ARCH']:
        for field in ('t', 'd', 'w', 'b', 'c'):
            check(bool(str(d['ARCH'][k].get(field, '')).strip()),
                  f'architecture entry {k}: field {field} is empty')


# ----------------------------------------------------- 7. house style

def style():
    bad = []
    for base in (AI,):
        for dirpath, _, files in os.walk(base):
            if '.git' in dirpath:
                continue
            for fn in files:
                if not (fn.endswith('.md') or fn.endswith('.js') or fn.endswith('.csv')):
                    continue
                p = os.path.join(dirpath, fn)
                txt = open(p, encoding='utf-8', errors='replace').read()
                if '\u2014' in txt or '\u2013' in txt:
                    bad.append(os.path.relpath(p, ROOT))
    check(not bad, f'em dash or en dash found in: {bad}')


# ------------------------------------------- 8. the page's own prose

WORDNUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7,
           'eight': 8, 'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12, 'fifteen': 15,
           'twenty': 20, 'twenty-one': 21, 'twenty-two': 22, 'twenty-five': 25,
           'seventy-one': 71, 'seventy-eight': 78, 'ninety-three': 93}


def num(word):
    w = word.lower()
    return int(w) if w.isdigit() else WORDNUM.get(w)


def page_claims(d):
    """The case study states figures in its own prose. Every one of those was wrong at
    least once after the rework, so each is checked against the data here."""
    p = os.path.join(AI, 'index.html')
    if not check(os.path.exists(p), 'afraid-ai/index.html is missing'):
        return
    h = open(p).read()
    h = re.sub(r'<script.*?</script>', '', h, flags=re.S)
    h = re.sub(r'<style.*?</style>', '', h, flags=re.S)
    text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))

    C, R, A, F = d['CONTROLS'], d['RISKS'], d['ASSETS'], d['FINDINGS']
    st = {}
    for c in C:
        st[c['s']] = st.get(c['s'], 0) + 1
    claims = [
        (r'All (\d+) Annex A controls', len(C), 'the Annex A control count'),
        (r'([\w-]+) are claimed as something less than implemented', len(C) - st['impl'],
         'the count of controls not fully implemented'),
        (r'less than implemented: ([\w-]+) partial', st['partial'], 'the partial count'),
        (r'partial, ([\w-]+) temporary', st['temporary'], 'the temporary count'),
        (r'temporary, ([\w-]+) inherited', st['inherited'], 'the inherited count'),
        (r'inherited from a provider and ([\w-]+) excluded', st['na'], 'the excluded count'),
        (r'Risk register ([\w-]+) risks assessed', len(R), 'the risk count'),
        (r'([\w-]+) findings raised across a rolling programme', len(F), 'the finding count'),
        (r'rolling programme of ([\w-]+) themed audits', len(d['PROGRAMME']), 'the audit count'),
        (r'([\w-]+) majors, (?:\w+) minors', len([f for f in F if f['sev'].lower() == 'major']),
         'the major count'),
        (r'majors, ([\w-]+) minors', len([f for f in F if f['sev'].lower() == 'minor']),
         'the minor count'),
        (r'improvement opportunity, and ([\w-]+) still open',
         len([f for f in F if f['st'].lower() != 'closed']), 'the open finding count'),
        (r'([\w-]+) requirements tested across', len(d['CHECKLIST']), 'the checklist line count'),
        (r'Assets ([\w-]+) groups', len(A), 'the asset group count'),
    ]
    for pattern, expected, label in claims:
        found = re.findall(pattern, text)
        if not check(found, f'the page no longer states {label}; the check needs updating'):
            continue
        # a figure often appears more than once, in the section picker and again in the
        # prose. Every occurrence has to agree, or the first one masks a wrong one later.
        for got in found:
            check(num(got) == expected,
                  f'the page says {got!r} for {label}, the data holds {expected}')


if __name__ == '__main__':
    d = load()
    soa(d); risks(d); links(d); assets(d); audit(d); documents(d); page_claims(d); style()
    if errors:
        print(f'FAILED: {len(errors)} problem(s) out of {checks} checks\n')
        for e in errors:
            print('  ' + e)
        sys.exit(1)
    print(f'OK: {checks} checks passed.')
    print(f'    {len(d["CONTROLS"])} controls, {len(d["RISKS"])} risks, '
          f'{len(d["ASSETS"])} assets, {len(d["FINDINGS"])} findings, '
          f'{len(d["CHECKLIST"])} checklist lines.')
