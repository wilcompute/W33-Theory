"""Higher weak-electric perturbation coefficients on isolated native vertex stars.
Other electric edges are turned off. Not the full-graph higher coefficients."""
import numpy as np,itertools as it,json
from toe_20261215_depth_and_exchange import graph,depth
def coeff(N,counts,charge,max_order):
    d=len(counts);shape=(N,)*(d-1);inds=np.indices(shape)
    coords=list(inds)+[np.zeros(shape,dtype=int)]
    B=np.zeros(shape)
    for i,j in it.combinations(range(d),2):
        B+=N*N*counts[i,j]*(1-np.cos(2*np.pi*(coords[i]-coords[j])/N))
    zero=(0,)*(d-1);assert np.count_nonzero(B<1e-9)==1
    B[zero]=1.
    # Electric coefficient of cent_N(n)^2/2, normalized by N².
    h=(N-1)//2;f0=h*(h+1)/6/N**2
    def V(a):
        b=f0*d*a
        for k in range(1,N):
            fk=(-1)**k*np.cos(np.pi*k/N)/(4*N*N*np.sin(np.pi*k/N)**2)
            for j in range(d):
                phase=np.exp(2j*np.pi*k*charge/N) if j==0 else 1
                shifted=np.roll(a,k,axis=j) if j<d-1 else np.roll(a,(-k,)*(d-1),axis=tuple(range(d-1)))
                b=b+fk*phase*shifted
        return b
    psi=[np.zeros(shape,complex)];psi[0][zero]=1.
    es=[0.]
    for n in range(1,max_order+1):
        u=V(psi[-1]);en=u[zero];assert abs(en.imag)<1e-12
        es.append(en.real)
        v=-u
        for k in range(1,n+1):v=v+es[k]*psi[n-k]
        v=v/B;v[zero]=0
        psi.append(v)
    return np.array(es)*N**2
def main():
    E,marked,adj,L=graph();rows=[]
    for d in [3,4]:
        v=next(v for v,q in enumerate(adj) if len(q)==d);s=sorted(i for b,i in adj[v]);counts=np.zeros((d,d),int)
        for i,j in it.combinations(range(d),2):counts[i,j]=counts[j,i]=np.count_nonzero((L[:,s[i]]!=0)&(L[:,s[j]]!=0))
        assert all(np.count_nonzero(L[:,s],axis=1)<=2)
        order_sum=0.
        for perm in it.permutations(range(d)):
            val=1.;st=set()
            for j in perm[:-1]:
                st.add(j);val/=sum(counts[a,b] for a in st for b in set(range(d))-st)
            order_sum+=val
        for N in [3,9,27]:
            a=coeff(N,counts,0,d+2);b=coeff(N,counts,1,d+2);delta=b-a
            assert np.max(abs(delta[:d]))<1e-11
            k=np.arange(1,(N+1)//2,dtype=float);mult=np.sum(2*(-1.)**(d*(k+1))*np.cos(np.pi*k/N)**d/(4**d*2**(d-2)*(N*np.sin(np.pi*k/N))**(4*d-4)))
            expect=order_sum*mult
            assert abs(delta[d]-expect)<max(1e-20,abs(expect)*1e-5),(d,N,delta[d],expect)
            rows.append({'degree':d,'vertex':v,'N':N,'coeff_x_2d_minus1':float(delta[d]),'next_coeff_x_2d_plus1':float(delta[d+1]),'next2_coeff_x_2d_plus3':float(delta[d+2]),'leading_formula':float(expect),'order_sum':float(order_sum)})
    return {'rows':rows,'scope':'isolated-star electric Hamiltonian in quotient Fourier coordinates, full native octagon magnetic weights; all other electric edges off; floating point'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
