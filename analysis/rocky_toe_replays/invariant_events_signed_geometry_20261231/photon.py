import json,math
from itertools import combinations
from collections import Counter
import numpy as np
from scipy.special import logsumexp

def theta(beta,alpha):
    t=np.arange(-30,31,dtype=float)
    a=(alpha+.5)%1-.5
    return logsumexp(-2*np.pi**2*beta*(t+a)**2)
def add(C,k,v):
    C[k]+=v
    if C[k]==0: del C[k]
def moved(x,j,s):
    y=list(x); y[j]+=s; return tuple(y)
def path(word,L):
    C=Counter(); x=(0,)*4
    for a,s in word:
        y=moved(x,a,s)
        p=x if s>0 else y
        add(C,(tuple(t%L for t in p),(a,)),s)
        x=y
    assert not any(x)
    return C
def boundary(C,L):
    D=Counter()
    for (x,I),s in C.items():
        for j,a in enumerate(I):
            I0=I[:j]+I[j+1:]
            y=tuple(t%L for t in moved(x,a,1))
            add(D,(y,I0),s*(-1)**j)
            add(D,(x,I0),-s*(-1)**j)
    return D
def fill(word,L):
    W=list(word); orig=path(W,L); C=Counter(); swaps=0
    while True:
        x=(0,)*4; changed=False
        for j,((a,s),(b,t)) in enumerate(zip(W,W[1:])):
            if a<=b:
                x=moved(x,a,s);continue
            p=x
            if s<0:p=moved(p,a,-1)
            if t<0:p=moved(p,b,-1)
            p=tuple(z%L for z in p)
            add(C,(p,(b,a)),-s*t)
            W[j:j+2]=W[j:j+2][::-1]; swaps+=1;changed=True
            break
        if not changed:break
    assert not path(W,L)
    assert boundary(C,L)==orig
    assert boundary(orig,L)==Counter()
    assert sum(abs(c) for c in C.values())<=swaps<=len(W)*(len(W)-1)//2
    return {'length':len(word),'swaps':swaps,'integer_area':sum(abs(c) for c in C.values())}
def quotient(L):
    rng=np.random.default_rng(110+L); dirs=[list(combinations(range(4),k)) for k in range(4)]
    D=[]
    g=np.exp(2j*np.pi*np.arange(L)/L)-1
    x=np.meshgrid(g,g,g,g,indexing='ij',sparse=True)
    lam=sum(abs(a)**2 for a in x)
    for n in (1,2):
     M=np.zeros((L,L,L,L,len(dirs[n+1]),len(dirs[n])),complex)
     for i,I in enumerate(dirs[n+1]):
      for j,a in enumerate(I):
       M[...,i,dirs[n].index(I[:j]+I[j+1:])]=(-1)**j*x[a]
     D.append(M)
    D1,D2=D
    assert np.max(abs(D2@D1))<1e-13
    P=np.eye(6)-D1@D1.conj().swapaxes(-1,-2)/np.where(lam==0,1,lam)[...,None,None]
    z=rng.integers(-2,3,size=(L,L,L,L,6))
    zhat=np.fft.fftn(z,axes=(0,1,2,3))
    m=np.einsum('...ij,...j->...i',D2,zhat)
    q=np.einsum('...ij,...j->...i',P,zhat)
    q0=np.einsum('...ji,...j->...i',D2.conj(),m)/np.where(lam==0,1,lam)[...,None]
    origin=(0,)*4
    h=z.sum(axis=(0,1,2,3))/L**2
    residual=q-q0;residual[origin]=0
    assert np.max(abs(residual))<1e-11
    # add integer exact form and integer cohomology representative with norm coordinate 1
    a=rng.integers(-2,3,size=(L,L,L,L,4))
    da=np.fft.ifftn(np.einsum('...ij,...j->...i',D1,np.fft.fftn(a,axes=(0,1,2,3))),axes=(0,1,2,3)).real
    assert np.max(abs(da-np.rint(da)))<1e-13
    da=np.rint(da).astype(int)
    H=np.zeros_like(z);H[0,0,:,:,0]=1
    assert np.max(abs(np.einsum('...ij,...j->...i',D2,np.fft.fftn(H,axes=(0,1,2,3)))))<1e-13
    z2=z+da+H
    zh2=np.fft.fftn(z2,axes=(0,1,2,3))
    m2=np.einsum('...ij,...j->...i',D2,zh2)
    h2=z2.sum(axis=(0,1,2,3))/L**2
    assert np.allclose(h2-h,[1,0,0,0,0,0])
    assert np.max(abs(m2-m))<1e-11
    return {'q_decomposition_error':float(np.max(abs(residual))),
            'm_quotient_error':float(np.max(abs(m2-m))),
            'harmonic_shift':list(map(float,h2-h)),
            'theta_log_shift_error':float(abs(sum(theta(4,y) for y in h2)-sum(theta(4,y) for y in h)))}
def parity():
    rng=np.random.default_rng(101);N=4
    edges=list(combinations(range(N),2))
    j=rng.normal(size=len(edges))*.4
    alpha=rng.uniform(-.5,.5,N)
    signs=np.array(list(__import__('itertools').product([-1,1],repeat=N)))
    en=sum(J*signs[:,a]*signs[:,b] for J,(a,b) in zip(j,edges))
    errors=[]
    for insert in [(),(0,2)]:
      for h in (0,1,3,-2):
        a=2*np.pi*h*alpha
        direct=np.mean(np.exp(-en+1j*(signs@a))*np.prod(signs[:,list(insert)],axis=1))
        total=0j
        for z in __import__('itertools').product([0,1],repeat=len(edges)):
          deg=np.zeros(N,dtype=int)
          deg[list(insert)]^=1
          w=1.
          for b,J,(v,u) in zip(z,j,edges):
             if b:
               w*=-np.tanh(J);deg[v]^=1;deg[u]^=1
          total+=w*np.prod(np.where(deg,1j*np.sin(a),np.cos(a)))
        total*=np.prod(np.cosh(j))
        assert abs(direct-total)<1e-12
        errors.append(float(abs(direct-total)))
      for beta in (1,4,16):
        # One full harmonic direction, exact character expansion including parity sources.
        a=signs@alpha
        direct=np.mean(np.exp(-en+np.array([theta(beta,x) for x in a]))*np.prod(signs[:,list(insert)],axis=1))
        h=np.arange(-100,101)
        terms=np.mean(np.exp(-en[:,None]+2j*np.pi*a[:,None]*h)*np.prod(signs[:,list(insert)],axis=1)[:,None],axis=0)
        calc=np.sum(np.exp(-h*h/(2*beta))*terms)/np.sqrt(2*np.pi*beta)
        assert abs(direct-calc)<1e-12
        errors.append(float(abs(direct-calc)))
    return max(errors)
def main():
    rng=np.random.default_rng(21); shapes=[]
    for n in (12,24,48,96):
        for i in range(5):
            u=[(int(rng.integers(4)),int(rng.choice([-1,1]))) for _ in range(n//2)]
            word=u+[(a,-s) for a,s in u]
            rng.shuffle(word);shapes.append(fill(word,6))
    out={'parity_sources_max_error':parity(),'quotients':{L:quotient(L) for L in (3,4,6,8)},
         'fillings':shapes,
         'harmonic_elementary_shift':{str(beta):{L:float(max(abs(theta(beta,a+2/L**2)-theta(beta,a))
           for a in np.linspace(-.5,.5,1001))) for L in (4,8,16,32,64)} for beta in (1,4,8,16)}}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
