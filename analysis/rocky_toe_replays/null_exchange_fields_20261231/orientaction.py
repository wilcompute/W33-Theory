"""Lorentzian K5 null-plane obstruction, repair and boost Ward coefficient."""
import itertools as it
from collections import Counter,defaultdict
import json,math
import numpy as np
import sympy as s
E=list(it.combinations(range(5),2))
D=s.Matrix([[int(i==a)-int(i==b) for a,b in E] for i in range(4)])
pairs=list(it.combinations(range(10),2))
trees=[S for S in it.combinations(range(10),4) if D[:,S].det()]
assert len(trees)==125
p0=[s.Rational(sum(i in S and j in S for S in trees),125) for i,j in pairs]
L=list(it.combinations(range(4),2)); idx=list(it.combinations_with_replacement(range(6),2))
bianchi=s.zeros(1,21)
for k,v in [((0,5),1),((1,4),-1),((2,3),1)]:
    bianchi[0,idx.index(k)]=v
basis=s.Matrix.hstack(*bianchi.nullspace())
W=[]
for i,j in pairs:
    b=[D[a,i]*D[c,j]-D[a,j]*D[c,i] for a,c in L]
    W.append(s.Matrix([[b[a]*b[c]*(1 if a==c else 2) for a,c in idx]])*basis)
W=s.Matrix.vstack(*W)
assert W.rank()==20
def data(z):
    A=D*s.diag(*z)*D.T; g=A.inv(); G=D.T*g*D
    weights=[math.prod(z[i] for i in S) for S in trees]
    assert sum(weights)==A.det()==-27
    delta=[G[i,i]*G[j,j]-G[i,j]**2 for i,j in pairs]
    pj=[z[i]*z[j]*d for (i,j),d in zip(pairs,delta)]
    assert all(p==s.Rational(sum(w for S,w in zip(trees,weights) if i in S and j in S),-27) for (i,j),p in zip(pairs,pj))
    target=2*s.Matrix([[z[i]*z[j] for i,j in pairs]])*W
    # Contract the exterior square of A with arbitrary curvature tensor.
    alt=2*s.Matrix([[s.det(A.extract(L[a],L[b]))*(1 if a==b else 2) for a,b in idx]])*basis
    assert target==alt
    null=[k for k,d in enumerate(delta) if not d]
    missing=2*sum((z[pairs[k][0]]*z[pairs[k][1]]*W[k,:] for k in null),s.zeros(1,20))
    nz=[k for k in range(45) if k not in null]
    assert missing!=s.zeros(1,20)
    rank=W[nz,:].rank()
    assert s.Matrix.vstack(W[nz,:],target).rank()==rank
    return dict(z=z,A=A,g=g,G=G,delta=delta,pj=pj,target=target,null=null,missing=missing,rank=rank)
def mod_phase(a,b,Q,start):
    # X^a Z^b X^-a Z^-b, chronological order
    k=start; ph=0
    k=(k+a)%Q; ph=(ph+b*k)%Q
    k=(k-a)%Q; ph=(ph-b*k)%Q
    assert k==start
    return ph
