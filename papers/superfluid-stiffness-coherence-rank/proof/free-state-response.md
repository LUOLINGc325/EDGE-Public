# 自由无限线阵的交叉响应与局部阈值端点

纯交叉余弦模型在 \(c=k_BT/\sqrt{Jg}=\sqrt2\) 处具有可分辨的响应。当 \(K=J/(k_BT)\to\infty\)，同点交叉关联 \(R\sim(\log K)/(4\pi K)\)，基本易感度 \(\Xi=K^{2+o(1)}\)，最慢指数衰减长度 \(\xi_*=K^{3/2+o(1)}\)。在固定 \(c>\sqrt2\) 的热侧，\(KR\) 有一个随 \(c\) 变化的椭圆积分极限。固定 \(0\lt c\lt \sqrt2\) 时，自由无限模型在半径 \(\exp(\gamma K)\) 内的每一个位移上都保留正的交叉关联下界，适用于 \(0\lt \gamma\lt r(c)^2/8\)。指数尺度以上的宏观相干温度前因子仍未确定。

记 \(k=g/(k_BT),\ a=I_1(K)/I_0(K),\ b=I_1(k)/I_0(k),\ \epsilon=1-a,\ B=2a/\epsilon,\ A=1+B,\ \lambda=bB,\ u=1-\lambda,\ d_0=bA\)。\(G_{ab}(z),R,\Xi,m_*,\xi_*,r(c)\) 与自由无限体积极限采用上篇式 (M1)–(M5) 的定义。常数 \(C,c_0>0\) 均为绝对常数，出现时可取不同值。逐壳定理及定义。[原始谱估计与磁流夹逼](hot-side-response.md)。局部关联的变分下界。

## 1. 将方向红外不等式传给自由无限态

只在水平 \(H\) 强键上移动一个实场 \(h\)。上篇高斯控制证明仅需水平方向偶长周期、垂直方向保持任意固定宽度的自由边界。给定宽 \(w\)，一列状态为 \(\omega\in(S^1)^{2w}\)，保留的列内 Gibbs 权为 \(W(\omega)>0\)。列间传递核为
\[
 T(\omega,\eta)=\sqrt{W(\omega)W(\eta)}
                  \exp\!\left[K\sum_{j=1}^w \sigma^H_j(\omega)\cdot\sigma^H_j(\eta)\right].
\]
它是紧空间上的连续、严格正、对称核，故紧算子的 Perron–Jentzsch 定理给出单一严格最大模本征值和正本征函数。自由端向量 \(\sqrt W\) 与该本征函数内积为正。通过自由端的矩阵元和周期端的 \(\operatorname{Tr}T^n\) 取长方向极限，每个固定区间的局部矩均取同一值。具体地，将有限个局部插入的区间固定，将两侧长传递幂除以首本征值的相应幂，二者均收敛到同一秩一投影。周期迹的收敛也来自 \(T^2\) 为迹类。故在固定宽条带中，平方导数不等式可从周期长度 \(n\to\infty\) 传到自由长端的极限。令条带宽度增加，自由矩形以两个顺序取极限的每个基本关联由 Ginibre 单调性等于自由无限体积关联。对任意有限支撑 \(h\)，二阶不等式的左边只有有限个基本关联的线性组合。竖直 \(V\) 轨道通过互换坐标取得同样结论。

用 \(\eta(dq)=d^2q/(2\pi)^2\)，令 \(\mu_{ab}\) 为 \(G_{ab}\) 的平移不变正定矩阵 Fourier 测度，两条对角测度的总质量均为一。对每个三角多项式 \(\widehat h\)，条带极限给出
\[
 \int \ell(q_1)^2|\widehat h(q)|^2\,d\mu_{HH}
 \le (2/K)\int \ell(q_1)|\widehat h(q)|^2\,d\eta,\qquad
 \ell(v)=4\sin^2(v/2).
\]
实虚部分别测试后相加即可处理复多项式。用三角多项式一致逼近非负连续函数的平方根，得到 \(d\mu_{HH}\le2\,d\eta/[K\ell(q_1)]\) 于 \(q_1\ne0\)，\(V\) 轨道在 \(q_2\ne0\) 类同。这一步允许未知的轴上谱质量。对任意锥和可测 \(f\)，半正定矩阵测度给出 \(|\int f\,d\mu_{HV}|^2\le(\int|f|^2d\mu_{HH})(\int d\mu_{VV})\)，可交换 \(H,V\)。

