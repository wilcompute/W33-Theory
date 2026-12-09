function alternatingFlux(){
const R=n=>Array.from({length:n},(_,i)=>i),rows=[];
for(let [a,b,c,d] of [[1,1,1,1],[.3,1.7,.3,1.7],[2,.8,2,.8],[1,1,1,.9],[1,.8,1.2,.8]]){let e=t=>{let T=a*a+b*b+c*c+d*d,D=(a*c)**2+(b*d)**2+2*a*b*c*d*Math.cos(t),gap=Math.sqrt(Math.max(0,T*T-4*D));return [Math.sqrt((T-gap)/2),Math.sqrt((T+gap)/2)]},base=e(0),target=a===c&&b===d?a*b/(2*Math.hypot(a,b)):0;let slopes=[.01,.001,.0001].map(h=>({h,values:e(h).map((x,i)=>Math.abs(x-base[i])/h)}));rows.push({a,b,c,d,base,target,slopes})}
let rep=[];for(let j of [.5,1,2]){let weights=R(2*j+1).map(i=>i-j),slopes=weights.map(m=>Math.abs(2*m)*Math.SQRT2/4);rep.push({j,weights,slopes})}
return {rows,rep,scope:"negative holonomy and opposite equal hoppings protect linear crossings; generic unequal hoppings remove degeneracy. spin-j representation weights do not share slopes without additional structure."}}
console.log(JSON.stringify(alternatingFlux(),null,2));
