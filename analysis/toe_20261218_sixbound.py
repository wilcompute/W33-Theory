from toe_20261218_energy import bases,B,weights,np,idx,Counter,json,Path,combinations
hist=Counter()
witness=np.array(json.loads(Path(__file__).with_name("toe_20261218_descent.json").read_text())["signed_squares"])
assert len(witness)==len(B)
counts=Counter()
coverage=np.zeros(len(B),int)
for V in bases:
    a=[idx[tuple(sorted(e))] for e in combinations(V,2)]
    sel=np.isin(B,a).all(1)
    assert sel.sum()==45
    # fix the five edges incident to first vertex
    x=np.ones((1024,216),dtype=np.int8)
    x[:,a[5:]]=1-2*((np.arange(1024)[:,None]>>np.arange(10))&1)
    E=(weights[sel]*np.prod(x[:,B[sel]],axis=2)<0).sum(1)
    hist[tuple(np.bincount(E).tolist())]+=1
    coverage+=sel
    counts[int((witness[sel]<0).sum())]+=1
    flip=x[E.argmax()]
    assert E.max()==45
    C=np.zeros((1024,6,6),int)
    i,j=np.triu_indices(6,1)
    C[:,i,j]=x[:,a]*flip[a]
    C+=C.transpose(0,2,1).copy()
    assert np.array_equal(E==15,np.all(C@C==5*np.eye(6),axis=(1,2)))
    assert np.allclose(E,15+np.sum((C@C-5*np.eye(6))**2,axis=(1,2))/16)
assert np.array_equal(coverage,(abs(weights)==1).astype(int))
print(counts)
out=dict(local={i:x for i,x in enumerate(next(iter(hist))) if x},cliques=72,observed=counts)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