def run():
    records=[]
    for n in (3,4):
        for v in range(5):
            for leaves in it.combinations([i for i in range(5) if i!=v],n):
                z=[-1 if v in e and next(i for i in e if i!=v) in leaves else 1 for e in E]
                for sign in (1,-1):
                    r=data([sign*t for t in z])
                    records.append(dict(star=n,center=v,leaves=leaves,sign=sign,null=len(r['null']),rank=r['rank'],missing=str(r['missing'])))
    assert len(records)==50
    # S4-symmetric repaired sectional readout at representative 4-spoke minimum.
    z=[-1 if a==0 else 1 for a,b in E];r=data(z); groups=defaultdict(list)
    for k,(i,j) in enumerate(pairs):
        d=r['delta'][k]
        if d:groups[sum(0 in E[t] for t in (i,j)),bool(set(E[i])&set(E[j]))].append((k,d))
    keys=sorted(groups)
    C=s.Matrix.vstack(*[sum((W[k,:]/d for k,d in groups[key]),s.zeros(1,20)) for key in keys])
    sol,params=C.T.gauss_jordan_solve(r['target'].T)
    assert len(params)==2
    # Unnormalized curvature insertion on unsigned tree records avoids division by null areas.
    phase_rows=[]; modular_checks=0
    for n in (3,4):
        z=[-1 if a==0 and b<=n else 1 for a,b in E]
        r=data(z)
        for k in range(8):
            c=s.Matrix([(k*7+i*3+i*i)%13-6 for i in range(20)])
            target=(r['target']*c)[0]
            signal=W*c
            coeff=[2*z[i]*z[j]*signal[t]/p0[t] for t,(i,j) in enumerate(pairs)]
            energies=[sum(coeff[t] for t,(i,j) in enumerate(pairs) if i in S and j in S) for S in trees]
            assert sum(energies)/125==target
            den=s.ilcm(*[x.q for x in coeff])
            # Exact bus comparison for all trees, on several arbitrary initial bus labels.
            Q=int(den*97)
            for S,energy in zip(trees,energies):
                for b in (0,1,Q-1):
                    ph=sum(mod_phase(int(den*coeff[t]),1,Q,b) for t,(i,j) in enumerate(pairs) if i in S and j in S)%Q
                    assert ph==int(den*energy)%Q
                    modular_checks+=1
            values=[]
            for q in (97,389,1559,6247,24989,99991,399989):
                theta=2*np.pi/q
                arr=np.array([float(x) for x in energies])
                amp=np.exp(1j*theta*arr).mean()
                est=amp.imag/theta
                bound=theta**2*np.mean(abs(arr)**3)/6
                assert abs(est-float(target))<=bound+1e-9
                values.append(dict(q=q,estimate=float(est),error=float(abs(est-float(target))),bound=float(bound)))
            phase_rows.append(dict(star=n,target=str(target),dropped_null=str((r['missing']*c)[0]),values=values))
    # Boost in an arbitrary spatial direction in principal Lorentz frame.
    # Take R as algebraic bilinear on bivectors (20-dimensional).
    t=s.Rational(3,5); gamma=s.Rational(5,4)
    boost=s.eye(4);boost[0,0]=boost[1,1]=gamma;boost[0,1]=boost[1,0]=gamma*t
    eta=s.diag(-1,1,1,1);assert boost.T*eta*boost==eta
    bs=s.Matrix([[s.det(boost.extract(a,b)) for b in L] for a in L])
    def diag_rows(M):
        return s.Matrix([[M[a,j]**2 if j==k else 2*M[a,j]*M[a,k] for j,k in idx] for a in range(6)])*basis
    init=diag_rows(s.eye(6));rot=diag_rows(bs.T)
    temporal=[0,1,2];spatial=[3,4,5]
    dT=sum((rot[a,:]-init[a,:] for a in temporal),s.zeros(1,20))
    dS=sum((rot[a,:]-init[a,:] for a in spatial),s.zeros(1,20))
    assert dT==dS and dT!=s.zeros(1,20)
    assert s.Matrix.vstack(dT,dS).rank()==1
    # Exactly diagonalize a two-fermion four-mode hopping mediator with binary
    # orientation clocks. No phenomenological Ising coupling is supplied.
    occ=list(it.combinations(range(4),2))
    signs=list(it.product((-1,1),repeat=2))
    def lift(h):
        M=np.zeros((6,6),complex)
        for col,S in enumerate(occ):
            for j in S:
                T=list(S);p=T.index(j);T.remove(j)
                for i in range(4):
                    if i in T:continue
                    q=sum(a<i for a in T);U=tuple(sorted(T+[i]))
                    M[occ.index(U),col]+=h[i,j]*(-1)**(p+q)
        return M
    clockrows=[]
    for a,b in ((.21,.34),(.21,-.34),(-.21,.34),(-.21,-.34),(.21,0),(1.9,2.3),(3.5,1.5)):
        for eta_clock in (0.,.01,.1):
            delta=2.;hop=.7
            H=np.zeros((24,24),complex)
            Es=[]
            for k,(c,d) in enumerate(signs):
                phi=c*a+d*b
                B=hop*np.array([[1,1],[1,np.exp(1j*phi)]])
                h=np.block([[np.zeros((2,2)),B],[B.conj().T,delta*np.eye(2)]])
                block=lift(h)
                H[6*k:6*k+6,6*k:6*k+6]=block
                Es.append(float(np.linalg.eigvalsh(block)[0]))
                for j,(e,f) in enumerate(signs):
                    if (c!=e)+(d!=f)==1:
                        H[6*k:6*k+6,6*j:6*j+6]=-eta_clock*np.eye(6)
            # bool arithmetic above uses Python bool (the native signs are ints).
            ev,V=np.linalg.eigh(H)
            mask=ev<ev[0]+1e-10
            rho=(abs(V[:,mask])**2).sum(1)/sum(mask)
            probs=rho.reshape(4,6).sum(1)
            rel=sum(p*c*d for p,(c,d) in zip(probs,signs))
            absorient=sum(p*c for p,(c,d) in zip(probs,signs))
            assert abs(absorient)<1e-7
            if eta_clock==0 and a*b and abs(a)+abs(b)<np.pi:
                assert abs(rel-np.sign(a*b))<1e-8
            clockrows.append(dict(a=a,b=b,eta=eta_clock,relative=float(rel),absolute=float(absorient),sector_energies=Es,ground_gap=float(ev[sum(mask)]-ev[0]) if sum(mask)<24 else 0))
    return dict(sign_minimum_checks=len(records),signed_pair_checks=len(records)*45,records=records,four_star_symmetry_groups=[str(x) for x in keys],four_star_repair=str(sol),phase_settings=len(phase_rows),modular_checks=modular_checks,phase_rows=phase_rows,boost_invariance_relation='c_temporal=-c_spatial',boost_row_rank=1,orientation_mediator=clockrows)
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
