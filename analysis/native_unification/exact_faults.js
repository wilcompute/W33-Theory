function exactFaults(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},ops=[];
 function macro(target,changes){let W=changes.filter(([i])=>i!==target).map(([b,s])=>({type:"SUM",a:target,b,s}));ops.push(...W.map(o=>({...o,s:-o.s})).reverse(),{type:"F",a:target,s:1},{type:"P",a:target,s:1},{type:"F",a:target,s:-1},...W)}
 for(let i=0;i<4;i++)macro(4+i,[[4+i,1],[i,1],[(i+1)%4,-1]]);macro(4,[[4,1],[5,1],[6,1],[7,1]]);for(let i=4;i<8;i++)ops.push({type:"P",a:i,s:1});
 function step(x,z,o){let a=o.a,b=o.b,s=o.s;if(o.type==="SUM"){x[b]=m(x[b]+s*x[a]);z[a]=m(z[a]-s*z[b])}else if(o.type==="F"){let y=x[a];x[a]=m(-s*z[a]);z[a]=m(s*y)}else z[a]=m(z[a]+2*s*x[a])}
 let map=new Map(),n=0;for(let i=0;i<ops.length;i++){let o=ops[i],sites=o.type==="SUM"?[o.a,o.b]:[o.a];for(let f=1;f<9**sites.length;f++){let x=Array(8).fill(0),z=x.slice();sites.forEach((a,j)=>{let b=Math.floor(f/9**j)%9;x[a]=b%3;z[a]=Math.floor(b/3)});for(let j=i+1;j<ops.length;j++)step(x,z,ops[j]);let a=x.map((v,i)=>v+3*z[i]),k=a.join("");if(!map.has(k))map.set(k,{a,n:0});map.get(k).n++;n++}}
 let U=[...map.values()];ok(n===1912,"fault count");
 const H=[];for(let i=0;i<3;i++)H.push(Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)));H.push([0,1,2,0,1,2,0,1,2]);let l=[0,0,0,0,1,2,0,2,1],syn=v=>H.flatMap(h=>[m(h.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(h.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))]).join(""),log=v=>[m(l.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(l.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))];
 const D=new Map(),put=v=>{let k=syn(v),a=log(v);if(!D.has(k))D.set(k,a)};put(Array(9).fill(0));for(let i=0;i<9;i++)for(let a=1;a<9;a++){let v=Array(9).fill(0);v[i]=a;put(v)}
 for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)for(let a=1;a<9;a++)for(let b=1;b<9;b++){let v=Array(9).fill(0);v[i]=a;v[j]=b;put(v)}
 let logicalFail=0,gaussFail=0,undetectedLogical=0,phaseOnly=0,total=0,perColumn=[];
 let arr=U.map(x=>Uint8Array.from(x.a)),counts=U.map(x=>x.n);
 for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){let t=Uint8Array.from({length:81},(_,k)=>{let v=Array(9).fill(0);v[i]=k%9;v[j]=Math.floor(k/9);let x=log(v),y=D.get(syn(v));return m(x[0]-y[0])+3*m(x[1]-y[1])});let f=0,gf=0,und=0,ph=0,nt=0;
 for(let a=0;a<U.length;a++)for(let b=0;b<U.length;b++){let A=arr[a],B=arr[b],r0=t[A[0]+9*B[0]],r1=t[A[1]+9*B[1]],r2=t[A[2]+9*B[2]],r3=t[A[3]+9*B[3]],r4=t[A[4]+9*B[4]],r5=t[A[5]+9*B[5]],r6=t[A[6]+9*B[6]],r7=t[A[7]+9*B[7]],w=counts[a]*counts[b];nt+=w;if(!(r0||r1||r2||r3||r4||r5||r6||r7))continue;f+=w;let g=(r4%3-r7%3-r0%3)%3||(r5%3-r4%3-r1%3)%3||(r6%3-r5%3-r2%3)%3||(r7%3-r6%3-r3%3)%3;if(g)gf+=w;else und+=w;if(!(r0%3||r1%3||r2%3||r3%3||r4%3||r5%3||r6%3||r7%3))ph+=w}
 total+=nt;logicalFail+=f;gaussFail+=gf;undetectedLogical+=und;phaseOnly+=ph;perColumn.push({i,j,total:nt,logicalFail:f,gaussFail:gf,undetectedLogical:und,phaseOnly:ph})}
 ok(total===36*n*n&&logicalFail===gaussFail+undetectedLogical,"pair count");
 return {total,logicalFail,gaussFail,undetectedLogical,phaseOnly,logicalRate:logicalFail/total,gaussRate:gaussFail/total,undetectedRate:undetectedLogical/total,perColumn};
}
console.log(JSON.stringify(exactFaults(),null,2));
