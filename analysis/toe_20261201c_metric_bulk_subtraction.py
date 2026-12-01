"""Separate local constant-metric regulator response from curvature-dependent heat Hessian."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201c_metric_heat_Hessian.py'
src=f.read_text().split('rows=[]\nfor N in')[0]
src=src.replace('def calc(N,kind):','def calc(N,kind,continuum=False):').replace('z=N*np.expm1(2j*np.pi*np.arange(N)/N)','z=2j*np.pi*np.fft.fftfreq(N)*N if continuum else N*np.expm1(2j*np.pi*np.arange(N)/N)').replace('out=np.zeros(len(T));flat=np.zeros(len(T));cross=0.','out=np.zeros(len(T));flat=np.zeros(len(T));bulk=np.zeros(len(T));cross=0.')
old='for i,t in enumerate(T):\n                out[i]-=t*np.sum(np.exp(-t*la)*traceL2);flat[i]+=16*np.exp(-t*la).sum()'
new='''# Constant metric comparison, average cos²=1/2, same volume normalization.
            F=2*K;F2=F@F
            U=F@da-da@F;U=U+adj(U)
            V=(F2@da+da@F2-2*F@da@F)/2+Kc@da-da@Kc;V=V+adj(V)
            bL=2*inner(Da,V)+inner(U,U);b1=Da@U+U@Da
            for i,t in enumerate(T):
                wt=np.exp(-t*la)
                out[i]-=t*np.sum(wt*traceL2);flat[i]+=16*wt.sum()
                bulk[i]+=np.sum(wt*(-t*bL+t*t*inner(b1,b1)/2))'''
assert old in src;src=src.replace(old,new).replace('for t,v,h in zip(T,flat,out)','for t,v,h in zip(T,flat,out)').replace('return dict(N=N,kind=kind,rows=result)','''for i,r in enumerate(result):
        r['bulk']=float(bulk[i]);r['subtracted_Hessian']=r['Hessian']-r['bulk']
        r['subtracted_ratio']=float((4*np.pi*r['t'])**2*r['subtracted_Hessian']/(32*r['t']*(2*np.pi)**2/12))
    return dict(N=N,kind=kind,continuum=continuum,rows=result)''')
exec(compile(src,str(f),'exec'))
rows=[]
for N,continuum in [(8,False),(12,False),(16,False),(20,False),(20,True)]:
    for kind in ['TT','conformal']:
        r=calc(N,kind,continuum);rows.append(r);print(json.dumps(r),flush=True)
out=dict(rows=rows,scope='Constant-metric local response subtraction using same finite regulator, not a unique renormalization prescription. Continuum symbol control with finite Fourier truncation. Actual metric cochain Hessian; no native W33 dynamical metric or full interacting gravity.')
(root/'data/toe_20261201c_metric_bulk_subtraction.json').write_text(json.dumps(out,indent=2)+'\n')
