# Pass 12854: S3 wr S3 (= Aut(Gray graph) = W(3,3) line stabiliser, order 1296): character degrees and the 3-dimensional
# irreducible representations (generator images), for a residual-symmetry flavour scan.
G := WreathProduct(SymmetricGroup(3), SymmetricGroup(3));
Print("order ", Size(G), "\n");
Print("degrees ", CharacterDegrees(G), "\n");
gens := GeneratorsOfGroup(G);
irr := IrreducibleRepresentations(G);
out := OutputTextFile("pass12854_s3wrs3_irreps3.txt", false);
k := 0;
for rho in irr do
  m := List(gens, g -> g^rho);
  if Length(m[1]) = 3 then
    k := k + 1;
    AppendTo(out, "REP ", k, "\n");
    for M in m do
      AppendTo(out, "GEN\n");
      for row in M do AppendTo(out, List(row, x -> String(x)), "\n"); od;
    od;
  fi;
od;
CloseStream(out);
Print("three-dim irreps ", k, "\n");
# abelian structure: elements orders
Print("element orders ", Collected(List(Elements(G), Order)), "\n");
QUIT;
