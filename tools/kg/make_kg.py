import json,sys,copy
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','kg')
def N(id,type,ko,en,ch,level=2,cov='explained',d=None,fam=None,conf='high',src=None,alt=None):
    n={"id":id,"type":type,"label":{"ko":ko,"en":en},"anchor":f"#ch{ch}" if ch is not None else "#export","level":level,"status":"known","confidence":conf,"coverage":cov,"match":[],"domain":["ai"]}
    if d:n["definition"]={"ko":d}
    if fam:n["family"]=fam
    if src:n["source"]=[{"ref":r,"loc":""} for r in src]
    if alt:n["altLabel"]={"ko":alt}
    return n
nodes=[
N("lab:task/fish-weight-regression","Task","물고기 무게 예측","Fish weight prediction",0,1,d="길이·높이·너비 5개 값으로 물고기 무게(g)를 예측하는 회귀 과제.",fam="classical"),
N("lab:dataset/fish-market-x10","Dataset","물고기 데이터 (159마리 10배 확장)","Fish market data (x10)",0,1,d="물고기 159마리를 10배로 늘린 1,590행 표. 정리 뒤 1,554행을 훈련 1,241 / 테스트 313으로 나눔.",fam="ml-basics"),
N("lab:concept/train-test-split","Concept","훈련·테스트 데이터 나누기","Train-test split",0,1,d="계수를 구하는 훈련 데이터와 점검에만 쓰는 테스트 데이터를 나누는 일.",fam="ml-basics"),
N("lab:concept/group-split","Concept","묶음째로 나누기","Group-aware split",0,2,d="같은 원래 물고기에서 늘린 행을 한 묶음으로 보고 묶음째로 훈련·테스트에 나눠 넣는 방법.",fam="evaluation"),
N("lab:concept/data-leakage","Concept","정보 새어 듦","Data leakage",19,2,d="테스트에서 이미 본 정보(같은 물고기, 미래 날짜)가 훈련에 섞여 cost가 실제보다 좋게 나오는 문제.",fam="evaluation",cov="explained"),
N("lab:metric/mse","Metric","MSE (cost)","Mean squared error",0,1,d="실제와 예측의 차이를 제곱해 평균 낸 값. 이 책에서는 cost라고도 부른다.",fam="nn-basics",alt=["평균 제곱 오차","cost"]),
N("lab:method/linear-regression","Method","선형 회귀","Linear regression",1,1,d="계수 5개와 절편 1개로 무게를 예측하는 모델.",fam="classical"),
N("lab:method/normal-equation","Method","정규방정식","Normal equation",7,2,cov="mentioned",d="계수가 여러 개일 때 훈련 데이터로 계수를 한 번에 구하는 계산식.",fam="classical"),
N("lab:concept/train-optimum","Concept","훈련 데이터 기준의 최적","Training-set optimum",1,2,d="회귀 모델이 찾은 계수는 훈련 데이터의 cost가 가장 작은 값이며, 테스트 데이터에서는 최선이 다를 수 있다.",fam="ml-basics"),
N("lab:method/calibration-scaling","Method","calibration (계수 배율 점검)","Coefficient scaling check",2,2,d="계수 5개를 같은 비율 δ로 바꿔 넣고 cost를 재 보는 점검.",fam="ml-basics",alt=["δ 점검"]),
N("lab:limitation/joint-scaling","Limitation","계수를 함께만 바꿈","Coefficients scaled jointly",2,2,d="5개가 늘 함께 움직여 계수별 조합은 알 수 없다.",fam="ml-basics"),
N("lab:concept/calibration-methods","Concept","calibration 방법들","Calibration designs",3,2,d="전체 비율 21번, 하나씩 105번, 묶음별 441번, 모든 조합 약 400만 번.",fam="ml-basics"),
N("lab:concept/u-shaped-cost","Concept","U자 cost 곡선","U-shaped cost curve",4,2,d="cost(δ) = A·δ² + B·δ + C 로 아래로 볼록한 곡선. 훈련 바닥 0%, 테스트 바닥 약 −2.1%.",fam="math"),
N("lab:concept/validation-data","Concept","검증 데이터","Validation data",2,2,d="훈련 데이터에서 떼어 내 설정·계수를 고르는 데 쓰는 데이터.",fam="ml-basics",alt=["검증 세트"]),
N("lab:concept/learning-vs-checking","Concept","학습과 점검의 구분","Training vs. checking",6,1,d="학습은 훈련 데이터로 계수를 정하는 일, 점검은 정해진 계수를 바꿔 넣어 비교만 하는 일.",fam="ml-basics"),
N("lab:concept/closed-form","Concept","계산식으로 풀리는 모델","Closed-form solvable model",8,2,d="계수를 한 번에 구하는 식이 있는 모델(무게 = w × 길이, w = 97 ÷ 14 = 6.93).",fam="math"),
N("lab:method/power-model","Method","지수 모델 (무게 = 길이^w)","Power model",8,2,d="w가 지수 자리에 있어 계산식이 없고, 숫자를 넣어 가며 찾아야 하는 모델. 물고기 3마리에서 w ≈ 2.97.",fam="classical"),
N("lab:concept/linear-vs-nonlinear","Concept","선형·비선형 (이 책의 분류)","Linear vs. nonlinear",9,2,d="이 책은 그래프 모양으로 나누고, 통계학 교재는 계수가 들어간 자리로 나눈다.",fam="classical"),
N("lab:concept/feature-transform","Concept","변수 바꾸기 (특성공학)","Feature transformation",9,2,d="길이³을 새 값 z로 놓으면 무게 = w × z가 되어 계산식으로 풀린다.",fam="ml-basics"),
N("lab:concept/slope","Concept","기울기","Slope (derivative)",10,1,d="n을 아주 조금 늘렸을 때 cost가 늘어나는지 줄어드는지와 그 크기. 바닥에서는 0.",fam="math",alt=["미분값"]),
N("lab:concept/zero-slope-minimum","Concept","미분해서 0이면 바닥","Zero slope at the minimum",11,2,d="아래로 볼록한 cost 곡선에서 기울기가 0인 곳이 바닥이다.",fam="math"),
N("lab:method/grid-search-n","Method","n을 일정 간격으로 넣어 보기","Grid search over n",13,2,d="0.01씩 n을 바꿔 cost를 모두 재 보는 방법. 횟수가 많고 간격만큼 답이 거칠다.",fam="optimization"),
N("lab:method/gradient-descent","Method","경사하강법","Gradient descent",14,2,d="새 n = 지금 n − 학습률 × 기울기 를 반복해 cost가 가장 작은 n을 찾는 방법.",fam="optimization"),
N("lab:concept/learning-rate","Concept","학습률","Learning rate",14,2,d="기울기에 곱해 한 번에 얼마나 바꿀지 정하는 작은 숫자(0.0002 느림 · 0.002 알맞음 · 0.006 오감).",fam="optimization"),
N("lab:limitation/lr-too-large","Limitation","학습률이 너무 크면 오감·발산","Too-large learning rate",14,2,d="바닥 양옆을 오가거나 점점 멀어진다(보고서 3-1에서 0.5는 발산).",fam="optimization"),
N("lab:concept/parameter","Concept","파라미터","Parameter",15,1,d="데이터로 찾아내는 값(계수, 절편, w).",fam="nn-basics"),
N("lab:concept/hyperparameter","Concept","하이퍼파라미터","Hyperparameter",15,2,d="계산을 시작하기 전에 사람이 정하는 값(학습률, 배치 크기, 에포크 수).",fam="optimization"),
N("lab:concept/batch","Concept","배치","Batch (mini-batch)",17,2,d="n을 한 번 고칠 때 함께 보는 데이터 묶음.",fam="optimization",alt=["미니배치"]),
N("lab:concept/epoch","Concept","에포크","Epoch",17,2,d="훈련 데이터 전체를 한 번 다 보는 단위. 1에포크에 고치는 횟수는 데이터 수 ÷ 배치 크기를 올린 값.",fam="optimization"),
N("lab:method/sgd","Method","1개씩 고치는 경사하강법 (SGD)","Stochastic gradient descent",17,2,d="배치 크기 1. 자주 고치지만 들쭉날쭉하다.",fam="optimization"),
N("lab:concept/compute-memory-cost","Concept","계산량과 메모리","Compute and memory cost",18,3,d="ResNet-50은 사진 1장에 곱셈 약 40억 번, 128장에 중간값 약 13 GB가 필요해 나눠 계산한다.",fam="systems"),
N("lab:concept/shuffling","Concept","섞기","Shuffling",19,2,d="에포크마다 순서를 섞어 묶음. 경로는 달라도 같은 답 근처에 도착한다.",fam="optimization"),
N("lab:concept/random-state","Concept","무작위 시작값 고정","Random seed",19,1,d="random_state = 50처럼 고정해 같은 결과를 다시 얻는다.",fam="systems"),
N("lab:concept/time-series-split","Concept","시간순 나누기","Time-ordered split",19,2,d="순서가 있는 데이터는 앞은 훈련, 뒤는 테스트로 나눈다.",fam="sequence"),
N("lab:concept/ensemble-relation","Concept","앙상블과의 관계","Relation to ensembles",19,3,cov="mentioned",d="경사하강법은 모델 하나의 파라미터를, 앙상블은 여러 모델의 합치기를 다룬다.",fam="ensemble"),
N("lab:method/early-stopping","Method","조기 종료","Early stopping",17,3,cov="mentioned",d="검증 데이터의 cost가 더 줄지 않으면 멈춘다.",fam="regularization"),
N("lab:claim/batch-size-default","Claim","배치 크기는 32 같은 작은 값에서 시작하는 경우가 많다","Small batch sizes such as 32 are common starting points",17,3,src=["bengio2012practical","masters2018revisiting"],fam="optimization",conf="medium"),
N("lab:claim/resnet50-compute","Claim","ResNet-50 첫 층 곱셈 118,013,952번, 사진 1장에 약 40억 번","ResNet-50 multiply count",18,3,src=["convnet2018burden"],fam="vision"),
N("lab:claim/stat-linear-by-coefficient","Claim","통계학 교재는 계수가 들어간 자리로 선형·비선형 회귀를 나눈다","Statistics classifies regression by parameters",9,2,src=["wikipedia2024nonlinear","sas2024nlin"],fam="classical"),
N("lab:claim/lr-definition","Claim","학습률은 파라미터를 한 번에 얼마나 고칠지 정하는 하이퍼파라미터","Learning-rate definition",14,2,src=["ibm2024learning","google2024hyperparameters"],fam="optimization"),
]
sims=[("fig01-power-slider","그림 1. w 지수 모델 슬라이더",8,"lab:method/power-model"),("fig02-slope-steps","그림 2. 기울기 단계 그림",14,"lab:method/gradient-descent"),
("fig03-full-vs-32","그림 3. 전부 vs 32마리씩",17,"lab:concept/batch"),("fig04-twelve-fish","그림 4. 물고기 12마리 단계 표",17,"lab:concept/epoch"),
("fig05-small-nn","그림 5. 작은 신경망 선 그림",18,"lab:concept/compute-memory-cost"),("fig07-calib-methods","그림 7. calibration 방법별 횟수",3,"lab:concept/calibration-methods"),
("fig09-linear-slope","그림 9. 바닥에서는 기울기가 0",11,"lab:concept/zero-slope-minimum"),("fig10-learning-rates","그림 10. 학습률 3종 비교",14,"lab:concept/learning-rate"),
("fig11-shuffle","그림 11. 섞기 3가지 비교",19,"lab:concept/shuffling"),("fig12-pipeline","그림 12. 데이터가 나뉘는 과정",0,"lab:concept/group-split"),
("fig13-delta-lab","그림 13. 계수 배율 실험기",2,"lab:method/calibration-scaling"),("fig14-delta-curve","그림 14. calibration 그래프",4,"lab:concept/u-shaped-cost"),
("fig15-batch-axes","그림 15. 배치 크기와 두 가지 가로축",17,"lab:method/sgd")]
for sid,ko,ch,tgt in sims: nodes.append(N(f"lab:sim/gdz-{sid}","Simulation",ko,ko,ch,2,fam="optimization"))
Q=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'qs_part1to4.json')));QT={0:"lab:concept/train-optimum",1:"lab:method/calibration-scaling",2:"lab:concept/calibration-methods",3:"lab:concept/calibration-methods",4:"lab:concept/u-shaped-cost",5:"lab:concept/validation-data",6:"lab:concept/learning-vs-checking",7:"lab:method/power-model",8:"lab:concept/feature-transform",9:"lab:concept/linear-vs-nonlinear",10:"lab:concept/slope",11:"lab:concept/zero-slope-minimum",12:"lab:method/gradient-descent",13:"lab:method/grid-search-n",14:"lab:concept/learning-rate",15:"lab:concept/hyperparameter",16:"lab:concept/batch",17:"lab:concept/epoch",18:"lab:concept/compute-memory-cost",19:"lab:concept/time-series-split"}
for k,q in Q.items():
    nodes.append(N(f"lab:quiz/pgdz-ch{k}-1","QuizItem",q.split('(')[0].strip()[:60],f"Check question ch{k}",int(k),1,fam="optimization"))

