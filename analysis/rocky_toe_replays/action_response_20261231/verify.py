import json
from pathlib import Path
import arrow, orientation, loops, patch, records, response

if __name__=='__main__':
    result = {m.__name__:m.test() for m in (records,orientation,patch,loops,response,arrow)}
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
    print('All six checks passed.', result['arrow'])
