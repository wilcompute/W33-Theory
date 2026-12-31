import numpy as np,json
from itertools import product
from collections import deque,defaultdict
from scipy.linalg import polar
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import expm_multiply
I=np.eye(4);J0=I[:,:3];e=I[:,3];L=4;bg=(1,0,1,0)
def ce(x):return (x+1)%3-1
def energy(E):return sum(ce(x)**2 for x in E)
def gauss(n,E):return all((E[i]-E[(i-1)%L]-(n[i]!=0)+bg[i])%3==0 for i in range(L))
# physical state occupation labels n, E, slack x, latch bits per oriented bond
# latch bit i=1 means particle already moved from i to i+1, still in source dark frame.
def steps(st):
    n,E,x,l=st;locked={j for i in range(L) if l[i] for j in (i,(i+1)%L)}
    # real local eligible forward raw and reverse recovery; locks only neighboring endpoints
    for i in range(L):
        j=(i+1)%L
        if l[i]:
            assert n[i]==0 and n[j]!=0
            ll=list(l);ll[i]=0
            yield (n,E,x,tuple(ll)),('recover',i,n[j])
            # reverse raw returns local charge and electric work
            ee=list(E);ee[i]=(ee[i]+1)%3;de=energy(ee)-energy(E);xx=list(x);xx[i]-=de
            if xx[i] in (0,1):
                nn=list(n);nn[i],nn[j]=nn[j],0
                yield (tuple(nn),tuple(ee),tuple(xx),tuple(ll)),('undoraw',i,n[j])
        elif i not in locked and j not in locked:
            if n[i]!=0 and n[j]==0:
                ee=list(E);ee[i]=(ee[i]-1)%3;de=energy(ee)-energy(E);xx=list(x);xx[i]-=de
                if xx[i] in (0,1):
                    nn=list(n);nn[j],nn[i]=nn[i],0;ll=list(l);ll[i]=1
                    yield (tuple(nn),tuple(ee),tuple(xx),tuple(ll)),('raw',i,n[i])
            elif n[i]==0 and n[j]!=0:
                ll=list(l);ll[i]=1;yield (n,E,x,tuple(ll)),('undorecover',i,n[j])
    # ring-adjacent work traffic plus physical work-port chord 0↔2,
    # needed to test simultaneous movement between two active banks.
    for i,j in [(0,1),(1,2),(2,3),(3,0),(0,2)]:
        if x[i]!=x[j]:
            xx=list(x);xx[i],xx[j]=xx[j],xx[i]
            yield (n,E,tuple(xx),l),('work',i,j)
start=((1,0,2,0),(2,2,2,2),(1,0,0,0),(0,0,0,0));M=energy(start[1])+sum(start[2])
states=[start];ids={start:0};pairs={};qq=deque([start])
while qq:
    a=qq.popleft();ia=ids[a]
    assert gauss(a[0],a[1]) and energy(a[1])+sum(a[2])==M
    for b,lab in steps(a):
        if b not in ids:ids[b]=len(states);states.append(b);qq.append(b)
        ib=ids[b];pairs[ia,ib]=lab
assert all((b,a) in pairs for a,b in pairs)
# derive actual concurrent active example (raw0,raw2, work between0 and2)
def choose(a,kind,i):
    return next(b for b,lab in steps(a) if lab[0]==kind and lab[1]==i)
a=choose(start,'raw',0);b=choose(a,'raw',2)
c=next(t for t,lab in steps(b) if lab==('work',0,2))
assert sum(c[3])==2 and c[2][0]==0 and c[2][2]==1
end=choose(choose(c,'recover',0),'recover',2)
other=choose(choose(c,'recover',2),'recover',0);assert end==other
# memory projectors determined by physical site, separate per carrier
rays=[e,(e+I[:,0])/np.sqrt(2),(e+1j*I[:,0])/np.sqrt(2),(e+I[:,1])/np.sqrt(2)]
def Q(i):return np.outer(rays[i],rays[i].conj())
def T(i,j):
    q,r=Q(i),Q(j);A,_=polar((I-r)@(I-q)+r@q);return A
