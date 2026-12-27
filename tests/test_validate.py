#!/usr/bin/env python3
"""Tests that tools/validate.py actually catches the things it claims to catch.

A validator that always passes is worse than no validator, because it produces
false confidence. Each case below copies the kit to a temporary directory,
introduces one defect, and asserts that the validator fails with the expected
message. Standard library only.

    python3 tests/test_validate.py
"""
import os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def run_validator(root):
    out = subprocess.run([sys.executable, '-I', os.path.join(root, 'tools', 'validate.py')],
                         capture_output=True, text=True, cwd=root)
    return out.returncode, out.stdout + out.stderr


def kit_copy(tmp):
    root = os.path.join(tmp, 'kit')
    os.makedirs(root)
    shutil.copytree(os.path.join(ROOT, 'afraid-ai'), os.path.join(root, 'afraid-ai'))
    shutil.copytree(os.path.join(ROOT, 'tools'), os.path.join(root, 'tools'))
    return root


def edit(root, rel, old, new, count=1):
    p = os.path.join(root, rel)
    t = open(p).read()
    assert old in t, f'fixture text not found in {rel}: {old[:60]!r}'
    open(p, 'w').write(t.replace(old, new, count))


CASES = []


def case(name, expect):
    def deco(fn):
        CASES.append((name, expect, fn))
        return fn
    return deco


@case('a control removed from the Statement of Applicability',
      'must hold 93 controls')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'controls-data.js')
    t = open(p).read()
    m = re.search(r'\n\{i:"8\.34",.*?\},?\n', t, re.S)
    open(p, 'w').write(t[:m.start()] + '\n' + t[m.end():])


@case('a residual score higher than the inherent score',
      'residual 25 exceeds inherent')
def _(root):
    edit(root, 'afraid-ai/risk-data.js', 'i:"R-01"', 'i:"R-01"')
    p = os.path.join(root, 'afraid-ai', 'risk-data.js')
    t = open(p).read()
    m = re.search(r'(\{i:"R-01",.*?rL:)(\d+)(,rI:)(\d+)', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + '5' + m.group(3) + '5' + t[m.end():])


@case('a risk above appetite marked as accepted',
      'cannot be Retained without board acceptance')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'risk-data.js')
    t = open(p).read()
    m = re.search(r'(\{i:"R-03",.*?tr:")([^"]+)(")', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + 'Retain (accept)' + m.group(3) + t[m.end():])


@case('a risk pointing at an asset that does not exist',
      'references asset A-99 which does not exist')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'risk-data.js')
    t = open(p).read()
    m = re.search(r'(\{i:"R-01",.*?ass:\[")([^"]+)', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + 'A-99' + t[m.end():])


@case('a control naming a risk that does not exist',
      'links to risk R-99 which does not exist')
def _(root):
    edit(root, 'afraid-ai/controls-data.js', 'o:"CISO",r:[]}', 'o:"CISO",r:["R-99"]}')


@case('an audit finding with no root cause',
      'no root cause, which clause 10.2 requires')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'audit-data.js')
    t = open(p).read()
    m = re.search(r'(\{r:"NC-01",.*?rc:")([^"]+)(")', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + m.group(3) + t[m.end():])


@case('a root cause that states a symptom rather than a cause',
      'states a symptom rather than a cause')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'audit-data.js')
    t = open(p).read()
    m = re.search(r'(\{r:"NC-01",.*?rc:")([^"]+)(")', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + 'Human error by the engagement lead.'
                       + m.group(3) + t[m.end():])


@case('a checklist line graded as a nonconformity with no finding attached',
      'does not exist')
def _(root):
    edit(root, 'afraid-ai/checklist-data.js', 'res:"nc",f:"NC-02"', 'res:"nc",f:"NC-77"')


@case('a checklist line citing a finding that does not cover that control',
      'does not list A.8.14 among its clauses or controls')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'checklist-data.js')
    t = open(p).read()
    m = re.search(r'(\{a:"IA-06",k:"control",ref:"8\.14",.*?res:")conforms(")', t, re.S)
    assert m, 'fixture line for A.8.14 not found'
    open(p, 'w').write(t[:m.start()] + m.group(1) + 'nc' + m.group(2) + ',f:"NC-05"' + t[m.end():])


@case('a published headline figure that disagrees with the data',
      'the published figure for')
def _(root):
    edit(root, 'afraid-ai/audit-data.js', 'risks:25', 'risks:24')


@case('an em dash in the data', 'em dash or en dash found in')
def _(root):
    edit(root, 'afraid-ai/risk-data.js', 'window.RISKS', 'window.RISKS /* \u2014 */')


@case('a control owned by a role that is not in the RACI',
      'is not a role in the RACI')
def _(root):
    edit(root, 'afraid-ai/controls-data.js', 'o:"CISO"', 'o:"Head of Vibes"', 1)


@case('a Statement of Applicability citing a policy that does not exist',
      'docs/policies/P-99.md does not exist')
def _(root):
    edit(root, 'afraid-ai/controls-data.js', 'p:"P-04"', 'p:"P-99"', 1)


@case('a control recorded as partial with no justification for it',
      'not justified in governance/soa-exclusions.md')
