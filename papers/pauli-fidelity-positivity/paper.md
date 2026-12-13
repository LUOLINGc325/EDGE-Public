# Pauli 保真度认证的正性增益：双比特全支撑定理与典型目标的最优测量阶

目标读者：量子信息、随机矩阵和量子统计研究者。

## 摘要

在总维数 $D$ 中，取 Haar 纯态或 Haar 酉门的归一化 Choi 态。我们构造其投影的显式 Pauli 展开近似，算子范数误差至多 $D^{-1/6}$，非恒等系数绝对和为 $O(\sqrt{D/\log D})$，两者以趋于一的概率同时成立。构造将标准化的 Pauli 期望替换为对数阶奇次幂。证明在有依赖的四重迹中逐项消掉唯一可能贡献主阶的四循环。经正半定修正，近似给出在目标处精确相切的保真度下界。在逐坐标共同绝对误差模型下，物理斜率的量级为 $\sqrt{D/\log D}$，忽略正性的斜率则渐近为 $\sqrt{2D/\pi}$。对于每份样本只返回一个二元 Pauli 结果的模型，在明确的精度范围内，估计任意未知态或通道保真度的极小极大样本数为 $\Theta(D\log(1/\delta)/(\varepsilon^2\log D))$。同阶结果覆盖对数阶精确设计。另用有向二阶子式和整数惯性检验证明每个满支撑双比特门均有严格正增益，给出依赖最小支撑系数的统一下界。

## 精确命题

一律用自然对数。$C$ 表示已知秩一目标投影。考虑以下两种实验。

1. 态实验中 $D=2^n$，$C$ 在 $\mathbb C^D$ 中按 Haar 分布取样，候选 $Y$ 是任意密度矩阵。测量全部非恒等 Hermitian Pauli 字符串，记指标集为 $J$。
2. 门实验中 $d=2^n$，$D=d^2$，$C=|U\rangle\!\rangle\langle\!\langle U|/d$，$U$ 在 $\mathrm U(d)$ 中按 Haar 分布取样。这里 $|U\rangle\!\rangle=\sum_{ij} U_{ij}|i\rangle|j\rangle$。候选 $Y$ 满足 $Y\succeq0$ 且 $\operatorname{Tr}_{\rm out}Y=I_d/d$。测量 $B_{ab}=P_a\otimes P_b^{\mathsf T}$，$a>0,b\ge0$，其中 $P_0=I_d$。记 $J$ 为 $a,b>0$ 的指标集。所有输出局域项 $b=0$ 均保留在测量接口中。

记测量集为 $\mathcal M$，测量算子为 $B_j$，$R_j=\operatorname{tr}(B_jC)$。门的输出局域项在目标处为零，输入局域项由迹保持固定。设 $L(s)$ 是所有满足 $|\operatorname{tr}(B_j(Y-C))|\le s$（每个 $j\in\mathcal M$）的候选中 $\operatorname{tr}(CY)$ 的最小值。定义

$$
s_{\rm phys}=-L'(0+),\qquad s_{\rm wit}=D^{-1}\sum_{j\in J}|R_j|,\qquad g=s_{\rm wit}-s_{\rm phys}.
$$

**定理 1（典型目标的认证）。** 当 $D\to\infty$ 时，以趋于一的概率，同时对所有 $s>0$ 有

$$
1-L(s)\asymp \min\{1,s\sqrt{D/\log D}\}.
\tag{1}
$$

故 $s_{\rm phys}\asymp\sqrt{D/\log D}$，且 $s_{\rm wit}/\sqrt D$ 和 $g/\sqrt D$ 均依概率及在 $L^1$ 中趋于 $\sqrt{2/\pi}$。对任意固定 $\xi>0$，以趋于一的概率有

$$
\tfrac12-\xi\ \le\ s_{\rm phys}\sqrt{\log D/D}\ \le\ \sqrt{\log 4}+\xi .
\tag{2}
$$

**定理 2（二元 Pauli 实验）。** 每次用一份独立同分布的 $Y$，任选一个 $j\in\mathcal M$，只返回期望为 $\operatorname{tr}(B_jY)$ 的一个 $\pm1$ 结果。允许自适应、随机化和任意经典预处理。以趋于一的目标概率，同时对 $0 < \delta\le1/5$ 及 $2D^{-1/6}\le\varepsilon\le1/5$，以失败概率至多 $\delta$ 将 $\operatorname{tr}(CY)$ 估到加性误差 $\varepsilon$ 所需的最小最坏样本数满足

$$
N_*(C,\varepsilon,\delta)\asymp
\frac{D\log(1/\delta)}{\varepsilon^2\log D}.
\tag{3}
$$

若只需区分 $Y=C$ 与 $\operatorname{tr}(CY)\le1-\varepsilon$，同一量级对整个 $0 < \varepsilon\le1/5$ 成立。上下界的常数与目标、误差及维数无关。

**双比特命题。** 门实验中，若 $d=4$ 且全部 225 个跨寄存器系数非零，则对每一个这样的门有 $g>\min_{j\in J}|R_j|/256$，证明见定理 7。

定理 1、2 中 Haar 分布均可替换为精确 $t$ 阶复射影设计或酉设计，$t\ge\lceil6\log D\rceil$。这里的设计分别要求与 Haar 的投影张量矩或酉共轭张量矩匹配至该阶。无需假定设计样本满支撑。

