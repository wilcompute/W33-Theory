"""Checks of the analytic cover bounds on the real spanning tree. Small N is not a phase estimator."""
from bounds import *
from scipy.integrate import quad
def edge_matrix():
    E=EDGES+[(b,a) for a,b in EDGES]
    return np.array([[int(b==c and a!=d) for c,d in E] for a,b in E],dtype=np.int64)
def test():
    B=edge_matrix()
    for l in range(6,34,2):
        assert np.trace(np.linalg.matrix_power(B,l))==tr(l)
        a,b=moment(l)
        val=quad(lambda x:(1/(np.sqrt(1+x*x)+np.sqrt(3+x*x)))**l,0,np.inf,epsabs=1.e-42)[0]/np.pi
        assert float(a)<=val<=float(b)
    low=compute()
    assert low['high']<.008945 and low['low']>.007906
    # N=2. Each permutation is a sign on the antisymmetric sheet mode.
    N=256
    s=np.arange(N)
    E0=-np.sqrt(1+np.linalg.svd(BASE,compute_uv=False)**2/4).sum()
    E=[]
    tr6=[]
    for v in s:
        M=BASE.copy()
        for i,k in enumerate(CHORDS):
            a,b=EDGES[k];M[a,b-7]=(-1)**int(v>>i&1)
        E.append(E0-np.sqrt(1+np.linalg.svd(M,compute_uv=False)**2/4).sum())
        y=np.array([M[a,b-7] for a,b in EDGES]*2)
        tr6.append(tr(6)+int(np.trace(np.linalg.matrix_power(y[:,None]*B,6))))
    assert min(E)>=2*E0-1e-11 and min(tr6)>=0
    L=8*np.eye(N)
    for i in range(8):L[s,s^(1<<i)]-=1
    rows=[]
    for J in (.001,.008,.009,.02,.1):
        e,Q=np.linalg.eigh(np.diag(E)+J*L/2)
        prob=Q[:,0]**2
        rows.append(dict(J=J,E=float(e[0]),isolated=float(prob[0]),six=float(prob@tr6/12)))
    print(rows)
    (p/'covers.json').write_text(json.dumps(rows,indent=1)+'\n')
if __name__=='__main__':test()
