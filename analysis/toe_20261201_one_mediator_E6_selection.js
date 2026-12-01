const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},W=C.weights,H=I(27).map(i=>I(27).map(j=>0));function support(k){let a=new Set;for(let {t} of C.triples)if(t.includes(k))for(let i of t)if(i!==k)a.add(i);return a}
let P=support(10),Q=support(11),groups=I(27).map(i=>+P.has(i)+ +Q.has(i));let samples=[],err=0,rg=0,random=123;function rnd(){random=(1664525*random+1013904223)>>>0;return random/2**32}
for(let it=0;it<1000;it++){let a=I(5).map(()=>rnd()-.5),m=sum(a)/5;a=a.map(x=>x-m);let n=Math.sqrt(dot(a,a));a=a.map(x=>x/n);let v=W.map(w=>dot(w.slice(0,5),a)/2),s=sum(a.map(x=>x**4)),norm2=sum(v.map(x=>x*x)),norm4=sum(v.map(x=>x**4)),p=I(3).map(k=>sum(v.map((x,i)=>groups[i]===k?x**4:0)));err=Math.max(err,Math.abs(norm2-6),Math.abs(norm4-3),Math.abs(p[1]-2*s),Math.abs(p[2]-s));for(let t of [.1,1,4]){let energy=-sum(v.map((x,i)=>x**4/(1+t*groups[i]))),pred=-3+(2*(1-1/(1+t))+(1-1/(1+2*t)))*s;rg=Math.max(rg,Math.abs(energy-pred))}}
ok(err<1e-10&&rg<1e-10,"weight quartic");for(let t of [.1,1,4]){let coefficient=2*(1-1/(1+t))+(1-1/(1+2*t));samples.push({lambda:t,coefficient,min3plus2:-3+coefficient*7/30,stationary2plus1plus2:-3+coefficient/4,max4plus1:-3+coefficient*13/20})}
let base=44-2*3/3-12/6,one=base-162/6,large=base-6*162/6;return {identity_error:err,relaxation_error:rg,samples,weights_by_projector_overlap:[0,1,2].map(k=>groups.filter(x=>x===k).length),beta0:{convention:"dg/dlnmu=-b0*g^3/(16pi^2)",pure:44,pair_adjoint:base,one_real_End27:one,one_real_End27_three_Weyl27:one-3*(2/3)*3,large_auxiliary_lift:large},invariant_degrees:[2,5,6,8,9,12]}
}
console.log(JSON.stringify(run(C),null,2));
