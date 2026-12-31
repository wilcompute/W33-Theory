#!/usr/bin/env python3
"""Dimension from local colored exchanges: exact finite census and matter energy."""
import itertools as it, math, json
from pathlib import Path
import numpy as np
from collections import Counter
from scipy.linalg import eigvalsh

def cycles(p):
    seen=set(); out=[]
    for i in range(len(p)):
        if i in seen: continue
        j=i; n=0
        while j not in seen: seen.add(j);n+=1;j=int(p[j])
        out.append(n)
    return out

def route(P, colors):
    # A->B uses P; B->A uses inverse; three-color word repeated twice.
    inv=[np.argsort(p) for p in P]; w=np.arange(len(P[0]))
    for k,c in enumerate(colors*2): w=(P[c] if k%2==0 else inv[c])[w]
    return w

def defect(P):
    return sum(np.count_nonzero(route(P,c)!=np.arange(len(P[0]))) for c in it.combinations(range(4),3))

def face_energy(m,h,D=1):
    k=np.arange(3*m)
    return -float(np.sqrt(D*D+2*h*h+2*h*h*np.cos(2*np.pi*k/(3*m))).sum())

def energy(P,h):
    return sum(sum(face_energy(m,h) for m in cycles(route(P,c))) for c in it.combinations(range(4),3))

def enumerate_small(n):
    I=np.arange(n)
    ds=[np.array(p) for p in it.permutations(range(n)) if all(i!=j for i,j in enumerate(p))]
    nall=0;flat=0; hist=Counter(); eh=Counter()
    for a in ds:
      for b in ds:
        if np.any(a==b): continue
        for c in ds:
          if np.any(a==c) or np.any(b==c):continue
          P=[I,a,b,c]; nall+=1
          f=defect(P); hist[int(f)]+=1
          direct=all(np.array_equal(x[y],y[x]) for x,y in it.combinations(P[1:],2))
          assert (f==0)==direct
          if f==0:flat+=1
          e=energy(P,.43)-12*n*face_energy(1,.43)/3
          assert (abs(e)<1e-9)==(f==0)
          assert e>=-1e-9
          if f:eh[round(e,9)]+=1
    return dict(n=n,graphs=nall,flat=flat,defects=dict(sorted(hist.items())),first_excited_energy=min(eh) if eh else None)
def norm(v):
    return (sum(abs(x) for x in v)+abs(sum(v)))//2
def ball(k):
    return 1+sum(10*j*j+2 for j in range(1,k+1))
def prime_census(p):
    a=np.arange(p); x,y=np.meshgrid(a,a,indexing='ij')
    good=(x>1)&(y>1)&(x!=y); N=int(good.sum()); assert N==(p-2)*(p-3)
    nearest=np.zeros((p,p),dtype=np.int16)
    cap=2*math.ceil(p**(1/3))
    for rad in range(1,cap+1):
      for v in it.product(range(-rad,rad+1),repeat=3):
        if not any(v) or norm(v)!=rad or next(q for q in v if q)!=abs(next(q for q in v if q)):continue
        if math.gcd(*v)!=1:continue
        r,s,t=v
        if t:
          yy=(-r-s*a)*pow(t,-1,p)%p
          z=(nearest[a,yy]==0)
          nearest[a[z],yy[z]]=rad
        elif s:
          xx=(-r*pow(s,-1,p))%p
          z=nearest[xx,:]==0;nearest[xx,a[z]]=rad
      if np.all(nearest[good]>0):break
    assert np.all(nearest[good]>0)
    hist=dict(sorted(Counter(map(int,nearest[good])).items()))
    # Pair root ball collision iff shortest relation <=2k.
    k=max(1,int(p**(1/3)/4))
    fail=sum(ct for r,ct in hist.items() if r<=2*k)
    bound=min(1,(ball(2*k)-1)/2*(p+1)/N)
    assert fail/N<=bound+1e-12
    return dict(prime=p,flat_sectors=N,shortest_relation_hist=hist,median_relation=float(np.median(nearest[good])),radius_sample=k,ball_injective_fraction=1-fail/N,union_lower_bound=1-bound)

def spectral(p,seed=0,n=150):
    rng=np.random.default_rng(seed); k=np.arange(1,p); phases=lambda q:np.exp(2j*np.pi*k*q/p)
    def gap(x,y):
        return float(np.min(4-np.abs(1+phases(1)+phases(x)+phases(y))))
    vals=[]
    for _ in range(n):
        x,y=rng.choice(np.arange(2,p),2,replace=False); vals.append(gap(x,y))
    g=gap(2,3)
    return dict(prime=p,thin_gap=g,thin_gap_times_p2=g*p*p,median_gap=float(np.median(vals)),median_gap_times_p_2_3=float(np.median(vals)*p**(2/3)),random_samples=n)
def surgery():
    n=61; P=[(np.arange(n)+s)%n for s in (0,1,8,19)]; dh=[]
    assert defect(P)==0
    for j in range(1,4):
      for a,b in it.combinations(range(n),2):
        pp=[p.copy() for p in P]; pp[j][[a,b]]=pp[j][[b,a]]
        if any(np.any(x==y) for x,y in it.combinations(pp,2)):continue
        f=defect(pp)
        assert f>0
        dh.append(f)
    return dict(legal_one_switches=len(dh),defects=dict(sorted(Counter(map(int,dh)).items())))
def dense_replay():
    rng=np.random.default_rng(77); rows=[]
    for n in (5,7,11):
      for _ in range(5):
        P=[rng.permutation(n) for j in range(4)]
        for colors in it.combinations(range(4),3):
          X=np.zeros((6*n,6*n)); j0=np.arange(n); inv=[np.argsort(p) for p in P]
          for s,c in enumerate(colors*2):
            out=(P[c] if s%2==0 else inv[c])[j0]; X[((s+1)%6)*n+out,s*n+j0]=1
          Gamma=np.diag(np.repeat([1,-1]*3,n))
          for h in (.1,.7,2.):
            H=Gamma-h*(X+X.T); ev=eigvalsh(H); actual=ev[ev<0].sum()
            pred=sum(face_energy(m,h) for m in cycles(route(P,colors)))
            rows.append(abs(actual-pred))
    assert max(rows)<1e-10
    return dict(cases=len(rows),max_residual=max(rows))
def main():
    # Verify FCC A3 ball count by enumeration.
    for k in range(1,9):
        assert sum(norm(v)<=k for v in it.product(range(-k,k+1),repeat=3))==ball(k)
    # Matter energy strict for all sampled cycles, all coupling regimes.
    deltas=[]
    for h in (.01,.1,.4,1,3,10):
        for m in range(2,31):
            d=face_energy(m,h)-m*face_energy(1,h)
            assert d>=-1e-12
            if h>=.1: assert d>0
            deltas.append(d)
    out=dict(small_census=[enumerate_small(n) for n in (4,5)],prime_census=[prime_census(p) for p in (31,101,401,1601)],spectra=[spectral(p) for p in (101,401,1601,6421)],one_switch=surgery(),dense_replay=dense_replay(),fcc_ball_checks=8,all_coupling_energy_samples=len(deltas))
    path=Path(__file__).with_suffix('.json'); path.write_text(json.dumps(out,indent=2)+'\n'); print(json.dumps(out,indent=2))
if __name__=='__main__':main()
