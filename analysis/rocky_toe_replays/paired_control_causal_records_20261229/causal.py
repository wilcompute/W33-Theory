"""Exact causal Choi restrictions on the full symplectic Clifford control."""
import itertools as it,collections,json,pathlib
from control import H,gens,T,T2,mm,close,I,canon,act,pair
P=pathlib.Path(__file__).parent
pts=set(canon(v) for v in it.product(range(3),repeat=4) if any(v))
lines=set()
for a,b in it.combinations(pts,2):
 if pair(a,b)==0:
  lines.add(frozenset(canon(v) for v in (tuple((i*x+j*y)%3 for x,y in zip(a,b)) for i,j in it.product(range(3),repeat=2)) if any(v)))
assert len(lines)==40
Fin=frozenset(v for v in pts if v[1]==v[2]==0)
Fout=frozenset(v for v in pts if v[0]==v[3]==0)
assert len(Fin)==len(Fout)==4
allowedL={L for L in lines if not L&Fin}
assert len(allowedL)==24
def stats(A):
 # 1, 3 states per allowed rank-1 direction, 9 states per allowed rank-2 plane.
 f=frozenset(canon(act(A,v)) for v in Fin)
 fout=frozenset(canon(act(A,v)) for v in Fout)
 pre=set(canon(act(A,v)) for v in pts-Fin)
 n1=len(pre-Fin)
 n2=sum(not {canon(act(A,v)) for v in L}&Fin for L in allowedL)
 return 1+3*n1+9*n2,n2, f==Fin, {f,fout}=={Fin,Fout}
# all 90 nondegenerate symplectic planes can be forbidden preimages. Count by plane
# rather than 51840 full matrices; Sp4 transitive, each plane multiplicity576.
nondeg=set()
for a,b in it.combinations(pts,2):
 if pair(a,b)!=0:
  s=frozenset(canon(v) for v in (tuple((i*x+j*y)%3 for x,y in zip(a,b)) for i,j in it.product(range(3),repeat=2)) if any(v))
  nondeg.add(s)
assert len(nondeg)==90
hist=collections.Counter()
for f in nondeg:
 n1=40-len(Fin|f)
 n2=sum(not L&f for L in allowedL)
 hist[(1+3*n1+9*n2,n2)]+=576
assert sum(hist.values())==51840
assert hist[(325,24)]==576
hstats=collections.Counter((s[0],s[1]) for s in map(stats,H))
# The joint cosine is local wrt input-output, thus preserves TP itself.
assert stats(mm(T,T2))[2]
out={'TP_stabilizer_channels':325,'symplectic_group':51840,'TP_preserving_all':576,'unital_TP_preserving_all':1152,'TP_projective_Clifford_count':576*81,'unitary_Choi_preserved_and_channel_count_hist':[{'surviving_channels':k[0],'surviving_unitary_contexts':k[1],'symplectic_maps':n} for k,n in sorted(hist.items())],'cubic_return_hist':[{ 'surviving_channels':k[0],'surviving_unitary_contexts':k[1],'maps':n} for k,n in sorted(hstats.items())],'cubic_causal':sum(stats(A)[2] for A in H)}
(P/'causal.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
