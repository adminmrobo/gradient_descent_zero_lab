#!/usr/bin/env python3
"""6부(28~33장)에 나온 숫자를 모두 다시 계산해 확인한다.

    python3 tools/check/part6_optimizers.py

자료는 본편과 같은 물고기 세 마리(길이 1·2·3, 무게 1·9·26)이고,
cost는 차이 제곱의 평균이다. 두 모델을 쓴다.

  1계수 모델  무게 = 길이ⁿ                 (29장)
  2계수 모델  무게 = a × 길이 + b × 길이³  (28·30·31·32·33장)
"""
import math, sys

L = [1, 2, 3]
Y = [1, 9, 26]
EPS = 1e-8

bad = 0


def eq(name, got, want, tol=5e-4):
    global bad
    ok = (got == want) if isinstance(want, (str, type(None), bool)) else abs(got - want) <= tol
    if not ok:
        bad += 1
    print(('OK   ' if ok else 'FAIL ') + name + ' = ' + str(got) + ('' if ok else ' (기대 ' + str(want) + ')'))


# ── 1계수 모델: 무게 = 길이ⁿ ─────────────────────────────────────────
def cost1(n):
    return sum((l ** n - y) ** 2 for l, y in zip(L, Y)) / 3


def grad1(n):
    return sum(2 * (l ** n - y) * (l ** n) * math.log(l) for l, y in zip(L, Y)) / 3


