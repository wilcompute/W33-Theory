"""Level-one tangent bundle comparison using global projective vector fields."""
from toe_20261217_ty_balanced import generate,M
from toe_20261211_tianyau_cayley_residue import B,C
from pathlib import Path
import json
import numpy as np
from itertools import permutations,product
def run():
    S,W,G,w,x,y,U,V=map(np.array,zip(*generate(2400)))
    F=json.loads(Path(__file__).with_name('toe_20261217_ty_balanced.json').read_text())
    H=np.array([[complex(*v) for v in row] for row in F['H']])
    dagger=lambda a:a.conj().swapaxes(-1,-2)
    norm=np.einsum('ni,ij,nj->n',S.conj(),H,S).real
    A=dagger(W)@H
    b=A@S[:,:,None]
    g=(A@W-b@dagger(b)/norm[:,None,None])/norm[:,None,None]
    R=dagger(np.linalg.cholesky(g))
    Ri=np.linalg.inv(R.conj())
    z=np.column_stack([x,y])
    T=np.concatenate([U,V],axis=1)
    J=np.zeros((len(x),3,8),complex)
    J[:,0,:4]=3*x*x
    J[:,1,4:]=3*y*y
    J[:,2,:4]=y@M.T
    J[:,2,4:]=x@M
    q=np.zeros((len(x),8,2),complex)
    q[:,:4,0]=x
    q[:,4:,1]=y
    J-=(J@q)@dagger(q)
    inv=np.linalg.inv(J@dagger(J))
    omega=np.linalg.det(np.concatenate([q,T,dagger(J)],axis=2))*np.linalg.det(inv)
    assert np.allclose(abs(omega)**2,w)
    Hx=np.einsum('nai,naj,na->nij',U,U,6*x)
    Hy=np.einsum('nai,naj,na->nij',V,V,6*y)
    Hxy=U.transpose(0,2,1)@M@V
    D=-np.stack([Hx,Hy,Hxy+Hxy.transpose(0,2,1)],axis=3).conj()
    D=D@inv[:,None,:,:]
    def mu(f):return np.einsum('nija,na->nij',D,f)
    def flat(a):return ((R@a@Ri)*np.sqrt(w[:,None,None])).reshape(len(x)*9)
    P=[]
    for mon in B[0]:
        f=np.prod(z**np.array(mon[:8]),axis=1)[:,None]*np.array(mon[8:])
        P.append(mu(f))
    weights=[0,1,2,3,0,-1,-3,-2]
    def ch(m):
        return tuple((m[i]-m[4+[0,1,3,2][i]])%3 for i in range(1,4))
    chars=list(map(ch,B[0]))
    features={c:[] for c in chars}
    # A projected projective field z_b d_a with scalar moment z_i bar(z_j)
    e=np.eye(8,dtype=int)
    pairs=[(i,j) for i,j in product(range(8),repeat=2) if i//4==j//4]
    for a,b in pairs:
        v=dagger(T)[:,:,a]*z[:,b,None]
        base=mu(J[:,:,a]*z[:,b,None])
        key=ch(e[b]-e[a])
        if key in features:features[key].append(flat(base))
        for i,j in pairs:
            key=ch(e[b]-e[a]+e[i]-e[j])
            if key not in features or i==j==3 or i==j==7:continue
            grad=z[:,i,None]*T[:,j,:].conj()
            corr=base*(z[:,i]*z[:,j].conj())[:,None,None]+v[:,:,None]*grad[:,None,:]
            features[key].append(flat(corr))
    cut=16200
    gram=np.zeros((9,9),complex)
    raw=gram.copy()
    for c,f in features.items():
        ids=[k for k,h in enumerate(chars) if h==c]
        A=np.stack(f,axis=1)
        Y=np.stack([flat(P[k]) for k in ids],axis=1)
        t=cut*9
        coef=np.linalg.lstsq(A[:t].conj().T@A[:t],A[:t].conj().T@Y[:t],rcond=1e-9)[0]
        raw[np.ix_(ids,ids)]=Y[t:].conj().T@Y[t:]/w[cut:].sum()
        residual=Y[t:]-A[t:]@coef
        gram[np.ix_(ids,ids)]=residual.conj().T@residual/w[cut:].sum()
        print(c,len(ids),len(f),flush=True)
    # Integrated polarization of det(mu), checked against the exact residue tensor
    sign=lambda p: (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    L=np.stack(P,axis=1)
    Y=np.zeros((9,9,9),complex)
    for p in permutations(range(3)):
        a,b,c=[L[:,:,i,p[i]] for i in range(3)]
        Y+=sign(p)*np.einsum('ni,nj,nk->ijk',a*omega[:,None]**2,b,c,optimize=True)
    Y=sum(Y.transpose(p) for p in permutations(range(3)))/w.sum()
    exact=np.array([[[float(C.get(tuple(sorted([i,j,k])),0)) for k in range(9)] for j in range(9)] for i in range(9)])
    scale=np.vdot(exact,Y)/np.vdot(exact,exact)
    err=np.linalg.norm(Y-scale*exact)/np.linalg.norm(Y)
    W=np.linalg.inv(dagger(np.linalg.cholesky(gram)))
    normalized=np.einsum('ijk,ia,jb,kc->abc',scale*exact,W,W,W,optimize=True)
    print('residue',scale,err,'trace',raw.trace(),gram.trace(),'condition',np.linalg.cond(gram),flush=True)
    return dict(scale=scale,relative_discrepancy=err,raw=raw.tolist(),gram=gram.tolist(),normalized=normalized.tolist())
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2,default=lambda z:[z.real,z.imag])+'\n')
