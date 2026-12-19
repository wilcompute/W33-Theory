G:=Group([PermList([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24]),PermList([12,10,5,4,3,6,7,8,9,2,16,1,19,17,15,11,14,18,13,23,22,21,20,24]),PermList([12,10,5,15,3,24,8,7,18,2,11,1,13,17,4,16,14,9,19,20,21,22,23,6]),PermList([1,10,3,9,5,7,24,6,15,2,13,12,16,17,18,19,14,4,11,21,23,20,22,8]),PermList([10,1,14,4,17,24,7,8,18,12,23,2,22,5,15,20,3,9,21,11,13,19,16,6]),PermList([14,3,10,6,2,15,18,9,7,5,16,17,13,12,24,11,1,8,19,20,22,21,23,4]),PermList([8,24,15,3,4,2,1,12,14,6,21,7,13,18,5,22,9,17,19,20,11,16,23,10]),PermList([12,14,5,20,3,11,19,13,22,17,6,1,8,2,23,24,10,21,7,4,18,9,15,16])]);;
Print(IdGroup(G)," ",StructureDescription(G),"\n");
for H in MaximalSubgroupClassReps(G) do
 if Size(H)=96 then Print(IdGroup(H)," ",StructureDescription(H)," ",List(Orbits(H,[1..24]),Length),"\n");fi;
od;
for N in NormalSubgroups(G) do
 if Size(N)=4 then Print(IdGroup(G/N)," ",Length(ComplementClassesRepresentatives(G,N)),"\n");fi;
od;
T:=Group((5,10)(6,9)(7,12)(8,11),(1,6)(2,5)(3,8)(4,7),(5,9)(6,10)(7,11)(8,12),(5,8)(6,7)(9,12)(10,11));;
Print("T ",IdGroup(T)," ",StructureDescription(T)," ",Size(AutomorphismGroup(T)),"\n");
supports:=Set(List([8391395,221468,375809,7864854,3543488,13157416],n->Filtered([1..24],i->RemInt(QuoInt(n,2^(i-1)),2)=1)));;
el:=fail;;u:=fail;;a:=fail;;b:=fail;;iso:=fail;;orbp:=fail;;
words:=List([0..11],j->Filtered([1..24],i->RemInt(QuoInt(2787*2^j+2^23,2^(i-1)),2)=1));;
C:=[[]];;
for w in words do Append(C,List(C,c->Union(Difference(w,c),Difference(c,w))));od;
Print("weights ",Collected(List(C,Length)),"\n");
for H in MaximalSubgroupClassReps(G) do
 if Size(H)=96 and IdGroup(H)=IdGroup(T) then
  iso:=IsomorphismGroups(T,H);;
  Print("iso ",List(GeneratorsOfGroup(T),x->Image(iso,x)),"\n");
  P:=Image(iso,Stabilizer(T,1));;
  Print("edge suborbits ",List(Orbits(P,[1..24]),Length)," centralizer ",Size(Centralizer(G,H)),"\n");
  orbp:=Orbit(AutomorphismGroup(H),P,function(s,f)return Image(f,s);end);;
  candidates:=List(Combinations(Orbits(P,[1..24])),x->Set(Concatenation(x)));;
  good:=Filtered(candidates,x->Size(Stabilizer(H,x,OnSets))=8);;
  Print("exact ",good,"\n");
  pp:=Orbits(P,Combinations([1..24],2),OnSets);;
  graphs:=Filtered(pp,x->Size(Stabilizer(H,Set(x),OnSetsSets))=8);;
  Print("graphs ",Collected(List(graphs,Length)),"\n");
  if Length(graphs)>0 then Print("example ",graphs[1],"\n");fi;
  R:=GeneratorsOfGroup(T);;
  for gr in Filtered(graphs,x->Length(x)=4) do
    atlas:=[];;
    for i in [1..12] do
     atlas[i]:=OnSetsSets(Set(gr),Image(iso,RepresentativeAction(T,1,i)));;
    od;
    if Length(Set(atlas))<>12 then Error("collapse");fi;
    for r in R do for i in [1..12] do
     if OnSetsSets(atlas[i],Image(iso,r))<>atlas[i^r] then Error("action");fi;
    od;od;
    if Set(List(atlas,g->Set(Flat(g))))=supports then
      Print("native ",Size(Stabilizer(G,Set(atlas),function(s,f)return Set(List(s,m->OnSetsSets(m,f)));end))," ",List(atlas,g->Position(supports,Set(Flat(g)))),"\n");
      Print("nativeatlas ",atlas,"\n");
    fi;
    Print("carrier ",Length(Set(Flat(gr)))," ",Length(Set(Concatenation(atlas)))," ",Length(Set(List(atlas,g->Set(Flat(g))))),"\n");
  od;
  Print("atlas ",atlas,"\n");
  u:=First(Elements(G),x->not x in H and Order(x)=2);;
  if u<>fail then
   el:=Elements(H);;
   GG:=[];;
   for x in GeneratorsOfGroup(H) do
    perm:=Concatenation(List(el,y->Position(el,y*x)),List(el,y->96+Position(el,y*(x^u))));;
    Add(GG,PermList(perm));
   od;
   flip:=PermList(Concatenation([97..192],[1..96]));;
   Add(GG,flip);
   M:=[];;
   for j in [1..3] do
    a:=Image(iso,R[j]);;b:=Image(iso,R[j+QuoInt(j,3)]);;
    Add(M,PermList(Concatenation(List(el,y->Position(el,y*a)),List(el,y->96+Position(el,y*b)))));
   od;
   Add(M,flip);
   rr:=Group(GG);;mm:=Group(M);;
   Print("regular ",IdGroup(rr)," ",Size(mm)," ",IsSubgroup(mm,rr)," ",IsTransitive(rr,[1..192]),"\n");
  fi;
  for D in [Filtered(C,c->Length(c)=8),Filtered(C,c->Length(c)=12),Combinations([1..24],2),Combinations([1..24],3),Combinations([1..24],4)] do
   os:=Filtered(Orbits(H,D,OnSets),o->Length(o)=12);;
   matches:=Filtered(os,o->Stabilizer(H,o[1],OnSets) in orbp);;
   Print("match ",Length(D)," ",Length(os)," ",Length(matches)," ",List(matches,m->m[1]),"\n");
  od;
  for b in AllBlocks(H) do
   if Length(b)=2 then K:=Stabilizer(H,b,OnSets);;orbp:=Orbit(AutomorphismGroup(H),P,function(s,f)return Image(f,s);end);; Print("pair ",b," ",K in orbp," ",Size(Core(H,K))," orbit ",Length(orbp),"\n");fi;
  od;
 fi;
od;
QUIT;