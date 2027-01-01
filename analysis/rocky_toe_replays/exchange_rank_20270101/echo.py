from pencil import *
rng=np.random.default_rng(2027)
def echo(a,b,k):
    return sum(d*np.trace(np.linalg.matrix_power(step(i,a,b,k),3)) for i,d in enumerate(dims))/240
out=[]
for a,b in [coins(.5,0),coins(1,0),coins(1,np.pi/6),coins(.3,.21),(n,n)]:
    k=rng.uniform(-2,2,3)
    err=float(abs(echo(a,b,k)-((a*b)**3)@np.cos(6*k)))
    assert err<1.e-12,err
    f0=echo(a,b,np.zeros(3))
    weights=np.array([((f0-echo(a,b,d*np.pi/6))/2).real for d in np.eye(3)])
    weights[abs(weights)<1.e-13]=0
    products=np.cbrt(weights)
    m=np.sqrt(max(0,(1-sum(products))/2))
    assert abs(m-np.linalg.norm(a-b)/2)<1.e-7
    # inversion for reflection using the common mean amplitude
    mu=np.sqrt((1-m*m)/3)
    delta=np.sqrt(np.maximum(0,mu**2-products))
    val=[]
    for signs in it.product([-1,1],repeat=3):
        if abs(delta@signs)<1e-7:
            c=mu+delta*signs
            d=mu-delta*signs
            assert min(np.linalg.norm(a-c),np.linalg.norm(a-d))<1e-7
            val.append(c.tolist())
    assert val
    g=gaps(a,b)
    for i,den in [(3,4),(4,64)]:
        assert abs(np.prod(g[i][::4])-m**dims[i]/den)<1e-11
    out.append(dict(weights=weights.tolist(),s=float(m),rank=int(sum(weights>0)),candidates=val,residual=err))
print([(x['rank'],x['s']) for x in out])
(p/'echo.json').write_text(json.dumps(out,indent=1)+'\n')
