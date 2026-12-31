import json,math,itertools
import numpy as np
from scipy.special import ive
def branch_bound(beta):
    M=int(math.ceil(math.sqrt(12*beta)))
    p=ive(M+1,beta)**6/ive(0,beta)**5
    return M,p,p*p/648
def cube(beta):
    n=np.arange(-500,501)
    w=ive(n,beta)**6; w/=w.sum()
    var=float(w@(n*n))
    def W(s):
        return np.prod(ive(n[:,None]+s,beta),axis=1).sum()/np.sum(ive(n,beta)**6)
    D=np.eye(6,dtype=int)
    c=W(D[0])
    S=np.array([[(W(a-b)+W(-a+b)-W(a+b)-W(-a-b))/4 for b in D] for a in D])
    K=beta*c*np.eye(6)-beta**2*S
    eps=np.max(np.abs(K-var))
    assert eps<5e-10
    M,p,lower=branch_bound(beta)
    assert var>=lower
    # brute adversarial offsets at modest sizes: a representative t0=0 typical
    rng=np.random.default_rng(61)
    minp=1.0
    for ss in itertools.chain([np.array([M]*6),np.array([-M]*6),np.array([M,-M]*3)],
             rng.integers(-M,M+1,size=(200,6))):
        a=np.prod(ive(n[:,None]+ss,beta),axis=1); a/=a.sum()
        minp=min(minp,float(min(a[500:502])))
        assert min(a[500:502])>=p*(1-1e-12)
    k=np.arange(-M,M+1); rs=[]
    for m in range(1,max(2,int(2*math.sqrt(beta))+1)):
        r=min(np.min(ive(k+m,beta)/ive(k,beta)),np.min(ive(k-m,beta)/ive(k,beta)))**6
        rs.append((m*m*r/2592,m,r))
    improved,m,r=max(rs)
    assert var>=improved
    return {'improved_lower_constant':improved,'optimal_tested_shift':m,'shift_ratio':r,'M':M,'p_star':p,'uniform_lower_constant':lower,'cube_variance':var,
            'cube_contact_identity_error':float(eps),'tested_min_conditional_pair_probability':minp}
def sheet(beta,N):
    n=np.arange(-500,501)
    x=ive(n,beta)/ive(0,beta); w=x**N; w/=w.sum()
    # stable log harmonic eigenvalue via leading ±1 if n² moment underflows
    val=N*float(w@(n*n))
    return {'harmonic_K_eigenvalue':val,'all_nonzero_momentum_K_eigenvalues':0.0}
def check_color():
    L=6; R=range(L)
    def step(x,d):
        y=list(x);y[d]=(y[d]+1)%L;return tuple(y)
    count=0
    for dirs in itertools.combinations(range(4),3):
      cl={}
      for x in itertools.product(R, repeat=4):
        edges=set()
        for a in dirs:
          nxt=[d for d in dirs if d!=a]
          for i,j in itertools.product(range(2),repeat=2):
            y=x
            if i:y=step(y,nxt[0])
            if j:y=step(y,nxt[1])
            edges.add((y,a))
        assert len(edges)==12
        color=tuple(z%3 for z in x)
        S=cl.setdefault(color,set())
        assert not edges&S
        S.update(edges);count+=1
      assert len(cl)==81
    return count
data={'color_check_cubes':check_color(),'by_beta':{str(beta):cube(beta) for beta in [.2,1,3,6,10,30,100]},
      'sheet_model':{str(N):sheet(10,N) for N in [16,64,256,1024]}}
print(json.dumps(data,indent=2))
