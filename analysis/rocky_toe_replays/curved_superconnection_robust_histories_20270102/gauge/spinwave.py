"""Native induced square ring: global classical vacuum and constrained spin-wave coefficients."""
from pathlib import Path
from itertools import combinations, product
import json, numpy as np
from scipy.linalg import null_space,eigh
from scipy.optimize import brentq
D=np.array([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)],int)
lookup={tuple(d):i for i,d in enumerate(D)}
A=brentq(lambda x:38*x*x*x+9*x*x-20*x-3,-1/3,0,xtol=1e-15)
C=-1-6*A
u=np.array([C]+[A]*6)
K=1.0
# 9 translated square representatives with edge source and offset index.
def square_reps():
    out=[]
    for p,q in combinations(D,2):
        for j in D:
            w=p-j
            if not np.any(w):continue
            if next(x for x in w if x)!=abs(next(x for x in w if x)):continue
            k=q-w
            if tuple(k) not in lookup:continue
            out.append([(np.zeros(3,int),lookup[tuple(p)]),(np.zeros(3,int),lookup[tuple(q)]),(w,lookup[tuple(k)]),(w,lookup[tuple(j)])])
    return out
SQ=square_reps();assert len(SQ)==9
assert sum(sum(j==0 for _,j in sq)==2 for sq in SQ)==3
def mats(k):
    be=np.zeros((7,7),complex);ee=be.copy()
    for sq in SQ:
        j=np.array([j for _,j in sq]);r=np.array([x+D[jj]/2 for x,jj in sq]);P=np.zeros((4,7),complex)
        P[np.arange(4),j]=np.exp(1j*r@k)
        uu=u[j];F=np.prod(np.sqrt(1-uu*uu));l=-uu/(1-uu*uu);B=np.array([1,-1,1,-1])
        E=2*K*F*(np.diag((1+uu*uu)/(1-uu*uu)**2)-np.outer(l,l))
        ee+=P.conj().T@E@P;be+=2*K*F*P.conj().T@np.outer(B,B)@P
    G=np.array([np.exp(1j*D@k/2),-np.exp(-1j*D@k/2)])
    return ee,be,G
def spec(k):
    E,B,G=mats(k);Q=null_space(G,rcond=1e-12);E=Q.conj().T@E@Q;B=Q.conj().T@B@Q
    x,V=eigh(E);R=(V*np.sqrt(x))@V.conj().T;Ri=(V/np.sqrt(x))@V.conj().T
    w2,W=eigh(R@B@R)
    assert np.min(x)>1 and np.min(w2)>-1e-9
    if np.linalg.norm(k)<1e-12:
        assert np.max(abs(w2[:3]))<1e-9;w2[:3]=0
    return np.sqrt(np.maximum(w2,0)),Q,R,Ri,W
def probe(k,t):
    w,Q,R,Ri,W=spec(k);assert np.min(w)>1e-10
    f=D[:,t].astype(float)
    # normalized Fourier electric u=m/S; harmonic rescaled variables sqrt(S) u.
    # H=S h, X=sqrt(S)A, Y=sqrt(S)delta u; <YY>=Ri W (w/2) W* Ri.
    coeff=f@Q@Ri@W
    weight=abs(coeff)**2*w/2
    p=1-C*C; q=1-A*A; z=float(k[0]); Et=2*K*((p/q)*(1+A*A)+4+2*A*A*(1+np.cos(z))); Bt=8*K*q*q*np.sin(z/2)**2; wt=np.sqrt(Et*Bt)
    assert np.max(abs(w[:2]-wt))<1e-9
    assert abs(weight.sum()-wt/Et)<1e-9
    assert abs(weight[:2].sum()-weight.sum())<1e-10
    return dict(w=w.tolist(), acoustic_weight=float(weight[:2].sum()), optical_weight=float(weight[2:].sum()),variance=float(weight.sum()), m1=float(weight@w), susceptibility=float((2*weight/w).sum()),lowest_pair_fraction=float(weight[:2].sum()/weight.sum()),analytic_frequency=float(wt),analytic_residue=float(wt/Et),analytic_susceptibility=float(2/Et))
