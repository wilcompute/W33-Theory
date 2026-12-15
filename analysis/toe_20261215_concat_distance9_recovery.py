"""Concatenate actual graph [[5,1,3]] qutrit block; verified-cat residual
lemma, weight<=2 frame and meet-in-middle ideal weight<=4 decoder."""
import numpy as np,itertools as it,json,random
from collections import Counter
from toe_20261215_double_round_recovery import input_data
def rank3(A):
 A=np.array(A,dtype=int).copy()%3;r=0
 for j in range(A.shape[1]):
    q=next((i for i in range(r,len(A)) if A[i,j]),None)
    if q is None:continue
    A[[r,q]]=A[[q,r]];A[r]=A[r]*int(A[r,j])%3
    for i in range(len(A)):
        if i!=r:A[i]=(A[i]-A[i,j]*A[r])%3
    r+=1
    if r==len(A):break
 return r
def sym(A,B):
 A=np.atleast_2d(A);B=np.atleast_2d(B);n=A.shape[1]//2
 return (A[:,:n]@B[:,n:].T-A[:,n:]@B[:,:n].T)%3
def wt(a):
 n=len(a)//2;return int(np.count_nonzero(a[:n]|a[n:]))
def code():
 A,C=input_data();G=A[:5,:5];h=C[:4,:5]
 S=np.c_[h,h@G%3];X=np.r_[np.eye(5,dtype=int)[0],G[:,0]];Z=np.r_[np.zeros(5,int),np.ones(5,int)]
 assert rank3(S)==4 and not np.any(sym(S,S)) and not np.any(sym(S,[X,Z])) and sym(X,Z)[0,0]==1
 stab=np.array([np.array(a)@S%3 for a in it.product(range(3),repeat=4)])
 reps={}
 for a,b in it.product(range(3),repeat=2):
    R=(a*X+b*Z+stab)%3;w=[wt(z) for z in R];reps[a,b]=R[np.argmin(w)]
    assert min(w)==(0 if not(a or b) else 3)
 # Enumerate normalizer by logical cosets + stabilizers, exact distance3.
 def enc(P):
    n=len(P)//2;R=np.array([reps[int(a),int(b)] for a,b in zip(P[:n],P[n:])]);return np.r_[R[:,:5].ravel(),R[:,5:].ravel()]
 # Single 25-qutrit concatenated block: 20 inner checks +4 encoded outer.
 inner=[]
 for b in range(5):
    for s in S:
        t=np.zeros((2,25),int);t[:,5*b:5*b+5]=s.reshape(2,5);inner.append(t.ravel())
 Q=np.array(inner+[enc(s) for s in S]);L=np.array([enc(X),enc(Z)])
 assert rank3(Q)==24 and not np.any(sym(Q,Q)) and not np.any(sym(Q,L)) and sym(L,L)[0,1]==1
 # Nontrivial concatenated logical minimum >=3 outer nontrivial inner blocks,
 # each >=3; an encoded min-weight logical achieves exactly9.
 assert min(wt(a) for a in L)==9
 # Full 100 carrier resource check weights: 80 inner +16 encoded outer +2 logical verification.
 outer=np.c_[C,C@A%3];full_weights=[wt(enc(a)) for a in outer]
 return S,reps,Q,L,full_weights