若 \(\Xi\lt \infty\)，则 \(|d\mu_{HV}/d\eta|\le\Xi\)。直接对自由无限态使用上篇 (M9) 的低频方块与两方向锥积分，有
\[
 \Xi\ge xR\,\exp[K(1-x)^2R^2]\quad(0\lt x\lt 1),\qquad
 \liminf_{g/J\downarrow0}K^{-1}\log(1+\Xi)\ge r(c)^2\quad(c\lt \sqrt2).
 \tag{F1}
\]
\(\Xi=\infty\) 时亦成立。对任意 \(z\ne0\) 令 \(D=\|z\|_\infty\)。在水平锥 \(|q_2|\le |q_1|=p\) 内，\(|1-e^{iq\cdot z}|^2\le\min(4,4D^2p^2)\)。原点谱原子被这个测试因子消去。沿用 (M9) 的面积计算，水平锥的加权对角质量至多
\[
 \frac{1}{2K}\int_0^\pi \min(4,4D^2p^2)\frac{dp}{p}
     =\frac{2}{K}\,[\log(\pi D)+1/2] .
\]
竖直锥给出同一个界。两锥的交叉积分各用上段的柯西–施瓦茨不等式，得到
\[
 |G_{HV}(z)-R|\le \sqrt{8[\log(\pi D)+1/2]/K}.
 \tag{F2}
\]
所以任意 \(\gamma>0\) 满足 \(\sqrt{8\gamma}\lt r(c)\) 时，
\(\liminf\inf_{\|z\|_\infty\le e^{\gamma K}}G_{HV}(z)\ge r(c)-\sqrt{8\gamma}>0\)。
这些估计适用于真正自由无限体积的每个位移。固定参数时 (F2) 的有效下界仍只延伸至有限距离。

## 2. 非回溯路径与相交概率

以下取 \(a\ge1/2,\lambda\lt 1\)。给定起点，从其出发且换轨 \(m\) 次的非回溯路径总权为 \(w_0=A,\ w_m=A d_0\lambda^{m-1}\)（\(m\ge1\)）。各直段的带符号位移相互独立。内段 \(X\) 与可空端段 \(Y\) 的概率分别为
\[
 p(j)=\epsilon a^{|j|-1}/2\ (j\ne0),\qquad
 p_0(j)=a^{|j|}/A\ (j\in\mathbb Z).
\]
两者均有 \(\mathbb E|X|,\mathbb E|Y|\le1/\epsilon\)。上篇 (R7) 在同一有限图的无源整数净流分布下，把真实 \(G\) 夹在两项之间。上界是全部简单源路权，下界是每条简单源路权乘以所有接触该路顶点的边均无净流的概率。下文对有限自由盒应用它，再以非负路径权和可和的 \(w_m\) 取自由耗尽极限。相关的闭圈上界也同时适用于每个有限自由盒。[归一化与单射证明，式 (R7)](hot-side-response.md)。

记 \(v=1-\cos t\)。特征函数为
\[
 \phi(t)=\frac{\epsilon(\epsilon-v)}{\epsilon^2+2av},\qquad
 \psi(t)=\frac{\epsilon^2}{\epsilon^2+2av}
 \tag{F3}
\]
分别对应 \(p,p_0\)。在 \(\phi\ge0\) 处有 \(\phi\le[1+2t^2/(\pi^2\epsilon^2)]^{-1}\)，在 \(\phi\lt 0\) 处 \(|\phi|\le\epsilon/(2a)\le\epsilon\)。由 Fourier 反演及 \(\int_{\mathbb R}(1+s^2)^{-h}ds\le\pi/\sqrt h\)，得
\[
 \|p^{*h}\|_\infty\le3\epsilon/\sqrt h\qquad(h\ge1).
 \tag{F4}
\]
该积分界由 \(h=1\) 的值和逐次比 \((2h-1)/(2h)\) 得出。\(h\) 个步中至多一个改用 \(p_0\) 时，(F4) 的常数可取 5，\(h=1\) 直接由 \(\|p_0\|_\infty\le\epsilon\) 验证。

