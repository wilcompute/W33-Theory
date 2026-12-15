"""Test whether a point-local trace cubic ansatz plus actual filtration fixes kappa.
Not a computation of geometric cup product.
"""
import json,numpy as np,sympy as s,itertools as it,math
from pathlib import Path
P=Path(__file__).parent;p=10009;t=s.symbols('t')
def rr(A):
 A=np.array(A,dtype=np.int64).copy()%p;r=0;pv=[]
 for j in range(A.shape[1]):
    q=next((i for i in range(r,len(A)) if A[i,j]),None)
    if q is None:continue
    A[[r,q]]=A[[q,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
    for i in range(len(A)):
        if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
    pv.append(j);r+=1
    if r==len(A):break
 return A,pv
def main():
 flags=json.loads((P/'toe_20261215_matter_residue_flag_results.json').read_text())['rows'];maps=json.loads((P/'toe_20261215_matter_evaluation_map_results.json').read_text())['rows']
 out=[]
 for f,m in zip(flags,maps):
    U=lambda a:s.Poly(a,t,modulus=p)
    R=U(sum(c*t**i for i,c in enumerate(m['R12_quotient'])))
    Pows=[U(1)]
    for j in range(22):Pows.append((Pows[-1]*U(t)).rem(R))
    def tr(a):
        return sum(int((a*Pows[j]).rem(R).nth(j)) for j in range(12))%p
    G=np.array([[tr(Pows[i+j]) for j in range(12)] for i in range(12)],dtype=np.int64)
    inv,pv=rr(np.c_[G,np.eye(12,dtype=int)]);assert pv==list(range(12))
    inv=inv[:,12:];mons=[e for e in it.product(range(4),repeat=3) if sum(e)==3]
    forbidden=[i for i,e in enumerate(mons) if e[2]==0 or e[0]>=2]
    for b in f['blocks']:
        F=np.array(b['filtered_family_basis_x_y_z']);W=inv@F%p
        rho=[U(sum(int(a)*t**i for i,a in enumerate(v))) for v in W.T]
        C=[]
        for e in mons:
            z=U(math.factorial(3)//math.prod(math.factorial(a) for a in e))
            for r,n in zip(rho,e):
                for _ in range(n):z=(z*r).rem(R)
            C.append([tr((z*q).rem(R)) for q in Pows[:12]])
        C=np.array(C);r=len(rr(C)[1]);forbid=len(rr(C[forbidden])[1])
        assert r==10 and forbid==5
        # Rank10 means any formal cubic, even with all filtration zero
        # conditions, can be manufactured by an unknown weight lambda.
        out.append({'char':f['char'],'weight':b['weight'],'trace_ansatz_rank':r,'flag_constraints_rank':forbid,'allowed_cubic_image_dim':r-forbid,'allowed_weight_space_dim':12-forbid,'cubic_map_kernel_dim':12-r})
 return {'prime':p,'rows':out,'scope':'hypothetical point-local cubic trace ansatz in residue-dual coordinates; rank proves locality+flag cannot uniquely fix actual kappa, not actual geometric cubic'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
