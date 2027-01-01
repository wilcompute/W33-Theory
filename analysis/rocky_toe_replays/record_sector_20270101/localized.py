"""Compare full localized permutation inputs with every A5 block."""
from sectors import np,it,p,json,step,dims,group,X,t,reps,key,C,n
elems=list(reps)
characters=np.array([[np.trace(M) for M in reps[g]]for g in elems])
assert np.allclose(characters.T@characters,60*np.eye(5))
for g,h in it.product(elems,repeat=2):
    j=key(np.eye(5,dtype=int)[list(g)]@np.eye(5,dtype=int)[list(h)])
    assert all(np.allclose(a@b,c) for a,b,c in zip(reps[g],reps[h],reps[j]))
def direct(a,b,k):
    # Register lists the positions of the five tiles. Swapping entries j,0 is left matrix multiplication.
    V=np.zeros((240,240),complex)
    phase=np.exp(-1j*X@k)
    for idx,h in enumerate(elems):
        for i,j in it.permutations(range(4),2):
            z=key(t[j]@t[i]@np.eye(5,dtype=int)[list(h)])
            V[4*elems.index(z)+j,4*idx:4*idx+4]+=phase[i]*phase[j]*C(a)[j,i]*C(b)[i]
    return V
def test(a,b,k):
    W=direct(a,b,k)
    assert np.allclose(W.conj().T@W,np.eye(240))
    D=[step(i,a,b,k) for i in range(5)]
    sv=np.linalg.svd(W-np.eye(240),compute_uv=False)
    parts=[np.linalg.svd(m-np.eye(len(m)),compute_uv=False) for m in D]
    full=np.concatenate([np.repeat(v,d)for v,d in zip(parts,dims)])
    assert np.allclose(np.sort(full),np.sort(sv),atol=1e-11)
    # Return to identity, all four input ports, without averaging initial records.
    j=4*elems.index(tuple(range(5)))
    for r in [1,2,3,5,9]:
        y=np.linalg.matrix_power(W,r)[j:j+4,j:j+4]
        q=sum(d*np.einsum('aibi->ab',np.linalg.matrix_power(m,r).reshape(4,d,4,d)) for d,m in zip(dims,D))/60
        assert np.allclose(y,q)
    return [float(min(s)) for s in parts]
rows=[]
for eps in [0,.2,.1,.05]:
    u=np.array([1,-1,0])*eps/np.sqrt(2)
    a,b=(n-u)/np.sqrt(1+eps**2),(n+u)/np.sqrt(1+eps**2)
    mins=test(a,b,np.zeros(3))
    linear=np.linalg.svd(step(3,a,b,np.zeros(3))-np.eye(16),compute_uv=False)[-5]
    rows.append(dict(eps=eps,minimum=mins,other_four=float(linear)))
test(a,b,np.array([.27,-.3,.14]))
print(rows)
(p/'localized.json').write_text(json.dumps(rows,indent=1)+'\n')
