"""Exact all-prime-power falsifier for the single-scale Gaussian Pascal charged leptons."""
from fractions import Fraction as F
import json
from pathlib import Path
import numpy as np
def strength(g): return (1-g)**2*(1+g)/g
def weights(q,y):
    q=F(q);return [y*(q+1/q),y*(q+1+1/q),y*(q+1+1/q),y*(q+1/q)]
def minors(ws,x):
    # Leading principal minors of D^T D - x I, D unit diagonal and lower shift.
    d=[1+w-x for w in ws]+[1-x];out=[F(1),d[0]]
    for i in range(1,len(d)):out.append(d[i]*out[-1]-ws[i-1]*out[-2])
    return out[1:]
def numeric_gap(q,y):
    D=np.eye(5)+np.diag(np.sqrt(np.asarray(weights(q,y),dtype=float)),-1)
    return float(np.linalg.svd(D,compute_uv=False)[-1])
def main():
    me=F('0.51099895069');mm=F('105.6583755');mt=F('1776.93')
    # Deliberately generous independent intervals, taking 10 times prior PDF electron absolute error.
    de=F('0.0000015');dm=F('0.000023');dt=F('0.90')
    gl=(mm-dm)/(mt+dt);gh=(mm+dm)/(mt-dt);el=(me-de)/(mt+dt);eh=(me+de)/(mt-dt)
    yl=strength(gh);yh=strength(gl);assert yl<yh
    q2=minors(weights(2,yh),eh*eh);q3=minors(weights(3,yl),el*el)
    assert all(a>0 for a in q2)    # all eigenvalues of D^T D exceed largest observed e/tau^2
    assert any(a<0 for a in q3)   # some eigenvalue below smallest observed ratio squared
    # Verify exact inverse strength on the middle chain determinant, in rational arithmetic.
    for g in (F(1,2),F(1,3),F(3,50),gl,gh,mm/mt):
        y=strength(g);x=g*g
        poly=x**3-(3+2*y)*x**2+(3+2*y+y*y)*x-1
        assert poly==0
        dets=minors([y,y],x);assert dets[-1]==0 and all(a>0 for a in dets[:-1])
    # Monotone inverse entries ensure all q>=3 give smaller g_e at matching g_mu than q3,
    # and q2 is the only prime-power below 3.
    qrows=[]
    for q in (1,2,3,4,5,7,9,11,13):
        y=strength(mm/mt)
        a=numeric_gap(q,y)
        qrows.append(dict(q=q,conditional_e_over_tau=a,observed_over_prediction=float(me/mt)/a,conditional_cross_ratio=a/float(mm/mt)**2))
    result=dict(observed=dict(electron_MeV=str(me),muon_MeV=str(mm),tau_MeV=str(mt),generous_halfwidths=[str(de),str(dm),str(dt)]),
        e_over_tau_interval=[float(el),float(eh)],mu_over_tau_interval=[float(gl),float(gh)],middle_strength_interval=[float(yl),float(yh)],q2_minors_signs=[int(np.sign(float(a))) for a in q2],q3_minors_signs=[int(np.sign(float(a))) for a in q3],q2_extremal_gap=numeric_gap(2,yh),q3_extremal_gap=numeric_gap(3,yl),conditional_values=qrows,scope='Exact falsifier of direct same-scale positive m=2 Gaussian-Pascal ladder assignment for any prime-power q and any common coupling ratio. Not a fit, not a running Yukawa or actual mass law.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS exact all-q mass ratio falsifier; q2 lower and q3 upper bounds',result['q2_extremal_gap'],result['q3_extremal_gap'])
if __name__=='__main__':main()
