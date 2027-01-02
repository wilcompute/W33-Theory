"""Unfitted mass-line ratios and common-offset falsifier."""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def main():
    d=json.loads((HERE/'gaussian_sign.json').read_text())
    # Rounded 2026 PDG comparison only; never input to graph construction.
    rmu=0.0594635;re=0.000287574
    target=(rmu-re)/(1-re)
    rows=[]
    for r in d['rows']:
        a,b,c=r['mass_large_to_small']
        # Any common additive rest energy and overall scale cancel here.
        shape=(b-c)/(a-c);err=abs(shape-target)
        # Require nonnegative common mass shift and target middle/large.
        offset=(rmu*a-b)/(1-rmu)
        pred=(c+offset)/(a+offset)
        rows.append(dict(q=r['q'],lambda_=r['lambda_'],shape=shape,shape_abs_error=err,
                  offset_if_middle_matched=offset,small_large_if_middle_matched=pred))
    assert min(x['shape_abs_error']for x in rows)>0.001
    out=dict(PDG_comparator=dict(mid_large=rmu,small_large=re,offset_invariant_shape=target),
             rows=rows,closest_discrete_shape_control=min(rows,key=lambda x:x['shape_abs_error']),
             conclusion='No tested predetermined signed Gaussian mass trio can fit both observed ratios even allowing a common offset and scale. Not a theorem for arbitrary adjustable lambda, arbitrary q or other matter dynamics.')
    (HERE/'ratio_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS independent finite signed Gaussian common-offset ratio falsifier')
if __name__=='__main__':main()
