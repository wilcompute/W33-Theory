"""Genuinely unpolarized exact Gowdy metrics from finite source records.
Uses gowdy.py; NumPy/SciPy only."""
from gowdy import *
def compose(h,H0,H1,H2):
    return np.array([H0,H1*h[1],H1*h[2],H1*h[3]+H2*h[1]**2,H1*h[4]+H2*h[1]*h[2],H1*h[5]+H2*h[2]**2])
def multiply(a,b):
    return np.array([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
        a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])
def expon(a):
    z=np.exp(a[0]);return compose(a,z,z,z)
def metric(P,Q,L,t):
    u=np.array([np.log(t),1/t,0.,-1/t**2,0.,0.]);a=expon((L-u)/2);b=expon(u+P);d=expon(u-P)
    z=np.zeros((4,4,6));z[0,0]=-a;z[1,1]=a;z[2,2]=b;z[2,3]=z[3,2]=multiply(b,Q);z[3,3]=d+multiply(b,multiply(Q,Q))
    g=z[:,:,0];D=np.zeros((4,4,4));DD=np.zeros((4,4,4,4));D[0]=z[:,:,1];D[1]=z[:,:,2];DD[0,0]=z[:,:,3];DD[0,1]=DD[1,0]=z[:,:,4];DD[1,1]=z[:,:,5]
    return g,D,DD
def solution(t,x,q,p,c):
    M=(len(q)-1)//2;k=np.arange(-M,M+1)
    f,l=reconstruct(t,q,p);h=np.array([eval_series(z,x)for z in f]);L0=np.array([eval_series(z,x)for z in l])
    u=np.array([np.log(t),1/t,0.,-1/t**2,0.,0.])
    val=np.logaddexp(np.log(c*c)+h[0],-h[0]);slope=np.tanh(h[0]+np.log(c));pp=compose(h,val,slope,1-slope*slope)
    P=-pp-u;L=L0+2*pp+u
    # Periodic Ernst potential exactly reconstructed using zero homogeneous seed momentum.
    a,pi=mode_evolve(t,q,p);assert abs(pi[M])<1e-12
    coeff=np.zeros_like(pi);idx=k!=0;coeff[idx]=-2*c*pi[idx]/(1j*k[idx])
    Q=np.array([eval_series(coeff,x),-2*c*t*h[2],-2*c*t*h[1],-2*c*(h[2]+t*h[4]),-2*c*t*h[5],-2*c*t*h[4]])
    return P,Q,L,coeff
def main():
    rows=[];tails=[]
    for M in [1,3,6]:
        q,p=init(M);p[M]=0.
        for c in [.4,.9]:
            for t,x in [(.74,.31),(1.2,.82),(1.9,2.2)]:
                P,Q,L,z=solution(t,x,q,p,c);A=np.exp(2*P[0])
                eP=P[3]+P[1]/t-P[5]-A*(Q[1]**2-Q[2]**2)
                eQ=Q[3]+Q[1]/t-Q[5]+2*(P[1]*Q[1]-P[2]*Q[2])
                l1=L[1]-t*(P[1]**2+P[2]**2+A*(Q[1]**2+Q[2]**2))
                l2=L[2]-2*t*(P[1]*P[2]+A*Q[1]*Q[2])
                R,Rie=riemann(*metric(P,Q,L,t))
                j=P[1]*Q[2]-P[2]*Q[1]
                assert max(abs(eP),abs(eQ),abs(l1),abs(l2),maxabs(R))<5e-11
                rows.append(dict(M=M,c=c,t=t,x=x,nonlinear_P_residual=float(abs(eP)),nonlinear_Q_residual=float(abs(eQ)),lambda_time_residual=float(abs(l1)),lambda_spatial_residual=float(abs(l2)),Ricci=maxabs(R),Riemann=maxabs(Rie),target_rank_witness=float(abs(j))))
            # Reconstruct pointwise nonlinear functions from a finite seed; quantify Fourier tails.
            t=1.2;n=4096;xx=np.arange(n)*2*np.pi/n
            h,pi=mode_evolve(t,q,p);arg=np.real(np.exp(1j*xx[:,None]*np.arange(-M,M+1))@h)
            f=-np.logaddexp(np.log(c*c)+arg,-arg)-np.log(t);z=np.fft.fft(f)/n;k=np.fft.fftfreq(n)*n
            tails.append(dict(M=M,c=c,largest_beyond_seed=maxabs(z[abs(k)>M]),largest_beyond_double_seed=maxabs(z[abs(k)>2*M]),largest_beyond_triple_seed=maxabs(z[abs(k)>3*M])))
    assert max(r['target_rank_witness']for r in rows)>1e-3
    assert max(r['largest_beyond_double_seed']for r in tails)>1e-6
    maxima={key:max(r[key]for r in rows)for key in ['nonlinear_P_residual','nonlinear_Q_residual','lambda_time_residual','lambda_spatial_residual','Ricci','Riemann','target_rank_witness']}
    o=dict(cases=rows,Fourier_tails=tails,maxima=maxima)
    Path(__file__).with_suffix('.json').write_text(json.dumps(o,indent=2)+'\n')
    print(maxima)
if __name__=='__main__':main()
