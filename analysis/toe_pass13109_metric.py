import sys,json; sys.path.insert(0, __file__.replace("toe_pass13109_metric.py", ""))
import numpy as np, toe_pass13108_quintic as Q
from multiprocessing import Pool
def f(a):
    m,n,s,st=a; o=Q.compute(n,m,1,s,cen=Q.centres(Q.COEF),steps=st); o["const"]=Q.CONST; p=Q.physical(o); return dict(m=m,n=n,seed=s,hym=o["hym"],kappa=p["kappa"],cos=[p["cos"][0][1],p["cos"][0][2],p["cos"][1][2]])
if __name__=="__main__":
    J=[(5,10000,3,10),(2,10000,3,12),(3,10000,3,12),(4,10000,3,12)]+[(2,16000,s,8) for s in range(10,18)]
    with Pool(6) as P: R=P.map(f,J,chunksize=1)
    k=np.array([r["kappa"] for r in R[4:]]); print([(r["m"],round(r["hym"],2),np.round(r["kappa"],3).tolist()) for r in R[:4]]); print("mean",k.mean(0).round(3),"sd",k.std(0).round(3)); json.dump(R,open("data/toe_pass13109_metric.json","w"),indent=1)
