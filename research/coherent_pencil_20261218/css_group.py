import subprocess,json
D=json.load(open('mixed_action.json'))
gs=[[x+1 for x in g] for g in D['css_generators']]
script="""C:=Group(List(%s,PermList));;
T:=Group((5,10)(6,9)(7,12)(8,11),(1,6)(2,5)(3,8)(4,7),(5,9)(6,10)(7,11)(8,12),(5,8)(6,7)(9,12)(10,11));;
M:=WreathProduct(T,Group((1,2)));;
sig:=function(G) return [Size(G),Size(Center(G)),AbelianInvariants(G),List(DerivedSeriesOfGroup(G),Size),Size(PCore(G,2))];end;;
Print("CSS ",sig(C)," mon ",sig(M),"\\n");
Print("blocks ",List(AllBlocks(C),Length),"\\n");
N:=Filtered(NormalSubgroups(C),a->Size(a)=4);;
Print("kernels ",Length(N),"\\n");
for H in N do Print("factor ",sig(C/H),"\\n");od;
QUIT;
"""%gs
x=subprocess.run(['gap','-q','-b','-x','4096'],input=script,text=True,capture_output=True,check=True)
print(x.stdout,x.stderr[-300:])
open('css_group.txt','w').write(x.stdout)
