# 除法归一化神经回路的稳定性边界

对应[公开论文](paper.md)。

## 中文研究导读：普适稳定架构、核预算与复谱条件

本研究分析 ORGaNICs 主模型的平衡点及其局部稳定性。核心结论是：循环矩阵的最大奇异值不足以控制稳定性；允许怎样的池化结构，决定了可以获得怎样的普适保证。完整陈述与证明见英文论文。

## 一、问题、模型与结论范围

Rawat、Heeger 与 Martiniani 在 NeurIPS 2024 的 Conjecture 5.3 中询问：对主文 Eq. (15)，若循环矩阵最大奇异值等于 1、刺激范数不超过 1，是否对其他允许参数都至少存在一个渐近稳定平衡点？这是存在性猜想，发现一个不稳定平衡并不足以否定它。[1]

本文统一写作

$$
\begin{aligned}
T_y\dot y&=-y+u+D(\mathbf1-\sqrt{a_+})Ry,\\
T_a\dot a&=-a+c+W(a_+\odot y^2).
\end{aligned}
$$

这里 $y,a\in\mathbb R^n$，$a_+$ 表示逐坐标正部；$c_i \gt 0$，$W_{ij}\geq0$，$T_y,T_a$ 为正对角矩阵。$D(v)$ 表示以 $v$ 为对角线的矩阵。原变量对应为 $u=b\odot z$、$c=b_0^2\odot\sigma^2$，所以刺激 $z$ 的范数限制不能直接当作有效输入 $u$ 的限制。任意实输入均可通过正的统一增益缩放成单位球内的刺激；模型允许有符号响应。

所有平衡点满足 $a\geq c\gg0$，故局部分析位于光滑正域。本文的矩阵范数是欧氏诱导算子范数，即最大奇异值。局部指数稳定简称 LES；它比渐近稳定强，但不意味着所有初值都收敛。

研究首先用“无平衡”及“唯一平衡不稳定”两种反例否定原猜想，随后分类更强的性质：**对每组允许参数，恰好存在一个平衡点，且该点在完整 $2n$ 维状态空间中 LES。**

| 参数范围 | 对固定循环矩阵的普适唯一 LES 条件 |
|---|---|
| 任意实 $R$；任意非负 $W$、正基线向量和异质正时间常数 | $R=D(r)$，且每个 $0 \lt  r_i\leq1$（定理 14） |
| 实正规 $R$；共享均匀池、共同基线及每类神经元共同时间常数 | $R$ 可逆且全部特征值位于下文的圆盘与扇区交集 $\mathcal D$（定理 15） |
| 实对称收缩 $R$；同一共享池限制 | $R\succ0$（定理 6） |

后两行的架构限制不能删除。定理 14、15 也没有给出一般系统中“至少存在一个渐近稳定平衡”的完整分类。

## 二、满足原猜想约束的两个反例

### 1. 零谱方向使平衡点不存在

令 $n=2$，时间常数以及 $b,b_0,\sigma$ 均为 1，取

$$
R=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
W=16\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
z=\begin{pmatrix}3/4\\1/4\end{pmatrix}.
$$

两矩阵逐项严格正，$\operatorname{spec}(R)=\{1,0\}$，$\|R\|_2=1$，$\|z\|_2^2=5/8 \lt  1$。任何平衡点必须有 $a=s^2\mathbf1$。投影至核空间得到 $P_{\ker R}y=(1,-1)^\top/4$，从而 $\|y\|_2^2\geq1/8$；池化方程却要求 $1=s^{-2}+16\|y\|_2^2 \gt 2$。矛盾来自核方向保留的输入能量超过可用预算。

### 2. 负谱方向使唯一平衡不稳定

保留相同增益与时间常数，改取

$$
R=\begin{pmatrix}1/4&3/4\\3/4&1/4\end{pmatrix},\qquad
W=30\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
z=\tfrac12\mathbf1.
$$

$R$ 的特征值为 $1,-1/2$，条目仍全部为正。写 $y=x\mathbf1+r(1,-1)^\top$，平衡方程给出 $sx=1/2$、$(3-s)r=0$。在 $s=3$ 处，池化要求 $9=16+540r^2$，不可能；其余情形只有 $r=0,s=4$。因此唯一平衡及完整 Jacobian 谱为

$$
y_*=\tfrac18\mathbf1,\quad a_*=16\mathbf1;\qquad
\operatorname{spec}(J)=
\left\{\tfrac12,-1,
\tfrac{-65+\sqrt{129}}{32},
\tfrac{-65-\sqrt{129}}{32}\right\}.
$$

