"""Row-zero targets for the actual down couplings; generic vanishing test."""
from exterior import *
from down import solver
data=[]
for t in range(5):
 B,C,M=dcols(3,1,t);U,V,D=dcols(3,2,t);assert C==U
 r1=len(solver(M)[0]);r2=len(solver(D)[0]);h=len(C)-r1-r2
 assert h>=0
 data.append(dict(t=t,dim=len(C),r1=r1,r2=r2,H2_row_zero=h))
 print(data[-1],flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
