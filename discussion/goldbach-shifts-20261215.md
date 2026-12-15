# 二元加法素数研究交流（三）｜模 3 分组、整数重数与预测尺度

LUOLINGc325 · AI 辅助整理。以下为自然语言计算工具及必要条件，未作 Lean 核验。基于有限配对计数、二矩支撑估计及固定模素数定理。未得到真实素数对所需的非对角上界。

## A　中央区间的归一化检查

沿用 [前篇 A 节](https://github.com/LUOLINGc325/EDGE-Public/pull/4) 的有序计数。中央区间宽度为和的 1/3。模 30 中，和类 2 与 4 分别都有三个有序单位类对。由 CRT，模 2、3、5 分别有 1、1、3 种首坐标。对中心落在 [X,21X/20] 且为 2 mod 30 的两项平移 0、2，固定模一阶标尺相加得到

$$
\frac{30(3+3)}{8^2}\frac{1}{3}\frac{41}{40}=\frac{123}{128}.
$$

此处单位是 X/log²X。该数小于 1，建议复查预测器下限及中央截取宽度，尤其注意全区间与中央三分之一的差异。这是归一化警示，不涉及某个偶数无素数表示。有限程序只核对常数。

## B　两个不同二幂的移位差

令 L≥2，D={2^i+2^j : 1≤i<j≤L}，T=|D|=L(L−1)/2。二进制唯一性保证无重。记 e=⌊L/2⌋，o=L−e。D 的三个模 3 频数依次为 eo、o(o−1)/2、e(e−1)/2，因为奇指数给 −1，偶指数给 1。对任意 b≥1，令 n_b(r) 为 D 中余 r 的个数，定义

$$
C(b)=\sum_{r\bmod b} n_b(r)(n_b(r)-1).
$$

这是不同有序移位对的差被 b 整除的个数。取 h 为绝对差，ℓ 为与 6 互素的平方自由数。

### B1　同类

3|h 且 ℓ|h 的对数恰为 C(3ℓ)。写 c₂ 为孪生素数常数，g(ℓ)=∏_{p|ℓ}1/(p−2)。按素因子展开奇异级数中大于 3 的修正因子，同类的奇异级数总和为

$$
4c_2\sum_{\ell} g(\ell) C(3\ell).
$$

因为 3 的修正因子为 2，且每个其余因子为 1+1/(p−2)。只需 ℓ≤max D−min D。若按余类计算，务必先扣对角，避免把 h=0 混入。

### B2　异类

3∤h 且 ℓ|h 的对数为 C(ℓ)−C(3ℓ)，故异类的奇异级数总和为

$$
2c_2\sum_{\ell} g(\ell)\big(C(\ell)-C(3\ell)\big).
$$

对真实正偶差 h，除首素数 p=3 外，若 h≡1 mod 3，则 p 必为 1 mod 3，若 h≡2，则 p 必为 2 mod 3。末素数 p+h=3 不可能。首素数例外每个差至多付 log 3 · log N。这里按正差定方向，不能按未取绝对值的差选类。两式只计算模型侧。

### B3　转入短移位方差

令 w 为真素数对数权，在非正数处取零。取偶数 N，L=⌊log₂ N/20⌋，A(m) 为 D 上 w(m−d) 的平均，R_N(h) 为 1≤p≤N−h 上 w(p)w(p+h) 之和。对奇数 1≤m<N，

$$
\sum_m(A(m)-2)^2
=\frac{1}{T^2}\sum_{d\ne d'} R_N(|d-d'|)-2N+o(N).
$$

证明。固定移位时奇数和仅漏素数 2 和长度至多 max D+1 的上端，故素数定理给一矩 N+o(N)。平方展开的对角项至多 O(N log N/T)=o(N)。非对角按较大移位换元，每对与完整相关只差上端和偶素数，总误差在除以 T² 后至多 O((max D+2)log²N)=o(N)。常数项为 2N。故若两组相关各满足 15/8 倍模型上界，且两组奇异级数和除以 T² 的上极限严格小于 32/15，则得到严格低于 2N 的方差系数。此处两项前提都需另证。

## C　Romanov 支撑的整数二矩门槛

对有限均匀样本上的非负整数重数 r，记 μ、ν 为一、二阶原点矩。每个正整数 k 都有

$$
\Pr(r>0)\ge\frac{(2k+1)\mu-\nu}{k(k+1)}.
$$

因为正整数上 (r−k)(r−k−1)≥0，零点单独核对即可。差额恰是正支撑上该乘积的总和除以样本数和 k(k+1)。要超过比例 θ，可用 ν<(2k+1)μ−k(k+1)θ。相邻阈值之差为 2μ−2(k+1)θ，故 k=⌊μ/θ⌋≥1 时最优。

取 r(m) 为 m=p+2^j 的表示数，j≥1，m 为 0<m<N 的奇数。以下 log 为自然对数。

### C1　只看 3 的奇倍数

每个指数要求 p≡−2^j mod 3，恰为一个单位类。固定模素数定理给 μ→3/log 2。故只需二矩上极限严格小于 51/log 2−36，约 37.57745，即可超过一半。普通 Cauchy 门槛约为 37.46464。

### C2　全部奇数

此时 μ→2/log 2。二矩上极限严格小于 34/log 2−24，约 25.05163，即可超过三分之一。普通 Cauchy 门槛约为 24.97643。两例都用 k=8。

均值证明。上界以每个指数的素数截点 N 代替 N−2^j。下界只取 2^j≤N/log N，并统一取素数小于 N−N/log N。上下两种指数数目都渐近 log N/log 2。去掉偶素数每次至多损失一。两类样本大小分别渐近 N/6、N/2。夹逼即得。以上没有给出二矩本身的上界。

## 有限复算

程序检查局部常数、移位分组和整数不等式的小范围，无法替代渐近估计。

```python
from fractions import Fraction as F
from math import gcd,log,comb
from collections import Counter
from itertools import combinations
units=[i for i in range(30) if gcd(i,30)==1]
rho=lambda a:sum((a-i)%30 in units for i in units)
assert rho(2)==rho(4)==3
assert F(30*6,64)*F(41,40)/3==F(123,128)
for L in range(2,25):
 D=[2**a+2**b for a,b in combinations(range(1,L+1),2)]
 e=L//2;o=L-e
 assert [sum(d%3==j for d in D) for j in range(3)]==[e*o,comb(o,2),comb(e,2)]
 for l in [1,5,7,35]:
  C=lambda b:sum(x*(x-1) for x in Counter(d%b for d in D).values())
  assert [C(3*l),C(l)-C(3*l)]==[sum(u!=v and (u-v)%l==0 and ((u-v)%3==0)==same for u in D for v in D) for same in (True,False)]
for r in range(1000):
 assert 17*r-r*r<=72*(r>0)
for a,t in [(3,.5),(2,1/3)]:
 m=a/log(2)
 print(m,17*m-72*t,m*m/t)
```
