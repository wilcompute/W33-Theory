from flavorcheck import *
x=s.symbols('x');P=s.Poly(char.subs(next(iter(char.free_symbols)),x),x)
fac=s.factor_list(P.as_expr())[1];parts=[]
for f,m in fac:
 F=s.Poly(f,x);G=P.exquo(F.monic());E=(G*s.invert(G,F)).rem(P)
 mat=s.zeros(4)
 for (i,),v in E.terms():mat+=v*M[1]**i
 assert mat*mat==mat
 h=mat[:,0]; assert sum((h[i]*M[i]for i in range(4)),s.zeros(4))==mat
 ranks=[]
 for t in range(5):
  u=(-t)%5
  Yp=s.Matrix(dims[t],dims[u],lambda i,j:sum(h[k]*get((0,k),(t,i),(u,j))for k in range(4)))
  ranks.append(Yp.rank())
 parts.append(dict(factor=str(f),projector_rank=mat.rank(),charge_pair_ranks=ranks,h=list(map(str,h))))
 print(parts[-1],flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(parts,indent=2)+'\n')
