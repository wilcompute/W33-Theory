import subprocess as sp,re,collections,ast,json
def git(*args):return sp.check_output(['git',*args]).decode('utf8','replace')
ids=git('rev-list','--all','--since=2026-12-19T13:10:43-05:00','--until=2026-12-20T13:10:43-05:00').split()
out=[]
for sha in ids:
 patch=git('show','--no-ext-diff','--format=%B',sha)
 msg,*files=patch.split('\ndiff --git ')
 r=dict(sha=sha,message=msg.strip(),patch_chars=len(patch),files=[])
 for f in files:
  name=f.splitlines()[0].split(' b/')[-1]
  adds='\n'.join(s[1:] for s in f.splitlines() if s.startswith('+') and not s.startswith('+++'))
  info=dict(path=name,added_chars=len(adds),topics=collections.Counter(re.findall('(?i)triplet|orbital|flavour|flavor|anomaly|wall|threshold|wash.in|strong.cp|helicity|gravity|spinor|S4|octad|leptogenesis',adds)))
  if name.endswith('.py'):
   info['definitions']=re.findall('(?m)^(?:def|class) (\\w+)',adds)
  r['files'].append(info)
 out.append(r)
 print(sha[:9],len(files),len(patch),','.join(a['path'].split('/')[-1].replace('toe_pass','') for a in r['files'] if a['path'].endswith(('.md','.tex','.py')) and 'research/' not in a['path']))
print('Totals',len(ids),sum(len(r['files']) for r in out))
print('Writing all commit messages, changed paths and analysis index')
with open('commit_inventory.json','w',encoding='utf8') as f:json.dump(out,f,indent=2)