# ---- 5부 활용편 ----
nodes+=[
N("lab:concept/cost-bowl","Concept","계수 두 개의 cost 그릇","Two-parameter cost surface",21,2,d="계수가 두 개면 cost는 바닥이 하나인 그릇 모양이고, 바닥에서 두 방향 기울기가 모두 0이다.",fam="optimization"),
N("lab:concept/standardization","Concept","표준화 (값의 크기 맞추기)","Standardization",22,2,d="평균을 빼고 흩어진 정도로 나눠 값의 크기를 맞추면 그릇이 둥글어져 더 큰 학습률을 쓸 수 있다(상한 0.00786 → 0.5876).",fam="ml-basics"),
N("lab:concept/collinear-valley","Concept","거의 같은 두 값이 만드는 골짜기","Collinearity valley",23,3,d="상관 0.99인 두 값을 쓰면 바닥이 길고 평평한 골짜기가 되어 도착이 늦고(639에포크) 개별 계수가 불안정하다.",fam="optimization",alt=["다중공선성"]),
N("lab:method/lr-range-search","Method","기본 학습률 찾기 (2배씩 키우기)","Learning-rate search",25,2,d="배치마다 '고친 뒤 cost ÷ 고치기 전 cost'가 작아지면 학습률을 2배로, 커지면 직전 학습률을 기본 학습률로 정한다.",fam="optimization"),
N("lab:method/lr-scheduling-ratio","Method","학습률 조절 (2에포크마다 0.5배)","Ratio-based LR scheduling",25,2,d="2에포크마다 비율 평균이 직전보다 커지면 학습률을 절반으로 줄인다.",fam="optimization"),
N("lab:metric/loss-reduction-ratio","Metric","손실감소비율","Loss reduction ratio",25,2,d="고친 뒤 cost ÷ 고치기 전 cost. 작을수록 많이 줄었다는 뜻.",fam="optimization"),
N("lab:method/cost-matrix-lifetime","Method","비용 매트릭스 수명 예측","Cost-matrix lifetime prediction",26,2,d="표본 메모리로 회차별 cost 범위표를 만들고, 대상의 cost가 드는 회차로 남은 수명을 읽으며 범위 밖이면 가장 가까운 회차로 고친다.",fam="systems"),
N("lab:task/flash-lifetime","Task","플래시 메모리 수명 예측","Flash memory lifetime prediction",26,2,d="보증 회차 뒤 불량 추세로 남은 쓰기 회차와 예비 블록을 예측하는 과제.",fam="systems"),
N("lab:task/foldable-lifetime","Task","폴더블 폰 잔여 폴딩 수명 예측","Foldable device lifetime prediction",27,3,d="과제 2 예시 제안서: 센서 → 표준화 → 학습률 자동 조절 → 비용 매트릭스 → 수명 읽기·보정 → 화면 알림.",fam="systems"),
N("lab:claim/patent1-lr-search","Claim","특허 1은 배치별 손실감소비율로 기본 학습률을 찾고 세대별 평균으로 학습률을 조절한다","Patent 10-2610185 claim 1",25,2,src=["kr2610185"],fam="optimization"),
N("lab:claim/patent2-not-optimizer","Claim","특허 2의 경사하강법은 최적값을 찾는 목적이 아니라 불량률 곡선 학습과 수명 예측에 쓰인다","Patent 10-2689776 [0050]",26,2,src=["kr2689776"],fam="systems"),
N("lab:claim/patent2-13pct","Claim","특허 2 시뮬레이션에서 고정 방식 1000 대비 1130 회차까지 사용(약 13%)","Patent 10-2689776 simulation",26,3,src=["kr2689776"],fam="systems"),
]
for sid,ko,ch,tgt in [("fig16-cost-bowl","그림 16. 계수 두 개의 cost 그릇",21,"lab:concept/cost-bowl"),("fig17-lr-sweep","그림 17. 학습률 다섯 가지",24,"lab:limitation/lr-too-large"),("fig18-lr-finder","그림 18. 학습률 자동 탐색",25,"lab:method/lr-range-search"),("fig19-defect-curve","그림 19. 보증 뒤 불량 곡선",26,"lab:task/flash-lifetime"),("fig20-cost-matrix","그림 20. 비용 매트릭스",26,"lab:method/cost-matrix-lifetime"),("fig21-foldable","그림 21. 폴더블 폰 수명 예측",27,"lab:task/foldable-lifetime")]:
    sims.append((sid,ko,ch,tgt));nodes.append(N(f"lab:sim/gdz-{sid}","Simulation",ko,ko,ch,2,fam="optimization"))
