// Compares the calculator's calc() with scripts/salary.py for every municipality (run: node scripts/check_salary.js)
function calc(G,i,r,k,y){const x={};x.gross=G;x.pension=G*i.pension/100;x.atp=i.atp?Math.min(r.atpMaaned*12,Math.max(0,G-x.pension)):0;
const am=Math.max(0,G-x.pension-x.atp);x.am=am*r.amBidrag/100;const P=am-x.am;
const emp=Math.min(G*r.beskaeftigelsesfradrag/100,r.beskaeftigelsesfradragMax),job=Math.min(Math.max(0,G-r.jobfradragBund)*r.jobfradrag/100,r.jobfradragMax);
x.ded=emp+job+Math.min(i.union,r.fagforeningMax)+i.other;const T=Math.max(0,P-x.ded);const kom=k['kommune'+y],kir=k['kirke'+y];
x.kom=Math.max(0,T-r.personfradrag)*kom/100;x.kirke=i.church?Math.max(0,T-r.personfradrag)*kir/100:0;x.bund=Math.max(0,P-r.personfradrag)*r.bundskat/100;
const mr=Math.max(0,Math.min(r.mellemskat,r.skatteloft-kom-r.bundskat));x.mellem=Math.max(0,P-r.mellemskatGraense)*mr/100;
x.top=Math.max(0,P-r.topskatGraense)*r.topskat/100;x.toptop=Math.max(0,P-r.toptopskatGraense)*r.toptopskat/100;
x.tax=x.am+x.kom+x.kirke+x.bund+x.mellem+x.top+x.toptop;x.net=G-x.pension-x.atp-x.tax;return x}
const R=require(__dirname+'/../nettoloen/rates.json'),K=require(__dirname+'/../nettoloen/kommuner.json');const out=[];
for(const k of K)for(const G of [300000,480000,720000,1200000])for(const c of [false,true])
 out.push(calc(G,{pension:4,atp:true,church:c,union:0,other:0},R.years['2027'],k,'2027').net);
console.log(JSON.stringify(out));