def decoder(Q,L):
 n=Q.shape[1]//2;P=[];labels=[]
 for i in range(n):
    for x,z in it.product(range(3),repeat=2):
        if not(x or z):continue
        e=np.zeros(2*n,dtype=np.int8);e[i]=x;e[n+i]=z;P.append(e);labels.append(i)
 P=np.array(P);sy=sym(Q,P).T.astype(np.int8);lg=sym(L,P).T.astype(np.int8)
 table={bytes(24):(np.zeros(2*n,dtype=np.int8),bytes(2))}
 def insert(s,e,l):
    k=s.tobytes();v=l.tobytes()
    if k in table:assert table[k][1]==v
    else:table[k]=(e,v)
 for s,e,l in zip(sy,P,lg):insert(s,e,l)
 for i in range(len(P)):
    for j in range(i+1,len(P)):
        if labels[i]==labels[j]:continue
        insert((sy[i]+sy[j])%3,(P[i]+P[j])%3,(lg[i]+lg[j])%3)
 keys=np.array([list(k) for k in table],dtype=np.int8);rng=random.Random(231)
 # Actual meet-in-middle bounded distance4 decoder, test random and nested errors.
 for m in [1,2,3,4]:
    for t in range(30):
        ids=rng.sample(range(n),m);e=sum(P[8*i+rng.randrange(8)] for i in ids)%3;s=sym(Q,e)[:,0]
        if s.astype(np.int8).tobytes() in table:z=table[s.astype(np.int8).tobytes()][0]
        else:
            z=None
            for j,k in enumerate(keys):
                r=((s-k)%3).astype(np.int8).tobytes()
                if r in table:
                    z=(table[k.tobytes()][0]+table[r][0])%3;break
            assert z is not None
        assert not np.any(sym(Q,e-z)) and not np.any(sym(L,e-z))
 return {'enumerated_le2_errors':1+25*8+300*64,'distinct_syndromes':len(table),'weight_le4_random_checks':120,'same_syndrome_collisions_only_stabilizer':True}
def cat_lemma(w):
 # By local Clifford equivalence any nonidentity local tensor factor maps to X.
 # A verified cat control X fault uniform over support equals measured stabilizer.
 n=w;cat=list(range(n,2*n));ver=list(range(2*n,3*n-1));N=3*n-1
 ops=[('prep',(j,),0) for j in cat+ver]+[('F',(cat[0],),0)]
 ops += [('SUM',(cat[0],j),1) for j in cat[1:]]
 for j,v in zip(cat[1:],ver):ops += [('SUM',(cat[0],v),1),('SUM',(j,v),2)]
 ops += [('SUM',(j,i),1) for i,j in enumerate(cat)]
 ops += [('measureX',(j,),0) for j in cat]+[('measureZ',(j,),0) for j in ver]
 count=Counter()
 for l,(typ,us,p) in enumerate(ops):
    fs=([(0,1),(0,2)] if typ=='measureX' else [(1,0),(2,0)]) if typ.startswith('measure') else [q for q in it.product(range(3),repeat=2*len(us)) if any(q)]
    for f in fs:
        x=np.zeros(N,int);z=np.zeros(N,int)
        for j,a in enumerate(us):x[a],z[a]=f[2*j:2*j+2]
        for typ2,bs,b in ops[l+1:]:
            a=bs[0]
            if typ2=='F':x[a],z[a]=-z[a]%3,x[a]
            elif typ2=='SUM':
                c=bs[1];x[c]=(x[c]+b*x[a])%3;z[a]=(z[a]-b*z[c])%3
        if np.any(x[ver]):count['reject']+=1;continue
        wmin=min(np.count_nonzero(((x[:n]-q)%3)|z[:n]) for q in range(3))
        assert wmin<=1
        count['accepted_weight'+str(wmin)]+=1
 return {'check_weight':w,'cases':dict(count)}
def main():
 S,reps,Q,L,weights=code();D=decoder(Q,L)
 results={'code':'[[100,4,9]] (four concatenated [[25,1,9]] blocks)','local_inner_checks':80,'outer_local_checks':16,'extra_resource_checks':2,'encoded_outer_weights':weights,'total_recovery_stabilizer_weight':80*4+sum(weights[:16]),'total_with_resource_verification_weight':80*4+sum(weights),'recovery_peak_cat_ancillas':2*max(weights[:16])-1,'resource_peak_cat_ancillas':2*max(weights)-1,'inner_logical_min_weight_all_8':{str(k):wt(v) for k,v in reps.items() if any(k)},'decoder':D,'cat_lemma':[cat_lemma(w) for w in sorted({4,*weights})],'two_distinct_check_fault_bound':'Each cat-accepted fault gives <=1 data Pauli modulo stabilizer; two faults <=2; accept frame only if some <=2 physical Pauli matches agreed history, so residual <=4, corrected by distance9. Applies regardless of history correctness. Not same-check double faults, hardware or emitter encoding.'}
 return results
if __name__=='__main__':print(json.dumps(main(),indent=2))