Q5={20:("특허의 권리 범위는 어디서 확인하나","lab:task/foldable-lifetime"),21:("바닥 도착 뒤 w₁, w₂는 어떻게 되나","lab:concept/cost-bowl"),22:("둥근 그릇과 길쭉한 그릇 중 곧게 가는 쪽","lab:concept/standardization"),23:("C에서 바닥에 닿으려면 무엇을 늘리나","lab:concept/collinear-valley"),24:("학습률 0.5에서 먼저 튀는 방향","lab:limitation/lr-too-large"),25:("비율이 0.95에서 0.70이면 학습률은","lab:method/lr-range-search"),26:("1100회차 cost 3은 몇 회차로 읽나","lab:method/cost-matrix-lifetime"),27:("크기 맞추기를 빼면 생기는 일","lab:concept/standardization")}
for k,(q,t) in Q5.items(): nodes.append(N(f"lab:quiz/pgdz-ch{k}-1","QuizItem",q,f"Check question ch{k}",k,1,fam="optimization"))
E=[]
def e(s,p,o,ch=None,c="high"): E.append({"s":s,"p":"lab:"+p,"o":o,"anchor":f"#ch{ch}" if ch is not None else "#export","confidence":c})
pre=[("lab:metric/mse","lab:concept/train-optimum",1),("lab:concept/train-test-split","lab:concept/train-optimum",1),("lab:concept/train-optimum","lab:method/calibration-scaling",2),
("lab:method/calibration-scaling","lab:concept/u-shaped-cost",4),("lab:concept/closed-form","lab:concept/linear-vs-nonlinear",9),("lab:concept/slope","lab:concept/zero-slope-minimum",11),
("lab:concept/zero-slope-minimum","lab:method/gradient-descent",14),("lab:concept/learning-rate","lab:method/gradient-descent",14),("lab:method/gradient-descent","lab:concept/batch",17),
("lab:concept/batch","lab:concept/epoch",17),("lab:concept/parameter","lab:concept/hyperparameter",15),("lab:concept/batch","lab:concept/shuffling",19),("lab:concept/slope","lab:method/gradient-descent",14)]
for s,o,ch in pre:e(s,"prerequisiteOf",o,ch)
e("lab:method/calibration-scaling","hasLimitation","lab:limitation/joint-scaling",2);e("lab:limitation/joint-scaling","addressedBy","lab:concept/calibration-methods",3)
e("lab:concept/learning-rate","hasLimitation","lab:limitation/lr-too-large",14)
e("lab:method/power-model","partOf","lab:concept/linear-vs-nonlinear",9);e("lab:method/linear-regression","partOf","lab:concept/closed-form",8)
e("lab:method/normal-equation","partOf","lab:method/linear-regression",7);e("lab:concept/feature-transform","partOf","lab:concept/linear-vs-nonlinear",9)
e("lab:method/grid-search-n","contrastsWith","lab:method/gradient-descent",13);e("lab:method/sgd","contrastsWith","lab:method/gradient-descent",17)
e("lab:concept/learning-vs-checking","contrastsWith","lab:method/calibration-scaling",6);e("lab:method/closed-form-vs" if False else "lab:concept/closed-form","contrastsWith","lab:method/power-model",8)
e("lab:concept/learning-rate","partOf","lab:concept/hyperparameter",15);e("lab:concept/batch","partOf","lab:concept/hyperparameter",15);e("lab:concept/epoch","partOf","lab:concept/hyperparameter",15)
e("lab:method/linear-regression","evaluatedBy","lab:metric/mse",0);e("lab:method/linear-regression","evaluatedOn","lab:dataset/fish-market-x10",0);e("lab:task/fish-weight-regression","evaluatedOn","lab:dataset/fish-market-x10",0)
e("lab:method/linear-regression","partOf","lab:task/fish-weight-regression",0);e("lab:concept/group-split","partOf","lab:concept/train-test-split",0)
e("lab:concept/data-leakage","addressedBy","lab:concept/group-split",0);e("lab:concept/data-leakage","addressedBy","lab:concept/time-series-split",19)
e("lab:concept/validation-data","relatedTo","lab:method/calibration-scaling",2);e("lab:method/early-stopping","relatedTo","lab:concept/epoch",17)
e("lab:concept/compute-memory-cost","relatedTo","lab:concept/batch",18);e("lab:concept/random-state","relatedTo","lab:concept/shuffling",19)
e("lab:concept/ensemble-relation","contrastsWith","lab:method/gradient-descent",19)
e("lab:claim/batch-size-default","supports","lab:concept/batch",17);e("lab:claim/resnet50-compute","supports","lab:concept/compute-memory-cost",18);e("lab:claim/lr-definition","supports","lab:concept/learning-rate",14);e("lab:claim/stat-linear-by-coefficient","supports","lab:concept/linear-vs-nonlinear",9)
for sid,ko,ch,tgt in sims:e(tgt,"demonstratedBy",f"lab:sim/gdz-{sid}",ch)
for k,t in QT.items():e(f"lab:quiz/pgdz-ch{k}-1","assesses",t,k)
BR={"lab:metric/mse":["loss-function","accuracy-metrics"],"lab:method/linear-regression":["linear-regression"],"lab:method/normal-equation":["linear-regression"],"lab:concept/train-test-split":["data-splitting"],
"lab:concept/group-split":["data-splitting","data-leakage"],"lab:concept/data-leakage":["data-leakage"],"lab:concept/train-optimum":["generalization"],"lab:method/calibration-scaling":["generalization"],
"lab:limitation/joint-scaling":["generalization"],"lab:concept/calibration-methods":["generalization"],"lab:concept/u-shaped-cost":["calculus-optimization-math"],"lab:concept/validation-data":["data-splitting"],
"lab:concept/learning-vs-checking":["supervised-learning"],"lab:concept/closed-form":["calculus-optimization-math","linear-regression"],"lab:method/power-model":["calculus-optimization-math"],
"lab:concept/linear-vs-nonlinear":["linear-regression"],"lab:concept/feature-transform":["feature-engineering"],"lab:concept/slope":["calculus-optimization-math"],"lab:concept/zero-slope-minimum":["calculus-optimization-math"],
"lab:method/grid-search-n":["gradient-descent"],"lab:method/gradient-descent":["gradient-descent"],"lab:concept/learning-rate":["gradient-descent","learning-rate-schedule"],"lab:limitation/lr-too-large":["gradient-descent"],
"lab:concept/parameter":["weights-and-biases"],"lab:concept/hyperparameter":["gradient-descent"],"lab:concept/batch":["sgd-minibatch"],"lab:concept/epoch":["sgd-minibatch"],"lab:method/sgd":["sgd-minibatch"],
"lab:concept/compute-memory-cost":["residual-connections","sgd-minibatch"],"lab:concept/shuffling":["sgd-minibatch"],"lab:concept/random-state":["reproducibility"],"lab:concept/time-series-split":["time-series","data-leakage"],
"lab:concept/ensemble-relation":["bagging","boosting"],"lab:method/early-stopping":["early-stopping"]}

