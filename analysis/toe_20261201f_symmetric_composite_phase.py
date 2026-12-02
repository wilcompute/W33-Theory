"""Second-order common fractional phase error cancellation, logical projector model."""
import numpy as np
import json

def calculate(d, e, order):
    a=1/d; theta=2*np.pi*a
    I=np.eye(d,dtype=complex); P=np.diag([1]+[0]*(d-1))
    n=order
    w=np.full(d,(1+a/(n*d))/d)
    w[0]=(1-(d-1)*a/(n*d))/d
    ps=[]
    for j in range(d):
        v=np.sqrt(w)*np.exp(2j*np.pi*j*np.arange(d)/d)
        ps.append(np.outer(v,v.conj()))
    assert np.linalg.norm(n*sum(ps)+a*P-(n+a/d)*I)<1e-12
    seq=ps if n==1 else ps+ps[::-1]
    C=I.copy()
    for p in seq:
        C=(I+np.expm1(2j*np.pi*e)*p)@C
    U=(I+np.expm1(1j*theta*(1+e))*P)@C
    ideal=I+np.expm1(1j*theta)*P
    error=float(np.linalg.norm(U*np.exp(-2j*np.pi*e*(n+a/d))-ideal,2))
    return error

def main():
    rows=[]
    for d in (2,3,5,7,11):
        values=[]
        for e in (.01,.001,.0001):
            values.append(dict(e=e,first=calculate(d,e,1),second=calculate(d,e,2)))
        for j in (0,1):
            assert 90<values[j]['first']/values[j+1]['first']<110
            assert 900<values[j]['second']/values[j+1]['second']<1100
        rows.append(dict(d=d,values=values))
    print(json.dumps(rows,indent=2))
if __name__=='__main__': main()
