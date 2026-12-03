# 无穷均值交点的临界对数温标

设 \(W_z\) 独立同分布、非负、几乎处处有限且 \(\mathbb P(W>0)>0\)。强轨取同一 \(J>0\)，同胞换轨键为 \(gW_z\)。以下 \(t=k_{\rm B}T\)，\(K=J/t,\ k=g/t\)。逐固定样品和固定 \(J,g,t>0\) 取自由盒极限。记 \(\chi_\omega(o)\) 为固定根的基本圆自旋相关和，\(S_L^\omega\) 为每个物理自旋的均匀场结构因子。定义 \(t_c(J,g)=\sup\{t:\mathbb E\chi_\omega(0,H)=\infty\}\)。固定参数下几乎处处 \(S_L^\omega\to\mathbb E\chi_\omega(0,H)\) 于扩展实数，因此这也是单样品体响应的阈值（对每个固定 \(g\) 几乎处处）。Birkhoff 的对象是平移的开放小盒根响应，热力学极限之后才取 \(g/J\downarrow0\)。本文细化第一稿的无穷均值分支。[较早的分析](harmonic-sectors.md) · [独立交点的微观比较和体极限 (1)–(7)](independent-disorder.md)

**定理。** 若 \(\mathbb P(W>x)\sim A/x,\ A>0\)，则
\[
 \boxed{\displaystyle\lim_{g/J\downarrow0}
 \frac{t_c(J,g)^2}{Jg\log(J/g)}=A.} \tag{1}
\]
对每个固定 \(0\lt c\lt 1\)，在 \(t=c\sqrt{A Jg\log(J/g)}\) 上、一切充分小的 \(g/J\)，归一化的平均根易感性与几乎处处的单样品体响应均发散。每个固定 \(c>1\) 在同样取序下有平均指数衰减和逐固定根的几乎处处指数上界。定理没有使用临界点处的相态假设。

## 一　两种微观比较与其首项相合的充要条件

