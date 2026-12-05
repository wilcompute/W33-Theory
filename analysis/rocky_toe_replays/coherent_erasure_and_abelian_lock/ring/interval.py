"""Exact interval versus subset virtual denominators for a loop."""
from fractions import Fraction as Q
from math import comb
from random import Random

def intervals(gap):
    n=len(gap)
    f=[[Q(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):f[i][0]=Q(1)
    for length in range(1,n):
        for u in range(n):
            v=(u+length)%n
            f[u][length]=sum((f[u][a]*f[(u+a+1)%n][length-1-a] for a in range(length)),Q(0))/(gap[u]+gap[v])
    return f,sum((f[u][n-1] for u in range(n)),Q(0))

def subsets(gap):
    n=len(gap); N=(1<<n)-1
    f=[Q(0)]*N; f[0]=Q(1)
    for s in range(1,N):
        h=sum(gap[i] for i in range(n) if (s>>i&1)!=(s>>((i-1)%n)&1))
        f[s]=sum((f[s^(1<<i)] for i in range(n) if s>>i&1),Q(0))/h
    return f,sum((f[N^(1<<i)] for i in range(n)),Q(0))

def main():
    r=Random(549451)
    count=0
    for n in range(3,13):
        assert intervals([Q(1)]*n)[1]==Q(comb(2*n-2,n-1),2**(n-1))
        for _ in range(3):
            g=[Q(r.randint(1,7)) for _ in range(n)]
            a,x=intervals(g)
            b,y=subsets(g)
            assert x==y
            for s in range(1,(1<<n)-1):
                q=Q(1)
                for u in range(n):
                    if not (s>>u&1) or (s>>((u-1)%n)&1): continue
                    length=1
                    while s>>((u+length)%n)&1:length+=1
                    q*=a[u][length]
                assert q==b[s];count+=1
    print('uniform n=3..12 exact central-binomial check; nonuniform subset checks',count)
    print('hexagon gaps 1,2,3,4,5,6 ->',intervals(list(map(Q,[1,2,3,4,5,6])))[1])
    print('200-edge uniform result matches closed formula:',intervals([Q(1)]*200)[1]==Q(comb(398,199),2**199))
if __name__=='__main__':main()
