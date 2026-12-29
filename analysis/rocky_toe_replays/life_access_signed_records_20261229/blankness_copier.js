const run=()=>{
let results=[];
function act(a,i,j,q,kind,s=1){if(kind==='s') [a[i],a[j]]=[a[j],a[i]]; else a[j]=(a[j]+s*a[i]+q)%q;}
for(let D=1;D<=10;D++)for(const q of [2,3,5]){
 let lo=0,hi=D,layers=[];
 while(hi-lo>1){let l=[[lo,lo+1,'s']];lo++;if(hi-lo>1){l.push([hi,hi-1,'s']);hi--;}layers.push(l);}
 layers.push([[lo,hi,'c']]);
 if(layers.length!==Math.ceil((D+1)/2))throw Error('depth');
 let cases=0,blank=0,reversed=0;
 for(let x=0;x<q;x++)for(let z=0;z<q;z++){
 let a=Array.from({length:D+1},(_,i)=>(z+i)%q);a[0]=a[D]=x;let b=a.slice();
 for(const layer of layers)for(const [i,j,k] of layer)act(a,i,j,q,k,-1);
 cases++;blank+=+(a[hi]===0);
 for(const layer of layers.slice().reverse())for(const [i,j,k] of layer)act(a,i,j,q,k);
 reversed+=+(a.join()===b.join());
 }
 if(blank!==cases||reversed!==cases)throw Error('routing/reversal');
 results.push({q,D,depth:layers.length,cases,blank,reversed});
}
let selection=[];
for(let q of [2,3,5])for(let correlated of [false,true]){
 let counts=[0,0],cases=0,inventory=[0,0],preimages=new Set();
 for(let t=0;t<2;t++)for(let a=0;a<q;a++)for(let b=0;b<q;b++){
 if(correlated&&a!==b)continue;
 let pair=[a,b];act(pair,0,1,q,'c',t?-1:0);counts[t]+=+(pair[1]===0);cases++;inventory[t]++;preimages.add([t,...pair].join());
 }
 if(preimages.size!==cases||inventory[0]!==inventory[1])throw Error('neutral control');
 selection.push({q,correlated,blankEvents:counts,traitInventories:inventory});
}
return {results,selection};
};
const copier=[];
for(const q of [2,3,5]){
  const candidates=[false,true].flatMap(recycle=>[false,true].map(correlated=>{
    let inputs=0, births=0, reverseChecks=0;
    const transform=(a,b,r,inverse=false)=>{
      if(!inverse && recycle && b<q)b=(b+q-a)%q;
      if(b===0||b===q)b=q-b;
      if(inverse && recycle && b<q)b=(b+a)%q;
      return [a,b,r];
    };
    for(let a=0;a<q;a++)for(let b=0;b<=q;b++){
      const [x,y,r]=transform(a,b,1);
      if(transform(x,y,r,true).join()!==[a,b,1].join())throw Error('copy inverse');
      reverseChecks++;
      if(b===q||(correlated&&a!==b))continue;
      inputs++;births+=+(y===q);
    }
    return {q,recycle,correlated,inputs,births,reverseChecks};
  }));
  copier.push(...candidates);
}

console.log(JSON.stringify(copier,null,2));
