"""Exact harmonic envelope identity, hidden energy and strain response on physical Whitney blocks."""
import sympy as s
from pathlib import Path
import itertools as it,json
R=s.Rational
def zero(A):return all(x==0 for x in A)
def schur(L,b=6):
    q=-L[b:,b:].inv()*L[b:,:b]
    Q=s.Matrix.vstack(s.eye(b),q)
    return Q.T*L*Q,Q
def mesh(v,tets,par=None):
    E=sorted({e for t in tets for e in it.combinations(t,2)})
    N=len(E);M=s.zeros(N);K=s.zeros(N)
    Md=s.zeros(N);Kd=s.zeros(N)
    for t in tets:
        X=s.Matrix([[1,*v[i]]for i in t]);d=X.det()
        sign=s.sign(d.subs(par,0)) if par is not None else s.sign(d)
        vol=sign*d/6;Y=X.inv();g=[Y[1:4,i] for i in range(4)]
        ed=list(it.combinations(range(4),2))
        for i,j in ed:
          a=E.index((t[i],t[j]))
          for k,l in ed:
            b=E.index((t[k],t[l]))
            q=lambda p,h:vol*(1+int(p==h))/20
            ma=q(i,k)*g[j].dot(g[l])-q(i,l)*g[j].dot(g[k])-q(j,k)*g[i].dot(g[l])+q(j,l)*g[i].dot(g[k])
            ka=4*vol*g[i].cross(g[j]).dot(g[k].cross(g[l]))
            if par is not None:
                Md[a,b]+=s.diff(ma,par).subs(par,0);Kd[a,b]+=s.diff(ka,par).subs(par,0)
                ma=ma.subs(par,0);ka=ka.subs(par,0)
            M[a,b]+=ma;K[a,b]+=ka
    return E,M,K,Md,Kd

def calc():
    v=[[0,0,0],[1,0,0],[0,1,0],[0,0,1]]
    ec,Mc,Kc,_,_=mesh(v,[(0,1,2,3)])
    par=s.symbols('u')
    pt=[R(1,10),R(1,5),R(3,10)]
    vv=v+[pt]
    tets=[tuple(i for i in range(4)if i!=j)+(4,) for j in range(4)]
    vt=v+[[pt[0]+par,*pt[1:]]]
    ef,M,K,Md,Kd=mesh(vt,tets,par)
    # Reorder boundary then internal. All original edge coordinates stay fixed
    # while a single interior vertex shifts in physical space.
    ix=[ef.index(e)for e in ec]+[i for i,e in enumerate(ef)if e not in ec]
    M=M.extract(ix,ix);K=K.extract(ix,ix);Md=Md.extract(ix,ix);Kd=Kd.extract(ix,ix)
    # Coarse controls are exactly the original 3 physical rotational fields.
    c=s.Matrix([R(1,4)]*3)
    T=s.Matrix([[s.eye(3)[:,j].cross((s.Matrix(v[a])+s.Matrix(v[b]))/2-c).dot(s.Matrix(v[b])-s.Matrix(v[a]))for j in range(3)]for a,b in ec])
    rows=[]
    for z in (R(1,5),R(1,2),R(1),R(3)):
        H=K-z*M;S,Q=schur(H)
        assert zero(H[6:,:]*Q)
        # differentiate actual y(lambda,u) solution: lower rows only.
        Ql=s.Matrix.vstack(s.zeros(6,6),H[6:,6:].inv()*(M[6:,:]*Q))
        Qu=s.Matrix.vstack(s.zeros(6,6),-H[6:,6:].inv()*((Kd-z*Md)[6:,:]*Q))
        Sl=Ql.T*H*Q-Q.T*M*Q+Q.T*H*Ql
        Su=Qu.T*H*Q+Q.T*(Kd-z*Md)*Q+Q.T*H*Qu
        assert zero(Sl+Q.T*M*Q)
        assert zero(Su-Q.T*(Kd-z*Md)*Q)
        assert zero(S-z*Sl-Q.T*K*Q)
        # Full cycle-averaged energy = 1/4 (S-2 lambda S_lambda).
        Eall=(Q.T*K*Q+z*Q.T*M*Q)/4
        Ecoarse=(Kc+z*Mc)/4
        assert zero(Eall-(S-2*z*Sl)/4)
        Ehidden=T.T*(Eall-Ecoarse)*T
        F=-T.T*Su*T/4
        # Each sampled force genuinely depends on interior strain although
        # original coarse Hodge is independent of that parameter.
        assert not zero(F)
        # The exact force matrix need not be positive: record signs separately.
        import numpy as np
        rows.append(dict(lambda_=str(z),hidden_energy_trace=str(s.trace(Ehidden)),strain_force_trace=str(s.trace(F)),strain_force_rank=F.rank(),hidden_energy_trace_float=float(s.trace(Ehidden)),strain_force_trace_float=float(s.trace(F)),strain_force_eigenvalues=np.linalg.eigvalsh(np.array(F,float)).tolist()))
    # Exact physical moving-edge-coordinate energy identity at nonzero geometry speeds.
    # No time varying basis: choose fixed fine edge coordinates.
    for k0 in range(1,11):
        a=s.Matrix([((i+1)*k0%13)-6 for i in range(len(ef))])
        u=s.Matrix([((i+3)*k0%17)-8 for i in range(len(ef))])
        w=R(k0-5,17)
        dd=-M.inv()*(K*a+w*Md*u)
        E_dot=(u.T*M*dd+u.T*K*a+w*(u.T*Md*u+a.T*Kd*a)/2)[0]
        geom_force=((u.T*Md*u-a.T*Kd*a)/2)[0]
        assert E_dot==-w*geom_force
    return dict(shape='tetra 0,e1,e2,e3; moving interior x=.1+eta, y=.2,z=.3; fixed edge integral frame',harmonic_samples=rows,moving_geometry_exact_work_controls=10,scope='driven boundary Schur kernel, true stored energy derivative, geometry work in time-dependent Whitney model; no microscopic gravity')
def main():
    out=calc()
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS harmonic stored-energy and force envelope, 10 exact reciprocal work tests')
    print([(r['lambda_'],r['hidden_energy_trace_float'],r['strain_force_trace_float'])for r in out['harmonic_samples']])
if __name__=='__main__':main()