唯一平衡有一个不稳定方向，故原存在性猜想被严格否定。定理 4 进一步用全部平衡点的一致紧性、隐函数定理和双曲性持久性，证明此结论在完整参数空间的相对开邻域中保持。它容许小的非对称循环、非均匀池化、不同基线和异质时间常数；紧性论证负责排除扰动后在远处出现额外平衡。

## 三、任意池化下的完整架构分类

### 1. 正对角循环与零对角预算

定理 14 从任意实矩阵 $R$ 出发，不预设对称性或收缩性。若要求对所有实输入、所有 $c\gg0$、所有 $W\geq0$ 及所有正对角 $T_y,T_a$ 都有唯一 LES 平衡，则充要条件恰为 $R=D(r)$、$0 \lt  r_i\leq1$。即使将池化限制为逐项严格正的稠密矩阵，或将有效输入限制在欧氏单位球，这个分类仍成立。

定理 11 还允许 $r_i=0$。设 $Z=\{i:r_i=0\}$，则准确条件为

$$
\rho\!\left(W_{ZZ}D(u_Z^2)\right) \lt  1.
$$

满足时唯一平衡在完整状态空间中 LES；达到或超过 1 时没有有限平衡。空指标集的谱半径定义为零。这里检验的是零循环坐标之间的池化子块，不需要 $W$ 不可约、对称或具有正对角。

证明先消去响应，令 $g_i(t)=1-r_i+r_i\sqrt t$，得到

$$
a=T(a):=c+Wf(a),\qquad
f_i(t)=\frac{t u_i^2}{g_i(t)^2},\qquad
y_i=\frac{u_i}{g_i(a_i)}.
$$

$f_i$ 单调，且 $T(\theta a) \lt  \theta T(a)$ 对 $\theta \gt 1$ 成立。严格性来自 $c\gg0$，由最大坐标比值可证明唯一性。令 $d_i=u_i^2$ 于 $Z$、其余为零，$m_i=0$ 于 $Z$、其余为 $u_i^2/r_i^2$，则

$$
L=WD(d),\qquad
\bar a=(I-L)^{-1}(c+Wm),\qquad c\leq a_*\leq\bar a.
$$

预算小于 1 时，非负 Neumann 级数给出该上界，从 $c$ 开始的单调迭代收敛到平衡。反向由 $La\leq a-c \lt  a$，在以 $a_i$ 加权的最大范数中得到 $\rho(L) \lt  1$，同时排除等号。

这一静态谱半径判据是 2019 年 IEEE TSP 标准干扰映射理论的模型应用；正凹映射迭代的几何收敛也已有一般理论。[4,5] 本文不将这些通用原理计作原创。静态迭代的收敛还不能替代连续时间神经系统的稳定性证明。

### 2. 全状态稳定与显式谱裕量

在平衡处记 $a_i=s_i^2$、$g_i=1-r_i+r_i s_i$、$Q=WD(y^2)$。由完整 Jacobian 消去响应扰动，对可能的特征值 $p$ 得到

$$
(1+p\tau_{a,i})v_i
=\sum_jQ_{ij}
\frac{p\tau_{y,j}+1-r_j}{p\tau_{y,j}+g_j}\,v_j.
$$

当 $\operatorname{Re}p\geq0$，分式模长不超过 1，而 $Qa=a-c \lt  a$。在最大 $|v_i|/a_i$ 的坐标应用该严格预算便产生矛盾。因此全 Jacobian 为 Hurwitz，而非仅某个简化子系统稳定。证明没有除以输入或响应分量，故包含零输入和零循环坐标。

推论 12 给出无需预先解平衡方程的裕量。定义

$$
\gamma=\min_i\frac{c_i}{\bar a_i},\qquad
\eta=\min\left\{
\min_i\frac{1-r_i+r_i\sqrt{c_i}}{2\tau_{y,i}},
\frac{\gamma}{2\max_i\tau_{a,i}}\right\} \gt 0.
$$

则谱横坐标 $\alpha(J):=\max\operatorname{Re}\operatorname{spec}(J) \lt  -\eta$。这是给定参数下的线性谱界，不声称参数一致的非线性吸引域或全局收敛。

### 3. 任意非对角项的局部失稳构造

引理 13 对任意 $R_{j\ell}\ne0$、$j\ne\ell$ 给出统一构造：

