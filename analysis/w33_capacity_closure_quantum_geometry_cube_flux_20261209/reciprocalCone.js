function reciprocalCone(){
const R=n=>Array.from({length:n},(_,i)=>i),M=2,cg=.8,rows=[];
for(let g of [.4,1,1.8])for(let q of [.1,.05,.025,.0125,.00625]){let a=q*q,d=M*M+cg*cg*q*q,b=g*q,disc=Math.hypot(d-a,2*b),lo=2*(a*d-b*b)/(a+d+disc),hi=(a+d+disc)/2,ratio=Math.sqrt(lo)/q,pred=Math.sqrt(1-g*g/(M*M)),angle=.5*Math.atan2(2*b,d-a);rows.push({g,q,brightSpeed:ratio,darkSpeed:1,pred,heavy:Math.sqrt(hi),geometryWeight:Math.sin(angle)**2})}
let matrices=[{name:"one geometry mediator",G:[[.6,.8,0]]},{name:"three equal orthogonal mediators",G:[[1,0,0],[0,1,0],[0,0,1]]},{name:"three unequal mediators",G:[[.5,0,0],[0,1,0],[0,0,1.5]]}].map(({name,G})=>{let Gram=R(3).map(i=>R(3).map(j=>G.reduce((s,r)=>s+r[i]*r[j],0)/4)),C=Gram.map((r,i)=>r.map((x,j)=>+(i===j)-x));return {name,G,C}});
return {rows,matrices,scope:"local quadratic scalar/geometry oscillator comparator, reciprocal gradient coupling and Schur complement; not loop RG, gauge/tensor derivation or native microscopic geometry"}
}
console.log(JSON.stringify(reciprocalCone(),null,2));
