"""Spin Dirac cohomology on CP1 x CP3 with the projective normal spinor."""
from math import comb
import json

def line(n,d):
    if d>=0:return (0,comb(n+d,n))
    if d<=-n-1:return (n,comb(-d-1,n))
    return (0,0)

def cohom(j,k):
    # K^1/2 det(N)^(-1/2) = O(-4,-4), N=O(2,1) Q.
    x=[-4,-2,0,2][j]+k
    y=[-4,-3,-1,0][j]+k
    a,m=line(1,x)
    if j==1 or j==2:
        # Q(y) by the Euler sequence. Q*(y) by Serre duality.
        t=y if j==1 else -4-y
        if t>=0:b,n=0,4*comb(t+3,3)-comb(t+2,3)
        elif t==-3:b,n=2,1
        elif t<=-5:b,n=3,4*comb(-t-1,3)-comb(-t,3)
        else:b,n=0,0
        if j==2:b=3-b
    else:b,n=line(3,y)
    def poly(d):return (d+1)*(d+2)*(d+3)//6
    index=(x+1)*[poly(y),4*poly(y)-poly(y-1),4*poly(y)-poly(y+1),poly(y)][j]
    assert index==(-1)**(a+b)*m*n
    return dict(j=j,degree=a+b if m*n else None,dimension=m*n,index=index)

def run():
    rows={}
    for k in range(-6,7):
        data=[cohom(j,k) for j in range(4)]
        rows[k]=dict(blocks=data,index_per_normal_parity=[sum(r['index'] for r in data[i::2]) for i in range(2)])
        even,odd=rows[k]['index_per_normal_parity']
        assert odd-even==16*k
        for j in range(4):
            assert cohom(3-j,-k)['dimension']==data[j]['dimension']
    assert [d['dimension'] for d in rows[0]['blocks']]==[3,1,1,3]
    assert rows[0]['index_per_normal_parity']==[2,2]
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))