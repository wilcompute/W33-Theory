const mod=x=>(x%7+7)%7;
const G=[];for(let m=0;m<7;m++)for(let d of [1,2,4])G.push([m,d]);
const key=x=>x.join(','),mul=([m,d],[a,b])=>[mod(m+d*a),mod(d*b)],I=[0,1],P=[4,4],M=[3,4];
const pow=(a,n)=>{let r=I;while(n--)r=mul(r,a);return r};
if(key(pow(P,3))!==key(I)||key(pow(M,3))!==key(I))throw Error('order');
const gens=new Set([key(I)]),Q=[I];for(let g of Q)for(let p of [P,M]){let h=mul(g,p);if(!gens.has(key(h))){gens.add(key(h));Q.push(h)}}
if(gens.size!==21)throw Error('generate');
const edge=([m,d])=>[mod(m-d),mod(m+d)].sort((a,b)=>a-b).join(','),offset={1:0,2:6,4:4};
const flag=([m,d])=>[m,mod(m+offset[d])];const line=i=>[i,mod(i+1),mod(i+3)].sort((a,b)=>a-b).join(',');
let incidence=0,equivariance=0;
for(let g of G){
 let [m,d]=g,triangle=[mod(m-d),m,mod(m+d)],actual=[[triangle[0],triangle[1]],[triangle[0],triangle[2]],[triangle[1],triangle[2]]].map(e=>e.sort((a,b)=>a-b).join(',')).sort().join(';');
 if([I,P,M].map(s=>edge(mul(g,s))).sort().join(';')!==actual)throw Error('right adjacency');incidence++;
 for(let h of G){let [a,b]=h,[p,i]=flag(g),[p2,i2]=flag(mul(h,g));if(p2!==mod(a+b*p)||line(i2)!==[i,mod(i+1),mod(i+3)].map(x=>mod(a+b*x)).sort((a,b)=>a-b).join(','))throw Error('flag covariance');equivariance++;}
}
console.log(JSON.stringify({groupOrder:gens.size,incidence,equivariance,generators:[P,M],translation:mul(P,pow(M,2)),flagLabels:new Set(G.map(g=>key(flag(g)))).size},null,2))