$$
q=\frac{R_{jj}+3}{R_{j\ell}},\quad
\varepsilon=\frac1{2\sqrt{1+q^2}},\quad
u=y=\varepsilon(e_j-qe_\ell),\quad a=\mathbf1,
$$
$$
T_y=T_a=I,\qquad
W=\frac{e_je_j^\top}{2\varepsilon^2},\qquad
c=\mathbf1-\tfrac12e_j.
$$

此时 $\|u\|_2=1/2$，且 $\det(tI-J)=(t-1/2)(t+2)(t+1)^{2n-2}$。故存在一个双曲不稳定平衡。给 $W$ 加足够小的正稠密矩阵，可在原平衡附近延续出不稳定平衡。该论证只否定普适“唯一且稳定”，**不排除同一系统另有稳定平衡**。

对角项若为负或大于 1，零输入下选择适当基线即可失稳；若为零，则可触发上一节的临界预算而无平衡。这补齐定理 14 的必要性。若只要求“每个已经存在的平衡都 LES”，不要求存在，则精确范围改为 $0\leq r_i\leq1$。

正定性本身也不能保护任意池化。例如取 $R=\left(\begin{smallmatrix}3/4&1/4\\1/4&3/4\end{smallmatrix}\right)$、$W=\left(\begin{smallmatrix}512&1\\1&1\end{smallmatrix}\right)$、$u=y=(1,-15)^\top/32$、$a=\mathbf1$、$c=(287/1024,399/512)^\top$，时间常数为 1。虽然 $R\succ0$、$\|R\|_2=1$，且两矩阵全部正，仍有 $\det(-J)=-61711/65536 \lt  0$，从而存在正实特征值。这里同样不作唯一性断言。

## 四、共享池允许的正规复谱区域

定理 15 改用共享架构 $W=k\mathbf1\mathbf1^\top$、$k=w/n$、$c=c_0\mathbf1$、$T_y=\tau_yI$、$T_a=\tau_aI$。循环矩阵为任意实正规矩阵 $RR^\top=R^\top R$，无需先假定收缩。精确谱区域是

$$
\mathcal D=\{\alpha+i\gamma:
\alpha\geq\alpha^2+\gamma^2,\quad |\gamma|\leq\alpha\}.
$$

它是圆盘 $|\lambda-1/2|\leq1/2$ 与扇区的交集，包含两条边界。对所有实输入和正标量参数都唯一 LES，当且仅当 $R$ 可逆且全部特征值位于 $\mathcal D$。若非零谱满足该条件但允许核，则准确预算为 $\beta_0=k\|P_{\ker R}u\|_2^2$：小于 1 时唯一 LES，达到或超过 1 时无平衡。谱条件自身已推出 $\|R\|_2\leq1$。

共同抑制差严格按 $\tau_a(\dot a_i-\dot a_j)=-(a_i-a_j)$ 衰减。因此完整线性化保留 $n-1$ 个商空间特征值 $-1/\tau_a$，其余为 $n+1$ 维共享子系统；这里使用不变子空间及商空间，而不假定正交补也不变。

每个平衡的共同抑制可写成 $a=s^2\mathbf1$，其中 $s\geq\sqrt{c_0} \gt 0$。实正规矩阵可正交分成实标量块及二维旋转块。对特征值 $\alpha+i\gamma$，令 $g=1+\alpha(s-1)$、$h=g^2+\gamma^2(s-1)^2$。全部平衡由

$$
\frac{c_0}{s^2}+k\sum_j\frac{\|u_j\|_2^2}{h_j(s)}=1,
\qquad y=[I+(s-1)R]^{-1}u
$$

恢复，二维共轭对按一份二维能量计数。圆盘条件使非零谱块的 $h_j$ 严格增加，零谱块则有 $h_j\equiv1$。连同正基线项，预算函数严格下降至核预算，故控制存在唯一性。

稳定性还需要相位条件。令 $B=\alpha+(s-1)(\alpha^2+\gamma^2)$，每个块的反馈传递函数为

$$
H_\lambda(p)=\frac{\alpha p+B}{p^2+2gp+h}.
$$

圆盘与扇区共同保证它在闭右半平面具有正实部；零谱块传递为零。结合正基线项及完整商谱，可排除全 Jacobian 的所有非负实部特征值。重复谱、零输入、两条谱边界都被包含。

