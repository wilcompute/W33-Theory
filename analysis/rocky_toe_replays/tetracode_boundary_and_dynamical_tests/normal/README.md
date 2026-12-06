# Exact normal–normal closure in a Lorentzian moving-line control

This is a canonical embedding extension of the moving material-lapse work, not a claim that its independent proper-length and matter variables have been assembled into a full ADM discretization. The shifts here move the spacetime embedding along its *discrete tangent*; they are not simply the chart/label cotangent lift of the earlier mixed-only control.

Take ordered material nodes, an embedding Y_j=(T_j,X_j) in flat 1+1 spacetime with inner product −TT+XX, and canonical covectors P_j. Let (LZ)_j=(Z_{j+1}−Z_{j−1})/(2h) (periodic up to spatial winding, or interior nodes with endpoints fixed). Put d_j=(LY)_j, q_j=d_j·d_j>0, and n_j=Jd_j/√q_j, where J(T,X)=(X,T) and d has positive spatial orientation. For nodal values N_j, M_j held fixed in material coordinates, define H[N]=Σ_j P_j·(N_j n_j) and D[v]=Σ_j P_j·(v_j d_j), where the pairing with P is the canonical component pairing. The N_j may be the samples of material polynomials at fixed reference nodes. This sector does not yet impose a normal-evolution law for every coefficient of the earlier DG lapse germs.

For any variation of the embedding, δn_j = −(n_j·δd_j)d_j/q_j, obtained by differentiating the normal and decomposing δd along the local orthonormal frame. Thus for the normal vector field V_N=N n,
    
    δ_N n_j = (d_j/q_j) (C N)_j,
    C_jk = L_jk (−n_j·n_k).

The canonical cotangent momentum map obeys {J(V),J(W)}=−J([V,W]) in the convention δ_VF={F,J(V)}. It follows on the open domain q_j>0, as a Poisson identity, that

    {H[N],H[M]} = D[(N C M − M C N)/q].

This is an exact finite-mesh identity, with boost factors −n_j·n_k in its structure function; it needs no differentiating through a jump in a fixed Eulerian lapse. It is not a Lie algebra on geometry-independent smearings. For smooth sampled embeddings and labels, C N=−n·∂(Nn)+O(h²)=∂N+O(h²), since n·n=−1 and n·∂n=0. This gives the usual q⁻¹(N∂M−M∂N) with second-order consistency. On an affine slice C=L exactly.

## A sharp obstruction for the companion tangential and mixed brackets

The same normal vectors do not fix the full algebra. With W_v=v d, at two neighboring interior nodes j,k choose v=e_k,w=e_j. Then [W_v,W_w]_j=L_jk d_k. A pure shift at j is proportional to d_j, so exact D–D closure for *all* nodal smearings requires neighboring d_k and d_j to be parallel (and conversely this condition makes the bracket tangent at that configuration). On a connected centered stencil, a genuinely bent mesh violates it. The condition is only about this local tangent stencil, not arbitrary Regge or perfect-action schemes.

For a concrete rational slice, take h=1, X_j=j and T=(0,0,0,6/5,0) on five vertices. There d_1=(0,1), d_2=(3/5,1), q_2=16/25, n_2=(5/4,3/4). For v=e_2,w=e_1, the vector-field commutator has time component 3/10 at node 1, impossible for any pure tangential shift there. Likewise [V_(e_2),W_(e_1)]_1=n_2/2 has spatial component 3/8, impossible for a pure normal at node 1. These signs refer to vector-field commutators (the Poisson momentum-map signs are opposite). Thus normal-normal closure is neither a sufficient test of finite-mesh refoliation, nor sufficient evidence that the prior material-germ mixed transport can be combined unchanged with a finite tangent stencil.

Run python3 replay.py for the rational anomaly, 100 independent curved-embedding normal-normal checks, and the second-order smooth-smearing comparison. No dynamical stress, Einstein equation, or continuum uniqueness claim follows.
