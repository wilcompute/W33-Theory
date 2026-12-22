import itertools,math,json
allowed={0,3,4,7}
def gbin(n,k,q):
 a,b=1,1
 for i in range(k):a*=q**(n-i)-1;b*=q**(k-i)-1
 assert a%b==0;return a//b
rows=[]
for q in (2,3,4,5,7,8,9,11,13,17,19,23):
 # state includes N and q^m modulo12; next state N+q^m, q^(m+1)
 a,b=0,1;seen={};seq=[];m=0
 while (a,b) not in seen:
  seen[(a,b)]=m;seq.append(a);a,b=(a+b)%12,b*q%12;m+=1
 start=seen[(a,b)];period=m-start
 entries=[]
 for rank in range(2,13):
  N=gbin(rank,1,q);lines=gbin(rank,2,q);E=lines*math.comb(q+1,2)
  assert E==math.comb(N,2)
  if N>=4 and N%12 in allowed:entries.append([rank,N,(N-3)*(N-4)//12])
 rows.append(dict(q=q,q_mod12=q%12,preperiod=start,period=period,cycle_residues=seq[start:],admissible_m_residues=[i%period for i in range(start,m) if seq[i] in allowed],examples=entries[:4]))
print(json.dumps(rows,indent=2))
