"""Microscopic charged spin-S comparator, exact SW and actual low spectrum in joint scaling."""
from pathlib import Path
import json,numpy as np
from itertools import product
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
C=np.array([1,-1,1,-1])
def model(S):
    states=[]
    for x0 in range(-S,S+1):
        for diffs in product((-1,0,1),repeat=3):
            x=np.r_[x0,x0+np.cumsum(diffs)]
            if max(abs(x))<=S and abs(x[-1]-x0)<=1:states.append(tuple(x))
    states=sorted(set(states));n=len(states);idx={x:i for i,x in enumerate(states)}
    cost=np.array([sum((x[i]-x[(i+1)%4])**2 for i in range(4))for x in states])
    row=[];col=[];data=[]
    for x in states:
        m=np.array(x)*C
        for i in range(4):
            xx=list(x);xx[i]+=1;xx=tuple(xx)
            if xx not in idx:continue
            w=np.sqrt(S*(S+1)-m[i]*(m[i]+C[i]))
            a=idx[x];b=idx[xx];row.extend([a,b]);col.extend([b,a]);data.extend([w,w])
    A=coo_matrix((data,(row,col)),shape=(n,n)).tocsr()
    P=np.flatnonzero(cost==0);Q=np.flatnonzero(cost!=0)
    assert len(P)==2*S+1
    return states,cost,A,P,Q
def case(S,p=1.5):
    states,cost,A,P,Q=model(S);t=S**(-p);n=len(states);r=1/cost[Q]
    APQ=A[P,:][:,Q].toarray();AQQ=A[Q,:][:,Q];X1=r[:,None]*APQ.T
    B2=-APQ@X1;expected2=np.diag([-4*(S*(S+1)-states[i][0]**2)for i in P]);assert np.max(abs(B2-expected2))<1e-8
    X2=r[:,None]*(AQQ@X1);X3=r[:,None]*(AQQ@X2-X1@(APQ@X1));B4=-APQ@X3
    G2=X1.T@X1;B4=B4+(G2@B2-B2@G2)/2
    expected4=np.zeros_like(B4)
    for i,a in enumerate(P[:-1]):
        x=states[a][0];expected4[i,i+1]=expected4[i+1,i]=-2.5*(S*(S+1)-x*(x+1))**2
    d4=B4-np.diag(np.diag(B4))-expected4
    assert np.max(abs(d4))<1e-7*max(1.,np.max(abs(B4)))
    # second-order electric curvature independent of S; fourth-order off-diagonal exact analytic.
    heff=t*t*B2+t**4*B4;ev=eigh(heff,eigvals_only=True,subset_by_index=(0,4))
    # Full microscopic charged oscillator with compact capped charge states.
    H=diags(cost.astype(float))-t*A
    rng=np.random.default_rng(321)
    exact,V=eigsh(H,k=5,which='SA',tol=1e-12,ncv=min(n,max(60,10)),v0=rng.normal(size=n));o=np.argsort(exact);exact=exact[o];V=V[:,o]
    resid=float(np.linalg.norm(H@V-V*exact,axis=0).max())
    assert resid<1e-8
    scale=S*S*t**3
    predicted=4*np.sqrt(2.5)*np.arange(5)
    ex=(exact-exact[0])/scale;eff=(ev-ev[0])/scale
    out=dict(S=S,p=p,physical_states=n,neutral_states=len(P),primitive_t=float(t),local_charge_ratio=float(S*t),magnetic_electric_ratio=float(S**4*t*t),gap_scale=float(scale),second_order_error=float(np.max(abs(B2-expected2))),ring_fourth_error_relative=float(np.max(abs(d4))/max(1.,np.max(abs(B4)))),predicted_gap=predicted.tolist(),exact_gap_scaled=ex.tolist(),effective_gap_scaled=eff.tolist(),max_scaled_sw_difference=float(np.max(abs(ex-eff))),max_scaled_rotor_difference=float(np.max(abs(ex-predicted))),ritz=resid,charge_probability=float(np.sum(abs(V[Q,0])**2)))
    return out
def main():
    rows=[case(S)for S in (4,7,12,20,40,64,96,128)]
    assert rows[-1]['max_scaled_sw_difference']<rows[0]['max_scaled_sw_difference']
    assert rows[-1]['max_scaled_rotor_difference']<rows[0]['max_scaled_rotor_difference']
    out=dict(rows=rows,scope='Exact charged single-square finite-spin quantum control in p=3/2 joint scaling; finite-volume low band approaches oscillator. 3D analytic doubled-cubic model uses 3/7 fixed Gauss density, this motif has zero local count.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    for a in rows:print(a)
if __name__=='__main__':main()
