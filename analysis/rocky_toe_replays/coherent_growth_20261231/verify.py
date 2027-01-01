import json
from pathlib import Path
import global_channel,old_memory,extension,consensus,geometry,gravity,families,scaling
import cat_vote,joint
import importlib
comparison = importlib.import_module('filter')

def test():
    rows = dict(neutral=families.neutral(),leak=old_memory.leak(),decoder=old_memory.decoder())
    for m in (global_channel,extension,consensus,comparison,scaling,geometry,gravity,families,cat_vote,joint):
        rows[m.__name__] = m.test()
    return rows

if __name__=='__main__':
    out = test()
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Passed',list(out))
