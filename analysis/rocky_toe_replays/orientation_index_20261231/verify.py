from pathlib import Path
import json
import matter, clock, relational, selector, encoded, regge, returns, vacuum

if __name__=='__main__':
    rows = {m.__name__:m.test() for m in [matter,clock,relational,selector,encoded,regge,returns,vacuum]}
    rows['tape'] = encoded.tape()
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('Passed',list(rows))
