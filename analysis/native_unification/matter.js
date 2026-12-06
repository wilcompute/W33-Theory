function matter(){
 const ok=(v,s)=>{if(!v)throw Error(s)},mod=x=>(x%3+3)%3,pop=x=>{let n=0;while(x){x&=x-1;n++}return n},digit=(e,i)=>Math.floor(e/3**i)%3,shift=(e,i,d)=>e+(mod(digit(e,i)+d)-digit(e,i))*3**i;
 const states=[],ix=new Map(),bg=[1,0,1,0],gauss=(mask,e)=>Array.from({length:4},(_,i)=>mod(digit(e,i)-digit(e,(i+3)%4)-((mask>>2*i&1)+(mask>>(2*i+1)&1)-bg[i])));
 for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let e=0;e<81;e++){let m=(1<<(2*a))|(1<<(2*b+1));if(gauss(m,e).every(x=>x===0)){ix.set(m*81+e,states.length);states.push([m,e])}}
 const lookup=(m,e)=>ix.get(m*81+e),hops=[];let signs=0,tests=0;
 for(let j=0;j<4;j++)for(let f=0;f<2;f++){let a=2*j+f,b=2*((j+1)%4)+f,mid=((1<<Math.max(a,b))-1)^((1<<(Math.min(a,b)+1))-1),h=states.map(([m,e])=>{let u=m>>a&1,v=m>>b&1;if(u===v)return [lookup(m,e),0];let n=m^(1<<a)^(1<<b),k=lookup(n,shift(e,j,u?-1:1)),s=(-1)**pop(m&mid);ok(k!==undefined,"Gauss");tests++;if(s<0)signs++;return [k,s]});ok(h.every(([k,s],i)=>h[k][0]===i&&h[k][1]===s),"hermitian");hops.push(h)}
 let rows=[];const energy=e=>Array.from({length:4},(_,j)=>+(digit(e,j)!==0)).reduce((a,b)=>a+b,0),double=m=>Array.from({length:4},(_,j)=>+((m>>(2*j)&3)===3)).reduce((a,b)=>a+b,0);
 for(let g of [0,1,4]){let v=states.map(([m,e])=>[+(m===33&&e===0),0]),out=[],normErr=0;ok(v.reduce((s,a)=>s+a[0],0)===1,"init");for(let t=1;t<=20;t++){for(let h of hops){let c=Math.cos(.24),s=Math.sin(.24);v=v.map(([r,i],j)=>{let [k,z]=h[j];return z?[c*r+s*z*v[k][1],c*i-s*z*v[k][0]]:[r,i]})}
 let w=v.map(()=>[0,0]),kernel=Array.from({length:3},(_,k)=>{let r=0,i=0;for(let l=0;l<3;l++){let p=.17*Math.cos(2*Math.PI*l/3)+2*Math.PI*l*k/3;r+=Math.cos(p)/3;i+=Math.sin(p)/3}return [r,i]});for(let j=0;j<v.length;j++){let [m,e]=states[j];for(let k=0;k<3;k++){let d=e;for(let l=0;l<4;l++)d=shift(d,l,k);let i=lookup(m,d),[a,b]=kernel[k],[r,s]=v[j];w[i][0]+=a*r-b*s;w[i][1]+=a*s+b*r}}
 v=w.map(([r,s],i)=>{let p=-.1*g*energy(states[i][1]);return [r*Math.cos(p)-s*Math.sin(p),r*Math.sin(p)+s*Math.cos(p)]});let p=v.map(([r,s])=>r*r+s*s),n=p.reduce((a,b)=>a+b,0);normErr=Math.max(normErr,Math.abs(n-1));if([1,5,10,20].includes(t))out.push({t,electric:p.reduce((s,x,i)=>s+x*energy(states[i][1]),0),doubleOccupancy:p.reduce((s,x,i)=>s+x*double(states[i][0]),0),returnProbability:p[lookup(33,0)]})}ok(normErr<1e-12,"unitary");rows.push({g,normErr,out})}
 return {physicalDimension:states.length,hoppingTests:tests,negativeFermionSigns:signs,rows};
}
console.log(JSON.stringify(matter(),null,2));
