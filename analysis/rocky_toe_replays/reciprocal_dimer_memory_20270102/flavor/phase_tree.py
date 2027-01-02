"""Phase removal on the active up catalecticant and a CP control.
A quartic invariant and a rephasing-invariant CKM signal are different.
"""
import numpy as np, sympy as S,json
def main():
 a,c,e,f,q=S.symbols('a c e f q',real=True)
 X=S.Matrix([[1,0,0,1,0],[1,0,0,0,1],[0,1,0,1,0],[0,0,1,0,1]]) # left+right edge incidence
 assert X.rank()==4 and X.nullspace()==[S.Matrix([ -1,-1,-1,1,1])]
 # For Hu diagonal, trace of commutator cubed has exact oriented triangle form.
 l=S.symbols('l1:4',real=True);u,v,w=S.symbols('u v w');U,V,W=S.symbols('U V W')
 D=S.Matrix([[1,u,W],[U,2,v],[w,V,3]]);H=S.diag(*l);K=H*D-D*H
 d=(l[0]-l[1])*(l[1]-l[2])*(l[2]-l[0])
 assert S.expand(S.trace(K**3)-3*d*(u*v*w-U*V*W))==0
 rng=np.random.default_rng(2601);maxres=0.;maxsing=0.;tested=0
 for _ in range(128):
    A,C,E,F=np.exp(rng.normal(size=4)+1j*rng.uniform(-np.pi,np.pi,4));Q=np.exp(rng.normal())
    M=np.array([[np.sqrt(2)*E,2*Q*F],[np.sqrt(2)*A,0],[0,2*Q*C]])
    # Use fixed right phase for second column; solve each edge successively.
    right=np.array([np.exp(1j*(np.angle(F)-np.angle(E))),1])
    left=np.exp(-1j*np.angle([F,A*right[0],C]))
    N=left[:,None]*M*right
    maxres=max(maxres,float(np.max(abs(N-abs(M))))/np.max(abs(M)))
    maxsing=max(maxsing,float(np.max(abs(np.linalg.svd(abs(M),compute_uv=False)-np.linalg.svd(M,compute_uv=False))))/np.linalg.norm(M))
    tested+=1
 assert maxres<1e-14 and maxsing<1e-14
 print(json.dumps(dict(exact_active_edge_incidence_rank=X.rank(),phase_variables=5,edge_phases=4,phase_tree_cycle_rank=0,random_complex_controls=tested,max_rephasing_residual=maxres,max_singular_residual=maxsing,CP_identity='Tr([Hu,Hd]^3)=6i (l1-l2)(l2-l3)(l3-l1) Im(Hd12 Hd23 Hd31)',scope='Flat active up block only. General non-diagonal metrics can change singular ratios, and physical CKM relates two sectors; phase removal of one matrix is not proof of CP absence.'),indent=2,default=int))
if __name__=='__main__':main()
