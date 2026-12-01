"""Gauge-singlet tree seesaw for the actual E6 light-Higgs solution, plus tuning sensitivity."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201c_light_Higgs_SM_Yukawa.py'
exec(compile(f.read_text().split('out=dict(rows=rows,chosen=row')[0],str(f),'exec'))
# Neutral heavy mediators N_{i,a}, W= M_N N^2/2 + y_N N (M_i Hbar_a).
# Eliminating N yields -y_N²/(2 M_N)*(M_i Hbar_a)². Assign two nonzero effective singlet masses.
M0=M.copy();ms=[1.,2.];Yuk=[]
for i in range(3):
    k=i//2;part=slice(sl(3+2*k).start-81,sl(3+2*k).stop-81)
    hv=Higgs[1][part];Yu=np.einsum('a,aij->ij',hv,H)*x[k]
    old=M0[sl(i),sl(i)];ids=np.where(np.linalg.norm(old,axis=0)<1e-9)[0]
    neutral=ids[abs(em[ids])<1e-8];assert len(neutral)==3 and 10 in neutral and 11 in neutral
    nu=next(j for j in neutral if j not in [10,11]);dd=Yu[nu,[10,11]]
    for a,mn in enumerate(ms):M[sl(i),sl(i)]+=mn*np.outer(h[a],h[a])
    vv=[]
    for v in [1e-1,1e-2,1e-3,1e-4]:
        Q=(M[sl(i),sl(i)]+v*Yu)[np.ix_([nu,10,11],[nu,10,11])]
        small=float(min(np.linalg.svd(Q,compute_uv=False)));pred=float(abs(np.sum(dd*dd/np.array(ms)))*v*v)
        vv.append(dict(vev=v,light_mass=small,seesaw=pred,relative_error=abs(small-pred)/pred))
    Yuk.append(dict(family=i,neutrino_index=int(nu),dirac_abs=abs(dd).tolist(),seesaw_coeff=float(abs(np.sum(dd*dd/np.array(ms)))),rows=vv))
assert np.max(abs(M@V))<1e-8
F0=M.conj().T@M;Freal=np.block([[F0.real,-F0.imag],[F0.imag,F0.real]])
B=np.r_[V.real,V.imag].T*np.sqrt(2);e=np.linalg.eigvalsh(Freal+B.T@B)
assert sum(e<-1e-8)==0 and sum(abs(e)<1e-8)==164
# 45 chiral matter +4 Higgs after 6 singlet mass terms; 66 gauge Goldstones.
D=portal(0,np.eye(27));Fh=F
sens=np.linalg.svd(Fh.T@D[81:,81:]@Fh,compute_uv=False)
tuning=[]
for eps0 in [1e-2,1e-3,1e-4,1e-5]:
    Hs=(M+eps0*D)[81:,81:];Q=Z.T@Hs@Z
    ss=np.sort(np.linalg.svd(Q,compute_uv=False))
    tuning.append(dict(detuning=eps0,light_masses=ss[:4].tolist(),next_mass=float(ss[4])))
out=dict(neutrinos=Yuk,positive=int(sum(e>1e-8)),zero=int(sum(abs(e)<1e-8)),negative=int(sum(e<-1e-8)),massless_chiral_after_gauge=49,portal_sensitivity=sens.tolist(),tuning=tuning,scope='Tree singlet mediation of two SM-neutral matter components per family; effective Majorana masses supplied. Actual signed cubic neutral Higgs Dirac coupling gives finite seesaw coefficient. No naturalness, physical neutrino prediction, flavor mixing, or complete UV completion. Real Hessian before EW breaking; 45 matter plus four Higgs massless modulo gauge.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201c_singlet_seesaw.json').write_text(json.dumps(out,indent=2)+'\n')
