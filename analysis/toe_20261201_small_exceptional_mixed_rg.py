"""One-loop scalar/gauge RG in phase-preserving 3 complex 27 + real 78."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
import numpy as np,json,itertools
from pathlib import Path
R=Path(__file__).resolve().parent.parent
# Reuse only the signed generator definitions, not the earlier experiment.
p=R/'analysis'/'toe_20261201_pure650_hessian_remote.py'
exec(compile(p.read_text().split('g=.1;lam=1.')[0],str(p),'exec'))
T=G/np.sqrt(2)
n=240; dims=[54,54,54,78];starts=np.cumsum([0]+dims)
ix=[np.arange(starts[i],starts[i+1]) for i in range(4)]
L=np.c_[np.eye(27),1j*np.eye(27)]/np.sqrt(2)
forms=[];names=[];linear=[]
def add(name,ids,Q,cas):
    names.append(name);forms.append((np.concatenate([ix[i] for i in ids]),None,np.asarray(Q,complex)));linear.append(-3*cas)
def prod(name,i,j):
    if i==j:add(name,[i],np.eye(dims[i])[None,:,:]/2,4*(26/3 if i<3 else 12))
    else:
        # product of norms via vector of pairwise coordinate products; evaluate separately
        names.append(name);forms.append((i,j,None));linear.append(-6*((26/3 if i<3 else 12)+(26/3 if j<3 else 12)))
def bilinear(name,i,j,Q,cas):
    if i==j:add(name,[i],(Q+Q.transpose(0,2,1))/2,cas)
    else:
        Z=np.zeros((len(Q),dims[i]+dims[j],dims[i]+dims[j]),complex)
        Z[:,:dims[i],dims[i]:]=Q/2;Z[:,dims[i]:,:dims[i]]=Q.transpose(0,2,1)/2
        add(name,[i,j],Z,cas)
for i in range(3):
    prod('r%d^2'%i,i,i)
    bilinear('d%d%d'%(i,i),i,i,np.einsum('abc,bi,cj->aij',H,L,L,optimize=True),4*26/3)
for i,j in itertools.combinations(range(3),2):
    prod('r%d*r%d'%(i,j),i,j)
    bilinear('inner%d%d'%(i,j),i,j,(L.conj().T@L)[None,:,:],4*26/3)
    bilinear('d%d%d'%(i,j),i,j,np.einsum('abc,bi,cj->aij',H,L,L,optimize=True),4*26/3)
for i in range(3):
    prod('r%d*rA'%i,i,3)
    bilinear('Ax%d'%i,i,3,np.einsum('aob,bi->oia',T,L,optimize=True),2*(26/3+12))
prod('rA^2',3,3)
assert len(forms)==22
# Real adjoint generators in the canonical T basis.
adj=np.empty((78,78,78))
for a in range(78):
    comm=1j*(T[a]@T-T@T[a])
    adj[a]=np.einsum('bij,cij->bc',comm,T.conj()).real.T/3
def calc(z):
    V=[];hh=[]
    for a,b,Q in forms:
        h=np.zeros((n,n))
        if Q is None:
            u=z[ix[a]];v=z[ix[b]];ru=u@u/2;rv=v@v/2
            h[np.ix_(ix[a],ix[a])]=rv*np.eye(len(u));h[np.ix_(ix[b],ix[b])]=ru*np.eye(len(v))
            h[np.ix_(ix[a],ix[b])]=np.outer(u,v);h[np.ix_(ix[b],ix[a])]=np.outer(v,u)
            V.append(ru*rv)
        else:
            u=z[a];w=Q@u;q=w@u
            V.append(np.vdot(q,q).real)
            h[np.ix_(a,a)]=(8*w.conj().T@w+4*np.einsum('i,ijk->jk',q.conj(),Q)).real
        hh.append(h.ravel())
    hh=np.array(hh)
    v=np.array(V)
    X=[L@z[ix[i]] for i in range(3)]
    gv=[np.einsum('aij,j->ai',T,x) for x in X]
    mass=sum(2*(w.conj()@w.T).real for w in gv)
    w=adj@z[ix[3]];mass+=w@w.T
    return v,np.r_[(hh@hh.T/2).ravel(),1.5*np.sum(mass**2)]
rng=np.random.default_rng(12773);V=[];Y=[]
for k in range(60):
    z=rng.normal(size=n)
    for a in ix:z[a]*=rng.uniform(.2,2)/np.linalg.norm(z[a])
    v,y=calc(z);V.append(v);Y.append(y)
    if k%10==0:print('background',k,flush=True)
V=np.array(V);Y=np.array(Y);coef=np.linalg.lstsq(V[:40],Y[:40],rcond=None)[0]
err=float(np.max(abs(V[40:]@coef-Y[40:])));rank=int(np.linalg.matrix_rank(V))
assert rank==22 and err<1e-6,(rank,err)
# Independent scalar radial and pure adjoint gauge trace normalization checks.
assert abs(coef[0,0]-2*(54+8))<1e-7
assert abs(coef[-1,21*22+21]-2*(78+8))<1e-7
assert abs(coef[-1,-1]-27)<1e-7
out=dict(names=names,rank=rank,holdout_error=err,scalar_beta=coef[:,:484].reshape(22,22,22).tolist(),gauge=coef[:,-1].tolist(),gauge_linear=linear,radial=[float(coef[0,0]),float(coef[-1,21*22+21])],scope='U(1)^3 phase preserving scalar quartics, canonical real fields, no Yukawa contributions; rank and numerical holdout validation.')
print(json.dumps({k:v for k,v in out.items() if k!='scalar_beta'}),flush=True)
from fractions import Fraction
B=coef[:,:484].reshape(22,22,22)
sparse=[[i,j,k,str(Fraction(float(B[i,j,k])).limit_denominator(10000))] for i in range(22) for j in range(22) for k in range(j,22) if abs(B[i,j,k])>1e-8]
rat=np.zeros_like(B)
for i,j,k,v in sparse:rat[i,j,k]=rat[i,k,j]=float(Fraction(v))
assert np.max(abs(rat-B))<1e-7
out.pop('scalar_beta');out['sparse_symmetric_beta']=sparse;out['nonzero_upper_entries']=len(sparse);out['rational_error']=float(np.max(abs(rat-B)))
print('sparse',len(sparse),'rational_error',out['rational_error'],flush=True)
(Path(__file__).resolve().parent.parent/'data'/'toe_20261201_small_exceptional_mixed_rg.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
