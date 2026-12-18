// 공용: 물고기 3마리 데이터, cost·기울기, 부모 페이지에 높이 알리기
const FX=[1,2,3], FY=[1,9,26];
const powCost=w=>FX.reduce((s,x,i)=>s+(FY[i]-Math.pow(x,w))**2,0)/FX.length;
const powGrad=w=>FX.reduce((s,x,i)=>s-2*(FY[i]-Math.pow(x,w))*Math.pow(x,w)*Math.log(x),0)/FX.length;
const linCost=w=>FX.reduce((s,x,i)=>s+(FY[i]-w*x)**2,0)/FX.length;
const linGrad=w=>-(2/3)*(97-14*w);
const COL={blue:'#257de0',orange:'#f47230',aqua:'#00a888',gray:'#878787',red:'#dc3c3d',grid:'#e7e7e7',ink:'#57606a',axis:'#c2c2c2'};
const AX={grid:{color:COL.grid},ticks:{color:COL.ink},border:{color:COL.axis}};
function fmt(v,d){return Number(v).toFixed(d)}
function postHeight(){try{parent.postMessage({gdzFig:location.pathname.split('/').pop(),h:Math.ceil(document.body.getBoundingClientRect().height)},'*')}catch(e){}}
addEventListener('load',postHeight);
if(window.ResizeObserver)new ResizeObserver(postHeight).observe(document.documentElement);
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
