"""Exact Lie stabilizer of native Cayley two-fermion pair-transfer vacuum."""
import itertools as it,json,math
from pathlib import Path
import numpy as np,sympy as sp
from scipy.linalg import hadamard
from cayley_u1 import matrices
from orbit import ext,lie,cd
def main():
    _,H,num,_,_=matrices();A=hadamard(8)/np.sqrt(8)
    hs=[]
    for k in range(9):
        rows=list(it.combinations(range(8),k));masks=[sum(1<<(7-i)for i in s)for s in rows]
        C=ext(A,k);h=C.T@H[np.ix_(masks,masks)]@C
        assert cd(h,np.rint(h.real))<1e-10
        hs.append(np.rint(h.real).astype(int))
    rows3=list(it.combinations(range(8),3));sel=[j for j,s in enumerate(rows3)if 0 not in s]
    w,V=np.linalg.eigh(hs[3][np.ix_(sel,sel)])
    v=np.rint(V[:,0]*np.sqrt(28)).astype(int)
    assert v@v==28
    # Integer transverse antisymmetric generators, derive g2 as kernel.
    a=[]
    for i,j in it.combinations(range(7),2):
        E=np.zeros((7,7),int);E[i,j]=1;E[j,i]=-1;a.append(E)
    T=np.array([lie(x,3)@v for x in a]).T
    K=sp.Matrix(T).nullspace();assert len(K)==14
    count=0
    for c in K:
        den=math.lcm(*(int(x.q)for x in c)); x=sum(int(t*den)*e for t,e in zip(c,a))
        assert not np.any(lie(x,3)@v)
        X=np.zeros((8,8),int);X[1:,1:]=x
        for k,h in enumerate(hs):
            L=lie(X,k);assert np.array_equal(h@L,L@h);count+=1
    data={'exact_integer_stabilizer_rank':14,'number_sectors':9,'commutator_checks':count,
          'stabilizer_generators':[list(map(str,c))for c in K]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS: all',count,'exact full-Fock G2 commutators')
if __name__=='__main__':main()
