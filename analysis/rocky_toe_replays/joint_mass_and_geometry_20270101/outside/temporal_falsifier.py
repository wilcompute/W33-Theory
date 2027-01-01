"""Temporal memory dimension: native point/line witnesses and tight cut compression.
Standalone NumPy, deterministic; writes temporal_falsifier.json.
"""
import itertools as it, json, math
from fractions import Fraction
from pathlib import Path
import numpy as np
q=3; omega=np.exp(2j*np.pi/q)
def labels(n,p=q): return np.array(list(it.product(range(p),repeat=n)),dtype=np.int64)
def monomial(w):
    a=labels(len(w)//2);x=w[::2];z=w[1::2]
    power=(a@z+pow(2,-1,q)*int(x@z))%q
    perm=(a+x)%q@(q**np.arange(len(x)-1,-1,-1))
    return perm,omega**power
def pair(v,w):
    return int(v[::2]@w[1::2]-v[1::2]@w[::2])%q
def projector(S):
    N=q**(S.shape[1]//2);P=np.zeros((N,N),complex)
    for a in labels(len(S)):
        p,u=monomial((a@S)%q)
        P[p,np.arange(N)]+=u/q**len(S)
    return P
def expect(rho,w):
    p,u=monomial(w)
    return (rho[np.arange(len(p)),p]*u).sum()
def conjugate(rho,w):
    p,u=monomial(w);out=np.zeros_like(rho)
    out[np.ix_(p,p)]=rho*u[:,None]*u[None,:].conj()
    return out
def prefix_pairs(S,j):
    """Return nondegenerate symplectic component of past projection via row operations."""
    rows=[v.copy() for v in S];B=[]
    while True:
        hit=next(((i,k) for i,v in enumerate(rows) for k in range(i+1,len(rows)) if pair(v[:4*j],rows[k][:4*j])),None)
        if hit is None:return np.array(B),len(rows)
        a,b=hit;x=rows[a];z=rows[b]*pow(pair(x[:4*j],rows[b][:4*j]),-1,q)%q
        B.extend([x,z])
        rows=[(v-pair(v[:4*j],z[:4*j])*x+pair(v[:4*j],x[:4*j])*z)%q for i,v in enumerate(rows) if i not in (a,b)]
def ray(v):
    v=np.asarray(v)%q;i=next(i for i,a in enumerate(v) if a)
    return tuple((v*pow(int(v[i]),-1,q)%q).tolist())
def axis_contexts(e):
    points=sorted({ray(a) for a in labels(2*e) if np.any(a)})
    if e==1: lines=[(p,) for p in points]
    elif e==2:
        lines=set()
        for a,b in it.combinations(points,2):
            a=np.array(a);b=np.array(b)
            if pair(a,b)==0:
                L=tuple(sorted({ray(x*a+y*b) for x,y in it.product(range(q),repeat=2) if x or y}))
                lines.add(L)
        lines=sorted(lines)
        assert len(points)==len(lines)==40 and all(len(L)==4 for L in lines)
        assert all(sum(p in L for L in lines)==4 for p in points)
    else: raise ValueError
    return points,lines
def causal_residual(rho,n):
    err=0.
    for t in range(n,0,-1):
        k=q**(2*t-1);R=np.trace(rho.reshape(k,q,k,q),axis1=1,axis2=3)
        k0=k//q;rho=np.trace(R.reshape(k0,q,k0,q),axis1=1,axis2=3)
        err=max(err,float(np.max(abs(R-np.kron(rho,np.eye(q)/q)))))
    return err
def bell_rows(a,b,n=3):
    x=np.zeros(4*n,dtype=np.int64);z=x.copy();x[[2*a,2*b]]=1;z[2*a+1]=1;z[2*b+1]=q-1
    return x,z
def cyclic_channel(d,D):
    """D-dimensional compression with d equiprobable translated intervals."""
    K=np.array([[(int((j-r)%d<D))/math.sqrt(D) for j in range(d)] for r in range(d)])
    G=K.T@K
    probs=np.abs(np.fft.fft(np.r_[np.ones(D),np.zeros(d-D)]))**2/(d*D)
    # Choi-supported Schur matrix G/d; Fourier spectrum gives orthogonal Bell probabilities.
    vals=np.linalg.eigvalsh(G/d)
    err=max(np.max(abs(np.diag(G)-1)),abs(probs.sum()-1),abs(probs[0]-D/d),np.max(abs(np.sort(probs)-vals)))
    assert err<1e-12
    return {"d":d,"D":D,"label_count":d,"identity":float(probs[0]),"orthogonal_phase_distribution":probs.tolist(),"error":float(err)}
def subset_channel(d,D):
    subs=list(it.combinations(range(d),D));den=math.comb(d-1,D-1)
    masks=np.zeros((len(subs),d))
    for i,a in enumerate(subs):masks[i,list(a)]=1
    G=masks.T@masks/den
    alpha=Fraction(D-1,d-1)
    want=(1-float(alpha))*np.eye(d)+float(alpha)*np.ones((d,d))
    err=float(np.max(abs(G-want)));assert err<1e-14
    # normalized Choi is supported on correlated diagonal |j,j>
    T=G/d-np.ones((d,d))/d
    dist=float(np.abs(np.linalg.eigvalsh(T)).sum()/2)
    assert abs(dist-(1-D/d))<1e-14
    return {"D":D,"branches":len(subs),"alpha":str(alpha),"distance":dist,"error":err}
def witness(B,rho,points,lines):
    ex={}
    for a in labels(len(B)):
        ex[tuple(a)]=expect(rho,(a@B)%q)
    f=sum(ex.values()).real/q**len(B)
    def pscore(vs):
        return float(np.mean([sum(ex[tuple((np.asarray(v)*j)%q)] for j in range(1,q)).real/q+1/q for v in vs]))
    P=pscore(points)
    # line projector = (I+sum_{axis in line} sum_{j=1}^{q-1}g_axis^j)/q^e
    L=float(np.mean([(1+sum(sum(ex[tuple((np.asarray(v)*j)%q)] for j in range(1,q)).real for v in L))/q**(len(B)//2) for L in lines]))
    d=q**(len(B)//2)
    a=Fraction(d*d-q,q*(d*d-1))
    b=1-a
    assert abs(P-float(a+b*f))<1e-12 and abs(L-(1+d*f)/(d+1))<1e-12
    return f,P,L

def main():
    rows2=list(bell_rows(0,3))+list(bell_rows(1,5))
    rows1=list(bell_rows(0,3))+[bell_rows(1,5)[1]]
    cases=[]
    rng=np.random.default_rng(1107)
    for name,S in [("two_delayed_quantum_coordinates",np.array(rows2)),("one_quantum_one_classical",np.array(rows1))]:
      # invertible generator-basis scrambling preserves the group, to exercise extraction
      for _ in range(18):
          a,b=rng.choice(len(S),size=2,replace=False);S[a]=(S[a]+S[b]*int(rng.integers(1,q)))%q
      assert all(pair(a,b)==0 for a in S for b in S)
      P=projector(S);rho=P/np.trace(P).real
      assert causal_residual(rho,3)<1e-13
      B,r=prefix_pairs(S,1);e=len(B)//2;d=q**e
      pts,lines=axis_contexts(e)
      assert all(pair(B[i,:4],B[k,:4])==((1 if i%2==0 else -1)%q if (i^1)==k else 0) for i in range(len(B)) for k in range(len(B)))
      phases=[]
      for a in labels(e):
          w=np.zeros(S.shape[1],dtype=np.int64);w[:4]=(a@B[1::2,:4])%q
          phases.append(conjugate(rho,w))
      phase_scores=[witness(B,x,pts,lines)[0] for x in phases]
      assert max(abs(phase_scores[i]-(1 if i==0 else 0)) for i in range(d))<1e-12
      dephased=sum(phases)/d
      tests=[]
      for D in sorted(set([1,2,3,d-1,d])):
          if D>d:continue
          a=(D-1)/(d-1);approx=a*rho+(1-a)*dephased
          f,pw,lw=witness(B,approx,pts,lines)
          dist=float(np.abs(np.linalg.eigvalsh(approx-rho)).sum()/2)
          err=causal_residual(approx,3)
          assert max(abs(f-D/d),abs(dist-(1-D/d)),err)<1e-11
          tests.append({"D":D,"bell_accept":f,"point_accept":pw,"line_accept":lw,"trace_distance":dist,"causality_residual":err})
      cases.append({"name":name,"support":S.tolist(),"bell_subgroup":B.tolist(),"e":e,"d":d,"radical_rows":r,"point_count":len(pts),"line_count":len(lines),"axis_points":pts,"line_contexts":lines,"orthogonal_phase_scores":phase_scores,"controls":tests})
    # Arbitrary nonstabilizer states of Schmidt rank <= D: verify universal witness bound numerically.
    rand=[]
    for d in (3,9,27):
      for D in (1,2,3,min(7,d)):
          if D>d:continue
          vals=[]
          for _ in range(100):
              A=rng.standard_normal((d,D))+1j*rng.standard_normal((d,D));B=rng.standard_normal((D,d))+1j*rng.standard_normal((D,d))
              M=A@B;M/=np.linalg.norm(M);vals.append(float(abs(np.trace(M))**2/d))
          assert max(vals)<=D/d+1e-12
          rand.append({"d":d,"D":D,"checks":len(vals),"max_random":max(vals),"exact_bound":D/d})
    # Event-ready no-postselection bounds for the explicit two-delay Bell target.
    # The 40 point rays have 8 weight-two and 32 weight-four physical strings.
    B=np.array(cases[0]["bell_subgroup"])
    counts={}
    for v in cases[0]["axis_points"]:
        w=np.asarray(v)@B%q
        k=int(np.count_nonzero(np.any(w.reshape(-1,2),axis=1)))
        counts[k]=counts.get(k,0)+1
    assert counts=={2:8,4:32}
    pt=.55;lt=.4
    eta_point=math.sqrt((-.2+math.sqrt(.2**2+4*.8*pt))/(2*.8))
    eta_line=lt**.25
    assert abs(.2*eta_point**2+.8*eta_point**4-pt)<1e-14
    assert abs(eta_line**4-lt)<1e-14
    confidence={"alpha":1e-6,"all_pass_trials_point":math.ceil(math.log(1e-6)/math.log(pt)),"all_pass_trials_line":math.ceil(math.log(1e-6)/math.log(lt)),"physical_string_weights":counts,"independent_local_detection_threshold_point":eta_point,"independent_four_output_detection_threshold_line":eta_line}
    result={"confidence_controls":confidence,"cases":cases,"pascal_subset":[subset_channel(d,D) | {"d":d} for d in (3,9) for D in range(1,d+1)],"cyclic_intervals":[cyclic_channel(d,D) for d in (3,9,27,81) for D in sorted(set([1,2,3,d-1,d])) if D<=d],"nonstabilizer_controls":rand}
    for c in cases: print(c["name"],c["point_count"],c["line_count"],c["controls"])
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print("PASS complete tight temporal Choi, subset, cyclic and random Schmidt controls")
if __name__=="__main__":main()
