"""Recover the glue from polar lines, classify phase, and contract the extracted seed."""
import numpy as np,json,itertools
def run():
    lines=json.load(open('polar_frame.json'))['triples']
    classes=json.load(open('polar_eight.json'))['classes']
    R=np.array([3*np.eye(9,dtype=int)[l].sum(0)-1 for l in lines])
    E=3*np.eye(9,dtype=int)
    roots=np.array([E[i]-E[j] for i,j in itertools.permutations(range(9),2)]+
          [s*(E[list(l)].sum(0)-1) for l in itertools.combinations(range(9),3) for s in [1,-1]])
    # Pairings against two adjacent simple roots reduce modulo the A2 root lattice.
    codes=np.array([roots@(R[a]-R[b])//9%3 for a,b,c in classes]).T
    C=set(map(tuple,codes))
    target={(i,(i+j)%3,(i-j)%3,j) for i,j in itertools.product(range(3),repeat=2)}
    for p in itertools.permutations(range(4)):
        for sig in itertools.product([1,-1],repeat=4):
            aligned={tuple(np.array(x)[list(p)]*sig%3) for x in C}
            if aligned==target:break
        if aligned==target:break
    assert aligned==target and len(C)==9
    # Choose as first qutrit label the linear coordinate constant on the fourth class
    coord=np.zeros(9,dtype=int)
    for value,k in enumerate(classes[p[3]]):coord[lines[k]]=value
    a=coord**2%3
    assert a.sum()%3==0
    linephase=np.array([a[t].sum()%3 for t in lines])
    assert list(linephase[np.array(classes)[list(p),0]])==[2,2,2,0]
    grades=np.array([(x@a+(a.sum() if max(x)==2 else (-a.sum() if min(x)==-2 else 0)))//3%3 for x in roots])
    assert np.bincount(grades).tolist()==[78,81,81]
    fixed=roots[grades==0];adj=fixed@fixed.T!=0
    seen=set();sizes=[]
    for i in range(len(fixed)):
        if i in seen:continue
        q=[i];seen.add(i)
        for v in q:
            for u in np.where(adj[v])[0]:
                if u not in seen:q.append(u);seen.add(u)
        sizes.append([len(q),int(np.linalg.matrix_rank(fixed[q]))])
    assert sorted(sizes)==[[6,2],[72,6]]
    # isolate the four-factor-odd vector in eta
    eta=np.zeros(12);eta[[1,5,7,11]]=[1,-1,-1,1];eta/=2
    b=np.array([0,1,0,-1])/np.sqrt(2)
    seed=b@np.array([[eta[(9*r+4*s)%12] for s in range(3)] for r in range(4)])
    glue=np.zeros((3,3,3,3))
    for t in aligned:glue[t]=1/3
    y=glue@seed
    eps=np.zeros((3,3,3))
    for i,j,k in itertools.permutations(range(3)):eps[i,j,k]=np.linalg.det(np.eye(3)[[i,j,k]])
    assert np.allclose(abs(np.sum(y*eps)/np.sqrt(6)),1/np.sqrt(3))
    assert np.allclose(y/(np.sum(y*eps)/6),eps)
    return dict(order=list(p),signs=list(sig),code=sorted([list(map(int,t)) for t in aligned]),
        grades=np.bincount(grades).tolist(),fixed_components=sizes,seed=seed.tolist(),
        postselection_probability=float(np.sum(y*y)),linephase=linephase.tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))