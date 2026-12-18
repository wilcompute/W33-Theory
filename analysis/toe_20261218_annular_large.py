"""Independent stratified fiber quadrature for the sparse 23 source."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from toe_20261218_flag_sources import *
from toe_20261217_ty_balanced import M
from scipy.linalg import null_space
rng=np.random.default_rng(971035)
centers=complexify(data['pts'])[:,1:]
def samples(n):
    for _ in range(n):
        for center in centers:
            z=rng.normal(size=2)+1j*rng.normal(size=2)
            r=rng.uniform(.2**4,.45**4)**.25
            t=np.r_[1,center+r*z/np.linalg.norm(z)]
            x=P@np.prod(t**np.array(data['cubics']),axis=1)
            x/=np.linalg.norm(x)
            row=rng.normal(size=4)+1j*rng.normal(size=4)
            a,b=null_space(np.stack([x@M,row])).T
            for root in np.roots([sum(b**3),3*sum(b*b*a),3*sum(b*a*a),sum(a**3)]):
                y=a+root*b
                y/=np.linalg.norm(y)
                X,Y=null_space(x.conj()[None]),null_space(y.conj()[None])
                J=np.vstack([np.r_[3*x*x@X,np.zeros(3)],np.r_[np.zeros(3),3*y*y@Y],np.r_[X.T@M@y,x@M@Y]])
                D=null_space(J)
                yield x,y,X@D[:3],Y@D[3:]
def run():
    x,y,U,V=map(np.array,zip(*samples(3000)))
    G=dagger(U)@U
    chamber=np.array(read('20261217_chamber_charges')['geometry']['chamber'])
    forms=[]
    for j,surf in enumerate([ctx['X'],ctx['Y']]):
        dirs=[-np.ones(3)]
        images=[G if j==0 else np.eye(3)-G]
        for i in (1,2):
            c=dirs[0]+(np.sign(chamber[j*3+i]-chamber[j*3]) or 1)*np.eye(3)[i]
            dirs.append(c)
            images.append(pull(surf,c,[x,y][j],[U,V][j]))
        forms.extend(np.einsum('ij,jnab->inab',np.linalg.inv(dirs),images))
    g=np.einsum('j,jnab->nab',chamber,forms)
    T,J,lam=inverse(x,U)
    weight=(.45**4-.2**4)*np.linalg.det(g).real/np.linalg.det(J@dagger(J)).real
    a,B=sources(x,U,y,V,True)
    old=np.load(Path(__file__).with_name('toe_20261218_flag_sources.npz'))
    m=abs(np.c_[old['x'][:,:3],old['y'][:,:3]])**2
    mean=np.average(m[:6750],axis=0,weights=np.linalg.det(old['g'][:6750]).real)
    f=read('20261218_diagonal_flag')
    u=(abs(np.c_[x[:,:3],y[:,:3]])**2-mean)@f['coeff']
    w=weight*np.exp(u[:,1]-u[:,2])*f['history'][-1]['scale'][1]/f['volume']
    L=dagger(np.linalg.cholesky(np.linalg.inv(g)))*np.sqrt(w[:,None,None])
    b=(L@a[:,1,:,None])[:,:,0]
    C=L@B[:,:,0,:].transpose(0,2,1)
    tr=np.arange(len(x))<len(x)//2
    def report(c):
        E=np.sum(abs(b+C[:,:,:len(c)]@c)**2,axis=1)
        block=E.reshape(-1,18).mean(1)[1500:]
        return dict(train=E[tr].mean(),test=block.mean(),se=block.std(ddof=1)/np.sqrt(len(block)),ess=block.sum()**2/(block@block))
    rows=[report(np.zeros(1))]
    for col in (1,3,6):
        coeff=complexify(read('20261218_offdiag_flag')[col-1]['coeff'])
        fit=np.linalg.lstsq(C[tr,:,:col].reshape(-1,col),-b[tr].ravel(),rcond=1e-10)[0]
        rows.append(dict(n=col,previous=report(coeff),refit=report(fit),coeff=np.stack([fit.real,fit.imag],1).tolist()))
    print(rows[0],rows[-1]['refit'])
    return dict(points=len(x),annulus_volume=weight.mean(),results=rows)
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
