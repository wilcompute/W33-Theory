"""Robust hybrid capacity: exact packing bound and constructive canonical state controls."""
import numpy as np
from fractions import Fraction as F
from pathlib import Path
import math,json,itertools

def bound(D,C,d,f):
    s,r=divmod(d,D)
    return (F(min(C,f*s))+F(r,D)*min(f,max(0,C-f*s)))/C

def compositions(C,f):
    if f==1:yield (C,);return
    for k in range(C+1):
        for tail in compositions(C-k,f-1):yield (k,)+tail

def packing(D,C,d,f):
    s,r=divmod(d,D); seats=[];alpha=0
    for j in range(f):
        for b in range(s):
            if alpha>=C:break
            seats.append((alpha,j,b*D,D));alpha+=1
    for j in range(f):
        if alpha>=C or r==0:break
        seats.append((alpha,j,s*D,r));alpha+=1
    return seats

def sqrtm(A):
    l,v=np.linalg.eigh((A+A.conj().T)/2)
    return (v*np.sqrt(np.maximum(l,0)))@v.conj().T

def actual(D,C,d,f):
    seats=packing(D,C,d,f)
    h=np.zeros(C)
    for a,s,b,r in seats:h[a]=r/D
    H=h.sum()
    if H==0:raise AssertionError('d,f positive')
    b=float(bound(D,C,d,f));assert abs(H/C-b)<1e-12
    # Physical memory-to-output decoder Kraus map for each classical branch.
    # Output is flag qutrit/qudit register of dimension C, and Bell system D.
    outputdim=C*D;K={}
    for s in range(f):
        ks=[];used=np.zeros(d,bool)
        for a,ss,start,r in seats:
            if s!=ss:continue
            V=np.zeros((outputdim,d),complex)
            for i in range(r):V[a*D+i,start+i]=1;used[start+i]=True
            ks.append(V)
        for i in np.flatnonzero(~used):
            V=np.zeros((outputdim,d),complex);V[0,i]=1;ks.append(V)
        assert np.linalg.norm(sum(v.conj().T@v for v in ks)-np.eye(d))<1e-12
        K[s]=ks
    # Choi-region canonical state. A consists of classical flag and D-reference.
    # Prepare uniform label and truncated Bell per occupied block; unassigned
    # labels are sent through any fixed occupied block, which fails the match.
    # For fidelity-optimal distribution p(alpha)=h_alpha/H, omit zero weight.
    B=np.zeros((outputdim**2,outputdim**2),complex);uniform_score=0.;max_joint_err=0.
    target=np.zeros_like(B);bells=[]
    for a in range(C):
        idx=[(a*D+i)*outputdim+a*D+i for i in range(D)]
        bell=np.zeros(outputdim**2,complex);bell[idx]=1/math.sqrt(D)
        target+=np.outer(bell,bell.conj())/C;bells.append(bell)
    for a,s,start,r in seats:
        p=np.zeros(outputdim*d,complex)
        for i in range(r):p[(a*D+i)*d+start+i]=1/math.sqrt(r)
        supported=np.zeros((outputdim**2,outputdim**2),complex)
        for V in K[s]:
            out=p.reshape(outputdim,d)@V.T
            z=out.ravel();supported+=np.outer(z,z.conj())
        idx=[(a*D+i)*outputdim+a*D+i for i in range(D)]
        bell=np.zeros(outputdim**2,complex);bell[idx]=1/math.sqrt(D)
        hit=float(np.real(bell.conj()@supported@bell))
        max_joint_err=max(max_joint_err,abs(hit-r/D));uniform_score+=hit/C
        B+=(h[a]/H)*supported
    V=np.column_stack(bells);assert np.linalg.norm(V.conj().T@V-np.eye(C))<1e-12
    # Work on the exact target support, avoiding square roots of a large numerical nullspace.
    Fid=float(np.trace(sqrtm(V.conj().T@B@V/C)).real**2)
    assert abs(Fid-b)<2e-12 and abs(uniform_score-b)<1e-12
    return dict(D=D,C=C,d=d,f=f,bound=b,uniform_score=uniform_score,fidelity=float(min(1,Fid)),max_branch_error=max_joint_err,trace_lower=1-math.sqrt(b))

def main():
    exact=0;better=0
    for D in (1,2,3,5,9):
      for C in range(1,11):
       for d in range(1,3*D+1):
        for f in range(1,5):
         B=bound(D,C,d,f)
         best=max(sum(min(F(n),F(d,D))for n in ns)/C for ns in compositions(C,f))
         assert B==best
         if B==1:assert f*(d//D)>=C
         else:assert f*(d//D)<C
         better+=B<min(F(1),F(f*d,C*D));exact+=1
    # D*C up to 12; complete matrix-level instruments, independent SVD fidelity.
    rows=[actual(*args) for args in [(3,3,3,1),(3,3,5,2),(3,3,2,3),(3,3,9,1),(2,4,3,2),(2,4,2,2),(3,2,2,1),(3,2,4,1),(3,2,4,2),(2,2,1,1),(1,9,3,1),(1,9,4,2),(1,9,3,3)]]
    out=dict(exact_integer_checks=exact,strict_improvements_over_dimension_product=better,controls=rows,scope='Fidelity upper bound for normalized causal Choi state under any hybrid memory; equality for freely prepared canonical Bell+flag state task. Causal approximate target may have stricter bounds.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(exact,better,rows[:3])
if __name__=='__main__':main()
