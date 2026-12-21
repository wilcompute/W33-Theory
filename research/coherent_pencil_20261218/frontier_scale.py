"""Conditional rectangular lowest-level Fourier cost using Eq. 4.25 lengths."""
import numpy as np,json
from frontier_link import X,Z,P,U,pw
def main():
    aspect=1.68236e6/8276.37
    L=sum(pw(U,k)@pw(X,3)@pw(U,-k) for k in range(3))
    Y=(L-L.conj().T)@P/(2j*np.sqrt(3))
    O=(np.eye(12)+pw(Z,6))/2
    assert np.allclose(Y.conj().T@O@Y,2*P/3)
    rows=[]
    for q in [1,3]:
        attenuation=np.exp(-np.pi*aspect*q*q/24)
        rows.append(dict(minimum_odd_y=q,form_factor_ceiling=attenuation,
            minimum_l1_for_unit_link=np.sqrt(2/3)/attenuation))
    print(json.dumps(dict(aspect=aspect,required_odd_block_squared=2/3,rows=rows)))
if __name__=='__main__':main()
