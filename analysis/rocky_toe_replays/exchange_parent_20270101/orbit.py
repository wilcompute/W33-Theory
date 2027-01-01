"""Can optimal orientations recur under an order-20 lift?"""
import numpy as np
from itertools import product
from descent import test as descent
def test(src=None):
    if src is None:
        src=descent()
    V=np.array([v for v in product(range(3),repeat=5) if v<tuple(-a%3 for a in v) and sum(a*a for a in v)%3==0])
    def pm(x):
        return (x+1)%3-1
    S=pm(-V@V.T)
    assert np.array_equal(S@S,27*np.eye(40)-6*S)
    C=2*np.eye(6,dtype=int)
    for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:
        C[i,j]=C[j,i]=-1
    roots=(np.eye(6,dtype=int)-np.eye(6,dtype=int)[:,0:1]*[1,2,0,1,2,0])[:,1:]@C[1:,1:]@np.array(src['frame']).T%3
    I=np.eye(4,dtype=int)
    def find():
        for n in range(1,9):
            for word in product(range(6),repeat=n):
                A=I
                for k in word:
                    A=A@src['lifts'][k]%3
                B=I
                for j in range(1,21):
                    B=B@A%3
                    if np.array_equal(B,I): break
                if j==20: return word
    word=find()
    M=V.copy()
    for k in word:
        r=roots[k]
        M=(M-(M@r[:,None])*r)%3
    P=((M[:,None]-V)%3==0).all(2).astype(int)-((M[:,None]+V)%3==0).all(2).astype(int)
    assert np.array_equal(P@S@P.T,S)
    result=dict(word=word)
    assert np.array_equal(np.linalg.matrix_power(P,10),np.eye(40))
    opt=None
    for name,R in [('even',P),('odd',-P),('five',P@P)]:
        basis=[]
        used=set()
        for i in range(40):
            if i in used: continue
            x=np.zeros(40,dtype=int)
            j=i
            a=1
            while j not in used:
                used.add(j)
                x[j]=a
                k=np.flatnonzero(R[j])[0]
                a*=R[j,k]
                j=k
            if a<0: break
            basis.append(x)
        if a<0:
            result[name]=None
            continue
        signs=np.array(list(product([-1,1],repeat=len(basis))))@basis
        assert np.array_equal(signs@R,signs)
        bad=(540-(signs@S*signs).sum(1)//2)//2
        if name=='even':
            opt=signs[bad==240]
        result[name]=dict(count=len(signs),best=int(bad.min()),optimal=int(sum(bad==240)),witness=signs[bad.argmin()].tolist())
    assert len(opt)==8 and result['odd'] is None and result['five']['optimal']==16
    # Conjugate the cyclic group using all simple reflections on the spin space.
    def key(A):
        powers=[np.eye(4,dtype=np.int16)]
        for _ in range(19):
            powers.append(powers[-1]@A%3)
        return min(powers[i].tobytes() for i in (1,3,7,9,11,13,17,19))
    G=np.array(src['lifts'],dtype=np.int16)
    A=np.eye(4,dtype=np.int16)
    for k in word: A=A@G[k]%3
    pts=np.array(list(product(range(3),repeat=4)))[1:]
    Y=pts.copy()
    for j in range(1,21):
        Y=Y@A%3
        assert ((Y==pts).all(1).sum()==(80 if j==20 else 0))
    result["cycles_on_vectors"]=[20]*4
    todo=[key(A)]
    seen=set(todo)
    while todo:
        B=np.frombuffer(todo.pop(),dtype=np.int16).reshape(4,4)
        for g in G:
            k=key(-g@B@g%3)
            if k not in seen:
                todo.append(k)
                seen.add(k)
    result['groups']=len(seen)
    assert len(seen)*8==10368
    # Orbit sizes of optimal invariant signs, for the Weyl action.
    moves=[]
    for r in roots:
        N=(V-(V@r[:,None])*r)%3
        Q=((N[:,None]-V)%3==0).all(2).astype(int)-((N[:,None]+V)%3==0).all(2).astype(int)
        moves.append(Q)
    moves=np.array(moves,dtype=np.int8)
    remaining={s.astype(np.int8).tobytes() for s in opt}
    result['orbits']=[]
    while remaining:
        todo=[min(remaining)]
        seen=set(todo)
        while todo:
            for s in moves@np.frombuffer(todo.pop(),dtype=np.int8):
                k=s.tobytes()
                if k not in seen:
                    todo.append(k)
                    seen.add(k)
        result['orbits'].append([len(seen),51840//len(seen),len(seen&remaining)])
        remaining-=seen
    return result
if __name__=='__main__':
    print(test())
