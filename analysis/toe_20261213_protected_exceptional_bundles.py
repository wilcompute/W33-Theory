"""Protected Yang and octonionic bundles, rotor, Wilson and clock replay."""
import itertools as it
import json, math, sys
from pathlib import Path
import numpy as np
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); D=dict(I=I,X=X,Y=Y,Z=Z)
def pa(s):
    a=np.ones((1,1))
    for c in s:a=np.kron(a,D[c])
    return a
def err(a,b):return float(np.max(np.abs(a-b)))
def rank_real(ms):return int(np.linalg.matrix_rank(np.array([np.r_[m.real.ravel(),m.imag.ravel()] for m in ms]),tol=1e-9))
def curvature(p,ds):return {(i,j):p@(a@b-b@a)@p for i,a in enumerate(ds) for j,b in enumerate(ds)}
def signperm(a):return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
def top_trace(f,d):
    ans=0j
    for perm in it.permutations(range(d)):
        a=f[perm[0],perm[1]]
        for i in range(2,d,2):a=a@f[perm[i],perm[i+1]]
        ans+=signperm(perm)*np.trace(a)
    return ans/(2**(d//2))
def volume(d):return 2*math.pi**((d+1)/2)/math.gamma((d+1)/2)
def fstats(p,ds):
    f=curvature(p,ds); fs=[f[i,j] for i,j in it.combinations(range(len(ds)),2)]
    bh=sum(p@a@a@p for a in ds); metric=np.array([[np.trace(p@a@b@p).real/np.trace(p).real for b in ds] for a in ds])
    return f,dict(curvature_rank=rank_real(fs),max_trace_curvature=float(max(abs(np.trace(a)) for a in fs)),metric_diagonal=np.diag(metric).tolist(),metric_offdiag=err(metric,np.diag(np.diag(metric))),born_huang_scalar=float(np.trace(bh).real/np.trace(p).real),born_huang_residual=err(bh,np.trace(bh)/np.trace(p)*p))
# Perfect five-qubit code, two syndrome sectors.
p0=np.eye(32,dtype=complex)
for s in ['XZZXI','IXZZX','XIXZZ','ZXIXZ']:p0=p0@(np.eye(32)+pa(s))/2
v=np.linalg.eigh(p0)[1][:,-2:]; a=pa('XIIII')
lz=pa('ZZZZZ'); lx=pa('XXXXX'); u=np.linalg.eigh(v.conj().T@lz@v)[1][:,::-1]; v=v@u;v[:,1]=lx@v[:,0]
w=np.column_stack([v,a@v]);assert err(w.conj().T@w,np.eye(4))<1e-10
G=[np.kron(X,I),np.kron(Y,X),np.kron(Y,Y),np.kron(Y,Z),np.kron(Z,I)]
assert all(err(g@h+h@g,2*np.eye(4) if i==j else np.zeros((4,4)))<1e-10 for i,g in enumerate(G) for j,h in enumerate(G))
singles=[pa('I'*i+c+'I'*(4-i)) for i in range(5) for c in 'XYZ']; compressed=[w.conj().T@e@w for e in singles]
assert err(compressed[0],G[0])<1e-10 and max(np.linalg.norm(e) for e in compressed[1:])<1e-10
p=(np.eye(4)+G[4])/2; f,ys=fstats(p,[g/2 for g in G[:4]])
ys['c2']=float((top_trace(f,4)*volume(4)/(8*math.pi**2)).real)
ys['selfdual_residual']=max(err(f[i,j],sum(signperm((i,j,k,l))*f[k,l] for k,l in it.permutations([a for a in range(4) if a not in (i,j)]))/2) for i,j in it.combinations(range(4),2))
assert abs(abs(ys['c2'])-1)<1e-10 and ys['curvature_rank']==3 and ys['selfdual_residual']<1e-10
reps=[[] for g in G]
for s in map(''.join,it.product('IXYZ',repeat=5)):
    m=w.conj().T@pa(s)@w
    for j,g in enumerate(G):
        if min(err(m,g),err(m,-g))<1e-9:reps[j].append(s)
ys['minimal_gamma_weights']=[min(sum(c!='I' for c in s) for s in r) for r in reps]
ys['gamma_representatives']=[min(r,key=lambda s:(sum(c!='I' for c in s),s)) for r in reps]
# Four-qutrit erasure-correcting parent, explicit basis.
q=3; omega=np.exp(2j*np.pi/q); x=np.roll(np.eye(q),1,axis=0); z=np.diag(omega**np.arange(q)); vq=np.zeros((81,9),complex)
for a,b in it.product(range(q),repeat=2):
    for t in range(q):vq[np.ravel_multi_index((t,(a+t)%q,(b+t)%q,(b-a+t)%q),(3,)*4),3*a+b]=1/np.sqrt(q)
assert err(vq.conj().T@vq,np.eye(9))<1e-10
qe=[]
for site in range(4):
    for a,b in it.product(range(3),repeat=2):
        if a==b==0:continue
        o=np.ones((1,1))
        for i in range(4):o=np.kron(o,np.linalg.matrix_power(x,a)@np.linalg.matrix_power(z,b) if i==site else np.eye(3))
        qe.append(vq.conj().T@o@vq)
assert max(np.linalg.norm(e) for e in qe)<1e-10
# Octonionic projector, invariant G2 3-form.
phi=np.zeros((7,7,7))
for abc,sgn in [('123',1),('145',1),('167',1),('246',1),('257',-1),('347',-1),('356',-1)]:
    inds=[int(c)-1 for c in abc]
    for perm in it.permutations(range(3)):phi[tuple(inds[i] for i in perm)]=sgn*signperm(perm)
def J(n):return np.einsum('i,ijk->kj',n,phi)
def P6(n):return (np.eye(7)-np.outer(n,n)-1j*J(n))/2
n=np.eye(7)[-1];p=P6(n);ds=[(-np.outer(e,n)-np.outer(n,e)-1j*J(e))/2 for e in np.eye(7)[:6]]
assert err(p@p,p)<1e-10
f,os=fstats(p,ds);os['c3']=float((top_trace(f,6)*volume(6)/(3*(2j*math.pi)**3)).real)
j=J(n)[:6,:6]
os['type11_residual']=max(err(f[a,b],sum(j[c,a]*j[d,b]*f[c,d] for c,d in it.product(range(6),repeat=2))) for a,b in it.combinations(range(6),2))
os['primitive_residual']=float(np.linalg.norm(sum(j[b,a]*f[a,b] for a,b in it.combinations(range(6),2))))
assert abs(abs(os['c3'])-2)<1e-10 and os['curvature_rank']==8 and os['max_trace_curvature']<1e-10 and max(os['type11_residual'],os['primitive_residual'])<1e-10
os['parent_erasure_residual']=max(float(np.linalg.norm(e)) for e in qe)
rng=np.random.default_rng(20261213);worst=0;maxproj=0
for _ in range(100):
    n=rng.normal(size=5);n/=np.linalg.norm(n);p=(np.eye(4)+sum(t*g for t,g in zip(n,G)))/2
    worst=max(worst,max(err(p@e@p,np.trace(p@e)/2*p) for e in compressed));maxproj=max(maxproj,err(p@p,p))
    n=rng.normal(size=7);n/=np.linalg.norm(n);p=P6(n);maxproj=max(maxproj,err(p@p,p))
assert max(worst,maxproj)<1e-10;ys['sample_KL_residual']=worst
# Exact invariant rotor sectors, dimensionless kinetic scale t=1.
rot=[];rot6=[]
b6=np.array([np.sqrt(3/7),-np.sqrt(1/2),-np.sqrt(1/14)])
M=np.outer(b6,b6)
def basis6(n,v):return np.column_stack([v,1j*J(n)@v/np.sqrt(6/7),(np.outer(n,n)-np.eye(7)/7)@v/np.sqrt(6/49)])
for _ in range(40):
    n=rng.normal(size=7);n/=np.linalg.norm(n);v=rng.normal(size=7);B=basis6(n,v);assert err(P6(n)@B,B@M)<1e-10
os['rotor_projector_matrix']=M.tolist();os['rotor_projected_energy']=float(np.trace(M@np.diag([0,6,14])))
for gap in [2,5,10,25,100]:
    H=np.array([[gap/2,-gap/2],[-gap/2,4+gap/2]]);vals,vecs=np.linalg.eigh(H);u=vecs[:,0];leak=abs(np.dot([1,-1],u))**2/2
    assert abs(leak-(1-gap/math.sqrt(gap*gap+16))/2)<1e-12
    # Compression of physical XIII I in autonomous four-state multiplet:
    # averaged Clifford conjugation gives -3/5 times gamma_0.
    coeff=float(abs(u[0])**2-3*abs(u[1])**2/5)
    assert err(sum(g@G[0]@g for g in G)/5,-3*G[0]/5)<1e-10 and coeff>=.2
    rot.append(dict(gap_over_t=gap,low_energy_over_t=float(vals[0]),leakage=float(leak),global_erasure_obstruction=coeff))
    H=np.diag([0,6,14])+gap*(np.eye(3)-M);vals,vecs=np.linalg.eigh(H);u=vecs[:,0];rot6.append(dict(gap_over_t=gap,low_energy_over_t=float(vals[0]),leakage=float((u.conj()@(np.eye(3)-M)@u).real)))
# Wilson map exact degree by north-pole preimage counting.
def degree(d,m):return sum((-1)**j*math.comb(d,j) for j in range(d+1) if m+d-2*j>0)
phases={str(d):[dict(mass=m,degree=degree(d,m)) for m in range(-d-1,d+2,2)] for d in [4,6]}
slab=[];N=32
for m in [-5,-3.5,-3,-2.5,-1]:
    T=(G[4]-1j*G[3])/2;H=np.kron(np.eye(N),(m+3)*G[4])+np.kron(np.eye(N,k=1),T)+np.kron(np.eye(N,k=-1),T.conj().T)
    ev=np.linalg.eigvalsh(H);slab.append(dict(mass=m,min_abs_energy=float(min(abs(ev)))))
assert slab[2]['min_abs_energy']<1e-10 and slab[0]['min_abs_energy']>.9
clock=[dict(theta=t,circle_length=math.sqrt(t*(2*math.pi-t)),two_pulse_length=math.pi) for t in [math.pi/100,math.pi/8,math.pi/4,math.pi/2,math.pi]]
result=dict(yang=ys,octonion=os,rotor_s4=rot,rotor_s6=rot6,wilson_degrees=phases,slab=slab,clock=clock,max_projector_residual=maxproj)

# Additional discrete link spectrum, Yang and octonion.
link=[]
for t in np.linspace(0,math.pi,17):
    n=np.eye(7)[-1];m=math.cos(t)*n+math.sin(t)*np.eye(7)[0];p=P6(n);c=(1+math.cos(t))/2
    ev=np.linalg.eigvalsh(p@P6(m)@p)[-3:];assert err(ev,[c*c,c,c])<1e-10
    p=(np.eye(4)+G[4])/2;pm=(np.eye(4)+math.cos(t)*G[4]+math.sin(t)*G[0])/2
    assert err(np.linalg.eigvalsh(p@pm@p)[-2:],[c,c])<1e-10
    link.append(dict(theta=float(t),octonion=ev.tolist(),yang=[c,c]))
result['link_spectra']=link
# Triangle determinant phase diagnostic.
ph=[]
for _ in range(100):
    ns=rng.normal(size=(3,7));ns/=np.linalg.norm(ns,axis=1)[:,None];ps=[P6(n) for n in ns]
    v=np.linalg.eigh(ps[0])[1][:,-3:];a=np.linalg.det(v.conj().T@ps[1]@ps[2]@v)
    ph.append(abs(np.angle(a)))
result['triangle_determinant_max_phase']=max(ph)

if __name__=='__main__':
    print(json.dumps(result,indent=2))
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
