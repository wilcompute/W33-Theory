import numpy as np,json
from itertools import product,permutations,combinations
from fractions import Fraction
I=np.eye(3);w=np.exp(2j*np.pi/3);phi=I.ravel()/np.sqrt(3);P=np.outer(phi,phi.conj())
def swap(d):return np.eye(d*d).reshape(d,d,d*d).transpose(1,0,2).reshape(d*d,d*d)
def U(d,s):
    S=swap(d);return (np.eye(d*d)+S)/2+w**s*(np.eye(d*d)-S)/2
def apply(v,G,axes):
    sh=v.shape;rest=[i for i in range(len(sh)) if i not in axes];p=list(axes)+rest
    return (G@v.transpose(p).reshape(G.shape[1],-1)).reshape([sh[i] for i in p]).transpose(np.argsort(p))
def reduced(v,keep):
    rest=[i for i in range(v.ndim) if i not in keep];D=int(np.prod([v.shape[i] for i in keep]));a=v.transpose(list(keep)+rest).reshape(D,-1)
    return a@a.conj().T
def ctr(v,c,axes,gs):
    out=np.zeros_like(v);x=np.moveaxis(v,c,-1);y=np.moveaxis(out,c,-1);ax=[i-(i>c) for i in axes]
    for s in range(3):y[...,s]=apply(x[...,s],gs[s],ax)
    return out
eps=np.zeros((3,3,3),int)
for p in permutations(range(3)):eps[p]=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
epsn=eps/np.sqrt(6)
word=[(1,1),(0,2),(2,2),(1,1),(0,2)] # pairs B,C1 ; B,C2 ; C1,C2; chronological
assert sum(e for _,e in word)==8

