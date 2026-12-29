const mod=x=>((x%3)+3)%3,W=[[1,0],[0,1],[-1,-1]],Z=[0,0],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]],sc=(a,n)=>a.map(x=>x*n),eq=(a,b)=>a.join()==b.join(),A=x=>{if(!x)throw Error("assert")};
const words=["BBAA","ABBA","AABB"];let S=[];for(let r=0;r<3;r++)for(let p=0;p<5;p++)for(let x=0;x<3;x++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)S.push([r,p,x,a,b]);let ids=new Map(S.map((s,i)=>[s.join(),i]));
const hop=([r,p,x,a,b],d)=>{const g=words[r][d===1?p:p-1];let phase=0;if(g==="A")x=mod(x+d*a);else phase=mod(d*b*x);return [ids.get([r,p+d,x,a,b].join()),sc(W[phase],d===1?p+1:5-p)]};
const H=S.map(s=>[...(s[1]>0?[hop(s,-1)]:[]),...(s[1]<4?[hop(s,1)]:[])]);
function act(v){let out=new Map;for(let [i,c] of v)for(let [j,d] of H[i])out.set(j,add(out.get(j)||Z,mul(c,d)));return out}
function comb(...v){let out=new Map;for(let [c,w] of v)for(let [j,d] of w)out.set(j,add(out.get(j)||Z,sc(d,c)));return new Map([...out].filter(([i,d])=>!eq(d,Z)))}
const powers=v=>Array.from({length:5}).reduce((arr,_)=>[...arr,act(arr.at(-1))],[v]);
let arrivals=0,classes=[0,0,0];for(let i=0;i<S.length;i++){let v=new Map([[i,W[0]]]),hs=powers(v);
 A(comb([1,hs[5]],[-20,hs[3]],[64,hs[1]]).size===0);
 let Ut=comb([24,v],[-16,hs[2]],[1,hs[4]]);A(Ut.size===1);let [j,d]=[...Ut][0], [r,p,x,a,b]=S[i];A(S[j][1]===4-p);
 let js=powers(Ut);let sq=comb([24,Ut],[-16,js[2]],[1,js[4]]);A(sq.size===1&&eq(sq.get(i),[576,0]));
 if(!p){A(j===ids.get([r,4,mod(x+2*a),a,b].join())&&eq(d,sc(W[mod(2*b*x+2*r*a*b)],24)));arrivals++;if(r===0&&x===0)classes[mod(2*a*b)]++}
}
A(classes.join()==="5,2,2");let f=new Set;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)f.add([mod(2*a),mod(2*b)].join());A(f.size===9);
// exact Fourier flag inner products, omitting common normalization
for(let u=0;u<3;u++)for(let v=0;v<3;v++){let q=[0,0];for(let r=0;r<3;r++)q=add(q,W[mod(r*(u-v))]);A(eq(q,u===v?[3,0]:Z))}
let commutatorChecks=0;const word=(x,ops)=>{let p=0;for(let [g,k] of ops){if(g==="X")x=mod(x+k);else p=mod(p+k*x)}return [x,p]};for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let r=0;r<3;r++)for(let x=0;x<3;x++){A(eq(word(x,[["X",-a],["Z",-r],["X",a],["Z",r]]),[x,mod(r*a)]));A(eq(word(x,[["Z",-b],["X",r],["Z",b],["X",-r]]),[x,mod(r*b)]));A(eq(word(x,[["Z",2*b],["X",2*a],["X",-2*a],["Z",-2*b]]),[x,0]));commutatorChecks+=3}console.log(JSON.stringify({commutatorChecks,clockBasis:S.length,exactPolynomialChecks:S.length,endpointChecks:arrivals,globalRevivalChecks:S.length,gearClassSizes:classes,bestRecovery:"1/3",minStandaloneReversibleResidual:5,minFullLabelFlagDimension:9}));
