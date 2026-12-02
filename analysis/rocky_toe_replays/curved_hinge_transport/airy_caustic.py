"""Uniform cubic Regge caustic comparator. Real-line oscillatory contour, not full path integral."""
import mpmath as m
m.mp.dps=40
def ray_ai(z):
    # Airy Fourier real-line contour deformed to rays into upper half-plane.
    s=m.exp(m.j*m.pi/6); t=m.exp(5*m.j*m.pi/6)
    def f(w):return m.exp(m.j*(w**3/3+z*w))
    return (s*m.quad(lambda x:f(s*x),[0,1,4,m.inf])
           -t*m.quad(lambda x:f(t*x),[0,1,4,m.inf]))/(2*m.pi)
def solve(a,h):
    z=-a*a/(4*h**(m.mpf(2)/3))
    return 2*m.pi*h**(m.mpf(1)/3)*m.exp(m.j*a**3/(12*h))*ray_ai(z)
for h in map(m.mpf,('1','.125','.015625')):
    for scaled_alpha in map(m.mpf,('0','1','2.9','3.2')):
        a=scaled_alpha*h**(m.mpf(1)/3)
        I=solve(a,h);target=2*m.pi*h**(m.mpf(1)/3)*m.exp(m.j*a**3/(12*h))*m.airyai(-scaled_alpha**2/4)
        assert abs(I-target)<m.mpf('1e-31')
        print('h',m.nstr(h,10),'a/h^(1/3)',m.nstr(scaled_alpha,10),'I/h^(1/3)',m.nstr(I/h**(m.mpf(1)/3),15))
q=2*m.sqrt(-m.airyaizero(1))
assert abs(solve(q,m.mpf(1)))<m.mpf('1e-31')
print('first real-line caustic amplitude zero at |a|/h^(1/3)=',m.nstr(q,20))
