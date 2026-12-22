"""Same rank-eight Euler index, different harmonic sectors: A1^8 versus affine E8."""
import json,collections,math
# E8 finite simply-laced Dynkin tree arms 1,2,4.
r=8;A=[[2*int(i==j) for j in range(r)] for i in range(r)]
for i,j in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(2,7)]:A[i][j]=A[j][i]=-1
def dot(a,b):return sum(a[i]*A[i][j]*b[j] for i in range(r) for j in range(r))
unit=[tuple(int(i==j) for j in range(r)) for i in range(r)]
roots=set(unit);todo=list(unit)
while todo:
    v=todo.pop()
    for i in range(r):
        w=list(v);w[i]-=sum(A[i][j]*v[j] for j in range(r));w=tuple(w)
        if w not in roots:roots.add(w);todo.append(w)
assert len(roots)==240 and all(dot(v,v)==2 for v in roots)
pos=[v for v in roots if min(v)>=0];theta=max(pos,key=sum);assert len(pos)==120 and sum(theta)==29
ht=collections.Counter(map(sum,pos))
multiplicity=[ht[k]+ht[31-k] for k in range(1,31)]+[8]
assert multiplicity==[8]*31
# affine node first, simple affine grade2 vs finite grade1
B=[[2]+[-dot(theta,u) for u in unit]]
for i in range(r):B.append([-dot(theta,unit[i])]+A[i])
null=(1,)+theta
assert all(sum(x*y for x,y in zip(row,null))==0 for row in B)
# Weyl denominator orbits beta=rho-w rho; reduced-word increases in beta-coefficient and height.
N=24;zero=(0,)*(r+1);Q=collections.deque([zero]);seen={zero:0};counts=[[0,0] for _ in range(N+1)]
def W(v):return sum(v)+v[0]
while Q:
    v=Q.popleft();ell=seen[v];w=W(v);counts[w][ell%2]+=1
    assert sum(v)*2==sum(B[i][j]*v[i]*v[j] for i in range(r+1) for j in range(r+1))
    for i in range(r+1):
        d=1-sum(B[i][j]*v[j] for j in range(r+1))
        if d<=0:continue
        u=list(v);u[i]+=d;u=tuple(u)
        if W(u)>N:continue
        if u in seen:assert seen[u]==ell+1
        else:seen[u]=ell+1;Q.append(u)
# Euler product^8 via independent integer convolution.
sgn=[1]+[0]*N
for k in range(1,N+1):
    for _ in range(8):
        for w in range(N,k-1,-1):sgn[w]-=sgn[w-k]
# Eight independent affine A1 harmonic direct-product charges and parity.
single=[[0,0] for _ in range(N+1)]
for j in range(-N,N+1):
    p=j*(3*j+1)//2
    if p<=N:single[p][j%2]+=1
tensor=[[1,0]]+[[0,0] for _ in range(N)]
for _ in range(8):
    nxt=[[0,0] for _ in range(N+1)]
    for i in range(N+1):
        for j in range(N+1-i):
            a,b=tensor[i];c,d=single[j];nxt[i+j][0]+=a*c+b*d;nxt[i+j][1]+=a*d+b*c
    tensor=nxt
assert all(counts[w][0]-counts[w][1]==tensor[w][0]-tensor[w][1]==sgn[w] for w in range(N+1))
print(json.dumps({'highest_root':theta,'height_histogram':dict(sorted(ht.items())),'grade_multiplicities':multiplicity,'Weyl_orbit_count':len(seen),'degree_cap':N,'census':[{'W':w,'E8_even_odd':counts[w],'A1x8_even_odd':tensor[w],'signed_index':sgn[w]} for w in range(N+1)]},indent=2))
