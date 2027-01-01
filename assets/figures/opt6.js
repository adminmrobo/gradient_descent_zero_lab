// 6부 공용: 무게 = a × 길이 + b × 길이³ 에서 다섯 방법을 직접 계산한다 (tools/check/part6_optimizers.py와 같은 식)
const Z=FX.map(x=>x**3),EPS=1e-8,BOT={a:0.7063492,b:0.8888889,c:0.1984127};
const cost6=(a,b)=>FX.reduce((s,x,i)=>s+(a*x+b*Z[i]-FY[i])**2,0)/3;
function run6(kind,lr,n){let w=[0,0],S=[0,0],M=[0,0];const P=[{a:0,b:0,c:cost6(0,0)}];
  for(let t=1;t<=n;t++){const r=FX.map((x,i)=>w[0]*x+w[1]*Z[i]-FY[i]);
    const g=[2/3*r.reduce((s,v,i)=>s+v*FX[i],0),2/3*r.reduce((s,v,i)=>s+v*Z[i],0)];
    w=w.map((v,i)=>{
      if(kind==='gd')return v-lr*g[i];
      if(kind==='mom'){M[i]=.9*M[i]+g[i];return v-lr*M[i]}
      if(kind==='ada'){S[i]+=g[i]**2;return v-lr*g[i]/(Math.sqrt(S[i])+EPS)}
      if(kind==='rms'){S[i]=.9*S[i]+.1*g[i]**2;return v-lr*g[i]/(Math.sqrt(S[i])+EPS)}
      M[i]=.9*M[i]+.1*g[i];S[i]=.999*S[i]+.001*g[i]**2;
      return v-lr*(M[i]/(1-.9**t))/(Math.sqrt(S[i]/(1-.999**t))+EPS)});
    P.push({a:w[0],b:w[1],c:cost6(w[0],w[1])})}
  return P}
const M6=[['gd','경사하강법',0.0037,'#878787'],['mom','모멘텀 0.9',0.0037,'#257de0'],['ada','AdaGrad',1,'#00a888'],['rms','RMSprop',0.25,'#dc3c3d'],['adam','Adam',0.5,'#8250c4']];
