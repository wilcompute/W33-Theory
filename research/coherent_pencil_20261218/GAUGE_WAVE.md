# Two physical polarizations with an interacting first-class lattice Hamiltonian

This addresses the projector obstruction in [the paired tensor test](LOOP_AND_TENSOR.md). It uses a constrained canonical phase space, supplied spatial geometry and a linearized-gravity kinetic term. Compare [the earlier FCC screen calculation](../../analysis/2026-11-30_FCC_constraint_completion_TT_transfer.md) and [the dual prepotentials](../../analysis/2026-12-02f_dual_prepotential_gravity_exceptional_locality_recovery.md). Here the nonlinear potential is local before reduction. The gauge algebra remains Abelian.

## Construction

At nonzero momentum set $q_i=2\sin(k_i/2)$, $r=q^Tq$, $C v=q\times v$. Use symmetric h,p with the Frobenius canonical metric. In real symbol conventions (suppressing the gradient factor i), write

$$D v=qv^T+vq^T,\quad A=rI-qq^T,\quad R h=C h C^T,\quad M p=p-I\,\mathrm{tr}(p)/2.$$

Impose $D^T p=0$ and $A:h=0$. These generate shifts of h by Dv and p by a multiple of A. Since $A:Dv=0$, all constraint brackets vanish. $RD=0$ and $MA=-qq^T$ give closure under evolution. Use

$$H=\tfrac12(p,Mp)-\tfrac12(h,Rh)+\tfrac{\lambda}{4}\sum_{x,a}(Rh)_{x,a}^4.$$

Here a runs over six real orthonormal components. The componentwise quartic is a cubic-lattice interaction. Multiplication occurs in real space on the corresponding sublattice. Onsite diagonal components and half-offset off-diagonals make the stencil finite range. A derivative along axis i shifts the offset by half a lattice unit on that axis. The sign of each q under reciprocal translation cancels the change in the corresponding staggered phase. The code implements these phases explicitly. R is self-adjoint and the force is $Rh-\lambda R[(Rh)^3]$. Consequently the quartic commutes with all four constraints exactly, even for nonuniform fields. The scalar condition is preserved since $A:Mp=-q^Tpq$ vanishes by the vector conditions.

There are 12 real canonical dimensions per real spatial mode, reduced by eight for four independent first-class constraints and their gauge directions. The physical representative is transverse traceless on both variables. On that screen M is identity and R acts by −r. Both free helicities have $\omega^2=r$. The reduced energy is nonnegative for nonnegative coupling. The quartic couples modes through convolutions and carries two derivatives per field, unlike the Einstein vertex. Its outer R makes the nonlinear force soft at least quadratically in an outgoing soft momentum. No universal Newton coupling follows.

At zero momentum the constraints lose rank. Fix the global homogeneous pair separately to zero, which is dynamically consistent because the force has zero mean. The two-mode count is for nonzero momentum. No microscopic emergence, Lorentz-invariant interacting limit or nonlinear diffeomorphism algebra is demonstrated.

## Checks

Run python gauge_wave.py to reproduce gauge_wave.json. The code checks 511 nonzero modes including Nyquist modes, then tests a symmetric kick-drift-kick update on periodic grids of sides 5, 6, 9 and 12 with coupling .001 and step .05. It compares arbitrarily gauge-shifted initial data, including the induced shift of h under drift, and verifies momentum conservation in the constraint directions. The largest force discrepancy was below 5e-14. This is a one-step equivariance check. Long-time stability at arbitrary amplitude is not implied.