## 正文

### 1. 相关工作与增量

Flammia 与 Liu [1] 给出态和门的 Pauli 重要性采样。Fawzi、Oufkir 与 Salzmann [2，正式版命题 4，预印本命题 5.5] 在二元 Pauli 模型中对 Haar 纯态得到相差对数因子的界。其最大坐标下界与本文下界同源。本文在式 (3) 指定的精度范围内将上界降到该下界的阶，同时处理仅在最大纠缠流形上取样的门。Acharya 等 [3] 利用一次基测量返回的整串结果，能同时取得多个边缘量，超出了这里单次一个符号的接口。

Savadatti 与 Zhang [4，定理 2 至 4、猜想 14] 给出门认证的仿射斜率、正性最优条件和极小极大判据。有限半径传递和线性见证的使用均有先行。本文从目标系数直接构造可计算的低代价算子并证明典型情形的量级，避免逐目标求解优化问题。第 7 至 11 节另以全部允许的局域补全为对象证明双比特猜想，独立于维数增长的概率结论。

### 2. 近似与精确接触

写 $X_j=\sqrt D R_j$。非恒等 Pauli 的平方为恒等，任意两项的迹内积为 $D$ 乘 Kronecker 符号。对奇数 $k\ge3$ 定义

$$
A_k=\frac ID+D^{-3/2}\sum_{j\in J}\frac{X_j^k}{k!!}B_j,\quad
E=C-A_k,\quad \lambda=\|E\|_{\rm op},\quad
a_k=D^{-3/2}\sum_{j\in J}\frac{|X_j|^k}{k!!}.
$$

$k!!$ 为从 $k$ 起隔一项下降到 1 的乘积。记 $a(W)=D^{-1}\sum_{\mathcal M}|\operatorname{tr}(WB_j)|$，则 $a(C)=s_{\rm wit}\le\sqrt D$，一般有 $a(W)\le\sqrt D\|W\|_2$，其中 $\|\cdot\|_2$ 为 Hilbert–Schmidt 范数。这由正交性与 Cauchy 不等式得到。

**引理 3（确定性修正）。** 令 $\Pi=I-C$，$M=\Pi(E+\lambda I)\Pi$，$W=C-M$。则

$$
W\preceq C,\quad \operatorname{tr}(WC)=1,\quad
a(W)\le a_k+3\sqrt D\,\lambda .
\tag{4}
$$

因此对任意 $s\ge0$ 有 $1-L(s)\le s\,a(W)$。反向有

$$
1-L(s)\ge(1-1/D)\min\{1,s/\max_{j\in J}|R_j|\}.
\tag{5}
$$

**证明。** $M\succeq0$ 且 $MC=0$。由 $E-\Pi E\Pi=CE+\Pi EC$ 及 $C$ 的秩一性，右侧两项各自的 Hilbert–Schmidt 范数不超过 $\lambda$。再用 $a(\Pi)=a(C)$ 即得 (4)。对可行 $Y$，$\operatorname{tr}(CY)\ge\operatorname{tr}(WY)$，后者与 1 相差至多 $s\,a(W)$，因为未测坐标的差恒为零。按式 (5) 的最小值比例将 $C$ 与 $I/D$ 混合即得下界。混合可行集说明 $L$ 凸，$L(0)=1$，上面的损失界保证右导数有限。去掉半正定限制后测量坐标可独立取值，故仿射斜率恰为 $a(C)$。证毕。

关键在于 $M$ 与目标正交。直接使用 $A_k$ 只能给出加性偏差，不能靠令半径趋于零来求斜率。特别地，目标可直接计算 $s_{\rm wit}-a(W)$ 作为 $g$ 的下界。

### 3. 对数阶联合矩的控制

以下对两种实验同时证明。用 $m$ 表示需要的最高矩阶，$m=O(\log D)$。记 $\mathcal P(m)$ 为与 $D$ 无关的固定多项式上界，可逐行增大。对非零 Pauli 标号使用二进制向量标记，忽略相位的乘法为异或。任一乘积的迹只有在标号和为零时才非零，此时是维数乘模一相位。对一组乘积，沿置换 $\sigma$ 的各圈分别取迹再相乘记作 $\operatorname{Tr}_\sigma$。记 $c(\sigma)$ 为圈数。

**引理 4（计数界）。** 考虑 $N\le m$ 个 $X$ 的乘积，$N$ 为正偶数。态实验只有一列标号，门实验有输出和输入两列，可任选一列计数。设所选列不同标号的重数为 $t_i$，记

$$
B=\prod_i b(t_i),\qquad b(2a)=(2a-1)!!,\quad b(2a+1)=(2a+1)!!,\quad (-1)!!=1 .
$$

在下述矩展开中，阶数指标 $r\ge j$ 的各项绝对值之和至多为 $B\,\mathcal P(m)D^{-j}$（态）或 $B\,\mathcal P(m)d^{-j}$（门），其中 $j$ 为 $0,1,2,4$ 中任一数。

**态的展开。** 对 $\rho=C$，利用复单位球均匀向量的张量矩 [5]，

