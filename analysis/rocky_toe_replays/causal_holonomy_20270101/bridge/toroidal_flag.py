"""Simultaneous Hodge cut/face/harmonic Kato holonomy for actual flat Heawood map."""
import itertools as it,json
from pathlib import Path
import numpy as np
# import functions without executing rank_graph main
from rank_graph import MOD,rank,inv,heawood
def flat_faces(n,E):
    adj=[sorted(b if a==i else a for a,b in E if i in (a,b)) for i in range(n)]
    darts=[d for e in E for d in (e,e[::-1])]
    for mask in range(1<<n):
        S=set(darts);faces=[]
        while S:
            d=min(S);x=d;path=[]
            while x in S:
                S.remove(x);path.append(x);a,b=x;nb=adj[b];x=(b,nb[(nb.index(a)+(1 if not (mask>>b)&1 else -1))%3])
            assert x==d
            faces.append(path)
        if len(faces)==7 and all(len(f)==6 for f in faces):return mask,faces
    raise AssertionError
n,E=heawood();m=len(E);mask,faces=flat_faces(n,E)
B=np.array([[int(i==a)-int(i==b) for a,b in E] for i in range(n-1)],dtype=np.int64)
F=np.array([[int((a,b) in c)-int((b,a) in c) for a,b in E] for c in faces[:-1]],dtype=np.int64)
assert np.max(abs(B@F.T))==0 and rank(F)==6
def proj(C):return C.T@inv(C@C.T%MOD)%MOD@C%MOD
def case(z):
 p=proj(B*z);q=proj(F*np.array([pow(int(v),-1,MOD) for v in z],dtype=np.int64)%MOD);h=(np.eye(m,dtype=np.int64)-p-q)%MOD
 assert not np.any(p@q%MOD) and not np.any((h@h-h)%MOD)
 ps=[p,q,h];dx=[];dt=[]
 for e in range(m):
  D=np.diag([int(i==e) for i in range(m)])
  dp=(D@p+p@D-2*p@D@p)%MOD;dq=-(D@q+q@D-2*q@D@q)%MOD
  dx.append([dp,dq,(-dp-dq)%MOD])
  dt.append([(D@v-v@D)%MOD for v in ps]) # drop factor i
 real=[];mixed=[]
 for e in range(m):
  for f in range(m):
   if e<f:real.append(sum(v@((a@b-b@a)%MOD)%MOD@v%MOD for v,a,b in zip(ps,dx[e],dx[f])).ravel()%MOD)
   mixed.append(sum(v@((a@b-b@a)%MOD)%MOD@v%MOD for v,a,b in zip(ps,dx[e],dt[f])).ravel()%MOD)
 return dict(real_rank=rank(real),mixed_rank=rank(mixed))
rows={lab:case(z) for lab,z in [('equal',np.ones(m,dtype=np.int64)),('heterogeneous',np.arange(1,m+1,dtype=np.int64))]}
print(mask,rows,flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(mask=mask,edges=E,faces=faces,dimensions=[13,6,2],real_upper=94,mixed_upper=114,rows=rows),indent=2)+'\n')
# The same 21 physical modes form the dual K7 triangulation (Csaszar):
# each edge is incident to two distinct hexagon faces and every pair once.
inc=np.array([[int(e in c)-int(e[::-1] in c) for e in E] for c in faces],dtype=np.int64)
dual_edges=[]
for k in range(m):
    plus=np.flatnonzero(inc[:,k]==1);minus=np.flatnonzero(inc[:,k]==-1)
    assert len(plus)==len(minus)==1
    dual_edges.append(tuple(sorted((int(plus[0]),int(minus[0])))))
assert len(set(dual_edges))==21
# Exact full spectral and projector duality of primal/dual Hodge splitting.
z=np.arange(1,m+1,dtype=np.int64)
zi=np.array([pow(int(v),-1,MOD) for v in z],dtype=np.int64)
p=proj(B*z);q=proj(F*zi%MOD)
pd=proj(inc[:-1]*zi%MOD);qd=proj(B*z)
assert np.array_equal(q,pd) and np.array_equal(p,qd)
# Instantaneous geometric generator can connect disjoint edges even though
# the unflattened incidence parent has only adjacent edge hopping.
opposite=[(i,j,int(p[i,j])) for i,j in it.combinations(range(m),2) if not set(E[i])&set(E[j]) and p[i,j]]
out=Path(__file__).with_suffix('.json');data=json.loads(out.read_text());data.update(dual_complete=True,dual_edges=dual_edges,dual_projector_exact=True,disjoint_nonzero_projector_entries=len(opposite));out.write_text(json.dumps(data,indent=2)+'\n')
