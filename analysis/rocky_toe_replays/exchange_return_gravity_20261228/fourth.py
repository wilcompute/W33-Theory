"""Extract fourth-order coefficients with lattice sine corrections retained."""
from shear import moments,ive,np,json


def data(t):
    m,v=moments(t)
    b=1-m/2
    # Expand I0(2t sqrt(1-y(1-y)Q)) through Q^2
    # Q=4sin^2(q/2). int y(1-y)=1/6 and int y^2(1-y)^2=1/30.
    j1=-t*b/6
    j2=(t*t-t*b)/60
    u=2*t*t*v
    w=u+4*t*t*m*m
    shear=u*(j2-j1/12)
    vol=w*j2+2*t*t*m*j1+t*t/4-(w*j1+2*t*t*m-t/2)/12
    return dict(t=t,shear=shear/t**2,volume=vol/t**2,ratio=vol/shear)

rows=[data(t) for t in [1,4,16,64,256,1024,4096]]
assert abs(rows[-1]['ratio']-7)<.01
print(json.dumps(rows,indent=2))
