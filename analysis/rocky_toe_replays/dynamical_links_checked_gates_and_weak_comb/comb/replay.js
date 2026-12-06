function run() {
 const a=1/13, A=Math.PI*a/(2*Math.sin(Math.PI*a)), B=1/(2*Math.sqrt(2));
 const widths=[8,16,18], results=[];
 function conductances(n) {
   const t=new Float64Array(n);
   for(let i=0;i<n;i++){
     let x=i+1, u=0, fac=.5;
     while(x){u+=(x%2)*fac; x=Math.floor(x/2); fac*=.5;}
     t[i]=u**13;
   }
   return t;
 }
 function trace(t,X,floor=0,rel=0){
   let p=0,dp=0,leaf=0,schur=0;
   const n=t.length;
   for(let j=0;j<n;j++){
     const tj=t[j]+rel*t[j]**1.5+floor;
     const f=X/(tj+X);
     let d=((j===0||j===n-1)?1:2)+X*(2-f);
     let dd=2-f*(2-f);
     if(j){const inv=1/p;d-=inv;dd+=inv*inv*dp;}
     p=d;dp=dd;
     if(!(p>0))throw Error("Schur positive");
     leaf+=f;schur+=X*dp/p;
   }
   return {leaf:leaf/(2*n),acoustic:schur/(2*n)};
 }
 // A constant-leaf infinite chain gives the log-derivative trace exactly;
 // test a long path independently against its two-by-two symbol.
 const n=2**18,tC=new Float64Array(n).fill(.2),X=.001,d=2*X-X*X/(.2+X);
 const ref=X*(2-X/(.2+X)*(2-X/(.2+X)))/(2*Math.sqrt(d*(d+4)));
 if(Math.abs(trace(tC,X).acoustic-ref)>2e-6)throw Error("constant symbol");
 for(const k of widths){
   const t=conductances(2**k);
   for(const X of [1e-3,1e-5,1e-7,1e-9]){
     let row={n:t.length,X};
     for(const [tag,floor,rel] of [["base",0,0],["relative",0,.3],["floor",.015,0],["scaledFloor",3*X,0]]){
       const {leaf,acoustic}=trace(t,X,floor,rel);
       row[tag]={leaf,acoustic,normalizedTotal:(leaf+acoustic)/X**a, normalizedAcoustic:acoustic/Math.sqrt(X)};
     }
     results.push(row);
   }
 }
 const last=results.at(-1);
 if(Math.abs(last.base.normalizedTotal-A)>2e-4 ||
    Math.abs(last.relative.normalizedTotal-A)>2e-4 ||
    Math.abs(last.scaledFloor.normalizedTotal-A*4**(a-1))>2e-4 ||
    Math.abs(last.floor.normalizedAcoustic-B)>0.04)throw Error("asymptotic derivatives");
 return {a,A,B,scaledAtEtaOverX3:A*4**(a-1),results};
}
console.log(JSON.stringify(run(),null,2));