$$
\mathbb E\prod_{\nu=1}^N X_{j_\nu}
=\frac{D^{N/2}}{D(D+1)\cdots(D+N-1)}
\sum_{\sigma\in S_N}\operatorname{Tr}_\sigma(B_{j_1},\ldots,B_{j_N}).
\tag{6}
$$

也可将各向同性复高斯向量分为独立的长度与方向，高斯配对产生置换，而长度的 $2N$ 次矩给出分母。无单点圈可贡献。每项为相位乘 $D^{-r}$ 及公共因子 $\prod_{i=0}^{N-1}(1+i/D)^{-1}=1+O(m^2/D)$，其中 $r=N/2-c(\sigma)\ge0$。长度至少三的圈共占至多 $6r$ 个位置，因为 $\ell\le3(\ell-2)$ 对 $\ell\ge3$ 成立。选这些位置并在其上排列的总方式数至多 $(m+1)m^{6r}$。其余是同标号配对，数目至多 $B$。按 $r$ 求几何级数即得结论。

**门的展开。** 此时 $X_{ab}=\operatorname{tr}(P_a U P_b U^\dagger)$。按酉积分公式 [6]，矩等于

$$
\sum_{\sigma,\tau\in S_N}
\mathrm{Wg}_d(\sigma^{-1}\tau)
\operatorname{Tr}_{\sigma}(P_{a_1},\ldots,P_{a_N})
\operatorname{Tr}_{\tau^{-1}}(P_{b_1},\ldots,P_{b_N}).
\tag{7}
$$

此式也可由酉共轭平均在置换算子张成空间上的正交投影得到。对充分大维数 $N\le d$，Gram 矩阵的元为 $d^{c(\sigma^{-1}\tau)}$，其逆的元为 $\mathrm{Wg}_d(\sigma^{-1}\tau)$。令 $\ell=N-c(\sigma^{-1}\tau)$。将 Gram 矩阵除以 $d^N$ 后以单位矩阵为主项作 Neumann 展开。总换位长度为 $u$ 的非恒等置换序列至多 $(2m^2)^u$ 个，因有至多 $2^u$ 种长度分解，每个换位至多 $m^2$ 种选择。到达指定置换须 $u\ge\ell$，非空回路须 $u\ge2$，故

$$
|d^N\mathrm{Wg}_d(\sigma^{-1}\tau)|\le2(2m^2/d)^\ell,\quad
d^N\mathrm{Wg}_d(1)=1+O(m^4/d^2).
$$

两列都无单点圈。设 $e=N/2-c(\sigma)$，$f=N/2-c(\tau)$，$r=e+f+\ell$，置换符号说明 $r$ 为偶数。单项绝对值至多 $2(2m^2)^\ell d^{-r}$。选第一列时 $\sigma$ 的选数至多 $(m+1)m^{6e} B$，再选 $\tau$ 至多 $m^{2\ell}$ 种。交换两列同理。按 $e,f,\ell$ 求和，用 $2m^6/d=o(1)$ 即得引理。证毕。

**推论 5。** 对 $2p\le m$ 有 $\mathbb E X^{2p}/(2p-1)!!=1+O(\mathcal P(m)/D)$。对两个不同坐标 $X,Y$ 及 $2p+2q\le m$，$\mathbb E X^{2p}Y^{2q}$ 除以两个相应的双阶乘，误差界相同。

事实上，选两坐标标号不同的一列，$r=0$ 恰为各标号内部配对，门的另一列沿相同配对必定合法；余项用引理 4，门的次阶至少为 2。固定阶下奇次矩由 Pauli 共轭变号而为零。对两不同标号可以单独翻转其中一个的符号，因二元辛配对非退化且两不同非零向量线性独立。设计的矩与 Haar 相同，因而也满足这些等式。

### 4. 四重迹消去

**引理 6。** 对 $4k\le m$，有

$$
\mathbb E\operatorname{tr} E^4
\le\mathcal P(m)\left(D^{-1}4^k+D^{-3}16^k\right).
\tag{8}
$$

**证明。** 设 $h(x)=x-x^k/k!!$。由投影的 Pauli 展开，$E=D^{-3/2}\sum_{j\in J}h(X_j)B_j$。在四重迹中，每个有贡献的有序四元组的外部权重绝对值为 $D^{-5}$，且每列的四个标号和均为零。各列只有三类，分别记作 G（全异）、P（两对）、S（全同）。在单列标号空间大小为 $b$ 时，三类的数目依次至多为 $b^3,3b^2,b$。这里态的单列标号空间含零共有 $b=D^2$ 个元素，门的每列有 $b=d^2=D$。

展开四个 $h$，选幂 $p_i\in\{1,k\}$，系数为符号乘 $1/\prod_i p_i!!$。若有 G 列，选四个互异标号作引理 4 的计数列，$B$ 正好抵消分母。这四个非零标号仅有一条非平凡二元关系，即四者之和为零，否则会有重复或零标号。因此合法圈在四个标号上的重数要么全偶，要么全奇。因各 $p_i$ 为奇数，至少有一个全奇圈，长度至少四。

