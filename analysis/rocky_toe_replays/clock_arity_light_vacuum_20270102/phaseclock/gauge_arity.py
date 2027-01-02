"""A common speed at one clock density need not be a universal gravitational speed."""
import numpy as np,json
from pathlib import Path

def path_speed(N,t,delta):
    H=delta*np.eye(N-1)+t*(np.eye(N-1,k=1)+np.eye(N-1,k=-1))
    det=np.linalg.det(H);hop=2*t**N/det
    v=np.linalg.solve(H,np.eye(N-1)[0]);Z=1/(1+12*t*t*(v@v))
    return 2*N*hop*Z

def response(N,t,a,b):
    # local normalized activity p; hopping t has arity exponent a, detuning b.
    def v(log_p):return path_speed(N,t*np.exp(a*log_p),np.exp(b*log_p))
    h=1e-5
    ex=(np.log(v(h))-np.log(v(-h)))/(2*h)
    return float(ex)
def main():
    rows=[]
    for a,b in ((1,1),(2,1),(2,2)):
      for N in (3,5,7):
        for t in (.03,.01,.001):
            e=response(N,t,a,b)
            predicted=N*a-(N-1)*b
            # pure second-order electric and fourth-order magnetic loop terms
            gauge=(2*a-b+4*a-3*b)/2
            if a==b:assert abs(e-a)<1e-8
            else:assert abs(e-predicted)<.05
            rows.append(dict(hop_arity=a,gap_arity=b,path=N,t=t,charge_speed=path_speed(N,t,1.),charge_exponent=e,weak_charge_exponent=predicted,weak_gauge_speed_exponent=gauge,difference=e-gauge))
    out=dict(rows=rows,scope='Leading virtual path/rotor scaling at spatially uniform local clock rate. No claim about full gauge interaction; explicit determinant/residue on odd paired path.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS common cone gravitational-arity diagnostic')
if __name__=='__main__':main()
