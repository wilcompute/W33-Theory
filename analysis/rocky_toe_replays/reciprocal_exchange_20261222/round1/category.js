console.log(JSON.stringify((()=>{
// Run as a function body, or log the returned array with new Function(source)().

const p=(1+Math.sqrt(5))/2,D=Math.sqrt(1+p*p),labels=Array.from({length:6},(_,i)=>[i%3,i/3|0]);
const F=[[1,p],[p,-1]],f=(x,y,z)=>x*y?1:+(z===x+y);
let table=[];
for(let t of [1,-1])for(let s of [-1,1]){
  const w=labels.map(([a,x])=>((5*s*a*a+6*t*x)%15+15)%15), d=labels.map(([a,x])=>x?p:1);
  let re=0,im=0; for(let i=0;i<6;i++){re+=d[i]**2*Math.cos(2*Math.PI*w[i]/15);im+=d[i]**2*Math.sin(2*Math.PI*w[i]/15)}
  const c=(4*Math.atan2(im,re)/Math.PI+8)%8, err=[];
  for(let i=0;i<6;i++)for(let j=0;j<6;j++)for(let k=0;k<6;k++){
    let v=0;for(let [a,x] of labels){const [b,y]=labels[i],[e,z]=labels[j],[g,h]=labels[k];v+=F[y][x]*F[z][x]*F[h][x]*Math.cos(4*Math.PI*s*a*(b+e-g)/3)/(3*D*D*F[0][x]);}
    const [a,x]=labels[i],[b,y]=labels[j],[e,z]=labels[k];
    err.push(Math.abs(v-((a+b)%3===e ? f(x,y,z):0)));
  }
  if(Math.max(...err)>1e-10)throw Error('fusion verification');
  table.push({t,s,spinsOver15:w.slice().sort((x,y)=>x-y),c,quadrature:[(1+Math.sin(4*Math.PI*t/5))/2,(1+Math.sin(2*Math.PI*s/3))/2],maxError:Math.max(...err)})
}
return table;
})(),null,2));