e("lab:concept/slope","prerequisiteOf","lab:concept/cost-bowl",21);e("lab:concept/cost-bowl","prerequisiteOf","lab:concept/standardization",22);e("lab:concept/standardization","prerequisiteOf","lab:concept/collinear-valley",23)
e("lab:concept/learning-rate","prerequisiteOf","lab:method/lr-range-search",25);e("lab:metric/loss-reduction-ratio","partOf","lab:method/lr-range-search",25);e("lab:method/lr-scheduling-ratio","partOf","lab:method/lr-range-search",25)
e("lab:limitation/lr-too-large","addressedBy","lab:method/lr-range-search",25);e("lab:limitation/lr-too-large","addressedBy","lab:concept/standardization",22)
e("lab:method/cost-matrix-lifetime","partOf","lab:task/flash-lifetime",26);e("lab:metric/mse","relatedTo","lab:method/cost-matrix-lifetime",26)
e("lab:method/lr-range-search","partOf","lab:task/foldable-lifetime",27);e("lab:method/cost-matrix-lifetime","partOf","lab:task/foldable-lifetime",27);e("lab:concept/standardization","partOf","lab:task/foldable-lifetime",27)
e("lab:method/cost-matrix-lifetime","contrastsWith","lab:method/gradient-descent",26)
e("lab:claim/patent1-lr-search","supports","lab:method/lr-range-search",25);e("lab:claim/patent2-not-optimizer","supports","lab:method/cost-matrix-lifetime",26);e("lab:claim/patent2-13pct","supports","lab:task/flash-lifetime",26)
for k,(q,t) in Q5.items(): e(f"lab:quiz/pgdz-ch{k}-1","assesses",t,k)
BR.update({"lab:concept/cost-bowl":["gradient-descent","calculus-optimization-math"],"lab:concept/standardization":["feature-engineering"],"lab:concept/collinear-valley":["calculus-optimization-math"],"lab:method/lr-range-search":["learning-rate-schedule"],"lab:method/lr-scheduling-ratio":["learning-rate-schedule"],"lab:metric/loss-reduction-ratio":["loss-function"],"lab:method/cost-matrix-lifetime":["loss-function"]})
for s,ts in BR.items():
    ch=[n for n in nodes if n["id"]==s][0]["anchor"][3:]
    for t in ts:e(s,"broader",f"lab:topic/{t}",int(ch))
