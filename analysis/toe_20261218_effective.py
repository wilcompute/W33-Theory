"""Projected tunneling and second order virtual X and Z pair processes."""
from toe_20261218_golay_bridge import *
from fractions import Fraction
from scipy.linalg import eigh
from itertools import product
four=read('polar')['selected']
M=[codes[i][0] for i in four]
def ground(b):
    w=span(kernel(b))
    return basis(np.vstack([b,w[w.sum(1)==4]]))
D=[ground(codes[i][1]) for i in four[::2]]
def pencil(states,k):
    G=np.zeros((len(states),)*2);A=G.copy()
    for i,j in product(range(len(states)),repeat=2):
        z=basis(np.vstack([states[i],states[j]]))
        G[i,j]=2.**(12-len(z))
        A[i,j]=2*G[i,j]*int((span(z).sum(1)==k).sum())
    return dict(gram=G.tolist(),element=A.tolist(),energies=eigh(-A,G,eigvals_only=True).tolist())
out={}
for name,X in [('G',M),('D',D),('union',M+D)]:
    for k in [2,4,8]:
        out[name+str(k)]=pencil(X,k)
        print(name,k,out[name+str(k)]['element'][0],out[name+str(k)]['energies'])
def sw(b,mode):
    W=span(b);Y=span(kernel(b));assert min(Y[1:].sum(1))==4
    checks=W[W.sum(1)==8] if mode=='octads' else W
    K=comp(b,kernel(b));u=span(K)
    idx={x.tobytes():i for i,l in enumerate(u) for x in W^l}
    a=[Fraction(0)]*16
    pairs=np.array([np.eye(24,dtype=int)[[i,j]].sum(0) for i,j in combinations(range(24),2)])
    delta=(pairs@checks.T%2).sum(1)
    assert min(delta)>0
    for x,h in zip(pairs,delta):
        for y in pairs:
            j=idx.get((x^y).tobytes())
            if j is not None:a[j]+=Fraction(1,int(h))
    # The denominator for a pair is its number of violated checks.
    # Rescale gaps to have mean one over all pairs.
    scale=Fraction(int(delta.sum()),len(delta))
    a=[x*scale for x in a]
    s=1-2*(u@u.T%2);q=np.arange(16);w=np.array(list(map(float,a)))
    E=np.diag(s@w)+w[q[:,None]^q]
    return dict(gaps=Counter(map(int,delta)),coeff=list(map(str,a)),spectrum=np.linalg.eigvalsh(-E).round(9).tolist())
for i in [4,14,112]:
    for mode in ['flat','octads']:
        r=sw(codes[i][1],mode)
        print(i,mode,r['gaps'],r['spectrum'][0],r['spectrum'][1])
        out[str(i)+mode]=r
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
# Expand the variational space to the entire competing protected inside sector.
inside=[codes[i] for i,(s,n,h) in enumerate(read('polar')['trial']) if s=='inside']
total=list({x.tobytes():x for m,b in inside for x in (m,ground(b))}.values())
assert len(total)==24
for k in (2,4):
    g=out['all'+str(k)]=pencil(total,k)
    print(k,g['energies'][:7])
    if k==4:
        E,U=eigh(-np.array(g['element']),g['gram'])
        print(np.round(U[:,0],5))
        g['amplitudes']=U[:,0].tolist()
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