def floor1():
    lo, hi = 2.5, 3.5
    for _ in range(200):
        mid = (lo + hi) / 2
        if grad1(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def steps1(opt, eta, beta=0.9, nmax=600):
    """1계수 모델에서 바닥 cost의 1.01배 안에 들어와 다시 벗어나지 않은 횟수."""
    tol = cost1(floor1()) * 1.01
    n, v, last_out = 2.0, 0.0, 0
    for t in range(1, nmax + 1):
        g = grad1(n)
        v = beta * v + g if opt == 'mom' else g
        n -= eta * v
        if not math.isfinite(n) or abs(n) > 50:
            return None
        if cost1(n) > tol:
            last_out = t
    return last_out + 1 if last_out < nmax else None


# ── 2계수 모델: 무게 = a × 길이 + b × 길이³ ──────────────────────────
X = [(l, l ** 3) for l in L]


def cost2(a, b):
    return sum((a * x1 + b * x2 - y) ** 2 for (x1, x2), y in zip(X, Y)) / 3


def grad2(a, b):
    ga = sum(2 * (a * x1 + b * x2 - y) * x1 for (x1, x2), y in zip(X, Y)) / 3
    gb = sum(2 * (a * x1 + b * x2 - y) * x2 for (x1, x2), y in zip(X, Y)) / 3
    return ga, gb


S11 = sum(x1 * x1 for x1, x2 in X)
S12 = sum(x1 * x2 for x1, x2 in X)
S22 = sum(x2 * x2 for x1, x2 in X)
T1 = sum(x1 * y for (x1, x2), y in zip(X, Y))
T2 = sum(x2 * y for (x1, x2), y in zip(X, Y))
DET = S11 * S22 - S12 * S12
A0 = (S22 * T1 - S12 * T2) / DET
B0 = (S11 * T2 - S12 * T1) / DET
TOL2 = cost2(A0, B0) * 1.01


def run2(opt, eta, nmax=50000, rho=0.9, lam=0.0, full=False):
    """2계수 모델. full이면 끝까지 돌린 (a, b, cost), 아니면 닿기까지의 횟수."""
    a = b = 0.0
    Ga = Gb = sa = sb = ma = mb = va = vb = 0.0
    for t in range(1, nmax + 1):
        ga, gb = grad2(a, b)
        if opt == 'gd':
            a -= eta * ga
            b -= eta * gb
        elif opt == 'adagrad':
            Ga += ga * ga
            Gb += gb * gb
            a -= eta * ga / (math.sqrt(Ga) + EPS)
            b -= eta * gb / (math.sqrt(Gb) + EPS)
        elif opt == 'rmsprop':
            sa = rho * sa + (1 - rho) * ga * ga
            sb = rho * sb + (1 - rho) * gb * gb
            a -= eta * ga / (math.sqrt(sa) + EPS)
            b -= eta * gb / (math.sqrt(sb) + EPS)
        else:  # adam · adamw
            ma = 0.9 * ma + 0.1 * ga
            mb = 0.9 * mb + 0.1 * gb
            va = 0.999 * va + 0.001 * ga * ga
            vb = 0.999 * vb + 0.001 * gb * gb
            c1 = 1 - 0.9 ** t
            c2 = 1 - 0.999 ** t
            a -= eta * ((ma / c1) / (math.sqrt(va / c2) + EPS) + lam * a)
            b -= eta * ((mb / c1) / (math.sqrt(vb / c2) + EPS) + lam * b)
        if not math.isfinite(a) or not math.isfinite(b) or abs(a) > 1e6 or abs(b) > 1e6:
            return None if not full else (float('nan'),) * 3
        if not full and cost2(a, b) <= TOL2:
            return t
    return (a, b, cost2(a, b)) if full else None


print('── 28장: 두 계수 모델의 바닥과 기울기 ──')
eq('바닥 a', round(A0, 4), 0.7063)
eq('바닥 b', round(B0, 4), 0.8889)
eq('바닥 cost', round(cost2(A0, B0), 4), 0.1984)
ga0, gb0 = grad2(0.0, 0.0)
eq('출발 a 방향 기울기', round(ga0, 1), -64.7)
eq('출발 b 방향 기울기', round(gb0, 1), -516.7)
H = [[2 * S11 / 3, 2 * S12 / 3], [2 * S12 / 3, 2 * S22 / 3]]
tr = H[0][0] + H[1][1]
dt = H[0][0] * H[1][1] - H[0][1] * H[1][0]
l1 = (tr + math.sqrt(tr * tr - 4 * dt)) / 2
l2 = (tr - math.sqrt(tr * tr - 4 * dt)) / 2
eq('가파름 비 (조건수)', round(l1 / l2), 430)
eq('학습률 한계 2/λmax', round(2 / l1, 4), 0.0037)
eq('경사하강법 η 0.003', run2('gd', 0.003), 626)
eq('경사하강법 η 0.0037', run2('gd', 0.0037), 552)
eq('경사하강법 η 0.004 발산', run2('gd', 0.004), None)
eq('0.004 × 516.7', round(0.004 * 516.7, 2), 2.07)

print('\n── 29장: 모멘텀 ──')
eq('1계수 바닥 cost', round(cost1(floor1()), 4), 0.4544)
eq('η 0.0002 경사하강법', steps1('gd', 0.0002), 67)
eq('η 0.0002 모멘텀 0.5', steps1('mom', 0.0002, beta=0.5), 28)
eq('η 0.0002 모멘텀 0.9', steps1('mom', 0.0002, beta=0.9), 97)
eq('η 0.002 경사하강법', steps1('gd', 0.002), 5)
eq('η 0.002 모멘텀 0.5', steps1('mom', 0.002, beta=0.5), 14)
eq('η 0.002 모멘텀 0.9', steps1('mom', 0.002, beta=0.9), 89)
v = 0.0
for _ in range(4):
    v = 0.5 * v + (-100)
eq('모멘텀 0.5 네 번째 쌓인 양', v, -187.5)
eq('모멘텀 0.5 최대 배수', 1 / (1 - 0.5), 2)
eq('모멘텀 0.9 최대 배수', 1 / (1 - 0.9), 10)

print('\n── 30·31장: AdaGrad와 RMSprop의 쌓은 값 (기울기가 계속 2) ──')
G = 0.0
for t, want_g, want_s in [(1, 4, 1.0), (2, 8, 0.71), (3, 12, 0.58), (4, 16, 0.5)]:
    G += 4
    eq(f'AdaGrad {t}번째 쌓은 값', G, want_g)
    eq(f'AdaGrad {t}번째 나눈 뒤 크기', round(2 / math.sqrt(G), 2), want_s)
s = 0.0
for t, want in [(1, 0.4), (2, 0.76), (3, 1.08), (4, 1.38)]:
    s = 0.9 * s + 0.1 * 4
    eq(f'RMSprop {t}번째 쌓은 값', round(s, 2), want)
eq('RMSprop 쌓은 값의 끝', round(0.1 * 4 / (1 - 0.9), 2), 4.0)
eq('0.9의 10제곱', round(0.9 ** 10, 2), 0.35)
eq('0.9의 50제곱', round(0.9 ** 50, 3), 0.005)
eq('0.5의 10제곱', round(0.5 ** 10, 3), 0.001)
eq('AdaGrad η 1.0', run2('adagrad', 1.0), 63)
eq('RMSprop η 0.25', run2('rmsprop', 0.25), 32)

print('\n── 32장: Adam과 치우침 보정 ──')
eq('Adam η 0.5', run2('adam', 0.5), 63)
m = 0.0
for t, want in [(1, -10), (2, -19), (3, -27.1)]:
    m = 0.9 * m + 0.1 * (-100)
    eq(f'쌓인 평균 {t}번째', round(m, 1), want)
eq('첫 번째 보정 뒤', round((-10) / (1 - 0.9 ** 1), 1), -100.0)

eq('보정을 뺀 첫 번째 배수 0.1 ÷ √0.001', round(0.1 / math.sqrt(0.001), 2), 3.16)

print('\n── 31·32장: 닿은 뒤에도 머무는가 (1,000번 뒤 cost) ──')
for opt, eta, want in [('gd', 0.0037, 0.1984), ('adagrad', 1.0, 0.1984), ('rmsprop', 0.25, 5.4276),
                       ('rmsprop', 0.01, 0.2068), ('adam', 0.5, 0.1984)]:
    eq(f'{opt} η {eta}', round(run2(opt, eta, nmax=1000, full=True)[2], 4), want)
eq('RMSprop η 0.01 처음 닿은 때', run2('rmsprop', 0.01), 167)
eq('RMSprop η 0.25 40번째 cost', round(run2('rmsprop', 0.25, nmax=40, full=True)[2], 1), 50.8)
eq('Adam η 0.5 200번째 cost', round(run2('adam', 0.5, nmax=200, full=True)[2], 4), 0.1984)

print('\n── 28장: 값의 크기 맞추기 ──')


def scaled(s1, s2, eta=None, nmax=5000):
    """길이를 s1, 길이³을 s2로 나눈 뒤의 출발 기울기, eta가 있으면 경사하강법이 닿은 횟수."""
    Z = [(x1 / s1, x2 / s2) for x1, x2 in X]
    a = b = 0.0
    for t in range(nmax):
        r = [a * p + b * q - y for (p, q), y in zip(Z, Y)]
        ga = 2 * sum(e * p for e, (p, q) in zip(r, Z)) / 3
        gb = 2 * sum(e * q for e, (p, q) in zip(r, Z)) / 3
        if eta is None:
            return round(ga, 1), round(gb, 1)
        a -= eta * ga
        b -= eta * gb
        if cost2(a / s1, b / s2) <= TOL2:
            return t + 1


eq('길이³만 나눈 기울기 a·b', str(scaled(1, 27)), '(-64.7, -19.1)')
eq('둘 다 나눈 기울기 a·b', str(scaled(3, 27)), '(-21.6, -19.1)')
eq('둘 다 나눈 경사하강법 η 1.1', scaled(3, 27, 1.1), 62)


def trace(opt, eta, n):
    """cost 기록 전체."""
    w, s, m, out = [0.0, 0.0], [0.0, 0.0], [0.0, 0.0], []
    for t in range(1, n + 1):
        g = grad2(*w)
        for i in (0, 1):
            if opt == 'mom':
                m[i] = 0.9 * m[i] + g[i]
                w[i] -= eta * m[i]
            elif opt == 'adagrad':
                s[i] += g[i] ** 2
                w[i] -= eta * g[i] / (math.sqrt(s[i]) + EPS)
            else:
                m[i] = 0.9 * m[i] + 0.1 * g[i]
                s[i] = 0.999 * s[i] + 0.001 * g[i] ** 2
                w[i] -= eta * (m[i] / (1 - 0.9 ** t)) / (math.sqrt(s[i] / (1 - 0.999 ** t)) + EPS)
        out.append(cost2(*w))
    return out


def stay(c):
    return max([i + 1 for i, v in enumerate(c) if v > TOL2], default=0) + 1


print('\n── 29·30·32장: 머문 횟수와 학습률 바꾸기 ──')
eq('2계수 모멘텀 0.9 η 0.0037', stay(trace('mom', 0.0037, 5000)), 119)
for e, want in [(1, 63), (3, 58), (10, 67)]:
    eq(f'AdaGrad η {e}', stay(trace('adagrad', e, 5000)), want)
eq('AdaGrad η 0.05, 5000번 뒤', round(trace('adagrad', 0.05, 5000)[-1], 4), 0.2014)
eq('Adam η 0.1', stay(trace('adam', 0.1, 5000)), 148)
c = trace('adam', 0.5, 5000)
eq('Adam η 0.5 가장 크게 튄 번', c.index(max(c[200:])) + 1, 2902)
eq('Adam η 0.5 그때 cost', round(max(c[200:]), 2), 7.67)
eq('Adam η 0.001, 1000번 뒤', round(trace('adam', 0.001, 1000)[-1], 1), 9.8)

print('\n── 33장: 당기는 양 ──')
eq('기울기에 더할 때 (√쌓은 값 100)', 0.01 / 100, 0.0001, 1e-12)

print('\n틀린 값 ' + str(bad) + '개' if bad else '\n모두 맞음')
sys.exit(1 if bad else 0)