def support_checks():
    rows=[];grad=np.zeros(7)
    for sq in SQ:
        j=np.array([j for _,j in sq]);v=abs(u[j]);F=np.prod(np.sqrt(1-v*v));g=F*v/(1-v*v)
        for jj,gg in zip(j,g):grad[jj]+=gg
        # Uniform tangent global supporting certificate per square.
        assert np.sum(v/(1+v))<1
        assert np.sum(v*v/(1+v*v))<1
        rows.append(dict(offset_types=j.tolist(),boundary_margin=float(F+g@v-g.sum()),hessian_rank_one_norm=float(np.sum(v*v/(1+v*v)))))
    assert np.ptp(grad)<1e-12
    return rows,grad.tolist()
def charged_limit(k):
    # H'/E_gamma=-5/2 F0 sum(loop.directional_derivative)^2 + sum x_e^2.
    F0=(48/49)**2
    B=np.zeros((7,7),complex)
    for sq in SQ:
        v=np.zeros(7,complex)
        for z,(x,j) in zip((1,-1,1,-1),sq):v[j]+=z*np.exp(1j*(x+D[j]/2)@k)
        B+=5*F0*np.outer(v.conj(),v)
    G=np.array([np.exp(1j*D@k/2),-np.exp(-1j*D@k/2)])
    Q=null_space(G,rcond=1e-12)
    b,W=eigh(2*(Q.conj().T@B@Q));w=np.sqrt(np.maximum(b,0))
    result=dict(frequency=w.tolist(),velocity=(w[:2]/np.linalg.norm(k)).tolist())
    if k[1]==0 and k[2]==0:
        omega=np.sqrt(40*F0)*abs(np.sin(k[0]/2));f=D[:,1]
        weight=abs((f@Q@W))**2*w/4
        assert max(abs(w[:2]-omega))<1e-9
        assert abs(sum(weight)-omega/2)<1e-9
        result.update(analytic_frequency=float(omega),electric_residue=float(sum(weight)),chi=float(sum(2*weight/w)),optical_weight=float(sum(weight[2:])))
    return result
def main():
    rows=[];rng=np.random.default_rng(19817);support,grad=support_checks()
    w0,*_=spec(np.zeros(3));directions=[(1,0,0),(1,1,0),(1,1,1)]
    for L in (8,12,16,24,32,48,64,96,128,256,512):
        for d in directions:
            k=2*np.pi/L*np.array(d)
            w,Q,R,Ri,W=spec(k)
            row=dict(L=L,direction=d,momentum=float(np.linalg.norm(k)),frequency=w.tolist(),velocity=(w[:2]/np.linalg.norm(k)).tolist())
            row['charged_limit']=charged_limit(k)
            if d==(1,0,0):
                row['transverse']=[probe(k,t)for t in (1,2)]
            rows.append(row)
    scan=[]
    for L in (3,4,5,6):
        for ind in product(range(L),repeat=3):
            k=2*np.pi/L*np.array(ind);w,*_=spec(k)
            assert len(w)==(6 if ind==(0,0,0) else 5)
            if ind!=(0,0,0):assert np.min(w)>1e-9
        scan.append(dict(L=L,momenta=L**3,nonzero= L**3-1))
    min_e=100
    for _ in range(100):
        k=rng.uniform(-np.pi,np.pi,3);E,B,G=mats(k);min_e=min(min_e,float(np.linalg.eigvalsh(E)[0]))
    p=1-C*C;q=1-A*A; E0=2*K*((p/q)*(1+A*A)+4+4*A*A); speed=np.sqrt(2*K*q*q*E0)
    out=dict(charged_speed=float(np.sqrt(10)*48/49),charged_chi0=1.0,charged_residue_slope=float(np.sqrt(10)*24/49),c=C,a=A,k0_E=float(E0),speed=float(speed),residue_slope=float(speed/E0),chi0=float(2/E0),stationary_polynomial='38 a^3+9 a^2-20 a-3=0',square_representatives=[[(x.tolist(),j)for x,j in sq]for sq in SQ],support_checks=support,gradient=grad,zero_frequencies=w0.tolist(),rows=rows,full_BZ_checks=scan,random_electric_min=min_e,scope='Spin-wave spectrum of large-spin extension of pure induced native square kinetics; S=1/2 not controlled.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('polarizations',C,A,'zeros',w0,'random min E',min_e)
    print(rows[-3:])
if __name__=='__main__':main()
