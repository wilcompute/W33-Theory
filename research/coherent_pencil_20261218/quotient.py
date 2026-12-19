import json,subprocess
Q=json.load(open("residual.json"))["quotient"]
code="""p:=List(%s,PermList);; c:=%s;;
G:=Group(p);; cl:=ConjugacyClasses(G);;
pos:=List(cl,h->Position(p,Representative(h)));;
R:=List(Irr(G),x->List(cl,h->Image(x,Representative(h))));;
w:=List(cl,Size);;
for j in [1..4] do
 if j=4 then v:=List(c,Sum); else v:=List(c,x->x[j]);fi;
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
assert len(rows)==5 and all(isinstance(t,int) and t>=0 for r in rows for t in r)
d=rows[-1]
assert sum(t*t for t in d)==192
out=dict(dimensions=d,parts=rows[:3],total=rows[3],regular_copies=min(m//n for m,n in zip(rows[3],d)),K_fixed=sum(m*n for m,n in zip(rows[3],d)))
json.dump(out,open('quotient.json','w'),indent=2)
