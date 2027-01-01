"""Native exchange words for explicit full-Bloch communication witnesses.
The integer witness is from Schlösser-Kleinmann arXiv:2603.01255 (2026).
Classical bounds and selected words certified independently.
"""
import itertools as it, json, math, numpy as np
from fractions import Fraction as F
from pathlib import Path
import native_exchange as ne

# Multiplicity basis: - and + eigenlines of S23 within the real standard irrep.
B = np.array([[0,-2],[1,1],[-1,1]],dtype=float)/np.sqrt([2.,6.])
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
sw = [ne.SW12,ne.SW13,ne.SW23]
omega=np.exp(2j*np.pi/3)
def native():
    m=[]
    for p in sw:
        S=B.T@np.eye(3)[list(p)]@B
        U=(np.eye(2)+S)/2+omega*(np.eye(2)-S)/2
        assert np.max(abs(np.linalg.matrix_power(U,3)-np.eye(2)))<1e-13
        m.append(U)
    return m
def rotation(U):
    return np.einsum('aij,bji->ab', pauli,U@pauli@U.conj().T).real/2
def words(maxlen, inv=False):
    U=native(); R=[rotation(x.conj().T if inv else x)for x in U]
    vec=[np.array([0.,0.,1.])];w=[()];seen={tuple(vec[0])};starts=[1]
    last=0
    for k in range(1,maxlen+1):
        end=len(vec)
        for i in range(last,end):
            for j,r in enumerate(R):
                x=r@vec[i];key=tuple(np.round(x,12))
                if key in seen:continue
                seen.add(key);vec.append(x);w.append(w[i]+(j,))
        last=end;starts.append(len(vec))
    # Measurement read word needs reversing chronological inverse sequence.
    if inv:w=[x[::-1]for x in w]
    return np.array(vec),w,starts
Y=np.array([[1,1,1],[-1,1,1],[1,-1,1],[1,1,-1],[1,1,0],[1,0,1],[0,1,1],[1,-1,0],[1,0,-1],[0,1,-1]],dtype=int)
X=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],dtype=int)
C=X@Y.T # integer twice witness
def class_bounds(C):
    out=[]
    for d in range(1,7):
        best=-1;arg=None
        for g in it.product(range(d),repeat=len(C)):
            A=np.zeros((d,C.shape[1]),int)
            for i,m in enumerate(g):A[m]+=C[i]
            val=int(np.abs(A).sum())
            if val>best:best=val;arg=g
        out.append(dict(messages=d,twice_bound=best,encoding=list(arg)))
    assert [r['twice_bound']for r in out]==[0,24,30,36,42,48]
    return out

def target_orbit():
    # Search coupled discrete word sets. The fixed selected words below are exact-certified.
    P,pw,ps=words(8);M,mw,ms=words(8,True)
    rng=np.random.default_rng(20270101)
    base=[]
    for k in range(32):
        if k==0:Q=np.eye(3)
        else:
            Q,R=np.linalg.qr(rng.normal(size=(3,3)));Q*=np.sign(np.diag(R))
            if np.linalg.det(Q)<0:Q[:,0]*=-1
        base.append(X@Q)
    winners=[]
    for A in range(2,9):
        for D in range(2,9):
            p=P[:ps[A]];m=M[:ms[D]];best=-1;ix=iy=None
            for seed in base:
                r=seed;val=0
                for k in range(12):
                    j=np.argmax(m@((C.T@r).T),axis=0);s=m[j]
                    i=np.argmax(p@((C@s).T),axis=0);r=p[i]
                    z=float(np.sum(C*(r@s.T)))
                    if z-val<1e-13:break
                    val=z
                if z>best+1e-13:best=z;ix=i;iy=j
            if best>30:
                # actual max contacts after shortest setting choices
                L=max(len(pw[i])for i in ix)+max(len(mw[j])for j in iy)
                tol=1-(30/best)**(1/L)
                winners.append(dict(A=A,D=D,twice_witness=best,contacts=L,p_ceiling=tol,prep=[pw[i]for i in ix],measure=[mw[j]for j in iy]))
    print('Candidates',len(P),len(M),'violations',len(winners))
    report=[]
    for policy in (lambda r:(r['contacts'],-r['twice_witness']), lambda r:(-r['p_ceiling'],r['contacts']),lambda r:(-r['twice_witness'],r['contacts'])):
        r=min(winners,key=policy)
        print(r)
        if r not in report:report.append(r)
    return report

def op(word):
    O=ne.ga()
    for k in word:O=ne.ga_mul(ne.u(sw[k]),O)
    return O
def expectation(word_a,word_b):
    # Physical 27d probability via group algebra: read negative S23 => E=-S23.
    e=ne.ga_add(ne.ga(ne.ID,ne.I),ne.ga(ne.SW23,(-F(1),F(0))))
    e=ne.ga_scale(F(1,2),e)
    singlet={p:(F(ne.parity(p),6),F(0))for p in ne.PERMS}
    rho=ne.ga_scale(F(1,8),ne.ga_add(e,ne.ga_scale(-1,singlet)))
    G=ne.ga_mul(op(word_b),op(word_a))
    rho=ne.ga_mul(ne.ga_mul(G,rho),ne.ga_dag(G))
    E=ne.tr(ne.ga_mul(ne.ga(ne.SW23,(-F(1),F(0))),rho))
    assert E[1]==0
    return E[0]

