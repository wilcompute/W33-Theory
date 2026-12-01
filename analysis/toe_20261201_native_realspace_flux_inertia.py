"""Native 80-site W33 voltage-cover real-space overlap index via exact inertia Schur reduction."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
import numpy as np,json
from scipy.linalg import eigvalsh,solve
from pathlib import Path
from w33_pass11970_native_wilson_dirac import construction
from w33_pass11977_native_overlap import clifford
R=Path(__file__).resolve().parent.parent
ed,volts,J,*_=construction();gamma,g5=clifford();r=10.;rt=1.
volts=np.asarray(volts,dtype=int);ed=np.asarray(ed,dtype=int)
boundary=sorted(map(int,set(ed[np.any(volts!=0,axis=1)].ravel())))
interior=sorted(set(range(80))-set(boundary))
bs=np.array([4*v+s for v in boundary for s in range(4)])
ii=np.array([4*v+s for v in interior for s in range(4)])
nb=len(bs);bi={v:i for i,v in enumerate(boundary)}
base=np.kron(np.eye(80),4*r*g5).astype(complex)
for e,(a,b) in enumerate(ed):
    if np.any(volts[e]):continue
    block=g5@(-r*np.eye(4)+sum(gamma[k]*J[e,k]/2 for k in range(3)))
    base[4*a:4*a+4,4*b:4*b+4]+=block
    base[4*b:4*b+4,4*a:4*a+4]+=block.conj().T
def run(L,T,q,p,m,full=False):
    # Magnetic cell x in Z_L,y length1,z length1,t in Z_T.
    # y links exp(+2pi i q x/L), z links exp(-2pi i p t/T).
    # This gives F_xy and F_zt with the same sign.
    blocks=[];neg=0;mingap=1e9
    for j in range(T):
        w=2*np.pi*j/T
        A=base+np.kron(np.eye(80),g5@((rt*(1-np.cos(w))-m)*np.eye(4)+1j*gamma[3]*np.sin(w)))
        C=A[np.ix_(ii,ii)];B=A[np.ix_(bs,ii)];ev=eigvalsh(C,check_finite=False)
        neg+=L*int(sum(ev<0));mingap=min(mingap,float(min(abs(ev))))
        blocks.append(A[np.ix_(bs,bs)]-B@solve(C,B.conj().T,assume_a='her',check_finite=False))
    # Fourier convention e^(i w t): row t, column t+d.
    coeff=np.fft.fft(np.asarray(blocks),axis=0)/T
    S=np.zeros((L*T*nb,L*T*nb),complex)
    def sl(x,t):return slice((x*T+t)*nb,(x*T+t+1)*nb)
    for x in range(L):
        for t in range(T):
            for dt in range(T):S[sl(x,t),sl(x,(t+dt)%T)]+=coeff[dt]
            for e,(a,b) in enumerate(ed):
                v=volts[e]
                if not np.any(v):continue
                assert sum(v)==1 and min(v)==0
                phase=np.exp(2j*np.pi*(q*x*v[1]/L-p*t*v[2]/T))
                aa=(x*T+t)*nb+4*bi[a];bb=(((x+v[0])%L)*T+t)*nb+4*bi[b]
                B=phase*g5@(-r*np.eye(4)+sum(gamma[k]*J[e,k]/2 for k in range(3)))
                S[aa:aa+4,bb:bb+4]+=B;S[bb:bb+4,aa:aa+4]+=B.conj().T
    assert np.max(abs(S-S.conj().T))<1e-10
    ev=eigvalsh(S,check_finite=False);neg+=int(sum(ev<0))
    dim=L*T*320;index=neg-dim//2
    row=dict(L=L,T=T,q=q,p=p,m=m,index=index,dim=dim,reduced_dim=len(ev),schur_gap=float(min(abs(ev))),interior_gap=mingap)
    print(json.dumps(row),flush=True);return row
rows=[]
for L,T,q,p,m in [(6,6,0,0,.5),(6,6,1,1,.5),(6,6,1,1,1.),(6,6,1,1,2.),(6,6,1,1,3.),(8,8,1,1,.5),(8,8,1,1,1.),(8,8,1,1,2.),(8,8,1,1,3.),(8,8,-1,1,1.),(8,8,1,0,1.)]:
    rows.append(run(L,T,q,p,m))
(R/'data'/'toe_20261201_native_realspace_flux_inertia.json').write_text(json.dumps(dict(boundary=boundary,rows=rows),indent=2)+'\n')