def frames(st):
    n,E,x,l=st;out=[]
    for a in (1,2):
        j=n.index(a);i=(j-1)%L if l[(j-1)%L] else j
        _,v=np.linalg.eigh(Q(i));out.append(v[:,:3])
    return out
# Full configuration-based logical fibers (9 levels), each edge acts only on appropriate carrier.
fs=[frames(s) for s in states];D=9*len(states);K=lil_matrix((D,D),dtype=complex);work_both=0;raw=0;recover=0
for (ia,ib),lab in pairs.items():
    if ia>ib:continue
    sa,sb=states[ia],states[ib];kind,i,k=lab;ops=[I,I]
    if kind=='recover':ops[k-1]=T(i,(i+1)%L);recover+=1
    elif kind=='undorecover':ops[k-1]=T(i,(i+1)%L).conj().T;recover+=1
    elif kind in ('raw','undoraw'):raw+=1
    elif kind=='work' and sa[3][i] and sa[3][k]:work_both+=1
    A=np.kron(*(fs[ib][j].conj().T@ops[j]@fs[ia][j] for j in range(2)))
    assert np.max(abs(A.conj().T@A-np.eye(9)))<1e-12
    K[9*ib:9*ib+9,9*ia:9*ia+9]=A;K[9*ia:9*ia+9,9*ib:9*ib+9]=A.conj().T
# actual physical battery tuple and 4x4×4x4 memory isometry with simultaneous active branches.
def embed(st):
    n,E,x,l=st;F=fs[ids[st]];out={}
    for bits in product((0,1),repeat=2):
        q=[1+s for s in x];f=[];ok=True
        for a,bit in enumerate(bits,1):
            j=n.index(a);i=(j-1)%L
            if not l[i] and bit:ok=False;break
            if l[i] and bit:q[i]-=1
            f.append((Q(j) if bit else I-Q(j))@F[a-1])
        if ok:out[tuple(q)]=out.get(tuple(q),0)+np.kron(*f)
    assert np.max(abs(sum(A.conj().T@A for A in out.values())-np.eye(9)))<1e-12
    for q,A in out.items():
        assert all(0<=v<=2 for v in q)
        # exact physical electric + battery + bright energy branch
        H=np.kron(Q(n.index(1)),I)+np.kron(I,Q(n.index(2)))
        assert np.max(abs((H+(energy(E)+sum(q)-(M+L))*np.eye(16))@A))<1e-12
    return out
# Verify all two-active bank shifts by actual memory/battery embeddings, no active-branch readout.
tested=0
for (ia,ib),lab in pairs.items():
    if ia>ib or lab[0]!='work':continue
    a,b=states[ia],states[ib];i,j=lab[1:]
    if not(a[3][i] and a[3][j]):continue
    X=np.kron(*(fs[ib][k].conj().T@fs[ia][k] for k in range(2)))
    A=embed(a);B=embed(b);de=np.array(b[2])-a[2]
    assert set(tuple(np.array(q)+de) for q in A)==set(B)
    assert max(np.max(abs(v-B[tuple(np.array(q)+de)]@X)) for q,v in A.items())<1e-12
    tested+=1
# verify simultaneous raw/recover/transfer interleavings explicitly in physical maps
def transition(a,b):
    ia,ib=ids[a],ids[b];return K[9*ib:9*ib+9,9*ia:9*ia+9].toarray()
r0=choose(c,'recover',0);r2=choose(c,'recover',2)
assert np.max(abs(transition(r0,end)@transition(c,r0)-transition(r2,end)@transition(c,r2)))<1e-12
# actual autonomous dynamics on the entire reachable logical bundle
K=K.tocsr();z=np.zeros(D,complex);z[0]=1;dyn=[]
for t in (.3,1,2,3,5):
    y=expm_multiply(-1j*t*K,z);pr=np.sum(abs(y.reshape(-1,9))**2,axis=1)
    assert abs(pr.sum()-1)<1e-12
    double=sum(pr[j] for j,s in enumerate(states) if sum(s[3])==2)
    # explicitly compute physical work for all occupied states
    eb=ec=em=0.
    for j,a in enumerate(states):
        if pr[j]<1e-16:continue
        u=y[9*j:9*j+9];ec+=energy(a[1])*pr[j]
        H=np.kron(Q(a[0].index(1)),I)+np.kron(I,Q(a[0].index(2)))
        for q,V in embed(a).items():
            v=V@u;eb+=sum(q)*np.vdot(v,v).real;em+=np.vdot(v,H@v).real
    assert abs(ec+eb+em-(M+L))<1e-10
    dyn.append({'t':t,'double_attachment_probability':float(double),'electric':float(ec),'battery':float(eb),'bright':float(em)})
