"""Transgression from the signed action to each little group."""
from signed_branch import *
from collections import Counter
def little(i):
    H=[x for x in reps.values() if dual(x)[i]==i]
    idx={perm(x):j for j,x in enumerate(H)}
    labels={key(k*h):(j,a) for j,h in enumerate(H) for a,k in enumerate(lift)}
    mult={};piv={};split=True;irregular=set();conflict=None
    for j,x in enumerate(H):
        for l,y in enumerate(H):
            z,a=labels[key(x*y)]
            sign=int(W[i,a])
            mult[j,l]=(z,sign)
            row=(1<<j)^(1<<l)^(1<<z);b=int(sign<0)
            while row:
                u=row.bit_length()
                if u not in piv:piv[u]=row,b;break
                c,d=piv[u];row^=c;b^=d
            if not row and b:split=False
            if mult.get((l,j))==(z,-sign):
                irregular.update([j,l])
                if conflict is None:conflict=[j,l,z,sign]
    tr=[int(sum(D[perm(x)][i])) for x in H]
    assert sum(t*t for t in tr)%len(H)==0
    classes=[];todo=set(range(len(H)))
    while todo:
        j=min(todo)
        conj={k for k in todo if any(mult[g,j][0]==mult[k,g][0] for g in range(len(H)))}
        todo-=conj;classes.append(conj)
    import subprocess
    # Left regular generators of the signed extension and its minus block.
    m=len(H)
    def act(j):
        return [1+mult[j,l][0]+m*(a^(mult[j,l][1]<0)) for a in range(2) for l in range(m)]
    perms=[act(j) for j in range(m)]+[list(range(m+1,2*m+1))+list(range(1,m+1))]
    code="""P:=List(%s,PermList);; G:=Group(P);; z:=P[Length(P)];;
 T:=%s;; L:=ConjugacyClasses(G);; pos:=List(L,c->1^Representative(c));;
 if Size(G)=64 then
    Print("DETAIL ",StructureDescription(G)," | ",StructureDescription(G/Group(z)),"\\n");
    for c in ConjugacyClassesSubgroups(G) do
      B:=Representative(c);;
      if Size(B)=32 and z in B then
        Print("SUB ",IdGroup(B)," ",StructureDescription(B/Group(z))," ",Size(Centre(B))," ",Size(DerivedSubgroup(B))," ",z in DerivedSubgroup(B),"\\n");
      fi;
    od;
 fi;
 for a in Irr(G) do
 if a[1]*(-1)=a[PositionProperty(L,c->Representative(c)=z)] then
 Print("MINUS ",a[1]," ",Sum([1..Length(L)],i->Size(L[i])*T[pos[i]]*ComplexConjugate(a[i]))/Size(G),"\\n");
 fi;od;QUIT;
"""%(perms,tr+[-v for v in tr])
    res=subprocess.run(['gap','-q','-b','-x','5000'],input=code,text=True,capture_output=True,check=True)
    details=[l for l in res.stdout.splitlines() if l.startswith(("DETAIL","SUB"))]
    block=sorted([list(map(int,l.split()[1:])) for l in res.stdout.splitlines() if l.startswith('MINUS')])
    assert sum(a*a for a,b in block)==m and sum(a*b for a,b in block)==24576,(block,res.stderr)
    return dict(subgroups=details,block=block,order=len(H),classes=len(classes),regular_classes=sum(not(c&irregular) for c in classes),
      sign_split=split,commuting_conflict=conflict,traces=dict(Counter(tr)),character_norm=sum(t*t for t in tr)//len(H))
z={i:little(i) for i in [1,2]}
print(z)
json.dump(z,open('little_groups.json','w'),indent=2)
