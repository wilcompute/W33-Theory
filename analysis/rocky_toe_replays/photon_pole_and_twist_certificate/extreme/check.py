"""Read replay.cpp L=6 stdout, certify all nonzero physical-angle residues."""
import sys
from math import cos, pi
a={}
for line in sys.stdin:
    words=line.split()
    if len(words)==5 and words[3]=="mod":
        x,y=int(words[0]),int(words[1])
        a[x,y]=float(words[2]),int(words[4])
assert a and (0,0) in a
p=10007
unt=sum(x for x,_ in a.values())
zero=[]
ratios=[]
for n in range(18):
    for m in range(18):
        coeff=[0]*18
        for (x,y),(_,r) in a.items():
            coeff[(n*x+m*y)%18]+=r
        for k in range(17,5,-1):
            coeff[k-3]+=coeff[k]
            coeff[k-6]-=coeff[k]
        if not any(r%p for r in coeff[:6]):
            zero.append((n,m))
        value=sum(w*cos(2*pi*(n*x+m*y)/18) for (x,y),(w,_) in a.items())/unt
        ratios.append((value,n,m))
print("modular nonzero certificates",324-len(zero),"of 324")
print("zero residues (inconclusive)",zero)
print("min signed relative amplitude",min(ratios))
print("min absolute relative amplitude",min(ratios,key=lambda row:abs(row[0])))
