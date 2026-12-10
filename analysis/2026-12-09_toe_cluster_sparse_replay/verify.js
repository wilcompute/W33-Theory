"use strict";
function checkClusters(){
const d=10,a=13.6,b=113.4,D=65,levels=[0,...Array(10).fill(9),...Array(54).fill(20)];
const basis=[];
for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){let h=Array(100).fill(0);h[10*i+j]=h[10*j+i]=1/Math.sqrt(2);basis.push(h)}
for(let j=1;j<d;j++){let h=Array(100).fill(0),s=Math.sqrt(j*(j+1));for(let i=0;i<j;i++)h[11*i]=1/s;h[11*j]=-j/s;basis.push(h)}
const J=Array.from({length:10},()=>Array.from({length:D},()=>[]));
for(let i=0;i<10;i++){
J[i][0].push([i+1,Math.sqrt(a)]);
J[i][i+1].push([0,Math.sqrt(a)]);
for(let j=0;j<10;j++)for(let k=0;k<54;k++){
let v=Math.sqrt(b/5.4)*basis[k][10*i+j];if(v!==0){J[i][j+1].push([11+k,v]);J[i][11+k].push([j+1,v]);}
}}
function calc(n,edges){
const powers=Array.from({length:n},(_,i)=>D**i);
function en(k){let e=0;for(const p of powers)e+=levels[Math.floor(k/p)%D];return e}
function act(input){let output=new Map();for(const [k,w] of input){
const z=powers.map(p=>Math.floor(k/p)%D);
for(const [r,s] of edges)for(let i=0;i<10;i++)for(const [u,x] of J[i][z[r]])for(const [v,y] of J[i][z[s]]){
let dest=k+(u-z[r])*powers[r]+(v-z[s])*powers[s];output.set(dest,(output.get(dest)||0)-w*x*y);
}}
return output}
let f=act(new Map([[0,1]])),W=new Map(),e2=0,norm=0;
for(const [k,v] of f){let w=v/en(k);W.set(k,w);e2-=v*w;norm+=w*w}
let G=act(W),e3=0,e4=-e2*norm;
for(const [k,v] of W)e3+=v*(G.get(k)||0);
for(const [k,v] of G)if(k!==0)e4-=v*v/en(k);
return {e2,e3,e4,states:G.size}
}
const graphs={bond:[2,[[0,1]]],wedge:[3,[[0,1],[1,2]]],triangle:[3,[[0,1],[1,2],[2,0]]],square:[4,[[0,1],[1,2],[2,3],[3,0]]],disjoint:[4,[[0,1],[2,3]]],star:[4,[[0,1],[0,2],[0,3]]],K4:[4,[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]]};
const result={};for(const [k,[n,e]] of Object.entries(graphs))result[k]=calc(n,e);
const e=result.bond.e4,w=result.wedge.e4-2*e,s=result.square.e4-4*e-4*w;
const expectedW=-4*a*a*136*(a/18+b/38)/18**2+2*(10*a*a)**2/18**3,expectedS=-20*10*a**4/18**3;
const checks=[w-expectedW,s-expectedS,result.triangle.e3+6*10*a**3/18**2,result.disjoint.e4-2*e,result.star.e4-3*e-3*w,result.K4.e4-6*e-12*w-3*s,result.K4.e3-4*result.triangle.e3];
if(checks.some(x=>Math.abs(x)>1e-8))throw Error("cluster mismatch");
return {result,linked:{bond4:e,wedge4:w,square4:s},max_residual:Math.max(...checks.map(Math.abs))};
}
console.log(JSON.stringify(checkClusters(),null,2));
