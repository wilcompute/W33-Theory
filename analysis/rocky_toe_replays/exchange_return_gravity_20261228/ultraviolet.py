from shear import moments,ive,quad,np,json


def integrate(start):
    def parts(t):
        m,v=moments(t)
        z=ive(0,2*t)**4
        return z*np.array([t*t*v*(1-m/2)/6,
                          (t*t*(2*v+4*m*m))*(1-m/2)/12-t*m+.25,
                          m-t*v])
    end=8192
    s=1/(192*np.pi**2)
    a,b,c=np.array([quad(lambda t:parts(t)[i],start,end,epsabs=1e-13,limit=200)[0]
                    for i in range(3)])+np.array([s,-s,0])/end
    return dict(start=start,shear=a,volume=b,ratio=-b/a,homogeneous=c,
                area_prediction_if_EH=4*np.pi*a,
                continuum_area=(4*np.pi*s/start if start else None))


if __name__=='__main__':
    rows=[integrate(x) for x in (0,1,4,16,64,256)]
    assert rows[0]['ratio']<0 and abs(rows[-1]['ratio']-1)<.01
    print(json.dumps(rows,indent=2))
