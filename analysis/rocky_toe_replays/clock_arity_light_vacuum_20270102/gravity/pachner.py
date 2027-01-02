"""Exact integral curl-Poisson Pachner transports on periodic tetrahedral three-complexes."""
from itertools import combinations,permutations,product
from pathlib import Path
from scipy.sparse import csr_matrix,coo_matrix,eye,bmat,block_diag
import numpy as np,json

def faces(tets,k):return sorted(set(x for t in tets for x in combinations(t,k)))
def incidence(low,high):
    ix={x:i for i,x in enumerate(low)};r=[];c=[];v=[]
    for i,x in enumerate(high):
        for j in range(len(x)):
            r.append(i);c.append(ix[x[:j]+x[j+1:]]);v.append((-1)**j)
    return coo_matrix((v,(r,c)),shape=(len(high),len(low)),dtype=np.int64).tocsr()
def eq(A,B):return (A-B).nnz==0
def freud(L):
    sites=list(product(range(L),repeat=3));idx={x:i for i,x in enumerate(sites)};tet=[]
    for x in sites:
        for p in permutations(range(3)):
            a=list(x);vs=[idx[tuple(a)]]
            for j in p:
                a[j]=(a[j]+1)%L;vs.append(idx[tuple(a)])
            tet.append(tuple(sorted(vs)))
    assert len(set(tet))==6*L**3
    return sorted(tet)

def relabel(tets,ordered):
    names={x:i for i,x in enumerate(ordered)}
    for x in sorted(set(sum((list(t) for t in tets),[]))-set(ordered)):names[x]=len(names)
    return sorted(tuple(sorted(names[x] for x in t)) for t in tets)

