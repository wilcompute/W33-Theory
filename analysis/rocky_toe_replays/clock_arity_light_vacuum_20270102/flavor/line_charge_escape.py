"""Exact S(U1^5) charge-pattern screen for higher-Picard-rank escape."""
import itertools,json,collections
L=range(5);pairs=list(itertools.combinations(L,2))
def perfect(seq):return sorted(seq)==list(L)
def rankmatch(M):
 n=len(M);return max((k for k in range(n+1)if any(all(M[i][j]for i,j in zip(ii,jj))for ii in itertools.combinations(range(n),k)for jj in itertools.permutations(range(n),k))),default=0)
def screen(T):
 count=collections.Counter();winners=[]
 for Hu,Hd in itertools.product(pairs,repeat=2):
  up=[[tuple(sorted((i,j)))==Hu for j in T]for i in T]
  if rankmatch(up)<2:continue
  count['Higgs_up']+=1
  for D in itertools.combinations_with_replacement(pairs,3):
   down=[[perfect((i,)+p+Hd)for p in D]for i in T]
   r=rankmatch(down)
   if r<3:continue
   count['rank3_down_lepton_permitted']+=1
   cubic=any(perfect((i,)+p+q)for i in T for p,q in itertools.combinations(D,2))
   quartic=any(perfect(t+p)for t in itertools.combinations(T,3)for p in D)
   count[f'cubic_{int(cubic)}_quartic_{int(quartic)}']+=1
   if not cubic and not quartic:
    winners.append(dict(T=T,D=D,Hu=Hu,Hd=Hd,up_support=up,down_support=down,mu_allowed=Hu==Hd))
 return dict(T=T,counts=dict(count),patterns=winners)
out=[screen(T)for T in ((0,0,0),(0,0,1),(0,1,2))]
print(json.dumps(out,indent=2))
