"""Recover the qutrit as the complement of the diagonal singlet, then test microscopic source assumptions."""
from logical_axes import *
from tangent import columns
from centers import values
from scipy.optimize import minimize_scalar
def rank(A):
    M=np.array(A).reshape(len(A),-1)
    return int(np.linalg.matrix_rank(np.hstack([M.real,M.imag]),tol=1.e-9))
def brackets(A,B):return [1j*(a@b-b@a) for a in A for b in B]
def algebra():
    S=(E+sum(a@b for a,b in zip(L,R)))/4
    assert np.allclose(S,np.ones((4,4))/4)
    V=(L-R)/2
    Q=[(L[i]@R[j]+L[j]@R[i])/2 for i,j in itertools.combinations(range(3),2)]
    Q.extend([L[i]@R[i]-L[2]@R[2] for i in [0,1]])
    assert max(np.linalg.norm(a@S) for a in [*V,*Q])<1e-12
    B=brackets(Q,Q)
    assert rank(B)==rank([*B,*V])==3 and rank([*Q,*brackets(V,Q)])==5
    assert rank([*Q,*V,*brackets(V,V)])==8
    F=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/2
    assert np.allclose(F@F.T,E-S)
    H=[]
    for i,j in itertools.combinations(range(4),2):
        z=E[:,i]-E[:,j]
        H.append(np.outer(z,z)/2)
    assert np.allclose(sum(H),2*(E-S))
    assert rank(H)==6 and rank(H+brackets(H,H))==9
    assert rank(Q+[x-(E-S)/3 for x in H])==5
    return F,dict(QQ=rank(B),VQ=rank(brackets(V,Q)),exchange=rank(H),closure=9)
def monomials(root):
    target=np.ones(3,int);target[root]=-2
    arcs=list(itertools.permutations(range(3),2))
    for n in range(1,5):
        solutions=[]
        for choice in itertools.combinations_with_replacement(arcs,n):
            q=np.zeros(3,int)
            for a,b in choice:q[a]-=1;q[b]+=1
            if np.array_equal(q,target):solutions.append(choice)
        if solutions:return solutions
def branches(F):
    charges=[q for q in itertools.product(range(-3,4),repeat=3) if sum(q)==0 and 0 not in q]
    minimal=[q for q in charges if sum(x*x for x in q)==min(sum(x*x for x in p) for p in charges)]
    assert len(minimal)==6 and all(len(monomials(i))==1 for i in range(3))
    rows=[]
    for r in json.load(open('trees.json')):
        x=r['z'][:3]
        W=columns(x,r['turn'])
        assert np.allclose((F@W).conj().T@(F@W),W.conj().T@W)
        scores=[]
        for i in range(3):
            amp=np.prod([np.vdot(W[:,a],W[:,b]) for a,b in monomials(i)[0]])
            scores.append(float(abs(amp)))
        assert np.argmax(scores)==1
        # Link sources each have a separate phase lock. The product alone fixes only the sum.
        alpha=np.array([.32,-.51,.72])
        phases=np.exp(1j*alpha)
        assert abs(np.prod([(W[:,a]*phases[a]).conj()@(W[:,b]*phases[b]) for a,b in monomials(1)[0]])-scores[1]*np.exp(1j*(alpha[0]-2*alpha[1]+alpha[2])))<1e-12
        def energy(phi,i):
            c=values(x,phi)[i,0]
            M=columns(x,phi)
            A=abs(np.prod([np.vdot(M[:,a],M[:,b]) for a,b in monomials(i)[0]]))
            return -np.sqrt(1+c)-np.sqrt(1-c)-A
        minima=[]
        for i in range(3):
            grid=np.linspace(0,np.pi,257);k=np.argmin([energy(t,i) for t in grid])
            s=minimize_scalar(lambda t:energy(t,i),bounds=(grid[max(k-1,0)],grid[min(k+1,256)]),method='bounded')
            minima.append([float(np.degrees(s.x)),float(s.fun)])
        a,b,f=x
        A=np.cos(a)**2;B=np.cos(b)**2;C=f*np.sin(a)*np.sin(b)
        D=(A*B-C*C)/(2*B-1)
        t=np.arccos((D-A*B-C*C)/(2*np.sqrt(A*B)*C))
        assert abs(values(x,t)[2,0])<1e-10 and D>A
        competitor=dict(angle=np.degrees(t),D=D,A=A,product=np.sqrt(B*D))
        rows.append(dict(competitor=competitor,branch=r['branch'],links=scores,minima=minima))
    return rows
if __name__=='__main__':
    F,a=algebra()
    print(json.dumps(dict(algebra=a,branches=branches(F)),indent=2))