def certify(selected):
    u1,u2,u3,w,rho,Pplus,res=ne.matrices();U=[u1,u3,u2]
    E=np.eye(27)-2*Pplus
    L1=max(len(w) for w in selected['prep'])
    L2=max(len(w) for w in selected['measure'])
    actual=[];exact=[];resid=0.
    def mat(word):
        M=np.eye(27,dtype=complex)
        for k in word:M=U[k]@M
        return M
    for a in selected['prep']:
        aa=(2,)*(L1-len(a))+tuple(a)
        v=[];n=[]
        for b in selected['measure']:
            bb=tuple(b)+(2,)*(L2-len(b))
            c=expectation(aa,bb);assert c==expectation(a,b)
            g=mat(bb)@mat(aa)
            v.append(str(c));y=np.trace(E@g@rho@g.conj().T).real
            n.append(float(y));resid=max(resid,abs(float(c)-y))
        actual.append(n);exact.append(v)
    val=sum(F(x)*int(C[i,j])for i,v in enumerate(exact)for j,x in enumerate(v))
    assert val>30 and resid<1e-12
    assert abs(float(val)-selected['twice_witness'])<1e-10
    selected=dict(**selected,exact_twice_witness=str(val),classical_trit_twice_bound=30,exact_expectations=exact,
                  measured_expectation_residual=resid,padding_lengths=[L1,L2],uniform_absolute_probability_margin=float((val-30)/(2*48)),
                  depol_ceiling=float(1-(30/float(val))**(1/(L1+L2))))
    # Unconditional no-click is an outcome, not a discard. Fair local replacement
    # yields W -> eta_A eta_B W, when loss is setting-independent; no extra seed needed.
    selected['minimum_joint_success_for_random_replacement']=float(30/val)
    selected['worst_case_joint_no_click_bound']=float((30+48)/(val+48))
    return selected

if __name__=='__main__':
    bounds=class_bounds(C)
    import sys
    sels=target_orbit() if "--search" in sys.argv else [{'A': 3, 'D': 4, 'twice_witness': 30.0003662109375, 'contacts': 7, 'p_ceiling': 1.7438494430699336e-06, 'prep': [[1, 0, 2], [0, 0, 2], [1, 2, 1], [0, 2, 1], [0, 2, 0], [0, 1, 0]], 'measure': [[2, 1, 2, 1], [0, 2, 2, 1], [0, 1], [1, 0, 1, 1], [0, 1, 0, 1], [1, 2, 1, 1], [2, 1, 1, 0], [1, 2, 0], [1, 0, 2, 0], [2, 2, 0, 1]]}, {'A': 5, 'D': 6, 'twice_witness': 30.710193514823906, 'contacts': 11, 'p_ceiling': 0.002124762592328744, 'prep': [[1, 0, 2, 0, 2], [0, 2, 1, 0], [0, 2, 0, 1], [1, 0, 2, 1, 2], [1, 1, 0, 0, 2], [0, 1, 1, 0, 1]], 'measure': [[2, 2, 0, 2, 2, 0], [0, 1, 1, 0, 0], [1, 2, 1, 2, 2, 0], [0, 2, 0, 2, 0], [0, 1, 2, 2, 0, 1], [0, 1, 2, 1, 0], [0, 1, 0, 1, 2, 0], [1, 1, 2, 1, 0, 1], [2, 1, 0, 0, 1], [0, 2, 0, 1, 1]]}, {'A': 8, 'D': 8, 'twice_witness': 30.817991453222927, 'contacts': 16, 'p_ceiling': 0.001679917098640904, 'prep': [[1, 0, 0, 1, 1, 2, 1], [0, 1, 2, 2, 0], [0, 1, 2, 0, 1, 1, 2, 0], [1, 0, 2, 1, 0, 0, 2, 0], [0, 0, 1, 2, 0, 0, 1, 1], [1, 1, 0, 2, 1]], 'measure': [[2, 2, 1, 2, 0, 2, 2, 0], [0, 0, 1, 2, 1, 2, 0], [1, 2, 0, 2, 0, 1, 0], [2, 0, 0, 2, 0, 0, 2, 1], [0, 0, 2, 2, 0], [0, 0, 2, 1, 1, 2, 1, 0], [0, 0, 1, 0, 2, 1], [1, 0, 1, 2, 1, 0, 2, 0], [2, 2, 0, 1, 2, 0, 1, 0], [0, 1, 0, 2, 1, 1, 2, 1]]}]
    out=dict(witness_coefficients_twice=C.tolist(),classical_bounds=bounds,compiled=[certify(s)for s in sels],
             ideal_qubit_bound=6*math.sqrt(2)+4*math.sqrt(3),
             reference='https://arxiv.org/abs/2603.01255')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
