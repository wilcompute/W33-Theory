"""Reproduce the frozen JSON in isolated copies; optional directory/script filters."""
from pathlib import Path
import os,sys,json,math,shutil,tempfile,subprocess
ROOT=Path(__file__).resolve().parent
def compare(a,b,p=''):
 if isinstance(a,dict):
  if not isinstance(b,dict) or a.keys()!=b.keys():return [p+' keys']
  return sum((compare(a[k],b[k],p+'/'+k)for k in a),[])
 if isinstance(a,list):
  if not isinstance(b,list) or len(a)!=len(b):return [p+' length']
  return sum((compare(x,y,p+'/'+str(i))for i,(x,y)in enumerate(zip(a,b))),[])
 if isinstance(a,float):return [] if isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=2e-6,abs_tol=(2e-7 if p.endswith('/low_spectrum_error') else 2e-8))else[f'{p}: {a} vs {b}']
 return [] if a==b else [f'{p}: {a} vs {b}']
def main():
 env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
 fail=[]
 with tempfile.TemporaryDirectory()as t:
  base=Path(t)
  for p in sorted(ROOT.iterdir()):
   if not p.is_dir():continue
   shutil.copytree(p,base/p.name,ignore=shutil.ignore_patterns('__pycache__','*.log'))
   for script in sorted(p.glob('*.py')):
    j=script.with_suffix('.json')
    if not j.exists():continue
    if len(sys.argv)>1 and p.name not in sys.argv[1:] and script.name not in sys.argv[1:]:continue
    (base/p.name/j.name).unlink()
    r=subprocess.run([sys.executable,script.name],cwd=base/p.name,env=env,capture_output=True,text=True,encoding='utf8',errors='replace')
    if r.returncode:
     fail.append(script.name);print(p.name,script.name,'FAILED',r.stderr[-1500:],flush=True);continue
    try:
     a=json.loads(j.read_text(encoding='utf8'))
     b=json.loads((base/p.name/j.name).read_text(encoding='utf8'))
     e=compare(a,b,'/'+script.name)
     if e:fail.append(script.name);print(p.name,script.name,'FROZEN DIFFERENCES',len(e),e[:4],flush=True)
     else:print(p.name,script.name,'PASS exact JSON'if a==b else 'PASS numerical comparison',flush=True)
    except Exception as e:fail.append(script.name);print(p.name,script.name,'ERROR',repr(e),flush=True)
 print('FAILED',fail,flush=True);return int(bool(fail))
if __name__=='__main__':raise SystemExit(main())