相隔 \(2j\) 次换轨的两平行直段要共享微观顶点，垂直方向的 \(j\) 个内段须总和为零。\(j=1\) 时不可能。\(j\ge2\) 时，平行方向中间的 \(j-1\) 个内段总和还须落入两端点段长度所定的整数区间，区间有至多 \(1+|X_i|+|X_{i+2j}|\) 个整数。两个方向独立。依 (F4) 和平均段长，每对相交概率至多 \(32\epsilon/j\)。每种间隔至多 \(m+1\) 对，故非简单路径的占比至多
\[
 32\epsilon(m+1)\log(e+m).
 \tag{F5}
\]

固定长 \(h\) 的水平段。触及它的一条有向简单背景圈须有 \(2j\ge4\) 条非空直段。以碰到所给水平段的那条水平直段为首段，给定首段位移 \(X_1\)，至多 \(h+1+|X_1|\) 个起始横坐标可用。在每方向闭合的余下 \(j-1\) 个水平段和 \(j\) 个竖直段独立，(F4) 将闭合概率控制为 \(9\epsilon^2/\sqrt{j(j-1)}\le13\epsilon^2/j\)。因此圈接触概率至多为
\[
 13\epsilon^2(h+1+1/\epsilon)\log(e/u),
 \tag{F6}
\]
因为 \(\sum_{j\ge2}\lambda^{2j}/j\le \log(1/(1-\lambda^2))\le\log(e/u)\)。该估计使用有向简单圈减去一单位流的上界，可放宽为所有满足闭合条件的段，允许过计。竖直情形对称。对随机路径的 \(m+1\) 段取平均，背景接触概率的上界是 \(33\epsilon(m+1)\log(e/u)\)。

由 (F5)–(F6)，非回溯谱 \(\mathcal B(q)\) 与真实基本谱 \(S(q)\) 的整个布里渊区误差满足
\[
 \sup_q\|S(q)-\mathcal B(q)\|_\infty/A
     \le 600\epsilon\,\log(e/u)/u^2 .
 \tag{F7}
\]
此处以最大绝对行和为范数。将两项损失乘 \(w_m/A\) 求和，使用 \(d_0\lt 2\)、\(\sum_{m\ge1}(m+1)\lambda^{m-1}=(1+u)/u^2\)。若依这些非负项归一为概率，平均 \(m\le2/u\)，所以平均 \(\log(e+m)\le\log(e+2/u)\le2\log(e/u)\)。这给出所列常数。注意源端点逐项差非负，故同一个界控制所有波矢。原有限盒出界尾保持 \(16A u^{-1}\exp(-D\epsilon\sqrt u/8)\)。结合显式非回溯核及其连续极限误差 (R11)，其长波谱极限 (R6) 现可延伸到 \(\epsilon\log(e/u)/u\to0,\ u\to0\) 的整个范围。[式 (R2)、(R4)、(R6)、(R11)](hot-side-response.md)。

## 3. 条件返回路径与交点关联的精确端点

奇数 \(m=2h+1\) 对应从 \(H_0\) 到 \(V\) 的路径。其终点为 \(V_0\) 恰要求两方向的独立位移和同时归零。每方向含 \(h\) 个 \(p\) 步和一个 \(p_0\) 步，写 \(P_h=(p^{*h}*p_0)(0)\)，其中 \(P_0=1/A\)。全部返回路径的非回溯上界为
\[
 R_{\rm nb}=A d_0\sum_{h\ge0}\lambda^{2h}P_h^2 .
 \tag{F8}
\]
首项为直接交点键的贡献 \(b\)。对充分小的 \(\epsilon\)，存在绝对常数 \(0\lt c_0\lt C\) 使所有 \(h\ge1\) 满足
\[
 c_0\epsilon/\sqrt{h+1}\le P_h\le C\epsilon/\sqrt{h+1}.
 \tag{F9}
\]
上界来自 (F4)。下界先在 \(|t|\le\epsilon/(2\sqrt{h+1})\) 对 \(\phi^h\psi\) 积分。因两种步的二阶矩均至多 \(2/\epsilon^2\)，此被积函数至少为 \((1-1/[4(h+1)])^{h+1}\ge3/4\)。\(h\) 为偶数时余处皆非负。奇数 \(h\ge3\) 的余处负贡献绝对值至多 \(\epsilon^h\)，由充分小的 \(\epsilon\) 一致吸收。\(h=1\) 时直接计算 \(P_1=(\epsilon/A)\sum_{j\ge1}a^{2j-1}=a/[A(1+a)]\)。

