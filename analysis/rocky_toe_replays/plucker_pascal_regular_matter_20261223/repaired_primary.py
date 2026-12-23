from plucker_repair import *
from primary_rank import rank_local
out=[]
for s in [1,2,3,4]:
    G,H,_,r=analyze(s)
    for m in [1,3,9]:
        N=3*m**3;rk=rank_local(H,m);rg=rank_local(G,m);k=G.rows*N-rk-rg
        ans=dict(spin=s,m=m,local_dim=N,rank_H=rk,rank_G=rg,k=k,large_m_formula=3*math.comb(2*s+1,3))
        if m>=2*s-1:assert k==ans['large_m_formula']
        out.append(ans);print(ans,file=sys.stderr,flush=True)
print(json.dumps(out,indent=2))