# Non-Abelian per-carrier two-loop transport on figure-eight (other charge parked)
v=I[:,0];u=(I[:,0]+I[:,1])/np.sqrt(2)
def loop(v):
    bs=[e,(e+v)/np.sqrt(2),(e+1j*v)/np.sqrt(2),e];W=I
    for a,b in zip(bs,bs[1:]):
        q=np.outer(a,a.conj());r=np.outer(b,b.conj());U,_=polar((I-r)@(I-q)+r@q);W=U@W
    return J0.conj().T@W@J0
# Each triangle must be traversed three times to return all Z3 electric links.
A=np.linalg.matrix_power(loop(v),3);B=np.linalg.matrix_power(loop(u),3)
assert np.linalg.norm(A@B-B@A)>1
# Actual Gauss-conserving winding route in two spatial triangles + spectator tail.
bonds=[(0,1),(1,2),(2,0),(0,3),(3,4),(4,0),(4,5)];nn0=[1,0,0,0,0,2];occ=nn0.copy();E=[0]*7;x=[1]*7
def div(occ,E):
    return tuple((sum(E[k] for k,(a,b) in enumerate(bonds) if a==i)-sum(E[k] for k,(a,b) in enumerate(bonds) if b==i)-(occ[i]!=0)+(nn0[i]!=0))%3 for i in range(6))
wtests=[]
for seq in ([0,1,2]*3,[3,4,5]*3,[3,4,5]*3,[0,1,2]*3):
    for k in seq:
        a,b=bonds[k];assert occ[a]==1 and occ[b]==0
        old=ce(E[k])**2;E[k]=(E[k]-1)%3;de=ce(E[k])**2-old;x[k]-=de;assert x[k] in (0,1)
        occ[a],occ[b]=0,1
        assert not any(div(occ,E)) and sum(ce(y)**2 for y in E)+sum(x)==7
    assert occ==nn0 and E==[0]*7 and x==[1]*7
    wtests.append({'hops':len(seq),'electric_flux_return':E.copy(),'slack_return':x.copy()})
# Shared single memory: equal geometric endpoint but different event ordering.
# A commuting local independent implementation would force projective equality.
def polar_edge(a,b):
    q=np.outer(a,a.conj());r=np.outer(b,b.conj());T,_=polar((I-r)@(I-q)+r@q);return T
b00=e;b10=(e+I[:,0])/np.sqrt(2);b01=(e+I[:,1])/np.sqrt(2);b11=(e+1j*I[:,0]+I[:,1])/np.sqrt(3)
W1=polar_edge(b10,b11)@polar_edge(b00,b10);W2=polar_edge(b01,b11)@polar_edge(b00,b01)
square=J0.conj().T@W1.conj().T@W2@J0
assert np.linalg.norm(square-np.trace(square)*np.eye(3)/3)>.1
print(json.dumps({'states':len(states),'undirected_edges':len(pairs)//2,'two_active_states':sum(sum(x[3])==2 for x in states),'logical_bundle_dimension':D,'raw_edges':raw,'recovery_edges':recover,'active_active_work_tests':tested,'concurrent_path':[start,c,end], 'dynamics':dyn,'three_winding_loop_commutator':float(np.linalg.norm(A@B-B@A)),'gauge_winding_tests':wtests,'shared_memory_square_eigenvalues':[[float(z.real),float(z.imag)] for z in np.linalg.eigvals(square)],'shared_memory_projective_order_obstruction':float(np.linalg.norm(square-np.trace(square)*np.eye(3)/3))},indent=2))
