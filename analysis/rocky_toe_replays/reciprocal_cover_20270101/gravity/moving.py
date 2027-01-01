"""Finite-mode polarized Gowdy moving embeddings and exact flat quadratic generators.
No external repo required. NumPy/SciPy. Canonical data ordering (q,p).
"""
from pathlib import Path
import json
import numpy as np
from scipy.special import jv,yv
from scipy.linalg import sqrtm,expm,solve_sylvester

def mx(a):return float(np.max(np.abs(a)))
def basis(M,x):
    k=np.arange(1,M+1);kx=x[:,None]*k
    f=np.c_[np.ones(len(x)),np.sqrt(2)*np.cos(kx),np.sqrt(2)*np.sin(kx)]
    df=np.c_[np.zeros(len(x)),-np.sqrt(2)*np.sin(kx)*k,np.sqrt(2)*np.cos(kx)*k]
    return f,df
def Jmat(d):return np.block([[np.zeros((d,d)),np.eye(d)],[-np.eye(d),np.zeros((d,d))]])
def profiles(x):
    # Two independent time and two independent spatial embeddings.
    t=np.c_[np.cos(x),np.sin(2*x+.3)]
    td=np.c_[-np.sin(x),2*np.cos(2*x+.3)]
    u=np.c_[np.sin(x-.2),np.cos(2*x+.1)]
    ud=np.c_[np.cos(x-.2),-2*np.sin(2*x+.1)]
    return t,td,u,ud

