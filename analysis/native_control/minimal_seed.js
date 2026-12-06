function minimalSeed(data,certificate){
 const Q=data.quadricSupports.map(a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n)),B=certificate.pairs.slice(0,3).flat().map(BigInt),par=x=>{let p=0;while(x){x&=x-1n;p^=1}return p},labels=certificate.seedAttempts[1].labels,axes=labels.flatMap(i=>{let x=0;for(let j=0;j<6;j+=2){x|=par(Q[i]&B[j+1])<<j;x|=par(Q[i]&B[j])<<(j+1)}return [{i,pol:"X",x},{i,pol:"Z",x:x<<6}]});
 const swap=x=>((x&0x55555555)<<1)|((x&0xaaaaaaaa)>>>1),p=x=>{x^=x>>>16;x^=x>>>8;x^=x>>>4;return 0x6996>>(x&15)&1},dual=x=>(swap(x&63)<<6)|swap(x>>6);
 function closure(g){let seen=new Uint8Array(4096),queue=[];for(let {x} of g)if(!seen[x]){seen[x]=1;queue.push(x)}let d=g.map(a=>dual(a.x));for(let i=0;i<queue.length;i++)for(let j=0;j<g.length;j++)if(p(queue[i]&d[j])){let x=queue[i]^g[j].x;if(!seen[x]){seen[x]=1;queue.push(x)}}return queue.length}
 let seed=1837,rand=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/2**32*n)},best=axes.slice(),attempts=0;
 for(let r=0;r<200&&best.length>13;r++){let g=axes.slice();for(let i=g.length-1;i>0;i--){let j=rand(i+1);[g[i],g[j]]=[g[j],g[i]]}for(let i=g.length-1;i>=0;i--){let h=g.filter((_,j)=>j!==i);if(closure(h)===4095)g=h}attempts++;if(g.length<best.length)best=g}
 let extension=certificate.steps.slice(1).flatMap(({i,j})=>[i,j].flatMap(i=>[{i,pol:"X"},{i,pol:"Z"}]));return {attempts,seed:best,seedClosure:closure(best),extension,fullAxes:best.length+extension.length,sharp:best.length===13};
}
const fs=require('fs'),path=require('path');const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,'../../data',n),'utf8'));console.log(JSON.stringify(minimalSeed(read('toe_20261206_collective_quadric.json'),read('toe_20261206_control_full_control.json')),null,2));