def move(tets,kind,vertices):
    if kind==23:
        tets=relabel(tets,vertices);oldremove=[(0,1,2,3),(0,1,2,4)];newadd=[(0,1,3,4),(0,2,3,4),(1,2,3,4)]
    else:
        tets=relabel(tets,vertices);oldremove=[(0,1,2,3)];newvert=max(max(t) for t in tets)+1
        newadd=[tuple(sorted(t+(newvert,))) for t in combinations((0,1,2,3),3)]
    newt=sorted((set(tets)-set(oldremove))|set(newadd));assert len(newt)==len(tets)+(1 if kind==23 else 3)
    e=faces(tets,2);f=faces(tets,3);v=faces(tets,1);vp=faces(newt,1)
    if kind==23:
        ff=(0,1,2);f=[x for x in f if x!=ff]+[ff]
        ep=e+[(3,4)];fp=f[:-1]+[(i,3,4) for i in range(3)]
    else:
        ep=e+[(i,newvert) for i in range(4)];fp=f+[(i,j,newvert) for i,j in combinations(range(4),2)]
    assert set(ep)==set(faces(newt,2)) and set(fp)==set(faces(newt,3))
    E,F=len(e),len(f);Ek,Fk=len(ep),len(fp)
    D=incidence(e,f);d0=incidence(v,e);d2=incidence(f,tets)
    Dp=incidence(ep,fp);d0p=incidence(vp,ep);d2p=incidence(fp,newt)
    assert (Dp@d0p).nnz==(d2p@Dp).nnz==0
    # Row operations R identify old faces, active anc magnetic rows and pure magnetic Casimirs.
    R=eye(Fk,dtype=np.int64,format='lil'); Ri=None
    if kind==23:
        fidx={x:i for i,x in enumerate(fp)}
        # rows F-1,F,F+1 become old base, g0, zero
        for h in range(F-1,Fk):R.rows[h]=[];R.data[h]=[]
        def put(h,items):
            for x,a in items:R[h,fidx[x]]=a
        put(F-1,[((1,2,3),1),((0,2,3),-1),((0,1,4),1),((1,3,4),1),((0,3,4),-1)])
        put(F,[((0,3,4),1)])
        put(F+1,[((2,3,4),1),((0,3,4),-1),((0,2,3),-1),((0,2,4),1)])
        # inverse: g0=active; g1=oldbase−boundary combo+g0; g2=zero+g0+023−024.
        fi={x:i for i,x in enumerate(f)}
        Ri=eye(Fk,dtype=np.int64,format='lil')
        for h in range(F-1,Fk):Ri.rows[h]=[];Ri.data[h]=[]
        Ri[F-1,F]=1;Ri[F,F-1]=1;Ri[F,F]=1
        for x,a in [((1,2,3),-1),((0,2,3),1),((0,1,4),-1)]:Ri[F,fi[x]]=a
        Ri[F+1,F+1]=1;Ri[F+1,F]=1;Ri[F+1,fi[(0,2,3)]]=1;Ri[F+1,fi[(0,2,4)]]=-1
        C=eye(Ek,dtype=np.int64,format='lil');Ci=C.copy()
        base=Dp[F-1,:E].toarray().ravel()
        for k in np.flatnonzero(base):C[E,k]=-base[k];Ci[E,k]=base[k]
        Da=bmat([[D,None],[None,eye(1,dtype=np.int64)],[csr_matrix((1,E),dtype=np.int64),csr_matrix((1,1),dtype=np.int64)]],format='csr')
        auxE=1;auxB=2
    else:
        fi={x:i for i,x in enumerate(fp)}
        remain=[(i,j,newvert) for i,j in combinations(range(1,4),2)]
        for n,x in enumerate(remain):
            rr=F+3+n;i,j,_=x # already same row order
            R[rr,fi[(0,j,newvert)]]=-1;R[rr,fi[(0,i,newvert)]]=1;R[rr,fi[(0,i,j)]]=-1
        Ri=2*eye(Fk,dtype=np.int64,format='lil')-R
        # radial edges old E+0 (gradient), then E+1..3 active; move gradient to last coordinate.
        C=eye(Ek,dtype=np.int64,format='lil');Ci=C.copy()
        # new e_04=z4; e_i4=z_i+z4−e_0i, i=1..3
        for j in range(4):C.rows[E+j]=[];C.data[E+j]=[];Ci.rows[E+j]=[];Ci.data[E+j]=[]
        ei={x:i for i,x in enumerate(ep)}
        C[E,E+3]=1;Ci[E+3,E]=1
        for i in range(1,4):
            C[E+i,E+i-1]=1;C[E+i,E+3]=1;C[E+i,ei[(0,i)]]=-1
            Ci[E+i-1,E+i]=1;Ci[E+i-1,E]=-1;Ci[E+i-1,ei[(0,i)]]=1
        Da=bmat([[D,csr_matrix((F,3),dtype=np.int64),csr_matrix((F,1),dtype=np.int64)],
             [csr_matrix((3,E),dtype=np.int64),eye(3,dtype=np.int64),csr_matrix((3,1),dtype=np.int64)],
             [csr_matrix((3,E),dtype=np.int64),csr_matrix((3,3),dtype=np.int64),csr_matrix((3,1),dtype=np.int64)]],format='csr')
        auxE=4;auxB=6
    R=R.tocsr();Ri=Ri.tocsr();C=C.tocsr();Ci=Ci.tocsr()
    assert eq(R@Ri,eye(Fk,dtype=np.int64,format='csr'));assert eq(C@Ci,eye(Ek,dtype=np.int64,format='csr'))
    assert eq(R@Dp@C,Da)
    T=bmat([[Ci.T,None],[None,Ri]],format='csr');Ti=bmat([[C.T,None],[None,R]],format='csr')
    J=bmat([[None,Da.T],[-Da,None]],format='csr');Jp=bmat([[None,Dp.T],[-Dp,None]],format='csr')
    Wp=Ti.T@Ti
    assert eq(T@J@T.T,Jp) and eq(Jp@Wp@T,T@J)
    # arbitrary old constrained fields plus active auxiliary fields, zero Casimir.
    rng=np.random.default_rng(673);a=1 if kind==23 else 3
    Ev=D.T@rng.integers(-3,4,F);Bv=D@rng.integers(-3,4,E)
    z=np.concatenate([Ev,rng.integers(-3,4,a),np.zeros(auxE-a,dtype=np.int64),Bv,rng.integers(-3,4,a),np.zeros(auxB-a,dtype=np.int64)])
    zp=T@z
    assert not np.any(d0p.T@zp[:Ek]) and not np.any(d2p@zp[Ek:])
    assert zp@Wp@zp==z@z
    # Inverse constraints on every new exact field: the appended Casimirs vanish.
    E2=Dp.T@rng.integers(-3,4,Fk);B2=Dp@rng.integers(-3,4,Ek);zz=Ti@np.concatenate([E2,B2])
    assert not np.any(d0.T@zz[:E]) and not np.any(d2@zz[Ek:Ek+F])
    assert not np.any(zz[E+a:Ek]) and not np.any(zz[Ek+F+a:])
    return {'kind':kind,'rank_increment':a,'electric_casimir_increment':auxE-a,'magnetic_casimir_increment':auxB-a,
     'metric_nonidentity_entries':(Wp-eye(len(z),dtype=np.int64,format='csr')).nnz,
     'naive_energy2_defect':int(zp@zp-z@z),'field_dimension_increment':auxE+auxB},T,Ti,J,Jp,Wp,z
def controls(L):
    t=freud(L);edges=set(faces(t,2));faceadj={}
    for u in t:
        for f in combinations(u,3):faceadj.setdefault(f,[]).append(u)
    assert all(len(q)==2 for q in faceadj.values())
    valid=[]
    for f,(a,b) in faceadj.items():
        x=next(v for v in a if v not in f);y=next(v for v in b if v not in f)
        if tuple(sorted((x,y))) not in edges:valid.append(f+(x,y))
    rng=np.random.default_rng(8)
    res=[]
    for k,items in [(23,valid),(14,t)]:
        for i in rng.choice(len(items),min(24,len(items)),replace=False):res.append(move(t,k,items[i])[0])
    return {'L':L,'vertices':L**3,'tetrahedra':len(t),'admissible_combinatorial_23_moves':len(valid),'tests':len(res),
            'move_types':{str(k):{'tests':sum(x['kind']==k for x in res),'rank_increment':next(x['rank_increment'] for x in res if x['kind']==k),
              'electric_casimir_increment':next(x['electric_casimir_increment'] for x in res if x['kind']==k),
              'magnetic_casimir_increment':next(x['magnetic_casimir_increment'] for x in res if x['kind']==k),
              'max_metric_nonidentity_entries':max(x['metric_nonidentity_entries'] for x in res if x['kind']==k),
              'max_naive_energy2_defect':max(abs(x['naive_energy2_defect']) for x in res if x['kind']==k)} for k in [23,14]}}
def main():
    out={'meshes':[controls(L) for L in [3,4]]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