refs_all={
"ahn2026fish":{"type":"report","title":"과제 1. 알고리즘 — 경사하강법 실습 보고서","author":[{"literal":"안상선"}],"issued":{"date-parts":[[2026]]},"role":"primary","url":"assets/source/original_report.html"},
"ibm2024learning":{"type":"webpage","title":"What is learning rate","author":[{"literal":"IBM"}],"role":"background","url":"https://www.ibm.com/think/topics/learning-rate","sup":["lab:claim/lr-definition"]},
"google2024hyperparameters":{"type":"webpage","title":"Google ML Crash Course — Hyperparameters","author":[{"literal":"Google"}],"role":"background","url":"https://developers.google.com/machine-learning/crash-course/linear-regression/hyperparameters","sup":["lab:claim/lr-definition"]},
"wikipedia2024nonlinear":{"type":"webpage","title":"Nonlinear regression — Wikipedia","author":[{"literal":"Wikipedia"}],"role":"background","url":"https://en.wikipedia.org/wiki/Nonlinear_regression","sup":["lab:claim/stat-linear-by-coefficient"]},
"sas2024nlin":{"type":"webpage","title":"SAS/STAT NLIN Procedure","author":[{"literal":"SAS Institute"}],"role":"background","url":"https://support.sas.com/documentation/cdl/en/statug/63962/HTML/default/statug_nlin_sect003.htm","sup":["lab:claim/stat-linear-by-coefficient"]},
"bengio2012practical":{"type":"chapter","title":"Practical recommendations for gradient-based training of deep architectures","author":[{"family":"Bengio","given":"Yoshua"}],"issued":{"date-parts":[[2012]]},"role":"background","url":"https://arxiv.org/abs/1206.5533","sup":["lab:claim/batch-size-default"]},
"masters2018revisiting":{"type":"article","title":"Revisiting Small Batch Training for Deep Neural Networks","author":[{"family":"Masters","given":"Dominic"},{"family":"Luschi","given":"Carlo"}],"issued":{"date-parts":[[2018]]},"role":"background","url":"https://arxiv.org/abs/1804.07612","sup":["lab:claim/batch-size-default"]},
"convnet2018burden":{"type":"webpage","title":"convnet-burden ResNet-50","author":[{"literal":"kushalvyas"}],"role":"data","url":"https://github.com/kushalvyas/convnet-burden/blob/master/reports/resnet-50.md","sup":["lab:claim/resnet50-compute"],"tb":1},
"kr2610185":{"type":"patent","title":"배치 경사하강법의 학습률 조정 장치 및 방법 (등록특허 10-2610185)","author":[{"literal":"주식회사 하나금융티아이"}],"issued":{"date-parts":[[2023]]},"role":"primary","url":"assets/source/applied/KR10-2610185B1.pdf","sup":["lab:claim/patent1-lr-search"]},
"kr2689776":{"type":"patent","title":"경사하강법을 이용한 플래시 메모리 기반 저장 장치의 수명 예측 방법 및 시스템 (등록특허 10-2689776)","author":[{"literal":"백석대학교산학협력단"}],"issued":{"date-parts":[[2024]]},"role":"primary","url":"assets/source/applied/KR10-2689776B1.pdf","sup":["lab:claim/patent2-not-optimizer","lab:claim/patent2-13pct"]},
"pepecalero2024flops":{"type":"dataset","title":"층별 FLOPs 측정 (ResNet-50)","author":[{"literal":"pepecalero"}],"role":"data","url":"https://huggingface.co/pepecalero/TorchscriptSplitModels/blob/main/flops-based/resnet50/18/info.json","sup":["lab:claim/resnet50-compute"],"tb":1},
}
def build(slug,title,keep_refs):
    nn=copy.deepcopy(nodes);ee=copy.deepcopy(E)
    for n in nn:n["page"]=slug
    refs=[]
    for rid,r in refs_all.items():
        if rid not in keep_refs:continue
        x={"id":rid,"type":r["type"],"title":r["title"],"author":r["author"]}
        if "issued" in r:x["issued"]=r["issued"]
        x["URL"]=r["url"]
        x["lab"]={"work":f"lab:work/{rid}","role":r["role"],"supports":r.get("sup",[]),"locs":[],"verified":{"title":True,"author":True,"year":"issued" in r,"container":False,"pages":False,"doi":False},"checkedBy":"페이지 출처 목록에서 옮김 (외부 대조 안 함)","checkedSource":"page"}
        refs.append(x)
        lab_ko=(r["author"][0].get("family") or r["author"][0].get("literal"))+(f' ({r["issued"]["date-parts"][0][0]})' if "issued" in r else "")+" "+r["title"][:40]
        nn.append({"id":f"lab:work/{rid}","type":"Work","label":{"ko":lab_ko,"en":r["title"][:80]},"page":slug,"anchor":"#export","level":2,"status":"known","confidence":"high","coverage":"mentioned","match":[],"domain":["ai"]})
        for c in r.get("sup",[]):ee.append({"s":c,"p":"lab:assertedIn","o":f"lab:work/{rid}","anchor":"#export","confidence":"high"})
    ids={n["id"] for n in nn}
    for n in nn:
        if n["type"]=="Claim":n["source"]=[s for s in n["source"] if s["ref"] in keep_refs]
    nn=[n for n in nn if not(n["type"]=="Claim" and not n["source"])]
    ids={n["id"] for n in nn}
    ee=[x for x in ee if x["s"] in ids and (x["o"] in ids or x["o"].startswith("lab:topic/"))]
    # primary report linked
    ee.append({"s":"lab:task/fish-weight-regression","p":"lab:assertedIn" if False else "lab:relatedTo","o":"lab:work/ahn2026fish","anchor":"#export","confidence":"high"})
    kg={"version":"1.0","page":slug,"nodes":nn,"edges":ee}
    meta={"title":title,"number":slug.split('_')[0],"series":"제로부터 시작하는 경사하강법","about":["lab:method/gradient-descent","lab:concept/learning-rate","lab:concept/batch","lab:concept/epoch","lab:method/calibration-scaling"],"basedOn":["ahn2026fish"],"educationalLevel":"입문","creator":[{"name":"안상선","role":"author"}],"contributor":[{"name":"AI 보조 제작","role":"assistant"}],"date":"2026-12-18","version":"1.1","language":["ko"],"license":"","url":"https://adminmrobo.github.io/gradient_descent_zero_lab/"+slug.split('_',1)[1]+".html","registry":"KG_00_registry 0.2","learningResourceType":"interactive explainer","seeAlso":"","suggestedCitation":f"안상선 (2026). {title}. 제로부터 시작하는 경사하강법 {slug.split('_')[0]}, v1.1."}
    import os;os.makedirs(f"{OUT}/{slug}",exist_ok=True)
    for nm,obj in [("kg",kg),("refs",refs),("meta",meta)]:json.dump(obj,open(f"{OUT}/{slug}/{nm}.json","w"),ensure_ascii=False,indent=1)
    print(slug,len(nn),len(ee),len(refs))
build("gdz-a_textbook","제로부터 시작하는 경사하강법 — 친절한 기본서",list(refs_all))
build("gdz-b_dialogue","제로부터 시작하는 경사하강법 — 연구소 식구들의 대화",["kr2610185","kr2689776","ahn2026fish","ibm2024learning","google2024hyperparameters","bengio2012practical","masters2018revisiting"])
