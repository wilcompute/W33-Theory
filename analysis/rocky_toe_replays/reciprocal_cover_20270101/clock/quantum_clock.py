"""Time-homogeneous quantum clock on a degree-three history tree, and orientation countertest."""
from pathlib import Path
import itertools, json, math
from fractions import Fraction
from collections import defaultdict
import numpy as np
P=Path(__file__).resolve().parent

def coin(q):
    c,s=math.sqrt(q),math.sqrt(1-q)
    return np.array([[0.,1.,0.],[c,0.,-s],[s,0.,c]])

def parse(word,M=None):
    """Read completed trials; stage m starts at one; return first hit if M finished."""
    m,j,seen=1,0,False
    f=[]
    nh=0
    for n,b in enumerate(word,1):
        j+=1;seen=seen or b=='1'
        if j!=m:continue
        j=0
        if seen:
            f.append(nh); nh=0; m+=1
            if M is not None and len(f)==M:return tuple(f),n
        else:nh+=1
        seen=False
    return tuple(f),None

def gaussian(n,k,q):
    row=[Fraction(1)]
    for r in range(1,n+1):
        row=[Fraction(1)]+[row[j-1]+q**j*row[j] for j in range(1,r)]+[Fraction(1)]
    return row[k]

def tree_walk(depth,q):
    # Heap vertices 1...2^(depth+1)-1, vertex 0 is the root ingress stem.
    # Ports 0,1,2 mean parent, left child, right child. Stem uses port 1.
    n=1<<(depth+1); firstleaf=1<<depth
    internal=np.arange(1,firstleaf)
    leaf=np.arange(firstleaf,n)
    active=np.zeros((n,3),bool);active[internal,:]=True;active[leaf,0]=True;active[0,1]=True
    # The port exchange is a permutation on all physical ports.
    a=np.concatenate((internal,internal,np.array([0])))
    b=np.concatenate((2*internal,2*internal+1,np.array([1])))
    ap=np.concatenate((np.ones(len(internal),int),np.full(len(internal),2,int),np.array([1])))
    bp=np.zeros(len(b),int)
    C=coin(q)
    def flip(v):
        w=v.copy()
        w[a,ap]=v[b,bp];w[b,bp]=v[a,ap]
        return w
    def scatter(v,inv=False):
        w=v.copy();w[internal]=v[internal]@(C if inv else C.T)
        return w
    def U(v):return flip(scatter(v))
    def Ui(v):return scatter(flip(v),True)
    rng=np.random.default_rng(20270101)
    test=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3));test[~active]=0
    test/=np.linalg.norm(test)
    inverse=float(np.max(np.abs(Ui(U(test))-test)))
    unitarity=float(abs(np.linalg.norm(U(test))-1))
    x=np.zeros((n,3));x[1,0]=1
    c,s=math.sqrt(q),math.sqrt(1-q); amp=0.;leak=0.;norm=0.
    first=defaultdict(float); comparisons=0
    for t in range(1,depth+1):
        x=U(x); inds=np.arange(1<<t,1<<(t+1))
        expect=np.array([c**(t-k.bit_count())*s**k.bit_count() for k in range(1<<t)])
        amp=max(amp,float(np.max(np.abs(x[inds,0]-expect))))
        norm=max(norm,float(abs(np.linalg.norm(x)-1)))
        y=x.copy();y[inds,0]=0;leak=max(leak,float(np.linalg.norm(y)))
        for k,prob in enumerate(x[inds,0]**2):
            word=f'{k:0{t}b}'
            for M in range(1,5):
                f,endpoint=parse(word,M)
                if endpoint==t:
                    W=sum((m+1)*h for m,h in enumerate(f))
                    H=sum(f)
                    assert t==M*(M+1)//2+W
                    first[M,H,W]+=float(prob)
        comparisons+=len(inds)
    # compare complete first-hit outcomes within the horizon
    for M in range(1,5):
        if M*(M+1)//2>depth:continue
        Wmax=depth-M*(M+1)//2
        counts=defaultdict(int)
        for f in itertools.product(*[range(Wmax//m+1) for m in range(1,M+1)]):
            W=sum((m+1)*h for m,h in enumerate(f))
            if W<=Wmax:counts[sum(f),W]+=1
        prod=math.prod(1-q**m for m in range(1,M+1))
        for (H,W),nparts in counts.items():
            exp=prod*q**W*nparts; observed=first[M,H,W]
            assert abs(exp-observed)<2e-12,(M,H,W,exp,observed)
    assert max(inverse,unitarity,amp,leak,norm)<2e-12
    return dict(depth=depth,q=q,physical_ports=int(active.sum()),amplitude_comparisons=comparisons,
                inverse_residual=inverse,norm_residual=norm,leakage=leak,
                full_support_amplitude_residual=amp,random_unitarity_residual=unitarity,
                first_hit_cells=len(first))

def exact_histories(depth):
    counts=defaultdict(lambda:defaultdict(int))
    for t in range(1,depth+1):
        for n in range(1<<t):
            word=f'{n:0{t}b}'
            for M in range(1,5):
                f,endpoint=parse(word,M)
                if endpoint==t:
                    W=sum((m+1)*h for m,h in enumerate(f))
                    assert t==M*(M+1)//2+W
                    counts[M,sum(f),W][n.bit_count()]+=1
    checked=0
    for q in (Fraction(1,5),Fraction(1,3),Fraction(1,2),Fraction(2,3),Fraction(4,5)):
        for M in range(1,5):
            Wmax=depth-M*(M+1)//2
            if Wmax<0:continue
            prod=math.prod(1-q**m for m in range(1,M+1))
            coeff=defaultdict(int)
            for f in itertools.product(*[range(Wmax//m+1) for m in range(1,M+1)]):
                W=sum((m+1)*h for m,h in enumerate(f))
                if W<=Wmax:coeff[sum(f),W]+=1
            for (H,W),nparts in coeff.items():
                t=M*(M+1)//2+W
                observed=sum(n*q**(t-nones)*(1-q)**nones for nones,n in counts[M,H,W].items())
                assert observed==prod*q**W*nparts
                checked+=1
    return dict(depth=depth,first_hit_cells=len(counts),rational_comparisons=checked)

Y=np.array([[0,-1j],[1j,0]])
def apply2(state,U,i,j):
    a=np.moveaxis(state,(i,j),(0,1))
    b=(U@a.reshape(4,-1)).reshape(a.shape)
    return np.moveaxis(b,(0,1),(i,j))
def ref_test():
    rng=np.random.default_rng(832)
    comparisons=0;err=0.;interference=0.;norm=0.
    for m in range(2,6):
        d=1<<m
        for q in (.17,.5,.81):
            c,s=math.sqrt(q),math.sqrt(1-q)
            U=c*np.eye(4)-1j*s*np.kron(Y,Y)
            for k in range(5):
                ref=rng.normal(size=d)+1j*rng.normal(size=d);ref/=np.linalg.norm(ref)
                st=np.zeros((d,d),complex);st[:,0]=ref;st=st.reshape((2,)*(2*m))
                for j in range(m):st=apply2(st,U,j,m+j)
                mat=st.reshape(d,d)
                norm=max(norm,float(abs(np.linalg.norm(st)-1)))
                for bits in range(d):
                    p=float(np.linalg.norm(mat[:,bits])**2)
                    exp=q**(m-bits.bit_count())*(1-q)**bits.bit_count()
                    err=max(err,abs(p-exp));comparisons+=1
                # project tags 0,1 to (01 +/- 10)/sqrt2, all others to zero.
                b0=1<<(m-1);b1=1<<(m-2)
                O=np.kron(np.kron(Y,Y),np.eye(1<<(m-2)))
                rho=float(np.vdot(ref,O@ref).real)
                for sign in (-1,1):
                    p=float(np.linalg.norm((mat[:,b0]+sign*mat[:,b1])/math.sqrt(2))**2)
                    expected=q**(m-1)*(1-q)*(1+sign*rho)
                    interference=max(interference,abs(p-expected))
    # Pure +/- and entangled references explicitly, no scalar distinction.
    controls=[]
    yp=np.array([1,1j])/math.sqrt(2);ym=np.conj(yp)
    for name,ref in [('aligned',np.kron(yp,yp)),('opposite',np.kron(yp,ym)),
                     ('bell_plus',np.array([1,0,0,1])/math.sqrt(2)),
                     ('bell_minus',np.array([1,0,0,-1])/math.sqrt(2))]:
        q=.5;c=s=math.sqrt(.5);U=c*np.eye(4)-1j*s*np.kron(Y,Y)
        st=np.zeros((4,4),complex);st[:,0]=ref;st=st.reshape((2,)*4)
        for j in range(2):st=apply2(st,U,j,j+2)
        mat=st.reshape(4,4)
        controls.append(dict(name=name,fail=float(np.linalg.norm(mat[:,0])**2),
                             plus=float(np.linalg.norm((mat[:,1]+mat[:,2])/math.sqrt(2))**2),
                             minus=float(np.linalg.norm((mat[:,1]-mat[:,2])/math.sqrt(2))**2),
                             yy=float(np.vdot(ref,np.kron(Y,Y)@ref).real)))
    assert max(err,interference,norm)<2e-13
    return dict(branch_comparisons=comparisons,branch_probability_residual=err,
                orientation_interference_residual=interference,norm_residual=norm,controls=controls)

def main():
    out=dict(walk=[tree_walk(12,q) for q in (.2,1/3,.5,.8)],histories=exact_histories(16),reference=ref_test())
    (P/'quantum_clock.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
