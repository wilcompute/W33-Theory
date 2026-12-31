# Gauge correction as a representation-space operation: exact screening distances and force staircase

## What the three groups actually do

A gauge choice is a redundancy in a local frame, not an error one should physically repair. The invariant content of local Gauss's law is that matter and incident electric flux fuse to a singlet. A nontrivial external charge is a representation label, not an unknown unitary error on a code. A physically possible correction can instead transfer that charge into screening matter and residual flux. This is a constrained tensor-product operation and can have an energy cost. The following comparator makes the distinction quantitative for SU(3) x SU(2) x U(1).

Use labels R=(p,q,j,y), p,q SU(3) Dynkin indices, j twice SU(2) spin, y=6Y integer hypercharge. The combined central syndrome is
z(R)=2(p-q)+3j+y mod 6.
The element (omega I3,-I2,exp(i pi/3)) acts by exp(i pi z/3). For a direct product gauge group all six classes can label external test representations; for the Z6 quotient only zero is an allowed local representation. All supplied SM Weyl multiplets and the Higgs are neutral under this element. This is the familiar SM global-group ambiguity, not a prediction of the quotient.

Use standard fundamental tensor rules:
(p,q) x 3=(p+1,q)+(p-1,q+1)+(p,q-1), omitting negative labels; conjugate for 3bar. SU2 j x 1=(j+1)+(j-1), dropping negative j. Adjoint multiplication follows 8=3 x 3bar - 1. All edges of the resulting fusion graph are reversible when antiparticles included. Each particle addition counts one unit of local correction cost, independent of its supplied mass.

## Exact adjoint-only correction distance

In the adjoint-only comparator the separate labels p-q mod3, j mod2 and y are conserved. A complete singlet recovery is impossible unless all three vanish. If they vanish the exact minimum number of adjoint insertions is
 n_adj=max(2p+q,p+2q)/3 + j/2.
Proof: every SU3 adjoint changes either 2p+q or p+2q by at most 3, while every SU2 adjoint changes j by at most 2; distinct species each act on only one factor. The lower bounds add. Subtract (1,1) until one Dynkin index vanishes; remaining index is a multiple of 3, and each block of 3 is removed in two steps (3,0)->(1,1)->(0,0) with translated valid indices, or conjugate. Then decrease j by 2 until zero. Exact BFS checks 516 labels with p,q<=15, even j<=10, 1,661 visited labels and 13,140 edges. This is a group-theoretic correction obstruction, not yet energetic confinement.

## Turning on the actual SM matter representation list

The allowed insertion list is Q=(3,2,1), u^c=(3bar,1,-4), d^c=(3bar,1,2), L=(1,2,-3), e^c=(1,1,6), H=(1,2,3), and conjugates; the last coordinate is y. Include their usual group-theoretic spin/charge labels only, not their physical statistics as a constraint on a coincident cloud. Excitations can be in distinct slots. Every orbit has fixed z, and this is the *complete* obstruction.

Proof of sufficiency to manufacture any neutral label R from vacuum: choose p copies of conjugate d^c (color 3, y=-2), q copies of d^c (3bar,y=2), and j copies of H (doublet,y=3), selecting the highest-weight product branch. Correct residual hypercharge with |(y+2p-2q-3j)/6| insertions of e^c or conjugate. This is integer exactly when z=0. Thus the minimum number is at most p+q+j+|(y+2p-2q-3j)/6|. For arbitrary R,S of equal z, every irrep constituent T of R* x S has zero z. Frobenius reciprocity says S occurs in R x T, so manufacture T and append it through a chain of allowed multiplet insertions. All six orbits are proved connected separately. The finite census from vacuum to depth12 contains 13,013 labels and 284,516 directed edge instances, verifies 730 constructive-bound cases, largest minimal depth 8 in this tested window.

