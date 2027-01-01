from pathlib import Path
import json
import flux,star,charge,anomaly,mediator,dimension,reversal,ladder,arrow

if __name__=='__main__':
    data = {}
    for module in (flux,star,charge,anomaly,mediator,dimension,reversal,ladder,arrow):
        data[module.__name__] = module.test()
        print(module.__name__,'passed',flush=True)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
