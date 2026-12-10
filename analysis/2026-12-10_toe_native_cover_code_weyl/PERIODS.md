# Complete signed-permutation invariant period lattice classification
Parallel analysis/explore_pass12843c_tomotope_cover_lattices.py arrived during this pass. The three shape classes are correct, but its HNF diagonal bound 16 does not exhaust index<=4096, missing e.g. 12D3 index3456, and 10 times the integer BCC lattice index4000. Proof removes search bound.
Let L<=Z³ be full rank and invariant under all coordinate sign changes/permutations. Let m>0 be minimal with m e1 in L; symmetry gives mZ³<=L. For v in L subtract the sign flip of coordinate i: 2v_i e_i in L, hence m divides 2v_i. If m odd, L=mZ³. If m even, write m=2s: 2sZ³<=L<=sZ³. Then C=L/(2sZ³) is a permutation-invariant binary subspace of F2³ containing no coordinate unit vector, by minimal m. If it contains a weight2 word its permutations span the even-weight subspace, and adding 111 would yield a coordinate unit. If not, it is zero or span111. Thus L is mZ³, sD3, or s(2D3*) where 2D3* is integer BCC {v: all coordinates congruent mod2}. Conversely these are invariant. Distinct scales classified by index factors1,2,4. For L<=2Z³ the respective scale must be even. Exact enumeration of all binary subspaces verifies classification.
At index<=4096 the counts are 16 cubic,12 FCC,10 BCC; within 2Z³ they are8,6,5. Previous limited search returned16,8,8 and8,4,4. These are period lattices yielding compatible quotient flag structures; small quotients can fail polytopality, e.g. Q1. No assertion each gives minimal regular polytope cover. No physical energy selection from classification.
Since every B3-invariant L inside D3 has full translation kernel L² in the native split monodromy representation, finite quotient order is 2304*[D3:L]^2 and the group projection kernel is the corresponding abelian quotient. This unifies three symmetric period shapes under same four local generators. Spectrum/vacuum comparisons in parallel work remain separate; no independent Epstein-energy replay here.
Replay node periods.js, independently re-fetched and executed at 6d36f0a. Results:

```json
{
  "subspaces": [
    [
      0
    ],
    [
      0,
      3,
      5,
      6
    ],
    [
      0,
      7
    ]
  ],
  "rows": [
    {
      "type": "SC",
      "all": 16,
      "inside2Z3": 8,
      "indices": [
        1,
        8,
        27,
        64,
        125,
        216,
        343,
        512,
        729,
        1000,
        1331,
        1728,
        2197,
        2744,
        3375,
        4096
      ],
      "coverIndices": [
        8,
        64,
        216,
        512,
        1000,
        1728,
        2744,
        4096
      ]
    },
    {
      "type": "FCC",
      "all": 12,
      "inside2Z3": 6,
      "indices": [
        2,
        16,
        54,
        128,
        250,
        432,
        686,
        1024,
        1458,
        2000,
        2662,
        3456
      ],
      "coverIndices": [
        16,
        128,
        432,
        1024,
        2000,
        3456
      ]
    },
    {
      "type": "BCC",
      "all": 10,
      "inside2Z3": 5,
      "indices": [
        4,
        32,
        108,
        256,
        500,
        864,
        1372,
        2048,
        2916,
        4000
      ],
      "coverIndices": [
        32,
        256,
        864,
        2048,
        4000
      ]
    }
  ]
}
```
