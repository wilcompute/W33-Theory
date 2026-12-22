console.log(JSON.stringify((()=>{
const Z=()=>Array(9).fill(0n), E=(i,j)=>{let a=Z();a[3*i+j]=1n;return a;}, I=[1n,0n,0n,0n,1n,0n,0n,0n,1n], add=(A,B)=>A.map((x,i)=>x+B[i]), scale=(A,k)=>A.map(x=>x*k), T=A=>A.map((_,i)=>A[3*(i%3)+Math.floor(i/3)]);
const mm=(A,B)=>A.map((_,u)=>[0,1,2].reduce((s,k)=>s+A[3*Math.floor(u/3)+k]*B[3*k+u%3],0n));
const vEq=(a,b)=>String(a)===String(b);
let checks=0,witness;
for(let x=-8n;x<=8n;x++)for(let y=-8n;y<=8n;y++){
 const X=E(0,1),Y=E(1,2),J=E(0,2);
 const U=mm(add(I,scale(X,x)),add(I,scale(Y,y))),Ui=mm(add(I,scale(Y,-y)),add(I,scale(X,-x)));
 if(!vEq(mm(U,Ui),I))throw Error('inverse');
 const Ax=add(X,scale(J,y)),Ay=Y,dUx=add(X,scale(J,y)),dUy=add(Y,scale(J,x));
 if(!vEq(mm(U,Ax),dUx)||!vEq(mm(U,Ay),dUy))throw Error('matter gauge');
 for(const [A,dU] of [[Ax,dUx],[Ay,dUy]]){
  const dUit=scale(T(mm(mm(Ui,dU),Ui)),-1n);
  if(!vEq(add(dUit,mm(T(Ui),T(A))),Z()))throw Error('covector gauge');
 }
 const com=add(mm(Ax,Ay),scale(mm(Ay,Ax),-1n));
 if(!vEq(com,J)||!vEq(add(com,scale(J,-1n)),Z()))throw Error('flatness');
 witness=Number(com[2]);checks+=6;
}
return {checks,rawTwoHop:witness,jointTwoHop:0};
})(),null,2));
