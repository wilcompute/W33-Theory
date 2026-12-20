"""SO(3)-equivariant linear flavor maps, sparse texture and the obstruction to closure."""
from cubic_rigidity import *
from inverse_tensor import invariant,cross
def coords(H):
    return np.r_[H.diagonal().real,*[u for i,j in [(0,1),(0,2),(1,2)] for u in [H[i,j].real,H[i,j].imag]]]
def matrix(v):
    H=np.diag(v[:3]).astype(complex)
    for i,(a,b) in enumerate([(0,1),(0,2),(1,2)]):
        H[a,b]=v[3+2*i]+1j*v[4+2*i];H[b,a]=H[a,b].conjugate()
    return H
def test():
    J,N=product();idx=[0,1,2,3,5,11,13,19,21]
    B=[matrix(v) for v in np.eye(9)]
    for i,X in enumerate(B):
        for j,Y in enumerate(B):
            assert np.array_equal(coords(X@Y+Y@X),J[idx[i],idx[j],idx])
    generators3=[np.array([coords(cross(a)@H-H@cross(a)) for H in B],int) for a in np.eye(3)]
    I=np.eye(9,dtype=int)
    A=np.vstack([np.kron(g,I)-np.kron(I,g.T) for g in generators3])
    assert rank(map(sparse,A))==78
    S=np.diag([1.,3.,-4.]);P=1j*cross([2.,1.,3.])
    X=S+P;Y=2*S-3*P+np.eye(3)
    assert abs(invariant(X,Y))<1e-10
    other=matrix([2,0,1,1,1,1,0,0,2])
    bad=invariant(X,other)
    assert abs(bad)>1e-6
    # Selected real zero link. The two remaining Jordan links regenerate it.
    assert np.array_equal(J[11,19],np.eye(27,dtype=int)[3])
    rows=[]
    for branch in json.load(open('link_texture.json')):
        if branch['zero']!='01':continue
        for v in branch['solutions']:
            a,b,c,d,e=v['coeff']
            M=np.array([[a,0,d],[0,b,e],[d,e,c]])
            assert abs((M@M)[0,1]-d*e)<1e-12
            if v['mass']<80 and 180<v['delta']<240:
                rows.append(dict(index=branch['index'],regenerated=d*e,**v))
    return dict(commutant_dimension=3,shared=invariant(X,Y),unrestricted=bad,illustrations=rows)
if __name__=='__main__':print(json.dumps(test(),indent=2))