记
\[
 \tau(s)=I_1(s)/I_0(s),\quad
 b(k)=\mathbb E\tau(kW),\quad
 h(k)=-\tfrac12\log\mathbb E e^{-2kW},\quad
 U(s)=2\tau(s),\quad D(s)=\tfrac12(1-e^{-2s}).
\]
热端沿简单源路，每个物理换轨边最多使用一次，因此 \(a=\tau(K)\) 时 \(q=2a b(k)/(1-a)\lt 1\) 保证期望指数加权相关和有限。此开条件在同时增大两坐标的一对有理参数上仍可检验，故可在共同概率一事件上控制所有满足严格判据的参数与可数根。冷端由单边的 Ginibre–Jensen 比较，原微观模型的平均归一化余弦相关支配弱键为 \(h(k)\) 的纯交叉阵列。若沿某路径 \(K\to\infty\) 且 \(\liminf 2Kh(k)>1\)，可选常数 \(u_0>1/2\) 使 \(h(k)>u_0/K\) 终于成立；固定纯模定理及键单调给体发散。又 \(q\sim4Kb(k)\) 当 \(K\to\infty\)。这些比较允许 \(W\) 没有一阶矩。[Pei，定理 2.3](https://arxiv.org/html/2609.14201v1#S2) · [纯交叉阵列严格冷侧](homogeneous-coherence.md)

写 \(\bar F(x)=\mathbb P(W>x)\)，\(M(x)=\mathbb E(W\wedge x)=\int_0^x\bar F(y)\,dy\)。下列三条件等价
\[
 \frac{2b(k)}{h(k)}\to1\ (k\downarrow0),\qquad
 \frac{x\bar F(x)}{M(x)}\to0,\qquad
 \frac{M(cx)}{M(x)}\to1\ \text{对每个 }c>0.
 \tag{2}
\]
成立时 \(2b(k)\sim h(k)\sim kM(1/k)\)。这个充要条件刻画已证冷、热比较的首项相合。

**证明。** \(M\) 绝对连续且 \(M'=\bar F\) 几乎处处。若 \(x\bar F(x)/M(x)\to0\)，在任意固定倍比区间积分 \((\log M)'\) 即得缓变。反过来 \(x\bar F(x)\le2[M(x)-M(x/2)]\) 给出第二条件。

设它们成立，\(x=1/k\)。\(U,D\) 有界且在原点都等于 \(s+o(s)\)。先固定小的 \(\delta>0\)。在线性区 \(W\le\delta x\) 有
\[
 \mathbb E[(W/x){\bf1}_{W\le\delta x}]
 =\frac{M(\delta x)-\delta x\bar F(\delta x)}{x}
 \sim M(x)/x.
\]
其余区对两个核的贡献均为 \(O(\bar F(\delta x))=o(M(x)/x)\)。使 \(\delta\downarrow0\) 给 \(\mathbb EU(kW)\sim\mathbb ED(kW)\sim kM(1/k)\)。由支配收敛 \(\mathbb ED(kW)\to0\)，故 \(h(k)=-\tfrac12\log(1-2\mathbb ED(kW))\sim\mathbb ED(kW)\)。

为证必要性，先证明 \(U(s)>D(s)\) 对所有 \(s>0\)。取单边模型的 \(f(s)=\tau(s)\)。Pei 引理 2.1 的恒等式给 \(f''+2f'\ge2(1-f)f'>0\)，其中 \(f'=\operatorname{Var}_s(\cos\theta)>0\)，\(f\lt 1\)。所以 \(f\) 作为 \(1-e^{-2s}\) 的函数严格凸，零点切线斜率为 \(f'(0)/2=1/4\)，即 \(2\tau(s)>(1-e^{-2s})/2\)。两者在无穷处分趋 \(2,1/2\)，故 \(\inf_{s\ge1}[U(s)-D(s)]>0\)。若第一条件成立，因 \(h\sim\mathbb ED\) 且 \(D(s)\le\min(s,1)\)，
\[
 \bar F(x)\le C\mathbb E[(U-D)(W/x)]
              =o(\mathbb ED(W/x))=o(M(x)/x).
\]
因此三个条件全部等价。[单边变换凸性的恒等式](https://arxiv.org/html/2609.14201v1#S2)

## 二　临界尾的反演与检验

在 (2) 下令 \(r=r(J/g)\) 为唯一正解
\[
 \frac{r^2}{M(r)}=\frac{2J}{g}.
 \tag{3}
\]
连续函数 \(r^2/M(r)\) 严格递增，因为 \(M(cr)\le cM(r)\) 对 \(c\ge1\) 成立；其值从零到无穷。且 \(M(r)/r\to0\)（逐点 \((W/r)\wedge1\to0\)）。定义 \(t_*=gr\)。在 \(t=c\,t_*\) 上，
\[
 k=(cr)^{-1},\qquad K=\frac{r}{2cM(r)}\to\infty,\qquad
 2Kh(k)\longrightarrow c^{-2},\qquad
 \frac{2\tau(K)b(k)}{1-\tau(K)}\longrightarrow c^{-2}. \tag{4}
\]
温度单调性和任意 \(c\lt 1,c>1\) 的固定比较得
\[
 t_c\sim gr,\qquad
 t_c^2\sim2Jg\,M(t_c/g). \tag{5}
\]
其中 \(r^2/M(r)\) 的正则变化指数为 2，其反函数有指数 \(1/2\)。这也保证 \(g\) 夹在相对误差趋零的两个有理倍 \(J\) 之间时，所得确定温标比趋一。由固定 \(J\) 的有理 \(g/J\) 的满概率事件之交及单样品阈值对 \(g\) 单调，(1)、(5) 的温标渐近也可对单样品的连续 \(g/J\downarrow0\) 在同一事件上成立。[Bingham、Goldie、Teugels，第 1 章，命题 1.5.9a 及定理 1.5.12](https://doi.org/10.1017/CBO9780511721434.003)

取 \(X=J/g\)。若 \(\bar F(x)\sim A/x\)，则 \(M(r)\sim A\log r\) 且 \(\log r\sim\tfrac12\log X\)；代回 (3)、(5) 即得 (1)。更广地，\(\bar F(x)\sim L(x)/x\) 且 \(L\) 正缓变时 \(M\) 缓变。若尾积分发散，可由固定倍区间内的缓变一致性知 \(M(x)/L(x)\to\infty\)：给任意 \(B>1\)，\(\int_{x/B}^x L(s)ds/s\sim L(x)\log B\)，再使 \(B\to\infty\)。若尾积分收敛，则 \(M\to\mu>0\)。

| 分布假设 | 体温标的已证首项 |
| --- | --- |
| \(0\lt \mu=\mathbb EW\lt \infty\) | \(t_c^2\sim2Jg\mu\) |
| \(\bar F(x)\sim A(\log x)^\gamma/x,\ \gamma>-1\) | \(t_c^2\sim [2^{-\gamma}A/(\gamma+1)]Jg(\log X)^{\gamma+1}\) |
| \(\bar F(x)\sim A/(x\log x)\) | \(t_c^2\sim2AJg\log\log X\) |
| \(\bar F(x)\sim A(\log x)^\gamma/x,\ \gamma\lt -1\) | 均值有限，常数依赖整个分布 |
| \(M(x)\sim\exp\sqrt{\log x}\) | 应解 (3)；\(M(r)/M(\sqrt X)\to e^{1/4}\) |

末行可令大 \(x\) 时 \(M(x)\) 与所给函数仅差常数。取该函数导数作大 \(x\) 的生存函数，它最终正且递减，可以在有界区间补成概率分布。令 \(s=\sqrt{\log r}\)，则 \(2s^2=\log X+s+\log2+o(1)\)，从而 \(s-\sqrt{\tfrac12\log X}\to1/4\)。这说明一般缓变函数在未知尺度 \(r\) 处的取值需要保留。

## 三　尾指数 \(0\lt \alpha\lt 1\) 的尺度和两个不同常数

设 \(\bar F(x)=x^{-\alpha}L(x)\)，\(0\lt \alpha\lt 1\)，\(L\) 正缓变。定义
\[
 H_\alpha=2^{\alpha-1}\Gamma(1-\alpha),\qquad
 B_\alpha=\alpha\int_0^\infty\tau(s)s^{-1-\alpha}\,ds. \tag{6}
\]
则 \(h(k)/\bar F(1/k)\to H_\alpha\)，\(b(k)/\bar F(1/k)\to B_\alpha\)，并且 \(2B_\alpha>H_\alpha\)。令 \(r_\alpha\) 为 \(x/\bar F(x)\) 的广义逆在 \(X=J/g\) 处的值，于是 \(r_\alpha/\bar F(r_\alpha)\sim X\)。体阈值满足
\[
 (2H_\alpha)^{1/(1+\alpha)}
 \le \liminf_{g/J\downarrow0}\frac{t_c}{g r_\alpha}
 \le \limsup_{g/J\downarrow0}\frac{t_c}{g r_\alpha}
 \le (4B_\alpha)^{1/(1+\alpha)}. \tag{7}
\]
尤其 \(\log(t_c/J)/\log(g/J)\to\alpha/(1+\alpha)\)。若 \(\bar F(x)\sim A x^{-\alpha}\)，分母 \(g r_\alpha\sim(AJg^\alpha)^{1/(1+\alpha)}\)。超出 (7) 上端的严格射线有几乎处处的逐根指数衰减，低于下端的严格射线有几乎处处的体发散。正则变化使同一有理参数夹逼适用于体阈值的样品上下极限。

**证明。** 正测度 \(\mathbb P(W/x\in ds)/\bar F(x)\) 在 \((0,\infty)\) 上模糊收敛至 \(\alpha s^{-1-\alpha}ds\)，因为其在每个正端点半线上方的质量趋于 \(s^{-\alpha}\)。对有界连续 \(f\) 且零附近 \(|f(s)|\le C s^p,\ p>\alpha\)，可在此收敛中积分 \(f\)。大于 \(B\) 的尾由 \(C\bar F(Bx)/\bar F(x)\) 控制。小于 \(\delta\) 的部分由 \(Cp x^{-p}\int_0^{\delta x}y^{p-1}\bar F(y)dy/\bar F(x)\) 控制；Karamata 积分给其上极限 \(O(\delta^{p-\alpha})\)。故先固定 \(\delta,B\) 再移去截断。将此用于 \(f=D,\tau\)；\(D\) 的极限积分分部即为 \(H_\alpha\)，\(\tau\) 的积分就是 \(B_\alpha\)。第一节已证 \(U>D\) 全部正区间严格，故常数严格分离。沿 \(t=c\,g r_\alpha\)，\(K\bar F(1/k)\to c^{-1-\alpha}\) 且 \(K\to\infty\)；用 \(2Kh\) 与 \(q\) 的严格一侧条件即证 (7)。单调广义逆的渐近见正则变化反演定理。[Karamata 积分与反演，定理 1.5.11–1.5.12](https://doi.org/10.1017/CBO9780511721434.003)

令 \(j_{0,m}\) 为 \(J_0\) 的第 \(m\) 个正零点。整函数乘积 \(I_0(s)=J_0(is)=\prod_m(1+s^2/j_{0,m}^2)\) 在紧集上可作对数求导，给 \(\tau(s)=2s\sum_m(j_{0,m}^2+s^2)^{-1}\)。代入 (6)，Tonelli 和 \(\int_0^\infty y^{-\alpha}/(1+y^2)dy=\pi/[2\cos(\pi\alpha/2)]\) 给
\[
 B_\alpha=\frac{\pi\alpha}{\cos(\pi\alpha/2)}\sum_{m\ge1}j_{0,m}^{-1-\alpha}. \tag{8}
\]
例如 \(\alpha=1/2\) 时 \(H_{1/2}=\sqrt{\pi/2}\)，数值积分给 \(B_{1/2}\simeq1.295376\)，(7) 两端约为 \(1.84527,\ 2.99436\)。中间的实际前因子尚未由这两个比较决定。[NIST DLMF，整函数乘积 10.21.15](https://dlmf.nist.gov/10.21.E15) · [虚轴延拓 10.27.6](https://dlmf.nist.gov/10.27.E6) · [导数 10.29.3](https://dlmf.nist.gov/10.29.E3)

## 四　边界两种弱键之差

对 \(\bar F(x)=L(x)/x\)（允许 \(L\) 使均值有限），两微观核的次阶差仍可测出
\[
 2b(k)-h(k)\sim D_1\,\bar F(1/k),\qquad
 D_1=\int_0^\infty\frac{2\tau(s)-(1-e^{-2s})/2}{s^2}\,ds>0 .
 \tag{9}
\]
事实上 \(U-D=s^2+O(s^3)\) 于零点，在无穷远有界。上节的测试函数论证可直接取 \(\alpha=1,\ p=2\)，故 \(\mathbb E[(U-D)(kW)]/\bar F(1/k)\to D_1\)。另一方面，\(h-\mathbb ED=O((\mathbb ED)^2)\)，将其除以 \(\bar F(1/k)\) 可用 \(C k M(1/k)^2/L(1/k)\to0\) 控制，因为 \(M^2/L\) 缓变。式 (9) 得证。此处的系数属于两个微观比较键。纯模型首项没有给临界乘积趋于 \(1/2\) 的速度，因此 (9) 不能给出物理体阈值的精确次阶常数。

精确 Pareto 生存函数 \(\bar F(x)=1\)（\(x\lt 1\)），\(\bar F(x)=1/x\)（\(x\ge1\)）可独立检验两式。此时 \(\mathbb E f(kW)=k\int_k^\infty f(s)s^{-2}ds\)。下表按此式作一维数值积分，展示逼近的量。证明使用的是正积分与极限估计。

| \(k\) | \(h(k)/(k\log(1/k))\) | \(2b(k)/(k\log(1/k))\) | \([2b(k)-h(k)]/k\) |
| ---: | ---: | ---: | ---: |
| \(10^{-2}\) | 0.986988 | 1.295087 | 1.418849 |
| \(10^{-4}\) | 0.971525 | 1.147543 | 1.621180 |
| \(10^{-8}\) | 0.985323 | 1.073771 | 1.629278 |
| \(10^{-12}\) | 0.990215 | 1.049181 | 1.629282 |

可复算时令 \(s=e^z\)，两项的积分端点取 \(z=\log k,50\)，作 16000 等分的复合 Simpson 求积，末端按有界核在无穷远的极限补尾；\(s\lt 30\) 由 \(I_0,I_1\) 正幂级数求比，大于此值使用固定阶大参数渐近式的前 11 项（含常数项）。\(D_1\simeq1.629282\)，可直接对 (9) 作同一对数变量积分。表中舍入精度足以辨别两个首阶同向的核在下一级的差。[NIST DLMF，大参数式 10.40.1](https://dlmf.nist.gov/10.40.E1)

## 五　指定根在弱耦合极限的可测分界

冷侧在每个固定 \(g\) 的根和是否已经无穷，可以同另一个逐根问题分开检验。在 (2) 下，在一个事先固定的物理根 \(o\) 观察已经取过热力学极限的 \(\chi_\omega(o)\)。仍令 \(r\) 满足 (3)，\(t=cgr\)。若 \(0\lt c\lt 1\)，存在 \(a_c>0\) 使
\[
 \mathbb P\{\chi_\omega(o)\ge a_c K^2\}\longrightarrow1.
 \tag{10}
\]
若 \(c>1\)，\(\mathbb E\chi_\omega(o)=O_c(K)\)，从而 \(K^{-2}\chi_\omega(o)\to0\) 于 \(L^1\)。对 \(\bar F(x)\sim A/x\) 或 \(0\lt \mathbb EW\lt \infty\)，在每条固定严格冷射线上还可取几乎必然的 \(\liminf\chi_\omega(o)/K^2>0\)，在每条固定严格热射线上几乎必然 \(\chi_\omega(o)/K^2\to0\)，均沿连续的 \(g/J\downarrow0\)。热侧这个几乎处处版本适用于整个 (2) 类。比较结论在将这些射线换成渐近等价的温标时仍成立，可在稍暖和稍冷的两个严格倍比间夹逼。

**热侧大小。** 一根直行强轨两端的全部几何和为 \(S=(1+a)/(1-a)=O(K)\)。对简单路径平均后按是否换轨及换轨次数求和，得
\[
 \mathbb E\chi_\omega(o)\le S+S^2 b(k)/(1-q).
\]
(4) 给出严格的 \(q\lt 1\) 余量，且 \(b(k)=O(1/K)\)，故得所述阶。保留单条强轨也给 \(\chi_\omega(o)\ge S\)。

**冷侧一根导轨与全部垂直自旋的平均。** (2) 的缓变性允许选 \(\epsilon_k\downarrow0\) 使 \(M(\epsilon_k/k)/M(1/k)\to1\)：先逐个固定 \(\epsilon=1/l\) 后作慢速对角选择。取一个母稿的 \(u_j\downarrow1/2\)，满足 \(u_j\lt u_{\rm e}=\lim KkM(1/k)=1/(2c^2)\)，固定 \(\gamma=u_j/u_{\rm e}\lt 1\)。对逐样品原键作铁磁减弱，以独立键
\[
 Y=\gamma k(W\wedge(\epsilon_k/k)),\qquad
 0\le Y\le\epsilon_k,\quad m=\mathbb E Y,\quad Km\to u_j
\]
组成对照。以母稿该 \(j\) 的 \(\ell_j\) 取偶数 \(n=2\lfloor\ell_j K/2\rfloor\)，选使实际 \(H\) 根位于中央的自由方块。对 \(V\) 根用转置。纯均值块 \(K,m\) 满足 \(n/K\to\ell_j,\ nm\to\ell_j u_j\)；其标记路径及浴经验律有同一 Haar 旋转方向，均值长度在闭方块有正下界 \(m_*>0\)。

现说明这个块的指定根结论可传给减弱后的样品。对任意与所用环境独立的归一角度律 \(\nu\)，令 \(Z_\nu=\int\exp(\sum_z(Y_z-m)b_z)d\nu\)，其中 \(b_z=\cos(\theta^H_z-\theta^V_z)\)。因 \(\operatorname{Var}Y\le\epsilon_k m\)，对固定 \(s\ge1\)，有
\[
 \mathbb E Z_\nu^{\pm s}
 \le\exp(C s^2 e^{s\epsilon_k} n^2\epsilon_k m)
 =\exp(O_s(n\epsilon_k)).
\]
这是对中心化、绝对值至多 \(\epsilon_k\) 的变量展开指数的二阶余项，逐键相乘，再对 \(\nu\) 用 Jensen。也可用在预定事件上条件化后的 \(\nu\)。故对每个 \(\delta>0\)，\(|\log Z_\nu|>\delta n\) 的概率对每个固定 \(s\) 终于至多 \(2e^{-s\delta n/2}\)。拔去所有触及根行的换轨键最多改动 \(n\epsilon_k=o(n)\) 的对数权。母稿均值块的速度 \(n\) 经验律集中遂传给淬火浴；每个固定样品仍有同时旋转不变性，故浴的极限是最大点单轨道上的 Haar 推前。这里对任一固定轨道邻域应用上述事件概率对数界即可，也可对可数邻域同时使用。

先以均值 \(m\) 重新接入根行，该行独立的开链先验经母稿标记再加权，给定 Haar 方向 \(N\) 后，中央 \(H\) 根的一阶矩为 \(m_H N\)，\(m_H\ge m_*\)。垂直总自旋的面积平均 \(\bar V=n^{-2}\sum_{i,j}V_{ij}\) 由同一浴经验律趋于 \(\bar m_V N\)，\(\bar m_V\ge m_*\)。确实，沿线离散时刻的平均在紧的连续路径集上一致趋于时间积分，紧集外的质量由经验律紧性控制。带回均值根轨的总倾斜 \(nm=O(1)\)，旋转等变的再加权保留上述共同方向。最后把这一行的 \(n\) 个换轨键换回实际 \(Y_z\)。给定浴环境，它们独立于以均值接回的归一律 \(\nu_{\rm root}\)。余下对数倾斜记 \(\Delta_{\rm root}\)，固定配置时其指数矩满足 \(\mathbb E e^{s\Delta_{\rm root}}\le e^{O_s(\epsilon_k)}\)，因为 \(nm=O(1)\)。所以
\[
 \mathbb E\!\left[\left(\int|e^{\Delta_{\rm root}}-1|d\nu_{\rm root}\right)^2
        \,\middle|\,W_{\rm bath}\right]\le C\epsilon_k .
\]
其中使用 \(\mathbb E e^{\Delta_{\rm root}}\ge1\) 及上式的 \(s=2\) 情形。若括号中积分为 \(u\lt 1\)，重新归一化的 \(L^1\) 距离至多 \(2u/(1-u)\)。于是实际减弱块的 \(\langle H_o\cdot\bar V\rangle\) 依环境概率趋于 \(m_H\bar m_V\ge m_*^2\)。恢复原键、从内盒比较到原无限图后，\(\chi_\omega(o)\ge n^2\langle H_o\cdot\bar V\rangle_{\rm weakened\ box}\)，从而得 (10)。[固定开放块标记及其再加权 (O5)–(O9)](open-block-large-deviations.md) · [首分岔与闭方块均值下界](open-block-bifurcation.md)

**沿一个样品的连续温标。** 以 \(r\) 作参数，\(K(r)=r/[2cM(r)]\) 非减，\(k(r)=1/(cr)\) 递减。在 \(r_n=h^n\le r\le h^{n+1}=r_{n+1}\)（\(h>1\)）内，用两坐标 \((K(r_n),k(r_{n+1}))\) 共同从下比较，从上用 \((K(r_{n+1}),k(r_n))\)。这两对坐标的有效乘积 \(KkM(1/k)\) 分别趋于 \(1/(2c^2h)\) 与 \(h/(2c^2)\)。冷侧选 \(1\lt h\lt c^{-2}\)。若 \(\bar F(x)\sim A/x\)，可取 \(\epsilon_k=\exp[-\sqrt{\log(1/k)}]\)，仍保留 \(M(\epsilon_k/k)/M(1/k)\to1\)；有限均值时可取 \(\epsilon_k=\sqrt{k}\)。沿上述下比较点，\(\sum_n\epsilon_{k(r_{n+1})}\lt \infty\)。根行的 \(L^1\) 密度误差因此几乎处处趋零，浴的轨道集中由指数尾及 Borel–Cantelli 在同一几何序列上几乎处处成立。前一段固定根的正下界遂传到每个足够大的 \(r\)，因为 \(K(r_{n+1})/K(r_n)\to h\)。热侧选 \(1\lt h\lt c^2\)。上比较点满足 \(\mathbb E\chi=O(K(r_{n+1}))\)，且 \(\sum_n 1/K(r_n)\lt \infty\)，后者由 \(M\) 缓变和 \(r_n=h^n\) 得到。Markov、Borel–Cantelli 及同一参数夹逼给连续热射线结论。根可在此事件上再作可数交集。

(10) 测量的是每个固定组态、固定参数先取自由热力学极限后的弱耦合增长。它允许某个样品在每个固定 \(g>0\) 都有有限但随 \(g\) 增大的响应。下面的判据和对照说明为什么后一问题另需控制。

## 六　固定参数下指定根需要额外的尾控制

在 iid 交叉图，\(\mathbb P(W>0)>0\) 保证所有导轨几乎处处连通，根发散在固定参数是零一事件。独立无序分析亦给出了固定大块的 quenched 端口矩集中。但是，固定 \(g,K\) 后的无限空间仍有无穷多不利的有限区域；一次先令 \(K\to\infty\) 才达到的好块密度，不能当成这一固定参数下每个块都好。抛去非常大的 \(W_z\) 所得的新样品提供逐样品相关的下界，截断模型的平均体下界仍然不含固定根的下尾概率。

一条足够的单根桥可以写成精确可检验的矩条件。设 \(X_R^\omega=\sum_{w\in V_R}C^{\Lambda_R}_\omega(o,w)\)，它单调趋于 \(\chi_\omega(o)\)。体冷侧有 \(\mathbb E X_R\to\infty\)。如果还能找到 \(R_j\to\infty\) 使 \(\sup_j\mathbb E[(X_{R_j})^2]/(\mathbb E X_{R_j})^2\lt \infty\)，Paley–Zygmund 给 \(\mathbb P(\chi_\omega(o)\ge\mathbb E X_{R_j}/2)\) 一致正的下界，因此 \(\mathbb P(\chi_\omega(o)=\infty)>0\)，零一定律才可用。本文的有效键下界控制一阶矩，尚缺这类下尾控制。若 \(W\) 有正的本质下界 \(w_-\)，直接删减至纯模型给 \(\liminf t_{\rm root}^2/(2Jg)\ge w_-\)；这并不达到 (1) 的无穷均值尺度。[Pei，§5.1 的体推论及 §7 的固定根问题](https://arxiv.org/html/2609.14201v1#S7)

**真实的余弦链对照。** 在 \(\mathbb Z\) 取独立正整数块长 \(L\)，例如 \(\mathbb P(L=n)=c n^{-5/2}\)，故 \(\mathbb E L\lt \infty,\ \mathbb E L^2=\infty\)。使用平稳更新环境：原点块长 \(L_0\) 的概率为 \(l\,\mathbb P(L=l)/\mathbb E L\)，块内原点位置均匀，左右其余块长独立且取原律。具体地，对一份平稳双边 iid 的块长序列 \(l\)，在悬挂空间 \(0\le j\lt l_0\) 赋测度 \(\mathbb P(dl)\) 乘计数测度再除以 \(\mathbb E L\)。单位平移在块内增加位置，块末跳至下个块的第一个位置，此测度不变。平移不变事件在每块内恒定，且其在块起点的截面是 iid 移位不变事件，因此环境遍历。特别地 \(L_0\lt \infty\) 几乎处处而 \(\mathbb E L_0=\infty\)。[Thorisson，第二章的平稳更新构造](https://interacting.math.cnrs.fr/HT_Chapter%202.pdf#page=38)

块长 \(l\) 内的 \(l-1\) 条物理强键取有限正能量 \(K_l=\tau^{-1}(e^{-1/l})\)，跨块键均取同一有限正能量 \(K_b\)。给定任意逆温 \(\beta>0\)，开链增量独立，基本相关精确等于所经各键的 \(\tau(\beta K_e)\) 的乘积。由 \(1-\tau(s)\sim1/(2s)\) 得 \(K_l/l\to1/2\)，故 \(\tau(\beta K_l)^l\to e^{-1/\beta}\)。于是有 \(c_\beta=\inf_l\tau(\beta K_l)^l>0\)，写 \(\rho_\beta=\tau(\beta K_b)\lt 1\)，逐样品有
\[
 c_\beta L_0\ \le\ \chi_\omega(0)\
 \le L_0+\sum_{j\ne0}\rho_\beta^{|j|}L_j\lt \infty\qquad\text{几乎处处}.
 \tag{11}
\]
最后的非原点和具有有限期望，左边却有无穷期望。平稳开放盒体量仍由截断局部遍历平均几乎处处趋无穷。这对每个固定正逆温成立，且正有理逆温及温度单调性可同时覆盖所有逆温。整个物理链连通，所有键有限且有共同正下界。例 (11) 使用沿一个随机块相关的键，说明遍历、连通、零一性及严格温度余量合在一起也不能完成从体到根的推断。对于本文 iid 交叉图，严格冷侧的指定根结论仍未证。

## 核实来源与适用范围

- Pei 全文 §2 引理 2.1、定理 2.3 与 §5.1、§7 分别用于有限图归一化 Jensen 比较、归一化体极限和对指定根量词的核对。[作者全文](https://arxiv.org/html/2609.14201v1)
- Bingham、Goldie、Teugels 第 1 章的命题 1.5.9a、定理 1.5.11、1.5.12 分别对应边界积分、截断余项和正指数反演。式 (2) 的必要性另用了本模型两核之间的严格差。[出版社章节](https://doi.org/10.1017/CBO9780511721434.003)
- NIST DLMF 10.21.15、10.27.6、10.29.3、10.40.1 提供 Bessel 零点乘积、延拓、对数导数与大参数估计。整函数展开进入 (8)，物理阈值仍由固定参数的热力学比较给出。[DLMF 第十章](https://dlmf.nist.gov/10)
