"""Actual chamber, three graded lines. Does not include off-diagonal extension forms."""
from pathlib import Path
import json,itertools as it
import numpy as np
from scipy.linalg import null_space
from toe_20261217_ty_balanced import generate
p=Path(__file__).with_name('explore_pass12882a_balanced_tianyau_bundles.py')
ctx={'__file__':str(p)}
exec(p.read_text().split('# search balanced triples')[0],ctx)
H=ctx['Hcls']
lines=ctx['fermat_lines']()
def dagger(x):return x.conj().swapaxes(-1,-2)
def pull(S,c,x,U):
    base=2*H-S['K']@c
    triple=next(a for a in it.combinations(range(27),3) if np.array_equal(S['line_cls'][list(a)].sum(0),base))
    # Full tensor coordinates, symmetric quadrics vanishing on three base lines
    rows=[np.kron(z,z) for i in triple for z in [*lines[i],lines[i].sum(0)]]
    I=np.eye(4)
    rows.extend(np.kron(I[i],I[j])-np.kron(I[j],I[i]) for i,j in it.combinations(range(4),2))
    L=null_space(np.array(rows),rcond=1e-9).reshape(4,4,-1)
    assert L.shape[-1]==3
    z=np.einsum('ni,nj,ija->na',x,x,L)
    J=2*np.einsum('ni,njb,ija->nab',x,U,L,optimize=True)
    norm=np.linalg.norm(z,axis=1)
    z/=norm[:,None]
    J/=norm[:,None,None]
    J-=z[:,:,None]@(dagger(z[:,:,None])@J)
    return dagger(J)@J
def run():
    chamber=np.array(json.loads(Path(__file__).with_name('toe_20261217_chamber_charges.json').read_text())['geometry']['chamber'])
    S,W,G,w,x,y,U,V=map(np.array,zip(*generate(2000)))
    n=len(w)
    fs=[G,np.eye(3)-G]
    forms=[]
    for j,surf in enumerate([ctx['X'],ctx['Y']]):
        dirs=[-np.ones(3)]
        images=[fs[j]]
        for i in [1,2]:
            sign=np.sign(chamber[j*3+i]-chamber[j*3]) or 1
            c=dirs[0]+sign*np.eye(3)[i]
            dirs.append(c)
            images.append(pull(surf,c,[x,y][j],[U,V][j]))
        forms.extend(np.einsum('ij,jnab->inab',np.linalg.inv(dirs),images))
    forms=np.array(forms)
    g=np.einsum('j,jnab->nab',chamber,forms)
    assert np.linalg.eigvalsh(g).min()>0
    L=np.array([[-2,-3,-2,1,1,1],[1,0,1,-1,-1,-1],[1,3,1,0,0,0]])
    Fs=np.einsum('ij,jnab->niab',L,forms)
    assert np.allclose(Fs.sum(1),0)
    # Moment functions of projective coordinates up to degree two
    def moments(x,U):
        vals=[]
        for i in range(4):
            z=x[:,i]
            v=U[:,i,:]
            vals.append((abs(z)**2,z.conj()[:,None]*v,
                         v.conj()[:,:,None]*v[:,None,:]-abs(z)[:,None,None]**2*(dagger(U)@U)))
        return vals
    vals=moments(x,U)+moments(y,V)
    basis=[]
    for a,b in it.combinations_with_replacement(vals,2):
        u,v,H=a
        r,s,J=b
        basis.append(u[:,None,None]*J+r[:,None,None]*H+v.conj()[:,:,None]*s[:,None,:]+s.conj()[:,:,None]*v[:,None,:])
    basis=np.stack(basis,axis=1)
    tr=slice(0,n*3//4)
    te=slice(n*3//4,None)
    def lap(B,Q):return np.einsum('nij,nkji->nk',B,Q).real
    history=[]
    coeff=np.zeros(len(vals)*(len(vals)+1)//2)
    for step in range(6):
        vol=np.linalg.det(g).real
        ratio=vol/w
        ratio/=np.average(ratio[tr],weights=w[tr])
        history.append([np.average(abs(ratio[t]-1),weights=w[t]) for t in (tr,te)])
        A=lap(np.linalg.inv(g),basis)
        wt=np.sqrt(vol[tr])
        c=np.linalg.lstsq(A[tr]*wt[:,None],-np.log(ratio[tr])*wt,rcond=1e-9)[0]
        change=np.einsum('j,njab->nab',c,basis)
        step_size=.5
        while np.linalg.eigvalsh(g+step_size*change).min()<1e-6:step_size/=2
        if step<5:
            g+=step_size*change
            coeff+=step_size*c
    target=lap(np.linalg.inv(g),Fs)
    average=np.average(target[tr],axis=0,weights=vol[tr])
    def rms(q):return np.sqrt(np.average(q[te]**2,axis=0,weights=vol[te])).tolist()
    fits=[]
    for limit in [8,36]:
        Z=A[:,:limit] if limit==36 else lap(np.linalg.inv(g),np.stack([v[2] for v in vals],axis=1))
        c=np.linalg.lstsq(Z[tr]*wt[:,None],(average-target[tr])*wt[:,None],rcond=1e-9)[0]
        fits.append(dict(limit=limit,error=rms(target+Z@c-average),coeff=c.tolist()))
    # Additional invariant off-diagonal monomials. Charge by (0,0,1,2)
    # on each surface. Use only contractions to avoid storing Hessians.
    pieces=[]
    for z,T in [(x,U),(y,V)]:
        R=dagger(T)@T
        charge=[0,0,1,2]
        for i,j in it.product(range(4),repeat=2):
            u=z[:,i]*z[:,j].conj()
            v=z[:,j,None].conj()*T[:,i,:]
            q=z[:,i,None]*T[:,j,:].conj()
            J=T[:,j,:,None].conj()*T[:,i,None,:]-u[:,None,None]*R
            pieces.append((u,v,q,np.einsum('nij,nji->n',np.linalg.inv(g),J),(charge[i]-charge[j])%3))
    extra=[]
    B=np.linalg.inv(g)
    for i,j in it.combinations_with_replacement(range(32),2):
        if i%4==i//4%4 and j%4==j//4%4:continue
        u,v,q,J,h=pieces[i]
        r,s,t,K,k=pieces[j]
        if (h+k)%3:continue
        if (i,j)>tuple(sorted((16*(a//16)+4*(a%4)+(a//4)%4 for a in (i,j)))):continue
        cross=lambda b,d:np.einsum('ni,nij,nj->n',b,B,d)
        val=u*K+r*J+cross(v,t)+cross(s,q)
        extra.extend([val.real,val.imag])
    Z=np.column_stack([A,*extra])
    c=np.linalg.lstsq(Z[tr]*wt[:,None],(average-target[tr])*wt[:,None],rcond=1e-8)[0]
    fits.append(dict(limit=Z.shape[1],error=rms(target+Z@c-average),coeff=c.tolist()))
    print(history,average,rms(target-average),[f['error'] for f in fits])
    return dict(history=history,metric=coeff.tolist(),mean=average.tolist(),before=rms(target-average),fits=fits)
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