必要性有三种机制：谱实部超出 $[0,1]$ 时零输入即可失稳；圆盘条件失败时可构造正实特征值；满足圆盘却违反扇区时，预算仍可严格单调，但旋转反馈产生不稳定复共轭对。最后一项先固定有限时间常数比，再选足够小的正基线比例，不能在固定比例下直接把时间常数比送至无穷。

### 全正三维循环例：唯一平衡的振荡型失稳

命题 16 取

$$
\begin{gathered}
R=\frac1{15}\begin{pmatrix}7&7&1\\1&7&7\\7&1&7\end{pmatrix},\quad
W=\frac{499800}{217}\mathbf1\mathbf1^\top,\\
c_0=1,\qquad\tau_y=1,\qquad\tau_a=1/500,
\end{gathered}
$$
$$
u=\frac1{15000}(7432,67,1)^\top,\qquad
 y_* =\frac1{1000}(12,11,-13)^\top,\qquad
 a_*=2500\mathbf1.
$$

$R,W,u$ 逐项严格正，$\|u\|_2 \lt  1$。循环谱为 $1,(1\pm i\sqrt3)/5$，故 $\|R\|_2=1$，且全部谱实部为正。复谱满足圆盘条件却违反扇区，预算严格下降保证所列平衡唯一。完整特征多项式为

$$
\begin{aligned}
\det(tI-J)&=\frac{(t+500)^2}{3875}Q_4(t),\\
Q_4(t)&=3875t^4+278225t^3+31126185t^2\\
&\qquad+1852976389t+38964384450.
\end{aligned}
$$

将四次部分化为首一多项式，系数均正，但需要检查的四次 Hurwitz 判别量为负。它等于 $-70752700680468784/15015625$。正系数排除非负实根，虚轴条件与二次因子恒等式进一步证明恰有一对右半平面非实根；完整系统为两个不稳定、四个稳定方向。这个例子区分了静态唯一性与动态稳定性，不声称已证明 Hopf 分岔或周期吸引子。

## 五、对称共享池、负谱分支与临界边界

对称收缩是正规结论的实谱特例。定理 5、6 表明：半正定矩阵下，唯一 LES 的准确条件是 $k\|P_{\ker R}u\|_2^2 \lt  1$；若要求对所有输入和正参数成立，就必须正定。负特征值可配合足够大基线产生唯一不稳定平衡，此机制还能保持到足够小的严格正输入。

再要求 $R\mathbf1=\mathbf1$、$u=u_0\mathbf1$，记 $s_0=\sqrt{c_0+wu_0^2}$。同步平衡始终存在。定理 7 完整列出其余分支：每个负特征值 $\lambda$ 对应 $s_\lambda=1-1/\lambda$，且仅当 $s_\lambda \gt s_0$ 时出现

$$
a=s_\lambda^2\mathbf1,\qquad
 y=\frac{u_0}{s_\lambda}\mathbf1+v,\qquad
 v\in E_\lambda,\qquad
 \frac{\|v\|_2^2}{n}
 =\frac{s_\lambda^2-s_0^2}{w s_\lambda^2}.
$$

重数 $m_\lambda$ 给出 $m_\lambda-1$ 维平衡球面，简单特征值对应两点。若 $q_\lambda$ 统计比 $\lambda$ 更小的特征值重数，则球面上每点恰有 $q_\lambda+1$ 个不稳定特征值、$m_\lambda-1$ 个切向零特征值及 $2n-q_\lambda-m_\lambda$ 个稳定特征值。重谱球面上的点不能称为双曲平衡。

在这个明确受限的常数输入族中，定理 8 给出“存在渐近稳定平衡”的准确条件：$s_0 \lt  s_*$，其中有负谱时 $s_*=1-1/\lambda_{\min}(R)$，无负谱时 $s_*=+\infty$。稳定点只能是同步点。临界等号 $s_0=s_* \lt  \infty$ 处也不稳定，证明不能只依赖线性化的零特征值。

正文构造二阶修正坐标，使临界幅度满足 $\dot r=\kappa r^3+\theta z_2r$，其中 $\kappa,\theta \gt 0$。小锥形区域 $\sqrt{z^\top Pz}\leq r^3$ 的侧边界向内，而内部 $\dot r\geq\kappa r^3/2$。首次退出论证由任意小初始扰动得到固定幅度逃逸，严格证明 Lyapunov 不稳定性。它包括零输入和最小特征值有重数的情形，不需要中心流形定理。

## 六、负单位循环与一般池化