def _(root):
    edit(root, 'afraid-ai/docs/governance/soa-exclusions.md',
         '| A.5.13 | Labelling is applied', '| A.5.99 | Labelling is applied')


@case('a department headcount that does not sum to the stated size',
      'department headcount sums to')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'risk-data.js')
    t = open(p).read()
    m = re.search(r'(\{n:"Consulting Delivery",h:)(\d+)', t)
    open(p, 'w').write(t[:m.start()] + m.group(1) + '61' + t[m.end():])


@case('a finding with no file of its own',
      'has no file at docs/audit/findings')
def _(root):
    os.remove(os.path.join(root, 'afraid-ai', 'docs', 'audit', 'findings', 'NC-05.md'))


@case('a document that is not in the document register',
      'is not in the document register')
def _(root):
    open(os.path.join(root, 'afraid-ai', 'docs', 'policies', 'P-99.md'), 'w').write(
        '# P-99 Untracked\n\n> **Fictional case study.**\n\n| **Owner** | CISO |\n'
        '| **Next review** | 2027-01-01 |\n')


@case('the document register listing a document that has been deleted',
      'which does not exist')
def _(root):
    os.remove(os.path.join(root, 'afraid-ai', 'docs', 'procedures', 'PR-07.md'))


@case('an asset with no retention rule',
      'no retention rule, which P-04 section 6 requires')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'asset-data.js')
    t = open(p).read()
    m = re.search(r'(\{i:"A-01",.*?ret:")([^"]+)(")', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + m.group(3) + t[m.end():])


@case('a risk treated by a control the Statement of Applicability excludes',
      'records as not applicable')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'risk-data.js')
    t = open(p).read()
    m = re.search(r'(\{i:"R-01",.*?ctl:")([^"]+)(")', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + 'A.7.6' + m.group(3) + t[m.end():])


@case('a completed risk action with a future due date',
      'status is complete but the due date is')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'risk-data.js')
    t = open(p).read()
    m = re.search(r'(\{i:"R-04",.*?due:")([^"]+)(")', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + '2027-06-30' + m.group(3) + t[m.end():])


@case('a risk labelled overdue whose action is not due yet',
      'status is overdue but the action is not due until')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'risk-data.js')
    t = open(p).read()
    m = re.search(r'(\{i:"R-03",.*?due:")([^"]+)(")', t, re.S)
    open(p, 'w').write(t[:m.start()] + m.group(1) + '2027-12-31' + m.group(3) + t[m.end():])


@case('a finding left open past its due date but not counted as overdue',
      'the published figure for overdue')
def _(root):
    edit(root, 'afraid-ai/audit-data.js', 'overdue:2', 'overdue:0')


@case('the page prose stating a control count the data does not support',
      'for the Annex A control count, the data holds 93')
def _(root):
    edit(root, 'afraid-ai/index.html', 'All 93 Annex A controls: status',
         'All 92 Annex A controls: status')


@case('the page prose stating the wrong number of open findings',
      'for the open finding count, the data holds 7')
def _(root):
    edit(root, 'afraid-ai/index.html', 'improvement opportunity, and seven still open',
         'improvement opportunity, and three still open')


@case('the metrics page states a miss count its Met column contradicts',
      'objectives were missed, the Met column shows')
def _(root):
    edit(root, 'afraid-ai/docs/governance/metrics.md',
         'Eight of ten objectives were missed', 'Four of ten objectives were missed')


@case('the metrics page states an open-findings count the data contradicts',
      'findings are open, the data holds')
def _(root):
    edit(root, 'afraid-ai/docs/governance/metrics.md',
         'seven of the nine findings raised', 'five of the nine findings raised')


@case('an objective flipped from missed to met without updating the prose',
      'objectives were missed, the Met column shows')
def _(root):
    p = os.path.join(root, 'afraid-ai', 'docs', 'governance', 'metrics.md')
    t = open(p).read()
    m = re.search(r'^\| OBJ-06 \|.*\| Yes \|$', t, re.M)
    assert m, 'OBJ-06 row not found'
    row = m.group(0)[:-len('| Yes |')] + '| No |'
    open(p, 'w').write(t[:m.start()] + row + t[m.end():])


def main():
    # the unmodified kit must pass, or every case below is meaningless
    code, out = run_validator(ROOT)
    if code != 0:
        print('FAIL: the unmodified kit does not pass the validator\n' + out)
        return 1
    print(f'baseline: the unmodified kit passes.\n')

    failures = 0
    for i, (name, expect, mutate) in enumerate(CASES, 1):
        with tempfile.TemporaryDirectory() as tmp:
            root = kit_copy(tmp)
            try:
                mutate(root)
            except Exception as e:
                print(f'{i:>2}. ERROR setting up: {name}: {e}')
                failures += 1
                continue
            code, out = run_validator(root)
            if code == 0:
                print(f'{i:>2}. NOT CAUGHT: {name}')
                failures += 1
            elif expect not in out:
                print(f'{i:>2}. WRONG MESSAGE: {name}\n    expected to see {expect!r}')
                failures += 1
            else:
                print(f'{i:>2}. caught: {name}')

    print()
    if failures:
        print(f'FAILED: {failures} of {len(CASES)} defects were not caught correctly.')
        return 1
    print(f'OK: all {len(CASES)} injected defects were caught.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
