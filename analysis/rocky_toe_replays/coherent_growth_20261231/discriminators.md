# Geometry, curvature and matter checks

## The syndrome has a W(3,3) geometry if it supports coherent Weyl operations

A six- or seven-spoke block uses the two check coordinates a in F3^2. Retaining them as a nine-state register, introduce translations X(u) and characters Z(v). Their commutator is determined by the nondegenerate alternating form on (u,v) in F3^4. The 80 nonidentity Weyl labels project in pairs to 40 points. Two independent commuting labels span a maximal isotropic plane, giving 40 lines of four points each. geometry.py explicitly checks the incidence and unique-neighbor axioms. The symplectic Pauli correspondence is established mathematics. This supplies a place in the decoder for that geometry. Classical syndrome bits alone do not force access to coherent translations.

The 40 commuting bases split by the size of the translation orbit on a basis eigenvector. There is one point-supported computational basis, 12 with supports on triples and 27 with full support. Inversion sends every Weyl label to its negative and fixes every projective point. Thus an incidence-only comparison loses this sign.

There is a finer operational distinction. Test whether a labeled outcome has support meeting the plus syndrome set and missing the minus set. This is an unambiguous plus witness when the source is full rank on its indicated support. At seven spokes, 24 of the 28 sets containing zero allow precisely the computational context to flag the sign. Four allow none. At six spokes, 48 of 56 allow only the computational context. The other eight have a missing affine line, allowing four contexts. The chosen labeling uses the one-context case. Coherent restriction to a smaller input support can change this readout test.

## Direct geometry variation and failed spontaneous alignment

Use conductance exp(z_e)=length_e^(-2) and fixed phases. Write M=I+B* diag(exp z) B for edge incidence B. Let K=diag(exp(z/2)) B M^(-1) B* diag(exp(z/2)). Differentiation of log det M gives

    gradient_e = K_ee
    Hessian_ef = delta_ef K_ee - |K_ef|^2.

At unit lengths with two twisted links on the grown torus, central differences agree with the directional first and second derivatives to better than 1e-5 and 1e-4. The result couples distinct lengths. In a flat regular tetrahedron subdivided from one interior point, moving it by .15 circumradii along a coordinate axis changes the action by about .002355 even though there is no interior Regge curvature. Therefore this raw action is sensitive to a flat subdivision choice. It cannot simply be equated with a triangulation-independent Einstein action. No universal matter coupling follows.

For each nonreference spoke of each of two consecutive blocks, twist that pair by plus or minus one unit and hold other links fixed. Set J=(log det M_opposite - log det M_equal)/2. With the lower-log-determinant convention, 25 of 30 pairs favor equal signs. Five favor opposite signs, with the largest absolute shifts in the latter group. Averaging independently over unrestricted phase coordinates kills the preference exactly by the bijection x -> -x. This holds for either determinant sign. The comparator in alignment.md is an additional interaction.

## Family charges and a conditional rank test

Follow [the earlier charge assumptions](../record_flux_20261231/matter.md), [the E6 charge table](https://arxiv.org/abs/0911.2939) and [the discrete anomaly test](https://arxiv.org/abs/1808.02881). All symbols below are left-handed SU(5) multiplets. Scalar charges used later are extra inputs. The fields T,F,N,U,D,S denote 10, conjugate 5, 1, 5, conjugate 5, 1 of a 27. The two integer charge rows in that order are

    psi = (1,1,1,-2,-2,4)
    chi = (-1,3,-5,2,-2,0).

A diagonal ordinary Z3 charge preserving TTU, TFD, FNU and UDS satisfies U=T, D=N=-T-F, S=F modulo three. The nine assignments coincide with all linear combinations of the two rows modulo three. This is a check of the specified diagonal selection rules. A single common E6 transformation acts the same way on identical copies. Assigning different generators to different families requires additional family structure and restricts cross-family couplings.

For each assignment the complete 27 passes the pure Spin x Z3 cubic and linear tests and the ordinary SU(5) instanton congruence. For selected light subsets the recorded minima apply only to identical copies with no inflow. A uniform nonzero charged 15 requires multiples of three but forces a charged N in the full cubic. An unbroken mass for U paired with either conjugate 5 would then fail within a uniform family. This obstructs the simple generation argument.

Allow independent charges on three copies and arbitrary intercopy invariant masses pairing each U with an oppositely charged conjugate 5. Multiset matching is necessary and sufficient for some full-rank rectangular mass with these selection rules. Of 729 assignment triples, 431 permit all three heavy pairs. Requiring every remaining T and light conjugate 5 to be nonzero under Z3 leaves six. They are permutations and overall sign flips of two uniformly positive 27s and one uniformly negative 27. This assumes access to the allowed mass terms, not their production by a particular vacuum. Three families were inputs. This scan does not select three uniquely.

For the positive majority, the three remaining conjugate 5s are positive. The T fields have signs ++-. The singlets comprise four positive and two negative fields. The light charged spectrum alone has signed count 10+15=25, which fails mod nine. The residual two positive singlets raise it to 27. The mixed SU(5) index sum is 3+3=6, divisible by three. Other anomalies, gauge quotients, heavy thresholds and the origin of the symmetry still require analysis.

Before symmetry breaking, a maximal invariant singlet mass pairs two negative with two positive singlets, leaving two positive combinations. Introduce one positive up scalar. The allowed trilinears couple the three active neutrinos to the four positive singlets. Keep only this Yukawa block and the invariant singlet mass. The symmetric neutral mass matrix has the form

    M = [[0,A],[A^T,0]],      A = vertical_stack(Y_3x4,H_2x4).

A generic rank-four A gives one zero and four doubly repeated nonzero singular values. With H large and Y small these are two heavy and two light Dirac pairs. Ten complex examples check the rank and pairing with an illustrative 0.001 hierarchy. No physical mass scale, hierarchy or mixing angles were predicted. After electroweak breaking further operators can lift the zero and split the pairs. The positive up scalar permits only the ++ block of TT couplings. One down scalar selects at most two T rows. At least one charged family therefore remains massless in the minimal texture. Extra scalars or breaking can change the neutral result too.

The previous [Pass 13180](../../PASS13180_LADDER.md) seesaw tension concerned another mass ansatz. This alternative does not resolve that quantitative tension.
