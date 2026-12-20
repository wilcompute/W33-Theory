"""Check all 64 actions against every basis product in H3(O), using twice the product."""
from exceptional_actions import *
def run_checks():
    O=np.array(json.load(open('exceptional_actions.json'))['oct_matrices'])
    reps=[np.array(r['matrices']) for r in json.load(open('signed_matrices.json')) if r['dim']==2]
    B=np.zeros((27,3,3,8),int)
    for i in range(3):B[i,i,i,0]=1
    for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):
        for l in range(8):
            B[3+8*k+l,i,j,l]=1
            B[3+8*k+l,j,i,l]=1 if l==0 else -1
    E=np.eye(8,dtype=int)
    P=np.array([[octmul(a,b) for b in E] for a in E])
    def coords(X):
        Y=B.reshape(27,-1)
        Z=X.reshape(-1,72)@Y.T//(Y*Y).sum(1)
        assert np.array_equal(Z@Y,X.reshape(-1,72))
        return Z.reshape(*X.shape[:-3],27)
    Q=np.einsum('aiju,bjkv,uvt->abikt',B,B,P,optimize=True)
    J=coords(Q+Q.swapaxes(0,1))
    # Peirce tangent at E33. Twice Jordan multiplication gives Cl(9,0).
    gamma=np.concatenate([(J[0]-J[1])[None],J[3:11]])[:,11:,11:]
    assert np.array_equal(gamma[:,None]@gamma[None,:]+gamma[None,:]@gamma[:,None],2*np.eye(9)[:,:,None,None]*np.eye(16))
    chars=np.array([np.trace(r['matrices'],axis1=1,axis2=2) for r in sorted(json.load(open('signed_matrices.json')),key=lambda r:-r['dim'])])
    chars=np.c_[chars,-chars]
    out=[]
    for R in reps:
        U=np.zeros((64,3,3),int);U[:,:2,:2]=np.concatenate([R,-R])
        U[:,2,2]=np.rint(np.linalg.det(U[:,:2,:2]))
        G=coords(np.einsum('gij,ajku,glk,gtu->gailt',U,B,U,O,optimize=True))
        assert np.array_equal(G[None,:]@G[:,None],G[T])
        assert len(set(map(bytes,G)))==64
        for M in G:
            perm=abs(M).argmax(1);sig=M.sum(1)
            assert np.array_equal(J@M,J[perm[:,None],perm[None,:]]*sig[:,None,None]*sig[None,:,None])
        spin=G[:,11:,11:];vector=np.zeros((64,9,9),int)
        vector[:,0,0]=G[:,0,0]-G[:,0,1];vector[:,1:,1:]=G[:,3:11,3:11]
        assert np.array_equal(spin.transpose(0,2,1)[:,None]@gamma@spin[:,None],np.einsum('gab,bij->gaij',vector,gamma))
        mult=[(chars@X.trace(axis1=1,axis2=2)//64).tolist() for X in [vector,spin]]
        assert mult==[[1,0,0,0,0],[0,1,1,1,1]]
        out.append(dict(vector_spin_signed=mult,distinct=64,basis_checks=64*27**2,character=G.trace(axis1=1,axis2=2).tolist(),signed_permutations=((abs(G).argmax(2)+1)*G.sum(2)).tolist()))
    assert [x['character'] for x in out]==[x['character'] for x in json.load(open('exceptional_actions.json'))['jordan']]
    return out
if __name__=='__main__':print(json.dumps(run_checks()))
