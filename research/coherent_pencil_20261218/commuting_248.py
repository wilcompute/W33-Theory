"""Two commuting sl2 triples in complex E8 and their exact gauge-charge census."""
from graded_248 import *
from charge_channels import model,spectral
def terms():
    d,h=tensors();I=np.eye(27,dtype=int)
    M=-3*np.einsum('ijm,mkl->ikjl',d,h)+12*np.einsum('jk,il->ikjl',I,I)+4*np.einsum('ik,jl->ikjl',I,I)
    return M
def run():
    M=terms();D,L=algebras();sm,Q=model()
    # 12 times second h on V, with additional family contribution diag(-4,-4,8)
    B=M[2,2];b=B.diagonal()
    assert np.array_equal(B,np.diag(b)) and not comm(B)(sm).any()
    assert b[2]+8==24 and not sm[:,2,:].any() and not sm[:,:,2].any()
    qspec={0:2,1:6,2:6,-3:4,-4:3,6:1,-2:3,3:2}
    proj=spectral(Q,qspec)
    fam=[1,-1,0];corr=[-4,-4,8];weights=Counter()
    for i,j in itertools.product(range(3),repeat=2):
        if i!=j:weights[0,fam[i]-fam[j],(corr[i]-corr[j])//12]+=1
    weights[0,0,0]+=2
    for q,P in proj.items():
        for i in range(27):
            for a in range(3):
                assert (b[i]+corr[a])%12==0
                for s in (-1,1):weights[s*q,s*fam[a],int(s*(b[i]+corr[a])//12)]+=P[i,i].real
    # Project End(27) to e6, taking trace with the joint charge projectors.
    # Operator coefficient P_ab,cd sends E_ab to sum_cd P_ab,cd E_cd.
    R=M.swapaxes(0,1)/72
    for i in np.unique(b):
        for j in np.unique(b):
            if (j-i)%12:continue
            for q,X in proj.items():
                for r,Y in proj.items():
                    u=np.einsum('abcd,ca,bd->',R,X*(b==i),Y*(b==j),optimize=True).real
                    if abs(u)>1e-7:weights[r-q,0,int((j-i)//12)]+=u
    assert max(abs(x-round(x)) for x in weights.values())<1e-7
    weights=Counter({k:round(v) for k,v in weights.items() if round(v)})
    assert sum(weights.values())==248
    def decom(q,a,b):
        return weights[q,a,b]-weights[q,a+2,b]-weights[q,a,b+2]+weights[q,a+2,b+2]
    rows={}
    for a,b in itertools.product(range(3),repeat=2):
        counts={q:decom(q,a,b) for q in range(-12,13) if decom(q,a,b)}
        if counts:rows[str((a+1,b+1))]=counts
    assert all(decom(q,a,b)>=0 for q,a,b in weights if a>=0 and b>=0)
    assert sum((a+1)*(b+1)*decom(q,a,b) for q,a,b in weights if a>=0 and b>=0)==248
    signs=[]
    for g in next(actions())[[3,32,35]]:
        t=int(np.trace(g))
        adj=round(float(np.einsum('abcd,ca,bd->',R,g,g,optimize=True).real))
        signs.append(dict(trace27=t,trace78=adj,trace248=adj+8+6*t,fixed=(248+adj+8+6*t)//2))
    return dict(irreps=rows,signs=signs)
if __name__=='__main__':print(json.dumps(run(),indent=2))
