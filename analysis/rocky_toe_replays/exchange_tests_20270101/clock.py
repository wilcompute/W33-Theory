import numpy as np,json
from pathlib import Path
from itertools import product
here=Path(__file__).resolve().parent
src=json.loads((here.parent/'exchange_parent_20270101/results.json').read_text())
V=np.array([v for v in product(range(3),repeat=5) if v<tuple(-a%3 for a in v) and sum(a*a for a in v)%3==0])
S=(-V@V.T+1)%3-1
C=2*np.eye(6,dtype=int)
for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:
    C[i,j]=C[j,i]=-1
roots=(np.eye(6,dtype=int)-np.eye(6,dtype=int)[:,0:1]*[1,2,0,1,2,0])[:,1:]@C[1:,1:]@np.array(src['descent']['frame']).T%3
M=V.copy()
for k in src['orbit']['word']:
    r=roots[k]
    M=(M-(M@r[:,None])*r)%3
P=((M[:,None]-V)%3==0).all(2).astype(int)-((M[:,None]+V)%3==0).all(2).astype(int)
U=abs(P)
T=sum(np.linalg.matrix_power(P,k) for k in range(10))

# choose independent orbit rows
B=T[np.unique(np.argmax(abs(T),axis=1),return_index=True)[1]]
B=B//np.max(abs(B),axis=1)[:,None]
X=np.array(list(product([-1,1],repeat=len(B))))@B
optimal=X[(X@S==3*X).all(1)]
assert len(optimal)==8 and (optimal@P==optimal).all()
G=np.eye(4,dtype=int)
for k in src['orbit']['word']:
    G=G@src['descent']['lifts'][k]%3
out=[]
for s in optimal:
    A=(S*s[:,None]*s[None,:]<0).astype(int)
    B=A@A
    D=np.diag(np.diag(B@A))@A@np.diag(np.diag(B@B))@B
    scores={}
    for k in (1,3,7,9,11,13,17,19):
        u=np.linalg.matrix_power(U,k)
        direction=int(np.trace(D@(u-u.T)))
        tr=int((np.trace(np.linalg.matrix_power(G,k))+1)%3-1)
        scores[k]=[int(np.trace(A@u)),int(np.trace(B@u)),direction,tr]
    assert {tuple(x[:2]) for x in scores.values()}=={(15,115),(15,155)}
    assert {abs(x[2]) for x in scores.values()}=={160,720}
    pair=[k for k,(a,b,c,t) in scores.items() if b==155 and c*t>0]
    assert len(pair)==2 and sum(pair)==20
    # antisymmetric central sector of the normalized cycle Laplacian
    m=np.arange(1,20,2)
    energy=2-2*np.cos(2*np.pi*m*pair[0]/20)
    low=m[np.isclose(energy,energy.min())]
    assert sorted((low*pair[0])%20)==[1,19]
    out.append(dict(scores=scores,pair=pair,low=low.tolist(),gap=float(sorted(energy)[2]-energy.min())))
print('clock',[(z['pair'],z['low']) for z in out])
# reversible rates on the cycle vs supplied bias
rates=[]
for f in (0.,.1,-.1):
    a,b=np.exp(f),np.exp(-f)
    rates.append(dict(affinity=40*f,drift=a-b,activity=a+b,entropy=(a-b)*2*f))
assert rates[0]['entropy']==0 and rates[1]['entropy']==rates[2]['entropy']>0
(here/'clock.json').write_text(json.dumps(dict(cases=out,rates=rates),indent=2)+'\n')
