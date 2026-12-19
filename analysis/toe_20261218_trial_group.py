"""GAP 4 via WSL. Irreducible degrees of the triality extension."""
from pathlib import Path
import subprocess,json
p=Path(__file__)
def read(s):return json.loads(p.with_name('toe_20261218_'+s+'.json').read_text())
gens=read('orbits')['stabilizer']+[read('states')['rotation']]
g=[[x+1 for x in a] for a in gens]
code=f"""G:=Group(List({g},PermList));;
N:=O2Core(G);;
Q:=FactorGroup(G,N);;
B:=List({read('states')['tetrads']},x->Set(x+1));;
K:=Kernel(ActionHomomorphism(G,B,OnSets));;
Print("BASE ",List([G,N,K,Center(G),DerivedSubgroup(G)],Size),"\\n");
Print("QUOT ",StructureDescription(Q)," ",StructureDescription(G/K),"\\n");
Print("DERIVED ",List(DerivedSeriesOfGroup(G),Size),"\\n");
Print("SPLIT ",Length(ComplementClassesRepresentatives(G,N)),"\\n");
T:=CharacterTable(G);;
D:=List(Irr(T),x->x[1]);;
Print("CORE ",List([Center(N),FrattiniSubgroup(N),DerivedSubgroup(N)],Size),"\\n");
Print("FACT ",AbelianInvariants(N)," ",AbelianInvariants(Center(N)),"\\n");
Print("FS ",Collected(Indicator(T,2)),"\\n");
Print("KERNEL ",Collected(List(Irr(T),x->[x[1],Size(KernelOfCharacter(x))])),"\\n");
Print("IRR ",Collected(D)," ",Sum(D,x->x^2),"\\n");
QUIT;
""".replace("O2Core(G)","PCore(G,2)")
r=subprocess.run(['wsl','-e','gap','-q','-b','-x','4096'],input=code,text=True,capture_output=True)
print(r.stdout,r.stderr[:500])
assert 'IRR' in r.stdout and not r.stderr
p.with_suffix('.json').write_text(json.dumps(r.stdout.splitlines(),indent=1)+'\n')
