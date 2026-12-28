# 第十一卷　首次失配的临界律

## 首次失配的二维临界律

本文承接 第十卷 第 10–15 节，所有极限先固定有限 $t$ 取样品极限，再令 $t\downarrow t_c$。临界比值可由两点或三点完全算出。超过临界值以后，真正起作用的是所有平衡接触的组合。只要接触点孤立且空间 Hessian 非退化，能量降幅含有对数分母。下文给出首系数、再下一项、分荷、局部形状及真零点的逐窗下界。角度退化或两个格方向在同一点接触时，另说明各结论的范围。

### 1　约定和结论路线

在 第十卷 (51) 的平直环面 $M$ 上取 $k_0$ 的正交坐标，$dx=dA_{k_0}$。写 $a_0=a(h_0)$，$a_0/a(H_L)=1+\varepsilon f+o_{C^j}(\varepsilon)$ 对每个固定 $j$ 成立，$f$ 光滑非常数。空间系数在 $a_0(x)$ 处取值。按其 (64)、(85)–(87) 用
$$
 q_x(F)=F:\mathbb A(x) F
   =b^{-1}\{\kappa(\operatorname{tr}F)^2+\zeta|\operatorname{dev} F|^2\},
 \qquad \sigma(x)=\sigma_{a_0(x)},\qquad b=\sqrt3/2.
$$
$\mathbb A$ 作用在对称矩阵上。$J$ 为正向直角转动，$\operatorname{curl}\nu=\partial_1\nu_2-\partial_2\nu_1$，
$\operatorname{inc}F=\partial_{22}F_{11}+\partial_{11}F_{22}-2\partial_{12}F_{12}$。
$E_*$ 是 $\operatorname{inc}E=0$ 下 $\int q_x(E-fI)$ 的极小者。定义
$$
 2\mathbb A(E_*-fI)=\operatorname{cof}\nabla^2\psi,\qquad
 w=J\nabla\psi,\qquad B_0=\int_M q_x(E_*-fI)\,dx .
$$
$\psi$ 可取均值零。这样若 $\operatorname{inc}F=\operatorname{curl}\nu$，交叉项为 $-\int w\cdot d\nu$。

设 $T=L\varepsilon$，$D_\varepsilon=\log(e/\varepsilon)$，$T/D_\varepsilon\to t\in(0,\infty)$，用 第十卷 定理 G、H，
$$
 \begin{split}
 \lim_L\mathcal E_L/T^2&=\min_E\mathscr F_t(E),\\
 \mathscr F_t(E)&=\int_M q_x(E-fI)\,dx+t^{-1}\mathscr L(E),\\
 \mathscr L(E)&=\min_{R,\nu}
 \left\{\int_M\sigma\,\phi_R(d\nu):
 \nu(M)=0,\ \operatorname{curl}\nu=\operatorname{inc} E\right\}.
 \end{split}                                                     \tag{Y1}
$$
这里 $\mathcal E_L$ 是扣除局部体能的最小能量，$\phi_R$ 的单位球为正六边形，其顶点是经 $R^\top$ 旋转的单位格向量。$R\in SO(2)$ 全环面相同。以下设
$$
 m=t_c^{-1},\qquad \delta=m-t^{-1}>0,\qquad
 \ell=\log(1/\delta),\qquad G_\delta=B_0-\min_E\mathscr F_t(E),
 \qquad B_\delta=\frac{\delta^2}{4G_\delta}.
$$
小 $\delta$ 时 $G_\delta>0$。

* Y2–Y5 给出无附加假设的临界判据及二次下降判据。Y6–Y8 确定核、系数和判据中的容量。
* Y9–Y12 给出空间非退化情形的 $B_\delta\sim A\ell$ 和极限分荷，允许最优角成连续族。一般位置只需一个双点或三点循环。
* Y13–Y19 在下述角条件下给出 $B_\delta=A(\ell+\log\ell)+B_*+o(1)$ 及半径 $r=\sqrt{\delta/\ell}$ 上的剖面。分别处理单方向和同址双方向。
* 第 9–12 节给出二维例，并把局部弹性场和每种符号的计数下界传到真实极小样品。计数使用 G 的证明中各代的整荷，因而能定位到每团荷。
* 第 13–15 节给出排除同址双方向的系数条件，以及在该条件外以另一尺度分裂的定理和构造。

### 2　六向分解和接触的最小支撑

写 $v_i=v_i(\theta)=(\cos(\theta+i\pi/3),\sin(\theta+i\pi/3))$，$0\le i<6$，$\theta$ 平移 $\pi/3$ 可重标。所有向量测度可按六向写作 $\nu=\sum_i v_i\alpha_i$，$\alpha_i\ge0$。逐点在包含向量的两个相邻方向间分解，恰有 $\phi_R(d\nu)=\sum d\alpha_i$，任意其它分解的右端只会增大。非零量按
$$
  \sum_i v_i\alpha_i(M)=0,\qquad
  \sum_i\int\sigma\,d\alpha_i=1                                  \tag{Y2}
$$
归一。平衡约束不随 $\theta$ 变。

**命题 1（循环）。** 记 $\mathcal R_\gamma$ 为平面转角 $\gamma$ 的矩阵。有
$$
 m=\max_{\substack{k=2,3\\x_0,\ldots,x_{k-1}\in M}}
 \frac{|\sum_{j=0}^{k-1}\mathcal R_{-2\pi j/k}w(x_j)|}
      {\sum_{j=0}^{k-1}\sigma(x_j)} .                              \tag{Y3}
$$
称一对相反标号或一组每隔一个标号的三标号连同各自位置为一个循环，每个出现的方向均取同样质量。记
$$
 d_i(\theta,x)=m\sigma(x)-v_i(\theta)\cdot w(x),\qquad
 D=\sum_i\int d_i(\theta,x)\,d\alpha_i(x).
$$
任一循环的 $d_i$ 之和非负，零和循环叫临界循环。$D=0$ 的归一荷恰由同角临界循环混合而成。给定最优 $\theta$，只把出现在某临界循环的标号、位置对称作有效接触。每一个有效接触都是任一可行平移 $c$ 在
$$
                 d_i(\theta,x)+v_i(\theta)\cdot c\ge0
                        \quad(\text{所有 } i,x)
$$
中的等号点。它在本标号下全局极小化 $d_i$。同址的两个不同有效标号必相邻，同址至多两个。

**证明。** 对平衡的六个总质量先对消相反标号上的较小质量，至多剩三个方向。若余量非空，原点必须在所剩三个方向三角形内，故三条圆弧都短于半圆，只能相隔 $120^\circ$，并且三质量相等。再用各标号的条件概率独立抽选位置，得到非负循环测度的混合。反之显然。这也适用于原子荷和不取六角范数等号的分解。

由 第十卷 (101) 及中心对称性，$m$ 是 (Y2) 下 $\int w\cdot d\nu$ 连同角度的上确界。确非最省分解在该配对为正时可先节省再放大，固定角的最优平移存在。对一个循环把首方向转到与 (Y3) 分子向量同向便得公式。于是 $D$ 是循环非负缺口的积分。最优平移附加的线性项在每个循环和中消失，故零和时各项逐个取等。改变一个位置得全局极小性。同址标号同在一个正六边形的支撑面上，因为 $m\sigma>0$。这证明全部结论。另，临界循环自身各位置必不同。二点重合配对为零，三点中两点重合时分子模等于两异点之差的模，分母严格大于相应二点分母。$\square$

定义扩展二次型
$$
 Q(\nu)=\min_{\operatorname{inc}F=\operatorname{curl}\nu}
           \int_M q_x(F)\,dx,\qquad F_\nu=\text{能量有限时的唯一极小场}.
$$
无 $L^2$ 对称解时 $Q=+\infty$。$Q$ 对荷弱星下半连续，由有界能量的弱极限即知。

**命题 2（归一最小化）。** 在 (Y2) 和所有角度下有
$$
 B_\delta=\min_{D<\delta,\ Q<\infty}\frac{Q(\nu)}{(1-D/\delta)^2},
 \qquad
 s_\delta=\mathscr L(E_t)=\frac{\delta-D}{2Q(\nu)}
     =\frac{\delta}{2B_\delta(1-D/\delta)},\qquad
 E_t=E_*+s_\delta F_\nu .                                        \tag{Y4}
$$
第二、三式对应任一最优选择。反过来，每个极小者 $E_t$ 和实现其 $\mathscr L$ 的荷均如此得到，原荷为 $s_\delta\nu$。所有最优分解自动取六角范数等号。

**证明。** 给定 (Y2) 和幅度 $s\ge0$，减去 $B_0$ 后的最小成本为 $s^2Q+s(D-\delta)$，这里先按分解质量计价。再取所有分解最小值恰给 (Y1)。取到负值时不能节省分解费用，且 $s>0$。由交叉项和 Cauchy 不等式，$m-D\le 2\sqrt{B_0 Q}$，故 $D<\delta< m/2$ 时 $Q$ 一致远离零。对 $s$ 取极小即得 (Y4)，存在性由 G、H 给出。$\square$

**推论（有限能接触）。** 不论空间、角度是否退化，
$$
 B_\delta\longrightarrow B_{\rm c}
     :=\min_{\theta,\text{ (Y2)},\,D=0} Q(\nu)\in(0,\infty].
                                                                     \tag{Y5}
$$
若有限，$G_\delta\sim\delta^2/(4B_{\rm c})$，$s_\delta\sim\delta/(2B_{\rm c})$，归一荷的每个子极限实现右侧。若无限，$G_\delta=o(\delta^2)$。总有 $G_\delta\ge c\delta^2/\ell$。

确 $D=0$ 的有限能试验给上界。对最优归一荷由紧性取子列，极限有 $D=0$。由 $B_\delta\ge Q$ 和下半连续得反界。有限时等号还给 $D/\delta\to0$。最后一项取一临界循环，在各点用半径 $\delta$ 光滑同形小团代替，统一重归一，$D=O(\delta^2)$，下面的核公式给 $Q=O(\ell)$。

### 3　平坦坐标中的变系数核

**引理 3。** 有
$$
 C(x)=\frac{4\kappa\zeta}{b(2\kappa+\zeta)}=4\pi\sigma(x),\qquad
 \mathcal L u=\operatorname{inc}(\mathbb A^{-1}\operatorname{cof}\nabla^2u).
                                                                     \tag{Y6}
$$
令 $u=\mathcal L^{-1}\operatorname{curl}\nu$，逆取零均值。光滑荷满足
$$
 F_\nu=\mathbb A^{-1}\operatorname{cof}\nabla^2u,\qquad
 K\nu=-J\nabla u,\qquad Q(\nu)=\langle \nu,K\nu\rangle.
$$
$K$ 的矩阵核在对角外满足 $K(x,y)=K(y,x)^\top$。在注入半径和 $1$ 之内取小的径向光滑截断 $0\le\chi\le1$，原点邻域为一。令 $z=x-y$，$\hat z=z/|z|$，有
$$
 K(x,y)=\chi(z)\sqrt{\sigma(x)\sigma(y)}
      \{\log(1/|z|)I+\hat z\otimes\hat z\}+W(x,y),                \tag{Y7}
$$
$W$ 在整个 $M^2$ 连续。$F_\nu$ 对测度荷亦可按分布解定义，单位点源 $e\delta_y$ 的场等于
$$
 \chi(x-y) P_{y,e}(x-y)+U_{y,e}(x),\quad
 P_{y,e}(z)=-C(y)\mathbb A(y)^{-1}\operatorname{cof}
     \nabla_z^2\big((Je)\cdot\nabla_z B(z)\big),\quad
 B(z)=\frac{|z|^2\log|z|}{8\pi}.                                \tag{Y8}
