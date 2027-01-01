from pathlib import Path
import sys
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'record_sector_20270101'))
import bounds,json,inspect
# Change only the cutoff of the established proof, preserve its rational tail.
source=inspect.getsource(bounds.compute)
assert source.count("if l>14:")==1
env=vars(bounds).copy()
exec(source.replace("if l>14:","if l>18:"),env)
out=env["compute"]()
assert out["high"]<.0089447789
(p/'window.json').write_text(json.dumps(out,indent=2)+'\n')
