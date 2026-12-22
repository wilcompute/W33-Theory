console.log(JSON.stringify((()=>{
// Untwisted quantum doubles of C3⋊C4 and D6, exact group/centralizers plus numerical modular and fusion checks.
const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],conj=([a,b])=>[a,-b],exp=(a)=>[Math.cos(a),Math.sin(a)],norm=([a,b])=>Math.hypot(a,b),z=[0,0];
function calc(P,Q,label){let n=P*Q,els=Array.from({length:n},(_,i)=>i),xy=i=>[i%P,Math.floor(i/P)],m=(i,j)=>{let[a,b]=xy(i),[c,d]=xy(j);return ((a+((b%2)?-c:c)+P)%P)+P*((b+d)%Q)},iv=i=>els.find(j=>m(i,j)===0),pow=(i,e)=>{let r=0;for(let k=0;k<e;k++)r=m(r,i);return r;},co=(x,g)=>m(m(x,g),iv(x)),ord=x=>{let k=1;while(pow(x,k)!==0)k++;return k};
 let seen=new Set(),classes=[];for(let a of els)if(!seen.has(a)){let C=[...new Set(els.map(x=>co(x,a)))],Z=els.filter(x=>m(x,a)===m(a,x));C.forEach(x=>seen.add(x));let T=new Map(C.map(g=>[g,els.find(x=>co(x,a)===g)]));classes.push({a,C,Z,T});}
 let A=[];for(let cl of classes){let {a,C,Z}=cl,chars=[];
 if(Z.length===n){if(P===3){for(let k=0;k<4;k++)chars.push({d:1,chi:g=>exp(Math.PI*k*xy(g)[1]/2)});for(let sign of [1,-1])chars.push({d:2,chi:g=>{let [u,v]=xy(g);return [v%2?0:sign**(v/2)*(u? -1:2),0]}});}
 else{for(let j=0;j<2;j++)for(let k=0;k<2;k++)chars.push({d:1,chi:g=>{let[u,v]=xy(g);return [(-1)**(j*u+k*v),0]}});for(let j of [1,2])chars.push({d:2,chi:g=>{let[u,v]=xy(g);return [v?0:2*Math.cos(Math.PI*j*u/3),0]}});}}
 else {let g=Z.find(x=>ord(x)===Z.length);if(g!==undefined){let map=new Map(Z.map((_,j)=>[pow(g,j),j]));for(let k=0;k<Z.length;k++)chars.push({d:1,chi:x=>exp(2*Math.PI*k*map.get(x)/Z.length)});}
 else{let x=Z.find(t=>t),y=Z.find(t=>t&&t!==x),map=new Map([[0,[0,0]],[x,[1,0]],[y,[0,1]],[m(x,y),[1,1]]]);for(let j=0;j<2;j++)for(let k=0;k<2;k++)chars.push({d:1,chi:t=>{let[u,v]=map.get(t);return [(-1)**(j*u+k*v),0]}});}}
 for(let i=0;i<chars.length;i++)for(let j=0;j<chars.length;j++){let s=Z.reduce((t,x)=>add(t,mul(chars[i].chi(x),conj(chars[j].chi(x)))),z);if(norm(add(s,[i===j?-Z.length:0,0]))>1e-9)throw Error('characters');}
 for(let ch of chars){let w=ch.chi(a);if(Math.abs(norm(w)-ch.d)>1e-8)throw Error('spin');A.push({...cl,...ch,dim:C.length*ch.d,twist:(Math.round(Math.atan2(w[1],w[0])*6/Math.PI)+12)%12});}}
 const L=A.length,S=A.map(Aa=>A.map(Bb=>{let t=z;for(let g of Aa.C)for(let h of Bb.C)if(m(g,h)===m(h,g)){let x=Aa.T.get(g),y=Bb.T.get(h),u=co(iv(x),h),v=co(iv(y),g);t=add(t,conj(mul(Aa.chi(u),Bb.chi(v))));}return t.map(x=>x/n);}));
 let unitarity=0,err=0,nonzero=0,max=0;for(let i=0;i<L;i++)for(let j=0;j<L;j++){let t=S[i].reduce((s,x,k)=>add(s,mul(x,conj(S[j][k]))),z);unitarity=Math.max(unitarity,norm(add(t,[i===j?-1:0,0])));}
 for(let i=0;i<L;i++)for(let j=i;j<L;j++)for(let k=0;k<L;k++){let t=z;for(let x=0;x<L;x++){let a=mul(mul(S[i][x],S[j][x]),conj(S[k][x])).map(v=>v/S[0][x][0]);t=add(t,a);}let u=Math.round(t[0]);err=Math.max(err,Math.abs(t[0]-u),Math.abs(t[1]));if(u<0)throw Error('negative fusion');if(u)nonzero++;max=Math.max(max,u);}
 if(unitarity>1e-8||err>1e-8)throw Error("modular");
 let spin={},dims={};for(let a of A){spin[a.twist]=(spin[a.twist]??0)+1;dims[a.dim]=(dims[a.dim]??0)+1;}
 return {label,classes:classes.map(c=>({size:c.C.length,centralizer:c.Z.length,order:ord(c.a)})),sectors:L,spinTwelfths:spin,dims,unitarity,err,nonzero,max,totalDimensionSquared:A.reduce((s,a)=>s+a.dim*a.dim,0)};
}
return [calc(3,4,"Dic3"),calc(6,2,"D6")];
})(),null,2));
