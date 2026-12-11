# Pass 12849: H_1 of the orientation covers H^3/K of the 11-cell and the 57-cell.
# K = kernel of [3,5,3] -> PSL(2,11) x C2 (resp. [5,3,5] -> PSL(2,19) x C2), where the first factor is the
# radical reduction (projective action on V/R over F_p, golden ratio phi in F_p) and C2 is word-length parity.
Reduction := function(m01, m12, m23, p, phi)
  local A, c, i, j, refl, R, n, V, rad, comp, pts, act, gens, G, F, rels, f, hom, s, Ksub, sgn, pairs, P;
  c := function(m)  # -2cos(pi/m) in F_p
    if m = 2 then return 0*Z(p); elif m = 3 then return -One(GF(p)); elif m = 5 then return -phi*One(GF(p)); fi; end;
  A := IdentityMat(4, GF(p))*2;
  A[1][2] := c(m01); A[2][1] := A[1][2]; A[2][3] := c(m12); A[3][2] := A[2][3]; A[3][4] := c(m23); A[4][3] := A[3][4];
  for i in [1..4] do for j in [1..4] do if AbsInt(i-j) > 1 then A[i][j] := 0*Z(p); fi; od; od;
  refl := List([1..4], i -> List([1..4], function(j) local row; row := ShallowCopy(IdentityMat(4, GF(p))[j]);
              row[i] := row[i] - A[i][j]; return row; end));   # s_i(e_j) = e_j - A_ij e_i  (rows = images)
  rad := NullspaceMat(A);
  # projective points of V/R: use the action on the dual space of lines orthogonal to R? simpler: act on vectors mod R
  V := GF(p)^4;
  pts := Set(List(Filtered(Elements(V), v -> not IsZero(v)), v -> v));
  # quotient map by rad: canonical representative = reduce v modulo span(rad), then normalise first nonzero coordinate
  comp := function(v) local w, b, k, piv;
    w := ShallowCopy(v);
    for b in rad do piv := PositionNonZero(b); w := w - (w[piv]/b[piv])*b; od;
    if IsZero(w) then return fail; fi;
    k := PositionNonZero(w); return w/w[k]; end;
  P := Set(List(Elements(V), comp)); P := Filtered(P, x -> x <> fail);
  gens := List(refl, M -> PermList(List(P, x -> Position(P, comp(x*M)))));
  # add parity as an extra point pair
  n := Length(P);
  gens := List(gens, g -> g * (n+1, n+2));
  G := Group(gens);
  F := FreeGroup("a","b","c","d"); f := GeneratorsOfGroup(F);
  rels := [f[1]^2, f[2]^2, f[3]^2, f[4]^2, (f[1]*f[2])^m01, (f[2]*f[3])^m12, (f[3]*f[4])^m23,
           (f[1]*f[3])^2, (f[1]*f[4])^2, (f[2]*f[4])^2];
  F := F / rels;
  hom := GroupHomomorphismByImages(F, G, GeneratorsOfGroup(F), gens);
  return rec(F := F, G := G, hom := hom, order := Size(G));
end;
Report := function(name, m01, m12, m23, p, phi0)
  local r, K, ab, spherical, gens, s, sub, phi, A;
  # choose the Galois root of x^2 - x - 1 for which the Cartan matrix is singular mod p
  for phi in Filtered([0..p-1], x -> (x*x - x - 1) mod p = 0) do
    r := Reduction(m01, m12, m23, p, phi);
    if r.order < 100000 then break; fi;
  od;
  Print(name, " image order ", r.order, "\n");
  gens := GeneratorsOfGroup(r.G);
  # spherical parabolics must inject (=> K torsion-free)
  for sub in [[1,2,3],[2,3,4],[1,2,4],[1,3,4]] do
    Print("  parabolic ", sub, " image order ", Size(Group(gens{sub})), "\n");
  od;
  K := Kernel(r.hom);
  Print("  index ", Index(r.F, K), "\n");
  ab := AbelianInvariants(K);
  Print("  H1 abelian invariants ", ab, "\n");
  return rec(name := name, order := r.order, ab := ab);
end;
res := [];
Add(res, Report("11-cell [3,5,3] mod 11", 3, 5, 3, 11, 8));
PrintTo("pass12849_hyperbolic_homology.out", res, "\n");
QUIT;
