"""Pass 12706 (Claude track): the two items of the 12706 reservation that later passes did not cover.
 (1) Real E6 650 + 78: the full superpotential mass matrix (728 x 728 chiral fields) at every F-flat vacuum found on the SM-singlet slice
     (Pass 12705 construction: e6 = derivations of the cubic norm; both 650^3 invariants, tr A^2, 78.78.650, 650.650.78).  Zero modes are
     split into Goldstones ([T, <X>], [T, <A>] for T in e6) and extra massless states, whose SM quantum numbers are read from Casimirs.
 (2) Completion A (MFV tree splitting, Pass 12705): what successful leptogenesis predicts at low energy (Majorana/Dirac phases, m_bb).
 Superseded reservation items (not redone): SO(10) + 54 -> Pass 12717 (45 + 54 B-L vacuum); decision table -> Pass 12718 /
 analysis/TOE_DECISION_TABLE.md; summary page -> the status page of Pass 12739.
usage: py -3 analysis/toe_pass12706_round.py   (~25 min, dominated by the E6 vacuum search)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
t0 = time.time()
# ======================================================================= (1) E6 650 + 78: full mass matrix
SRC = os.path.join(HERE, "toe_pass12705_round.py")
G = {"__file__": SRC}
exec(open(SRC, encoding="utf-8").read().split("rng = np.random.default_rng(12705)")[0], G)
for k in ["d","Eb","X6","A7","n6","n7","grad","opx","opa","qu_test","unbroken","Gc","GL","Yop","herm_basis","least_squares"]: globals()[k]=G[k]

Hall=[]
for i in range(27):
    m=np.zeros((27,27),complex); m[i,i]=1; Hall.append(m)
    for j in range(i+1,27):
        m=np.zeros((27,27),complex); m[i,j]=m[j,i]=1/math.sqrt(2); Hall.append(m)
        m=np.zeros((27,27),complex); m[i,j]=-1j/math.sqrt(2); m[j,i]=1j/math.sqrt(2); Hall.append(m)
Pv=np.array([p.ravel() for p in [np.eye(27)/math.sqrt(27)]+list(Eb)]); Hv=np.array([h.ravel() for h in Hall])
B650=herm_basis(Hv - (Hv @ Pv.conj().T).real @ Pv); assert len(B650)==650, len(B650)
Hb=np.array(list(B650)+list(Eb)); N=len(Hb); HbV=Hb.reshape(N,729)
# orthonormality check
Gram=np.einsum('nab,mba->nm',Hb,Hb); assert np.allclose(Gram,np.eye(N),atol=1e-9)
def trmat(C):
    T=np.einsum('nab,mba->nm',np.einsum('cd,nde->nce',C,Hb),Hb); return ((T+T.T)/2).real
def Jmat(X0):
    Nt=np.einsum('abc,def,cf->abde',d,d,X0,optimize=True); Q=Nt.transpose(0,2,1,3).reshape(729,729)
    return (HbV[:650]@Q@HbV[:650].T).real
SMgen=list(Gc)+[GL[i] for i in (0,1,6)]+[Yop]
def coordact(T):
    C=np.einsum('ab,nbc->nac',T,Hb)-np.einsum('nab,bc->nac',Hb,T); return np.einsum('iab,nba->in',Hb,C)
RSM=[coordact(T) for T in SMgen]

coord=lambda M,lo,hi: np.einsum('nab,ba->n',Hb[lo:hi],M)
def analyse(z,p):
    m1,l1,l2,m2,k1,k2=p; X0=opx(z[:n6]); A0=opa(z[n6:])
    SX=trmat(X0); SA=trmat(A0); J=Jmat(X0); H=np.zeros((N,N))
    H[:650,:650]=2*m1*np.eye(650)+6*l1*SX[:650,:650]+6*l2*J+2*k2*SA[:650,:650]
    H[:650,650:]=2*k1*SA[:650,650:]+2*k2*SX[:650,650:]; H[650:,:650]=H[:650,650:].T
    H[650:,650:]=2*m2*np.eye(78)+2*k1*SX[650:,650:]
    zf=np.concatenate([coord(X0,0,650),coord(A0,650,N)]).real
    # consistency: slice coords reproduce the VEV
    assert np.linalg.norm(np.tensordot(zf[:650],Hb[:650],1)-X0)<1e-9*max(1,np.linalg.norm(X0))
    mass=np.r_[np.full(650,2*m1),np.full(78,2*m2)]; g=(H@zf+mass*zf)/2; gn=float(np.linalg.norm(g)/np.linalg.norm(zf))
    ev,U=np.linalg.eigh(H); a=np.abs(ev); zm=a<1e-7*a.max(); Z=U[:,zm]
    Gs=np.array([np.concatenate([coord(T@X0-X0@T,0,650),coord(T@A0-A0@T,650,N)]) for T in Eb]).T
    ug,sg,_=np.linalg.svd(Gs,full_matrices=False); Gs=ug[:,sg>1e-7*sg.max()]
    gres=float(np.linalg.norm(H@Gs)/np.linalg.norm(H))
    w,V=np.linalg.eigh(Z@Z.T-(Gs@Gs.conj().T)); Bx=V[:,w>0.5]
    nz=np.sort(a[~zm])
    out=dict(grad=gn,zero=int(zm.sum()),gold=int(Gs.shape[1]),extra=int(Bx.shape[1]),gold_res=gres,gap=float(nz[0]/a.max()),
             lowest_rel=[float(x) for x in np.sort(a)[int(zm.sum()):int(zm.sum())+6]/a.max()])
    if Bx.shape[1]:
        R=[Bx.conj().T@r@Bx for r in RSM]
        C3=sum((R[k]/2)@(R[k]/2) for k in range(8)); C2=sum((R[8+k]/2)@(R[8+k]/2) for k in range(3)); Yr=R[11]
        Mx=C3+math.pi*C2+0.37*math.e*Yr; e,Wv=np.linalg.eigh((Mx+Mx.conj().T)/2); labs={}
        for j in range(Wv.shape[1]):
            v=Wv[:,j]; key=f"C3={np.real(v.conj()@C3@v):.3f},C2={np.real(v.conj()@C2@v):.3f},Y6={np.real(v.conj()@Yr@v)*6:+.2f}"
            labs[key]=labs.get(key,0)+1
        out["labels"]=labs
    return out


rng = np.random.default_rng(12706); rows = []
for trial in range(3):
    p = [1.0, rng.uniform(.5, 2), rng.uniform(-2, 2), rng.uniform(.5, 2), rng.uniform(-2, 2), rng.uniform(-2, 2)]
    sols = []
    for _ in range(300):
        r = least_squares(lambda z: grad(z, p), rng.normal(size=n6 + n7) * rng.uniform(0.2, 3), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.linalg.norm(r.fun) < 1e-10 and np.linalg.norm(r.x) > 1e-6:
            key = tuple(np.round(sorted(np.linalg.eigvalsh(opx(r.x[:n6]) + opa(r.x[n6:]))), 5))
            if key not in [q[0] for q in sols]: sols.append((key, r.x))
    print(f"(1) parameter set {trial} {np.round(p, 3).tolist()}: {len(sols)} vacua", flush=True)
    for _, z in sols:
        o = analyse(z, p); o.update(trial=trial, QU_only=qu_test(z[:n6], z[n6:], True) is not None, unbroken=unbroken(z[:n6], z[n6:]))
        rows.append(o)
        print(f"(1)   unbroken {o['unbroken']:2d} {'Q+U-only' if o['QU_only'] else '        '}: zero modes {o['zero']} = {o['gold']} Goldstones + {o['extra']} extra"
              + (f" {o['labels']}" if o['extra'] else "") + f"; |dW|/|v| = {o['grad']:.0e}, gap {o['gap']:.1e}", flush=True)
assert all(r["grad"] < 1e-10 and r["gold_res"] < 1e-10 for r in rows)
assert all(r["gold"] == 78 - r["unbroken"] for r in rows)                        # Goldstone count = dim e6 - dim H everywhere
assert any(r["unbroken"] == 46 and r["extra"] == 0 for r in rows)               # SO(10)xU(1) control: no extras
qu = [r for r in rows if r["QU_only"]]
assert qu and all(r["extra"] == 0 for r in qu)
summ = {}
for r in rows:
    k = f"dim {r['unbroken']}{' Q+U-only' if r['QU_only'] else ''}"; s_ = summ.setdefault(k, dict(n=0, with_extra=0, extra_labels={}))
    s_["n"] += 1; s_["with_extra"] += int(r["extra"] > 0)
    for lab, c in r.get("labels", {}).items(): s_["extra_labels"][lab] = s_["extra_labels"].get(lab, 0) + c
res["e6_650_78_mass_matrix"] = dict(rows=rows, summary=summ, n_QU_only=len(qu), min_gap_QU_only=min(r["gap"] for r in qu),
    note="728 chiral fields (650 + 78, orthonormal Hermitian bases, tr-normalised). At every Q+U-only vacuum the zero modes are exactly the 78 - dim H "
         "Goldstones: no leftover light states, unlike the SO(10) 45+210 vacua of Pass 12705 ((8,1,0)+(1,3,0)). Labels: C3/C2 = SU(3)/SU(2) Casimirs, Y6 = 6Y.")
print(f"(1) {len(rows)} vacua; Q+U-only: {len(qu)}, all with zero extra states (smallest relative mass {res['e6_650_78_mass_matrix']['min_gap_QU_only']:.1e})", flush=True)

# ======================================================================= (2) A: what successful MFV leptogenesis predicts at low energy
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3 = {"math": math, "np": np}
exec(src03.split("V, MSTAR, ETA_OBS")[1].split("def lepto")[0].join(["V, MSTAR, ETA_OBS", ""]), G3)
V, MSTAR, ETA_OBS, m2n, m3n, pmns, kappa, t12, t13 = (G3[k] for k in ("V", "MSTAR", "ETA_OBS", "m2", "m3", "pmns", "kappa", "t12", "t13"))
K = 1 / (16 * math.pi ** 2)
src05 = open(os.path.join(HERE, "toe_pass12705_round.py"), encoding="utf-8").read()
exec("def lepto_mfv" + src05.split("def lepto_mfv")[1].split("M0, YT = ")[0].replace("return 0.96e-2 * abs(", "return 0.96e-2 * ("), globals())
rngA = np.random.default_rng(127061); M0, YT = 1.24e7, 0.0095; RA = []
for _ in range(40000):
    z = complex(rngA.uniform(0, math.pi), rngA.uniform(-1.5, 1.5)); de, al = rngA.uniform(0, 2 * math.pi, 2); xi = rngA.choice([-1, 1])
    c1 = rngA.uniform(-3, 3); c2 = rngA.choice([-1, 1]) * 10 ** rngA.uniform(-0.5, 0.5)
    RA.append((lepto_mfv(M0, 2e16, z, de, al, xi, YT, c1, c2)[0], de, al, z.imag))
RA = np.array(RA); eta = RA[:, 0]
mbb = np.abs(m2n * math.sin(t12) ** 2 * math.cos(t13) ** 2 * np.exp(1j * RA[:, 2]) + m3n * math.sin(t13) ** 2 * np.exp(-2j * RA[:, 1])) * 1e12
pred = {}
for lab, mk in (("prior", np.ones(len(RA), bool)), ("|eta_B| >= obs", np.abs(eta) >= ETA_OBS), ("eta_B >= +obs", eta >= ETA_OBS), ("eta_B <= -obs", eta <= -ETA_OBS)):
    n = int(mk.sum()); fa = float(np.mean(np.cos(RA[mk, 2]) > 0)); fd = float(np.mean(np.cos(RA[mk, 1]) > 0)); fz = float(np.mean(np.abs(RA[mk, 3]) < 0.75))
    pc = [float(x) for x in np.percentile(mbb[mk], [2.5, 50, 97.5])]
    pred[lab] = dict(n=n, frac_cos_alpha_pos=fa, frac_cos_delta_pos=fd, frac_absImz_lt_0p75=fz, sigma_binomial=math.sqrt(0.25 / n), mbb_meV_2p5_50_97p5=pc,
                     alpha_hist6=np.histogram(RA[mk, 2], bins=6, range=(0, 2 * math.pi))[0].tolist(), delta_hist6=np.histogram(RA[mk, 1], bins=6, range=(0, 2 * math.pi))[0].tolist())
    print(f"(2) A {lab:16s}: n = {n:5d}, P(cos alpha > 0) = {fa:.3f}, P(cos delta > 0) = {fd:.3f}, P(|Im z| < 0.75) = {fz:.3f} (binomial +-{math.sqrt(.25 / n):.3f}); "
          f"m_bb 95% {pc[0]:.2f}-{pc[2]:.2f} meV")
ok = pred["|eta_B| >= obs"]
assert ok["frac_cos_alpha_pos"] - 0.5 > 5 * ok["sigma_binomial"] and abs(ok["frac_cos_delta_pos"] - 0.5) < 3 * ok["sigma_binomial"]
assert abs(ok["mbb_meV_2p5_50_97p5"][2] - pred["prior"]["mbb_meV_2p5_50_97p5"][2]) < 0.05
res["A_low_energy"] = dict(scan=pred, sum_mnu_meV=(m2n + m3n) * 1e12, ordering="normal, m1 = 0 (two heavy N)", M0=M0, ytau=YT,
    note="Successful points prefer the Majorana phase alpha near 0 (PMNS convention U diag(1, e^{i alpha/2}, 1)) and |Im z| < 0.75; delta is unconstrained, "
         "so the phase combination in m_bb stays flat: m_bb = 1.4-3.7 meV (generic for NO with m1 = 0), below LEGEND-1000 / nEXO. Sum m_nu = 58.6 meV.")

res["superseded_items"] = {"SO(10) + 54 lifting the octet + triplet": "Pass 12717 (renormalisable 45 + 54 B-L vacuum, 30 Goldstones, rest O(m))",
                           "three-scenario decision table": "Pass 12718, analysis/TOE_DECISION_TABLE.md", "summary page": "Pass 12739 status page (status.json)"}
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12706_round.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12706_round.json ({time.time() - t0:.0f} s)")
