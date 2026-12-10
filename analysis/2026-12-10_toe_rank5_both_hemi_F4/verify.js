"use strict";
function verify(){
const I=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mul=(a,b)=>{let x=0;for(let i=0;i<2;i++)if(b>>i&1)x^=a<<i;return x&4?x^7:x},p=2,n=5,one=I(n).map(i=>1<<(2*i)),c=[2,1,1,2],R=I(n).map(i=>{let a=one.slice();if(i>0)a[i]^=c[i-1]<<(2*(i-1));if(i<n-1)a[i]^=c[i]<<(2*(i+1));return a}),key=a=>a.join(","),right=(a,j)=>a.map(x=>{let b=x>>(2*j)&3;return x^(j>0?mul(b,c[j-1])<<(2*(j-1)):0)^(j<n-1?mul(b,c[j])<<(2*(j+1)):0)}),prod=(a,b)=>a.map(x=>I(n).reduce((s,j)=>s^I(n).reduce((t,k)=>t|(mul(x>>(2*j)&3,b[j]>>(2*k)&3)<<(2*k)),0),0));
function group(mask){let A=[one],S=new Set([key(one)]);for(let x of A)for(let j=0;j<n;j++)if(mask>>j&1){let y=right(x,j),k=key(y);if(!S.has(k)){S.add(k);A.push(y)}}return {A,S}}
let P=I(31).map(group),fail=[];for(let a=0;a<31;a++)for(let b=a;b<31;b++){let c=P[a].A.filter(x=>P[b].S.has(key(x))).length;if(c!==P[a&b].A.length)fail.push([a,b,c,P[a&b].A.length])}
let rad=[1,0,2,0,1],radTest=R.every(a=>a.every((row,i)=>I(n).reduce((s,j)=>s^mul(row>>(2*j)&3,rad[j]),0)===rad[i]));
// quotient use representative x4=0, add x4*rad to eliminate final coordinate
let quot=a=>I(4).map(i=>I(4).reduce((s,j)=>s|(((a[i]>>(2*j)&3)^mul(rad[i],a[4]>>(2*j)&3))<<(2*j)),0)),Q=P.map(g=>new Set(g.A.map(x=>key(quot(x))))),qinter=P[15].A.filter(x=>Q[30].has(key(quot(x)))).length;
let antipodal=[];for(let w of [[0,1,2,3],[1,2,3,4]]){let a=one;for(let i=0;i<15;i++)for(let j of w)a=right(a,j);antipodal.push(key(a)===key(one))}
return {field:"F4, a^2+a+1=0",generators:R,radical:rad,radicalFixed:radTest,parabolicOrders:P.map(x=>x.A.length),quotientParabolicOrders:Q.map(x=>x.size),fullFiveDimensionalEndIntersection:P[15].A.filter(x=>P[30].S.has(key(x))).length,quotientEndIntersection:qinter,expectedEndIntersection:P[14].A.length,intersectionFailures:fail,antipodalRelations:antipodal};
}
console.log(JSON.stringify(verify(),null,2));
