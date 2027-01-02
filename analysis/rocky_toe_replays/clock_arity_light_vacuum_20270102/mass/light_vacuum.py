"""Gauss-neutral light probe in same occupied phase-selecting band."""
import json,math
from pathlib import Path
import numpy as np
import sympy as s
from flux import matrix
from spin_lift import A
from joint_vacuum import sqrtbound,char
HERE=Path(__file__).resolve().parent
def q(x):return s.Rational(x)
def interval_pair(x):return tuple(q(y)for y in x)
def main():
    data=json.loads((HERE/'joint_vacuum.json').read_text())
    F=[interval_pair(r['maximum_interval']) for r in data['all_fillings']]
    J=data['equal_primitive_couplings']
    S8=interval_pair(J['exact_ground_positive_sum_interval'])
    # Need exact entire preferred count-band singular sum and 3 light gaps.
    N=matrix([1,1,-1,1]);f=char(N)
    rr=f.intervals(eps=q('1e-26'));roots=[]
    for (a,b),m in rr:roots.extend([(sqrtbound(a)[0],sqrtbound(b)[1])]*m)
    roots=sorted(roots)
    S9=(sum(a for a,b in roots),sum(b for a,b in roots))
    S11=(S9[0]+sqrtbound(32)[0],S9[1]+sqrtbound(32)[1])
    # Flux-independent upper bound on largest positive sum at filling n=9,11.
    def Fupper(n):
        if n>9:n=18-n
        return F[n][1]
    def Eupper(m):
        if m in (1,5):return q(4)
        return sqrtbound(4*m*(6-m))[1]
    def maxsum(n):
        return max(Fupper(k)+Eupper(n-k)for k in range(max(0,n-6),min(18,n)+1))
    E9max=maxsum(9);E11max=maxsum(11)
    spread_B=3*E9max-2*S8[0]-S11[0]
    assert spread_B<q('2.142')
    defect_gain=E11max-S11[0]
    # Exact count and allocation margins from root cert rather than rounded values
    exact_vals=[]
    for r in data['flux_polynomials']:
        ff=s.Poly(s.sympify(r['poly']))
        iv=[]
        for (a,b),m in ff.intervals(eps=q('1e-24')):
            iv.extend([(sqrtbound(a)[0],sqrtbound(b)[1])]*m)
        iv=sorted(iv,reverse=True)
        ss=sum(b for a,b in iv[:6])
        if r['signs'] not in ([1,1,-1,1],[1,-1,1,1]):exact_vals.append(ss)
    dz=F[6][0]-max(exact_vals)
    da=min(S8[0]-(F[n][1]+Eupper(8-n))for n in (2,3,4,5,7,8))
    assert dz>q('0.03014') and da>q('0.7797')
    # At t=0, uncharged defect cannot change phase; finite fixed FCC t proof.
    # For arbitrary phase E >= (N-3)E8 + 3E9min - zt(3+16N).
    z=q(12);t=q(1)/32768;K=q(3);n0=q(256);threshold=q(1)/50
    margin=(n0-3)*threshold-spread_B-z*t*(3+16*n0)
    assert margin>0 and threshold-16*z*t>0
    # Good phase: same count flux. edge top-two projector Gram defect
    # bounds spectral difference. sqrt-bound above for rigorous positive gap.
    sq2lo,sq2hi=sqrtbound(2)
    delta_bound=sqrtbound(6*sq2hi*threshold)[1]
    lam2lo=2*sq2lo-delta_bound
    lam3hi=-sq2lo+delta_bound
    assert lam3hi<0 and roots[3][0]>4
    gsmall,gmid,glarge=roots[:3]
    gaplo=lam2lo-glarge[1]
    Bspread=2*glarge[1]-gmid[0]-gsmall[0]
    assert gaplo-2*z*t>0
    Dmargin=gaplo-Bspread-z*t*5 # D=1; slope positive thereafter
    dupl=K-Bspread-z*t*3
    assert Dmargin>0 and dupl>0
    # Static finite density check: allow M neutral trions, total8N+3M,
    # hard E=0. For M/N<=1/64, bad phase δ8>=1/50 loses even
    # allowing maximal improvement in each 11-occupied cell.
    density=q(1)/64
    dense_margin_per_cell=(1-density)*threshold-density*defect_gain
    assert dense_margin_per_cell>0
    # At E=0 all local particle counts ≡8 mod3. Strict balancing
    # selects N-1 eight-count cells and one eleven-count cell.
    # Convexity from sorted eigenvalues, verified t0 at common phase.
    dd=np.eye(9)+3*np.sqrt(2)*N
    Hc=np.block([[np.zeros((9,9)),dd],[dd.T,np.zeros((9,9))]])
    H=np.block([[Hc,np.zeros((18,6))],[np.zeros((6,18)),-A]])
    w,U=np.linalg.eigh(H);print('native levels around gap',w[6:13])
    E=np.r_[0,np.cumsum(w)]
    assert E[11]-E[8]>E[8]-E[5] and E[14]-E[11]>E[11]-E[8]
    # Existing flag charge probe: diagonal Choi flag polarization is an
    # exact chiral operator and requires no eigenmode projectors.
    Gamma=np.diag([1.]*9+[-1.]*9+[0.]*6)
    assert np.max(abs(Gamma@H+H@Gamma))<1e-12
    M=U.conj().T@Gamma@U
    low=[]
    for i in (8,9,10):
        j=np.argmin(abs(w+w[i]))
        assert abs(abs(M[j,i])-1)<1e-10
        assert np.max(abs(np.delete(M[:,i],j)))<1e-10
        low.append(dict(occupied_mode=int(i+1),empty_mode=int(j+1),gap=float(w[j]-w[i]),matrix_element=float(abs(M[j,i]))))
    # All unfilled distinct-mode triples: count onsite gap only;
    # gauge hopping identical across triples by relabeling flavor.
    from itertools import combinations
    vals=sorted((sum(w[list(c)]),c)for c in combinations(range(8,24),3))
    assert vals[0][1]==(8,9,10)
    out=dict(cell_levels=w.tolist(),total_cells_min=256,total_count_rule='8N+3',phase_deterioration_threshold='1/50',
             exact_E8_positive_sum=[str(x)for x in S8],exact_E11_positive_sum=[str(x)for x in S11],
             exact_bad_sign_margin=str(dz),exact_allocation_margin=str(da),
             exact_spread_bound=str(spread_B),defect_phase_improvement_bound=float(defect_gain),
             degree_max=12,hopping='1/32768',electric_penalty=3,
             all_phase_exclusion_margin_lower_bound=float(margin),all_phase_margin_slope=float(threshold-16*z*t),
             edge_lambda2_lower=float(lam2lo),edge_lambda3_upper=float(lam3hi),
             Fermi_gap_near_minimum_lower=float(gaplo),spread_gain_upper=float(Bspread),
             background_hole_exclusion_margin_lower=float(Dmargin),duplicate_extra_flavor_exclusion_margin_lower=float(dupl),
             exact_chiral_probe_lines=low,static_E0_finite_trion_density_bound='1/64',static_density_phase_exclusion_margin_per_cell=float(dense_margin_per_cell),neutral_probe_lowest_extra_mode_triple=[9,10,11],
             exact_result='shared optimal count sign + exact MUB, all lowest 8 modes filled in every cell, 3 distinct extra negative light modes; all moving neutral probe transitions preserve charge and kinetic spectrum',
             scope='fixed total number, supplied common phase, co-moving flavor-preserving gauge hopping, graph degree bound, supplied compact Z3 Gauss and electric energy; no independent probe matter label, no physical mass fit')
    (HERE/'light_vacuum.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS exact shared-phase / finite gauge / light-probe theorem',out['all_phase_exclusion_margin_lower_bound'],out['background_hole_exclusion_margin_lower'],low)
if __name__=='__main__':main()