$$
$P$ 为 $-1$ 次齐次，$\|U_{y,e}\|_3\le C_1 |e|$。点源到场的映射关于 $(y,e)$ 在 $L^p$, $1\le p<2$，连续。有界测度弱星收敛便给场在这些空间的强收敛。分布解在 $L^2$ 中当且仅当 $Q<\infty$，此时给出上述极小场。

**证明。** 先核对自能系数。按 第十卷 (85)，令 $P_0=\kappa+\zeta/2$、$Q_0=\kappa-\zeta/2$，被积函数乘 $b$ 后为
$$
 P_0(v_r^2+h_\theta^2)+2Q_0v_rh_\theta+
                   \tfrac\zeta2(v_\theta+h_r)^2 .
$$
对 $\int h=d$ 取乘子 $c_0$，极小方程给
$$
 h_r=c_0\cdot e_r/\zeta-v_\theta,\quad
 h_\theta=(c_0\cdot e_\theta-2Q_0v_r)/(2P_0),\quad
 v=-Jc_0/(4\kappa),\qquad d=\pi(1/\zeta+1/(2\kappa))c_0 .
$$
积分值为 $c_0\cdot d/(2b)$，得 (Y6)。固定横向对角元为一最小化 $q_x$，另一个对角元取 $-Q_0/P_0$，切变为零，成本 $C(x)$。故 $\mathcal L$ 主符号为 $C(x)^{-1}|\xi|^4$。零均值 $H^2$ 上由强制性可逆，分部积分即有 $F_\nu,K,Q$ 公式，因为该场与所有相容场在 $\mathbb A$ 内积下正交。若存在 $L^2$ 可行场，右端在 $H^{-2}$ 中，故同理得到极小解。

对源 $e\delta_y$，用 $\Delta^2 B=\delta_0$，取
$u^0=-C(y)\chi(z)(Je)\cdot\nabla B(z)$。余源除远离极点的光滑项外等于正负号下的
$$
 \operatorname{inc}\{(\mathbb A(x)^{-1}-\mathbb A(y)^{-1})
                                  \operatorname{cof}\nabla^2u^0\}.
$$
括号内量一致有界，一阶导数 $O(1/|z|)$，对 $|e|\le1$ 成立。故连续依赖于 $(y,e)$，取值 $W^{1,3/2}\hookrightarrow H^{1/2}$，确可先平移奇点再用支配收敛。余源连续取值 $H^{-3/2}$，校正连续取值 $H^{5/2}$（均减均值）。这里可由 $H^{-2}\to H^2$ 可逆及 $H^{-1}\to H^3$ 估计插值，后一估计对方程作一次差商，以系数的一阶导数和解的 $H^2$ 范数控制交换项即得。故校正一阶导数联合连续，二阶导数一致有界于 $L^3$。这也把构造按源积分延至所有测度，分布解的唯一性可对光滑测试解伴随方程验证。

直接求 $-J\nabla u^0$，近零得 $\sigma(y)\{\log(1/|z|)I+\hat z\otimes\hat z-\tfrac32 I\}e$。替换成 (Y7) 中的几何平均只差一个连续核。对称性由极化给出。同样在场中冻结 $\mathbb A^{-1}$ 的差有界，得 (Y8)。奇项在 $L^p$ 下的平移连续性给点源断言，把连续的 $L^p$ 值核按 $y$ 用单位分解一致逼近，便得弱星到强收敛。$\square$

以下两个技术事实将反复使用。

1. 以非负光滑单位质量核在半径 $\eta$ 上磨光，记上标 $\eta$。有
$$
                 Q(\nu^\eta)\le(1+C_2\eta)Q(\nu).
$$
确可磨光 $F_\nu$ 作试验，用 $\mathbb A$ 光滑及 Jensen。下半连续给 $\eta\downarrow0$ 时收敛到原能量，允许无穷。双侧磨光后的 (Y7) 核一致有界于 $C_3(1+\log(1/\eta))$，对原来距离 $d$ 的一对源，奇对数的平均至多 $C_3+\log^+(1/d)$。这两式分 $d>4\eta$ 和 $d\le4\eta$ 直接缩放即得。故在 $Q=O(\ell)$ 的下界中可先取 $\eta=\delta^2$，再删去总质量 $O(\delta)$ 的任意部分，代价 $o(1)$。此步也适用于原荷含方向抵消的情形。
2. 对 $D=0$ 的归一荷，$Q<\infty$ 等价于每个 $\alpha_i$ 有限对数能，即 $\iint\log^+(1/d(x,y))\,d\alpha_i(x)d\alpha_i(y)<\infty$。此时 (Y7) 的普通积分给 $Q$。确由命题 1 的平移，非相邻且不同标号的支撑彼此有正距离。其余近对的对数系数严格为正，故磨光并用 Fatou 得必要性。两有限对数能测度的混合对数积分也有限。可把距离 $<2^{-j}$ 的配对数用同尺度方格和固定邻格估计，再对方格及 $j$ 作 Cauchy，所得各自平方和由自对数能加质量平方控制。于是支配收敛给充分性和积分公式。

因此 (Y5) 的有限性有纯接触判据。存在同角一个临界标号循环，使其每个标号的极小位置集都承载有限对数能概率测度，等价于 $B_{\rm c}<\infty$。确必要性取正权循环的各边缘，充分性则任选这些概率测度并共同归一。特别，孤立点不能承载这样的荷，含正长光滑弧的接触集可以。

### 4　孤立空间接触的首系数

从这里到第 8 节假定

> **(S)** 每个最优角处的所有有效接触均有正定空间 Hessian。

固定一个最优角 $\theta$，有效接触写成有限表 $(i,x_i)$，以下用下标 $i$ 指整项，故允许多个 $i$ 具有同一标号。写 $\sigma_i=\sigma(x_i)$，$H_i=\nabla_x^2 d_i(\theta,x_i)$。临界位置为本标号下闭的极小集，故 (S) 给有限性。由隐函数定理，每项在邻角 $\theta+h$ 有唯一的局部极小分支 $x_i(h)$，$x_i(0)=x_i$。令 $\mathcal C_\theta$ 为全部临界循环的有限表，每个循环含位置选择，记
$$
 \Gamma_C(h)=\sum_{i\in C} d_i(\theta+h,x_i(h)),\qquad
 k_C=\operatorname{ord}_0\Gamma_C\in\{2,4,\ldots,\infty\}.
                                                                     \tag{Y9}
$$
因 $\Gamma_C\ge0$、$\Gamma_C(0)=0$，非平坦时首项系数正。对非负权 $\beta_C$ 设
$$
 a_i=\sum_{C\ni i}\beta_C,\qquad \sum_i\sigma_i a_i=1,\qquad
 k=\min_{\beta_C>0}k_C.
$$
这里 $a_i$ 是归一质量，与背景格距函数 $a_0(x)$ 分开。若 $x_i=x_j$ 且 $i\ne j$，设
$$
 b_{ij}=\begin{cases}
   1/2,&\nabla\sigma(x_i)=0,\\
   1/k,&\nabla\sigma(x_i)\ne0,
 \end{cases}
 \qquad 1/\infty=0 .
$$
定义
$$
 A(\theta,\beta)=\frac12\sum_i\sigma_i a_i^2+
      \sum_{i< j:\,x_i=x_j}\sigma_i a_i a_j b_{ij},\qquad
 A=\inf_{\theta,\beta} A(\theta,\beta) .                            \tag{Y10}
$$

**定理 4（对数律）。** 在 (S) 下，(Y10) 取到，$0< A<\infty$，且
$$
 B_\delta=A\ell+o(\ell),\qquad
 G_\delta\sim\frac{\delta^2}{4A\ell},\qquad
 s_\delta\sim\frac{\delta}{2A\ell},\qquad D=o(\delta).
                                                                     \tag{Y11}
$$
对任意最优选择，取子列后 $\theta_\delta\to\theta$，每个标号的归一荷弱星收敛到相应的 $\sum_i a_i\delta_{x_i}$，其中 $(\theta,\beta)$ 实现 (Y10)。若只有一个临界循环，令 $S=\sum_{i\in C}\sigma_i$，则
$$
 a_i=1/S,\qquad A=1/(2S),\qquad
 G_\delta\sim S\delta^2/(2\ell),\qquad s_\delta a_i\sim\delta/\ell .
                                                                     \tag{Y12}
$$
这里循环和角均按重标视同。一般情形的最小支撑可以判临界值，但超过临界值后，多循环分荷须用 (Y10)。

**证明。** 先看同址标号。两相邻单位向量 $v_i,v_j$ 有 $v_i\cdot v_j=1/2$，且
$$
 (Dw)^\top v_i=(Dw)^\top v_j=m\nabla\sigma,\qquad
 x_i'(0)=H_i^{-1}(Dw)^\top Jv_i.
$$
若 $\nabla\sigma=0$，则 $Dw=0$，两分支对所有小 $h$ 都固定。否则 $Dw=m u\otimes\nabla\sigma$，$u\cdot v_i=u\cdot v_j=1$。两数 $u\cdot Jv_i,u\cdot Jv_j$ 互为相反数且绝对值 $1/\sqrt3$，故两速度在 $\nabla\sigma$ 上投影异号。分支间距与 $|h|$ 同阶。

取任意 $D<\delta$、$Q=O(\ell)$ 的列，按角、测度取极限。由命题 1 极限角最优。写 $\theta_\delta=\theta+h$。在每个标号的各极小点旁取互不相交小盘，异址的盘也彼此分开。对循环分解，所有不落在某个临界循环对应乘积小盘中的循环总权为 $O(\delta)$，因为该闭补集在 $h=0$ 上有一致正缺口。其余部分记循环权为 $\beta_C^\delta$，逐项边缘相加为 $\alpha_i^\delta$，总量 $a_i^\delta=\sum_{C\ni i}\beta_C^\delta$。取子列使这些权收敛到 $\beta_C,a_i$。有
$$
 \begin{split}
 D&\ge\sum_C\beta_C^\delta\Gamma_C(h)
 +\sum_i\int [d_i(\theta+h,x)-d_i(\theta+h,x_i(h))]\,d\alpha_i^\delta(x)\\
 &\ge \sum_C\beta_C^\delta\Gamma_C(h)
       +c\sum_i\int|x-x_i(h)|^2\,d\alpha_i^\delta(x).
 \end{split}                                                       \tag{Y13}
$$
由此极限正是上述点荷且满足归一。若 $k<\infty$，取一正极限权且 $k_C=k$ 的项得 $|h|=O(\delta^{1/k})$。同一紧性论证对恰为临界的邻角也成立，其所有有效接触均须落在这些分支。由紧的最优角集取有限覆盖，有效表的长度一致有界。因此 (Y10) 的下界严格正。

用第 3 节磨光并删去例外循环。每项仅保留到分支中心距离 $\sqrt\delta\,\ell$ 内的部分，再删去的总量 $O(\ell^{-2})$ 也只损失 $o(1)$。不同位置的混合积分有界。每个保留团内的对数至少为 $\ell/2-O(\log\ell)$，同址两团之间至少为 $b_{ij}\ell-O(\log\ell)$，磨光的距离误差至多 $2\delta^2$。所有这些近对的对数系数为正且趋于相应值。混合积分算两次，正好有 $2v_i\cdot v_j=1$。由 (Y7) 得
$$
             \liminf Q/\ell\ \ge\ A(\theta,\beta).
