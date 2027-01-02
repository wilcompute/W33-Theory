"""Exact spin-register-assisted dimer scale; geometric coefficient comparator."""
from itertools import combinations, product
from pathlib import Path
import json, math
import numpy as np

D=np.array([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)])
LOOK={tuple(d):i for i,d in enumerate(D)}
def faces():
    out=[]
    for p,q in combinations(D,2):
        for j in D:
            w=p-j
            if not np.any(w):continue
            if next(x for x in w if x)<0:continue
            k=q-w
            if tuple(k) not in LOOK:continue
            out.append([(np.zeros(3,int),LOOK[tuple(p)]),(np.zeros(3,int),LOOK[tuple(q)]),(w,LOOK[tuple(k)]),(w,LOOK[tuple(j)])])
    assert len(out)==9
    return out
SQ=faces()
def curl(k):
    C=np.zeros((9,7),complex)
    for i,face in enumerate(SQ):
        for z,(x,j) in zip((1,-1,1,-1),face):
            C[i,j]+=z*np.exp(1j*(x+D[j]/2)@k)
    G=np.array([np.exp(1j*D@k/2),-np.exp(-1j*D@k/2)]).T
    assert np.linalg.norm(C@G)<1e-12
    return C

def dimer(t,T,a,Delta=1):
    return np.array([[0,T,0],[T,0,Delta],[0,Delta,t*a]],float)
def low(t,T,a,Delta=1):
    # fixed-point evaluation avoids cancellation between large branches
    x=t*T*T*a/(Delta*Delta+T*T)
    for _ in range(20):x=t*T*T*a/(Delta*Delta+T*T+t*a*x-x*x)
    assert abs(x-np.linalg.eigvalsh(dimer(t,T,a,Delta))[1])<2e-13
    return x

def dicke(S,m):
    # Every primitive binary raise has the same unit amplitude.
    n=2*S; k=S+m
    src=set(sum(1<<i for i in row)for row in combinations(range(n),k))
    dst=set(sum(1<<i for i in row)for row in combinations(range(n),k+1))
    counts={a:0 for a in dst}
    for a in src:
        for j in range(n):
            if not(a>>j&1): counts[a|1<<j]+=1
    assert set(counts.values())=={k+1}
    amplitude=(k+1)*math.sqrt(len(dst)/len(src))
    assert abs(amplitude-math.sqrt((S-m)*(S+m+1)))<1e-12
    # Physical one-particle dimer and spin register (three matter orbitals).
    # Q=m-n_b-n_c: a has m, b,c have m+1. Construct exactly in full basis.
    labels=[(orb,mask) for orb in range(3) for mask in range(1<<n)] if n<=6 else []
    if labels:
        Q=np.array([mask.bit_count()-S-(orb!=0) for orb,mask in labels])
        QA=np.array([mask.bit_count()-S+(orb==0) for orb,mask in labels])
        QB=np.array([-mask.bit_count()+S+(orb!=0) for orb,mask in labels])
        assert np.all(QA==Q+1) and np.all(QB==-Q)
        lookup={x:i for i,x in enumerate(labels)}
        H=np.zeros((len(labels),len(labels)))
        t=.037; Delta=1.; a=.6
        for idx,(orb,mask) in enumerate(labels):
            if orb==0:
                for j in range(n):
                    if not(mask>>j&1):
                        v=lookup[1,mask|1<<j];H[idx,v]=H[v,idx]=t
            if orb==1:
                v=lookup[2,mask];H[idx,v]=H[v,idx]=Delta
            if orb==2:H[idx,idx]=t*a
        assert not np.any(H*(Q[:,None]-Q))
        assert not np.any(H*(QA[:,None]-QA)) and not np.any(H*(QB[:,None]-QB))
        V=np.zeros((len(labels),3))
        for i,(orb,mask) in enumerate(labels):
            if orb==0 and mask in src:V[i,0]=1/math.sqrt(len(src))
            if orb==1 and mask in dst:V[i,1]=1/math.sqrt(len(dst))
            if orb==2 and mask in dst:V[i,2]=1/math.sqrt(len(dst))
        H3=dimer(t,t*amplitude,a)
        assert np.max(abs(H@V-V@H3))<1e-14
    return dict(S=S,m=m,binary_flavors=n,primitive_raises=sum(counts.values()),amplitude=amplitude,full_CAR_oneparticle_checks=bool(labels))

