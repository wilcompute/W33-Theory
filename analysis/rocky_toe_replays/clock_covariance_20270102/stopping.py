"""Exact static positivity via geometric walks, no compact support."""
from pathlib import Path
import numpy as np,json,sympy as s
p=Path(__file__).parent
x,y,z,t=s.symbols("x y z t")
U=x+y+z;V=1/x+1/y+1/z;D=x*y*z
B=s.Rational(3,2)*(1+D)-(U+D*V)/4
F=3/(6-U);G=3/(6-V)
assert s.cancel(B*F*G-s.Rational(3,4)*(G+D*F))==0
assert s.cancel(1/(F*G)-(6-U)*(6-V)/9)==0
gen=(1/(2-t))**2
assert s.diff(gen,t).subs(t,1)==2
# Periodic real space test on basis impulse
rows=[]
for L in [4,5,8,11,16,21]:
    a=np.exp(2j*np.pi*np.arange(L)/L)
    S=a[:,None,None]+a[None,:,None]+a[None,None,:]
    H=3/(6-S)
    W=H*H.conj()
    w=np.fft.fftn(W).real/L**3
    g=np.fft.fftn(H).real/L**3
    v=np.fft.fftn(H.conj()).real/L**3
    d=lambda a:np.roll(a,(1,1,1),(0,1,2))
    R=1.5*(w+d(w))-sum(np.roll(w,1,i)+np.roll(d(w),-1,i) for i in range(3))/4
    err=float(np.max(abs(R-.75*(v+d(g)))))
    assert R.min()>-1e-14 and err<1e-13 and W.real.min()>=1/9-1e-13
    rows.append([L,float(W.real.min()),err])
# temporal response if each random step uses one tick
delay=s.factor(B*9/((6-t*U)*(6-t*V))-s.Rational(9,4)*(1/(6-t*V)+D/(6-t*U)))
assert s.cancel(delay.subs(t,1))==0 and delay.subs(t,0)!=0
out=dict(symbol=str(B),delay_error=str(delay),checks=rows,tail_over_10=13/4096)
print(rows)
(p/'stopping.json').write_text(json.dumps(out,indent=1)+'\n')
