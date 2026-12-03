# 交叉线阵热侧的静态响应矩阵与有限样品误差

在沿线刚度很大、交点耦合很弱的极限下，真实余弦模型的两轨道相位易感性趋于一个显式矩阵。它给出共相和反相探针的不同响应，也给出共相谱峰随温度变窄时的实际空间尺度。证明同时控制磁流闭圈、自避限制以及有限样品中从中心跑出边界的路径。Harbaugh 和 Stroud 已对交叉线阵采用精确处理单线、均场处理交点的理论。这里从无限体积 Gibbs 两点函数推导热侧标度极限，并给出有限参数误差。临界温度的弱耦合极限前因子仍是独立问题。[先前的交叉线阵均场理论](https://doi.org/10.1103/PhysRevB.58.9421) · [本项目的模型与相干温标双边界](crossed-array-methods.md)

## 1. 响应量与结论

在每个 $x\in\mathbb Z^2$ 放置两个圆周自旋 $\sigma_x^a=e^{i\theta_x^a}$，$a\in\{H,V\}$。$H$ 只沿水平方向、$V$ 只沿竖直方向以强度 $J$ 相互作用，同格两轨道的耦合为 $g$。每条边的能量都取负的耦合强度乘相位差余弦。取 $J,g>0$，$\beta=1/(k_{\rm B}T)$，$K=\beta J$，$k=\beta g$。自由边界两点函数的热力学极限是
$G_{ab}(x)=\langle\cos(\theta^a_0-\theta^b_x)\rangle$。定义一阶静态结构因子

$$
S_{ab}(q)=\sum_{x\in\mathbb Z^2} e^{i q\cdot x} G_{ab}(x).
$$

对 $\Re\sigma^b_x$ 施加微弱外场，观察 $\Re\sigma^a_0$。由转动不变性和线性响应，静态易感性为 $\chi_{ab}(q)=\beta S_{ab}(q)/2$。同样的归一化适用于有限自由盒，并可分别用余弦和正弦空间外场取得傅里叶分量。

令 $\tau(v)=I_1(v)/I_0(v)$，并定义

$$
a=\tau(K),\quad b=\tau(k),\quad \epsilon=1-a,\quad
A=\frac{1+a}{1-a},\quad B=A-1,\quad
\lambda=bB,\quad u=1-\lambda,\quad d=b A=\lambda+b .
\tag{R1}
$$

以下各非渐近不等式假设 $\lambda\lt 1$。设 $q_\mu$ 为 $q$ 的第 $\mu$ 个分量，取

$$
A_\mu=\frac{1-a^2}{1-2a\cos q_\mu+a^2},\quad B_\mu=A_\mu-1,\quad
D(q)=1-b^2B_1B_2.
$$

记 $\mathcal B(q)$ 为下列显式矩阵，

$$
\begin{aligned}
\mathcal B_{HH}&=A_1+b^2 A_1^2 B_2/D(q),\\
\mathcal B_{VV}&=A_2+b^2 A_2^2 B_1/D(q),\\
\mathcal B_{HV}&=\mathcal B_{VH}=bA_1A_2/D(q).
\end{aligned}
\tag{R2}
$$

**定理 1。** 每个 $G_{ab}$ 都绝对可和。用矩阵最大绝对行和范数，所有波矢一致地满足

$$
\sup_q\,\frac{\|S(q)-\mathcal B(q)\|_\infty}{A}
\le {\cal E}
=\epsilon\left[\frac{d}{2u^3}
 +\frac{3\lambda^4}{4(1-\lambda^2)}
 \left(1+\frac{d(2-\lambda)}{u^2}\right)\right]
\le\frac{5\epsilon}{u^3}.
\tag{R3}
$$

对包含根点周围半径 $R$ 的完整 $\ell^\infty$ 方盒的有限自由样品，以同一根点定义 $S^\Lambda$，在样品外把 $G^\Lambda$ 补零。则

$$
\sup_q\,\frac{\|S^\Lambda(q)-\mathcal B(q)\|_\infty}{A}
\le {\cal E}+\frac{16}{u}\exp(-R\epsilon\sqrt u/8).
\tag{R4}
$$

**定理 2。** 当 $g/J\downarrow0$ 且 $\beta\sqrt{Jg}\to\alpha\in(0,1/\sqrt2)$ 时，令 $\lambda_0=2\alpha^2$。对每个固定 $p\in\mathbb R^2$，

$$
\frac{S(\epsilon p)}{A}\longrightarrow
\begin{pmatrix}1+p_1^2&-\lambda_0\\-\lambda_0&1+p_2^2\end{pmatrix}^{-1}.
\tag{R5}
$$

沿 $\epsilon\downarrow0$、$u\downarrow0$ 且 $\epsilon/u^2\to0$ 的序列，进一步有

$$
\frac{u}{A}S(\epsilon\sqrt u\,z)
\longrightarrow
\frac{1}{2+z_1^2+z_2^2}
\begin{pmatrix}1&1\\1&1\end{pmatrix},
\tag{R6}
$$

收敛在有界 $z$ 集上一致。若样品满足 $R\epsilon\sqrt u\to\infty$，则（R6）也对有限样品的中心响应成立。因此从同相探针的零波数峰到半峰的标度半径为 $|q|=\epsilon\sqrt{2u}$，精确含义是（R6）的归一化谱线形状。它描述一阶相位响应的长波极化与空间展宽。证明控制的是 $\epsilon/u^2\to0$ 的热侧范围。$\lambda=1$ 处真实模型的状态仍需另行判定。

## 2. 归一到同一无源系综的上下夹逼

对任一有限自由子图选参考定向，记净整数流为 $j_e$。无源权为 $\prod_e I_{j_e}(K_e)$，$K_e\in\{K,k\}$，配分函数为 $Z_0$。对于不同端点 $s,t$，$G(s,t)=Z_{\delta_s-\delta_t}/Z_0$。记 $t_e=I_1(K_e)/I_0(K_e)$，$w(p)=\prod_{e\in p}t_e$，空路径权为一。

从带源配置中抽去一个沿正净流的简单有向源汇路径。给定这条路径和剩下的无源净流，可复原带源配置。由 Bessel 序列的对数凹性，带源配置权与余流权之比至多为 $w(p)$，故 $G(s,t)\le \sum_{p\ {\rm simple}}w(p)$。[流展开与 Bessel 不等式](https://doi.org/10.1007/s00220-022-04550-3)

反向构造给出第二个不等式。对每条简单 $s,t$ 路径 $p$，令 $C_p$ 表示其所有顶点关联的每条边均有净流零。对 $C_p$ 中的无源配置沿 $p$ 加一单位流，权重恰乘 $w(p)$。新配置的非零净流支撑中，含 $s$ 的连通分支正好是 $p$，因此对不同路径及不同背景同时单射。只要求净流为零，同一条边上相互抵消的有向计数已在 $I_0$ 中求和。于是有限图上

$$
\sum_{p\ {\rm simple}}w(p)\Pr_0(C_p)
\ \le\ G(s,t)\ \le\
\sum_{p\ {\rm simple}} w(p).
\tag{R7}
$$

这里 $\Pr_0$ 就是在同一有限图上以 $Z_0$ 归一的无源概率。端点相同时取零步简单路径，用 $G(s,s)=1$ 即得同一夹逼。

## 3. 背景闭圈接触一段链的代价

有限自由图中的无源净流把每条非零边沿其符号定向并按通量重复。每个顶点入出次数相同，故每条非零边都位于某条有向简单圈上。若给定方向的简单圈 $\gamma$ 各边净流均沿圈至少一单位，则减去这一单位循环、再用 Bessel 比值，得到该事件的概率至多为 $w(\gamma)$。

固定水平轨道上一段长 $h$ 条强边的连续链段，允许 $h=0$。与这条链段共享微观顶点的圈必含一段位于该行的水平直行。以这段直行前的交点键为起点枚举有向圈，即使可能重复枚举仍给上界。圈的换轨数 $m$ 为偶数，且至少为四。两次换轨之间是非空直段。两个换轨的直段无法同时在水平、竖直方向闭合。无换轨直线在自由子图上不能成圈。

每个直段有带符号的整数位移 $X\ne0$。把所有长度和方向归一成独立分布
$\Pr(X=j)=a^{|j|}/B$，$j\in\mathbb Z\setminus\{0\}$。其最大原子质量为 $\epsilon/2$，$\mathbb E|X|=1/\epsilon$。每个换轨及随后的完整非空直段贡献总权 $bB=\lambda$。在指定接触行上，首段位移 $X_1$ 的起始横坐标有至多 $h+|X_1|+1$ 种，使该段和指定链段相交。闭合分别要求所有水平位移的和为零、所有竖直位移的和为零。保留 $X_1$，在其他位移中任选一个水平和一个竖直的位移，给定其余全部后，这两个独立位移各至多允许一个值。故全部接触圈的总权至多为

$$
\sum_{\substack{m\ge4\\m\ {\rm even}}}\lambda^m
\,\frac{\epsilon^2}{4}(h+1+1/\epsilon)
=\frac{\lambda^4}{1-\lambda^2}\,\frac{\epsilon^2}{4}
 (h+1+1/\epsilon).
\tag{R8}
$$

竖直链段同理。在相同平面坐标处直接交叉的 $H$、$V$ 仍是不同自旋，只有同轨共享顶点或经过交点键的圈会触及相应路径。有限自由盒内的圈可放到无限平面枚举，故（R8）与盒大小无关。

## 4. 非回溯路径的总误差

按换轨数 $m$ 枚举从一给定轨道出发的非回溯路径，允许任意终点。$m=0$ 时唯一的一段可以为空，其总权为 $w_0=A$。$m\ge1$ 时首尾直段允许为空，每一段总权 $A$，其余 $m-1$ 段必须非空，每一段总权 $B$。故

$$
w_m=b^m A^2 B^{m-1}=A\,d\,\lambda^{m-1}\qquad(m\ge1).
\tag{R9}
$$

给定 $m$ 后各段独立。允许为空的段的位移质量为 $a^{|j|}/A$，非空的段按第 3 节的分布。任一直段的平均长度均不超过 $1/\epsilon$。这些非回溯路径的终点权分别傅里叶变换，偶数换轨给同轨、奇数换轨给异轨。对 $m$ 的几何级数求和恰得（R2）。绝对收敛来自 $\lambda\lt 1$，因为 $|B_\mu|\le B$。以下将这个路径核在实空间记作 $\mathcal B_{ab}(x)$。

非回溯路径自交意味着同轨的两个不同直段至少一次位于同一行或同一列，因为单段本身单调。两段之间至少有一个严格内部的垂直于它们的直段。固定其余位移，该段的带符号位移为某个指定整数才会行或列重合。任何给定段对的概率至多 $\epsilon/2$。故给定 $m$ 的非简单路径权占比至多为 $\epsilon m(m+1)/4$。

若路径简单，具有 $m+1$ 段，其背景接触概率由（R8）对各段求和控制。对全部非回溯路径的段长按（R9）平均，所得上界为
$[3\epsilon(m+1)/4]\,\lambda^4/(1-\lambda^2)$，这里用到 $0\lt \epsilon\lt 1$。用无约束非回溯路径平均这个非负上界，足以控制简单路径部分。在有限盒中先对保留在盒内的路径应用（R7）。固定有限路径后扩大自由盒，所有这些路径最终均被纳入。再以（R9）的可和权控制其余路径。所得无限图上的逐端点差非负，并满足

$$
\frac1A\sum_{c,x}\bigl(\mathcal B_{ac}(x)-G_{ac}(x)\bigr)
\le \sum_{m\ge0}\frac{w_m}{A}
\left[\frac{\epsilon m(m+1)}4+
 \frac{3\epsilon(m+1)\lambda^4}{4(1-\lambda^2)}\right]={\cal E}.
\tag{R10}
$$

等号来自 $\sum_{m\ge1}m(m+1)\lambda^{m-1}=2/u^3$ 和
$\sum_{m\ge1}(m+1)\lambda^{m-1}=(2-\lambda)/u^2$。
用 $d\lt 2$、$1-\lambda^2\ge u$ 即有 $\mathcal E\le 5\epsilon/u^3$。逐项非负的实空间差给出其傅里叶变换的绝对行和界，因而（R3）对整个布里渊区成立。关于 $\lambda$ 的全部损失已写在（R3）中。

## 5. 有限样品的出界项

有限盒中（R7）仍适用，余下的误差是本来会离开样品的无限格路径总权。给定换轨数 $m$ 和初始轨道，按直段顺序记录横坐标，形成独立对称增量的部分和 $X_j$。每条直段在横坐标上单调或恒定，所以全路向右越界必须有某个段端点横坐标至少为 $R$。对非负次鞅 $e^{tX_j}$ 用 Doob 最大不等式，可用 $e^{-tR}\mathbb E e^{tX_{m+1}}$ 上界该概率。另三个出界方向相同。

取 $t=\epsilon\sqrt u/8$。写 $C(t)=\cosh(t)-1\le t^2$。带符号非空直段在自身方向的矩母函数，及允许为空的直段的矩母函数，分别为

$$
1+\frac{(1+a)C(t)}{\epsilon^2-2aC(t)},\qquad
1+\frac{2aC(t)}{\epsilon^2-2aC(t)}.
$$

两者至多是 $L_0=1+u/31$，因为 $t^2=\epsilon^2u/64$。因此对每个出界方向，将（R9）按 $m$ 求和后，归一于 $A$ 的总上界是

$$
e^{-tR}\!\left[L_0+\frac{d L_0^2}{1-\lambda L_0}\right]\le
\frac4u e^{-tR}.
$$

最后一步用 $L_0\le32/31$、$d\lt 2$ 和 $1-\lambda L_0\ge30u/31$。四个方向求和，加到（R10）即得（R4）。

## 6. 波矢标度与两种探针

写 $f_\mu=A_\mu/A$、$h_\mu=B_\mu/B$。当 $q=\epsilon p$ 时，

$$
 f_\mu=\left[1+a p_\mu^2
 \left(\frac{\sin(\epsilon p_\mu/2)}{\epsilon p_\mu/2}\right)^2\right]^{-1},
 \qquad h_\mu=f_\mu+(f_\mu-1)/B .
$$

分母为零处按连续延拓定义 sinc。设 $F_\mu=(1+p_\mu^2)^{-1}$。当 $a\ge1/2$、$|\epsilon p_\mu|\le\pi$，有 $|f_\mu-F_\mu|\le6\epsilon$ 和 $|h_\mu-F_\mu|\le7\epsilon$。确实，对 $|v|\le\pi/2$，$\operatorname{sinc}^2(v)\ge4/\pi^2$ 且 $1-\operatorname{sinc}^2(v)\le v^2/3$。将两倒数相减，分子至多为 $\epsilon p_\mu^2+\epsilon^2 p_\mu^4/12$，分母至少为 $(1+2p_\mu^2/\pi^2)(1+p_\mu^2)$。再用 $1/B=\epsilon/(2a)\le\epsilon$ 即得所述界。

将（R2）除以 $A$，其首个对角元是
$f_1+\lambda d f_1^2h_2/(1-\lambda^2 h_1h_2)$，非对角元是
$d f_1f_2/(1-\lambda^2 h_1h_2)$。把 $d$ 换成 $\lambda$，将 $f_\mu,h_\mu$ 都换成 $F_\mu$，所得矩阵恰是 $\mathcal L_\lambda(p)=[\operatorname{diag}(1+p_1^2,1+p_2^2)-\left(\begin{smallmatrix}0&\lambda\\\lambda&0\end{smallmatrix}\right)]^{-1}$。各分母至少为 $u$，分母改变量至多 $14\epsilon$。对角分式的分子改变量至多 $20\epsilon$，非对角分式至多 $13\epsilon$，涉及的极限形式分子均至多为一。由此在整个缩放后的第一布里渊区，

$$
\|\mathcal B(\epsilon p)/A-\mathcal L_\lambda(p)\|_\infty
\le 80\epsilon/u^2 .
\tag{R11}
$$

固定 $\alpha\in(0,1/\sqrt2)$ 时，大参数和小参数 Bessel 展开给 $\epsilon\sim1/(2K)$、$b\sim k/2$、$\lambda\to2\alpha^2\lt 1$。结合（R3）、（R11）即得（R5）。对趋近 $\lambda=1$ 的热侧，写 $p=\sqrt u\,z$。矩阵 $\mathcal L_\lambda(p)^{-1}$ 的行列式是 $u[2+z_1^2+z_2^2+u(z_1^2z_2^2-1)]$。乘上 $u$ 求逆，在有界 $z$ 集上以（R3）、（R11）控制误差，得到（R6）。有限盒的剩余误差直接由（R4）控制。

在 $q=0$ 分别给两层施加同相和反相的源，用单位本征向量 $(1,\pm1)/\sqrt2$ 测量得到 $\chi_\pm$。无限图的旋转换轨对称性使两者正好是易感性矩阵的两个本征值。（R2）的同相、反相本征值分别为 $A(1+b)/u$ 和 $A(1-b)/(1+\lambda)$。由（R3）、（R10），

$$
0\le 1-\frac{2u\chi_+}{\beta A(1+b)}
\le\frac{u\mathcal E}{1+b},\qquad
\left|\frac{2\chi_-}{\beta A}-\frac{1-b}{1+\lambda}\right|
\le\mathcal E.
\tag{R12}
$$

另一个可测的无量纲量是
$\mathcal R=(\chi_+-\chi_-)/(\chi_++\chi_-)=S_{HV}(0)/S_{HH}(0)$。
删去交点键的 Ginibre 下界给 $S_{HH}(0)\ge A$。又因
$\mathcal B_{HV}(0)/\mathcal B_{HH}(0)=(\lambda+b)/(1+\lambda b)\le1$，以（R10）上界分子、分母的两项损失之和，得到

$$
\left|\mathcal R-\frac{\lambda+b}{1+\lambda b}\right|\le\mathcal E.
\tag{R13}
$$

这些不等式只使用温度和两种微观耦合。实验可用测得的静态谱、相位样本或小外场响应对照（R2）与（R3）。热侧易感性增大、周期环面的螺旋模量衰减，是可同时发生的两种响应。[周期共扭的已证热侧结论](helicity-winding.md)

## 7. 多组线阵的矩阵定理

设每个元胞有固定的 $r\ge2$ 组自旋。第 $i$ 组自旋仅沿 $\pm v_i$ 有无量纲强键 $K_i>0$，其中非零整数向量 $v_i\in\mathbb Z^2$ 两两不平行。同一元胞内任意两组 $i,j$ 可通过无量纲铁磁余弦键 $k_{ij}=k_{ji}\ge0$ 耦合，$k_{ii}=0$。不同元胞的强键和同格键均由平移复制。此处所有动量都在物理胞坐标中定义。令

$$
\begin{gathered}
a_i=\tau(K_i),\quad \eta_i=1-a_i,\quad
\eta=\max_i\eta_i,\quad \eta_0=\min_i\eta_i,\quad
A_i=(1+a_i)/(1-a_i),\quad A_{\max}=\max_i A_i,\\
C_{ij}=\tau(k_{ij}),\qquad
D_{ii}(q)=\frac{1-a_i^2}{1-2a_i\cos(q\cdot v_i)+a_i^2},\qquad
M=D(0)C ,
\end{gathered}
$$

其中 $D(q)$ 为对角矩阵。若有正向量 $w$ 和 $0\le\Lambda\lt 1$ 使 $Mw\le\Lambda w$，记 $H_w=\max_i w_i/\min_i w_i$。这一条件等价于 $\rho(M)\lt 1$。当谱半径小于一，可取任意 $\Lambda\in(\rho(M),1)$ 并用 $(I-M/\Lambda)^{-1}\mathbf1$ 作为 $w$。

**定理 3。** 多轨道真实自旋结构因子有绝对可和的系数，并且

$$
\mathcal R(q)=[D(q)^{-1}-C]^{-1},\qquad
\sup_q\frac{\|S(q)-\mathcal R(q)\|_\infty}{A_{\max}}
\le H_w\,\eta\,
\frac{\Lambda+(1+2\eta/\eta_0)\Lambda^3}{(1-\Lambda)^3}.
\tag{R14}
$$

**证明。** 按依次访问的轨道 $i_0,\ldots,i_m$ 枚举，每相邻两者不同。在每一轨道允许一个可空直段，位移 $xv_i$ 取权 $a_i^{|x|}$，之后的换轨取权 $C_{ij}$。这一枚举包含所有简单路径，也允许相邻两次换轨之间的长度为零，因而甚至包含立即折返的走法。所有枚举的终点权傅里叶变换是 $\sum_{m\ge0}(D(q)C)^mD(q)=\mathcal R(q)$。从轨道 $i$ 出发，$m$ 次换轨的不归一总权是 $[(M^mD(0))\mathbf1]_i\le A_{\max}H_w\Lambda^m$。固定轨道序列后，各直段独立，最大带符号位移原子质量至多 $\eta$，平均长度至多 $1/\eta_0$。

若一条走法在微图上自交，则两段在同一轨道上共享顶点。两段之间可选择一段轨道方向不同的直段。将总位移投影到与该重复轨道垂直的方向，再固定其余位移，所选直段只允许一个带符号的整数。这也包含位移零引起的立即折返。故非简单损失比例至多为 $\eta m(m+1)/2$。

任一背景净流的接触仍由（R7）的简圈减流法控制。给定第 $i$ 轨道的 $h$ 边段，可能触及它的有向简圈在某次到访第 $i$ 轨道时有一个可空直段。若在该顶点处连续走两个交点键，就把该次到访记为零长段。指定此段为首段，按 $i=i_0,i_1,\ldots,i_{m-1},i_m=i$ 枚举。$m=0,1$ 不能成圈。$m=2$ 时两不同丝向线性独立，闭合只允许两段均为零并沿同一交点键往返，无法构成简单圈。对 $m\ge3$，剩余序列里的 $i_1,i_2$ 不同，其丝向线性独立。给定首段及其余所有位移后，二维闭合方程唯一决定这两个带符号的长度，概率至多 $\eta^2$。首段起点须在所选链的同一整数陪集上，可能位置至多 $h+1+|X_0|$。这也适用于非本原的 $v_i$。因此所有接触圈的权至多为

$$
\eta^2(h+1+1/\eta_0)\sum_{m\ge3}(M^m)_{ii}
\le \eta^2(h+1+1/\eta_0)\frac{\Lambda^3}{1-\Lambda}.
$$

最后一步用 $(M^mw)_i\ge(M^m)_{ii}w_i$。对一条有 $m+1$ 段的走法求和并按未约束段长平均，接触损失比例至多为
$\eta(1+2\eta/\eta_0)(m+1)\Lambda^3/(1-\Lambda)$。正负源与无源系综采用（R7）的同一归一化。再以 $A_{\max}H_w\Lambda^m$ 求和并取傅里叶变换，即得（R14）。$\square$

例如，若 $\eta\to0$，$\eta_i/\eta\to t_i>0$，且 $C_{ij}/\eta\to c_{ij}$，令 $D_*^{ii}(p)=2t_i/[t_i^2+(p\cdot v_i)^2]$。若 $\rho(D_*(0)c)\lt 1$，可在邻域内取统一的 $w,\Lambda$，由（R14）得到整个多轨道热侧极限
$\eta S(\eta p)\to[D_*(p)^{-1}-c]^{-1}$。各向异性的线内相关长度与分支间转移在这个表达式中可分别标定。

**推论。** 假设各组强键相同，故 $a_i=a$、$\eta_i=\eta$、$A_i=A$。若对称矩阵 $M=AC$ 趋于一个非负不可约矩阵 $M_*$，$\rho(M)=\Lambda\uparrow1$ 且 $\eta/(1-\Lambda)^2\to0$，用 $w_*$ 表示 $M_*$ 的正 Perron 本征向量，取 $\|w_*\|_2=1$。则 $u=1-\Lambda$ 时，

$$
\frac{u}{A}S(\eta\sqrt u\,z)\ \longrightarrow\
\frac{w_* w_*^{\mathsf T}}
 {\,1+z^{\mathsf T}\left(\sum_i w_{*,i}^2 v_i v_i^{\mathsf T}\right)z\,}.
\tag{R15}
$$

**证明。** 对充分接近极限的参数，$M$ 不可约，其正规化正本征向量趋于 $w_*$，故（R14）中的 $H_w$ 有界。把（R14）乘以 $u$，误差趋零。此时

$$
A\,\mathcal R(\eta\sqrt u\,z)^{-1}
=I-M+u\,\operatorname{diag}\!\left[
 a(v_i\cdot z)^2\operatorname{sinc}^2(\eta\sqrt u\,v_i\cdot z/2)\right].
$$

在 $M$ 的首本征向量方向上，$I-M$ 的本征值为 $u$。在其正交补上的本征值由不可约对称极限矩阵的首本征值简单性一致有正下界。新增对角项在有界 $z$ 集上是 $O(u)$，它的跨块 Schur 校正是 $O(u^2)$。在首方向求逆、乘以 $u$ 并取极限即得（R15）。$\square$

（R15）给出直接的多轨道观测。各轨道在静态谱峰中的相对响应振幅由 $w_*$ 给出，半峰椭圆的方向和长短轴由 $\sum_iw_{*,i}^2 v_i v_i^{\mathsf T}$ 给出。任意两个非平行丝向且权重为正时，这个矩阵正定。二轨正交等强时，通用枚举给出的谱半径是 $Ab$，比（R1）的 $Bb$ 大 $b=O(\eta)$。在（R6）的标度范围内两种距离之比趋一，由此恢复同一软模极限。