在 \(\epsilon\to0,\ h\to\infty\) 的任意联合序列上，
\[
 P_h\sim\frac{\epsilon}{2\sqrt{\pi h}} .
 \tag{F10}
\]
令 \(t=\epsilon s/\sqrt h\)，则由 (F3) 有 \(\phi(t)^h\psi(t)\to e^{-s^2}\)。正部在缩放后可由 \([1+2s^2/(\pi^2 h)]^{-h}\le[1+s^2/\pi^2]^{-2}\) 支配（\(h\ge2\)）。\(\phi\lt 0\) 部分按绝对值积分缩放后至多 \(2\pi\sqrt h\,\epsilon^{h-1}\to0\)。以 \(dt/(2\pi)\) 积分即得 (F10)。

为反向控制 (F8)，将每个方向的步条件化于返回零。两个方向的条件分布仍独立。记 \(N=h+1\)。对两个同轨段，设它们相距 \(2j\) 次换轨，\(1\le j\le h\)，并令 \(l=\min(j,N-j)\)。垂直方向上，使两段在同一条线的条件概率正是间隔内 \(j\) 个步与其互补 \(N-j\) 个步都归零的概率除以 \(P_h\)。后者各块最多含一个可空端步。因此 (F4)、(F9) 给出条件概率 \(\le C\epsilon/\sqrt l\)。

在平行方向固定两段长度和符号。其内侧有 \(j-1\) 个步，外侧有 \(N-j-1\) 个步。段要相交，内侧和仅可取一个至多 \(1+|X_i|+|X_{i+2j}|\) 点的区间。一旦指定内侧和，整条桥闭合就唯一确定外侧和。当 \(l\ge2\) 时两组均非空，用两组最大原子之积控制每个允许值，然后对尚未条件化的两端步积分，再除以 \(P_h\)。所得平行方向的条件概率不超过
\[
 C(1+2/\epsilon)\frac{\epsilon^2}{\sqrt{(j-1)(N-j-1)}}\,
                 \frac{\sqrt N}{\epsilon}
 \ \le C/\sqrt l .
\]
\(l=1\) 时使用概率至多一。两方向相乘再对每种 \(j\) 的至多 \(m+1\) 对求和，给出在返回条件下的自交概率至多 \(C\epsilon(m+1)\log(e+m)\)。同一返回条件下每段平均长仍至多 \(C/\epsilon\)。确实，分出一个步后余下 \(N-1\) 步的最大原子除以 \(P_h\) 至多是常数。然后应用 (F6) 可知，背景闭圈接触的条件平均至多 \(C\epsilon(m+1)\log(e/u)\)。这些概率界只用于控制 (R7) 的损失，无须对带源 Gibbs 系综假设独立性。\(h=0\) 只含一条直接交点键，背景接触由 (F6) 对两个零长段控制。故
\[
 0\le R_{\rm nb}-R
 \le A d_0\sum_{h\ge0}\lambda^{2h}P_h^2
 \min\{1,C\epsilon(h+1)[\log(e+h)+\log(e/u)]\}.
 \tag{F11}
\]

取 \(c>\sqrt2\) 固定。于是 \(\lambda,d_0\to\lambda_0=2/c^2\lt 1,\ \epsilon A\to2\)。对固定 \(h\)，令 \(t=\epsilon s\) 代入 (F3)，得到 \(\phi(\epsilon s),\psi(\epsilon s)\to(1+s^2)^{-1}\)。因 \(|\phi|\le1\)，缩放后的 \(\psi\) 由 \(C/(1+s^2)\) 支配，可逐 \(h\) 得
\[
 P_h/\epsilon\to (2\pi)^{-1}\int_{\mathbb R}(1+s^2)^{-h-1}ds
     =\tfrac12\binom{2h}{h}/4^h .
\]
(F9)、(F11) 和几何权给出支配收敛。因此若
\(\mathsf K(v)=\int_0^{\pi/2}(1-v^2\sin^2\vartheta)^{-1/2}d\vartheta\) 是第一类完全椭圆积分，则
\[
 \lim_{g/J\downarrow0} K R =
        \frac{\lambda_0}{2\pi}\mathsf K(\lambda_0)\qquad(c>\sqrt2).
 \tag{F12}
\]
最后的级数恒等式来自上述椭圆积分被积函数的二项式展开和对 \(\sin^{2h}\vartheta\) 的逐项积分。