定理 10 处理 $R=-I$、$u_i,c_i \gt 0$、$W\geq0$、$W_{ii} \gt 0$，允许异质时间常数。定义

$$
H(c,d)=\frac2{\sqrt d}\left[1-(c/4)^{1/3}\right]_+^{3/2}.
$$

若每个 $u_i \gt H(c_i,W_{ii})$，则至少存在一个平衡，且每个平衡都满足 $y_i \lt  0$、$a_i \gt 4$ 并不稳定。证明先排除正响应，再将 Jacobian 变为 Metzler 矩阵得到正谱下界。存在性由紧长方体上的边界符号与 Brouwer 定理保证；事实上负响应平衡的存在本身不需要上述输入阈值。

对一般耦合池，这只是充分阈值。标量情形更精确：$0 \lt  c \lt  4$、$0 \lt  u \lt  H(c,w)$ 时有两个正平衡与一个负平衡，其中较小正根 LES，其余为鞍点；$u \gt H(c,w)$ 或 $c\geq4$、$u \gt 0$ 时仅剩负鞍点。这里未对标量折叠等号作稳定性结论，不能与上一节已证明的同步临界等号混淆。

## 七、既有理论、材料版本与结论边界

恒等循环、单对神经元的正标量循环，以及异质时间常数的若干稳定结果已见原论文；其 Appendix F 的另一种整流模型须另行区分。[1] Morone 等已使用共享标量池，研究不稳定性、临界慢化及非对称谱调制。[2] 其 2026 PNAS DOI 对应的公开接受作者稿和完整 **23 页官方补充材料**已从 Europe PMC 核对；尚未取得出版商排版的 Version of Record。2025 预印本是更早版本，不能替代该接受稿。

McClain 等已有共享增益的模态分解与分块谱方法；其增益形式和确定性输入设定与本模型不同。[3] Pal 等研究层级整流回路与区域间通信。[6] 因此共享池、模态分析、正实方法、标准干扰理论，及“归一化可能失稳”均属于既有背景。

本文具体结论是满足原猜想约束的反例、任意池化下的完整普适唯一稳定架构分类、参数可计算谱裕量、正规共享池的尖锐复谱区域，以及核预算和负谱分支边界。精确有理多项式证书用于复算；数值图只作诊断。结论没有扩展为全局收敛、所有轨道发散、周期吸引子不存在或训练性能必然下降。一般非正规共享池的完整分类、一般模型中普适“至少一个稳定平衡”的分类，以及反例扰动邻域的显式半径，仍未解决。

### 主要参考来源

1. Rawat, Heeger & Martiniani. *Unconditional stability of a recurrent neural circuit implementing divisive normalization*. NeurIPS 2024. DOI：[10.52202/079017-0470](https://doi.org/10.52202/079017-0470)；[作者全文](https://arxiv.org/html/2409.18946v3)，Eq. (15)、Conjecture 5.3。
2. Morone et al. *Stabilization of recurrent neural networks through divisive normalization*. PNAS 123(30), e2601841123 (2026). DOI：[10.1073/pnas.2601841123](https://doi.org/10.1073/pnas.2601841123)；[Europe PMC 接受作者稿](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13416523/fullTextXML)、[官方补充材料](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13416523/supplementaryFiles)。早期预印本 DOI：[10.1101/2025.05.16.654567](https://doi.org/10.1101/2025.05.16.654567)。
3. McClain et al. *A minimal mechanism to generate long timescales without fine tuning*. 2026 作者预印本：[arXiv:2608.21586v1](https://arxiv.org/abs/2608.21586v1)。
4. Cavalcante, Liao & Stańczak. *Connections between spectral properties of asymptotic mappings and solutions to wireless network problems*. IEEE TSP 67(10), 2747–2760 (2019). DOI：[10.1109/TSP.2019.2908147](https://doi.org/10.1109/TSP.2019.2908147)；[作者全文](https://arxiv.org/html/1903.09793v3)，Proposition 4、Fact 1。
5. Piotrowski & Cavalcante. *The fixed point iteration of positive concave mappings converges geometrically if a fixed point exists: implications to wireless systems*. IEEE TSP 70, 4697–4710 (2022). DOI：[10.1109/TSP.2022.3207291](https://doi.org/10.1109/TSP.2022.3207291)，Proposition 3。
6. Pal et al. *Hierarchical neural circuit theory of normalization and inter-areal communication*. eLife 15, RP111297 (2026). DOI：[10.7554/eLife.111297](https://doi.org/10.7554/eLife.111297)。
