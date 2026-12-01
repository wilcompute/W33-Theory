function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),ok=(v,m)=>{if(!v)throw Error(m)},P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],sg=[1,-1,-1,1,1,-1];
function build(n){let k=(n-1)/3,mode=1,phase=I(n).map(j=>[Math.cos(2*Math.PI*j*mode/n),Math.sin(2*Math.PI*j*mode/n)]),pow=I(n).map(j=>3**j),V=[];
for(let c=0;c<3;c++){let M=new Map;function rec(i,s,w){if(i===k){for(let j=0;j<n;j++){let id=0;for(let t=0;t<n;t++)id+=s[t]*pow[(t+j)%n];let z=M.get(id)||[0,0];z[0]+=w*phase[j][0];z[1]+=w*phase[j][1];M.set(id,z)}return}for(let p=0;p<6;p++)rec(i+1,[...s,...P[p]],w*sg[p])}rec(0,[c],1);V.push(M)}
let inner=(a,b)=>{let re=0,im=0;for(let [id,x] of a){let y=b.get(id);if(y){re+=x[0]*y[0]+x[1]*y[1];im+=x[0]*y[1]-x[1]*y[0]}}return [re,im]},norm=inner(V[0],V[0])[0];ok(norm>1e-9,"cyclic projection");
let err=0;for(let j=0;j<n;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){let re=0,im=0;for(const [id,y] of V[d])if(Math.floor(id/pow[j])%3===b){let x=V[c].get(id+(a-b)*pow[j]);if(x){re+=x[0]*y[0]+x[1]*y[1];im+=x[0]*y[1]-x[1]*y[0]}}let target=+(a===c&&b===d)/n+(1-1/n)*+(a===b&&c===d)/3;err=Math.max(err,Math.abs(re/norm-target),Math.abs(im/norm))}ok(err<1e-11,"erasure depolarizing");
let alpha=1/n,F=(Math.sqrt(1+8*alpha)+8*Math.sqrt(1-alpha))**2/81;return {n,mode,nonzero_sparse_terms:V[0].size,norm,residual:err,one_site_trace_distance:alpha,optimal_entanglement_fidelity:F,entanglement_infidelity:1-F,scaled_infidelity:n*n*(1-F)}}
return [4,7,10,13].map(build)
}
console.log(JSON.stringify(run(),null,2));