在端点 \(c=\sqrt2\) 有 \(k=1/(2K)\)。
\[
 a=1-\frac{1}{2K}-\frac{1}{8K^2}+O(K^{-3}),\qquad
 b=\frac1{4K}+O(K^{-3}),\qquad
 u=\frac{3}{4K}+O(K^{-2})\sim3\epsilon/2.
 \tag{F13}
\]
这些式子由 \(I_1/I_0\) 的大、小参数展开直接得到。保留 \(1\le h\le M=\lfloor1/[\epsilon\log^2(1/\epsilon)]\rfloor\) 时，(F11) 中每项相对损失一致趋零，且 \(\lambda^{2h}=1+o(1)\) 一致成立。由 \(\sum_{h\le M}1/h=\log(1/\epsilon)+O(\log\log(1/\epsilon))\)、\(\sum_{h\ge1}\lambda^{2h}/h=\log(1/\epsilon)+O(1)\)，两种总和的主项相同。(F10) 的联合极限使这些加权谐级数可以逐项替换返回核的主系数，任意固定项合计只有 \(O(\epsilon)\)。由 \(\epsilon A\to2,d_0\to1\) 得
\[
 R\sim \frac{\epsilon}{2\pi}\log(1/\epsilon)
       \sim\frac{\log K}{4\pi K}\qquad(c=\sqrt2).
 \tag{F14}
\]
特别地，局部 \(R\) 的正下极限成立恰对应整个 \(0\lt c\lt \sqrt2\) 区间，等号处 \(R\to0\)。

## 4. 端点易感度与最慢衰减长度的幂

仍在 (F13)。用 (F5)、(F6) 选择充分大的绝对常数 \(D_0\)，令 \(M_0=\lfloor1/[D_0\epsilon\log(1/\epsilon)]\rfloor\)。对每一 \(m\le M_0\)，从所有终点的第 \(m\) 项归一化路径权中去掉自交及背景接触，损失至多 \(1/4\)。各项有 \(\lambda^{m-1}\ge1-o(1)\)。对 \(M_0/2\le m\le M_0\) 的偶数，从 \(H\) 出发、至 \(H\) 终止的路径至少有 \(m/2-1\) 个独立非空水平步，故其总水平位移的最大原子至多 \(C\epsilon/\sqrt{M_0}\)。因此可选择绝对常数 \(c_1>0\)，使水平位移小于 \(L=\lfloor c_1\sqrt{M_0}/\epsilon\rfloor\) 的归一化权至多为 \(1/4\)。由 (R7) 对大位移的源路求和，得到
\[
 \sum_{\|z\|_\infty\ge L}G_{HH}(z)
       \ge c_0 A M_0,\qquad
 \frac{c_0 K^2}{\log K}\ \le\ \Xi\ \le\ C K^2 .
 \tag{F15}
\]
上界是全部非回溯权 \(A[1+d_0/u]\)。

基本关联超乘性给出 \(G_{HH}(z)\le\exp(-m_*\|z\|_\infty)\)（上篇第 5 节）。若 \(m_*\ge4\log K/L\)，则 (F15) 左边至多 \(8\sum_{j\ge L}j \exp[-4j\log K/L]=O(L^2K^{-4})\)，这与 \(c_0 A M_0\) 矛盾。因 \(L\asymp K^{3/2}/\sqrt{\log K}\)，得到长度的显式下界。对上界，原 (R4) 的指数矩证明对全部非回溯路径给出
\(\sum_{\|z\|_\infty\ge D,b}G_{Hb}(z)\le16A u^{-1}e^{-D\epsilon\sqrt u/8}\)：终点越界必有一条方向上的段端点越界，故同一 Doob 估计直接适用。由此 \(m_*\ge\epsilon\sqrt u/8\)。合并如下，
\[
 \frac{c_0 K^{3/2}}{(\log K)^{3/2}}\le \xi_*\le C K^{3/2}
 \qquad(c=\sqrt2).
 \tag{F16}
\]
所以 \(\log\Xi/\log K\to2,\ \log\xi_*/\log K\to3/2\)。这些估计尚未确定两者的乘法对数修正。每个足够大的固定 \(K\) 对应 \(u>0\)，端点参数的真实基本关联严格指数衰减。对固定 \(0\lt c\lt \sqrt2\)，目前的点态、逐壳和易感度下界仍允许每个 \(g>0\) 的关联长度有限。\(\square\)