def scale(S,p):
    m=-S//7; t=S**(-p); Delta=1.; L=math.sqrt((S-m)*(S+m+1))
    T=t*L; f=t*T*T/(Delta*Delta+T*T)
    g=S*S*t**3; fc=(48/49)*g
    # Matter target slope 2 is exactly the previous dimer comparator.
    c_ph=math.sqrt(10)*fc; c_spin=2*f
    # Same curl incidence: coherent ten identical copies, not rescaled link hops.
    c_vec=math.sqrt(10)*f
    ratio=f/fc
    exact=(1+7/(6*S))/(1+T*T)
    assert abs(ratio-exact)<1e-12
    derivative=(low(t,T,1e-5)-low(t,T,-1e-5))/2e-5
    assert abs(derivative-f)<2e-11*max(1,f)
    eps=low(t,T,1)
    # Curvature-energy cost, with F=g sans supplied holonomy-dependent factor.
    return dict(S=S,p=p,m=m,primitive_t=t,collective_leg=T,low_slope=f,natural_scale=fc,
       c_photon=c_ph,c_spinor=c_spin,c_matching_vector_comparator=c_vec,
       matching_vector_ratio=c_vec/c_ph,spinor_ratio=c_spin/c_ph,
       gap=eps,curvature_cost_relative_to_g=g/(2*eps),old_curvature_cost_relative=g/(2*low(t,t,1.)))

def geometry():
    rows=[]
    for R in (8,32,128,512):
      for direction in ((1,0,0),(1,1,0),(1,1,1)):
        k=2*np.pi/R*np.asarray(direction)
        C=curl(k)
        sv=np.linalg.svd(C,compute_uv=False)
        acoustic=sv[-4:-2] # sorted descending: 3 optics, 2 acoustic, 2 gauge null
        assert len(sv)==7 and max(sv[-2:])<1e-12
        # Ten identical microscopic path copies; each has the same +/- incidence entries.
        J=np.vstack([C]*10)
        ss=np.linalg.svd(J,compute_uv=False)
        assert max(abs(ss-math.sqrt(10)*sv))<1e-12
        # Actual finite bright-band low roots and photon dispersion.
        S=28;t=S**(-1.7); m=-S//7
        T=t*math.sqrt((S-m)*(S+m+1)); f=t*T*T/(1+T*T)
        a=ss[-4:-2]
        matter=[low(t,T,x) for x in a]
        gauge=math.sqrt(10)*(48/49)*S*S*t**3*acoustic
        rows.append(dict(R=R,direction=direction,k=float(np.linalg.norm(k)),acoustic=acoustic.tolist(),
                     matter=__import__('builtins').list(matter),gauge=gauge.tolist(),
                     vector_velocity=(np.array(matter)/np.linalg.norm(k)/f).tolist(),
                     gauge_velocity_normalized=(gauge/np.linalg.norm(k)/((48/49)*S*S*t**3)).tolist(),
                     curl_replication_error=float(max(abs(ss-math.sqrt(10)*sv))),
                     dark_zero_modes=int(97-2*np.sum(sv>1e-10))))
    return rows

def main():
    micro=[dicke(S,m)for S in (1,2,3,7) for m in range(-S,S)]
    rows=[scale(S,p)for S in (7,14,28,56,112,224,448,896) for p in (1.4,1.5,1.7,1.9)]
    geom=geometry()
    # Fluctuations in the initial flux change enhancement only at controlled rate.
    flux=[]
    for S in (7,28,112,448,1792):
        for z in (-1,0,1):
            m=-S//7+z*int(math.sqrt(S));L2=(S-m)*(S+m+1)
            flux.append(dict(S=S,m=m,normalized=L2/S**2,deviation=abs(L2/S**2-48/49)))
    out=dict(micro=micro,rows=rows,geometry=geom,flux=flux,
        scope='Exact neutral/charged auxiliary dimer in a single Gauss register plus supplied Bloch target; common photon-scale exponent/filling, geometric comparison uses replicated vector curl and is not a Weyl matter derivation.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('verified',len(micro),len(rows),len(geom),len(flux))
    print(rows[-1])
    print(geom[-3])
if __name__=='__main__':main()
