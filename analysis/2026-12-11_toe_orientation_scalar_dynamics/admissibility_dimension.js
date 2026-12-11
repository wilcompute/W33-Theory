function verify(){
 const C=11/2+2*Math.sqrt(2),g=.7430443218209931,ck=(x,m)=>{if(!x)throw Error(m)};
 function coeff(M){let m1=0,m2=0,normal=0;for(let a=-M;a<=M;a++){let w=Math.cos(Math.PI*a/(2*M+2))**2/(M+1);normal+=w;m1+=Math.abs(a)*w;m2+=a*a*w}ck(Math.abs(normal-1)<1e-12,"norm");return {M,shift:2*Math.sin(Math.PI/(4*M+4)),comm:Math.sqrt(1.5*m2+2*m1*m1),m1,m2,conservativeComm:Math.sqrt(3.5)*M}}
 let opts=Array.from({length:512},(_,i)=>{let c=coeff(i+1);return {...c,eps:(g/C-c.shift)/c.comm,conservativeEps:(g/C-Math.PI/(2*(c.M+1)))/c.conservativeComm}}),best=opts.reduce((a,b)=>a.eps>b.eps?a:b),safe=opts.reduce((a,b)=>a.conservativeEps>b.conservativeEps?a:b);
 // cos²(pi*a/(2(M+1))) <=1-a²/(M+1)². Exact rational moment upper bounds.
 let M=40n,D=(M+1n)**3n,N1=0n,N2=0n;for(let a=-M;a<=M;a++){let w=(M+1n)**2n-a*a;N1+=(a<0n?-a:a)*w;N2+=a*a*w}
 let commNum=3n*N2*D+4n*N1*N1,commDen=2n*D*D;ck(commNum<=M*M*commDen,"comm<=M");
 // g>.743, C<25/3, shift<=11/(7(M+1)), eps=1/1000. 
 let den=1000n*3n*7n*(M+1n),num=743n*3n*7n*(M+1n)-25n*(11000n+M*7n*(M+1n));ck(num>0n,"rational");
 let exact={M:Number(M),epsilon:"1/1000",momentUpperNumerators:[N1.toString(),N2.toString()],momentDenominator:D.toString(),commSquaredUpperNumerator:commNum.toString(),commSquaredUpperDenominator:commDen.toString(),gapNumerator:num.toString(),gapDenominator:den.toString(),gap:Number(num)/Number(den)};
 let S=(d,c,v)=>c*(2-2**(d/2-1))+v*(d-2-2**(d/2-1)),fieldSets=[{C:81,V:78},{C:214,V:78},{C:1,V:1},{C:1,V:1000},{C:1000,V:1}].map(({C,V})=>({C,V,values:[2,4,6,8,10,12].map(d=>[d,S(d,C,V)])}));
 for(let x of fieldSets)ck(x.values[1][1]===0&&x.values.slice(2).every(r=>r[1]<0),"dimension");
 return {g,C,originalThreshold:.00021735083019205136,optimizedWeighted:best,optimizedSupportBound:safe,exact,fieldSets};
}
console.log(JSON.stringify(verify(),null,2));
