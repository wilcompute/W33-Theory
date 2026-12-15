"""Exact-spectrum formula versus SVD for a four-cocycle phase-state control."""
from pathlib import Path
import json
import itertools as it
import numpy as np

def test(p,n):
    ab=np.array(list(it.product(range(p),repeat=2)))
    xy=np.array(list(it.product(range(p),repeat=2*n)))
    k=ab.prod(axis=1)%p
    s=(xy[:,:n]*xy[:,n:]).sum(axis=1)%p
    state=np.exp(2j*np.pi*k[:,None]*s[None,:]/p)/p**(n+1)
    observed=np.linalg.svd(state,compute_uv=False)**2
    r=p**(-n); w0=(2*p-1)/p**2; w=(p-1)/p**2
    block=np.array([[w0,r*np.sqrt(w0*(p-1)*w)],
                    [r*np.sqrt(w0*(p-1)*w),w*(1+(p-2)*r)]])
    expected=np.sort(np.r_[np.linalg.eigvalsh(block),np.full(p-2,(1-r)*w)])[::-1]
    assert np.max(np.abs(observed[:p]-expected))<1e-10
    assert np.max(observed[p:])<1e-12
    assert expected[0]-expected[-1]>1e-3
    return {"p":p,"n":n,"schmidt_rank":p,"spectrum":expected.tolist(),
            "entropy_bits":float(-np.sum(expected*np.log2(expected))),
            "max_error":float(np.max(np.abs(observed[:p]-expected)))}

if __name__=="__main__":
    result=[test(p,n) for p,n in [(3,1),(3,2),(3,3),(5,1),(5,2)]]
    Path(__file__).with_name(Path(__file__).stem+"_results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
