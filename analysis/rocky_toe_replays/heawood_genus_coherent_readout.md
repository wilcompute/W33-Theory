# A coherent Heawood genus flip is locally writable but not locally readable

This extends the [explicit Császár–Fano route and stabilizer census](https://github.com/wilcompute/W33-Theory/commit/5494515621a927e2074d1cd6ae64fab9cd4aab4c) and [weight-one logical birth result](https://github.com/wilcompute/W33-Theory/blob/57cf9d9b6cdd21d44b628caac16e8c6c94e33529/analysis/rocky_toe_replays/curved_wave_and_genus_capacity/extra/README.md). The claim is about the fixed 21-edge Heawood CSS register, not all topology-changing dynamics. The general triangulated tori are established mathematics; see [Ceballos–Doolittle](https://arxiv.org/abs/2307.11859). The coherent procedure below is related to [stabilizer gauge fixing](https://doi.org/10.1088/1367-2630/17/8/083002), but preserves both liberated digits.

## Exact readout support

Fix an upward vertex reversal. Let T and U be the old and new face Z-check rowspaces, with U contained in T and dim(T/U)=2. The X vertex checks do not change. All rows of U vanish on the reversed vertex's star. The old rows restricted to that star have rank two; in this orientation convention, the three components have signed sum zero, so two incident edges determine the coset in T/U. Thus two incident-edge X shifts can write independent digits. A Z readout is a vector in T that represents a nonzero coset, not an X shift. To read both digits requires two independent cosets supported on the region in question.

This support criterion is also necessary for a universal readout channel confined to a region, not just for Pauli measurements. Take the incoming logical state maximally mixed and prepare each outgoing Z-label sector. Its projector has a Pauli expansion with Z part in T and X part in the vertex-check span. The phase dependence in its regional marginal comes only from those rows of T supported entirely in the region; an X factor cannot hide any Z support. If the supported rows span fewer than two directions in T/U, distinct labels have identical regional marginals. Conversely, two supported independent rows read both labels nondestructively. This is about recovery for arbitrary unknown old logical states, not about access with an already correlated remote record.

All Z-check rows are closed cycles. The three-edge star and even the nine-edge set incident to that vertex or to any of its three neighbors form trees, so neither has any information about these Z labels. The exact exhaustive census below counts the minimum support of any nonzero pure new-label readout, and the minimum size of the **union of the supports of two independent reads**. The latter also contains two independent star columns to implement the inverse shifts. For the usual genus-one branch all 224 upward moves have costs 6 edges for one digit and 11 for both. Across the complete census, one-digit minima are 6–14 and the minimum joint region is 11–21. In 224 moves even jointly accessing every edge is necessary. These are data-edge supports, not gate-time bounds.

## Coherent update and its entropy accounting

Choose the two Z readouts dual to the two X shifts. Let s=(s1,s2) be their field-three eigenvalue labels, and a two qutrit ancilla label. Apply the shifts controlled by a, then subtract the resulting syndrome into a. The full reversible map acts on the two registers as

    (s,a) -> (s+a,-s).

On the incoming ground sector s=0, this inserts an arbitrary coherent two-qutrit state into the outgoing enlarged code and resets the ancillary label to zero. Its inverse reads and restores both released checks, returning the information into the ancillary pair. Common checks are preserved. Coherent syndrome subtraction can use data-to-ancilla SUM gates with the check-row coefficients; decomposed subgates need not each individually preserve the common gauge syndrome. A geometry bit makes this into one Hermitian involution W: use that unitary on 0→1 and its adjoint on 1→0. Then H = π(I−W)/(2τ) executes the flip in time τ. This is an engineered finite-register Hamiltonian with the readout supports above, not a three-edge vertex Hamiltonian, a protected birth, or a simultaneous set of consistent multi-vertex updates.

Consider a benchmark penalty where each independent nonzero syndrome costs Δ. In the data-only comparison relaxing the two independent checks multiplies Z at inverse temperature β by 9/(1+2 exp(−βΔ))². This tends to nine at low temperature and one at high temperature. In the extended reversible comparison with the same gap on the two **outgoing ancillary** syndromes (ancillas free in the incoming branch), those factors cancel. The map above exchanges an incoming syndrome with an outgoing ancilla syndrome up to sign, hence preserves the matched penalty energies. A genus preference cannot be inferred from the code-dimension factor alone without specifying the energy and which records are retained or discarded.

## Replay and output

Copy the JavaScript block to a file and run it with Node. The face-generation conventions come from the pinned census. Each old face basis uses all but one face because the unique relation is their total sum. Each pair of independent cosets is compared by support union, using opposite labels in the same projective direction. The 0-based vertex index labels points first, then lines; example support masks list edges by their bits.

```js

function readoutCensus(){
  const R=n=>Array.from({length:n},(_,i)=>i), mod=x=>(x%3+3)%3;
  const offsets=[0,6,4], labels=R(21).map(i=>[Math.floor(i/3),i%3]);
  const line=(m,d)=>(m+offsets[d])%7;
  const idx=(m,d)=>3*((m%7+7)%7)+d;
  const P=labels.map(([m,d])=>idx(m,(d+1)%3));
  const Q=labels.map(([m,d])=>idx(line(m,d)-offsets[(d+1)%3],(d+1)%3));
  const Pi=P.map((_,i)=>P.indexOf(i)), Qi=Q.map((_,i)=>Q.indexOf(i));
  const edge=labels.map(([m,d])=>[m,7+line(m,d)]);
  const H=R(14).map(v=>edge.flatMap((e,i)=>e.includes(v)?[i]:[]));
  const dist=H.map((_,v)=>{
    const d=R(14).map(()=>99);d[v]=0;
    const q=[v];for(const w of q)for(const i of H[w]){
      const a=edge[i][0]+edge[i][1]-w;
      if(d[a]===99){d[a]=d[w]+1;q.push(a)}
    }
    return d;
  });
  function faces(b){
    let p=P.map((x,i)=>(b>>labels[i][0]&1)?Pi[i]:x);
    let q=Q.map((x,i)=>(b>>(7+line(...labels[i]))&1)?Qi[i]:x);
    let seen=new Uint8Array(21),fs=[];
    for(let i=0;i<21;i++)if(!seen[i]){
      let z=R(21).map(()=>0),j=i;
      while(!seen[j]){seen[j]=1;z[j]++;z[q[j]]--;j=p[q[j]]}
      fs.push(z);
    }
    return fs;
  }
  function allRows(fs){
    let a=[R(21).map(()=>0)];
    for(const f of fs.slice(0,-1)){
      const b=[];
      for(const e of a)for(let k=0;k<3;k++)b.push(e.map((x,i)=>mod(x+k*f[i])));
      a=b;
    }
    return a.map(row=>[row,row.reduce((s,x,i)=>s|(x?1<<i:0),0)]);
  }
  function pop(x){let r=0;while(x){x&=x-1;r++}return r}
  const record=(o,k)=>o[k]=(o[k]||0)+1;
  const f=R(16384).map(faces);
  const byGenus={},strongExamples={};
  let upward=0;
  for(let b=0;b<f.length;b++){
    const fs=f[b],g=(9-fs.length)/2;
    let a=null;
    for(let k=0;k<14;k++){
      const nn=f[b^(1<<k)];
      if(nn.length!==fs.length-2)continue;
      upward++;
      if(!nn.every(t=>H[k].every(i=>mod(t[i])===0)))throw Error("retained star");
      if(!a)a=allRows(fs);
      const [u,v]=H[k];
      const bins=[[],[],[],[]];
      const balls=edge.reduce((m,[x,y],i)=>m|(Math.min(dist[k][x],dist[k][y])<=1?1<<i:0),0);
      if(pop(balls)!==9)throw Error("ball count");
      let one=22;
      for(const [row,mask] of a){
        const x=row[u],y=row[v];
        if(!x&&!y)continue;
        if((mask&balls)===mask)throw Error("local read");
        bins[x?mod((x===1?1:2)*y):3].push(mask);
        one=Math.min(one,pop(mask));
      }
      if(!bins.every(b=>b.length===a.length*2/9))throw Error("syndrome rank");
      let two=22, witness=null;
      for(let i=0;i<4;i++)for(let j=0;j<i;j++)for(const m of bins[i])for(const n of bins[j]){
        const len=pop(m|n);
        if(len<two){two=len;witness=[m,n]}
      }
      if(!byGenus[g])byGenus[g]={one:{},two:{}};
      record(byGenus[g].one,one);
      record(byGenus[g].two,two);
      const key=g+":"+two;
      if(!strongExamples[key])strongExamples[key]={start:b,vertex:k,one,two,witness};
    }
  }
  if(upward!==47264)throw Error("wrong census");
  return {upward,byGenus,strongExamples};
}

console.log(JSON.stringify(readoutCensus(),null,2));
```

```json
{
  "upward": 47264,
  "byGenus": {
    "1": {
      "one": {
        "6": 224
      },
      "two": {
        "11": 224
      }
    },
    "2": {
      "one": {
        "6": 10304,
        "8": 896
      },
      "two": {
        "11": 5600,
        "13": 672,
        "14": 4928
      }
    },
    "3": {
      "one": {
        "6": 25536,
        "8": 4704,
        "10": 3584,
        "12": 1792,
        "14": 224
      },
      "two": {
        "11": 4032,
        "13": 2016,
        "14": 9408,
        "15": 7616,
        "16": 6720,
        "17": 4032,
        "18": 1792,
        "21": 224
      }
    }
  },
  "strongExamples": {
    "1:11": {
      "start": 0,
      "vertex": 0,
      "one": 6,
      "two": 11,
      "witness": [
        1326407,
        1326405
      ]
    },
    "2:11": {
      "start": 1,
      "vertex": 1,
      "one": 6,
      "two": 11,
      "witness": [
        814008,
        786856
      ]
    },
    "3:11": {
      "start": 3,
      "vertex": 5,
      "one": 6,
      "two": 11,
      "witness": [
        1824448,
        1738240
      ]
    },
    "3:16": {
      "start": 7,
      "vertex": 3,
      "one": 6,
      "two": 16,
      "witness": [
        2014942,
        965342
      ]
    },
    "3:15": {
      "start": 11,
      "vertex": 2,
      "one": 6,
      "two": 15,
      "witness": [
        260078,
        124782
      ]
    },
    "3:18": {
      "start": 29,
      "vertex": 1,
      "one": 12,
      "two": 18,
      "witness": [
        2095037,
        997288
      ]
    },
    "3:21": {
      "start": 127,
      "vertex": 0,
      "one": 14,
      "two": 21,
      "witness": [
        2097151,
        1497965
      ]
    },
    "2:14": {
      "start": 129,
      "vertex": 1,
      "one": 6,
      "two": 14,
      "witness": [
        888318,
        786856
      ]
    },
    "3:14": {
      "start": 133,
      "vertex": 3,
      "one": 6,
      "two": 14,
      "witness": [
        2022942,
        1333790
      ]
    },
    "3:13": {
      "start": 195,
      "vertex": 4,
      "one": 6,
      "two": 13,
      "witness": [
        1798389,
        217280
      ]
    },
    "2:13": {
      "start": 203,
      "vertex": 2,
      "one": 6,
      "two": 13,
      "witness": [
        1530840,
        1530712
      ]
    },
    "3:17": {
      "start": 205,
      "vertex": 0,
      "one": 8,
      "two": 17,
      "witness": [
        2023159,
        1595125
      ]
    }
  }
}
```
