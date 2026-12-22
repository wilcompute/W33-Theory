console.log(JSON.stringify((()=>{
const out=[];for(const n of [3,5,7,9])for(let d=1;d<=9;d++)for(let h=1;h<=12;h++)for(let g=0;g<=12;g++)for(const l2 of [1,3,5,7,9]){
 const sq=2*g-2+h;
 if(d*sq>h*h)continue;
 if(l2*((n+1)*h/2-1+g)===3)out.push({n,d,h,g,l2,sq});
}
const su5=out.filter(x=>x.n===5);if(su5.length!==1||su5[0].d!==1||su5[0].g!==1)throw Error('classification');
const visibleVertical=-(5**3-5)/24,txVertical=11+11,brane=[12-6,txVertical-visibleVertical];
if(brane.join()!=='6,27')throw Error('Bianchi');
return {su5,visibleVertical,txVertical,brane,su7Necessary:out.filter(x=>x.n===7),su9:out.filter(x=>x.n===9)};
})(),null,2));
