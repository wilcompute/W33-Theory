"""Read the original construction up to the first output table, without its data writes."""
from pathlib import Path
from contextlib import redirect_stdout
import sys,io
import numpy as np
from itertools import product
def test():
    folder=Path(__file__).resolve().parents[2]
    sys.path.insert(0,str(folder))
    path=folder/'toe_pass13173_matter.py'
    ns={}
    with redirect_stdout(io.StringIO()):
        exec(compile(path.read_text(encoding='utf8').split('rows = dict(turns=')[0],str(path),'exec'),ns)
    M,Pr=ns['M'],ns['Pr']
    V=np.vstack(list(M.values()))
    G=V.conj()@V.T*.75
    ranks=[int(np.linalg.matrix_rank(G**d,tol=1e-7)) for d in range(1,7)]
    kind=np.argmin([[np.linalg.norm(P@v) for P in Pr] for v in V],axis=1).reshape(3,27)
    x,y,z=M.values()
    for v,labels in zip(M.values(),kind):
        A,B,C=[v[labels==j] for j in range(3)]
        assert (np.linalg.norm(A[:,None,None]+B[None,:,None]+C[None,None],axis=-1)<1e-7).sum()==27
    channels=[]
    W=np.exp(1j*np.pi/3)
    table={}
    for a,b in product(range(6),repeat=2):
        h=np.argwhere(np.linalg.norm(x[:,None,None]+W**a*y[None,:,None]+W**b*z[None,None],axis=-1)<1e-7)
        n=sum(int(len(set(kind[range(3),i]))==3) for i in h)
        if n:
            types={tuple(map(int,kind[range(3),i])) for i in h}
            assert len(types)==1
            channels.extend(types)
        if len(h):table[f'{a},{b}']=[len(h),n]
    assert len(set(channels))==6
    assert ranks==[6,21,44,66,78,81]
    assert sorted(table.values())==[[27,27]]*6+[[45,0]]*3
    return dict(ranks=ranks,phase_totals_and_three_kinds=table)
if __name__=='__main__':print(test())
