import math,json
d={"MU":[522930046384.6011,275444720356032.6,145085933570955680],"MD":[13530631913.393019,1111910220601.5708,21819481905999.1],"MDelta":[2202223901.9402127,244703848978.83795,52220970404949.83],"link":{"Y":62.83185307179586,"a2":46,"a3":45},"rows":{"Standard Model only (control)":{"scale":15291577809522240,"at":[62.83185307179586,46.16154614053416,45.04358244690261],"at3e16":[62.098952459135376,46.501183009815854,45.794358684262136]},"left-right, no partners":{"scale":None,"at":None,"at3e16":[73.58399787742857,46.501183009815854,45.794358684262136]},"left-right + fitted partners":{"scale":305383161332714.8,"at":[62.83185307179589,37.843442842168386,34.25654350044898],"at3e16":[47.5402081369316,30.90744474173924,30.119281475631592]}}}
vp=1e12; tw=2*math.pi
A2=4*math.pi/.55157**2; A3=4*math.pi/.6052**2
partners=[(m,16/3,16/3) for m in d['MU']]+[(m,0,2/3) for m in d['MD']]+[(m,2/3,0) for m in d['MDelta']]
assert any(m<=vp and b2>=16/3 for m,b2,b3 in partners)
slope_max=(19/6-16/3)/tw
def vals(mu):
 a2=A2+19/6/tw*math.log(mu/vp);a3=A3+7/tw*math.log(mu/vp)
 for m,b2,b3 in partners:
  x=max(0,math.log(mu/max(m,vp)));a2-=b2/tw*x;a3-=b3/tw*x
 return a2,a3
assert A2<46 and slope_max<0
# With all fitted partners, a stronger left-right lower scale fails already in SU(2)
# before considering any other gauge factor or adding positive-beta matter.
mu_need=f"{vp*math.exp((46-A2)*tw/(19/6)):.9g}"
rows=[dict(scale=t,A2=vals(t)[0],A3=vals(t)[1],missing_A2=46-vals(t)[0]) for t in [vp,3e14,3e16,2.435e18,1.221e19]]
print(json.dumps(dict(A2_at_vp=A2,max_derivative_log_mu=slope_max,baseline_first_scale_A2_46=mu_need,rows=rows),indent=2))