# Exact Eisenstein coefficient replay on 5 qutrits before normalization.
# a+b*w, common denominator 2^n. Input Bell_RM times determinant_BC1C2 norm sqrt18.
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def mul(x,y):return(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
def norm(x):return x[0]*x[0]-x[0]*x[1]+x[1]*x[1]
coeffs={k:(int(eps[k[2:]]),0) for k in product(range(3),repeat=5) if k[0]==k[1] and eps[k[2:]]}
n=0
def exact_exchange(x,ax,s):
    root=[(1,0),(0,1),(-1,-1)][s%3];a=add((1,0),root);b=add((1,0),(-root[0],-root[1]))
    out={}
    for k,v in x.items():
        kk=list(k);kk[ax[0]],kk[ax[1]]=kk[ax[1]],kk[ax[0]];kk=tuple(kk)
        out[k]=add(out.get(k,(0,0)),mul(a,v));out[kk]=add(out.get(kk,(0,0)),mul(b,v))
    return out
coeffs=exact_exchange(coeffs,(1,2),2);n+=1 # algebraic inverse retrieval U², denominator counts letters
for p,s in word:
    coeffs=exact_exchange(coeffs,[(2,3),(2,4),(3,4)][p],s);n+=1
sums={}
for k,v in coeffs.items():
    if k[0]==k[2]:
        a=(k[1],k[3],k[4]);sums[a]=add(sums.get(a,(0,0)),v)
fr=Fraction(sum(map(norm,sums.values())),54*4**n)
fc=Fraction(3,4)*fr+Fraction(1,36)
# leakage after projecting output C-pair onto symmetry, initial squared norm 18
leak=0
for k in product(range(3),repeat=5):
    kk=k[:3]+(k[4],k[3]);leak+=norm(add(coeffs.get(k,(0,0)),coeffs.get(kk,(0,0))))
fl=Fraction(leak,72*4**n)
assert fr==Fraction(2107,2304) and fc==Fraction(6577,9216) and fl==Fraction(21,2048)

# finite-field mod 2 exact transvection arithmetic and sample reduced words.
# Standard rep basis e1-e2,e2-e3; F4 root packed 2-bit x.
T=np.array([[[-1,1],[0,1]],[[0,-1],[-1,0]],[[1,0],[1,-1]]],int)
N=(np.eye(2,dtype=int)+T)%2
def mm(A,B):return (A@B)%2
for i,j in product(range(3),repeat=2):
    assert (np.any(mm(N[i],N[j])))==(i!=j)
v=np.array([0,1],int);assert np.all(N[2]@v%2==0)
cnt=0
for length in range(1,10):
    for seq in product(range(3),repeat=length):
        if seq[0]==2 or any(i==j for i,j in zip(seq,seq[1:])):continue
        a=v
        for i in seq:a=N[i]@a%2
        assert np.any(a);cnt+=1
# actual standard rotation and target closeness
B=np.array([[1,-1,0],[1,1,-2]],float).T/np.array([np.sqrt(2),np.sqrt(6)])
S=[B.T@np.eye(3)[:,p]@B for p in ([0,2,1],[2,1,0],[1,0,2])]
G=[(np.eye(2)+s)/2+w*(np.eye(2)-s)/2 for s in S]
W=G[0]@G[1]/w
assert abs(np.trace(W)-1.25)<1e-12
a=np.array([1,0],complex)
for i,s in word:a=np.linalg.matrix_power(G[i],s)@a/w**s
err=np.linalg.norm(a-np.array([-w,0]))**2
assert abs(err-1/64)<1e-12

# Closed detector amplitudes, R,A,M,purifier,B,C1,C2,clock,D,record
def closed(pclock):
    dims=(3,4,3,3,3,3,3,3,4,3);v=np.zeros(dims,complex)
    for r,m,b,c,d,s in product(range(3),repeat=6):
        v[r,r+1,m,m,b,c,d,s,0,0]=eps[b,c,d]*np.sqrt(pclock[s])/np.sqrt(54)
    cap=[]
    for s in range(3):
        g=np.eye(12,dtype=complex);g[3:,3:]=U(3,s);cap.append(g)
    v=ctr(v,7,(1,2),cap);v=ctr(v,7,(1,8),[U(4,s) for s in range(3)])
    rec=np.zeros((12,12))
    for d,k in product(range(4),range(3)):rec[3*d+(k+(d>0))%3,3*d+k]=1
    v=apply(v,rec,(8,9));assert abs(np.sum(abs(v)**2)-1)<1e-12
    v[...,0]=0;pc=np.sum(abs(v)**2);assert abs(pc-(1-pclock[0])*.75)<1e-12
    assert np.sum(abs(v[:,1:])**2)<1e-12
    for _ in range(2):v=ctr(v,7,(2,4),[U(3,s) for s in range(3)])
    for i,s in word:
        ax=[(4,5),(4,6),(5,6)][i]
        # each reduced power e=2 means two identical primitive contacts
        for _ in range(s):v=ctr(v,7,ax,[U(3,k) for k in range(3)])
    RB=reduced(v,(0,4));pb=np.vdot(phi,RB@phi).real
    assert abs(pb/pc-float(fc))<1e-12
    return {'clock_populations':pclock,'dimension':int(np.prod(dims)),'click':float(pc),'Bell_conditional':float(pb/pc),'joint_Bell':float(pb),'D2_margin':float(pb-2*pc/3)}

# six-fundamental singlet clock: span all two-determinant partitions.
vecs=[]
for A in combinations(range(6),3):
    if 0 not in A:continue
    B=tuple(i for i in range(6) if i not in A)
    vecs.append(np.tensordot(epsn,epsn,axes=0).transpose(np.argsort(A+B)).ravel())
V=np.array(vecs).T
u,s,v=np.linalg.svd(V,full_matrices=False);C=u[:,:5];assert sum(s>1e-10)==5
# all six constituent-to-data possible cross-exchanges.
Y=np.kron(C,I).reshape(3,3,3,3,3,3,3,15)
X=C.reshape(3,3,3,3,3,3,5)
mix=[]
for i in range(6):
    Z=Y.swapaxes(i,6).reshape(-1,15)
    compression=Y.reshape(-1,15).conj().T@Z
    assert np.max(abs(compression-np.eye(15)/3))<1e-12
    a=(1+w)/2;b=(1-w)/2
    R=a*Y.reshape(-1,15)+b*Z
    projected=Y.reshape(-1,15).conj().T@R
    residual=R-Y.reshape(-1,15)@projected
    assert np.max(abs(residual.conj().T@residual-(2/3)*np.eye(15)))<1e-12
    mix.append(float(np.max(abs(compression-np.eye(15)/3))))
print(json.dumps({'chronological_pair_word':word,'primitive_contacts':8,'exact_retrieval_fidelity':str(fr),'exact_total_fidelity':str(fc),'exact_leakage_retrieval':str(fl),
 'standard_target_squared_error':float(err),'mod2_reduced_word_checks':cnt,'closed_cases':[closed(p) for p in ([0,.5,.5],[1/3]*3,[.6,.4,0],[.3,.1,.6])],
 'six_fundamental_singlet_dimension':5,'cross_exchange_leakage':2/3,'compression_residuals':mix},indent=2))
