// Additive energy conservation for primitive collision and coherent decoder.
let mod=x=>((x%101)+101)%101,inv=x=>{for(let k=1;k<101;k++)if(mod(x*k)===1)return k;throw Error()};
let rank=(rows,n)=>{let a=rows.map(r=>r.map(mod));let k=0;for(let j=0;j<n&&k<a.length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]!==0);if(i<0)continue;[a[i],a[k]]=[a[k],a[i]];let z=inv(a[k][j]);a[k]=a[k].map(x=>mod(z*x));for(i=0;i<a.length;i++)if(i!==k&&a[i][j]){let z=a[i][j];a[i]=a[i].map((x,l)=>mod(x-z*a[k][l]));}k++}return k};
let p3=x=>(x%3+3)%3,ix=(x,y)=>3*p3(x)+p3(y);
const states=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
const U=states.map(([x,j])=>ix(x-2*j,x-j)),R=states.map(([y,e])=>ix(2*e-y,e)),RU=U.map(x=>R[x]);
function elt(a,b){let r=Array(18).fill(0),[x,y]=states[a],[z,w]=states[b];if(y===w)r[3*x+z]++;if(x===z)r[9+3*y+w]++;return r;}
function rows(P){return states.flatMap((_,a)=>states.map((_,b)=>elt(a,b).map((x,i)=>x-elt(P[a],P[b])[i])))}
let results={R:18-rank(rows(R),18),U:18-rank(rows(U),18),RU:18-rank(rows(RU),18),joint:18-rank([...rows(R),...rows(U)],18)};
console.log(JSON.stringify(results));
