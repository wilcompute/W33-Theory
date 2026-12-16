"""Uniform ring, exact-support packets, speed lower envelope and timing noise."""
import numpy as np, math, json
from pathlib import Path
from scipy.special import gammaln
def packet(d,L):
    D=d+L-1
    N=4*D
    x=np.arange(N)
    f=np.zeros(N)
    f[:L]=np.sin(np.pi*np.arange(1,L+1)/(L+1))**4
    f/=np.linalg.norm(f)
    k=np.arange(N)*2*np.pi/N
    mass=abs(np.fft.fft(f))**2/N
    q=np.angle(np.exp(1j*k))
    # H=-adjacency/2, carrier pi/2, energy sin(q); carrier phase on target omitted.
    overlap=mass@np.exp(1j*D*(q-np.sin(q)))
    err=float(np.sqrt(max(0,2-2*overlap.real)))
    bd=D*np.pi**3/48*float(np.linalg.norm(np.diff(np.pad(f,(3,3)),n=3)))
    assert err<=bd+1e-9 and min(D-(L-1),N-D-(L-1))==d
    return [d,L,N,2*D/d,float(abs(overlap)**2),err,bd]

def timing(d,sigma):
    # Average cos(delta)^(2d) for zero-mean Gaussian delta.
    j=np.arange(-d,d+1,dtype=float)
    return float(np.sum(np.exp(gammaln(2*d+1)-gammaln(d-j+1)-gammaln(d+j+1)-2*d*np.log(2)-2*j*j*sigma*sigma)))

def run():
    rows=[packet(d,math.ceil(8*d**(1/3))) for d in [64,256,1024,4096,16384,65536]]
    rows.extend(packet(d,math.ceil(4*math.sqrt(d))) for d in [64,256,1024,4096,16384,65536])
    assert all(t[3]<np.pi for t in rows)
    cuts=[]
    for d in [100,1000,10000]:
        for f in [.8,.9,.95,.99]:
            a=math.acosh(1/f)
            logamp=math.log(2/(1-math.exp(-a)))+d*(f*math.sinh(a)-a)
            cuts.append([d,f,min(0,2*logamp/math.log(10))])
    return dict(columns=['distance','packet_sites','ring_sites','WT_over_d','fidelity','norm_error','difference_bound'],
                packets=rows,log10_probability_bound_d_fraction_value=cuts,
                gaussian_clock_sigma_001=[[d,timing(d,.01),timing(d,.01/math.sqrt(d))] for d in [4,81,601,4096]])
if __name__=='__main__':
    data=run()
    print(data['packets'],data['gaussian_clock_sigma_001'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