态实验的 G 类因而 $r\ge1$。门实验的 GG 类有 $e,f\ge1$，从而 $r\ge2$。先看态的 $r=1$ 和门的 $r=2$。后者必有 $\sigma=\tau$。在两种情况下均恰有一个四圈，各标号在其中出现一次，其余为同标号配对。给定四圈的六种循环次序之一，选择四圈位置及其余配对的方式数为

$$
\prod_{i=1}^4 p_i(p_i-2)!!=\prod_{i=1}^4 p_i!! .
$$

所有二圈的相位为 1，四圈相位只依赖次序与外部标号。在式 (6) 的公共因子或式 (7) 的 $d^N\mathrm{Wg}_d(1)$ 中先取主项 1。上述计数抵消双阶乘后，每个次序的主项与四个幂次无关，故带符号求和恰为零。公共因子误差再多给 $O(\mathcal P(m)/D)$。其余项对态有 $r\ge2$，对门有 $r\ge4$。故这两类的每个四元组内期望均为 $O(\mathcal P(m)/D^2)$。门若仅一列为 G，由偶性仍有 $r\ge2$，每组期望为 $O(\mathcal P(m)/D)$。

没有 G 列而至少一列为 P 时，选 P 列。每对的计数因子满足

$$
\frac{(p+q-1)!!}{p!!q!!}\le
\sqrt{\frac{(2p-1)!!(2q-1)!!}{(p!!q!!)^2}}\le\mathcal P(m)2^k ,
$$

第一步对标准高斯绝对矩用 Cauchy，第二步用 Stirling 公式。因此两对合计至多 $\mathcal P(m)4^k$。全为 S 时，推论 5 与 $(4k-1)!!/(k!!)^4\le\mathcal P(m)16^k$ 给出 $\mathbb E|h(X)|^4\le\mathcal P(m)16^k$。两个 Stirling 界直接代入 $(2j-1)!!=(2j)!/(2^j j!)$ 即得。

态与门的全异情形各至多 $D^6$ 组，门的单列 G 情形至多 $8D^5$ 组。无 G 而有 P 时两实验均至多 $16D^4$ 组，全部 S 至多 $D^2$ 组。乘上 $D^{-5}$ 即得 (8)。证毕。

### 5. 概率界与认证定理

取 $m=\lceil6\log D\rceil$，$k$ 为最接近 $\alpha\log D$ 的奇数，$0 < \alpha < 1/\log 4$，考虑充分大的 $D$。此时 $4(k+1)\le m$。置

$$
Z_p=D^{-2}\sum_{j\in J}X_j^{2p}/(2p-1)!! .
$$

对 $p=(k\pm1)/2$，有

$$
\mathbb E(Z_p-1)^2\le\mathcal P(m)(D^{-1}+4^p D^{-2}).
$$

确实，$|J|/D^2=1+O(1/D)$，在二阶矩中不同坐标用推论 5，相同坐标多出的比值为 $(4p-1)!!/((2p-1)!!)^2\le\mathcal P(m)4^p$。故两个 $Z_p$ 均依概率趋于 1。逐坐标取相邻偶幂的几何平均再用 Cauchy 得

$$
a_k/\sqrt D\le \sqrt{Z_{(k-1)/2} Z_{(k+1)/2}/k}.
\tag{9}
$$

式 (8) 与 $\lambda^4\le\operatorname{tr} E^4$ 给出 $\lambda=o_{\mathbb P}(1/\sqrt{\log D})$。对任意 $\beta>2$ 且 $\beta^2 < 6$，取 $p=\lfloor\beta^2\log D/2\rfloor$。推论 5、Markov 不等式及 Stirling 公式给出

$$
\Pr\{\max_{j\in J}|X_j|>\beta\sqrt{\log D}\}
\le D^2\frac{(1+o(1))(2p-1)!!}{(\beta^2\log D)^p}
\le D^{2-\beta^2/2+o(1)}.
\tag{10}
$$

用 (4)、(5)、(9)、(10)，对给定 $\xi$ 固定足够靠近端点的 $\alpha,\beta$，得到 (2)。再用 $1-L(s)\le1$ 得 (1)，无须对半径取并集。

由推论 5 及变号对称性，单坐标及任意两个不同坐标的固定阶矩趋于标准正态及两个独立标准正态的对应矩。高斯矩确定分布，四阶矩界保证绝对值及两绝对值乘积的一致可积性。推论对每个维数中任意选出的不同坐标成立，故相应期望收敛关于选择一致。展开 $D^{-2}\sum|X_j|$ 的方差即可得 $s_{\rm wit}/\sqrt D\to\sqrt{2/\pi}$ 于 $L^2$。再用 $0\le s_{\rm phys}/\sqrt D\le1$ 与 (2)，得定理 1 的其余结论。以上只使用不超过 $m$ 阶的矩，故设计情形也成立。

### 6. 统计上界和自适应下界

为得到明确的偏差，改取 $\alpha=1/32$。式 (8) 右端为 $D^{-1+(\log4)/32+o(1)}$，故 $\lambda\le D^{-1/6}$ 以趋于一的概率成立。此时 (9) 仍给 $a_k=O(\sqrt{D/\log D})$。

