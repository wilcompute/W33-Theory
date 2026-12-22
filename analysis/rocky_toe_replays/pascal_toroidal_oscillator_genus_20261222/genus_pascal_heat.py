import math,json
import mpmath as mp
mp.mp.dps=80
phi=(1+mp.sqrt(5))/2;a=mp.log(phi)
allowed=lambda n:n%12 in (0,3,4,7)
row=[]
for n in (4,7,12,15,16,19,24,27,28,40):
 E=math.comb(n,2);F=2*E//3;g=(n-3)*(n-4)//12;M=math.comb(n,3)-F
 assert allowed(n) and 3*F==2*E and n-E+F==2-2*g
 assert math.comb(n-3,2)==6*g and (2*n-7)**2==48*g+1
 row.append(dict(n=n,ordinary_row_1=n,ordinary_row_2=E,ordinary_row_3=math.comb(n,3),actual_F=F,missing=M,genus=g,shifted_row=math.comb(n-3,2),rotor=2*n-7))
out=[]
for t0 in ['.2','.1','.05','.02','.01','.005','.001']:
 t=mp.mpf(t0)
 # weighted saddle center 3.5+6log(phi)/t; take ample 25 Gaussian widths.
 maxn=int(4+6*a/t+25*mp.sqrt(12/t))
 z=mp.mpf(0);f=mp.mpf(0);weightedG=mp.mpf(0)
 for n in range(4,maxn+1):
  if not allowed(n):continue
  g=(n-3)*(n-4)//12;w=mp.exp(-t*g)
  z+=w;F=(phi**n-(-1/phi)**n)/mp.sqrt(5);f+=F*w;weightedG+=F*w*g
 zn=mp.sqrt(mp.pi/(3*t))
 theta=mp.exp(t/48)*mp.sqrt(48*mp.pi/t)/48*sum((2*mp.cos(mp.pi*k/12)+2*mp.cos(7*mp.pi*k/12))*mp.exp(-mp.pi**2*k*k/(12*t)) for k in range(-30,31))
 assert abs(z-theta)/z<mp.mpf('1e-60')
 fn=(mp.sqrt(12*mp.pi/t)/3)*phi**mp.mpf('3.5')/mp.sqrt(5)*mp.exp(t/48+3*a*a/t)
 out.append(dict(t=t0,unweighted_ratio=float(z/zn),fib_weighted_ratio=float(f/fn),poisson_relative_error=float(abs(z-theta)/z),mean_genus=float(weightedG/f),predicted_mean=float(3*a*a/t**2+1/(2*t)-1/48),truncation=maxn))
# Pascal F_n=∑ C(n−1-k,k), establish exact identity and residue filtered recurrence
fibs=[0,1]
for n in range(2,130):fibs.append(sum(fibs[-2:]))
assert all(fibs[n]==sum(math.comb(n-1-k,k) for k in range((n-1)//2+1)) for n in range(1,130))
assert all(fibs[n+24]-322*fibs[n+12]+fibs[n]==0 for n in range(1,106))
print(json.dumps(dict(rows=row,heat_controls=out,fibonacci_checks=129,recurrence="F[n+24] - 322 F[n+12] + F[n] = 0"),indent=2))
