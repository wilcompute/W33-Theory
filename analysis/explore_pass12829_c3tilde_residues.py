r"""Pass 12829b -- residues of the affine C3-tilde building on the faces of an apartment (Euclidean 3-space).
Coxeter diagram 0 =4= 1 --- 2 =4= 3 (m01 = 4, m12 = 3, m23 = 4, others 2).  An alcove is a tetrahedron with vertex types
0..3.  A face spanned by vertex types F has residue of type (complement of F); for an edge {k,l} the residue is rank two
with Coxeter type m_ij on the complementary pair {i,j}: m = 4 -> C2 (generalized quadrangle: W(3,q) / Q(4,q)),
m = 3 -> A2 (projective plane PG(2,q)), m = 2 -> A1 x A1 (generalized digon).  Over Q_3 the residue field is F_3.
"""
import itertools, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
m = {(0, 1): 4, (1, 2): 3, (2, 3): 4, (0, 2): 2, (0, 3): 2, (1, 3): 2}
name = {4: "C2 (generalized quadrangle of order 3: W(3,3) or Q(4,3))", 3: "A2 (projective plane PG(2,3))", 2: "A1xA1 (digon)"}
rows = []
for e in itertools.combinations(range(4), 2):
    comp = tuple(sorted(set(range(4)) - set(e)))
    rows.append(dict(edge_vertex_types=list(e), residue_types=list(comp), residue=name[m[comp]]))
res = dict(apartment_dimension=3, edge_residues=rows,
           C2_edges=[r["edge_vertex_types"] for r in rows if r["residue"].startswith("C2")],
           note="codimension-2 faces are edges only in dimension 3; for C-tilde_n the C2 residues sit on (n-2)-faces")
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12829_c3tilde_residues.json"), "w"), indent=1)
