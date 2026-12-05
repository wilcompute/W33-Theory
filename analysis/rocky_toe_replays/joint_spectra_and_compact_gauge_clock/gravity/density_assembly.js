// node fullstar.js /path/to/regge_hierarchy_aux.js 4 6 8 12 16
const fs=require("node:fs"),vm=require("node:vm");
let src=fs.readFileSync(process.argv[2],"utf8");
const cut=src.indexOf("const test=[");
if(cut<0)throw Error("incompatible original geometry");
const levels=process.argv.slice(3).map(Number);
const body=`
const fine=levels;
const boundaryFacets=new Map();
for(const cell of cells)for(let i=0;i<5;i++){
  const face=cell.filter((_,j)=>i!==j).sort().join(",");
  boundaryFacets.set(face,(boundaryFacets.get(face)||0)+1);
}
const boundary=[...boundaryFacets].filter(([_,n])=>n===1).map(([k])=>k.split(",").reduce((a,b)=>a|1<<b,0));
const windows=[[.06,.30],[.62,.88]];
const pc=x=>x===0?0:1+pc(x&(x-1));
function w(t,[a,b]){const z=(t-a)/(b-a);return z<=0||z>=1?0:Math.exp(4-1/(z*(1-z)));}
for(const m of fine){
  const idMap=new Map(), masses=[], a=[], ck=[[],[],[],[]], coords=[], triSet=new Set(), defCounts=[0,0], restDensity=[0,0];
  let count=0;
  let maxgrad=0,minVol=Infinity;
  for(const coarse of cells){
    const V=coarse.slice(1), G=V.map(i=>V.map(j=>(sqcoarse(0,i)+sqcoarse(0,j)-sqcoarse(i,j))/2));
    const IG=inv(G);
    maxgrad=Math.max(maxgrad, Math.sqrt(IG.flat().reduce((x,y)=>x+y,0)));
    const put=Y=>{
      const Q=[Y[0],Y[1]-Y[0],Y[2]-Y[1],Y[3]-Y[2],m-Y[3]];
      const B=Array(7).fill(0);
      for(let i=0;i<5;i++)B[coarse[i]]=Q[i];
      const mask=B.reduce((s,q,j)=>s|(q>0?1<<j:0),0);
      if(boundary.some(f=>(mask&~f)===0))return [B,-1];
      const k=B.join(",");
      if(!idMap.has(k)){idMap.set(k,idMap.size);masses.push(0);a.push(new Map());coords.push(B[0]/m);for(const C of ck) C.push(0);}
      return [B,idMap.get(k)];
    }
    // Fixed shape per permutation. Integer coefficient Gram, no m conditioning.
    const perms=permutations.map(order=>{
      const pts=[[0,0,0,0]];for(const j of order){const z=pts.at(-1).slice();z[j]++;pts.push(z);}
      const Q=pts.map(Y=>[Y[0],Y[1]-Y[0],Y[2]-Y[1],Y[3]-Y[2],1-Y[3]]);
      const S=Q.map(q=>Q.map(r=>{const d=sub(q,r).slice(1);return dot(d,G.map(row=>dot(row,d)));}));
      const P=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(S[0][i]+S[0][j]-S[i][j])/2));
      const v=Math.sqrt(det(P))/24;
      minVol=Math.min(minVol,v);
      const D=inv(P), gr=fullGramInverse(D), L=gr.map(r=>r.map(x=>v*x/m**2));
      const ar=triples.map(([i,j,k])=>area(S[i][j],S[i][k],S[j][k])/m**2);
      const rc=Array.from({length:5},(_,k)=>{
        const s=(i,j)=>S[i][j]*((i===k)+(j===k))/2;
        const dg=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(s(0,i)+s(0,j)-s(i,j))/2));
        const gd=fullGramInverse(D.map(r=>D.map(t=>-dot(r,dg.map(z=>dot(z,t))))));
        return triples.map((T,t)=>{
          const [i,j]=[0,1,2,3,4].filter(p=>!T.includes(p));
          const p0=Math.sqrt(gr[i][i]*gr[j][j]), c0=-gr[i][j]/p0;
          return ar[t]*(-gd[i][j]/p0-c0*(gd[i][i]/gr[i][i]+gd[j][j]/gr[j][j])/2)/Math.sqrt(1-c0*c0);
        });
      });
      return {order,v,L,rc};
    });
    for(let p=0;p<m;p++)for(let q=p;q<m;q++)for(let r=q;r<m;r++)for(let s=r;s<m;s++)for(const {order,v,L,rc} of perms){
      const pts=[[p,q,r,s]];for(const j of order){const z=pts.at(-1).slice();z[j]++;pts.push(z);}
      if(!pts.every(seq))continue;
      count++;
      const vertices=pts.map(put), I=vertices.map(z=>z[1]);
      const wt=windows.map(b=>triples.map(T=>w(T.reduce((sum,j)=>sum+vertices[j][0][0],0)/(3*m),b)));
      for(let k=0;k<triples.length;k++){
        const T=triples[k];
        const mask=T.reduce((a,j)=>vertices[j][0].reduce((v,n,i)=>v|(n?1<<i:0),a),0);
        if(!(mask&1)||pc(mask)!==3)continue;
        const key=T.map(j=>vertices[j][0].join(",")).sort().join(";");
        if(triSet.has(key))continue;
        triSet.add(key);
        const g=mask&6?0:1;
        const deficit=g===0?da:db;
        defCounts[g]++;
        const ds=T.flatMap((j,i)=>T.slice(i+1).map(l=>[j,l,sqDist(vertices[j][0],vertices[l][0],m)]));
        const area0=area(...ds.map(e=>e[2]));
        const sum=ds.reduce((a,e)=>a+e[2],0);
        for(let b=0;b<2;b++)restDensity[b]+=wt[b][k]*area0*deficit;
        for(const [i,j,s] of ds) for(const J of [I[i],I[j]])if(J>=0)for(let b=0;b<2;b++)
           ck[2+b][J]+=wt[b][k]*deficit*(sum-2*s)*s/(32*area0);
      }
      for(let i=0;i<5;i++){
        const J=I[i];if(J<0)continue;
        masses[J]+=v/(5*m**4);
        for(let j=0;j<5;j++){
          const K=I[j];if(K<0)continue;a[J].set(K,(a[J].get(K)||0)+L[i][j]);
        }
        for(let b=0;b<2;b++)ck[b][J]+=dot(wt[b],rc[i]);
      }
    }
  }
  if(count!==cells.length*m**4)throw Error("incomplete mesh");
  console.log(JSON.stringify({m,count,masses,coords,maxgrad,minVol,defCounts,restDensity,rows:a.map(z=>[...z]),ports:ck}));
}
`;
vm.runInNewContext(src.slice(0,cut)+body,{levels,console,Math,Map,Set,Array,Infinity});

