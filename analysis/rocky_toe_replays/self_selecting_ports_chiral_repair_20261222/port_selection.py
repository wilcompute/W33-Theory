import numpy as np,itertools,json
from collections import Counter
from native_graph import graph
A=graph(3);N=len(A);D=A/(4*np.sqrt(3))
P=(D@D-D)/2;R=(D@D+D)/2;Z=np.eye(N)-D@D
tr=lambda X:np.trace(X,axis1=-2,axis2=-1).real
W=-Z-R/2;X=-Z-R/4;Y=-Z-R/8
def coeffs(S):
    pp=P[S[:,:,None],S[:,None,:]]
    ww=W[S[:,:,None],S[:,None,:]]
    xx=X[S[:,:,None],S[:,None,:]]
    yy=Y[S[:,:,None],S[:,None,:]]
    c2=tr(pp@ww)
    c3=tr(pp@ww@ww+pp@pp@xx)
    c4=tr(pp@ww@ww@ww+pp@pp@(ww@xx+xx@ww)+pp@ww@pp@xx+pp@pp@pp@yy)
    return c2,c3,c4
rng=np.random.default_rng(42)
# Rational arithmetic certificate: coefficients have bounded denominator by construction,
# verify rounding residuals across complete finite configurations.
den=2**20*3**6
rows=[];sets_by_k={}
for k in range(1,5):
    S=np.array(list(itertools.combinations(range(N),k)))
    c2,c3,c4=coeffs(S)
    rat=np.rint(np.array([c2,c3,c4])*den).astype(np.int64)
    err=float(np.max(abs(np.array([c2,c3,c4])-rat/den)))
    assert err<1e-12
    vals=[]
    for i in (1,2):
        ids=np.flatnonzero(rat[i]==rat[i].min())
        E=(abs(A[S[ids,:,None],S[ids,None,:]])>0).sum(axis=(1,2))//2
        vals.append(dict(order=i+2,coefficient=rat[i].min()/den,degeneracy=len(ids),edge_counts=dict(Counter(map(int,E))),example=S[ids[0]].tolist(),gap=(sorted(set(rat[i]))[1]-rat[i].min())/den if len(set(rat[i]))>1 else None))
    rows.append(dict(k=k,sets=len(S),rounding_error=err,second_values=len(set(rat[0])),second=rat[0,0]/den,results=vals))
    sets_by_k[k]=(S,rat)
print(json.dumps(rows,indent=2))
