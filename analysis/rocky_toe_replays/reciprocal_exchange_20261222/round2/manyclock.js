console.log(JSON.stringify((()=>{
let cases=0,merges=0,undos=0,allReverse=0;
const copy=a=>JSON.parse(JSON.stringify(a));
for(let n=3;n<=5;n++)for(let seed=0;seed<27;seed++){
const init={t:Array(n).fill(0),m:Array.from({length:n},(_,i)=>(seed+i*i)%3),p:Array.from({length:n},(_,i)=>[[(seed+i)%3],[((seed/3|0)+i)%3]])};
const step=(s,i,reverse=false)=>{
 let a=(i+n-1)%n,b=(i+1)%n;
 let input=[s.p[a][1],s.p[b][0]],output=[s.p[i][0],s.p[i][1]];
 if(reverse)[input,output]=[output,input];
 let u=[reverse?input[0].pop():input[0].shift(),reverse?input[1].pop():input[1].shift(),s.m[i]];
 if(u.some(x=>x===undefined))throw Error("queue");
 if(u.reduce((x,y)=>x+y)%3===1)u=reverse?[u[1],u[2],u[0]]:[u[2],u[0],u[1]];
 for(let k=0;k<2;k++)reverse?output[k].unshift(u[k]):output[k].push(u[k]);
 s.m[i]=u[2];s.t[i]+=reverse?-1:1;
};
const seen=new Map([[init.t.join(),init]]),todo=[init];
for(let s of todo)for(let i=0;i<n;i++){
 let a=(i+n-1)%n,b=(i+1)%n;
 if(s.t[i]===3||s.t[a]<s.t[i]||s.t[b]<s.t[i])continue;
 let y=copy(s);step(y,i);cases++;
 let z=copy(y);step(z,i,true);undos++;
 if(JSON.stringify(z)!==JSON.stringify(s))throw Error("inverse");
 let key=y.t.join();
 if(seen.has(key)){merges++;if(JSON.stringify(y)!==JSON.stringify(seen.get(key)))throw Error("dependence");}
 else{seen.set(key,y);todo.push(y);}
}
for(let s of todo)for(let i=0;i<n;i++)if(s.t[i]>0&&s.t[(i+n-1)%n]<=s.t[i]&&s.t[(i+1)%n]<=s.t[i]){
 let y=copy(s);step(y,i,true);allReverse++;
 if(JSON.stringify(y)!==JSON.stringify(seen.get(y.t.join())))throw Error("arbitrary local reversal");
}
}
return {cases,merges,undos,allReverse};
})(),null,2));
