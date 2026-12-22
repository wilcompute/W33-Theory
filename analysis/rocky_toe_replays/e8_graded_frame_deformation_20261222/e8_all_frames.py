"""All orthogonal root frames and their small-grade dynamical lifting patterns."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
import json
ns={}
exec(Path(__file__).with_name('e8_graded_contraction.py').read_text().split('B=modes(4);')[0],ns)
R,A,modes,bracket,grade=ns['R'],ns['A'],ns['modes'],ns['bracket'],lambda p:sum(p[0])+31*p[1]
lines=sorted(v for v in R if sum(v)>0)
def dot(a,b):return sum(a[i]*A[i][j]*b[j] for i in range(8) for j in range(8))
neighbors=[sum(1<<j for j,b in enumerate(lines) if i!=j and dot(a,b)==0) for i,a in enumerate(lines)]
F=[]
def dfs(cur,avail):
    if len(cur)==8:F.append(tuple(cur));return
    while avail.bit_count()>=8-len(cur):
        l=avail&-avail;i=l.bit_length()-1;avail^=l
        dfs(cur+[i],avail&neighbors[i])
dfs([],(1<<120)-1);assert len(F)==2025
G=modes(3);G1=[a for a in G if grade(a)==1];G2=[a for a in G if grade(a)==2];G3=[a for a in G if grade(a)==3]
assert [len(G1),len(G2),len(G3)]==[8]*3
def rootpart(p):v=p[0];return v if sum(v)>0 else tuple(-x for x in v)
ix={a:i for i,a in enumerate(lines)}
pairs=[(ix[rootpart(a)],ix[rootpart(b)],ix[rootpart(c)]) for a,b in combinations(G1,2) for c,k in [bracket(a,b)] if k]
assert len(pairs)==7
P3=[(ix[rootpart(a)],ix[rootpart(b)],G3.index(c)) for a in G1 for b in G2 for c,k in [bracket(a,b)] if k]
hist=Counter();exponents=Counter();match=0;probes=[];exact_pair=0
for f in F:
    s=set(f);n1=sum(ix[rootpart(a)] in s for a in G1);e=Counter(int(a not in s)+int(b not in s)-int(c not in s) for a,b,c in pairs)
    assert sum(e.values())==7 and n1<=4
    # At t0 the W2 cohomology is [28−retained,8−retained].
    h2=[28-e[0],8-e[0]]
    # When no simple-root line belongs to frame, d3→d2 identically 0 at W3.
    if n1==0:
        retained_targets={c for a,b,c in P3 if b in s}
        h3=[sum(1 for a in G1 for b in G2)-len(retained_targets),len(G3)+len(list(combinations(G1,3)))-len(retained_targets)]
        assert h3[0]==h3[1]
        probes.append((len(retained_targets),f))
        if h3==[56,56]:exact_pair+=1
    hist[n1,e[0],e[1],e[2]]+=1;exponents[e[0],e[1],e[2]]+=1
    if h2==[28,8]:match+=1
best=max((n for n,f in probes),default=0);worst=min((n for n,f in probes),default=0)
print(json.dumps({'frames':len(F),'simple_degree1_and_retained_t2_t4_hist':[{'grade1':k[0],'retained':k[1],'t_squared':k[2],'t_fourth':k[3],'frames':v} for k,v in sorted(hist.items())],'frame_grade2_matches_independent':match,'frame_grade2_and_grade3_matches_independent':exact_pair,'zero_grade1_frames':len(probes),'W3_rank_range_for_zero_grade1':[worst,best],'W3_rank_hist':sorted(Counter(n for n,f in probes).items()),'W3_closest_witness': [lines[i] for n,f in probes if n==best for i in f][:8]},indent=2))
