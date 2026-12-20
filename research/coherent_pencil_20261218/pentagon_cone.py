"""A marked five-cycle and the coordinate complex Hermitian slices."""
from cubic_rigidity import *
def run():
    J,N=product()
    gamma=np.concatenate([(J[0]-J[1])[None],J[3:11]])[:,11:,11:]
    rows=[]
    for G in actions():
        v=G[:,7:11,7:11]
        t=np.c_[G[:,0,0]-G[:,0,1],G[:,range(3,7),range(3,7)]]
        assert len(np.unique(t,axis=0))==16 and (t.prod(1)==1).all()
        assert sum(v.trace(axis1=1,axis2=2)**2)==64
        reps=[]
        for j in range(5):
            r=[i for i in range(64) if np.array_equal(v[i]@v,t[:,j,None,None]*(v@v[i]))]
            assert len(r)==4 and len({bytes(v[i]) for i in r})==2
            reps.append(r[0])
        signs=[int((v[i]@v[i])[0,0]) for i in reps]
        adj=(t[reps]==-1).astype(int)
        assert np.array_equal(adj,adj.T) and (adj.sum(1)==2).all() and signs==[1,1,1,-1,1]
        center=signs.index(-1);cut=sorted([center,*map(int,adj[center].nonzero()[0])])
        assert cut==[0,1,3]
        planes=[]
        for p in itertools.combinations(range(5),3):
            a,b,c=gamma[list(p)]
            W=a@b@c
            assert np.array_equal(W@W,-np.eye(16))
            orientation=t[:,p].prod(1)
            spin=G[:,11:,11:]
            assert np.array_equal(spin.transpose(0,2,1)@W@spin,orientation[:,None,None]*W)
            assert sum(orientation)==0
            # Characteristic cone from 16x16 real symbol and polarized determinant
            for x,y,z in [(1,2,2),(2,3,-6),(0,0,0)]:
                H=x*a+y*b+z*c
                assert np.array_equal(H@H,(x*x+y*y+z*z)*np.eye(16)) and H.trace()==0
                vec=np.zeros(27,int);vec[:3]=[4,4,1]
                for i,d in zip(p,(x,y,z)):
                    if i==0:vec[:2]+=[d,-d]
                    else:vec[i+2]=d
                assert sum(c0*vec[i]*vec[j]*vec[k] for (i,j,k),c0 in N.items())==16-x*x-y*y-z*z
            planes.append(p)
        stable=[]
        for j in range(1,8):
            inds=[0,1,2,3,3+j,11,11+j,19,19+j]
            outside=sorted(set(range(27))-set(inds))
            assert not J[inds][:,inds][:,:,outside].any()
            if not G[:,inds][:,:,outside].any():stable.append(j)
        assert stable==[1,2,3]
        # The marked imaginary direction corresponds to octonion index 2.
        links=[{3,5},{11,13},{19,21}]
        missing=[]
        for k in range(3):
            missing.append(sum(set(abs(m[list(links[k])]).argmax(1))==links[k] for m in G))
        rows.append(dict(reps=reps,squares=signs,adjacency=adj.tolist(),cut=cut,planes=planes,stable_complex=stable,
                         zero_stabilizers=missing))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
