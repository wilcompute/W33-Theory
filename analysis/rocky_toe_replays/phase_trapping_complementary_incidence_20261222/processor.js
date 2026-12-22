console.log(JSON.stringify((()=>{
const mod=(x,p)=>(x%p+p)%p, energy=r=>[2,3].reduce((a,q)=>a+r.reduce((b,x,i)=>b+ +(mod(x-r[(i+1)%3],q)!==0),0),0);
const hist={};for(let a=0;a<6;a++)for(let b=0;b<6;b++){let e=energy([a,b,0]);hist[e]=(hist[e]??0)+1}
const tally={};let checked=0;
for(let L=1;L<=3;L++){
 const rec=(r,es)=>{if(es.length===L){checked++;if(energy(r)===0){let k=mod(r[0],6),id=L+':'+k+':'+es.slice(0,-1);tally[id]=(tally[id]??0)+1}return;}
 for(let i=0;i<3;i++)for(let d of [-1,1]){let s=r.slice();s[i]+=d;rec(s,[...es,energy(s)]);}
 };rec([0,0,0],[]);
}
if(JSON.stringify(tally)!==JSON.stringify({'2:0:4':6,'3:5:4,4':6,'3:1:4,4':6}))throw Error('histories');
const sector=[];for(let u=0;u<4;u++)for(let v=0;v<3;v++)sector.push([u,v,-3*((-1)**u)*(v===0?2:-1)]);
return {checked,hist,tally,sectorE3Over8:sector};
})(),null,2));
