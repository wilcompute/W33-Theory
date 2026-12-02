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


def full_cz(e,n):
    d=3; a=1/3; theta=2*np.pi*a; w=np.exp(2j*np.pi/3)
    I=np.eye(3,dtype=complex); P=np.diag([1,0,0]); L=np.diag([1,w,w])
    target=np.diag([w**(j*k) for j in range(3) for k in range(3)])
    C=I.copy()
    if n:
        p=np.full(d,(1+a/(n*d))/d); p[0]=(1-(d-1)*a/(n*d))/d
        ps=[np.outer(v,v.conj()) for j in range(d)
            for v in [np.sqrt(p)*w**(j*np.arange(d))]]
        for z in (ps if n==1 else ps+ps[::-1]):
            C=(I+np.expm1(2j*np.pi*e)*z)@C
    B=(I+np.expm1(1j*theta*(1+e))*P)@C
    G=np.zeros((9,9),complex)
    for j in range(3):
        S=np.roll(I,-j,axis=0)
        G[3*j:3*j+3,3*j:3*j+3]=S@B@S.conj().T
    U=w**2*np.kron(L,L)@G
    V=target.conj().T@U
    error=float(np.linalg.norm(V*np.exp(-1j*np.angle(np.trace(V)))-np.eye(9),2))
    eig=np.linalg.eigvals(V)
    infidelity=float(sum(abs(eig[i]-eig[j])**2 for i in range(9) for j in range(i))/90)
    return dict(order=n,error=error,infidelity=infidelity)
def verify_cz():
    rows=[dict(e=e,results=[full_cz(e,n) for n in (0,1,2)]) for e in (.01,.001,.0001)]
    for j in (0,1):
        for n in (0,1,2):
            ratio=rows[j]['results'][n]['infidelity']/rows[j+1]['results'][n]['infidelity']
            assert .9*10**(2*n+2)<ratio<1.1*10**(2*n+2)
    assert full_cz(0,2)['error']<1e-12
    print(json.dumps(rows,indent=2))
if __name__=='__main__':
    main()
    verify_cz()
