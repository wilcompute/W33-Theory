"""Test the rank-one witness as a null spinor current and its Lorentz subalgebras."""
from cubic_rigidity import *
def run():
    J,N=product()
    B=np.concatenate([(J[0]-J[1])[None],J[3:11]])
    gamma=B[:,11:,11:]
    point=np.array(json.load(open('one_flow.json'))['point'])
    V=np.zeros((10,27),int);V[0,:2]=1;V[1,:2]=[1,-1];V[2:,3:11]=np.eye(8)
    def bracket(x,y):return x@y-y@x
    def symbol(x):return np.einsum('i,ijk->jk',x,gamma)
    # B is twice boost. Its action on the spinor is gamma.
    for j,b in enumerate(B):
        d=np.zeros_like(V);d[[0,1+j]]=2*V[[1+j,0]]
        assert np.array_equal(V@b,d)
    planes=list(itertools.combinations(range(5),3))
    for plane in planes:
        A=B[list(plane)]
        lie=[*A,*[bracket(x,y) for x,y in itertools.combinations(A,2)]]
        assert rank(map(sparse,lie))==6
        assert rank(map(sparse,lie+[bracket(x,y) for x,y in itertools.combinations(lie,2)]))==6
    results=[]
    for G in actions():
        hist=defaultdict(Counter)
        for y in point@G:
            s=y[11:];E=int(s@s);v=s@gamma@s
            assert np.array_equal(v,np.r_[y[0]-y[1],2*y[3:11]]) and E==sum(y[:2])
            assert v@v==E*E and np.array_equal(symbol(v)@s,E*s)
            for plane in planes:
                k=np.zeros(9,int);k[list(plane)]=v[list(plane)]
                m=v-k;M=symbol(m);H=symbol(k)
                assert np.array_equal(M@M,(m@m)*np.eye(16))
                assert not (H@M+M@H).any()
                assert E*E-k@k==m@m>0
                hist[str(plane)][int(m@m)]+=1
        results.append(hist)
    return dict(energy=int(sum(point[:2])),current=(point[11:]@gamma@point[11:]).tolist(),mass_squared=results)
if __name__=='__main__':print(json.dumps(run(),indent=2))