$$

反向给定 $\theta,\beta$，令 $r=\sqrt{\delta/\ell}$。若 $k<\infty$，取 $h=(\delta/\ell)^{1/k}$。若 $k=\infty$，可取 $h=\delta^{1/j}$ 且 $j\to\infty$ 充分慢，使正权项的 $\Gamma_C(h)=o(\delta)$，确对每个固定 $j$ 可用 $2j$ 阶 Taylor，再对有限多个函数取对角线。各分支中心放总量 $a_i$、半径 $r$ 的固定光滑形状，统一乘 $1+o(1)$ 使 (Y2) 成立。平衡保持，$D=o(\delta)$。这两个同尺度光滑团的对数平均在中心距 $d$ 小时为 $\log(1/(d+r))+O(1)$，按 $d>4r$ 与否直接缩放即得。故 (Y7) 给 $Q/\ell\to A(\theta,\beta)$。结合最优列的下界便知下确界取到，且 (Y4) 迫使 $D=o(\delta)$，从而 (Y11)、(Y12) 全得。$\square$

### 5　一般位置只用一个循环

**命题 5。** 对固定背景，在非常数光滑 $f$ 的 $C^\infty$ 拓扑中，下列情形开且稠密。临界循环唯一（按标号重排与角重标视同），(S) 成立，且该循环 $k_C=2$。

**证明。** 可直接扰动 $\psi$。事实上模去常数，
$$
                 \Delta f=-\tfrac12\mathcal L\psi
$$
给出光滑空间同构，由 (Y6) 和椭圆正则性即知。此式恰保证 $E_*=fI+\frac12\mathbb A^{-1}\operatorname{cof}\nabla^2\psi$ 相容，极小正交性已满足。

分别在 $k=2,3$ 的有序位置和首方向 $\gamma$ 上考虑光滑函数
$$
 F_k(\gamma,x_0,\ldots,x_{k-1})=
 \frac{\sum_{j=0}^{k-1} e(\gamma+2\pi j/k)\cdot w(x_j)}
      {\sum_j\sigma(x_j)},\qquad e(\gamma)=(\cos\gamma,\sin\gamma).
$$
固定起始 $\psi$ 时正最大值的全部实现远离重合对角，且所有小扰动的最大点也在这样一个共同紧域内。对域内每个构型，$\psi$ 的局部扰动使 $dF_k$ 的变化满射到余切空间。确各点梯度任取可先指定首角导数，再在每一点用任意对称 Hessian 指定空间两导数，因对称矩阵作用在固定非零向量上可取任意向量。不同点的射流可独立实现。由紧性取有限族光滑扰动，系数作有限维参数，在该紧域的一个开邻域内处处满射。故全参数下 $dF_k=0$ 是光滑子流形。对其到参数空间的投影用 Sard 定理，同时取两种 $k$ 的任意小正则值，得到所有可能最大点的 Hessian 非退化。这里投影为正则恰等价于构型 Hessian 满射，由全参数导数满射可见。

最大点于是孤立且有限。不同最大循环对 $\psi$ 的极值一阶变分是不同线性泛函。否则逐点扰动梯度表明位置集相同、每个位置的方向也相同，只差循环重排。故再用一个方向避开有限多个相等超平面，足够小的扰动便分开各分支。最大点外有紧性间隙，分支由隐函数定理延续，唯一和非退化均开。最后在最大点，$\sum d_i=(\sum\sigma)(m-F_k)$ 对位置与角联合 Hessian 正定。位置块直接给 (S)，消去位置的 Schur 补给 $k_C=2$。$\square$

### 6　第二项与荷团尺度

先给出可直接采用的情形。假设 (S)，并另有下列条件之一。

* **(N)** 每个最优角各有效接触位置互异，且 $\sigma$ 为常数，或每个最优角各有效接触位置互异且所有 $k_C$ 有限。
* **(J)** 所有临界循环 $k_C=2$，允许同址双方向。

第 8 节再除去 (N) 的角阶和系数限制。令
$$
 r=\sqrt{\delta/\ell},\qquad L_\delta=\ell+\log\ell=2\log(1/r).
