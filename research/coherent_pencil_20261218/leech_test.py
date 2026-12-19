import json,subprocess
Q=json.load(open("residual.json"))["quotient"]
code="""p:=List(%s,PermList);; c:=%s;;
G:=Group(p);; cl:=ConjugacyClasses(G);;
pos:=List(cl,h->Position(p,Representative(h)));;
R:=List(Irr(G),x->List(cl,h->Image(x,Representative(h))));;
w:=List(cl,Size);;
v:=[];; for j in [1..5] do
 if j=4 then v:=List(c,Sum); elif j=5 then v:=List(p,g->Number([1..24],k->k^g=k)); else v:=List(c,x->x[j]);fi;
 r:=List(R,a->Sum([1..Length(w)],i->w[i]*v[pos[i]]*ComplexConjugate(a[i]))/192);;
 Print("RESULT ",j," ",r,"\\n");
od;
Print("DIMS ",List(R,a->a[Position(pos,Position(p,One(G)))]),"\\n");
QUIT;
"""%([x[0] for x in Q],[x[1] for x in Q])
import re
code=code.replace('Image(x,Representative(h))','x[Position(ConjugacyClasses(G),h)]')
x=subprocess.run(['gap','-q','-b','-x','4096'],input=code,text=True,capture_output=True,check=True)
print(x.stdout,x.stderr[-400:])
rows=[json.loads(s[s.index('['):]) for s in x.stdout.splitlines() if s.startswith(('RESULT','DIMS'))]
assert len(rows)==6 and all(isinstance(t,int) and t>=0 for r in rows for t in r)
d=rows[-1]
assert sum(t*t for t in d)==192
nat=rows[4]
assert sum(a*b for a,b in zip(d,nat))==24
parts=[]
for k in (0,92,116):
    residual=[a-k*b for a,b in zip(rows[3],d)]
    parts.append(dict(removed=k,remaining=residual,coordinate_copies=min(a//b for a,b in zip(residual,nat) if b)))
out=dict(dims=d,natural=nat,parts=parts)
print(out)
json.dump(out,open('leech_test.json','w'),indent=2)