对 $A_k$ 或 $W$，恒等及已知坐标直接计入常数。以其余展开系数绝对值占比抽一个坐标，独立测量一次并乘以系数符号和绝对值总和。其均值加上常数为相应算子的期望，随机部分绝对值为 $a_k$ 或 $a(W)$。总和为零时直接返回常数。Hoeffding 不等式给出将统计误差压到 $\varepsilon/2$ 所需的式 (3) 上界。$A_k$ 的偏差对每个密度矩阵至多为 $\lambda$。对于二选一检验，改用 $W$，其期望在目标处为 1，在备择下至多为 $1-\varepsilon$，取中点作阈值即可，无须偏差项。

下界令 $Y_p=pC+(1-p)I/D$，两种实验中均合法。双侧估计取 $p=0,3\varepsilon$，对应保真度之差为 $3\varepsilon(1-1/D)>2\varepsilon$（充分大 $D$）。检验取 $p=1,1-2\varepsilon$，后者损失至少 $\varepsilon$。式 (10) 的事件上，结果均值 $pR_j$ 的绝对值至多 $1/2$。两假设的一次二元相对熵由卡方散度控制，至多为常数乘 $\varepsilon^2\max_j R_j^2$。条件于同一历史，选坐标的核相同，故链式法则将整个记录的相对熵上界为 $O(N\varepsilon^2\log D/D)$。若允许早停，可补足到最坏次数。任一合格估计器按中点判决即可产生两类错误均至多 $\delta$ 的检验。对判决作数据处理，相对熵至少为 $(1-2\delta)\log((1-\delta)/\delta)\gtrsim\log(1/\delta)$。这证明定理 2，包括自适应下界。所有上界和下界仅依赖同一批目标事件，因而对参数范围同时成立。

### 7. 双比特的全称结论

以下固定 $d=4,D=16$。把 $R$ 的 225 个跨寄存器系数均非零称为满支撑，令 $\eta=\min_{a,b>0}|R_{ab}|$。以 $\lambda_2$ 表示按重数计的第二大特征值。定义

$$
H(v)=\sum_{a,b>0}\operatorname{sgn}(R_{ab})P_a\otimes P_b^{\mathsf T}
+\sum_{a>0}v_a P_a\otimes I,\qquad |v_a|\le1 .
$$

**定理 7（含有限整数核验）。** 对每个满支撑双比特酉门及每个上述 $v$，

$$
\lambda_2(H(v))>\kappa=\frac1{16}.
\tag{11}
$$

因此在原有 240 个坐标的共同误差盒中，

$$
g>\frac{\eta}{256},\qquad
L(s)\ge1-s\left(s_{\rm wit}-\frac{\eta}{256}\right)\qquad(s\ge0).
\tag{12}
$$

**从谱界到认证。** 取支撑于目标正交补的任意密度矩阵 $Z$。该正交补余维一，所以在这些 $Z$ 上的 $\max\operatorname{tr}(ZH(v))$ 至少为 $\lambda_2(H(v))$。若 (11) 成立，借紧致性及连续性，先最大化再对盒取最小仍严格大于 $\kappa$。由紧凸集双线性极小极大定理可交换次序，故存在同一个 $Z$ 使

$$
\sum_{a,b>0}\operatorname{sgn}(R_{ab})\operatorname{tr}(Z B_{ab})
-\sum_{a>0}|\operatorname{tr}(Z B_{a0})|>\kappa .
$$

各 Pauli 期望绝对值至多 1，所以 $C-\eta Z$ 在跨寄存器系数上不发生严格反号。其 $a(\cdot)$ 小于 $s_{\rm wit}-\eta\kappa/16$。它在目标处精确且下界控制物理保真度，仿引理 3 即得 (12)。该传递沿用 [4] 的机制，以下证明新谱界。

### 8. 用有向二元组表示转移符号

双比特转移矩阵的外平方表示见 Eriksson [7，引理 4.1]，其定理 3.1、4.2 还给出单行与整体的范数界。这里重推表示以固定程序的定向约定。表示、单行排序和四维平均各自均不作为新结论。关键是七行符号的相容性及共用局域平移下的两块整盒排除。

以两字符表示张量积，使用下列按 $12,13,\ldots,16,23,\ldots,56$ 字典序排列的有符号 Pauli 基，令 $P_{ji}=-P_{ij}$。

$$
(ZI,-YX,-YY,-YZ,XI,XX,XY,XZ,YI,IZ,-IY,ZX,IX,ZY,ZZ).
\tag{13}
$$

每个基向量变号会同时改变符号系数，局域变量也可变号，故不改变待证结论。设 $E_{ij}=e_i e_j^\top-e_j e_i^\top$。映射 $E_{ij}\mapsto iP_{ij}/2$ 是 $\mathfrak{so}(6)\to\mathfrak{su}(4)$ 的李代数同构。确实，令 $\gamma_1,\ldots,\gamma_5=XI,YI,ZX,ZY,ZZ$，则 $P_{i6}=\gamma_i,\ P_{ij}=-i\gamma_i\gamma_j$（$i < j < 6$）。由反对易关系，重叠一项的括号满足 $[iP_{ij}/2,iP_{jk}/2]=iP_{ik}/2$，不交者对易；两侧各为 15 维。酉门先乘全局相位至特殊酉，取迹零反 Hermitian 对数再通过同构指数化，得到某 $O\in SO(6)$ 使

$$
R_{ij,kl}=O_{ik}O_{jl}-O_{il}O_{jk}.
\tag{14}
$$

