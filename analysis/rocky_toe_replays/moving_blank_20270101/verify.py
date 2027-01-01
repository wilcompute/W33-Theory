from pathlib import Path
import subprocess,sys,json
p=Path(__file__).resolve().parent
for f in 'loop speed memory gap yang wall proof line proton'.split():
    print(f,flush=True)
    subprocess.run([sys.executable,'-B',f+'.py'],cwd=p,check=True,stdout=subprocess.DEVNULL)
def get(f):
    return json.loads((p/(f+'.json')).read_text())
assert get('loop')['group']==24 and get('proton')['witness']=='2'
assert get('memory')['history'][71][2]>.86
assert get('wall')[-1]['residual']<1e-12
assert get('line')[-1]['singular'][3]<.0002
print('All nine replays passed.')
