"""Remove one spectral link in the charged spurion frame."""
from inverse_tensor import *
import sys
def run(folder):
    get=lambda f:json.load(open(folder/f'toe_pass13006_{f}.json'))
    x=np.array(get('seesaw_zero')['full'][0][1])**3
    D=np.array([x[0],x[1],1.]);a=x[2:5]
    S=np.diag(D/max(abs(D)));a=a/np.linalg.norm(a)
    links=[np.outer(I[i],I[j])+np.outer(I[j],I[i]) for i,j in [(0,1),(0,2),(1,2)]]
    out=[]
    for i,(_,ie,mu,k,*rest) in enumerate(get('shared_lepton')):
        w,U=np.linalg.eigh(S+mu*I+1j*k*cross(a))
        U=U[:,np.argsort(abs(w)**(-1 if ie else 1))]
        starts=Rotation.random(160,random_state=932+i).as_rotvec()
        for j in range(3):
            A=np.stack([np.diag(I[0]),np.diag(I[1])]+[v for l,v in enumerate(links) if l!=j])
            n,rows=solve(A,U,starts)
            for r in rows:
                b,*c=r.pop('coeff')
                B=np.stack([np.diag(v) for v in I]+list(A[2:]))
                t=np.array([b+c[0],b+c[1],b,*c[2:]])
                M=t@B.reshape(5,9)
                r['coeff']=t.tolist()
                r['cancellation']=float(abs(t)@np.linalg.norm(B,axis=(1,2))/np.linalg.norm(M))
                def obs(v):
                    w,V=np.linalg.eigh(np.einsum('a,aij->ij',v,B))
                    if r['inverse']:w=1/w
                    ix=np.argsort(abs(w));p,q,s=w[ix]**2
                    return np.r_[angles(U.conj().T@V[:,ix]),(q-p)/(s-p)]
                y=obs(t)
                assert np.max(abs(y-[.3039,.0224,.48,74.9/2513]))<2e-6
                r['fractional_sensitivity']=np.linalg.norm([(obs(t+h)-obs(t-h))/(2e-6*y) for h in np.diag(t)*1e-6],axis=0).tolist()
            out.append(dict(index=i,zero=['01','02','12'][j],rotations=n,solutions=rows))
    return out
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'data'),indent=2))
