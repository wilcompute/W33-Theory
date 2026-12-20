"""Separate the sign chosen by the little group from the spin covering sign."""
from signed_matrices import *
from mass_pencil import F,t
from inverse_tensor import invariant
def audit():
    for x in json.load(open('jordan_verify.json')):
        M=np.array(x['signed_permutations'])
        tr=np.sign(M)*(abs(M)==np.arange(1,28))
        assert np.flatnonzero(tr[:,:11].sum(1)==11).tolist()==[0,35]
        assert np.flatnonzero(tr[:,11:].sum(1)==16).tolist()==[0]
        assert tr[35,11:].sum()==-16 and tr[32].sum()==3
    out={}
    for z in [3,32,35]:
        assert (T[z]==T[:,z]).all() and T[z,z]==0
        out[z]=dict(square_identity=int(np.isin(T.diagonal(),[0,z]).sum()//2))
        out[z]['center']=int(((T==T.T)|(T==T[z,T.T])).all(axis=1).sum()//2)
    # Cross-check determinant against direct weak-basis computation
    a,b,c=t['sines'];x,y,w=np.sqrt(1-np.array(t['sines'])**2)
    e=np.exp(1j*t['delta'])
    V=np.array([[x*w,a*w,c/e],[-a*y-x*b*c*e,x*y-a*b*c*e,b*w],[a*b-x*y*c*e,-x*b-a*y*c*e,y*w]])
    assert np.allclose(V@V.conj().T,np.eye(3))
    for row in json.load(open('mass_pencil.json'))['rows']:
        for z in row['cos_delta']:
            assert abs(F(row['signs'],t['sines'],z))<1e-9*abs(F(row['signs'],t['sines'],-1))
        s=row['signs']
        def d(i):
            r,l=t['ratios'][i:i+2]
            return np.diag([1,s[i]/r,s[i+1]/r/l])
        X=d(0);Y=V@d(2)@V.conj().T
        U=X-np.trace(X)*np.eye(3)/3;D=Y-np.trace(Y)*np.eye(3)/3
        tr=lambda m:np.trace(m).real
        Z=tr(D@D)*U@U-tr(U@D)*(U@D+D@U)+tr(U@U)*D@D
        B=tr(D@Z)*U-tr(U@Z)*D
        assert abs(np.linalg.det(B/np.linalg.norm(B)).real-invariant(X,Y))<1e-9
        assert abs(3*np.linalg.det(B).real/F(s,t['sines'],np.cos(t['delta']))-1)<1e-6
    return out
if __name__=='__main__':print(json.dumps(audit(),indent=2))