class Chart:
    def __init__(self,M,N=768):
        self.M=M;self.d=2*M+1;self.J=Jmat(self.d)
        self.x=np.arange(N)*(2*np.pi/N);self.N=N
        self.f,self.df=basis(M,self.x)
        self.t,self.td,self.u,self.ud=profiles(self.x)
        self.cache={};self.jet_cache={}
        self.base={}
        for k in range(1,M+1):
            self.base[k]=np.linalg.inv([[jv(0,k),yv(0,k)],[-k*jv(1,k),-k*yv(1,k)]])
    def readout(self,e, detail=False):
        x=self.x;T=1+self.t@e[:2];Tp=self.td@e[:2];X=x+self.u@e[2:];Xp=1+self.ud@e[2:]
        assert T.min()>0 and (Xp-np.abs(Tp)).min()>0
        f,df=basis(self.M,X)
        mats={0:np.stack([np.stack([np.ones_like(T),np.log(T)],axis=-1),np.stack([np.zeros_like(T),np.ones_like(T)],axis=-1)],axis=-2)}
        for k in range(1,self.M+1):
            Ft=np.stack([np.stack([jv(0,k*T),yv(0,k*T)],axis=-1),np.stack([-T*k*jv(1,k*T),-T*k*yv(1,k*T)],axis=-1)],axis=-2)
            mats[k]=Ft@self.base[k]
        a,b,c,d=[np.stack([mats[k][:,i,j] for k in [0,*range(1,self.M+1),*range(1,self.M+1)]],axis=-1)for i,j in [(0,0),(0,1),(1,0),(1,1)]]
        Q=np.c_[f*a,f*b]
        Pi=Xp[:,None]*np.c_[f*c,f*d]+(T*Tp)[:,None]*np.c_[df*a,df*b]
        if not detail:return Q,Pi
        k=np.r_[0,np.arange(1,self.M+1),np.arange(1,self.M+1)]
        Pt=np.c_[f*c,f*d]/T[:,None];Px=np.c_[df*a,df*b]
        Pxx=-Q*np.tile(k*k,2);Ptx=np.c_[df*c,df*d]/T[:,None]
        Ptt=-Pt/T[:,None]+Pxx;Pxxx=-Px*np.tile(k*k,2);Ptxx=-Pt*np.tile(k*k,2)
        g=np.concatenate([np.zeros((len(x),1)),np.sqrt(2)*np.sin(X[:,None]*k[1:self.M+1])/k[1:self.M+1],-np.sqrt(2)*np.cos(X[:,None]*k[1:self.M+1])/k[1:self.M+1]],axis=-1)
        invpi=np.c_[g*c,g*d]
        return Q,Pi,Pt,Px,Ptt,Ptx,Pxx,Pxxx,Ptxx,invpi,T,Tp,X,Xp
    def frame(self,e):
        key=tuple(np.round(e,14))
        if key in self.cache:return self.cache[key]
        Q,Pi=self.readout(e)
        B=np.r_[self.f.T@Q,self.f.T@Pi]/self.N
        flux=(Q.T@Pi-Pi.T@Q)/self.N
        J=self.J
        K=-J@B.T@J@B
        # Domain chosen near identity, avoiding branch crossings and singularities.
        assert np.linalg.norm(K-np.eye(2*self.d),2)<.93
        R=sqrtm(K)
        assert mx(R.imag if np.iscomplexobj(R) else np.zeros_like(R))<1e-10
        R=np.asarray(R.real,dtype=float)
        S=np.linalg.solve(R.T,B.T).T
        assert mx(S.T@J@S-J)<1e-10
        out=(S,B,mx(flux-J),mx(B.T@J@B-J))
        self.cache[key]=out
        return out
    def jets(self,e):
        key=tuple(np.round(e,14))
        if key in self.jet_cache:return self.jet_cache[key]
        Q,Pi,Pt,Px,Ptt,Ptx,Pxx,Pxxx,Ptxx,invpi,T,Tp,X,Xp=self.readout(e,detail=True)
        z=np.zeros_like(self.t)
        ti=np.c_[self.t,z];xi=np.c_[z,self.u]
        tpi=np.c_[self.td,z];xpi=np.c_[z,self.ud]
        project=lambda q,p:np.r_[self.f.T@q,self.f.T@p]/self.N
        mul=lambda u,v:u[:,None]*v
        S,B,flux,raw=self.frame(e);J=self.J
        R=np.asarray(sqrtm(-J@B.T@J@B).real,dtype=float)
        Si=np.linalg.inv(S);Ri=np.linalg.inv(R)
        # Physical current covectors A=tP_t,C=tP_x. Pi=X' A+T' C.
        a=mul(T,Pt);c=mul(T,Px)
        at=mul(T,Pxx);ax=mul(T,Ptx);ct=Px+mul(T,Ptx);cx=mul(T,Pxx)
        att=Pxx+mul(T,Ptxx);atx=mul(T,Pxxx);axx=mul(T,Ptxx)
        ctt=Ptx+mul(T,Pxxx);ctx=Pxx+mul(T,Ptxx);cxx=mul(T,Pxxx)
        ai=[];ci=[];bi=[];ri=[];si=[]
        for i in range(4):
            q_i=mul(ti[:,i],Pt)+mul(xi[:,i],Px)
            ai.append(mul(ti[:,i],at)+mul(xi[:,i],ax))
            ci.append(mul(ti[:,i],ct)+mul(xi[:,i],cx))
            pi_i=mul(xpi[:,i],a)+mul(tpi[:,i],c)+mul(Xp,ai[i])+mul(Tp,ci[i])
            b_i=project(q_i,pi_i);bi.append(b_i)
            k_i=-J@(b_i.T@J@B+B.T@J@b_i)
            ri.append(solve_sylvester(R,R,k_i))
            si.append((b_i-S@ri[i])@Ri)
        A=[s@Si for s in si];dA={}
        for i in range(4):
            for j in range(i,4):
                tt=ti[:,i]*ti[:,j];tx=ti[:,i]*xi[:,j]+xi[:,i]*ti[:,j];xx=xi[:,i]*xi[:,j]
                qij=mul(tt,Ptt)+mul(tx,Ptx)+mul(xx,Pxx)
                aij=mul(tt,att)+mul(tx,atx)+mul(xx,axx);cij=mul(tt,ctt)+mul(tx,ctx)+mul(xx,cxx)
                pij=mul(Xp,aij)+mul(Tp,cij)+mul(xpi[:,i],ai[j])+mul(xpi[:,j],ai[i])+mul(tpi[:,i],ci[j])+mul(tpi[:,j],ci[i])
                bij=project(qij,pij)
                kij=-J@(bij.T@J@B+bi[i].T@J@bi[j]+bi[j].T@J@bi[i]+B.T@J@bij)
                rij=solve_sylvester(R,R,kij-ri[i]@ri[j]-ri[j]@ri[i])
                sij=(bij-S@rij-si[i]@ri[j]-si[j]@ri[i])@Ri
                dA[i,j]=sij@Si-A[j]@A[i]
                dA[j,i]=sij@Si-A[i]@A[j]
        self.jet_cache[key]=(A,dA)
        return A,dA
    def A(self,e,i):return self.jets(e)[0][i]
    def dA(self,e,i,j):return self.jets(e)[1][i,j]
    def direct_derivative_check(self,e,i,j,h=2e-4):
        ei=np.eye(4)[i]*h
        d=(-self.A(e+2*ei,j)+8*self.A(e+ei,j)-8*self.A(e-ei,j)+self.A(e-2*ei,j))/(12*h)
        return mx(d-self.dA(e,i,j))
    def hess_ref(self):
        z=np.zeros((self.d,self.d))
        dt=[]
        for w in self.t.T:
            dt.append(np.block([[self.df.T@(w[:,None]*self.df)/self.N,z],[z,self.f.T@(w[:,None]*self.f)/self.N]]))
        for w in self.u.T:
            P=self.f.T@(w[:,None]*self.df)/self.N
            dt.append(np.block([[z,P.T],[P,z]]))
        return dt
    def run(self):
        ref=np.zeros(4);S0,B0,flux0,raw0=self.frame(ref)
        ref_hess=self.hess_ref();ref_err=[]
        for i,hess in enumerate(ref_hess):
            ref_err.append(mx(self.A(ref,i)-self.J@hess))
        assert max(ref_err)<2e-9
        z=np.sin(np.arange(2*self.d)*.91+.35)/(1+self.d)
        rows=[]
        # Tilt amplitude shrinks with M, and remains strictly spacelike.
        eps=.16/(1+0.28*self.M)
        for point in [ref,eps*np.array([.51,-.32,.20,.11]),eps*np.array([-.22,.50,-.19,.18])]:
            S,B,flux,raw=self.frame(point)
            sy=mx(S.T@self.J@S-self.J)
            A=[self.A(point,i)for i in range(4)]
            Hess=[-self.J@Ai for Ai in A]
            hs=max(mx(H-H.T)for H in Hess)
            w=S@z
            # Global periodic-metric momentum G=integral pi P_x descends unchanged.
            Z=np.zeros((self.d,self.d));D=self.f.T@self.df/self.N
            G0=np.block([[Z,D.T],[D,Z]])
            Si=np.linalg.inv(S);G=Si.T@G0@Si
            global_err=abs(float(w@G@w/2-z@G0@z/2))
            gb=[]
            for Ai,Hi in zip(A,Hess):
                dG=-Ai.T@G-G@Ai
                gb.append(mx(-dG+Hi@self.J@G-G@self.J@Hi))
            assert max(gb)<1e-9 and global_err<1e-10
            expected=B@z;readout=B@np.linalg.solve(S,w)
            assert hs<2e-9
            assert mx(expected-readout)<1e-11
            max_bracket=0.;max_defect=0.;max_hcurv=0.;max_energy_bracket=0.
            controls=[]
            for i in range(4):
                for j in range(i+1,4):
                    da=self.dA(point,i,j);db=self.dA(point,j,i)
                    comm=A[i]@A[j]-A[j]@A[i]
                    # derivative difference minus commutator is full Maurer-Cartan defect.
                    curv=da-db-comm
                    # Constraint bracket in quadratic Hamiltonian matrices.
                    # C=P_e + (1/2)w^T H_i w ; {C_i,C_j}= -∂i h_j+∂j h_i+{h_i,h_j}.
                    K=-self.J
                    bracket=Hess[i]@self.J@Hess[j]-Hess[j]@self.J@Hess[i]
                    hdef= -K@da + K@db + bracket
                    # Equivalently hdef = -K@curv.
                    assert mx(hdef+K@curv)<2e-9
                    assert mx(hdef)<1e-9
                    controls.append(dict(i=i,j=j,stress_only_bracket=mx(bracket),derivative_compensation=mx(-K@da+K@db),constraint_bracket=mx(hdef),constraint_on_state=abs(float(w@hdef@w/2))))
                    max_bracket=max(max_bracket,mx(bracket))
                    max_defect=max(max_defect,mx(curv))
                    max_hcurv=max(max_hcurv,mx(hdef))
                    max_energy_bracket=max(max_energy_bracket,abs(float(w@hdef@w/2)))
            # Finite rectangle of embedding changes: exact frame transports compose.
            e1=point+eps*np.array([.10,0,0,0])
            e2=e1+eps*np.array([0,.11,0,0])
            e3=e2-eps*np.array([.10,0,0,0])
            loop=np.eye(2*self.d)
            for a,b in [(point,e1),(e1,e2),(e2,e3),(e3,point)]:
                Sa=self.frame(a)[0];Sb=self.frame(b)[0];loop=Sb@np.linalg.solve(Sa,loop)
            frozen=expm(-eps*.11*A[1])@expm(-eps*.10*A[0])@expm(eps*.11*A[1])@expm(eps*.10*A[0])
            frozen_def=mx(frozen-np.eye(2*self.d))
            # True raw field readout still has nonlocal equal-slice bracket, even after frame correction.
            Q,Pi=self.readout(point);Jnew=self.J
            qmap=np.linalg.solve(S.T,Q.T).T
            localbr=qmap[::max(1,self.N//24)]@Jnew@qmap[::max(1,self.N//24)].T
            oldbr=Q[::max(1,self.N//24)]@Jnew@Q[::max(1,self.N//24)].T
            assert mx(oldbr-localbr)<5e-9
            fdcheck=self.direct_derivative_check(point,0,1);assert fdcheck<2e-7
            rows.append(dict(global_momentum_invariance=global_err,global_momentum_constraint_bracket=max(gb),derivative_fd_control=fdcheck,embedding=point.tolist(),complete_flux_residual=flux,raw_projected_symplectic_defect=raw,corrected_symplectic_residual=sy,reference_generator_residual=max(ref_err),quadratic_generator_symmetry=hs,max_stress_only_bracket=max_bracket,max_connection_curvature_residual=max_defect,max_first_class_matrix_residual=max_hcurv,max_first_class_state_residual=max_energy_bracket,exact_rectangle_residual=mx(loop-np.eye(2*self.d)),frozen_generator_rectangle_defect=frozen_def,field_readout_residual=mx(expected-readout),same_slice_field_bracket=mx(localbr),brackets=controls))
        assert mx(S0-np.eye(2*self.d))<1e-10
        assert max(r['raw_projected_symplectic_defect']for r in rows)>1e-4
        assert max(r['same_slice_field_bracket']for r in rows)>1e-4
        return dict(M=self.M,physical_canonical_pairs=self.d,embedding_gauge_pairs=4,extended_phase_dimension=2*self.d+8,reduced_phase_dimension_before_global_Gowdy_constraint=2*self.d,rows=rows)
def main():
    out=dict(dimensions=[Chart(M).run()for M in [1,2,4,7]])
    keys=['global_momentum_invariance','global_momentum_constraint_bracket','derivative_fd_control','complete_flux_residual','raw_projected_symplectic_defect','corrected_symplectic_residual','reference_generator_residual','quadratic_generator_symmetry','max_stress_only_bracket','max_connection_curvature_residual','max_first_class_matrix_residual','max_first_class_state_residual','exact_rectangle_residual','frozen_generator_rectangle_defect','field_readout_residual','same_slice_field_bracket']
    out['maxima']={k:max(row[k]for case in out['dimensions']for row in case['rows'])for k in keys}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(out['maxima'])
if __name__=='__main__':main()
