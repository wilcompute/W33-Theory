import json
import numpy as np

def band(p,q,N,sgn):
    angles=2*np.pi*np.arange(N)/N
    u=np.empty((N,N,q),complex)
    energies=np.empty((N,N,q))
    for a,k in enumerate(angles):
        for b,t in enumerate(angles):
            H=np.diag(2*np.cos(2*np.pi*p*np.arange(q)/q+sgn*t)).astype(complex)
            for i in range(q-1): H[i,i+1]=H[i+1,i]=1
            H[q-1,0]=np.exp(1j*k);H[0,q-1]=np.exp(-1j*k)
            e,v=np.linalg.eigh(H);energies[a,b]=e;u[a,b]=v[:,0]
    U=np.einsum('ijk,ijk->ij',u.conj(),np.roll(u,-1,axis=0));V=np.einsum('ijk,ijk->ij',u.conj(),np.roll(u,-1,axis=1))
    min_overlap=min(abs(U).min(),abs(V).min());U/=abs(U);V/=abs(V)
    flux=np.angle(U*np.roll(V,-1,axis=0)*np.roll(U,-1,axis=1).conj()*V.conj())
    return dict(p=p,q=q,grid=N,orientation=sgn,Chern=float(flux.sum()/(2*np.pi)),minimum_sampled_direct_gap=float((energies[:,:,1]-energies[:,:,0]).min()),minimum_overlap=float(min_overlap),maximum_flux=float(abs(flux).max())),energies

def main():
    out=[]
    for p,q in [(2,3),(3,5),(5,8),(8,13),(13,21),(21,34)]:
        for N in [41,81]:
            a,e=band(p,q,N,1);b,f=band(p,q,N,-1)
            residual=float(abs(e-np.roll(f[:,::-1],1,axis=1)).max())
            assert abs(a['Chern']+b['Chern'])<1e-8 and abs(a['Chern']-round(a['Chern']))<1e-8
            assert (p*round(a['Chern'])+1)%q==0
            assert residual<1e-10
            out.append(dict(plus=a,minus=b,mirror_spectrum_residual=residual))
    print(json.dumps(out,indent=2))
if __name__=='__main__': main()
