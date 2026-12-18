"""특허 10-2610185 방식(학습률 탐색 + 스케줄링)을 물고기 12마리, 무게 = 길이^n 에 적용한 계산 (활용편 25장 검산)"""
import math, json
L=[1.2,2.6,1.7,2.9,1.4,2.2,2.8,1.9,2.4,1.1,2.7,2.0];W=[1.8,17.0,5.1,25.0,2.6,10.9,22.5,6.6,13.4,1.3,20.3,8.2]
B=[[0,1,2,3],[4,5,6,7],[8,9,10,11]]
cost=lambda n,idx: sum((L[i]**n-W[i])**2 for i in idx)/len(idx)
grad=lambda n,idx: sum(2*(L[i]**n-W[i])*L[i]**n*math.log(L[i]) for i in idx)/len(idx)
def run(lr0=0.0001, up=2.0, down=0.5, epochs=20):
    n=2.0; lr=lr0; prev=None; k=0; p1=[]
    while True:
        b=B[k%3]; c0=cost(n,b); n1=n-lr*grad(n,b); c1=cost(n1,b); r=c1/c0
        p1.append(dict(step=k+1,lr=lr,n0=n,n1=n1,c0=c0,c1=c1,r=r)); n=n1
        if prev is not None and r>prev: base=lr/up; break
        prev=r; lr*=up; k+=1
    lr=base; p2=[]; prevavg=None
    for pair in range(epochs//2):
        rs=[]
        for e in range(2):
            for b in B:
                c0=cost(n,b); n=n-lr*grad(n,b); rs.append(cost(n,b)/c0)
            p2.append(dict(epoch=pair*2+e+1,lr=lr,n=n,cost=cost(n,range(12))))
        avg=sum(rs)/len(rs); p2[-1]['avg']=avg
        if prevavg is not None and avg>prevavg: lr*=down
        prevavg=avg
    return dict(phase1=p1,base=base,phase2=p2)
if __name__=='__main__':
    r=run()
    for x in r['phase1']: print({k:round(v,4) for k,v in x.items()})
    print('base',r['base'])
    for x in r['phase2']: print({k:round(v,4) for k,v in x.items()})