反向亦成立，因为 $SO(6)$ 中的矩阵可分平面旋转取实斜对称对数。特别地，左右乘行列式正的带符号置换矩阵对应输出、输入上的 Pauli 置换与变号，$H(v)$ 在相应酉共轭及局域变量重标记下等谱。

可假设 $O$ 无零元。若有零元，满支撑保证所有二阶子式的符号在充分小邻域内不变，有限个矩阵元的零集无内点，故可微扰到无零元的矩阵而保持整个待核验符号阵。任意两行 $x,y$ 的 15 个子式的符号可写成

$$
s_{ij}=w_iw_j\operatorname{sgn}(p_j-p_i),\quad i < j .
\tag{15}
$$

取 $w_i=\operatorname{sgn}(x_i)$ 并按比值 $y_i/x_i$ 排序即得。可令 $w_1=1$（整体翻转）及 $p_1=0$（把顺序中首坐标之前的段搬到末尾，并反转那一段的 $w$）。故 $5!\,2^5=3840$ 个行型足够。固定 $p_1=0$ 后，首行符号决定各 $w_i$，再决定整个排序。程序用从零起的坐标下标。

可令行对 $A=12$ 的符号全为正。由 (15)，在列上翻号排序便可做到。若列操作的行列式为负，同时逆转列顺序（行列式为负）并翻转输出第 1、3 行，使两侧操作均保定向，且 $A$ 的符号恢复全正。以下每次对输出后四行的调整都保持 $A$ 不变。

记符号行 $J$ 的输入算子为 $W_J=\sum_{i < j}s_{J,ij}P_{ij}$。反向时 $W_J,v_J,P_J$ 同时反号。令

