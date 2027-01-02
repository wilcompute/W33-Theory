from cell import *
from scipy.linalg import solve
def generators():
    for i,j in it.combinations(range(3),2):
        A=np.zeros((3,3),complex);A[i,j]=.5
        yield A+A.T
        yield 1j*(A-A.T)
    yield np.diag([1,-1,0])/2
    yield np.diag([1,1,-2])/np.sqrt(12)
T=[kron(identity(3**i),kron(g,identity(3**(5-i))),format='csr') for i in range(4) for g in generators()]
def anticom(k):
    v=np.column_stack([t@B[:,k] for t in T])
    F=np.array([t@v for t in T]).transpose(0,2,1)
    return F+F.swapaxes(0,1)
def evaluate():
    F=np.stack([anticom(i) for i in range(2)])
    F=F.reshape(-1,N)
    G=solve(H.toarray()+6*np.eye(N),F.T,assume_a='pos').T
    F=F.reshape(2,4,8,4,8,N)
    G=G.reshape(F.shape)
    out=[]
    for angle in np.arange(12)*np.pi/6:
        v=np.array([np.cos(angle/2),np.sin(angle/2)])
        C=np.eye(4)*4/3
        for i,j in it.combinations(range(4),2):
            C[i,j]=C[j,i]=(v@proj(i,j)@v-1/3)/2
        f=v[0]*F[0]+v[1]*F[1]
        g=v[0]*G[0]+v[1]*G[1]
        out.append(float(-np.einsum('iajbn,kambn,ik,jm->',f.conj(),g,C,C,optimize=True).real/144))
    return out
if __name__=='__main__':
    out=evaluate()
    print(out)
    (p/'pin.json').write_text(json.dumps(out,indent=1)+'\n')