The Z6 test is therefore not just a congruence selection rule: it is the exact reversible representation-space connectivity invariant for this supplied insertion set. A color-only source (3,1,0) has z=2 and cannot be fully screened; a quark-like (3,2,1) has z=0 and can be screened in one antifundamental insertion. The distinction arises from the global product representation, not color alone.

## Static electric-limit model and exact force

Consider an interval length L with opposite external representations R,R* and identical conjugate screening clouds at its two ends. Supply electric Hamiltonian with energy per length C(S)=a C2_SU3(S)+b C2_SU2(S)+c y^2 for residual flux S, all a,b,c positive. Each excitation in an endpoint screening cloud costs one energy unit. No matter kinetic term, cloud mixing or transverse dynamics is supplied. Restrict to a uniform intervening flux and endpoint clouds. The exact variational minimum within this comparator is
 V_R(L)=min_{S reachable} [2 d(R,S)+L C(S)].
This follows directly from representation flux Gauss compatibility at the endpoints and diagonal energy. Thus force magnitude dV/dL is the slope of the active line away from crossing points. V is monotonic and concave; the force decreases in discrete steps. No derivative force is implied by Gauss consistency alone: weights and cloud mass are supplied.

The complete asymptotic slope in sector z is found by a finite exact minimization: restrict triality 0,1,2 respectively to (0,0),(1,0),(0,1), since the Casimir (p^2+q^2+pq+3p+3q)/3 is minimized there; weak parity respectively j=0,1 since j(j+2)/4 increases; hypercharge representative with |y|<=3 since any other value differs by 6. Sector z=0 always yields zero and eventually string breaking. Nonzero z positive in direct-product model. A finite BFS to depth8 from each of eight source labels reaches the analytic minimum for each of three sets of electric weights. The finite envelope is global for these examples because every path requiring >8 insertions costs more at intercept and has slope at least that of the reachable minimal-tension representation. All slopes/intersections are exact fractions.

Example at a=b=1,c=1/24: source (p,q,j,y)=(3,0,2,0) force slopes 8 -> 33/8 -> 3/2 -> 0 at L=16/31,16/21,4/3. Source (2,2,0,0): slopes 8 ->3 ->0 at 4/5,4/3. Source pure color (1,0,0,0): slopes 4/3 ->1/6 at L=12/7, remaining flux purely Abelian y=2. For a=b=1/10,c=1 a pure y=1 source instead moves to a conjugate color fundamental and weak doublet with y=0, residual slope 5/24, at L=48/19. Thus the same conserved syndrome can move between color, weak and Abelian flux depending on energy. This is not a prediction of unified physical couplings from group structure; it is an example of why a Gauss-law code is insufficient without a dynamical metric and Hamiltonian.

## Sources and limits

The established exact 2D pure Yang-Mills heat-kernel Casimir scaling result is discussed in https://doi.org/10.1103/PhysRevD.104.065003; the representation-frame and quantum information distinction is surveyed in https://arxiv.org/abs/quant-ph/0610030. The new calculation here concerns a supplied endpoint-cloud electric comparator, not an exact dynamical gauge-matter Yang-Mills theory nor 3+1 QCD. In particular pure Yang-Mills in 1+1 has no propagating gluons, so the adjoint insertion model must be supplied explicitly, and actual screening in 3+1 depends on field dynamics, confinement, matter masses, Higgs vacuum, running coupling and global gauge group. No arbitrary quantum error recovery or charge evaporation is asserted.

Repository searches for adjoint screening, N-ality, gauge code and Casimir string identified 2026-12-11 E8/FCC coupled tetrahedra and modular transport strip static screening, PASS11088 baryonic hidden condensates and Part DCCLXXVIII gauge codec. Those are complementary: the present calculation uses full SU3/SU2 highest-weight tensor edges, exact adjoint correction distance, the SM matter representation connectivity proof and rational lower force envelopes. Reproduce with python gauge.py > gauge.json (standard library).
