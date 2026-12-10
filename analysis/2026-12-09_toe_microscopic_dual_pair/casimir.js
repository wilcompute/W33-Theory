function casimir(){
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},weights=Array.from({length:64},(_,i)=>i).filter(i=>pop(i)%2===0).map(s=>Array.from({length:6},(_,i)=>2*(s>>i&1)-1)),rho=[5,4,3,2,1,0],out=[];let total=0,best=-1,top=[];
function test(l){total++;let v=l.map((x,i)=>x+2*rho[i]),s=weights.map(w=>w.reduce((a,x,i)=>a+x*v[i],0)),S=Array.from({length:6},(_,i)=>weights.reduce((a,w,j)=>a+(s[j]>0?w[i]:0),0)),ties=s.filter(x=>x===0).length;let cs=l.reduce((a,x,i)=>a+x*x+4*rho[i]*x,0)/4;
if(l.every((x,i)=>x===S[i])){out.push({doubled:l,casimir:cs,occupation:s.filter(x=>x>0).length,ties});if(cs>best){best=cs;top=[];}if(cs===best)top.push(l);}
}
function visit(l,par){if(l.length===5){for(let x=-l[4];x<=l[4];x+=2)test([...l,x]);return;}for(let x=par;x<=(l.length?l.at(-1):16);x+=2)visit([...l,x],par);}for(let p=0;p<2;p++)visit([],p);
return {tested:total,fixedPoints:out.sort((a,b)=>b.casimir-a.casimir),best,top,proof:"Maximize C(λ)=||λ||²+2ρ·λ over all exterior-spinor weights (all subsets of 32 chiral weights). Weyl-invariant set implies maximum is dominant (dot ρ largest on dominant orbit). Strict convexity: at global maximizer λ, λ uniquely maximizes linear functional (λ+ρ)·μ over distinct possible μ; flipping any occupied weight with nonpositive dot or absent with nonnegative dot increases C (ties impossible at max). Therefore subset is exactly weights with positive dot. Enumerate all dominant doubled λ coordinates between -16 and16 with same parity (sum of ±1 weights); test fixed point. Maximum of fixed points is exact max. This bounds Casimir of all irreps but doesn't alone certify ground energy."};
}
console.log(JSON.stringify(casimir(),null,2));
