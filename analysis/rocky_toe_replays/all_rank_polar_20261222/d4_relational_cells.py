"""Unpinned exceptional cell/frame flag register and exact incidence spectral certificate."""
from pathlib import Path
import itertools,collections,json
import numpy as np
from scipy.sparse import coo_matrix,eye
from scipy.linalg import eigh
ns={'__file__':__file__};exec(Path(__file__).with_name('d4_symmetry_phase.py').read_text().split('C=sum')[0],ns)
F,adj,orth,lookup=[ns[k] for k in ['F','adj','orth','lookup']]
def orth_to(mask):
    b=(1<<120)-1
    while mask:
        l=mask&-mask;mask^=l;b&=orth[l.bit_length()-1]
    return b
blocks={}
for i,N in enumerate(adj):
    for j in N:
        if i>=j:continue
        C=orth_to(F[i]&F[j]);D=orth_to(C);assert C.bit_count()==D.bit_count()==12
        blocks.setdefault(tuple(sorted((C,D))),set()).update((i,j))
cells=list(blocks.values());assert len(cells)==1575 and all(len(c)==9 for c in cells)
inc=[[] for f in F]
for j,c in enumerate(cells):
    for i in c:inc[i].append(j)
assert all(len(x)==7 for x in inc)
inter=collections.Counter()
for i in range(len(cells)):
    cnt=collections.Counter(j for u in cells[i] for j in inc[u] if j>i)
    inter.update(cnt.values())
inter[0]=len(cells)*(len(cells)-1)//2-sum(inter.values())
assert inter=={0:1197000,1:42525}
# compute exact row distribution of BB^T, relative to A adjacency/overlap
pairs=collections.Counter()
for i in range(len(F)):
    cnt=collections.Counter(k for j in inc[i] for k in cells[j])
    for k,v in cnt.items():
        pairs[(i==k,(F[i]&F[k]).bit_count(),k in adj[i],v)]+=1
assert pairs=={(True,8,False,7):2025,(False,4,True,1):56700,(False,0,False,1):56700}
row=[i for i,n in enumerate(adj) for j in n];col=[j for i,n in enumerate(adj) for j in n]
A=coo_matrix((np.ones(len(row),dtype=np.int64),(row,col)),shape=(2025,2025)).tocsr()
row=[i for i,n in enumerate(inc) for j in n];col=[j for i,n in enumerate(inc) for j in n]
B=coo_matrix((np.ones(len(row),dtype=np.int64),(row,col)),shape=(2025,1575)).tocsr()
S=B@B.T
assert np.all(np.asarray(S.sum(axis=1)).ravel()==63)
comm=A@S-S@A;comm.eliminate_zeros()
assert comm.nnz==0
# Exact polynomial identity and integer trace multiplicities.
I=eye(len(F),dtype=np.int64,format='csr')
poly=S.copy()
for ev in (8,18,36,63):
    poly=poly@(S-ev*I);poly.eliminate_zeros()
assert poly.nnz==0
hist={0:750,8:972,18:252,36:50,63:1}
T=I
moments=[]
for k in range(5):
    tr=int(T.diagonal().sum());assert tr==sum(m*e**k for e,m in hist.items());moments.append(tr)
    if k<4:T=T@S
# The two averaging projectors on flags intersect in common uniform vector only.
rank=sum(m for e,m in hist.items() if e)
assert rank==1275
L,R=len(F),len(cells);N=len(row)
one_only=L+R-2*rank;dark=N-L-R+1
assert one_only==1050 and dark==10576
assert 1+2*(rank-1)+one_only+dark==N
print(json.dumps({'cell_count':R,'flag_count':N,'frame_valency':7,'cell_valency':9,'cell_intersection_histogram':dict(inter),'pair_incidence_histogram':{str(k):v for k,v in pairs.items()},'commutator_nnz':comm.nnz,'BBt_annihilator_roots':list(hist),'BBt_spectrum_exact':hist,'trace_moments':moments,'flag_two_projector_spectrum':{'2':1,'1±sqrt(4/7)':50,'1±sqrt(2/7)':252,'1±sqrt(8/63)':972,'1':one_only,'0':dark},'ground_gap_shifted_negative_projector_sum':1-np.sqrt(4/7),'unitary_nonrevival_cos_double_angle':'1/7'},indent=2))
