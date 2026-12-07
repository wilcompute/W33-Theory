// node tail.js > tail_results.json
function tailVerify(){
 const assert=(x,m)=>{if(!x)throw Error(m||"assert")},gcd=(a,b)=>b===0n?a:gcd(b,a%b);
 function F(a,b=1n){let g=gcd(a<0n?-a:a,b);return [a/g,b/g]}
 const z=()=>F(0n),add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0],a[1]*BigInt(b)),str=a=>a[1]===1n?String(a[0]):a.join("/");
 let results=[];
 for(let l=3;l<=8;l++)for(let r=0;r<=4;r++)for(let C of [1,2]){
  let n=r+l,edges=[];for(let i=0;i<r;i++)edges.push([i,i+1]);for(let i=0;i<l;i++)edges.push([r+i,r+(i+1)%l]);
  let start=[0,...edges.map(()=>0)],states=[start],idx=new Map([[start.join(","),0]]),dist=[0],coef=[F(1n)],nbr=[];
  for(let i=0;i<states.length;i++){
   let [q,...E]=states[i],row=[];for(let e=0;e<edges.length;e++){let [u,v]=edges[e],sgn=q===u?1:q===v?-1:0;if(!sgn||Math.abs(E[e]+sgn)>C)continue;
    let f=E.slice();f[e]+=sgn;let next=[sgn===1?v:u,...f],key=next.join(","),j=idx.get(key);
    if(j===undefined){j=states.length;idx.set(key,j);states.push(next);dist.push(dist[i]+1);coef.push(z())}
    row.push(j);if(dist[j]===dist[i]+1)coef[j]=add(coef[j],div(coef[i],f.reduce((s,x)=>s+x*x,0)));
   }nbr.push(row);
  }
  let best=Infinity,actual=z(),terms=0;
  for(let i=0;i<states.length;i++){let [q,...E]=states[i];let f=E.map((v,j)=>v+(j>=r?1:0)),j=idx.get([q,...f].join(","));if(j===undefined)continue;let d=dist[i]+dist[j];if(d<best){best=d;actual=z();terms=0}if(d===best){actual=add(actual,mul(coef[i],coef[j]));terms++}}
  let L=l+2*r,U=[0];for(let j=1;j<=L;j++){U.push(j<=r+l?j:2*r+2*l-j)}
  let a=[F(1n)];for(let j=1;j<=L;j++)a.push(div(a[j-1],U[j]));let pred=z();for(let j=0;j<=L;j++)pred=add(pred,mul(a[j],a[L-j]));
  assert(best===L&&str(actual)===str(pred)&&terms===L+1,`${l},${r},${C}: ${best},${str(actual)},${str(pred)},${terms}`);
  results.push({l,r,C,physical_states:states.length,first_linear_g_h_power:L,mixed_total_order:L+1,coefficient:str(actual),terms})
 }
 return {results};
}
console.log(JSON.stringify(tailVerify(),null,2));