$$
给定最小化 (Y10) 的 $\theta,\beta$，把同址项合为一组 $I_p=\{i:x_i=p\}$，记 $V_p=\sum_{i\in I_p} a_i v_i$。在上述任一条件下
$$
 A=\tfrac12\sum_p\sigma(p)|V_p|^2,\qquad
 W_0=\sum_p V_p\cdot W(p,p)V_p+
          \sum_{p\ne p'}V_p\cdot K(p,p')V_{p'} .
$$
第二和取有序对。对于 $i,j\in I_p$ 定义
$$
 k_{ij}(z)=(v_i\cdot v_j)\log(1/|z|)
                         +(v_i\cdot\hat z)(v_j\cdot\hat z),\quad
 k_{ij}(0)=+\infty.
$$
取 $\mathbb R^2$ 上质量 $a_i$、有限二阶矩的正测度 $\rho_i$。取 $u_i=x_i'(0)$。在 (J) 下取自由参数 $\omega\in\mathbb R$，在仅有 (N) 时令 $\omega=0$。置
$$
 \begin{split}
 \mathcal T(\omega,\rho)
   &=\sum_i\int (X-\omega u_i)^\top H_i(X-\omega u_i)\,d\rho_i
                  +\omega^2\sum_{C:\,\beta_C>0}\beta_C\Gamma_C''(0),\\
 \mathcal B(\theta,\beta,\omega,\rho)
   &= W_0+\sum_p\sigma(p)
       \sum_{i,j\in I_p}\iint k_{ij}(X-Y)\,d\rho_i(X)d\rho_j(Y)
                          +A\mathcal T(\omega,\rho),\\
 B_*&=\inf_{A(\theta,\beta)=A,\;\omega,\rho}\mathcal B(\theta,\beta,\omega,\rho).
 \end{split}                                                       \tag{Y14}
$$
当两条件并存时，(J) 的极小 $\omega=0$，因为各团可独立平移而最后的角代价正定。

**定理 6。** (Y14) 取到，且
$$
 \begin{split}
 B_\delta&=A L_\delta+B_*+o(1),\\
 D/r^2&\longrightarrow \tfrac12,\qquad
 s_\delta=\frac{\delta}{2\{A L_\delta+B_*-A/2+o(1)\}} .
 \end{split}                                                       \tag{Y15}
$$
沿定理 4 的子列再取子列，(Y13) 的边缘在以下坐标中弱收敛且二阶矩收敛到 (Y14) 的极小剖面。
在 (J) 下取 $X=(x-x_i)/r$，有 $h/r\to\omega$。
在仅有 (N) 时取 $X=(x-x_i(h))/r$，有 $\sum_C\beta_C^\delta\Gamma_C(h)=o(r^2)$，若 $k<\infty$ 则 $h=o(r^{2/k})$。上述局部收敛亦可直接限制原标号荷至固定小盘。对于 (J) 同址组要保留标号。

**证明。** 固定表和权时 (Y14) 的局部最小化有解。所有近对的对数系数正，负部仅在远处按对数增长，故由 Jensen，局部能量下界为
$$
 c_1\Big(\sum_i\int |X|^2\,d\rho_i+\omega^2\Big)
      -C_4-C_4\log\Big(1+\sum_i\int|X|^2\,d\rho_i\Big)
$$
（仅 (N) 时 $\omega=0$）。核在原点下半连续，负尾由有界二阶矩一致控制，故用直接法即可。有限能试验可用固定质量的紧支光滑测度逼近。确先截去远尾再分别恢复质量，有限对数能给积分收敛，然后磨光并用第 3 节的支配估计。

取一组这样的紧支试验，在 (J) 下令 $h=r\omega$，在仅 (N) 下令 $h=0$。将 $\rho_i$ 按 $x=x_i+rX$ 推回，统一乘 $1+O(r)$ 使 (Y2) 取等。逐项在分支极小点处 Taylor，循环常数项按 (Y9) 求和，给
$$
   D=\tfrac12 r^2\mathcal T+o(r^2).
$$
由 (Y7) 及 $rL_\delta\to0$，对数常数项给 $A L_\delta$，其余项趋于 $\mathcal B-A\mathcal T$。再用 (Y4) 得
$B_\delta\le A L_\delta+\mathcal B+o(1)$。
以下对最优列证明相反不等式及紧性。

沿定理 4 的子列使用 (Y13)，将 $\alpha_i^\delta$ 磨光至半径 $\delta^2$，记 $\widetilde\alpha_i^\delta$。在 (J) 下 $h=O(\sqrt\delta)$，由一项正权的 $\Gamma_C$ 控制。仅有 (N) 时若 $\sigma$ 非常数则 $h=O(\delta^{1/k})$。因此两种条件下都有
$$
 \sum_i\int |\sigma(x)-\sigma_i|\,d\widetilde\alpha_i^\delta(x)
      =o(1/\ell),\quad
 \sum_i\sigma_i a_i^\delta=1+o(1/\ell),\quad
 A_\delta^0:=\tfrac12\sum_p\sigma(p)
      \left|\sum_{i\in I_p}a_i^\delta v_i\right|^2
       \ge A-o(1/\ell).                                           \tag{Y16}
$$
第一式用 (Y13) 的二阶矩或常系数，第二式用删去量 $O(\delta)$，第三式把循环权统一归一到 $\theta$ 的极小表。

记 $\rho_i^\delta$ 为 $\widetilde\alpha_i^\delta$ 在定理所述坐标的推前。按第 3 节，先磨光后删例外循环，(Y7) 给
$$
 Q(\nu)\ge A_\delta^0 L_\delta + W_0+
   \sum_p\sigma(p)\sum_{i,j\in I_p}
        \iint k_{ij}(X-Y)d\rho_i^\delta(X)d\rho_j^\delta(Y)+o(1).
                                                                     \tag{Y17}
$$
确盘可取到同组内 $\chi=1$，异组核和 $W$ 连续。冻结几何平均的误差由 (Y16) 第一式乘 $O(\ell)$ 控制，因为磨光荷对任何测试点的对数绝对积分为 $O(\ell)$，只需一侧磨光即够。向量共同旋转不改内积，角向有界项的误差 $O(|h|)$。由 (Y13)，
$$
 \sum_i\int |X|^2\,d\rho_i^\delta\le C_5(1+D/r^2).
$$
在 (J) 还用了 $|h|^2\le C_5 D$。故 (Y17) 的局部项至少 $-C_6-C_6\log(1+D/r^2)$。由定理 4 的 $Q/\ell\to A$，
$$
     B_\delta\ge Q+2QD/\delta\ge Q+c_2 D/r^2 .
$$
与上界比较即 $D=O(r^2)$。故可取子列得到所说的弱收敛和 (J) 的角极限，磨光位移除以 $r$ 趋零，原边缘有同一极限。

在任意固定 $X$ 盘上展开 (Y13)，然后增大盘，得到
$$
       \liminf 2D/r^2\ge\mathcal T(\omega,\rho).
$$
仅 (N) 时此处还可在右端加 $2\liminf\sum_C\beta_C^\delta\Gamma_C(h)/r^2$。由 (Y17) 局部项的下半连续性及 $2QD/\delta=2A D/r^2+o(1)$，得到
$\liminf(B_\delta-A L_\delta)\ge\mathcal B$。这证明 (Y14) 取到和能量式。所有下界均取等，因而 $2D/r^2\to\mathcal T$，仅 (N) 时有对应的角代价消失。由 (Y13) 的一致二次强制性，固定大盘外若仍有不消失的二阶矩，该下界将严格增大，故二阶矩亦收敛。所删循环总权现在为 $O(D)=O(r^2)$，且其缺口必须为 $o(r^2)$，因而总权为 $o(r^2)$。在固定小盘上补回它们仍给同一矩收敛。

最后对 (Y14) 的极小者同时放大坐标和 $\omega$ 为 $\lambda$ 倍。费用之差恰为
$$
              -2A\log\lambda+A(\lambda^2-1)\mathcal T .
$$
故 $\mathcal T=1$，$D/r^2\to1/2$。代入 (Y4) 得 (Y15)。$\square$

### 7　单方向荷团的精确剖面

仍在定理 6 下。若一个正质量位置只有一个正质量标号 $i$，令 $v=v_i$，$a=a_i$，
$$
                M_i=\frac{A}{\sigma_i a}H_i .
$$
写 $M'=M_i$。以 $X-\omega u_i$ 为坐标，除去质量 $a$ 后的概率测度 $\mu$ 唯一极小化
$$
 \mathcal I(\mu)=\iint\{\log(1/|X-Y|)
                +(v\cdot\widehat{X-Y})^2\}\,d\mu(X)d\mu(Y)
                +\int X^\top M' X\,d\mu .
$$
该项对 (Y14) 的贡献为 $\sigma_i a^2\mathcal I(\mu)$。

**定理 7（椭圆或线段）。** 令 $n=(\cos\gamma,\sin\gamma)$，
$w_v(n)=(n\cdot Jv)^2/\pi$。最小值为
$$
 \min_{\Sigma\ge0,\;\Sigma\ne0}
 \left\{\frac34-\log2-
  \frac12\int_0^{2\pi} w_v(n)\log(n^\top\Sigma n)\,d\gamma
                            +\operatorname{tr}(M'\Sigma)\right\}.    \tag{Y18}
$$
极小矩阵唯一，且是 $\mu$ 的协方差。$\mu$ 为半径 $2$ 的均匀圆盘概率测度在 $\Sigma^{1/2}$ 下的像。精确的退化条件是
$$
 Jv\ \text{属于 }M'\text{ 的最小特征值空间}
 \quad\Longleftrightarrow\quad
 \Sigma=\frac{Jv\otimes Jv}{2(Jv)^\top M'(Jv)} .                    \tag{Y19}
$$
此时为 $Jv$ 直线上的半圆分布，半径 $2\sqrt{\operatorname{tr}\Sigma}$。其余情形为满秩均匀椭圆，满足
$$
       M'=\tfrac12\int_0^{2\pi}
                  w_v(n)\frac{n\otimes n}{n^\top\Sigma n}\,d\gamma .
$$
两种情形均有 $\operatorname{tr}(M'\Sigma)=1/2$。

**证明。** 此类位错核与二维位错平衡测度和椭圆律的问题相通。这里给出适合任意正定二次阱、包括退化端点的直接证明。取均值零可降低平移费用。核有逐向投影式
$$
 \log(1/|z|)+(v\cdot\hat z)^2=
     \frac12-\log2+\int_0^{2\pi} w_v(n)\log(1/|n\cdot z|)\,d\gamma .
$$
把 $v$ 转至水平，只需 $\log(1/|\cos\gamma|)$ 的常数项 $\log2$ 和 $\cos(2\gamma)$ 系数 $-1$，由积分或对数幂级数径向取极限可得。因负部受二阶矩控制，投影与积分可交换。

一维均值零、方差 $s>0$ 的概率分布，最小对数能为 $1/4-\tfrac12\log s$，且仅半径 $2\sqrt{s}$ 的半圆分布取到。核对如下。方差一的密度 $d\lambda(x)=\sqrt{4-x^2}_+\,dx/(2\pi)$ 的 Cauchy 变换为 $(z-\sqrt{z^2-4})/2$，由 $x=2\cos\gamma$ 直接积分得到，平方根在无穷远与 $z$ 同阶同号。故对势 $U(x)=\int\log(1/|x-y|)\,d\lambda(y)$ 有 $2U(x)+x^2/2\ge1$，在 $[-2,2]$ 取等。确区间内取变换实部给导数零，外部导数指向外增，常数由 $U(0)=1/2$ 或从无穷远积分得。积分得能量 $1/4$。任一有限能竞争者与 $\lambda$ 之差为零质量测度 $\xi$，其对数能非负且仅 $\xi=0$ 时为零。用
$$
 \log(1/|x-y|)=\tfrac12\int_0^\infty
         (e^{-u|x-y|^2}-e^{-u})\,du/u
$$
即可。先在正有限区间截断，常数项消去，高斯核傅里叶变换严格正，截断积分的绝对值由原核绝对值控制，混合积分对 $\lambda$ 有限。将势不等式与此正性相加，再缩放即得一维结论。

固定协方差 $\Sigma$，投影方差为 $n^\top\Sigma n$，除至多两个方向外均正。一维下界积分给 (Y18)。均匀圆盘在线性映射前每向都是方差一的半圆分布，映射后同时取到所有这些下界。等号要求几乎每向都是指定半圆分布，由特征函数连续性即确定整个测度。

(Y18) 对非零半正定矩阵严格凸，因为不同二次型在正测度方向集上不同。迹趋零或无穷均使成本趋无穷，边界下半连续性由 Fatou 得到，故存在唯一极小者。若 $\Sigma=s p\otimes p$、$|p|=1$，加小的正倍 $I$ 的右导数为负无穷，除非 $p$ 平行 $Jv$。确在 $n\perp p$ 附近 $\int w_v(n)/(n^\top\Sigma n)$ 仅在该例外下有限，可用对数差商的单调收敛。例外时沿任意至半正定矩阵的线段，一侧导数由 $M'-I/(2s)$ 给出，因分母的零点被权正好消去。沿射线极小要求 $1/(2s)=(Jv)^\top M'(Jv)$，对所有非负增量极小又要求 $M'-I/(2s)\ge0$。二者等价于 (Y19)，且由凸性充分。满秩时直接微分即可。$\square$

同址两方向时 (Y14) 保留交互项，不能把两团各自代入 (Y18)。若其余活跃组均为单方向，各单方向组仍可在随 $\omega$ 平移的坐标中独立用 (Y18)。

### 8　任意角退化的分离接触

保留 (S)，仅要求每个最优角的不同有效接触都异址。即使 $\sigma$ 非常数、$\Gamma_C$ 平坦，仍有精确到 $o(1)$ 的有限维公式。这样可避免把可能缓慢移动的极小位置过早冻结。

用第 4 节的局部表，在最优角集上取有限闭区间覆盖，内部也覆盖，各区间中心是建立该表的最优角。可取区间足够小，使每个区间内所有临界循环均由表中某项的分支给出，各异址分支一致分离，分支 Hessian 一致正定，且表之外的循环在相应乘积盘外有一致正缺口。区间重合无妨。区间内使用当前角 $\vartheta=\theta+h$，下列 $\sigma_i',H_i',v_i',x_i'$ 均表示分支当前值，撇号在本节不表导数。

取非负权 $\beta_C'$，令 $a_i'=\sum_{C\ni i}\beta_C'$，
$$
 \sum_i\sigma_i'a_i'=1,\qquad g'=\sum_C\beta_C'\Gamma_C(h)<\delta,
 \qquad P'=\tfrac12\sum_i\sigma_i'(a_i')^2 .
$$
令 $W_0'$ 用当前数据代入第 6 节的 $W_0$。取
$$
 b' = W_0'+\sum_{i:a_i'>0}\sigma_i'(a_i')^2
        \min\mathcal I_{v_i',\,A H_i'/(\sigma_i'a_i')},
$$
其中 $\min\mathcal I$ 仅须用 (Y18)。定义
$$
 \mathcal M_\delta=\min\left\{
            \frac{P'L_\delta}{(1-g'/\delta)^2}+b'
                  :\ \text{各区间、当前角和上述权}\right\}.        \tag{Y20}
$$
$b'$ 在零质量处连续延拓。确正定阱在紧集内时 (Y18) 的极小矩阵迹上下有界，极小值连续，放大阱 $\lambda$ 倍时只加 $\tfrac12\log\lambda$。由 $P'$ 一致正，最小值存在。

**定理 8。** 在本节假设下，
$$
                      B_\delta=\mathcal M_\delta+o(1).             \tag{Y21}
$$
最优归一荷按 (Y13) 的当前分支取循环质量并归一到 $\sum\sigma_i'a_i'=1$，所得参数在 (Y20) 中达到 $o(1)$ 精度，且
$$
                      D=g'+(\tfrac12+o(1))r^2 .
$$
相对当前分支中心，半径 $r$ 的剖面仍按定理 7 给出，结论按子列极限和二阶矩理解。这里不把 $g'$ 替换成零。

**证明。** 对 (Y20) 的最优参数取子列，极限有 $g'=0$，故极限循环若有正质量必临界，$\liminf P'\ge A$。反向可用一组固定的 (Y10) 极小者，故 $P'\to A$，$g'/\delta\to0$。在各当前分支中心放置第 7 节的极小剖面，按 $r$ 缩放。各剖面有一致有界支撑，因 $\operatorname{tr}(M'\Sigma)=1/2$ 且阱一致正定，零质量项略去。统一归一因子为 $1+O(r)$。由 Taylor 和缩放等式，
$$
 D=g'+r^2\{P'/(2A)+o(1)\},\qquad
 Q=P'L_\delta+b'-P'+o(1).
$$
确每项二次矩积分 $\int X^\top H_i'X\,d\rho_i'=\sigma_i'(a_i')^2/(2A)$，总和 $P'/A$。因此 $b'$ 中的阱费为 $P'$，在 $Q$ 中应减去。式中的归一误差 $O(rg')=o(r^2)$，核对数绝对积分由二阶矩及 (Y18) 的极小值一致控制（质量平方已计入）。由 (Y4)，新增的分母修正为 $P'^2/A+o(1)$，抵消 $-P'$ 到 $o(1)$。这给上界。

反向取实际最优列，沿极限角选一区间，用 (Y13) 分解。设 $R_0$ 为未归一的分支权和 $\sum_C\beta_C^\delta\Gamma_C(h)$，$d_0=D-R_0\ge0$。当前 $h$ 从该区间中心算起，未必趋零。例外循环总权 $O(d_0)$，并有 $\sum_i\int |x-x_i'|^2d\alpha_i^\delta\le C_7 d_0$。因此把分支质量归一只需因子 $1+O(\sqrt{d_0})$，有 $g'=R_0+O(\delta\sqrt{d_0})=R_0+o(r^2)$。由 (Y11) 得 $g'/\delta\to0$、$P'\to A$。在运动中心使用 (Y17)，冻结误差为 $O(\ell\sqrt\delta)=o(1)$。在分母中保留 $g'/\delta$，额外增量至少 $c_3d_0/r^2-o(1)$，这是将 $Q/(1-s/\delta)^2$ 在 $s=R_0$ 处取切线，再以 $g'$ 替换 $R_0$ 的结果。于是
$$
 B_\delta\ge\frac{P'L_\delta}{(1-g'/\delta)^2}
                  +c_3d_0/r^2-C_8-C_8\log(1+d_0/r^2).
$$
上界和 $b'$ 一致有界迫使 $d_0=O(r^2)$。此时分母额外增量为 $2A d_0/r^2+o(1)$。沿子列放大各团，(Y17) 的局部核下界和 (Y13) 对 $d_0$ 的二次项下界相加，恰给极限参数的 $b'$，故由连续性得 (Y21)。与定理 6 相同的等号论证给二阶矩收敛、例外质量 $o(r^2)$，定理 7 给极限剖面和 $d_0/r^2\to1/2$。$\square$

### 9　可实现的二维例和空间退化

常背景时可先指定任意光滑非恒定应力函数 $\psi$，再取 $f=-\Delta\psi/(2C)$。由命题 5 的方程即可验证。一般背景也可用该命题的 Poisson 方程。加常数不改变应力。最后按 第十卷 (2)、(51) 反解 $H_L$，固定光滑 $f$ 在小 $\varepsilon$ 下保持严格超临界及其窗口。

#### 9.1　同一双点支撑下的两类局部形状

在周期 $2\pi,2\pi/j$ 的矩形环面取
$$
                \psi(x,y)=\sin x(1+\tfrac12\cos(jy)),\quad j=1,2 .
$$
$|\nabla\psi|^2$ 是 $(1+\tfrac12\cos(jy))^2$ 和 $\tfrac14 j^2\sin^2(jy)$ 以 $\cos^2 x,\sin^2 x$ 为权的平均。最大模 $3/2$ 仅在 $(0,0),(\pi,0)$ 取到，$w$ 分别为正负竖向。故 $m=3/(2\sigma)$，取平移零即知只此一对有效接触。两点 $Dw=0$，角阶二，空间 Hessian 均为 $\operatorname{diag}(3/2,j^2/2)$。于是
$$
 G_\delta\sim\sigma\delta^2/\ell,\qquad
 s_\delta a_i\sim\delta/\ell .
$$
$Jv$ 水平。$j=1$ 得均匀椭圆，$j=2$ 得水平半圆律。两场均含真正的二维模式。线状极限在同一放大尺度上读出，并不预设微观点落在直线上。

#### 9.2　三点不可省和多循环分荷

选若干互不相交的同尺度小盘，以盘心作局部坐标，取
$$
 \psi_i(z)=(p_i\cdot z)e^{-|z|^2}\chi_0(|z|/R_0),\qquad
               p_i=-Jv_i,\qquad \psi=\sum_i\psi_i.
$$
$\chi_0$ 在 $[0,1]$ 为一，在 $[2,\infty)$ 为零，光滑。$R_0$ 足够大，必要时把整个函数换成 $\lambda_0\psi_i(z/\lambda_0)$ 以缩入盘中。未截断的径向映射 $z\mapsto z e^{-|z|^2}$ 有特征值 $e^{-|z|^2}$、$(1-2|z|^2)e^{-|z|^2}$，离原点模均小于一。截断区梯度一致小。故 $|w|\le1$ 且只在各中心取等，方向恰为 $v_i$。在未缩放坐标中接触 Hessian 为 $2I+4p_i\otimes p_i$，$Dw=0$。

先取三个交替方向，得 $m=1/\sigma$，严格大于二点式，唯一临界支撑使用全部三点，$A=1/(6\sigma)$。再取六方向各一个盘，临界值不变。六标号等分既平衡又使 $\sum a_i^2$ 最小，故 $a_i=1/(6\sigma)$、$A=1/(12\sigma)$。虽然任一相反双点已经能判定 $t_c$，实际最优荷的首阶支撑含全部六点。

#### 9.3　有限对数能接触

常背景下取 $\psi=\sin x\,h(y)$。$h$ 为光滑正非常数，$\max h=1$，最大集含一段非空区间，$\|h'\|_\infty<1$，可取常数一减去小的非负光滑鼓包。则 $|w|\le1$，在 $x=0,\pi$ 及 $h=1$ 上得到正负竖向接触。沿两段取均匀线荷，(Y5) 给严格的 $\delta^2$ 律。此例也不依赖单变量场。

#### 9.4　孤立平坦极值与两重对数

还有一类空间退化可直接处理。设存在一个固定 $c$ 使
$$
      H(x):=m\sigma(x)-|w(x)-c|\ge0,
$$
等号集恰为有限点 $p_i$。令 $v_i=(w(p_i)-c)/(m\sigma(p_i))$。每一点取严格递增连续函数 $\Omega_i$，在零点为零，记逆函数为 $R_i$。假定近 $p_i$ 有
$$
 H(x)\ge c_4\Omega_i(|x-p_i|),
 \qquad m\sigma(\gamma_i(s))-v_i\cdot(w(\gamma_i(s))-c)
                           \le C_9\Omega_i(|s|),
$$
其中 $\gamma_i$ 是过 $p_i$ 的一条局部双 Lipschitz 弧，$\gamma_i(0)=p_i$。下界用整个邻域，上界只需一条弧。设有共同 $N_\delta\to\infty$ 和常数 $\tau_i>0$，对每个固定 $c_5>0$ 有
$$
             \log(1/R_i(c_5\delta))\sim\tau_i N_\delta .
$$
用所有可以在同一转角下作为六标号的支撑子集，取非负 $a_i$ 满足 $\sum a_i v_i=0$、$\sum\sigma(p_i)a_i=1$。则
$$
 B_\delta\sim N_\delta
       \min_a\sum_i\sigma(p_i)\tau_i a_i^2 .                       \tag{Y22}
$$
归一荷子极限实现右侧，且 $D=o(\delta)$，幅度仍由 (Y4) 得到。

确取一可行组，在各弧上以 $s\in[-R_i(\eta\delta),R_i(\eta\delta)]$ 的均匀分布放荷，再统一归一。给定小常数 $\eta>0$，$D\le C_{10}\eta\delta$，双 Lipschitz 性给每团对数平均 $\log(1/R_i(\eta\delta))+O(1)$，故先令 $\delta\to0$ 再令 $\eta\downarrow0$ 得上界。反向由命题 1 极限只在上述点及指定标号。固定角极限后，删去各小盘外及盘内非指定标号的总量 $O(\delta)$，因这些项各自有一致正平移缺口。在磨光后再删去这部分，仅损失 $o(1)$。事实上方向缺口是光滑函数，沿弧在极小点至多 $C_{11}|s|^2$，配合邻域下界和双 Lipschitz 性推出 $\Omega_i(s)\le C_{12}s^2$，从而 $R_i(\delta)\ge c_7\sqrt\delta$，也有 $N_\delta=O(\ell)$。在每团中，半径 $R_i(K_0\delta)$ 小盘外质量至多 $1/(c_4 K_0)$。保留小盘内自相互作用，其余同标号近对的对数部分非负，异团和有界角向项只损失 $O(1)$。在内盘对数至少为 $\log(1/R_i(K_0\delta))-O(1)$，磨光尺度 $\delta^2$ 可忽略。固定 $K_0$ 取极限，再令 $K_0\to\infty$ 得下界。最优时由 (Y4) 又须 $D=o(\delta)$。

例如仍取 $\psi=\sin x\,h(y)$，令 $h$ 仅在 $y=0$ 达到一，保持 $h>0$、$\|h'\|_\infty<1$。令 $1-h(y)$ 在零附近为小正常数乘 $|y|^p$（$p\ge2$ 偶数），或乘 $\exp(-|y|^{-q})$（$q>0$），在别处光滑接到正值。这时
$1-|w|\asymp \operatorname{dist}(x,\{0,\pi\})^2+1-h(y)$
在两接触点附近成立，弧取竖线。对指数例下界需注意用欧氏距离作自变量。若局部横距为 $u$，$\rho^2=u^2+y^2$，当 $u^2\ge\exp(-\rho^{-q})$ 已够，否则 $|y|^{-q}-\rho^{-q}=O(\rho^{-q-2}\exp(-\rho^{-q}))=o(1)$。故可分别取 $\Omega(s)=s^p$ 和 $\Omega(s)=\exp(-s^{-q})$，得到
$$
           B_\delta\sim \ell/(2\sigma p)
              \quad\text{或}\quad
           B_\delta\sim \log\ell/(2\sigma q).
$$
两种情形都只有孤立接触。

### 10　真实极小样品中的单位整荷及两种符号

以下先固定 $t>t_c$。把 第十卷 第 14 节中测到的格周期除以 $b_*=1/L$ 称为整荷。各环都用该节同一个外分支标号，归回物理方向时乘 $R_L^\top$。对两种网分别记
$$
     \mathcal N_L^\pm=\sum_{\pm(6-\deg z)>0}\delta_z .
$$
这里逐顶点计一，单位用 $k_0$ 的宏观坐标。包括矩中心和真零点，网可取 $k_0$ 直边网或 $g_0$ 网。

**定理 9。** 对每个自由极小序列可取子列、一个极限极小者 $E_t$、一个实现 $\mathscr L(E_t)$ 的 $(R,s_\delta\nu)$ 和 (Y2) 的最优分解，使以下各式同时成立。有一族两两不交、直径趋零的小盘，各盘附一个单位格向量 $d_P$，其边界附近有无缺陷环带使格周期为 $b_* d_P$。盘心记 $z_P$。有
$$
 \begin{aligned}
 \frac1T\sum_{P:\,d_P=d}\delta_{z_P}
       &\rightharpoonup s_\delta\alpha_i,
                &&R^\top d=v_i(\theta),\quad |d|=1,\ d\in\Lambda,\\
 \liminf_L\frac1T\int\chi_1\,d\mathcal N_L^\pm
       &\ge s_\delta\sum_i\int\chi_1\,d\alpha_i
          =s_\delta\int\chi_1\,\phi_R(d\nu)
                &&(\chi_1\in C(M),\ \chi_1\ge0).
 \end{aligned}                                                       \tag{Y23}
$$
盘和其边界可在两网间作 $O(b_*)$ 的局部形变。每个盘内每种符号至少各一点。第一个极限是可选单位环的实测荷，不声称所有非六度点已被这些环列尽。

**证明第一步，单位荷的严格余量。** 用 第十卷 (93) 的早期压缩球系和第 14.5–14.7 节的增长。固定 $0<\delta_0<1/10$，充分大固定 $l$。原文 (96) 可以加强为
$$
 \sum_{\{j:\,\rho<|x_j-z|< e^l\rho\}}u_0^{a_j}(Y_j)
 \ge (\sigma(z)l-C_{13}-o_L(1))\phi_I(d)
                       (1+\tfrac14\mathbf1_{\{|d|>1\}}).            \tag{Y24}
$$
确违反该式仍给原文第 14.5 节的环内预算 $C_l|d|$，按 (94)、(95) 的周期估计仍只需处理固定 $d\ne0$。原文 (97)、(88) 给下界 $(\sigma(z)(l-2)-C_{14})|d|^2$ 的极限形式。非单位格向量满足
$|d|^2/\phi_I(d)\ge\sqrt3|d|/2\ge3/2$，故有 (Y24)，常数损失与 $l$ 无关。

**第二步，逐代选盘。** 经子列 $E_L\rightharpoonup E_t$，$R_L\to R$。对第 $j$ 代所有父球 $P$，净荷为 $d_P$，直接子数为 $k_P$，先用父球心 $z_P$。取
$$
 S_j=\sum_P\sigma(z_P)\phi_I(d_P)
          (1+\tfrac14\mathbf1_{\{|d_P|>1\}}
                  +\mathbf1_{\{k_P\ge2\}}).
$$
单子父球的 $e^l$ 放大环可直接用 (Y24)，其环心和父球心的权差为 $O(T^{-3})$。多子父球的总权跨所有代仅 $O_{l,\delta_0}(T^{3/2}+T)$，见原文 (100)。所有环费与末球外的弹性下界用互不重复的根。故由原文 (98)、第 14.7 节及 (Y1) 的极小值等号，
$$
 \limsup_L\frac1{J_LT}\sum_{j=1}^{J_L} S_j
     \le \frac{l+\log\Lambda_0}{(1-2\delta_0)(l-C_{15})}
                                      \mathscr L(E_t).
$$
这里 $J_L$ 为代数，$\Lambda_0$ 为原增长常数。若早期非零球系为空，在该子列上由原文 (92)、(93) 就有 $\operatorname{inc}E_t=0$，与 $t>t_c$ 矛盾。

逐次取 $l\uparrow\infty,\ \delta_0\downarrow0$，沿样品取充分慢的对角列，上式右端可换成 $\mathscr L(E_t)+o(1)$。这一步只用每组固定参数的上极限，且可同时令
$$
 C_{\delta_0}T^{-3}\to0,\qquad
 (s_0+b_* T^2)/r_0\to0,\qquad
 Ts_0\to0,\qquad
 s_0=e^{-(1-\delta_0)D_\varepsilon},\
 r_0=e^{-(1-2\delta_0)D_\varepsilon}.
$$
取 $S_j$ 最小的一代。把该代所有荷写成 $T^{-1}R_L^\top\sum_P d_P\delta_{z_P}$，总变差有界，极限荷 $\nu^*$ 可用于 $\mathscr L(E_t)$。确 (93) 中各非零整荷移到父球心的归一分布误差为 $O(C_{\delta_0}T^{-3})$，(93) 自身压缩的误差 $O(Ts_0)$，再用 (92) 得旋度约束。故
$$
 \mathscr L(E_t)\le\int\sigma\,\phi_R(d\nu^*)
    \le\liminf_L\frac1T\sum_P\sigma(z_P)\phi_I(d_P)
    \le\limsup_L S_j/T\le\mathscr L(E_t).
$$
非单位及多子父球的整荷模总和均为 $o(T)$。对剩余单子单位球按六种标号取子列，极限之和的权质量等于 $\mathscr L(E_t)$，从而它们给 $\nu^*$ 的最省六向分解。由 (Y4) 得 (Y23) 第一式。实际上在所取对角列的全部代中，除比例趋零者外，单位、单子以外的整荷总模都是 $o(T)$。因为任取一代，只要其 $S_j/T$ 有界均有上面的可行性下界。否则下界自动满足。于是无附加罚项的权和除以 $T$ 一致不低于 $\mathscr L(E_t)-o(1)$（取最小代反证），再用平均上界和非负性即可。

**第三步，比较网的局部周期。** 在每个选中的单子父球内，记其子球心 $z$、半径 $\rho\ge r_0$。父球含半径 $e^l\rho$ 的同心球，里面没有来自其它子球的 (93) 荷点。选一个同心圆，半径在 $[2\rho,3\rho]$，并要其两侧固定充分大倍数 $b_*$ 的领圈同时避开

1. (93) 压缩之前所用那一代的**全部**早期球，包括净荷为零者，及所覆盖的切口、删管。
2. 中心、真零点和相应 $g_0$ 网比较时的例外面及顶点。

这可同时做到。早期球总半径至多 $s_0$，初球可按切口的连通段及其 $O(b_*)$ 管构成，数目至多 $O(T^2)$，后续并合不增加个数。确角亏输运的整单位配对数和总长度除以 $b_*$ 都是 $O(T^2)$，每段用 $O(1+\text{长度}/b_*)$ 个小球即可。第十卷 (24)、(27)、第 12.2 和第 15 节给例外面数 $O(T^2)$，直径 $O(b_*)$。只须排除固定小好星形阈值和对应位移除以 $b_*$ 的固定小阈值被超过者，连同固定圈邻域。故全部禁半径总长 $O(s_0+b_*T^2)=o(r_0)$。

在中心直边网中，该圆内每一对切口端点同进同出，故 $\sum(6-\deg z')=0$。避开早期球使 (93) 的净荷恰等于圈内 $\nu^0$ 总量除以 $b_*$。于是沿此圈的等边展开无转角周期，平移周期为 $b_*d_P\ne0$，由 Stokes 和原文 (91)–(94) 所用的单值外分支得到。若盘内全为六度，给每面配边长 $b_*$ 的等边度量，整个盘平直且单连通，可一致展开，周期必零。故两种符号各至少一个。

在好领圈内，严格空圆余量保证其余各网与中心直边网有同一带状三角剖分的组合对应。$g_0$ 网可先按 第十卷 第 12.2 节展直。逐面仿射将这些抽象三角形相配，保持定向并移动 $O(b_*)$，在较小领圈是到像的同胚，因为各相应面在另一三角网中仍只按公共边、点相交。可把圆轻微改成避开顶点、横穿边的简单多边形，连同上述像均在父球内部。对等边面度量，领圈间该对应是局部等距。故其像有相同的平移周期模和相同的有向总外角。由盘的多面体 Gauss–Bonnet 公式，总外角加 $\tfrac\pi3\sum_{\rm 内}(6-\deg z')$ 等于 $2\pi$，可直接沿边切开各面按欧氏角和求得。因此每个对应盘同样总角亏零、平移周期非零，两种符号均出现。原中心父球两两不交，盘心与所选点距离至多 $O(T^{-3})$。对每种符号各选一个点，用连续测试的一致连续性及单位球数 $O(T)$，得 (Y23) 第二式。$\square$

### 11　微观可读的临界系数和场

**逐窗计数。** 在 (S) 和定理 6 或 8 的假设下，令 $t\downarrow t_c$，选定 (Y23) 的极限，再取定理 4、6 或 8 的子列。设 $p$ 是一个活跃位置，$p_\delta$ 为局部剖面的坐标原点（(J) 下是 $p$，运动中心情形用相应分支）。$\varphi\ge0$ 为紧支连续平面函数，则每张网、每种符号都满足
$$
 \liminf_{\delta\downarrow0}\ \liminf_{L\to\infty}
 \frac1{T s_\delta}\int
   \varphi\!\left(\frac{x-p_\delta}{r}\right)d\mathcal N_L^\pm(x)
       \ \ge\ \sum_{i\in I_p}\int\varphi\,d\rho_i .                \tag{Y25}
$$
这里及下文均在所述子列上取极限。定理 9 的所选盘计数取等，按方向可各自取等。确固定 $\delta$ 时测试是环面上的固定连续函数，(Y23) 后直接用剖面收敛即可。若为唯一临界循环，单团可将分母换成 $T\delta/\ell$，右端换成第 7 节的概率测度。对每个包含该点而不含其他接触的固定小邻域，每种符号数除以 $T\delta/\ell$ 的迭代下极限至少为一。若所有极限参数唯一，相应无标号下界由任意子列再取子列成立。

**能量的局部等号。** 事实上 (Y23) 选出的同一荷还能给出扣除局部体能的 Gibbs 密度的分布极限。固定 $t>t_c$ 有
$$
 \frac{(e_s-H_L B-g(H_L))\,dA_L}{T^2}
   \longrightarrow
          q_x(E_t-fI)\,dx+t^{-1}s_\delta\sigma\,\phi_R(d\nu).
                                                                     \tag{Y26}
$$
左边作光滑测试。第十卷 (21) 说明只需处理非负根值测度，因为误差为 $O_\chi(1+T)$。对任一非负光滑测试 $\chi_1$，末球外的根按该文 (70)–(71)、(80) 给下界 $\int\chi_1 q_x(E_t-fI)$。确在 (70) 乘 $\chi_1$，交叉项等于把测试矩阵乘 $\chi_1$，测试二次项带单个 $\chi_1$，取光滑矩阵上确界即得。所删根的固定模板加厚面积仍趋零。

对末球内按 (Y24) 逐代加权，$\chi_1$ 在父球的振荡为 $O_{\chi_1}(T^{-3})$，用其下确界即可。多子球的总损失如第 10 节，取同一慢对角列。各代的归一向量荷与所选代对每个固定光滑向量测试相差 $O_{\chi_1}(C_{\delta_0}T^{-3})$，因为都是同一早期荷的搬移。于是各代的
$$
            \frac1T\sum_P \chi_1(z_P)\sigma(z_P)\phi_I(d_P)
$$
对所有代的一致下极限至少为 $s_\delta\int\chi_1\sigma\,\phi_R(d\nu)$。确可在格标架中对归一向量荷乘权 $\chi_1\sigma$，先用任一光滑 $\phi_I^\circ$ 单位球值测试，再取上确界，连续单位球值测试的磨光仍在其中。此论证不要求所有代各自有一致总变差界。由 (98) 及第 10 节的对角选择得 (Y26) 右端的全部下界。常函数一时两边总量相等，以常数减测试便得等号。

在定理 6 或 8 的局部坐标上，(Y26) 减去 $q_x(E_*-fI)\,dx$，除以 $s_\delta$，再按 $x\mapsto (x-p_\delta)/r$ 推前。对紧支光滑测试的迭代极限为
$$
                       m\,\sigma(p)\sum_{i\in I_p}\rho_i .         \tag{Y27}
$$
确弹性二次增量的总量除以 $s_\delta$ 为 $s_\delta Q=(\delta-D)/2$，而交叉项除以 $s_\delta$ 在缩小盘中的积分趋零，由 (Y8) 的一致 $L^{3/2}$ 界即可。故 (Y27) 是原场上可直接取极限的局部能量公式。全域上还有分散的交叉项，不能把 (Y27) 单独积分作为总能量降幅。

**应变与实测密度。** 记 $\nu_{\rm c}=\sum_p V_p\delta_p$。沿所述子列，对 $1\le p'<2$，
$$
 \begin{split}
   (E_t-E_*)/s_\delta=F_\nu
       &\longrightarrow F_{\nu_{\rm c}}\qquad\text{强收敛于 } L^{p'}(M),\\
   r F_\nu(p_\delta+r X)
       &\longrightarrow\sum_{i\in I_p} P_{p,v_i}*\rho_i(X)
                                       \qquad\text{强收敛于 }L^{p'}_{\rm loc}.
 \end{split}                                                       \tag{Y28}
$$
第一式即引理 3。第二式中，(Y8) 的余项在任意固定 $X$ 盘上乘 $r$ 后 $L^3$ 范数为 $O(r^{1/3})$。齐次部分在放大位置 $Y$ 有界时由平移的 $L^{p'}_{\rm loc}$ 连续性及有限秩逼近得到强收敛，$|Y|$ 充分大时核在固定盘一致为 $O(1/|Y|)$。其余位置的贡献同样消失。

用 (Y8) 可直接求出
$$
        \operatorname{tr}P_{p,v}(z)=
          -\frac{\zeta(p)}{\pi(2\kappa(p)+\zeta(p))}
                            \frac{Jv\cdot z}{|z|^2}.
$$
例如定义真零点的中心化响应
$$
 \mathcal Z_L=\frac1\varepsilon\left(L^{-2}\sum_{z\in Z_L}\delta_z
                      -\frac{\lambda^2}b dx\right)
                 -\frac{\operatorname{tr}E_*-2f}{b}\,dx .
$$
第十卷 (67)、G 和 (Y28) 给出 $\mathcal Z_L/s_\delta$ 的全局迭代分布极限 $b^{-1}\operatorname{tr}F_{\nu_{\rm c}}\,dx$。对局部光滑紧支测试 $\varphi$ 有
$$
 \lim_{\delta\downarrow0}\lim_{L\to\infty}
 \frac1{r s_\delta}
 \int\varphi\!\left(\frac{x-p_\delta}{r}\right)\,d\mathcal Z_L(x)
   =\frac1b\int_{\mathbb R^2}\varphi(X)
               \sum_{i\in I_p}\operatorname{tr}(P_{p,v_i}*\rho_i)(X)\,dX .
$$
磁感应的 (67) 第二式减去相同基线有相同极限。原能量的第三式减去带 $h_0$ 的基线后，极限乘 $h_0$，局部取 $h_0(p)$。这些结论均指先固定 $\delta$、再取样品极限，亦可在充分慢且依相应极限选择的对角列上实现。这里没有为任意同时趋近速度给出余项。

### 12　弹性增量在中间尺度的分布

(Y28) 的 $L^{p'}$ 收敛止于 $p'<2$。在定理 6 或 8 的情形，二次能量有另一条精确分布律。取互不相交的小盘围绕各活跃团，在第 $p$ 团用
$$
 \tau=\frac{\log|x-p_\delta|}{\log r},\qquad
 n=\widehat{x-p_\delta}=e(\gamma),\qquad
 D_p(n)=b\sigma(p)^2\left\{
        \frac{(JV_p\cdot n)^2}{\kappa(p)}
       +\frac{2(JV_p\cdot Jn)^2}{\zeta(p)}\right\}.
$$
把 $q_x(E_t-E_*)\,dx/G_\delta$ 限在这些盘内，按各自的 $(p,\tau,n)$ 推前，则弱极限为
$$
       \sum_p \delta_p\otimes
             \frac{\mathbf1_{0<\tau<1}}{2A}\,d\tau\,D_p(n)d\gamma .
                                                                     \tag{Y29}
$$
盘外质量趋零。故从团半径至宏观的各固定比例对数区间都有可计算份额，角分布也由极限向量荷决定。

**证明。** $G_\delta=s_\delta^2Q$，$Q/\ell\to A$。对固定 $0<\tau<1$ 令 $R'=r^\tau$。因团宽 $r=o(R')$，与 (Y28) 完全相同的齐次核论证给
$$
        R'F_\nu(p_\delta+R' X)
                   \longrightarrow P_{p,V_p}(X)
                   \quad\text{强收敛于 }L^{p'}(1<|X|< e),\quad p'<2 .
$$
在极坐标基中，$(Je)\cdot\nabla B$ 的 Hessian 等于
$$
 \frac1{4\pi|X|}
  \begin{pmatrix}Je\cdot n& Je\cdot Jn\\ Je\cdot Jn&Je\cdot n\end{pmatrix}.
$$
此处 $e$ 表任意源向量。代入 (Y8) 得
$q_p(P_{p,V_p}(X))=D_p(n)/|X|^2$，特别
$\int_0^{2\pi}D_p(n)d\gamma=\sigma(p)|V_p|^2$。

对每个连续非负测试 $\eta(\tau,n)$ 紧支于 $(0,1)\times\mathbb S^1$，用上述固定环上的强收敛及 Fatou（或取下极限子列再几乎处处收敛）得带权二次积分下界 $\int\eta(\tau,n)D_p(n)d\gamma$。再对 $\tau$ 用 Fatou。由 Fubini，每点 $x$ 落入 $R'<|x-p_\delta|< eR'$ 的 $\tau$ 区间长 $1/|\log r|$，且其中 $\eta$ 与在该点实际对数坐标的值之差一致趋零。故该平均正是盘中 $q_x(F_\nu)$ 带权积分除以 $|\log r|$，误差为 $o(1)$，因 $Q=O(|\log r|)$。用 $|\log r|/Q\to1/(2A)$ 得 (Y29) 下界。右侧总质量 $\sum_p\sigma(p)|V_p|^2/(2A)=1$，左边在全域也恰为一，故下界取等并无其它剩余。$\square$

### 13　何时不可能有同址双方向

**命题 10。** 不要求 (S)。若
$$
                 \max_M\sigma/\min_M\sigma<1+\sqrt3,               \tag{Y30}
$$
则任一最优角的有效接触都无异标号同址。这包括常背景的一切光滑起伏。(Y30) 的常数不能提高，见第 15 节。

**证明。** 设同址 $x$ 有方向 $v_0,v_1$ 相隔 $60^\circ$。令 $a=\sigma(x)$。以下各位置的 $w$ 先减 $w(x)$ 再除以 $m$，记为 $W_x$。对任一可行平移，全部接触逐个取等，所以只要这些接触的方向构成一个标号循环，便自动是临界循环。特别，方向相反的接触 $v_i$ 在 $x$、$-v_i$ 在 $y$ 时，
$$
                  W_x(y)=-(a+\sigma(y))v_i
$$
由二点式和取等知。

若两个相反标号 $-v_0,-v_1$ 都出现，取其位置 $y,z$，记 $b_1=\sigma(y),c_1=\sigma(z)$。对 $x,y,z$ 用 (Y3) 的三点式，取使两个非零向量转后相隔 $60^\circ$ 的次序，得
$$
 (a+b_1)^2+(a+b_1)(a+c_1)+(a+c_1)^2
                               \le (a+b_1+c_1)^2.
$$
即 $(b_1/a-1)(c_1/a-1)\ge3$，至少有一比值不小于 $1+\sqrt3$。

否则交换标号并可镜像坐标，设 $-v_0$ 未出现，则 $v_0$ 必在三点循环内，另两方向为 $v_2=v_1-v_0$、$v_4=-v_1$，位置记为 $y,z$。已有 $W_x(z)=(a+c_1)v_4$。又 $W_x(y)\cdot v_2=b_1$，因同址两支撑等式相减得到 $v_2\cdot(w(x)-c)=0$。三点循环整体转角的一阶导数为零，减去 $w(x)$ 不影响导数，于是 $W_x(y)\cdot Jv_2=0$。故 $W_x(y)=b_1v_2$。对 $y,z$ 用二点式得
$$
 b_1^2+b_1(a+c_1)+(a+c_1)^2\le (b_1+c_1)^2,
 \qquad b_1(c_1-a)\ge a^2+2ac_1 .
$$
这已迫使 $\max(b_1,c_1)/a\ge (3+\sqrt{13})/2>1+\sqrt3$，故 (Y30) 下不可能。$\square$

### 14　同址而高阶角退化时的第二种分裂尺度

以下处理 (S) 下的另一个情形。要求每一组实现 (Y10) 的 $(\theta,\beta)$ 都有 $2< k<\infty$，且至少一对同址正质量标号在转角时分离，即该址 $\nabla\sigma\ne0$。其它循环允许不同阶，甚至平坦。仅本节作如下分组。

* 令 $\mathcal H$ 是 $\theta$ 下全部同址且 $\nabla\sigma\ne0$ 的无序异标号对。对每一对记 $b_{ij}'=u_i-u_j$，其中 $u_i=x_i'(0)$，故 $b_{ij}'\ne0$。
* 将 $I_p$ 中属于 $\mathcal H$ 的一对拆成两个单项组，其余组不动，所得组族记作 $\mathcal J$。各组 $J_0\in\mathcal J$ 的原址记 $p(J_0)$，组向量和记 $V_{J_0}$。
* 记
$$
 C_{\rm sep}=\sum_{\mathcal H}\sigma_i a_i a_j,\qquad
 \Gamma_{\rm sep}=\sum_{C:\,k_C=k}\beta_C
          \lim_{h\to0}\Gamma_C(h)/h^k .
$$
两数严格正，并有
$$
 A=\tfrac12\sum_{J_0\in\mathcal J}\sigma(p(J_0))|V_{J_0}|^2+
                          C_{\rm sep}/k .
$$

**定理 11。** 用第 6 节的 $W_0$，仍按原址合计。取 $\omega>0$、质量 $a_i$ 的平面测度 $\rho_i$，定义
$$
 \begin{split}
 \mathcal B_{\rm sep}={}&W_0+
       \sum_{\mathcal H} 2\sigma_i a_i a_j k_{ij}(b_{ij}')
             -C_{\rm sep}\log\omega +2A\Gamma_{\rm sep}\omega^k\\
  &+\sum_{J_0\in\mathcal J}\sigma(p(J_0))
      \sum_{i,j\in J_0}\iint k_{ij}(X-Y)d\rho_i(X)d\rho_j(Y)
                      +A\sum_i\int X^\top H_i X\,d\rho_i .
 \end{split}                                                       \tag{Y31}
$$
则 (Y15) 全部成立，其中 $B_*$ 改为 (Y31) 在实现 (Y10) 的参数和上述 $\omega,\rho$ 中的最小值。沿最优子列，按实际分支中心 $x_i(h)$ 和尺度 $r$ 放大，各组剖面弱收敛且二阶矩收敛至 (Y31) 的极小者，单方向组仍由定理 7 给出。角度和位移满足
$$
 \frac{|h|}{r^{2/k}}\longrightarrow
     \omega=\left(\frac{C_{\rm sep}}{2A k\Gamma_{\rm sep}}\right)^{1/k},
 \qquad
 |x_i(h)-x_j(h)|\sim |b_{ij}'|\omega r^{2/k}
                                     \quad(\{i,j\}\in\mathcal H).
                                                                     \tag{Y32}
$$
因此原来同址的两团会分开到比团宽大的尺度。居中时要用实际分支位置，高阶位移不一定小于团宽。

**证明。** 上界给定 (Y31) 参数，取 $h=\omega r^{2/k}$，在实际分支放固定紧支光滑剖面并统一归一。归一乘子为 $1+O(|h|+r)$。角缺口总和为 $r^2\Gamma_{\rm sep}\omega^k+o(r^2)$，空间缺口总和为 $\tfrac12 r^2\sum_i\int X^\top H_i X\,d\rho_i+o(r^2)$。同组项如 (Y17)，不同组同址项由 $r=o(|h|)$ 得
$$
 2 k_{ij}(x_i(h)-x_j(h)+O(r))
   =\frac{L_\delta}{k}-\log\omega+2 k_{ij}(b_{ij}')+o(1),
$$
因 $2v_i\cdot v_j=1$。实际角下内积不变，有界角向项只差 $o(1)$。故由 (Y4) 得 $B_\delta\le A L_\delta+\mathcal B_{\rm sep}+o(1)$，逼近一般剖面如定理 6。

反向用定理 4 的极限参数。由 (Y13)，$|h|=O(\delta^{1/k})$。且
$$
                           |h|=\delta^{1/k+o(1)} .                 \tag{Y33}
$$
否则某子列 $|h|\le\delta^{1/k+\eta}$，取 $0<\eta<1/2-1/k$。定理 4 的下界证明中，每一分离对的对数系数 $1/k$ 均可增至 $1/k+\eta$，与 $C_{\rm sep}>0$ 及 $Q/\ell\to A$ 矛盾。因此 $k_C< k$ 的所有循环权 $\beta_C^\delta\le C_{16}\delta |h|^{-k_C}$ 均为 $\delta$ 的某个正幂级小量。把这些权删去并统一重归一只改变二次系数 $o(1/\ell)$，因为 $\sum\sigma_i a_i^\delta=1+O(|h|+\sqrt\delta)$。剩下至少一项正极限权有 $k_C=k$。故 (Y10) 用实际质量 $a_i^\delta$ 和固定 $k$ 计算的系数仍至少 $A-o(1/\ell)$。

令 $\omega_\delta=|h|/r^{2/k}$。磨光、删例外，并按 (Y17) 取当前中心的局部项，冻结系数误差 $O(\ell(|h|+\sqrt\delta))=o(1)$。对分离对的交互积分，只需各自距中心至多 $(\sqrt\delta |h|)^{1/2}$ 的部分。由 (Y13)、(Y33) 及双侧磨光界，余部误差 $O(\ell\sqrt\delta/|h|)=o(1)$。保留部分的相对位置误差为 $o(|h|)$，因此该对扣去 $L_\delta/k$ 后的项仍为 $-\log\omega_\delta+2k_{ij}(b_{ij}')+o(1)$，乘实际的 $\sigma_i a_i^\delta a_j^\delta$。记这些乘数之和为 $C_{\rm sep}^\delta\to C_{\rm sep}$。由 (Y13) 有 $D/r^2\ge c_8\omega_\delta^k$。同组积分的负尾仍以二阶矩的对数控制，故
$$
 B_\delta-A L_\delta
   \ge c_9 D/r^2-C_{17}-C_{17}\log(1+D/r^2)
                            -C_{\rm sep}^\delta\log\omega_\delta .
$$
上界迫使 $D=O(r^2)$ 且 $\omega_\delta$ 有正的上下界。此后沿子列取极限如定理 6 的 (Y17) 之后，角缺口只计 $k_C=k$ 的项给 $\liminf$ 下界 $\Gamma_{\rm sep}\omega^k$，故得到 (Y31) 的下界。等号论证给取到、剖面和二阶矩收敛，且
$$
       \lim 2D/r^2=2\Gamma_{\rm sep}\omega^k+
                                    \sum_i\int X^\top H_i X\,d\rho_i .
$$
单独最小化 $\omega$ 得 (Y32)。所有组的剖面同时放大 $\lambda$ 倍，将 $\omega$ 换成 $\lambda^{2/k}\omega$，则 (Y31) 的对数变化正好是 $-2A\log\lambda$。故上式右端为一，最后代回 (Y4) 即得 (Y15)。$\square$

定理 11 下 (Y25)、(Y27)、(Y28) 的局部式按拆分后的组和当前中心成立，同址另一组在该尺度逃向无穷。对 (Y28) 的齐次核，在该组中心附近的源由 $r/|h|\to0$ 控制，剩余尾源质量趋零，单位源对固定放大盘的 $L^{p'}$ 范数一致有界。(Y29) 也有直接延伸。在分离对的原址 $p$，对 $0<\tau<2/k$ 用 $p$ 作中心，向量为 $V_p$。对 $2/k<\tau<1$ 用两个实际中心分别读数，向量为各自 $a_i v_i$。其余各组用当前中心不变。这里把不同读数先限在这些开区间的任意紧子区间，故相应环带终究不交。确由 (Y32) 在前段两团相对 $r^\tau$ 合一，后段相对该半径完全分离，原证明的 Fatou 下界逐段成立。总质量仍为一，因为前段对同址一对的额外交叉贡献为
$(2/k)\sigma_i a_i a_j/(2A)$，恰补回 (Y10) 的交叉项。于是临界分隔尺度本身没有额外的二次能量集中。

### 15　实现任意偶数分裂阶，并核对 (Y30) 的常数

取任意 $B>1+\sqrt3$，记 $S=1+B$。给定偶数 $k\ge4$。以下构造使 $\max\sigma/\min\sigma$ 任意接近 $B$，仅有两个相反方向双点循环，两循环共用一处接触，且满足定理 11。

**系数范围。** 先说明这类变系数确来自原问题。在 第十卷 (2)、(64) 中
$$
              \kappa_a=-a\mu_a'/4,\qquad
              0<\sigma_a\le\kappa_a/(\pi b).
$$
 DG6、DH 的 $\mu_a'\sim-\mu_a$ 及 $\mu_a\asymp\sqrt a e^{-a}$ 给 $\sigma_{a(h)}\to0$ 当 $h\downarrow h_c$。在允许的开场区间，选小的正则值 $s_0$ 使得 $B s_0$ 也在值域。可从 $h_c$ 一侧向上取第一次达到 $B s_0$ 的点 $h_B$，再取此前最后一次达到 $s_0$ 的点 $h_1$。由光滑性及正则性，在 $h_1$ 附近可光滑反解，$(h_1,h_B)$ 上的系数严格介于这两个值之间。记 $\varsigma=\sigma/s_0$。在平坦环面取下述 $h_0$ 后令 $g_0=a(h_0)^2 k_0$，便符合 (51)，$\psi$ 最后按命题 5 实现。

**三个工作盘。** 取互不相交的三盘，中心 $x,y_+,y_-$。置
$$
 v_\pm=(\sqrt3/2,\pm1/2),\qquad Y_\pm=-S v_\pm .
$$
希望 $w(x)=0$、$\varsigma(x)=1$，$w(y_\pm)=Y_\pm$、$\varsigma(y_\pm)=B$。先在 $x$ 的局部坐标 $(X,Y)$ 中设
$$
 \psi=-Y^2/\sqrt3,\quad w=(2Y/\sqrt3,0),\qquad
 F(Y)=\sqrt{(S+Y)^2+Y^2/3},\qquad
 \varsigma=F(Y)-B+X^2+Y^k .                                      \tag{Y34}
$$
两向都恰有 $|w-Y_\pm|=F(Y)$。故局部满足 $|w-Y_\pm|\le\varsigma+B$，且仅中心取等。半径可取任意小，在 $h_1$ 附近反解 $\varsigma$。可在这个盘内先把 $\varsigma$ 平滑上提至一固定略大于一的常数，再沿 $h_0$ 从相应逆像光滑过渡到 $h_B$。具体地，取 $\bar h$ 略高于 $h_1$ 且在反解区间内，则 $[\bar h,h_B]$ 上 $\varsigma$ 最小值严格大于一。盘足够小时先在反解区间用截断将 (Y34) 的系数凸组合到 $\varsigma(\bar h)$，只会升高，在此段保持原 $\psi$。再过渡到 $h_B$ 并光滑截断 $\psi$，这两步中 $w$ 一致为盘半径阶，故严格不等式仍成立。这样整个低值盘有 $|w|$ 任意小、$\varsigma\ge1-o(1)$、$\varsigma\le B$，并且上述两向仅中心取等。其余各处置 $\varsigma=B$。

在两高值盘以自身中心为原点，分别取
$$
 \psi_\pm(z)=(-JY_\pm\cdot z)\,H(|z|),\qquad
 H(\rho)=(1+\rho^2)^{-\eta}\chi_0(\rho/R_0).
$$
$\chi_0$ 为第 9 节的光滑截断，取非增。先取小 $\eta>0$ 再取很大 $R_0$，使截断段 $(1+\rho^2)^{-\eta}<\eta$。最后同第 9 节缩入各盘，保持梯度值域不变。三个局部函数相加就是 $\psi$。对每个高值盘所产生的 $w'$，有
$$
 |w'-H Y_\pm|\le C_{18}\eta S,\qquad
 |w'-Y_\pm|\le C_{19}(1-H)S,\qquad
 (Y_\pm-w')\cdot Y_\pm\ge (1-H) S^2 .
$$
前两式因为 $|\rho H'|\le C_{18}\eta$ 且 $|\rho H'|\le C_{20}(1-H)$，未截断部分由 $1-(1+\rho^2)^{-\eta}\ge\eta(1+\rho^2)^{-\eta}\log(1+\rho^2)$ 得到。第三式来自径向微分沿原方向的投影是非正修正。于是对所有充分小的低盘向量 $W$，
$$
                  |w'-W|\le |Y_\pm-W|
$$
且只在高盘心取等。确当 $1-H$ 小时，比较平方，正的一次项 $2(Y_\pm-W)\cdot(Y_\pm-w')$ 控制二次误差 $|Y_\pm-w'|^2$。当 $1-H$ 离零时用第一式，先把 $\eta$ 取小再取低盘足够小。

**全局阈值。** 对 $w,\varsigma$ 用 (Y3)。两低点的差任意小，高低配对已证至多一且仅指定两对取等。所有高值向量任意靠近两线段 $[0,Y_\pm]$，含盘外的零。两高值之差至多 $S+o(1)<2B$，因为三角形 $0,Y_+,Y_-$ 等边。三点分子模对各变量分别凸，把每一高值向量换到端点求上界，把低值向量置零只差 $o(1)$。无高值者分子 $o(1)$。仅一个高值者分子至多 $S+o(1)< B+2-o(1)$。至少两个高值者分子至多 $\sqrt3 S+o(1)$。最后一个界可直接列出端点，两个相同则模至多 $S$，三者不同则模至多 $\sqrt3 S$。由 $B>1+\sqrt3$ 有 $\sqrt3 S<1+2B$，三点比均严格小于一。故原 $m=1/s_0$，恰有两个临界循环，首方向 $v_+,v_-$ 相隔 $60^\circ$，对应同一格角。令 $B$ 从上方靠近 $1+\sqrt3$，再缩小低值盘，证得 (Y30) 的常数不能提高。

**分支角阶及分裂。** 在高盘心，$Dw=0$ 且沿指定方向的负投影有正定 Hessian，直接展开 $H(\rho)=1-\eta\rho^2+O(\rho^4)$ 即知。极小分支固定。在低盘心，两个方向的 Hessian 都是 $\operatorname{diag}(2,1/(3S))$，并有 $\nabla\varsigma=(0,1)$。对一对高低标号，把高点置于盘心，角度转 $h$，两点的缺口和为
$$
       X^2+Y^k+F(Y)\{1-\cos(h-\gamma_\pm(Y))\},
$$
其中 $\gamma_\pm(Y)$ 是从 $v_\pm$ 到 $w(X,Y)-Y_\pm$ 的有向角。$\gamma_\pm(0)=0$ 且 $\gamma_\pm'(0)=\mp1/(\sqrt3 S)$。取 $Y=\gamma_\pm^{-1}(h)$ 得上界，而极小者必有 $|h-\gamma_\pm(Y)|=O(|h|^{k/2})=o(|h|)$。故
$$
          \Gamma_\pm(h)\sim (\sqrt3 S)^k |h|^k .
$$
记两权为 $\beta_\pm$，$\beta_++\beta_-=1/(s_0 S)$。由 (Y10)
$$
 A(\theta,\beta)=\frac{s_0 S}2(\beta_+^2+\beta_-^2)
                                  +\frac{s_0}{k}\beta_+\beta_- .
$$
唯一最小为 $\beta_+=\beta_-=a'=1/(2s_0 S)$，$A=s_0(a')^2(S+1/k)$。因而 (Y32) 用
$C_{\rm sep}=s_0(a')^2$、$\Gamma_{\rm sep}=2a'(\sqrt3 S)^k$，在原同址处给出两团中心距
$$
                         (2\sqrt3 S\,\omega+o(1))\,r^{2/k}.
$$
这一距离超过各自剖面的 $r$ 尺度，且指数可指定为任意 $2/k$，$k\ge4$ 为偶数。

### 16　适用范围

本稿的微观输入是 第十卷 的临界比值极限及下界构造。没有假设真实极小网中只有单位荷对，没有给 (Y23)、(Y25) 的全部非六度点数上界。剖面收敛是测度和二阶矩的结论，不能排除小质量远尾。空间 Hessian 退化时，(Y5) 仍成立，(Y22) 给出一类可算的孤立接触，一般退化集合不归入 (Y11)。在 (S) 下 (Y10) 包括任意角阶和同址退化，常数项则分别按定理 6、8、11 的附加条件使用。例如同址分离且所有正权角缺口都平坦时，不在这三个常数项结论内。
