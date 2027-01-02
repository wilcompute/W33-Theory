"""Exact residual monad frame directions in the parallel 33-dimensional
neutral identity-preserving change space. Run with --upstream pointing to
the directory of toe_pass13203_*.py (repo analysis directory)."""
import sys,json,argparse
from pathlib import Path
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--upstream',default='analysis');args=p.parse_args()
sys.path.insert(0,str(Path(args.upstream).resolve()))
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
import toe_pass13203_down as D
import toe_pass13203_bicubic as G
import toe_pass13203_members as E
P=32003;D.P=E.P=P;G.prime(P)
def run(s,seed):
 q,b,v=D.build(s,2,seed);B=[D.comp(x)for x in v.bars(0)]
 var=[(('f',j),m)for j in range(6)for m in D.MO[2]if D.wt(m)==(v.sh-D.W[j])%3]+[(('f',6),m)for m in D.MO[1]if D.wt(m)==0]+[(('g',6),m)for m in D.MO[2]if D.wt(m)==v.sh];idx={x:i for i,x in enumerate(var)}
 eq={m:i for i,m in enumerate(m for m in D.MO[3]if D.wt(m)==v.sh)};R=np.zeros((len(var),len(eq)),np.int64)
 for a,((k,j),m)in enumerate(var):
  for n,x in(v.g[j]if k=='f'else v.f[6]).items():R[a,eq[F.add(m,n)]]=x
 N=F.null(R.T,len(var));ix,A,pv,fr=v.five(0)
 if len(fr)!=1:return dict(support=s,seed=seed,skip='up Higgs dimension %s'%len(fr))
 phi=np.zeros(len(ix),np.int64);phi[fr[0]]=1
 for row,j in zip(A,pv):phi[j]=-row[fr[0]]%P
 T=np.zeros((len(B),len(var)),np.int64)
 for i,u in enumerate(B):
  for a,((k,j),m)in enumerate(var):
   if k=='f':
    for n,c in u[j].items():T[i,a]=(T[i,a]+c*phi[ix['cc',F.add(m,n)]])%P
 def vec(parts):
  z=np.zeros(len(var),np.int64)
  for k,j,d in parts:
   for m,a in d.items():z[idx[(k,j),m]]=(z[idx[(k,j),m]]+a)%P
  return z
 gauge=[]
 for j in range(6):
  for m in D.MO[1]:
   if D.wt(m)==(v.sh-D.W[j])%3:
    gauge.append(vec([('f',j,{F.add(m,n):-a for n,a in v.f[6].items()}),('g',6,{F.add(m,n):a for n,a in v.g[j].items()})]))
 gauge.append(vec([('f',j,v.f[j])for j in range(6)]+[('g',6,v.g[6])]))
 gauge.append(vec([('f',6,v.f[6]),('g',6,{m:-a for m,a in v.g[6].items()})]))
 gauge=np.array(gauge);assert not (gauge@R%P).any();assert not (T@gauge.T%P).any()
 rank=F.rank(gauge);Y=T@N.T%P; report,_=D.report(s,seed,built=(q,b,v));QD=np.array(report['QdL'],np.int64).reshape(-1,len(B)); Wl=F.null(QD,len(B)); h=next((row for row in np.eye(len(B),dtype=np.int64) if (QD@row%P).any()),None); HR=None; lr=None; keep=None
 if h is not None:
  HR=h@Y%P;K=F.null(HR[None],len(N));lr=F.rank(Wl@Y@K.T%P);keep=len(K)-rank
 return dict(support=s,seed=seed,prime=P,neutral_identity_changes=len(N),explicit_frame_tangent_rank=rank,upper_bound_quotiented_changes=len(N)-rank,parallel_coupling_rank=F.rank(Y),null_frame_residual=0,neutral_identity_change_kernel_dimension=len(N)-F.rank(Y),down_higgs_separation_rank=F.rank(QD),massless_Higgs_preserving_quotient_upper=keep,lepton_neutrino_rank_with_light_Higgs=lr)
print(json.dumps([run(s,sd)for s,sd in [(16960,1),(16960,2),(16967,1),(16999,1),(53570,1),(10248,1)]],indent=2))