$$
(B,C',D',E',F,G)=(34,56,35,64,36,45),\qquad
((J_i,K_i))_{i=1}^3=((B,C'),(D',E'),(G,F)).
$$

把整个 $H(v)$ 转置，再将输出压缩到 $P_A=ZI$ 的 $h=\pm1$ 特征空间。八个反对易项消失。转置后的 $B,D',G$ 在剩余输出比特上成为 $Z,Y,X$，再以 Hadamard 共轭变为 $T=(X,-Y,Z)$。因 $P_{K_i}=P_A P_{J_i}$，令

$$
U_{hi}=W_{J_i}+hW_{K_i},\quad r_{hi}=v_{J_i}+hv_{K_i},\quad t_h=h v_A ,
$$

$$
H_h=L_h+t_h I_8+\sum_i r_{hi}T_i\otimes I_4,\qquad
L_h=I_2\otimes hW_A+\sum_i T_i\otimes U_{hi}.
$$

这是八维压缩，无需子空间不变。再压缩到 $T_i$ 的 $z=\pm1$ 特征向量上，其余两轴期望为零。由特征值交错，

$$
\lambda_2(hW_A+zU_{hi})+t_h+z r_{hi}
\le \lambda_2(H_h)\le\lambda_2(H(v)).
\tag{16}
$$

### 9. 有限枚举如何覆盖连续酉群

**四维过滤。** 对固定轴，式 (16) 左侧按 $h,z$ 的四种取值求平均，局域平移完全消失。交换一对中的两个行型只使 $z$ 变为 $hz$，不改变平均。为严格求界，对斜对称矩阵的上三角坐标 $r$ 写 $P_r=\sum_{i < j}r_{ij}P_{ij}$，$N=\sum r_{ij}^2$，$p=\operatorname{Pf}(r)$，$Q=\sum(\partial p/\partial r_{ij})^2$。有

$$
\det(tI-P_r)=t^4-2Nt^2-8pt+N^2-4Q .
\tag{17}
$$

因为 $N,p,Q$ 在特殊正交合同下不变（梯度的变换也是正交的），可把 $r$ 化成 $x E_{12}+y E_{34}+z E_{56}$，允许带符号的块以保持定向。由 (13) 特征值为 $ax+by+abz$，$a,b=\pm1$，相乘即得 (17)。程序中的数组 K 为 Pfaffian 的 15 个带符号完美匹配。

给定正整数分母 $b$，用 $\det((t+j)I-bP_r)$ 降幂系数略去零后的符号变化数判断是否有至少两个严格正根。全部根为实数，Descartes 法则给出精确数目，因为去掉零根后对 $t$ 和 $-t$ 的符号变化数之和至多为次数，而正负根已经用尽次数。二分即得严格小于 $b\lambda_2(P_r)$ 的最大整数。此处各坐标绝对值为 1 或 3，故 $N\le135,|p|\le405,Q\le15\cdot27^2$。迹为零给出 $4\lambda_2^2\le\operatorname{tr} P_r^2=4N$，这是因为第二大值非负时最大两项之和至少为其两倍，若为负则末三项均不超过它。故搜索区间 $[-16b,16b]$ 足够。

例程 floor2 取 $b=2^{20}$，用更宽的 $[-32b,32b]$ 搜索，系数和中间量由上述界均小于 $2^{104}$，使用有符号 128 位算术。缓存键 $(1000N+p)100000+Q$ 无碰撞。遍历 $3840\cdot3841/2$ 个含重复的无序对，将四个严格下界分子之和大于 $2^{18}$ 的对排除，由 (16) 这些对保证 $\lambda_2(H(v))>1/16$。其余两种次序均保留。

**行端点。** 以行翻号使 $O$ 的后四行首项为正，翻号的奇偶性用这四行的排列补偿。删去首项后以五位数编码每行符号，负为 0，正为 1。四个码因正交性互异。给定一个候选子式符号行 $s$，依次试第一个端点的 32 个符号字 $u$（补回首项）。$s_{ab}u_a u_b$ 必须给出第二行与第一行之比在列 $b$ 和 $a$ 的大小关系。每列比多少列大，这六个计数必须是 0 至 5 的排列。此时去掉最大者递归即知比较确为全序。负比值占非空初始段（正交性），长度至多是第一列的从零开始的名次。逐一反转 $u$ 在该段上的符号就得到第二端点的所有必要选项。makeEndpoints 对每个行型找到 15 种端点对。此处只取必要条件。

**剩余对称性。** 列变换 $(x_1,\ldots,x_6)\mapsto(x_2,\ldots,x_6,-x_1)$ 保持定向与首行对全正。每次变换后重新归一化四个行首符号。六次后只差整体反号，故可在六个位置中选排序后字典序最小的四码集合。把最小码放在行 3，最大码放在行 6，中间两码任选能补偿行翻号奇偶性的顺序。canonical 允许并列，循环保留两种中间次序。对依次为 $i,j,k,l$ 的四码，程序取端点序列分别为 $(i,j,k,l),(i,k,l,j),(i,l,j,k)$ 的三张候选对表的笛卡尔积，得到 $(B,C'),(D',E'),(F,G)$。第三对反序的合法性已由四维过滤说明。

**列方向相容性。** 对固定列 $a < b$，四行上的 $O_{rb}/O_{ra}$ 必须可排序。行 $r,t$ 的比值差（后减前）的符号等于对应子式符号乘 $\operatorname{sgn}(O_{ra}O_{ta})$。将 15 个列对的比较打包成位掩码。四个有向三角形 $(B,G,-D'),(B,-E',-F),(D',C',-F),(G,C',E')$ 各自在任何一位都不能三者同号。负号代表逐位取反。程序在每个三角形用三个掩码的前两者异或与后两者异或的按位或等于 32767 来判断。以上归一化和过滤只可能多留非物理情形，不会漏掉需证的门。

### 10. 八维压缩与实参数盒的整体验证

反设 $\lambda_2(H(v))\le1/16$。对每个 $h,i$ 令 $p_{hi},q_{hi}$ 分别是严格小于 $8\lambda_2(hW_A+U_{hi})$ 与 $8\lambda_2(hW_A-U_{hi})$ 的最大整数，由 bound 用式 (17) 求得，分母 8 时有符号 64 位足够。设

$$
a_{hi}=p_{hi}+q_{hi},\quad c_{hi}=q_{hi}-p_{hi},\quad
M_h=\max\{-16,\max_i(a_{hi}-1)\}.
$$

由式 (16) 的两式相加、$|v_A|\le1$ 及 $t_h=-t_{-h}$，

$$
M_{-h}\le16t_h\le-M_h .
$$

若 $M_++M_->0$ 即矛盾。否则固定任一 $h$，令 $\alpha=M_{-h}$，单独使用两式得

$$
2q_{hi}+\alpha-1\le16r_{hi}\le1-\alpha-2p_{hi}.
$$

得到中心 $c_{hi}$、半径 $R_i=1-\alpha-a_{hi}$ 的闭区间。放宽不同 $h$ 之间的联动不会丢失可行点。对子盒的整数中心 $c$ 与整数半径 $R$，设

$$
J=16 L_h+(\alpha-1)I_8+\sum_i c_iT_i\otimes I_4
-\left\lceil\sqrt{\sum_i R_i^2}\right\rceil I_8 .
$$

因 $T_i$ 两两反对易，$\|\sum_i u_i T_i\|_{\rm op}=\|u\|_2$。故盒内均有 $16H_h-I_8\succeq J$。只要 $J$ 有两个正特征值就与反设矛盾。例程 cover 优先检验整盒，必要时选最大半径 $R_i>1$，中心沿该轴分别移动 $\pm\lfloor R_i/2\rfloor$，半径改为 $\lceil R_i/2\rceil$。两个子盒覆盖整个母盒，必须两者均通过。深度最多为九，证据不足会返回未证。任意一个 $h$ 的盒被排尽即足够，因为两块必须同时满足 (16)。

**整数惯性。** initW 按 (13) 构造矩阵，利用 $Y|b\rangle=i(-1)^b|1-b\rangle$。右上块的轴项为 $16U_{h1}+c_1 I+i(16U_{h2}+c_2 I)$。给定 $J$，例程 two 先检查每行欧氏范数不超过 400，否则不作证。此前 $|p_{hi}|,|q_{hi}|\le128$，标量测试后 $|\alpha|\le16$，故 $R_i\le273$，子盒中心绝对值至多 529，半径范数上取整至多 473。$W$ 各项为 15 个单位范数矩阵的和，初始矩阵各实虚分量小于 4096，平方和计算安全。

记 $d_k$ 为 $J$ 的 $k$ 阶顺序主子式，$d_0=1$。消去 $k$ 项后，尾部元素 $a_{ij}$ 是前 $k$ 行列各增补第 $i$ 行、第 $j$ 列的子式（下标从零起）。取 $p=a_{kk}=d_{k+1}$，更新上三角

$$
a_{ij}\ \longleftarrow\ (p a_{ij}-\overline{a_{ki}}a_{kj})/d_k,\qquad k < i\le j .
$$

由 Schur 补行列式公式归纳即得子式不变量，两个整数分量都整除。遇必需的零主元不作证。合同消元的普通主元为 $d_{k+1}/d_k$，找到两个正主元即可停止。末步以 $w=d_7 a_{77}-|a_{67}|^2=d_6d_8$ 判断 $w/(d_6 d_7)$ 的符号，无须存入 $d_8$。零值不计正。由 Hadamard 界，存储的子式模至多 $400^7 < 2^{61}$，实虚分子绝对值至多 $3\cdot400^{14} < 2^{127}$，故用 64 位有符号存储及乘法前提升至有符号 128 位足够。无浮点判决。

### 11. 可复算证书与结论

源文件为 [enumerate.cpp](reproduction/enumerate.cpp) 与 [cut.h](reproduction/cut.h)。在两文件所在目录用支持有符号 128 位整数的 GCC 运行下列命令，保持断言启用。无需外部数据、浮点求根、随机种子或求解器。

~~~sh
g++ -std=c++17 -O3 enumerate.cpp -o enumerate
./enumerate
~~~

表 1 给出核验程序所需的完整计数。其标准输出用于逐条列出未决构型，应为空。标准错误流给出计数，退出码应为 0。

| 表 1　核验步骤 | 计数 |
| --- | ---: |
| 保留的无序行型对 | 16,680 |
| 被排除对的最小四项分子和 | 279,979 |
| 规范化后的三表乘积总数 | 1,074,360,381 |
| 通过四个三角形检查的组合 | 209,658,988 |
| 未决组合 | 0 |

由于 $279979>2^{18}$ 且八维检验没有未决组合，(11) 得证。这里计的是归一化与放宽后的离散组合，多组可以来自同一等价类，有些组合也可能没有对应的门。覆盖性来自第 8、9 节；表 1 不能单独代替覆盖性证明。

### 12. 适用范围与局限

双比特结论在一个跨寄存器系数趋零时给出的保证可退化。满支撑在 Haar 意义下为满测度，因为每个对应的转移系数是非恒零实解析函数（可用 Pauli 间的酉共轭使该系数为 1），非恒零实解析函数在连通解析流形上的零集为零测集。因而定理 7 也给出 [4，定理 15] 中原来有条件的双比特几乎处处正增益。本文未证明所有更高比特数的全称结论。

式 (2) 没有给出最优常数。式 (3) 的双侧结论不可直接外推至任意小的 $\varepsilon$。[2，正式版注 9，式 (108)] 在符号扰动仍为物理态的极高精度段已给出与 $s_{\rm wit}^2\log(1/\delta)/\varepsilon^2$ 同阶的态估计下界，与直接采样的上界相匹配。本文没有确定两个精度段之间的完整过渡规律。测量样本数没有计入经典系数表的制作开销，也不适用于一次返回多列数据的测量模式。所有结论假定观测模型与所述实验一致，未推导设备失准的误差界。

## 参考文献

1. S. T. Flammia 与 Y.-K. Liu，Direct Fidelity Estimation from Few Pauli Measurements，Physical Review Letters 106, 230501 (2011)，[DOI](https://doi.org/10.1103/PhysRevLett.106.230501)。
2. O. Fawzi、A. Oufkir 与 R. Salzmann，Optimal Fidelity Estimation from Binary Measurements for Discrete and Continuous Variable Systems，PRX Quantum 7, 010309 (2026)，[DOI](https://doi.org/10.1103/qd1c-1fk9)，[预印本](https://arxiv.org/abs/2409.04189)。
3. J. Acharya、A. Dharmavarapu、Y. Liu 与 N. Yu，Sublinear Copies Suffice for Fidelity Estimation with Pauli Measurements (2026)，[预印本](https://arxiv.org/abs/2609.35547)。
4. S. Savadatti 与 P. Y. Zhang，Beyond the Stabilizer Norm: Physicality and Resource Allocation in Pauli-Limited Quantum Certification (2026)，[预印本](https://arxiv.org/abs/2611.27724v1)。
5. A. W. Harrow，The Church of the Symmetric Subspace (2013)，[预印本](https://arxiv.org/abs/1308.6595)。
6. B. Collins 与 P. Śniady，Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group，Communications in Mathematical Physics 264, 773–795 (2006)，[DOI](https://doi.org/10.1007/s00220-006-1554-3)。
7. L. Eriksson，Exact Plucker-Grassmannian L4 and L1 Extremal Laws, Universal Lambda^2(O(m)) Non-Hadamard Ceilings, Hierarchy Inversion on Ad(SU(4)) = Lambda^2(SO(6)), and Lie-Algebraic Realizability Barriers for Two-Qubit Gate Magic，AIRR [v1](https://airr.science/papers/ARR-2026-4BQB4HEQAX8G6RG9/versions/v1/) (2026)，未经同行评议。
