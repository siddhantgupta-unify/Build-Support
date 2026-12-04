# Usage: python3 -I gen_appendix.py <build-rules dir> <automation-review references dir> <ua skills dir>
import re, sys, json, os
B, R, UA = sys.argv[1:4]
named = ''.join(open(os.path.join(B,f)).read() for f in os.listdir(B) if f.endswith('.md') and 'APPENDIX' not in f)
# --- automation appendix from checks.md
sec = None; rows = []
for line in open(os.path.join(R,'checks.md')):
    m = re.match(r'^## (\d+\. .*)', line)
    if m: sec = m.group(1); continue
    m = re.match(r'^\| `([A-Z_0-9]+)` \| ([HML/]+) \|(.*)$', line)
    if not m: continue
    cells = [c.strip() for c in m.group(3).rstrip().rstrip('|').split('|')]
    if len(cells) < 3: continue
    what, keep, fix = cells[0], cells[1], cells[2]
    if keep.lower().startswith('as above') and rows: keep = rows[-1][4] + keep[len('as above'):]
    rows.append((sec, m.group(1), m.group(2), what, keep, fix))
miss = [r for r in rows if r[1] not in named]
sevord = {'H':0,'H/M':0,'H/L':0,'H/M/L':0,'M/H':1,'M':1,'M/L':1,'L/M':2,'L':2}
out = ["# Automation rules: appendix\n",
"Every `automation-review` engine rule that AUTOMATION-RULES.md does not name, generated from the skill's `checks.md`",
"(regenerate with `tools/gen_appendix.py` when the skill changes). Read it as a lookup table while building: before",
"you add a step of a kind listed here, check its rows. **Applies only if** is the condition under which the rule is",
"real; outside it, the rule does not apply. Severity: H = wrong results, data loss, security or failure at scale;",
"M = real cost or a likely bug; L = tidiness.\n"]
cur=None
for r in sorted(miss, key=lambda r:(rows.index(next(x for x in rows if x[0]==r[0])), sevord.get(r[2],1))):
    if r[0]!=cur:
        cur=r[0]; out.append(f"\n## {cur}\n\n| Sev | Rule | Problem | Applies only if | Fix |\n|---|---|---|---|---|")
    clean=lambda t: t.replace('\n',' ').strip()
    out.append(f"| {r[2]} | `{r[1]}` | {clean(r[3])} | {clean(r[4])} | {clean(r[5])} |")
open(os.path.join(B,'AUTOMATION-RULES-APPENDIX.md'),'w').write('\n'.join(out)+'\n')
print('automation appendix rows', len(miss), 'of', len(rows))
# --- app appendix from rules.json
d=json.load(open(os.path.join(UA,'app-best-practices','rules.json')))
areas={a.get('id',a.get('key')):a for a in d.get('areas',[])} if isinstance(d.get('areas'),list) else d.get('areas',{})
def write(fname, title, pred):
    rs=[x for x in d['rules'] if x['sev'] in ('P0','P1') and pred(x)]
    o=[f"# {title}\n","The P0 and P1 rules of the `app-best-practices` rulebook (Headless plugin 3.76.5), generated from its `rules.json`",
       "(regenerate with `tools/gen_appendix.py`). P0 blocks release (a broken or dead control, lost or leaked data, a page that",
       "does not render); P1 is fixed before release. The rulebook's `references/<area>.md` explains each rule and its fix.",
       "With UnifyApps Headless, `/ua:app-config-review` checks these; other AIs use this list as their checklist.\n"]
    by={}
    for x in rs: by.setdefault(x['area'],[]).append(x)
    for a in sorted(by, key=lambda a:-len(by[a])):
        o.append(f"\n## {a} ({len(by[a])})\n\n| Sev | Rule | Id |\n|---|---|---|")
        for x in sorted(by[a], key=lambda x:x['sev']):
            o.append(f"| {x['sev']} | {x['rule'].replace('|','/')} | `{x['id']}` |")
    open(os.path.join(B,fname),'w').write('\n'.join(o)+'\n'); print(fname, len(rs))
write('APP-RULES-APPENDIX.md','App rules: appendix (web and both)', lambda x:x['app']!='mobile')
write('APP-RULES-MOBILE-APPENDIX.md','App rules: appendix (mobile only)', lambda x:x['app']=='mobile')
