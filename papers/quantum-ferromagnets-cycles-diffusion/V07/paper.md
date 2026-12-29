##### 二　投影试探向量

设 $0< a<1$，$I^a(v)<\infty$。存在该精确粒数扇区内的归一向量 $\chi_R$ 使
$$
  R^{-1}\langle H_R\rangle_{\chi_R}\to I(v),\qquad
  \nu_R[|\chi_R\rangle\langle\chi_R|]\Rightarrow
   \frac1{2\pi}\int_0^{2\pi}\delta_{\mathcal R_\theta v}\,d\theta.
 \tag{Cx2}
$$
取 (Sl11) 的 $n_x$，令 $p_x=(1+n_x^3)/2$，$p=(1+v_3)/2$。有
$N^{-1}\sum p_x(1-p_x)\to\int p(1-p)>0$。前一收敛可按 (Sl11) 的强逼近，正性因若 $p$ 几乎处处只取零一，则 $p^2=p$ 的弱梯度给 $\nabla p=0$，与 $0< a<1$ 矛盾。


把每个自旋子的正坐标乘 $e^{s/2}$ 再归一化，正色概率变成
$$
 p_x(s)=\frac{e^s p_x}{1+(e^s-1)p_x}.
$$
在零点附近，平均的一阶导数一致有正下界。因此有 $s_R\to0$ 使 $\sum p_x(s_R)=k_R$。球面上的此变换与恒等在 $C^1$ 意义趋近，其公式是第三坐标变成 $2p_x(s)-1$，两个横向坐标均乘 $e^{s/2}/(1+(e^s-1)p_x)$。对弦长的 Lipschitz 常数亦为 $1+o(1)$，因为与恒等的差在球面切向导数为 $o(1)$，球面短弧与弦长之比有界。变换后 (Sl11) 的结论保持。以下用 $\psi$、$p_x$ 指调整后的相干乘积和参数，令 $\chi_R=P_{k_R}\psi/\|P_{k_R}\psi\|$。

令独立 $B_x$ 为相应 Bernoulli 变量，$S=\sum B_x$，$s_N^2=\sum p_x(1-p_x)\asymp N$。对任意固定整数 $b$，
$$
 \Pr\Big\{\sum_{x\notin A}B_x=k_R-j\Big\}
   =\frac{1+o(1)}{\sqrt{2\pi}s_N}
   \quad (|A|\le b,\ 0\le j\le b),                            \tag{Cx3}
$$
对集合与整数一致。确实，中心化特征函数对 $|t|\le\pi$ 的模至多
$\exp[-2(s_N^2-b)\sin^2(t/2)]$。置 $t=z/s_N$ 后其对数在有界 $z$ 上为 $-z^2/2+o(1)$，误差由 $O(N|t|^3+b t^2)$ 控制。被删除项改变的中心差为 $O(b)$。Fourier 反演及高斯支配得式。

双站缺陷 $h_{xy}$ 只作用于一正一负的单重态通道。因此**逐键乘性地**有
$$
 \langle h_{xy}\rangle_{\chi_R}
 =\langle h_{xy}\rangle_\psi\,
   \frac{\Pr\{\sum_{z\notin\{x,y\}}B_z=k_R-1\}}{\Pr\{S=k_R\}}.
 \tag{Cx4}
$$
此比值为 $1+o(1)$，故全能量的上极限如 (Cx2)。仅用局部边缘的加性 $o(1)$ 不够。


对任一固定 $b$，$\chi_R$ 的至多 $b$ 站边缘按局部正色数分块，不同正色数间元为零。各对角块等于 $\psi$ 的相应块乘 (Cx3) 的概率与 $\Pr(S=k_R)$ 之比，$j$ 为该块正色数。不乘比值时，留下这些块正好是把 $\psi$ 的密度矩阵作绕轴群平均后取边缘。故两种边缘在迹范数下相差 $o(1)$，对站集一致。对 $Y_R$ 的有限检验组逐固定阶展开矩，用上述比较，再用各旋转后的乘积态方差 $O(1/N)$，得 (Cx2) 的分布收敛。因读数有界，矩确定分布。由 (Va1) 得能量下极限。若 $a=0$ 或 $1$，唯一可能的有限代价目标是相应常数极向。取等幅的 $k_R$ 正色基向量和再归一化，能量为零，分布集中由 (Va1) 及平面约束即得。

##### 三　由整条旋转轨道恢复一个开集

首先，
$$
 1\le Z_{R,k}:=\operatorname{Tr}(P_k e^{-\beta H_R})\le Z_R(\beta).
$$
左边由刚才的全对称向量给出。于是 $\rho_{R,k}$ 对全测量事件的概率至多为无条件态概率的 $e^{o(\beta R)}$ 倍。再由 (Sp1)，若 $\int Y_R^3$ 偏离 $2a-1$ 任一固定正量则有 $e^{-cN}$ 界。闭集相交收紧给上界。


对开集 $U$ 中的目标 $v$，取由有限连续读数和严格容差指定的柱集 $C$，使 $v\in C\subset U$。以同一中心、半容差得 $C'$。存在有限多个角度 $\theta_i$ 使 $B=\bigcup_i\mathcal R_{\theta_i} C'$ 包含整条轨道，由紧性即可。旋转测试的坐标按相应逆变换理解，可把柱集先定义在所有向量测度上，再限制到旋转不变的弱紧球中。试探向量在此事件的概率趋一。用 (Ht6) 下界的同一投影论证，但用
$P=P_{k_R}1_{\{H_R\le (I(v)+\delta)R\}}$，得到
$$
 \liminf_R(\beta R)^{-1}\log\Pr_{\rho_{R,k_R}}(B)\ge-I(v).
$$
另一方面，按酉旋转不变性并以 (Sp1) 比较每个旋转后的测量和原测量，
$\Pr_{\rho_{R,k_R}}(\mathcal R_{\theta_i}C')\le
 \Pr_{\rho_{R,k_R}}(C)+C_0 e^{-cN}$，因为第一阶效应矩匹配且留有半个容差。有限并界及 $\beta R=o(N)$ 给 $U$ 的所需下界。这避免了假定有限结果测量在各角度具有逐点协变性。最后按 (Sp3) 压缩到第三轴，并用 (Sl1) 的圈表示得着色结论。


##### 四　守恒扇区的静态变分

在更宽的 (Va2) 下，限制在 $P_{k_R}$ 内的态的全部有界归一化能量极限分布，恰为绕轴不变、$\int I^a\,d\nu<\infty$ 的分布。极限代价仍是 $\int I^a\,d\nu$，在 $\rho_{R,k_R}$ 上的相对熵同理。下界按 (Va1)–(Va3) 及扇区配分界，恢复列先取有限混合近似 $\nu$ 再分别作绕轴平均，由 (Cx2) 实现每个平均。于是对 (Va4) 的扰动压到 $P_{k_R}$ 取指数并取扇区迹，分母改用 $Z_{R,k_R}$，右端改为
$$
 \max_v\left\{\frac1{2\pi}\int F(\mathcal R_\theta v)d\theta-I^a(v)\right\}.
 \tag{Cx5}
$$
一般 $F$ 下这与 (Cx1) 的切口指数压力不同。比如取 $a=1/2$，$F(v)=\int v_1$，前者为零而后者为一，由常数横向剖面达到。

#### 第 6 章　热背景占优时的取向大偏差与全键流变分

##### 一　低温窗口的扩大

**定理。** 在 (Sl1)–(Sl3) 的三维周期盒设定下，将 (Ht5) 放宽至
$$
                  (R\log R)^{10/17}\ll\beta\ll R^2 .             \tag{Tc1}
$$
则 (Ht6)、(Ht7) 对所有 (Sl2) 的观测同时适用，即任取一种这类测量均得同一全剖面大偏差原理。率函数不需加入拓扑奇点的联线费用。此结论无球面律或低温展开的前置条件。

在 $R^2\beta^{-5/2}$ 不趋零的部分，(Ht1) 的热迹误差不足以和大偏差代价比较。以下改用态相对熵，允许背景比 $R$ 大的热能。两个步骤分别控制定向纹理的局部旋转和即使在周期盒上也可能没有全局光滑标架的情形。前者通过每条近邻键都可独立选取的扭角进行变分，后者在几乎完全极化的参考态上使用随机球极点。

只需证明 (Tc1) 中 $\beta\le R$ 的部分，另一区间已由 (Ht5)–(Ht6) 覆盖。记
$$
 L=R\log R,\quad l=\lfloor L^{8/17}\rfloor,\quad
 \delta=L^{-9/34},\quad e_* =L^{-25/17}.
$$
注意 $R l e_*\le 1/\log R$ 及 $R\delta\sqrt{e_*}=1/\log R$。

##### 二　扭转和惩罚的提升空间

以下既可取物理单站 $\mathbb C^2$，也可取 (Sl6) 中的等距提升空间 $\mathcal H$，物理子空间投影为 $\Pi$，其维数二。把物理 $\sigma$ 和 $S=\sigma/2$ 在正交补上补零。交换作用于整个单站空间。写
$$
 M=\sum_x(I-\Pi_x),\quad a=4\log R,\qquad
 \widehat\rho =\widehat Z^{-1}\exp(-\beta H_R-a M).
$$
当单站为物理空间时 $M=0$，$\widehat\rho=\rho_R$。记 $g=\dim\mathcal H-2$。有
$$
 0\le\log\widehat Z-\log Z_R(\beta)\le Ng e^{-a}/2 .             \tag{Tc2}
$$
对正向键 $b=(i,j)$，$j=i+e_k$，任取实向量 $A_b$，把该键的交换替为
$$
 P_b(A_b)=e^{{\rm i} A_b\cdot(S_i-S_j)}P_b .
$$
该矩阵为自伴酉，仍与 $M$ 对易。记相应的能量为 $H_R(A)$，配分函数为 $\widehat Z(A)$。则
$$
                         \widehat Z(A)\le\widehat Z .           \tag{Tc3}
$$
为证两式，将热指数按每键率 $1/2$ 的 Poisson 交换展开，$e^{-aM}$ 置于切口。长度为 $d$ 周的每个圈贡献物理二维旋转乘积的迹加 $g e^{-ad}$，模不超过 $2+g e^{-ad}$，在零扭角取等。每图至多有 $N$ 个圈，物理热迹的每圈权恰为二，逐图比较即得。

这里 $M$ 是全空间中落入各站正交补的总次数。交换只重排这些投影，局部旋转在正交补上为恒等，故惩罚在有扭角时仍可置于切口。若 $\widehat\rho(A)$ 是带扭角的归一态，则
$$
 \mathcal D_\tau=D(\tau\Vert\widehat\rho(A))
      +\beta\langle H_R-H_R(A)\rangle_\tau
      +\log\widehat Z-\log\widehat Z(A).
$$
以下只从后两项中的能量差提取下界。

对任一态 $\tau$，记 $\mathcal D_\tau=D(\tau\Vert\widehat\rho)$，
$J_b=\frac{{\rm i}}2(S_i-S_j)P_b$，$j_b=\langle J_b\rangle_\tau$。$J_b$ 自伴，在双站物理空间为 $S_i\times S_j$。由 Gibbs 变分和 (Tc3)，
$$
 \begin{aligned}
 \mathcal D_\tau/\beta
 &\ge\langle H_R-H_R(A)\rangle_\tau\\
 &=\sum_b\left\{A_b\cdot j_b
    -\tfrac14\langle(A_b\cdot(S_i-S_j))^2 P_b\rangle_\tau
    +O(|A_b|^3)\right\}.
 \end{aligned}                                                   \tag{Tc4}
$$
余项在 $|A_b|\le1$ 上一致。取 $A_b$ 为 $j_b$ 的充分小正常数倍，得
$$
                     \sum_b |j_b|^2\le C\mathcal D_\tau/\beta .
                                                                    \tag{Tc5}
$$

对单位轴 $n$，置 $m_i=\langle\sigma_i\rangle_\tau$，
$q_i(n)=1-n\cdot m_i$，$q_b(n)=q_i(n)+q_j(n)$，$h_b^\tau=\langle h_b\rangle_\tau$。有
$$
 \begin{aligned}
 |j_b-\tfrac14 n\times(m_j-m_i)|+|n\cdot(m_j-m_i)|
     &\le C\sqrt{h_b^\tau q_b(n)},\\
 \langle(A_b\cdot(S_i-S_j))^2 P_b\rangle_\tau
     &\le |A_b|^2\big(\tfrac12+C\sqrt{q_b(n)}\big).
 \end{aligned}                                                   \tag{Tc6}
$$
第一行对应的两个算符均在交换下变号，且消灭物理双站沿 $n$ 同时向上的向量。对 $J_b$ 只需在物理子空间中取 $n=e_3$ 直接计算。故只需取反对称空间和剔除双上向量后的对称空间之间的矩阵元，前者的概率为 $h_b^\tau$，后者至多 $q_b(n)$。用态的 Cauchy 不等式得第一行。第二行在双上向量的值是 $(|A_b|^2-|A_b\cdot n|^2)/2$，用同一补空间概率作误差界即可。

##### 三　有热背景的条件化

先从闭集上界所需的局部陈述出发。若沿一列 $R$ 对某个剖面 $v$ 的每个弱邻域 $U$ 都有
$$
 \liminf_R(\beta R)^{-1}\log\Pr_{\rho_R}\{Y_R\in U\}\ge -s,
                   \qquad 0\le s<\infty,                        \tag{Tc7}
$$
则可在提升空间构造态 $\tau$ 满足
$$
 \mathcal D_\tau\le (s+o(1))\beta R,\qquad
 N^{-1}\langle M\rangle_\tau=o(\delta^2),\qquad
 \left\langle\left(
 N^{-1}\sum_i f(i/R)\cdot\sigma_i-\langle f,v\rangle
 \right)^2\right\rangle_\tau\longrightarrow 0                     \tag{Tc8}
$$
对所有固定连续实向量检验 $f$ 成立。

具体说，把 $\rho_R$ 等距嵌入后记为 $\rho^0$。取 (Sl6) 所用的标签乘子 $W$，$\Phi$ 取前 $k$ 个光滑检验读数与目标的最大偏差的负值，令 $t=R^{-4/5}$。置 $p=\operatorname{Tr}\rho^0 W^2$ 和 $\tau=W\rho^0 W/p$。对固定 $k$，$0< W\le I$。在偏差小于 $\epsilon$ 的邻域上 $p$ 直接下估只给 $2Nt\epsilon$ 的对数损失，故这里改取
$$
     \Phi=-\big(\text{最大偏差}-1/(2k)\big)_+ .
$$
这样 $-\log p\le (s+o_k(1))\beta R$，其中误差对固定 $k$ 随 $R$ 趋零，且在 $\tau$ 中偏差大于 $1/k$ 的概率至多 $p^{-1}e^{-Nt/k}\to0$，因 $Nt/(\beta R)\to\infty$。

矩阵 $\tau'=(\rho^0)^{1/2}W^2(\rho^0)^{1/2}/p$ 与 $\tau$ 等谱，且 $\tau'\le\rho^0/p$。在物理支撑内用对数单调性给
$$
 \operatorname{Tr}\tau\log\tau
 \le -\beta\langle H_R\rangle_{\tau'}-\log Z_R(\beta)-\log p .
$$
对数单调性也可由正逆序和对数的积分式直接得出。按 $\rho^0$ 的物理能量本征向量展开，用 (Sl6) 并以其各自的 $\|W\Psi\|^2$ 重权，得
$$
 \langle H_R\rangle_\tau-\langle H_R\rangle_{\tau'}\le C_k Rt^2,
 \qquad \sup_i\langle I-\Pi_i\rangle_\tau\le C_k t^2 .
$$
从而 $\mathcal D_\tau\le-\log p+C_k(\beta Rt^2+aNt^2)+Ng e^{-a}/2$。由 (Tc1)，附加项为 $o(\beta R)$，又有 $t^2=o(\delta^2)$。对标签读数的一、二矩，每次只涉及至多两站，压回这两站的物理空间给 $O_k(t)$ 的误差。异站压缩后正是 $\sigma_i,\sigma_j$，同站另损失 $O_k(N^{-1})$。对可数稠密检验组取充分慢的 $k\to\infty$，再用一致逼近即得 (Tc8)。

下文也用未作条件化的 $\tau=\rho_R$，此时只取物理空间。对这两种起始态，由 (Tc2)、(Ht1) 和 Gibbs 变分，以 $\beta/2$ 且同一惩罚代入，得
$$
 e_0:=N^{-1}\langle H_R\rangle_\tau
 \le C\left(\frac{\mathcal D_\tau+\log(N+1)+Ng e^{-a}}{\beta N}
                    +\beta^{-5/2}\right)=o(e_*).                \tag{Tc9}
$$

##### 四　低损耗分块测量

把每一方向分成长度在 $[l,2l]$ 的整数段，得到 $K\le C N/l^3$ 个长方块 $B$。写
$M_B^\alpha=|B|^{-1}\sum_{i\in B}\sigma_i^\alpha$，
$\alpha=1,2,3$。在各块对三轴依次作分辨率 $\delta$ 的测量。具体取
$$
 f_j(u)=\begin{cases}
 \cos\big(\pi(u-j\delta)/(2\delta)\big),&|u-j\delta|\le\delta,\\
 0,&\text{其余}.
 \end{cases}
$$
保留支撑与 $[-1,1]$ 相交的全部整数 $j$。则
$\sum_j f_j^2=1$，
$\sum_j|f_j(u)-f_j(v)|^2\le C\delta^{-2}|u-v|^2$。
一次测量将 $\xi$ 分为未归一矩阵 $f_j(M_B^\alpha)\xi f_j(M_B^\alpha)$，结果记为 $j\delta$。以 $\zeta$ 记全部结果，$\tau_\zeta$ 为归一条件态，$\mathbb E$ 按其实际概率。

有如下估计，记 $E_\zeta=\langle H_R\rangle_{\tau_\zeta}$，
$D_\zeta=\mathcal D_{\tau_\zeta}$，
$e=\mathbb E E_\zeta/N$，
$q_B=\sum_{i\in B}q_i(n_B)$，其中 $n_B$ 取使 $q_B$ 最小的单位向量，块和为零时任取。此处 $q_i,m_i,j_b$ 均在 $\tau_\zeta$ 计算。则
$$
 \begin{aligned}
 e &\le e_0+C l^{-7}\delta^{-2}=o(e_*),\\
 \mathbb E D_\zeta
    &\le\mathcal D_\tau+C\beta N l^{-7}\delta^{-2}
                    +C K\log(2/\delta)
      =\mathcal D_\tau+o(\beta R/\log R),\\
 Q:=N^{-1}\mathbb E\sum_B q_B
    &\le C\big(l^2 e+\delta^2+l^{-6}\delta^{-2}
                   +N^{-1}\langle M\rangle_\tau\big)
     =O(\delta^2).
 \end{aligned}                                                     \tag{Tc10}
$$
证明第一行。块内交换与每个测量矩阵对易。对跨块键，置 $F=M_B^\alpha$，$P=P_b$，$F'=PFP$。$F,F'$ 对易且差的范数至多 $2/|B|$。故
$$
 P-\sum_j f_j(F) P f_j(F)
       =\tfrac12\sum_j(f_j(F)-f_j(F'))^2 P
$$
的范数为 $O(l^{-6}\delta^{-2})$。每跨块键只遇六次相邻测量，跨块键数 $O(N/l)$。每次求的是未记录结果的平均能量改动，故各步相加即可。$M$ 的期望不变。将全部测量矩阵按次序连乘，携带记录的映射为等距，删去不同记录间的非对角块是酉共轭的平均，熵不减。因此平均条件熵至少为原熵减去结果的 Shannon 熵。后者至多 $3K\log(C/\delta)$，得第二行。所用尺度给 $R^2l^{-7}\delta^{-2}=O(R^2 L^{-47/17})$，
$R^2l^{-3}\log R/\beta=o(1/\log R)$。

第三行先估计在条件态中的块方差。测完某轴，其块读数偏离记录的态均方根至多 $\delta$。随后同块另一轴测量 $F$ 带来的合并均方根增量至多 $C l^{-3}\delta^{-1}$。事实上将这一轴改为第三轴，在物理子空间与正交补上，任一另轴的块分量可拆成两个范数有界的升降和，分别使 $F$ 谱值移动 $\pm2/|B|$（补空间上的自旋为零）。因此对前一读数 $X$，
$$
 \sum_j [X,f_j(F)]^*[X,f_j(F)]\le C l^{-6}\delta^{-2}I .
$$
不同升降项用两倍平方和上界。将 $(X-\text{记录})f_j(F)$ 交换次序，在所有未归一记录分量的平方和范数内取三角不等式即得。其他块不造成增量。这个论证对任何
$X=N^{-1}\sum_i f(i/R)\cdot\sigma_i$
同样给出所有测量后的总均根增量至多
$C_f l^{-3}\delta^{-1}$，因为每块的升降和范数至多 $C_f |B|/N$。特别在 (Tc8) 情形，条件均值对各固定检验仍依概率趋于目标。

对任意块，
$$
 \sum_\alpha (M_B^\alpha)^2
 \ge I-\frac4{|B|^2}\sum_{i,j\in B}h_{ij}
       -\frac2{|B|}\sum_{i\in B}(I-\Pi_i).
$$
在每对不同站的物理子空间按 (Sl1) 等号，在有正交补的扇区用交换能量非负，在对角站直接用 $\sigma_i^2=3\Pi_i$。路径比较 (Ht2) 的上界对提升空间依旧成立，由 (Sl7) 即见。取态均值扣去三项方差，且令
$\bar m_B=|B|^{-1}\sum_{i\in B}m_i$，
则 $q_B/|B|=1-|\bar m_B|\le1-|\bar m_B|^2$，结合块方差界求和得到 (Tc10)。

同一个 $n_B$ 可用于块的固定倍邻域 $B^+$。确实
$$
 q_j(n)\le 2q_i(n)+16 h_{ij}^{\tau_\zeta}
$$
由用 $(I-n\cdot\sigma_i)^{1/2}P_{ij}$ 计算左侧、拆分 $P_{ij}=I+(P_{ij}-I)$ 后取两倍平方和得到。在 $i\in B$ 内平均，$j\in B^+$ 求和，用 (Sl7) 的长方体比较和邻域重叠有界，得
$$
 Q^+:= N^{-1}\mathbb E\sum_B\sum_{j\in B^+} q_j(n_B)
                 \le C(Q+l^2 e)=O(\delta^2).                   \tag{Tc11}
$$

##### 五　紧性与锐代价

给定记录，先将 $m_i$ 延拓为边长一的格胞上的常向量，卷积半径 $l$ 的非负光滑单位质量核，得边长 $R$ 环面上的 $\widetilde m(z)$。在单位环面上令 $u(y)=\widetilde m(Ry)$。取 $n(y)=n_B$，$Ry$ 落在 $B$ 的格胞并集时使用该轴。显然 $|u|\le1$，且
$$
       \mathbb E\int (1-|u|)\le\mathbb E\int (1-n\cdot u)
            \le C Q^+ .                                      \tag{Tc12}
$$
卷积核至多 $C l^{-3}$ 且积分一，可取 $B^+$ 含其作用域和所有邻站。条件态均值与 $u$ 在连续剖面检验下之差一致趋零，由 $l/R\to0$。

对第 $k$ 方向，将卷积核在格胞 $i$ 到 $i+e_k$ 的公共面上积分，所得权记为 $w_b(z)$。它满足
$$
 \partial_k u(y)=R\sum_{b\parallel k} w_b(Ry)(m_{i+e_k}-m_i),
 \quad \int_{\mathbb T_R^3} w_b(z)\,dz=1,\quad
 \sum_{b\parallel k}w_b(z)=1+O(l^{-1}).
$$
第一式为分段常值函数的分布导数，末式为和体积积分比较的黎曼和误差。写 $G_k(y)=R\sum_{b\parallel k}w_b(Ry)j_b$。由 (Tc6) 得
$$
 \begin{aligned}
      \partial_k u&=-4 n\times G_k+r_k,\\
 \mathbb E\|G\|_2^2 &\le C\mathbb E D_\zeta/(\beta R),\\
 \mathbb E\|r\|_1 &\le C R\sqrt{e Q^+}=o(1/\log R).
 \end{aligned}                                                  \tag{Tc13}
$$
对 $G$ 用 (Tc5) 和权的两式归一化。对 $r$ 在记录、$y$ 和权选择的边上用 Cauchy 不等式，其中 $h_b$ 的均值之和按第一种归一给 $e$，$q_b(n(y))$ 的均值由 (Tc11) 及 $w_b\le C l^{-3}$ 控制。

给定 $s$ 满足 (Tc7) 和任意 $\epsilon>0$，由 (Tc8)–(Tc13) 可取一列记录，使 $D_\zeta/(\beta R)\le s+\epsilon$，$\|r\|_1\to0$，(Tc11) 中去掉记录期望的量趋零，$u$ 对连续检验弱趋 $v$。确实 $D_\zeta$ 非负，第一项以有正下界的概率成立，其余在可数稠密检验上沿对角列以趋一概率成立。在所选记录上 (Tc5) 仍给 $\|G\|_2\le C_{s,\epsilon}$。故 $\|\nabla u\|_1$ 有界。互距 $d$ 的平移在 $L^1$ 内之差至多 $C d$，用细网格的格胞平均逼近得 $L^1$ 预紧。由 $|u|\le1$、(Tc12) 的逐记录界，任一极限都为单位长度的 $v$。

为保留锐常数，给定光滑实向量测试组 $\psi_k$。对每条 $b\parallel k$ 独立地按概率 $w_b(z)\,dz$ 取 $z_b$，在 (Tc4) 使用
$$
 A_b=\frac4R n(z_b/R)\times\psi_k(z_b/R).
$$
该式允许对全体键任意选角，故可在取角后再平均不等式。线性项平均除以 $R$ 为 $\sum_k\int\psi_k\cdot(\partial_k u-r_k)$。二次项用 (Tc6) 的逐轴界，其中 $\sum_b\mathbb E_{z_b}|A_b|^2/(8R)\le (2+O(l^{-1}))\sum_k\|\psi_k\|_2^2$。含 $\sqrt{q_b}$ 的误差除以 $R$ 在所选记录上趋零，由 (Tc11) 的逐记录量趋零及权的归一化可见，三阶项除以 $R$ 为 $O_\psi(R^{-1})$。故
$$
 s+\epsilon\ge-\sum_k\int v\cdot\partial_k\psi_k
                       -2\sum_k\int|\psi_k|^2 .                 \tag{Tc14}
$$
对所有平滑测试取上确界，得到 $v\in H^1$ 且 $I(v)\le s+\epsilon$，再令 $\epsilon\downarrow0$。若 (Ht6) 闭集上界失败，就在致错子列上取给定闭事件的剖面条件分布的弱极限。其支撑中任一点均满足 (Tc7)，其中 $s$ 严格小于该闭集的率下确界，矛盾。

##### 六　提取几乎完全极化的低成本态

取未作条件化的物理态 $\tau=\rho_R$，因 $\mathcal D_\tau=0$，(Tc10) 和 (Tc13) 给
$$
 \mathbb E\left[\frac{D_\zeta}{\beta R}
      +\|G\|_2^2+\|r\|_1+\int(1-|u|)\right]=o(1/\log R).
$$
选取使方括号内同样小的记录。对任一单位环面的平移 $w$，沿中心代表的线段积分 (Tc13)。位移差长至多二，故其平方受常数乘沿线 $|G|^2$ 的积分加沿线 $|r|$ 的积分控制。具体地 $d\le2$ 且 $d\le a+b$ 时有 $d^2\le2a^2+4b$，取 $a$ 为第一项的线积分上界。对出发点与平移平均得
$$
 \int |u-\bar u|^2\le C(\|G\|_2^2+\|r\|_1)=o(1/\log R),
 \qquad \bar u=N^{-1}\sum_i m_i .
$$
于是 $1-|\bar u|=o(1/\log R)$，由 $1-|\bar u|^2=\int(1-|u|^2)+\int|u-\bar u|^2$ 即见。

将此态整体旋至 $\bar u$ 指向第三轴。再对平移、绕第三轴的共同旋转及第三轴标准基下的复共轭作平均，得态 $\gamma_R$。各操作保留 Gibbs 参考态，熵凹性给
$$
 D(\gamma_R\Vert\rho_R)=o(\beta R),\qquad
 q_0:=1-\langle\sigma_i^3\rangle_{\gamma_R}
                  =o(1/\log R)\quad\text{对每站}.              \tag{Tc15}
$$
对每对不同站 $i,j$，$\langle S_i^\alpha S_j^\nu\rangle_{\gamma_R}$ 的矩阵为
$\operatorname{diag}(c_{ij},c_{ij},d_{ij})$。对角项满足
$$
 |c_{ij}|+|d_{ij}-1/4|\le Cq_0,                                 \tag{Tc16}
$$
因轴向旋转平均使双上向量与其他荷扇区之间无矩阵元，其余子空间概率至多 $q_0$。这里既不把零场 Gibbs 态看成纯相，也不要求有限体积的低温磁化误差展开。

##### 七　随机标架与反向概率界

给定 (Sl3) 有限的 $v$，取 (Sl11) 的离散单位向量 $n_i$。以下同时需要
$\sum_b|n_i-n_j|^2=O_v(R)$ 和精确的上极限。存在旋转 $U_i\in{\rm SO}(3)$，使
$$
 U_i e_3=n_i,\qquad
             \sum_b\|U_i-U_j\|_{\rm HS}^2=O_v(R\log R).          \tag{Tc17}
$$
为证之，均匀取 $p\in S^2$，在各点 $n$ 的切平面中将 $p$ 投影并单位化为 $a_p(n)$。以
$(a_p(n),n\times a_p(n),n)$ 为三列，几乎处处对所有格点都定义。两个向量 $n,n'$ 的距离为 $d$ 时，投影差至多 $2d$，故单位化差至多
$C\min(1,d/\sqrt{1-|p\cdot n|^2})$，第二、第三列之差也受这一上界控制。因 $p\cdot n$ 在 $[-1,1]$ 上均匀，矩阵差平方均值至多 $C d^2(1+\log_+(1/d))$，$d=0$ 取零。分开 $d\ge R^{-1}$ 与更小的键，后一组每键至多 $C R^{-2}(1+\log R)$，前一组用已知平方和。选一次 $p$ 即得 (Tc17)。该构造只逐站使用旋转，未假定 $v$ 有连续标架。

任取实现各站旋转的自旋半酉，张量积记为 $U$，使得 $U^*S_iU=U_i S_i$。令 $\chi_R=U\gamma_R U^*$，逐键考察旋转前后内积的差。写 $B=U_i^\top U_j$，由 (Tc16)，每键能量增量为
$$
 c_{ij}(2-B_{11}-B_{22})+d_{ij}(1-B_{33})
   =\tfrac18 |n_i-n_j|^2 +O(q_0\|U_i-U_j\|_{\rm HS}^2).
$$
这里 $1-B_{aa}\ge0$，三项之和为 $\|U_i-U_j\|_{\rm HS}^2/2$。等谱性、(Tc15) 和 (Tc17) 给
$$
   \limsup_R\frac{D(\chi_R\Vert\rho_R)}{\beta R}\le I(v).         \tag{Tc18}
$$
对 (Sl2) 任一固定连续检验，$\chi_R$ 的标签均值趋于目标，二阶矩也趋于目标平方。异站项由 (Tc16) 与 $\sigma=2S$ 直接展开，同站总损失 $O(N^{-1})$。故任何 $v$ 的开邻域 $U'$ 在试探态中的概率 $q$ 趋一，若在 Gibbs 态中的概率为 $p$，则
$q\log(1/p)\le D(\chi_R\Vert\rho_R)+\log2$。这可同 (Tx1) 末段对事件效应 $0\le E\le I$ 作指数测试，使用 $e^{uE}\le I+(e^u-1)E$。结合 (Tc18) 得 (Ht6) 开集下界。紧性再给 (Ht7)。

没有使用光滑球面值映射在 $H^1$ 中的强稠密性。随机标架能量所多付的对数由 (Tc15) 消去。若固定 $\beta$ 再令 $R\to\infty$，(Tc9) 所需的小误差即可能失败，本章未把 (Tc1) 外推到该次序。

##### 八　量子相对熵的进一步推论

若
$$
              \beta/(R\log R)^{10/17}\to\infty,                 \tag{Tc19}
$$
则 (Va3) 的相对熵下极限与恢复列、(Va4) 的真实静态非线性压力和近极大列描述全部成立。这里也可只处理 $\beta\le R$，其余用 (Va2)。(Va2) 范围中用到的能量和相对熵逐态等价不在本推论之内。

事实上，取任意连续实泛函 $F$，置 $B=\int e^{\beta R F}E(dY)$。对 (Sl2) 的测量等距提升，对数的压缩不等式给
$\log B\ge\beta R\mathcal Q_R(F)$。这是因为对正定矩阵先求逆再压缩所得不小于先压缩再求逆（用逆二次型的变分式即可），加正标量后积分。用 Gibbs 变分和 (C18) 中的迹指数不等式得
$$
 D(\tau_R\Vert\rho_R)
 \ge \operatorname{Tr}(\tau_R\log B)-\log\operatorname{Tr}(\rho_R B)
 \ge \beta R\int F\,d\nu_R[\tau_R]
           -\log\mathbb E_{\rho_R} e^{\beta R F}.
$$
按 (Ht7) 通过极限。对好率函数 $I$ 取连续非负的单调下逼近，可取弱紧球上距离 $d$ 对应的
$F_k(v)=\inf_w(I(w)+k d(v,w))$，由紧性及下半连续性趋于 $I$。每个 $\max(F_k-I)$ 为零，在常值单位场达到。单调收敛得 (Va3)。任意单点的恢复态已由 (Tc18) 给出，沿用 (Va1) 后的有限混合逼近和相对熵凸性即得一般恢复列。再照 (Va4) 的变分即可。

#### 第 7 章　逐尺度消去观测损耗与热背景

##### 一　结论和所需的余量

沿用 (Tc2)–(Tc8) 的交换、局部缺陷和参考态记号。以下把控制取向导数的必要条件从总能量稀少转为相对熵稀少。具体地，取
$$
          \sqrt R\ll\beta\le R^{3/5},\qquad d=\beta^{-5/2}.
                                                               \tag{Fl1}
$$
对 (Sl2) 的任一固定实验，(Ht6) 闭集上界仍成立，无额外对数条件。若进一步
$$
                         R\log R=o(\beta^2),                   \tag{Fl2}
$$
则由本章也得到 (Ht6) 的开集下界和 (Va3)–(Va4) 的全部结论。较大的 $\beta$ 已由 (Tc1)、(Tc19) 覆盖，对切口测量仍限于 $\beta=o(R^2)$。本章不借用前面的数值窗口证明 (Fl1) 内的结论。

取满足 (Tc7) 的局部事件，先以 (Tc8) 的惩罚嵌入构造条件态。改用 $t=R^{-9/10}$，则 $Nt/(\beta R)\to\infty$，$aNt^2/(\beta R)\to0$，其中 $a=4\log R$。对前 $k$ 个检验的常数，令 $k$ 增长充分慢，使局部惩罚投影期望的平均值为 $o(\beta^{-3/2})$。因 $\beta\le R^{3/5}$，这显然可行。该态或未作条件化的物理 Gibbs 态称为起始态。与 (Tc9) 同法，其每站平均能量至多 $C d$。以下的 $C$ 可依赖 (Tc7) 的 $s$。

仅在最细级将磁化导数换为自旋流会遇到另一个困难。读出又细又多的局部方向可能产生大于 $\beta R$ 的熵损失。我们的办法是只用**最粗记录**的相对熵作最后的变分。所有更细的记录先在相邻的两级之间相减，每个读数损失都乘以两级轴向差。最后给出可求和的误差界。


##### 二　测量和遗忘记录的精确通道

设粗尺度 $B=\lfloor\beta^{9/8}\rfloor$，依次取 $l=\lfloor B/2^k\rfloor$，到最后一个 $l\ge\sqrt\beta$ 为止。各尺度记为 $l_0,\ldots,l_m$。取
$$
                     \delta_l=l\sqrt d .
$$
第 $l$ 级将环面切成立方型长方块 $Q$，边长在 $[l,2l]$。不要求各级嵌套。对每块取权 $w_i$，常数倍扩大该块后覆盖其支撑，且
$$
 w_i\ge0,\quad \sum w_i=1,\quad
 \sup_i w_i\le C l^{-3},\quad |w_i-w_j|\le C l^{-4}
             \quad (i\sim j).
$$
例如取块中心附近半径 $10l$ 内的固定光滑正核，缩放后按格点总和归一。支撑扩大固定倍后仍只有固定重叠。依次测量每块的三个分量 $F=\sum_i w_i\sigma_i^\alpha$。以下给出一种有有限记录、可逐步核算对其他算符影响的做法。

置 $M_l=\lceil1/\delta_l\rceil$，此节用 $D=8M_l+1$ 记记录数。取实对称序列 $a_j$，支于 $|j|\le M_l$，由 $(1-|j|/M_l)_+$ 作平方和归一，故
$\sum (a_j-a_{j-1})^2\le C\delta_l^2$。对 $D$ 个等距圆周点 $y=2\pi k/D$（代表取于 $[-\pi,\pi)$），用测量矩阵
$$
   L_y=D^{-1/2}\sum_j a_j e^{\mathrm i j(F-y)} .
                                                               \tag{Fl3}
$$
它自伴，$\sum_y L_y^2=I$。记读数为 $y$。若 $x\in[-1,1]$ 是 $F$ 的谱值，
$$
 \sum_y (y-x)^2 L_y(x)^2\le C\delta_l^2 .
$$
这是因为 $|y-x|\le C|e^{\mathrm i y}-e^{\mathrm i x}|$ 在此范围内成立，乘以右边的弦长再作离散 Parseval 即得。遗忘记录后的对偶通道恰为
$$
 \mathcal T_F(X)=\sum_y L_y X L_y
             =\sum_j a_j^2 e^{\mathrm i jF}X e^{-\mathrm i jF}.
 \tag{Fl4}
$$
因此未记录的作用是对称随机的单站旋转。对任一至多两站的固定支撑（可含任意两个点），
$$
 \|\mathcal T_F(X)-X\|\le C\|X\| l^{-6}\delta_l^{-2},
 \qquad
 \|\mathcal T_F(h_b)-h_b\|\le C l^{-8}\delta_l^{-2}
                                                               \tag{Fl5}
$$
后式限最近邻键。前式把支撑外的旋转抵消，保留二阶，后式还可抵消共转，只需两个权之差。每个站、每键每尺度只受有界次影响，且每个通道保支撑、保恒等并收缩算符范数。惩罚算符的期望全程不变。


##### 三　只为新方向付费

令 $\mathcal F_k$ 为读完第 $k$ 级（尺度 $l_k$）及以前的记录，$\tau_k$ 为相应的条件态，所有期望均按实际记录的分布计算。$m_i^k,j_b^k$ 是此态的磁化和流，$D_k$ 为它对 (Tc2) 参考态的相对熵，$D_{\rm in}$ 为起始相对熵。按 (Fl5)，到任一时刻的平均每站能量至多
$$
 C d+C\sum_{l\ge\sqrt\beta} l^{-8}\delta_l^{-2}
       \le C' d .                                              \tag{Fl6}
$$
此处和以下的尺度和只走上述逐级减半的尺度。每块的三个读数合为向量 $y_Q$，令 $n_Q$ 为其最近的单位向量，记 $n_i^k=n_Q$ 当 $i\in Q$。任意固定扩大的块 $Q^+$ 满足
$$
  \frac1N\mathbb E\sum_{Q}\sum_{i\in Q^+}
       \left(1-n_Q\cdot m_i^k+|y_Q-n_Q|^2\right)
              \le C l^2 d,\qquad l=l_k .                       \tag{Fl7}
$$

确实，对 $F_Q=\sum_i w_i\sigma_i$，本级末端有
$\mathbb E\langle|F_Q-y_Q|^2\rangle_{\tau_k}\le
C(\delta_l^2+l^{-6}\delta_l^{-2})\le C l^2d$。
每一分量刚测后按 (Fl3)，以后只涉及有限多个支撑相交的同级块。将平方展开成至多两站的各项，算符系数绝对和有界，对每步用 (Fl5)，必要时先给定已有记录。用
$$
 \langle |F_Q|^2\rangle\ge
 1-4\sum_{i,j} w_i w_j\langle h_{ij}\rangle
   -2\sum_i w_i\langle I-\Pi_i\rangle
$$
（同 (Tc10)）和 (Sl7) 的盒平均界，得
$$
 N^{-1}\mathbb E\sum_Q |Q|\big(1-|\langle F_Q\rangle_{\tau_k}|^2\big)
 \le C(l^2d+\delta_l^2).
$$
这里扣除方差至多损失刚才的平方误差，惩罚投影已是 $o(\delta_l^2)$。因 $|\langle F_Q\rangle|\le1$，最近点 $n_Q$ 满足
$$
 |y_Q-n_Q|\le |y_Q-\langle F_Q\rangle|+1-|\langle F_Q\rangle| .
$$
用 $2(1-n_Q\cdot v)=|n_Q-v|^2+1-|v|^2$ 即得按 $w_i$ 加权的 (Fl7)。再按 (Tc11) 将加权的 $i$ 换成 $Q^+$ 的普通平均，路径留在含二者的固定倍盒内，代价仍为 $O(l^2 d)$。


在下一层的每个小块 $Q'$ 选一相交上层块 $Q$，上层块取足够大固定倍即可盖住 $Q'$。上层 $n_Q$ 已知，在 (Fl7) 的线性项中把 $m^{k-1}$ 换到 $m^k$ 只需用 (Fl5) 控制条件平均改动 $C l^{-6}\delta_l^{-2}\le C l^2 d$。同一上层块只被有界次使用。故对 $k\ge1$，
$$
 \frac1N\sum_i\mathbb E |n_i^k-n_i^{k-1}|^2+
 \frac1N\sum_{Q'}|Q'|\mathbb E |y_{Q'}-n_Q|^2\le C l^2 d.
                                                               \tag{Fl8}
$$
用到任意两单位向量到同一个 $|v|\le1$ 的距离平方均受相应 $2(1-n\cdot v)$ 控制。第一项按站选其实际所在的上层块。

于是，给定上层全部记录后，新层每个标量读数相对预测分量的平方误差平均为网距平方的常数倍，平均也对块取。更精确地，若给定的预测为 $b$，记录的条件熵至多
$$
 C+\mathbb E[(y-b)^2/\delta_l^2\mid\mathcal F_{k-1}].
$$
这是与权 $\exp(-(y-b)^2/\delta_l^2)$ 的离散概率作相对熵比较，因为等距记录的该权和一致有界。按条件熵的次可加性，新一级只损失 $C N/l^3$，不再乘 $\log\beta$。第零级仍以记录总数估计。将等距记录后去掉记录之间非对角块的论证用在各层（见 (Tc10)），由 (Fl5) 得
$$
 \frac{\mathbb E D_k}{\beta N}
 \le\frac{D_{\rm in}}{\beta N}
     +C\left(\frac{\log\beta}{\beta B^3}+\frac1{\beta l^3}\right).
 \tag{Fl9}
$$
这里 $\sum_{j\le k} l_j^{-8}\delta_{l_j}^{-2}\le C/(\beta l^3)$，因为 $l\ge\sqrt\beta$。尤其 $R^2\log\beta/(\beta B^3)=O(\beta^{-3/8}\log\beta)$。此项即使乘 $\log R$ 也趋零。


##### 四　按记录分层相减

以下用有向最近邻键 $b=(i,i+e_\alpha)$，$\nabla_b m=m_{i+e_\alpha}-m_i$。关键估计对**只给定第零级**的条件平均成立。令 $\overline m_i=\mathbb E(m_i^m\mid\mathcal F_0)$，$m$ 在此指末级。则
$$
 \nabla_b \overline m=-4n_i^0\times j_b^0+r_b,\qquad
 \frac R N\mathbb E\sum_b|r_b|
 \le C\left(\frac R{\beta^2}
      +B\sqrt d\,\sqrt{\frac{D_{\rm in}}{\beta R}}\right).
                                                               \tag{Fl10}
$$

先证明遗忘一级测量时流的漂移界。设 $X$ 为 $J_b$ 任一分量，$\mathcal T$ 是该级全通道，$\xi$ 为测前态，$l$ 为该级尺度。则
$$
 \left|\langle\mathcal T(X)-X\rangle_\xi\right|
 \le C l^{-6}\delta_l^{-2}\sqrt{\langle h_b\rangle_\xi}
      + C l^{-7}\delta_l^{-2}.                                 \tag{Fl11}
$$
每个 (Fl4) 在这条键上的两个系数 $w_i,w_j$ 改成同一个 $w_i$。改动后的通道与键交换共轭对易，故对交换为奇的 $X$，它造成的改变量仍是奇算符，范数为 $O(l^{-6}\delta_l^{-2})$。奇算符只在对称与反对称间取矩阵元，故期望至多为两倍范数乘 $\sqrt{\langle h_b\rangle_\xi}$。原通道与改后通道间的算符范数差（作用在该键算符上）至多 $C l^{-7}\delta_l^{-2}$。具体地在共同轴乘积基下，每个矩阵元乘上 $\sum_j a_j^2\cos(j \lambda)$，$|\lambda|\le C l^{-3}$，改动至多 $C l^{-4}$，由余弦导数界即得。有限维矩阵元估计可换成范数，有限次通道差作望远镜展开，证毕。按 (Fl6)，各层对每键取平均再求和，(Fl11) 的总误差至多
$$
 C\sum_l(l^{-8}d^{-1/2}+l^{-9}d^{-1})\le C\beta^{-2}.          \tag{Fl12}
$$

在末层对 (Tc6) 取轴 $n_i^m$，跨出末层块时用 (Fl7) 的扩大块。连同平行分量误差，
$$
 \nabla_b m^m=-4 n_i^m\times j_b^m+\varepsilon_b,\qquad
 N^{-1}\sum_b\mathbb E|\varepsilon_b|
 \le C\sqrt{d\,l_m^2d}\le C\beta^{-2}.
$$


为明确退级时先换轴还是先退流，写 $Z_b^k=n_i^k\times j_b^k$。给定前级的全部记录，恒有
$$
 \begin{aligned}
 \mathbb E(Z_b^k\mid\mathcal F_{k-1})-Z_b^{k-1}
 &=\mathbb E((n_i^k-n_i^{k-1})\times j_b^k\mid\mathcal F_{k-1})\\
 &\quad+n_i^{k-1}\times
       \big(\mathbb E(j_b^k\mid\mathcal F_{k-1})-j_b^{k-1}\big).
 \end{aligned}
$$
第一项按实际条件态的流平方和与轴差估计。第二项中旧轴已经固定，才能使用本级遗忘通道。再对第零级取条件均值，按塔式性质求和。这个分解也适用于两完整级之间插入其他测量的情形，届时把第二项的流差再按各次测量的先后分开。

从 $k$ 退到 $k-1$，先把 $n_i^k$ 换为 $n_i^{k-1}$。由 (Fl8)、(Tc5) 和 (Fl9)，在每站平均的一次绝对矩中代价至多
$$
 C l_k\sqrt d\left(
   \sqrt{\frac{D_{\rm in}}{\beta N}}
  +\sqrt{\frac{\log\beta}{\beta B^3}}
  +\frac1{\sqrt{\beta l_k^3}}\right).
$$
之后取 $\mathcal F_{k-1}$ 条件均值，外面的轴已知，流可按 (Fl11) 换为 $j_b^{k-1}$。再取 $\mathcal F_0$ 条件均值不会放大一次绝对矩。所有层的第一项合计至多 $C B\sqrt d\sqrt{D_{\rm in}/(\beta N)}$，第二项合计为 $O(\beta^{-37/16}\sqrt{\log\beta})$，最后一项合计由末级控制，为 $O(\beta^{-2})$。与 (Fl12) 合并得 (Fl10)。

##### 五　最粗记录上的锐界

按 (Fl5) 控制以后各次改变，$\sup_i|\overline m_i-m_i^0|
 \le C\sum_l l^{-6}\delta_l^{-2}\le C\beta^{-3/2}$。于是
$$
 \mathbb E\, N^{-1}\sum_i(1-n_i^0\cdot\overline m_i)
       \le C(B^2d+\beta^{-3/2}).                              \tag{Fl13}
$$
有 (Tc8) 时各连续检验下的 $\overline m$ 在记录分布中仍依概率趋于指定目标：第零级遗忘记录后，任意一站和任意两站的期望改动按 (Fl5) 一致趋零，故测前的二次集中传至测后，取条件均值仅减小二次误差。再用上述 $\overline m$ 的一致估计即可。

选择一列粗记录，满足 $D_0/(\beta R)\le s+\epsilon$、(Fl13) 左方去掉期望后趋零、$R N^{-1}\sum_b|r_b|\to0$，且 $\overline m$ 弱趋于 $v$。理由如 (Tc14)，第一项由 (Fl9) 和 Markov 不等式以有正下界的概率成立，余项由 (Fl1)、(Fl10) 和 (Fl13) 以趋一概率成立。选出的格胞常值剖面在 $L^1$ 中预紧，因为 (Fl10) 和 (Tc5) 给
$R N^{-1}\sum|\nabla_b\overline m|\le C$，沿任一坐标方向平移 $t$ 的 $L^1$ 误差至多 $C|t|$。于是 $|v|=1$ 几乎处处。


取光滑向量测试组 $\psi_\alpha$，在 (Tc4) 对第零级条件态取
$A_b=4n_i^0\times\psi_\alpha(i/R)/R$。此态的 $q_b(n_i^0)$ 按键平均趋零，由 (Fl13) 的逐记录式、两种均值的一致接近及 $\nabla_b\overline m$ 的一次平均界即可。故二次项除以 $R$ 至多为 $2\sum_\alpha\int|\psi_\alpha|^2+o(1)$。线性项按 (Fl10) 是
$$
 \frac R N\sum_{\alpha,i}
       \psi_\alpha(i/R)\cdot(\overline m_{i+e_\alpha}-\overline m_i)+o(1).
$$
分部求和正给 (Tc14)，得闭集上界。没有对最细状态使用代价可能很大的最后一次变分。

在起始态为物理 $\rho_R$ 时，$D_{\rm in}=0$，由 (Fl9)–(Fl13)
$$
 \mathbb E\left[
  \frac{D_0}{\beta R}+
  N^{-1}\sum_i(1-|\overline m_i|)+
  R N^{-1}\sum_b|\nabla_b\overline m|
 \right]\le C\left(\beta^{-3/16}\sqrt{\log\beta}+R/\beta^2\right).
 \tag{Fl14}
$$
在 (Fl2) 下为 $o(1/\log R)$。取不超过上界的记录，沿坐标平移并对平移平均，得到
$1-|N^{-1}\sum_i\overline m_i|=o(1/\log R)$。再换为 $m_i^0$。对第零层条件态直接使用 (Tc15)–(Tc18) 的平均与标架论证，继以 (Tc19) 后的相对熵论证，得充分性与变分公式。在只有 (Fl1) 时，(Fl14) 仍给 $o(1)$。对能以标架能量 $O(R)$ 且保持 (Sl11) 逼近的目标即足以给相应开集下界，特别包括有光滑标架的光滑球面取值剖面。

#### 第 8 章　用局部定向代替整体极化的随机标架

##### 一　一个没有对数损失的恢复原理

(Tc17) 以同一参考轴为起点，标架的附加能量放大了整体未极化比例。这里允许参考态中的极化轴有未经定量控制的缓慢漂移。具体做法是，每条键离标架的奇点越近，在那里的旋转就使用越小邻域中的参考方向。由此能把 (Fl2) 删去。

以下先给一个独立的量子态引理。取 (Sl1) 及 $M=0$ 的 (Tc4)–(Tc5)，$j_b$ 表示给定态 $\tau_R$ 的平均流，$m_i=\langle\sigma_i\rangle_{\tau_R}$。将 $m_i$ 延拓成单位环面上边长 $1/R$ 的格胞常值函数 $m(y)$，格胞以 $i/R$ 为左下角。设
$$
 \begin{gathered}
 D(\tau_R\Vert\rho_R)=o(\beta R/\log R),\\
 \int_{\mathbb T^3} (1-m(y)\cdot m(y+h))\,dy
                \le b_R+\eta_R|h|,\qquad
 b_R=O(R^{-c}),\quad c>0,\quad\eta_R=o(1).
 \end{gathered}                                                  \tag{Fr1}
$$
位移取中心代表。则对任一 $I(v)<\infty$，存在由 $\tau_R$ 平移再逐站酉旋转所得的态 $\chi_R$，满足
$$
 \nu_R[\chi_R]\Rightarrow\delta_v,\qquad
 \limsup_R D(\chi_R\Vert\rho_R)/(\beta R)\le I(v).               \tag{Fr2}
$$
此处 $\nu_R$ 按 (Va1) 使用。尤其不要求 $\eta_R\log R\to0$。位移条件中的幂次小量只覆盖细尺度的测量误差及热缺陷。

先记一种检验 (Fr1) 的办法。若 $|u|\le1$，$\|\nabla u\|_1=o(1)$，且
$\int(1-|m|^2)+\int|m-u|^2\le C R^{-c}$，则 (Fr1) 的第二行成立。事实上
$$
 \int(1-m(y)\cdot m(y+h))
   =\int(1-|m|^2)+\tfrac12\int|m(y+h)-m(y)|^2,
$$
而 $u$ 的位移差平方积分至多 $2|h|\|\nabla u\|_1$。

此处也可只假定 $u$ 为格胞常值，且三方向最近邻差分满足 $(R/N)\sum_b|\nabla_b u|=o(1)$。对第 $k$ 方向位移，先按整数格距作望远镜求和，不满一格的余步只在对应比例的胞内体积上跨界。三方向相加便得位移差的一次积分至多 $o(1)|h|$，平方积分至多该值的两倍。

例如在 (Tc11)–(Tc13) 的最粗记录上，若 $Q^+$ 的逐记录量有幂次衰减，用所在块的轴向和扩大块上的同轴比较即得所需两项。具体地 $1-|m_i|^2\le2q_i(n_B)$，$|m_i-n_B|^2\le2q_i(n_B)$，$|u-n_B|^2$ 用卷积平均的同式。

##### 二　参考方向的校正

取非负光滑单位积分核，支于半径 $1/4$ 的球，用 $m_t$ 表示以宽度 $0< t\le1$ 卷积 $m$ 所得的函数。由 (Fr1)，
$$
 \begin{aligned}
 \int(1-m\cdot m_t)&\le C(b_R+\eta_R t),\\
 \int\big(|\nabla m_t|^2+|\partial_t m_t|^2\big)
                        &\le C t^{-2}(b_R+\eta_R t).
 \end{aligned}                                                  \tag{Fr3}
$$
第二式利用核的各导数积分为零，用 $m(y+h)-m(y)$ 代入，导数核的绝对值积分至多 $C/t$，再用 Cauchy 不等式。

固定 $0<\lambda<1/8$ 和 $0<\alpha<1/2$，取 $\epsilon(t)=\lambda t^\alpha$。下面给出光滑旋转 $V_{p,\epsilon}(w)$，其中 $p\in S^2$、$|w|\le1$。当 $|w|\ge3/4$ 且 $|\widehat w+p|\ge2\epsilon$ 时，要求
$V_{p,\epsilon}(w)\widehat w=e_3$，这里 $\widehat w=w/|w|$。构造时先沿短弧把 $\widehat w$ 旋到 $p$，将转角乘以两个光滑截断函数。第一个在 $|w|\le1/2$ 时为零，在 $|w|\ge3/4$ 时为一。第二个在 $|\widehat w+p|/\epsilon\le1$ 时为零，至少为二时为一。最后作固定的把 $p$ 送到 $e_3$ 的旋转，可按 $p$ 可测地选取。转角为零时首步取恒等。沿短弧的旋转向量为
$\arccos(\widehat w\cdot p)(\widehat w\times p)/|\widehat w\times p|$，在正同向处平滑延拓，在反向处由截断消去。由此得
$$
 |\partial_w V|\le C/\epsilon,\qquad
 |\partial_\epsilon V|\le (C/\epsilon)
       1_{\{|w|\ge1/2,\ \epsilon\le|\widehat w+p|\le2\epsilon\}}.
$$
这里以及后文矩阵取 Hilbert–Schmidt 范数。

令 $p$ 在球面均匀，$s$ 在单位环面均匀，两者独立，写
$V_t(y)=V_{p,\epsilon(t)}(m_t(y+s))$。则逐个 $y,t$ 有
$$
 \begin{aligned}
 \mathbb E_{p,s}[1-e_3\cdot V_t(y)m(y+s)]
   &\le C (b_R+\eta_R t+\lambda^2 t^{2\alpha}),\\
 \mathbb E_{p,s}(|\nabla V_t(y)|^2+|\partial_t V_t(y)|^2)
   &\le C\left(
     \frac{b_R+\eta_R t}{\lambda^2 t^{2+2\alpha}}
                     +\lambda^2 t^{2\alpha-2}\right)=:B_R(t).
 \end{aligned}                                                  \tag{Fr4}
$$
第一行中模小于 $3/4$ 的情况用 $1-m\cdot m_t\ge1/4$，其余在良好角度用 $1-m\cdot\widehat m_t\le 2(1-m\cdot m_t)$。涉及反向截断的坏角度，给定 $s$ 后对 $p$ 的概率至多 $C\epsilon^2$。第二行中 $\epsilon$ 导数的贡献也只出现在该坏角度，乘以 $|\epsilon'(t)|^2$ 给最后一项。其余用 (Fr3)。函数 $B_R(t)$ 随 $t$ 递减。

##### 三　按标架奇点调节校正半径

取 (Sl11) 的 $n_i$，在键 $b=(i,j)$ 上记 $d_b=|n_i-n_j|$，从而 $\sum_b d_b^2=O_v(R)$。独立于 $p,s$ 另取均匀球面点 $q$，以 (Tc17) 的投影法给每个 $n_i$ 配标架 $U_i$。记
$$
 r_i=\sqrt{1-|n_i\cdot q|^2}=|n_i\times q|,\qquad
 t_i=\max(r_i,t_0),\quad t_0=R^{-\theta},
 \quad 0<\theta<\min(1,c/(2\alpha)).
$$
则 $|t_i-t_j|\le d_b$，且
$$
 a_b:=|U_i-U_j|\le C\min(1,d_b/r_i),\qquad
 \mathbb E_q\sum_b a_b^2\le C_v R\log R .                       \tag{Fr5}
$$
第一式也可改用 $r_j$。置 $V_i=V_{t_i}(i/R)$，$c_b=|V_i-V_j|$。先固定 $q$，在 $(y,t)$ 空间沿两端点间的线段积分，利用 (Fr4) 和 $B_R$ 的单调性，
$$
 \mathbb E_{p,s} c_b^2
    \le C(R^{-2}+d_b^2)\,[B_R(t_i)+B_R(t_j)] .
$$
过周期边时取相邻格点的提升，$V$ 对空间周期。$r_i$ 在 $(0,1)$ 密度是 $r/\sqrt{1-r^2}$。因此
$$
 \mathbb E_q B_R(t_i)
 \le C_\alpha\{\lambda^{-2}(b_R t_0^{-2\alpha}+\eta_R)
                        +\lambda^2\},\qquad
 \limsup_R R^{-1}\mathbb E\sum_b c_b^2\le C_{v,\alpha}\lambda^2 .
 \tag{Fr6}
$$
这里小 $r$ 处各项按 $r\,dr$ 积分，$\eta_R$ 的项用 $2\alpha<1$。截断处 $b_R t_0^{-2\alpha}$ 由 $\theta$ 选择趋零。

还需以原标架差为权估计校正后的未极化量。写
$$
 q_i'=1-e_3\cdot V_i m(i/R+s) .
$$
有
$$
 \limsup_R N^{-1}\mathbb E\sum_i q_i'\le C\lambda^2,\qquad
 \limsup_R R^{-1}\mathbb E\sum_b a_b^2\sqrt{q_i'+q_j'}
                           \le C_{v,\alpha}\lambda.              \tag{Fr7}
$$
第一式直接由 (Fr4)。第二式分开端点，例如取 $i$。在 $r_i\ge t_0$ 上，由 (Fr4) 取平方根并用 (Fr5)，得到至多
$$
 C_\alpha d_b^2\left(
     \sqrt{b_R}\log(1/t_0)+\sqrt{\eta_R}+\lambda\right).
$$
在 $r_i< t_0$ 上，给定 $q$ 后的平方根均值上界是
$C(\sqrt{b_R}+\sqrt{\eta_R t_0}+\lambda t_0^\alpha)$，
乘以 (Fr5) 的总平方和再除 $R$ 趋零。这样未将整个 $\sqrt{\eta_R}$ 乘上对数。

##### 四　能量和读数

对 $s$ 取整数格位移 $z=\lfloor Rs\rfloor$，先将参考态平移使得 $i$ 处的新均值为 $m_{i+z}=m(i/R+s)$。再逐站作 $W_i=U_i V_i$ 的自旋旋转。新态与原态等谱。记 $j_b'$ 为只平移后、旋转前的平均流。旋转所增加的每键能量至多
$$
 \frac18 d_b^2+C\left[
 d_b c_b+c_b^2+a_b^2\sqrt{q_i'+q_j'}
                         +(a_b+c_b)|j_b'|\right].               \tag{Fr8}
$$
为证，能量差为平移态中 $S_i\cdot(I-W_i^\top W_j)S_j$ 的均值。反对称部分直接由叉积流控制。对称部分的矩阵为
$\tfrac12(W_i-W_j)^\top(W_i-W_j)$。
在平移态中，两站投影到 $V_i^\top e_3$、$V_j^\top e_3$ 的双上向量之外的概率至多 $(q_i'+q_j')/2$。由态 Cauchy 不等式，与双上读数比较的误差至多 $C(a_b^2+c_b^2)\sqrt{q_i'+q_j'}$。双上读数至多 $(d_b+c_b)^2/8$，因 $W_i-W_j$ 分别作用于上述两个单位向量的模至多 $d_b+c_b$。合并即得 (Fr8)。

按 (Tc5)、(Fr1)，$\sum_b |j_b'|^2=o(R/\log R)$，故 (Fr8) 的末项在总和除以 $R$ 的平均中趋零。其余误差由 (Fr5)–(Fr7) 及 Cauchy 不等式，上极限至多 $C_{v,\alpha}(\lambda+\lambda^2)$。把 (Fr7) 的第一项也加入非负误差和，选取一次 $p,q,s$ 使总误差不超过其均值。令 $\lambda$ 沿充分慢的对角列趋零。用 (Sl11) 和等谱性得 (Fr2) 的熵上界。又新态沿 $n_i$ 的缺陷恰为 $q_i'$。用同一双上比较估计任意两异站读数，平均误差至多常数乘 $(N^{-1}\sum_i q_i')^{1/2}$。同站贡献 $O(N^{-1})$，故所有固定连续检验的测量均趋于目标，证毕。

因此只要最粗测量给 (Fr1)，便可在 $\sqrt R\ll\beta$ 的整个范围中以 (Fr2) 接续 (Tc18)–(Tc19) 的论证。反向恢复对球面取向没有可提升性要求。此法不要求未经校正的参考态具有 $o(1/\log R)$ 的整体未极化量。

#### 第 9 章　无附加对数的全取向原理与固定总自旋长度的代价

##### 一　温区和基本结论

以下用原题的三维自旋半周期盒，不再加外部假设。记
$$
                   \sqrt R\ll\beta .                            \tag{Ra1}
$$
在 (Ra1) 下，(Va3) 的相对熵极限及恢复、(Va4) 的压力和近极大态描述全部成立。若再有 $\beta\ll R^2$，则 (Ht6)、(Ht7)、(Sp2)–(Sp4) 全部成立，特别包括整个像不在同一开半球的目标和任意球面值 $H^1$ 映射。

只需在 (Fl1) 处理恢复。以物理 Gibbs 态起步，(Fl9) 第零级给 $\mathbb E D_0/(\beta R)=O(\beta^{-3/8}\log\beta)$，(Fl13) 给期望未极化量 $O(\beta^{-1/4})$。由 (Fl14)，取一个记录使以上两项各至多其上界乘固定常数，且 $R N^{-1}\sum|\nabla_b\overline m|=o(1)$。例如将三项各除以各自期望再求和，零期望的非负项略去。对 $m_i^0$ 的格胞延拓，(Fr1) 成立。确实 $\overline m$ 的平移差 $L^1$ 范数至多 $o(1)|h|$，由逐坐标平移得到，任意两值差不超过二，故平方积分也有此界。又 $\sup_i|\overline m_i-m_i^0|\le C\beta^{-3/2}$，而 $1-|\overline m|^2$ 的积分为 $O(\beta^{-1/4})$。将这两式代入 (Fr1) 后的位移恒等式即可，并不要求格胞延拓有普通函数形式的弱导数。于是 (Fr2) 给无对数损失的恢复。结合 (Fl10) 后的闭集上界、(Tc18) 后的测量熵界与 (Tc19) 后的变分论证即证。此处 (Va1) 的裸能量下界依然成立，**不要求**恢复列的裸能量也收敛到 $I$。

##### 二　全局自旋长度及其锐代价

写 $\mathcal J$ 为全盒自旋量子数算符，$\mathbf L=\sum_i S_i$，$\mathbf L^2=\mathcal J(\mathcal J+1)$。设 (Ra1) 且 $\beta=o(R^2)$。在零场 Gibbs 态有
$$
 \frac{2\mathcal J}N\ \text{在 }[0,1]\text{ 满足速度 }\beta R
 \text{ 的大偏差原理，率为 }\quad
 \mathcal B(r)=\frac{\pi^2}{2}(1-r^2).                          \tag{Ra2}
$$
以下直接比较长度读数和剖面读数，不对非对易测量假设共同的谱分布。


有如下与温度无关的事实。任意支于 $\mathcal J=j$ 的量子态 $\tau$ 都满足
$$
 \Pr_\tau\big\{\big||Y_R(\mathbb T^3)|-2j/N\big|>\epsilon\big\}
         \le C_\epsilon e^{-c_\epsilon N}
 \quad (0<\epsilon<1),                                       \tag{Ra3}
$$
常数对 $j$ 及态一致。先把 $\tau$ 按站点置换及全局自旋旋转作两次平均。所得态只由 $j$ 决定。事实上，任一置换不变的矩阵由形如 $A^{\otimes N}$ 的矩阵线性生成，在矩阵单位张量基底中按置换作对称化再极化即得。可限制到可逆 $A$，因为此集稠密。每个可逆复矩阵有对数（取 Jordan 块即得），所以 $A^{\otimes N}$ 是全局自旋三个分量与标量的线性组合的指数。在 (Ht3) 前的自旋分解中，该矩阵在同一 $j$ 的所有等价拷贝中作用相同且不混合拷贝。若还与全部旋转对易，则在各链中与第三分量及升降算符对易，故为标量。这证明了所述唯一性。

取 $2j$ 个同向上自旋与 $(N-2j)/2$ 对互不交的自旋单重态的乘积。它在 $\mathcal J=j$ 中。任意置换和共同旋转后，测量按单站和成对的站独立，向量读数平均的期望范数正好是 $2j/N$。由各独立项有界得 (Ra3)，故在双平均态上也有此界。回到任意 $\tau$ 时，置换不改变总读数分布。对任一共同旋转，(Sp1) 可将旋转态的总读数与原态总读数的相同旋转以指数精度耦合，常数只用统一有界性。对旋转平均并把阈值减半，证明 (Ra3)。

Gibbs 态与 $\mathcal J$ 对易，故可先读出 $j$ 再作全剖面测量而保持剖面边缘不变。由 (Ra3)，两读数在 $\beta R$ 速度上指数等价。于是 (Ra2) 的率是满足 $|\int v|=r$ 的 (Sl3) 的最小值。单位环面 Fourier 展开给
$$
 \int|\nabla v|^2\ge4\pi^2\int|v-\bar v|^2=4\pi^2(1-r^2),
 \qquad \bar v=\int v .
$$
取 $v=(\sqrt{1-r^2}\cos(2\pi x_1),\sqrt{1-r^2}\sin(2\pi x_1),r)$ 取等。

##### 三　条件下的取向形状

所有等号剖面（$0\le r<1$）都是上面这种单一坐标的螺旋，允许共旋转、选轴、反向行进及平移。等号要求
$$
 v=\bar v+\sum_{\alpha=1}^3
        (a_\alpha\cos(2\pi x_\alpha)+b_\alpha\sin(2\pi x_\alpha)).
$$
展开 $|v|^2=1$，每一非零振幅对长度相同且正交，与 $\bar v$ 正交。不同振幅对产生的平面也正交，三维中只能有一个。$r=1$ 只有常数。若 $2\mathcal J/N$ 被限制在 $r$ 的半径 $\epsilon$ 开邻域内，则在该次测量后读出的剖面以指数精度靠近此等号集。严格说，对不交于等号集的任一闭集，充分小固定 $\epsilon$ 时条件概率的对数除以 $\beta R$ 的上极限严格负。由 (Ra3) 和紧性，分子率下界在 $\epsilon\downarrow0$ 时严格大于 (Ra2)，分母用开集下界即可。此处只对收紧的区间条件化，尚未把条件换成一个指定的量子数。

#### 第 10 章　稀疏的方向记录和横向流的二阶消去

##### 一　结论与参数

**定理。** 将 (Ra1) 放宽为
$$
                    \beta\ge R^{250/501}.                     \tag{Sb1}
$$
则 (Va3)–(Va4) 仍成立。另加 $\beta=o(R^2)$ 时仍有 (Ht6)–(Ht7)。这里 $250/501<1/2$，包括 $\beta$ 为 $\sqrt R$ 的固定倍数或小一个幂次的情形。只证明 $\beta\le R^{3/5}$ 部分。下文有限小数均为精确数，故 $R\le\beta^{2.004}$。

(Fl10) 末级的一阶误差为 $O(\beta^{-2})$。以下不把它直接乘 $R$。将磁化先作径向归一化，沿轴方向的一阶误差就不再影响导数。横向误差只来自与该轴反向的**双下**向量。为证明相应概率优于单下概率，需控制相邻尺度出现大角偏离的尾部。为此，在 (Fl3) 的逐级测量外插入两种稀疏记录，只有方向漂移超过预留间隙才需报告新值。较粗的记录保留到最后的熵变分，较细的只用于估计尾部。

用 (Fl1) 后的两类起始态。所有起始估计仍成立，因 $Nt/(\beta R)\to\infty$、$aNt^2/(\beta R)\to0$ 及 $R^{-2}=O(\beta^{-10/3})$。可取检验数增长充分慢使各站惩罚投影期望至多 $\beta^{-2.9}$，由 $t^2=R^{-1.8}\le\beta^{-3}$ 即见。记 $d=\beta^{-5/2}$。尺度取
$$
 \begin{array}{llll}
 B=\beta^{1.125},& L=\beta^{0.54},&
 A=\beta^{0.56},& K=\beta^{0.40},\\
 T=\beta^{0.51},& \theta=\beta^{-0.015},&
 \zeta=\beta^{-0.075},& w=\beta^{-0.01}.
 \end{array}                                                    \tag{Sb2}
$$
前五个尺度的取整及减半序列末项均允许固定倍误差。读数按以下次序取得，块的测量顺序预先固定。

1. 对 $B$ 作 (Fl3) 完整测量，之后从 $B/2$ 减半到 $L$，每级作稀疏测量，最后一级的三分量记录记为 $z_Q$，$Q$ 表示 $L$ 块。以上全部记录为 $\mathcal F$，相应条件态为 $\tau_0$，保留 $B$ 块的轴 $n_i^0$。
2. 从 $B/2$ 重新减半，作完整测量到 $A$，再在 $K$ 块上作一次稀疏测量，其三分量记录为 $y_P$，$P$ 表示 $K$ 块。到此为止的条件态称为 $\tau_*$。
3. 延续第二步的完整测量序列，从 $A$ 的下一级一直减半到末级 $l_m\asymp\sqrt\beta$。完整测量层依次编号为 $k=1,\ldots,m$，位置在 $K$ 测量之前的最后一个完整层仍指刚测完该层时的状态。用 $\tau_k,m_i^k,n_i^k,j_b^k$ 表示相应的条件态、单站均值、所在块的记录轴与平均流。

除 $K$ 外，所有块均用 (Fl3) 前的平滑权 $w_i$，在 $K$ 块只取块内的均匀权。$F_C$ 表示任一块 $C$ 的三分量加权自旋。完整测量宽度总为 $\delta_l=l\sqrt d$。在 (Fl3) 中将 $a_j$ 换成 $(1-j^2/M_l^2)_+^2$ 归一化所得。则除 (Fl3)–(Fl5) 原有性质外还有
$$
            \sum_y |y-x|^4 L_y(x)^2\le C\delta_l^4 .           \tag{Sb3}
$$
因为未归一的序列二阶差分一致为 $O(M_l^{-2})$，对弦长平方用离散 Parseval 即可。完整测量的记录轴仍取离三分量读数最近的单位向量，歧义处任取。

以下 $\mathbb E$ 均按实际记录取期望，$\omega_\xi(X)=\operatorname{Tr}\xi X$。使用 $\operatorname{av}_i=N^{-1}\sum_i$，$\operatorname{av}_b=N^{-1}\sum_b$ 遍取三个正向的键。块上的平均总给权 $|C|/N$。固定倍扩大的块邻域仍有界次重叠。约定 $C$ 在常数位置总表示与 $R,\beta$ 无关的常数。

##### 二　稀疏记录及其算符误差

给定预测标量 $b$、容差 $u$ 及间隙 $0< g\le u/4$，测量一个自伴标量 $F$，谱在 $[-1,1]$。取平方和为一的光滑实函数组 $f_j$。第零项在 $|x-b|\le u-g$ 为一，在 $|x-b|\ge u$ 为零。零项的报告值为 $b$。其余项报告固定网格值，支撑距该值至多 $g$。可取第零项为光滑角度的余弦，角度在前述过渡带从零变到 $\pi/2$，正弦乘间距 $g$ 的光滑平方分割给其他项。该分割用支于 $(-1,1)$、在 $[-2/3,2/3]$ 正的光滑函数缩放平移后除以平方和的平方根得到。只保留支撑碰到 $[-1,1]$ 的网格项。每点相遇项数有界，项数至多 $C/g$，第 $r$ 阶导数为 $O_r(g^{-r})$。测量矩阵取 $f_j(F)$，则测后该分量相对记录值的谱支撑半宽至多为 $u$。若非零项的概率为 $p$，记录熵至多为
$$
                   -p\log p+p+p\log(C/g).
$$
此式可先给定全部旧记录再用凹性平均。

遗忘一次测量后，在任一至多两站的原算符 $X$ 上，期望改动至多
$C\|X\|l^{-6}g^{-2}$，在 $h_{ij}$ 上至多 $C|w_i-w_j|^2 g^{-2}$。在所测分量的乘积基下，前一断言来自矩阵元乘子
$1-\frac12\sum_j(f_j(x)-f_j(x'))^2$，其中两谱值差至多 $Cl^{-3}$。固定支撑外的基值分块后每块维数有界。后一断言与 (Tc10) 的交换计算相同。这些估计可逐步直接用于原算符的期望，即使网格依赖于过去记录。$I-\Pi_i$ 的期望不变。

还要控制某分量测后被其他测量扰动的尾部。若 $X$ 是某块的自旋分量，$c$ 是旧记录，取光滑 $G(X)$，在 $|X-c|\le u$ 时为零，在 $|X-c|\ge u+h$ 时为一，$0< h\le1$。这里及以下写谱函数的大小条件都按同一自伴算符理解。在有界谱区间外可截为紧支撑。对另一块的分量 $F$，
$$
 \|[G(X),f_j(F)]\|\le C h^{-2}g^{-2}\|[X,F]\|,\qquad
 \|[X,F]\|\le C\sum_i w_i(X)w_i(F).                             \tag{Sb4}
$$
第一式用 Fourier 积分两次和
$\|[e^{\mathrm i sX},e^{\mathrm i tF}]\|\le |st|\|[X,F]\|$。所需的一阶绝对 Fourier 矩至多为常数乘函数和二阶导数的 $L^2$ 范数之和，由 Cauchy 不等式及 Plancherel 即得。若令 $G(x)$ 改为 $(x-c)$ 乘上述截断，估计仍成立。后式逐站对易即可。

在所有未归一记录分量的平方和范数中，将 $G(X)$ 移过每个新测量矩阵，余下主项范数不变。故 $\big(\mathbb E\omega(G(X)^2)\big)^{1/2}$ 的增量至多为 (Sb4) 右端再乘 $C g^{-1/2}$。旧记录依赖不影响此结论，只对固定旧记录下的新分量作三角不等式。对同一级求和，所有新块和旧块的权乘积和至多 $C l^{-3}$，因为每站至多属于固定多个新支撑，旧权总和一。对完整测量可用 (Fl4) 直接作旋转，均根增量至多 $C h^{-2}l^{-3}\delta_l^{-1}$，因已知旧记录给定时只需未记录的新测量。于是从最初在容差内的测量起，随后同一稀疏级的总均根误差至多
$$
                 C h^{-2}l^{-3}g^{-5/2}.                        \tag{Sb5}
$$
特别地，若 $h\asymp g$，其平方至多 $C l^{-6}g^{-9}$。对 $l=K$、$g\asymp\zeta$ 这为 $O(\beta^{-1.725})$。

具体地，旧量 $X$ 的报告值 $c$ 自获得该记录起保持不变。把所有先前记录记为 $\gamma$，相应未归一密度矩阵记为 $\rho_\gamma$，并写 $G_\gamma=G(X;c)$。下一步的测量矩阵可依赖 $\gamma$，记为 $M_{\gamma j}$。在矩阵二次范数的直和中有
$$
 \begin{aligned}
 &\left(\sum_{\gamma,j}\|G_\gamma M_{\gamma j}\rho_\gamma^{1/2}\|_2^2\right)^{1/2}\\
 &\quad\le \left(\sum_\gamma\|G_\gamma\rho_\gamma^{1/2}\|_2^2\right)^{1/2}
 +\left(\sum_{\gamma,j}(\operatorname{Tr}\rho_\gamma)
               \|[G_\gamma,M_{\gamma j}]\|^2\right)^{1/2}.
 \end{aligned}
$$
第一项只用逐历史的完备性。第二项用 (Sb4) 及非零分支数，单步付 $C h^{-2}g^{-5/2}\sum_i w_i(X)w_i(F)$。即使新块远小于旧块，同一级各新块 $F$ 的 $\sum_F w_i(F)$ 仍至多 $C l^{-3}$，再用 $\sum_iw_i(X)=1$。完整测量的估计可在这一步的遗忘通道上改用 (Fl4) 的随机酉表示，因为此处的 $G_\gamma$ 只依赖当前步骤以前的记录。这种替换只比较该步前后的总二次量，下一次仍使用实际的条件态。



##### 三　代价和各级方向

第一步从 $B/2$ 到 $L$ 共有 $r$ 级稀疏记录。置 $g=\theta/[8(r+1)]$，第 $s$ 级容差 $u_s=4sg$，以相交上一级某块的三分量原记录分别预测。特选的递增容差使下级无报告的区间比上级谱支撑多出 $3g$。第二步中 $K$ 块以相交的 $A$ 块完整记录预测，另取 $u=\zeta,\ g=\zeta/4$。

逐步按 (Fl5) 及上节估计求和，完整层 $l$ 每站能量改动至多 $C l^{-8}\delta_l^{-2}$，第一步的稀疏层至多 $C l^{-8}g^{-2}$。在 $K$ 层只有 $O(N/K)$ 条跨块键，故该级每站代价至多 $C K^{-7}\zeta^{-2}=C\beta^{-2.65}$。全程每站平均能量至多 $C d$。这些估计对一层只做了一部分也同样成立。逐键期望在层内可用该层开始的值加此键的全部误差上界，因此在局部估计中不同块测量时间不一致仍可使用总和界。

先估计第一步各级报告概率。若两个相交块尺度相邻，较小者为 $l$，则在测量该下级块时，两个自旋平均之差的态平方均值在记录和下级块上的平均至多
$$
                    C(l^2d+l^{-3}+\beta^{-2.9}).
$$
事实上把权差记为 $a_i$，则 $\sum a_i=0$，$\max |a_i|\le C l^{-3}$，$\sum|a_i|\le 2$。展开三分量平方和，用零和消去常数项。异站有
$\sigma_i\cdot\sigma_j=I-4h_{ij}$ 在物理支撑上成立，偏离的期望至多为两站惩罚投影期望和的常数倍，因等式两边都保持双站物理空间及其正交补。对角项给 $O(l^{-3})$。用 (Sl7) 在共同的固定倍盒中求和得 $O(l^2d)$。具体地取坐标路径，长度至多 $Cl$，盒内每键至多被 $Cl^4$ 个有序点对使用，再乘 $C l^{-6}$ 及块权，重叠有界。该计算对 $A$ 块和 $K$ 块可改用 $C(A^2d+K^{-3}+\beta^{-2.9})$ 的**块平均**界。此处小块内点求和先乘小块的块权，抵消小块的均匀权，随后在每个大块邻域使用同一盒估计，大块重叠有界。

父子同分量可同时对角化。除读数初始来自 $B$ 的情形外，上级分量偏出原容差再加 $g$ 的概率，由 (Sb5) 在上级剩余及本级已做部分估计为 $C l^{-6}g^{-9}$。在此事件外，若子级有非零报告，同分量的两个自旋平均之差必至少为 $2g$。$B$ 到第一层直接用 (Fl3)、(Fl5) 的平方误差。计入本级已做部分，平方的改动至多 $C B^{-6}g^{-2}$，合计仍至多 $C B^2d$。由于 $l\ge cL$，$l^{-3}\le C l^2d$ 及 $l^{-6}g^{-9}\le C l^2d$。故第一步任一稀疏层的平均报告概率至多 $C l^2d/g^2$。对 $K$ 测量同样用 $A$ 完整测量的平方误差，$K$ 层此前改动相应两站量至多 $C K^{-6}\zeta^{-2}$，得报告概率至多 $C(A^2d+K^{-3}+K^{-6}\zeta^{-2})/\zeta^2$。

设 $D_\xi=D(\xi\Vert\widehat\rho)$。按 (Tc10) 的等距熵估计，记录熵按层相加，不同层用条件熵。完整测量直接按每个记录 $C\log\beta$ 估计。得
$$
 \begin{aligned}
 \frac{\mathbb E D_{\tau_0}}{\beta N}
   &\le\frac{D_{\rm in}}{\beta N}
       +C\beta^{-4.01}(\log\beta)^3,\\
 \frac{\mathbb E D_{\tau_*}}{\beta N}
   &\le C\beta^{-2.65},\\
 \frac{\mathbb E D_{\tau_k}}{\beta N}
   &\le C\left(R^{-2}+\frac{\log\beta}{\beta l_k^3}
            +\mathbf1_{\{\text{已经作过 }K\text{ 测量}\}}\beta^{-2.65}\right).
 \end{aligned}                                                  \tag{Sb6}
$$
预测值即使取自圆周记录也只在固定有界区间中变化，非零报告概率上界乘 $C\log\beta$ 即控制每次新增记录熵，因上述各概率上界都是至多幂次带对数的量，对二元熵在零附近使用单调性即可。第一行稀疏熵项为 $O(d\log\beta/(\beta Lg^2))$，稀疏能量项为 $O(L^{-8}g^{-2})$。$B$ 的完整熵项为 $O(\beta^{-4.375}\log\beta)$。在 $K$ 层，报告概率至多 $C\beta^{-1.05}$，熵项为 $O(\beta^{-3.25}\log\beta)$，能量项如前计算。$A$ 处的完整层累计熵项为 $O(\beta^{-2.68}\log\beta)$。注意第一行附加项即使乘 $R^2\log R$ 仍趋零。

每一完整层各自的 (Fl7) 不受上述插层影响，因为能量和惩罚估计未变。相邻完整层间的 (Fl8) 也成立。确实，在 $B$ 后插入的通道对各单站均值的条件平均改动至多 $C L^{-6}g^{-2}$，在 $A$ 后插入的至多 $C K^{-6}\zeta^{-2}$，各小于相应下一级的 $l^2d$。所以用 (Fl8) 的同一证明可得
$$
 \mathbb E\operatorname{av}_i |n_i^k-n_i^{k-1}|^2
       +\mathbb E\operatorname{av}_b q_b^{\,k}(n_i^k)
                              \le C l_k^2d .                   \tag{Sb7}
$$
以后用 $Q(i)$ 表示含 $i$ 的 $L$ 块，$P(i)$ 表示含 $i$ 的 $K$ 块。

##### 四　控制大角漂移

在 $\tau_*$ 中写 $m_i^*=\omega_{\tau_*}(\sigma_i)$。先得两个测后支撑估计，概率是态中的谱概率，且对所有记录取平均。对每一分量，
$$
 \begin{aligned}
 \mathbb E\omega_{\tau_*}(\mathbf1_{\{|F_P^\alpha-y_P^\alpha|>2\zeta\}})
     &\le C\beta^{-1.725},\\
 \mathbb E\omega_{\tau_*}(\mathbf1_{\{|F_Q^\alpha-z_Q^\alpha|>2\theta\}})
     &\le C\beta^{-1.725}.
 \end{aligned}                                                  \tag{Sb8}
$$
第一行是 (Sb5)。第二行由 $L$ 的测后半宽至多 $\theta/2$ 开始，取 $h=\theta$。在余下 $L$ 层、直到 $A$ 的完整层和 $K$ 层，总均根误差至多
$$
 C\theta^{-2}\big(L^{-3}g^{-5/2}
              + A^{-3}\delta_A^{-1}+K^{-3}\zeta^{-5/2}\big).
$$
右端平方比 $\beta^{-1.725}$ 更小。这里 $g$ 仍取第一步的值。特别地，(Sb8) 对任意固定的 $P,Q$ 成立。

令 $a_P$ 为 $P$ 块上 $m_i^*$ 的平均值，$v_P$ 为其最近单位向量。由 (Sb8) 第一行，$\sum_\alpha\operatorname{Var}_{\tau_*} F_P^\alpha$ 至多 $C\zeta^2$ 加一个均值 $O(\beta^{-1.725})$ 的非负量。应用 (Tc10) 的块自旋平方下界、(Tc11) 的交换估计，得非负量 $b_i$ 使
$$
  1-v_{P(i)}\cdot m_i^*\le C\zeta^2+b_i,\qquad
  \mathbb E\operatorname{av}_i b_i
       \le C(K^2d+\beta^{-1.725}+\beta^{-2.9})
       \le C\beta^{-1.7}.                                      \tag{Sb9}
$$
具体地，先用 $1-|a_P|\le1-|a_P|^2$ 得块平均，随后用同一轴从块内平均点交换到 $i$，另加的 $h_{ij}$ 同样由块路径估计。这个站点式没有要求逐站的测量误差都有统一小量。

在近邻键上 (Tc6) 给
$$
 |\nabla_b m^*|
 \le C\big(|j_b^*|+\zeta\sqrt{h_b^{\tau_*}}\big)
            + C\sqrt{h_b^{\tau_*}(b_i+h_b^{\tau_*})}.
$$
这里以 $v_{P(i)}$ 为轴，另一端用 $q_j\le2q_i+16h_b^{\tau_*}$。前括号的平均平方由 (Tc5)、(Sb6) 至多为 $C\beta^{-2.65}$，末项的一次平均由 (Sb9) 至多为 $C\beta^{-2.1}$。沿任意长度 $O(L)$ 的固定位移的坐标路径求和，位移差本身至多二，用 $x\le u+v,\ x\le2$ 时 $x^2\le2u^2+4v$，得到
$$
 \sup_{|s|\le C L}\mathbb E\operatorname{av}_i |m_{i+s}^*-m_i^*|^2
       \le C(L^2\beta^{-2.65}+L\beta^{-2.1})
       \le C\beta^{-1.56}.                                     \tag{Sb10}
$$

由 (Sb8) 第二行，$\omega_{\tau_*}(F_Q)$ 与 $z_Q$ 的距离超过 $C\theta$ 的正部平方均值至多 $C\beta^{-1.725}$。对 $i$ 取遍 $Q$ 的任意固定倍扩大 $Q^+$，由 (Sb10) 可将该块均值换成 $m_i^*$，因为权至多 $C L^{-3}$，按所有 $O(L)$ 位移求平均即可。再对 $P(i)$ 的点平均，用 (Sb8) 第一行和 $\zeta=o(\theta)$，可换成 $y_{P(i)}$。又由 (Sb9) 知 $1-|m_i^*|\le C\zeta^2+b_i$。综上，记 $E_\theta(x)=(|x|-C_0\theta)_+$，对足够大的固定 $C_0$ 有
$$
 \frac1N\mathbb E\sum_Q\sum_{i\in Q^+}
 \big(E_\theta(m_i^*-z_Q)^2+E_\theta(y_{P(i)}-z_Q)^2+
                E_\theta(1-|z_Q|)^2\big)\le C\beta^{-1.56}.    \tag{Sb11}
$$
在最后一步可把 $b_i$ 截断到二。$C_0$ 可随固定扩大倍数增大。

为说明两次块平均的次序，记 $D_\delta(x)=(|x|-\delta)_+$，则 $D_\delta^2$ 为凸函数，且 $D_{\delta+\delta'}(x+y)\le D_\delta(x)+D_{\delta'}(y)$。若 $a_Q=\sum_jw_j(Q)m_j^*$，由权的上界与支撑有
$$
 \frac1N\sum_Q\sum_{i\in Q^+}\mathbb E|a_Q-m_i^*|^2
 \le C L^{-3}\sum_{|s|\le CL}\mathbb E\operatorname{av}_i
                  |m_{i+s}^*-m_i^*|^2 .
$$
所以 (Sb10) 适用于相应扩大的整块平均。再把 $i$ 换成 $P(i)$ 内的均匀点，只需将 $Q^+$ 再扩大固定倍数，因为合并 $P$ 内的起点后，每个终点的总权至多一。利用 (Sb8) 得到 (Sb11) 中 $y_{P(i)}$ 的项。



##### 五　把尾部控制传递到完整测量的末几级

一个谱投影的初级比较会用到近似对易。设 $X,X'$ 自伴，$P_0$ 支撑于 $X\le a$，$P_1$ 支撑于 $X'\ge a+s$，两者分别为相应谱投影或其谱子投影。则
$$
  \|P_1 P_0\|\le s^{-2}
       \big(\|X'-X\|^2+\|[X',X]\|\big).                          \tag{Sb12}
$$
事实上 $X'^2-2X'X+X^2=(X'-X)^2+[X,X']$。将左端多项式左右乘
$P_1e^{-t(X'-a)}$ 和 $e^{t(X-a)}P_0$，乘 $t$ 从零到无穷积分。在谱基下每对谱值的差平方恰消去，结果为 $P_1P_0$，范数上界如式。反向分离同理。

$K$ 层以后，给定到 $\tau_*$ 的记录而遗忘其后任一段从此起始的完整测量，(Fl4) 给逐站旋转的混合，每一站的总转角至多
$C\sum_{l\ge c\sqrt\beta} l^{-3}\delta_l^{-1}\le C\beta^{-3/4}$。
因此 $X=F_P^\alpha$ 经任一次此类旋转成为 $X'$ 后有
$\|X'-X\|\le C\beta^{-3/4}$，
$\|[X',X]\|\le C K^{-3}\beta^{-3/4}$。后式因不同站对易。对 (Sb8) 第一行的良好谱区间与旋转后偏差大于 $3\zeta$ 的两段谱区间使用 (Sb12)，交叠范数的平方至多 $C\zeta^{-4}\beta^{-3}=O(\beta^{-2.7})$。将原态按良好区间及其补拆开，使用两倍平方和，不必假设原态与该投影对易。故在后续完整测量中任何固定时刻，含末级结束，均有
$$
 \mathbb E\omega(\mathbf1_{\{|F_P^\alpha-y_P^\alpha|>3\zeta\}})
                 \le C\beta^{-1.725}.                          \tag{Sb13}
$$
$\omega$ 在此为该时刻的记录条件态。因旧 $y_P$ 给定时待估谱投影固定，可先遗忘新记录再估计。

取任一完整层 $l_k\le 3T$ 及其块 $C'$。对已测的 $K$ 块，置 $\lambda_P=\sum_{i\in P}w_i(C')$。逐分量有
$$
 \big\|F_{C'}^\alpha-\sum_P\lambda_P F_P^\alpha\big\|
                    \le C K/l_k=o(\theta).
$$
这由权的一阶差分界及支撑大小直接得到。这些同分量算符全都对易，在测量该分量之前按 (Sb13) 和 Jensen 不等式，$F_{C'}^\alpha-\sum_P\lambda_P y_P^\alpha$ 超出 $C\theta$ 的谱正部平方均值至多 $C\beta^{-1.725}$，其中谱正部指绝对值超过该界的部分。将 $\sum_P\lambda_P y_P$ 换成 $z_{Q(i)}$，$i\in C'$，在记录及站点上平均，超出 $C\theta$ 的正部平方代价至多 $C\beta^{-1.56}$。这是 (Sb11) 的加权平均，因为所有参与的 $P$ 在相应 $Q(i)^+$ 中，各站的合并权至多 $C/N$。用 (Sb3)，测得分量偏离其谱值超过 $\theta$ 的概率至多 $C\delta_{l_k}^4/\theta^4\le C\beta^{-2.9}$。三个分量各在自己的测量时刻作估计即可。连同 (Sb11) 对 $|z_Q|$ 的控制，转成最近单位向量得到
$$
 \mathbb E\operatorname{av}_i
 \mathbf1_{\{|n_i^k-z_{Q(i)}|>C\theta\}}\le C\beta^{-1.53},
 \qquad l_k\le3T .                                              \tag{Sb14}
$$
这里从正部平方转成概率损失 $\theta^{-2}=\beta^{0.03}$。

反向传至该完整层时，记 $C'(i)$ 为该层含 $i$ 的块。对每个非负数组 $d_{P,Q}$ 有
$$
 \frac1N\sum_i\sum_P\lambda_P(C'(i))d_{P,Q(i)}
 \le\frac C N\sum_Q\sum_{j\in Q^+}d_{P(j),Q}.
$$
事实上，按 $j\in P$ 展开 $\lambda_P$，固定 $j,Q$ 后至多 $C l_k^3$ 个 $i$ 能贡献，单个权至多 $C l_k^{-3}$，且 $j\in Q^+$。对 $d_{P,Q}=E_\theta(y_P-z_Q)^2$ 取均值即得 (Sb14) 中所用的比较。各处的放大倍数都可事先固定。

给定最初的 $\mathcal F$，写 $\bar m_i=\mathbb E(m_i^m\mid\mathcal F)$。按遗忘通道估计，
$$
 \sup_i |\bar m_i-m_i^0|\le C\beta^{-1.5},\qquad
 \sup_i |\bar m_i-\mathbb E(m_i^*\mid\mathcal F)|
                      \le C\beta^{-1.5}.
$$
第一式中 $K$ 层的额外项 $K^{-6}\zeta^{-2}=\beta^{-2.25}$ 更小。因此 (Sb11) 的 $m_i^*$ 项用条件 Jensen 即可换成 $\bar m_i$。于是
$$
 \mathbb E\operatorname{av}_i
 \mathbf1_{\{|\bar m_i-z_{Q(i)}|+|1-|z_{Q(i)}||>C\theta\}}
                         \le C\beta^{-1.53}.                   \tag{Sb15}
$$

##### 六　末级的双下概率

在末态 $\tau_m$，对每站 $i$ 写 $P=P(i)$、$n=n_i^m$，定义
$X_P=1-n\cdot F_P$。这是谱在 $[0,2]$ 的正算符。由 (Sb7) 及 (Fl7) 对扩大块的估计，
$$
         \mathbb E\operatorname{av}_i\omega_{\tau_m}(X_P)
                       \le C\beta^{-1.5}.                      \tag{Sb16}
$$
事实上每个 $P(i)$ 完全在 $i$ 所属的末级块的固定倍扩大中，在该末级块内把每点换为其 $P(i)$ 的均匀平均，只使合并权至多为一。

需将 (Sb13) 的坐标尾界换到事后选取的随机方向。由 (Sb11)、(Sb14)，除记录和站点总概率 $C\beta^{-1.53}$ 外，$|n-y_P|\le C\theta$。在这些良好记录和站点上，将 $F_P^\alpha-y_P^\alpha$ 写为 $B_\alpha+E_\alpha$。截断 $B_\alpha$ 取为自变量乘光滑截断，绝对值不超过 $3\zeta$ 时不变，超过 $4\zeta$ 时为零，故 $\|B_\alpha\|\le4\zeta$。则
$\mathbb E\operatorname{av}_i\omega_{\tau_m}(E_\alpha^2)\le C\beta^{-1.725}$
由 (Sb13) 成立，截断在所有记录上均可定义。取 $G=G(X_P)$，在 $X_P\le w$ 为零，在 $X_P\ge2w$ 为一，平滑过渡。虽 $n$ 依赖末态记录，但只需对每一记录计算一次算符界。由 (Sb4) 相同的 Fourier 估计，
$$
                 \|[G,B_\alpha]\|
             \le C w^{-2}\zeta^{-2} K^{-3}.
$$
对任意向量 $\psi$，由 $w\|G\psi\|\le\|GX_P\psi\|$ 和
$X_P=1-n\cdot y_P-\sum_\alpha n_\alpha(B_\alpha+E_\alpha)$ 得
$$
 w\|G\psi\|
 \le C(\theta+\zeta)\|G\psi\|+
      C w^{-2}\zeta^{-2} K^{-3}\|\psi\|+\sum_\alpha\|E_\alpha\psi\|.
$$
首项可吸收。平方后在态中取均值，加上坏记录，得
$$
 \mathbb E\operatorname{av}_i\omega_{\tau_m}(\mathbf1_{\{X_P\ge2w\}})
 \le C\big(\beta^{-1.53}+w^{-6}\zeta^{-4}K^{-6}
                             +w^{-2}\beta^{-1.725}\big)
 \le C\beta^{-1.53}.
$$
因此由 (Sb16) 和 $w=\beta^{-0.01}$ 得
$$
            \mathbb E\operatorname{av}_i\omega_{\tau_m}(X_P^2)
                                      \le C\beta^{-1.51}.       \tag{Sb17}
$$

现在对 $b=(i,j)$ 及 $n=n_i^m$ 写 $D_x(n)=(\Pi_x-n\cdot\sigma_x)/2$，表示物理下自旋投影。取 $r,s$ 为 $P(i)$ 内不等于 $i,j$ 的两个不同点。用交换 $P_{ir}P_{js}$，三角不等式及 $(I-P_{xy})^2=4h_{xy}$，得
$$
 \omega_{\tau_m}(D_i(n)D_j(n))
 \le C\omega_{\tau_m}\big(D_r(n)D_s(n)+h_{ir}+h_{js}\big).
$$
这里先在向量上比较投影范数，再取平方和态平均。对 $r,s$ 平均，首项由 $C\omega_{\tau_m}(X_P^2)$ 控制，因为各站同轴投影对易且 $2D_x(n)\le1-n\cdot\sigma_x$。另两项按站平均至多 $C K^2d$，由扩大的 $K$ 块路径比较。故
$$
 \mathbb E\operatorname{av}_b\omega_{\tau_m}
             (D_i(n_i^m)D_j(n_i^m))\le C\beta^{-1.51}.         \tag{Sb18}
$$



##### 七　径向归一化和横向流

取光滑映射 $\mathcal N$ 定义于闭单位球，模至多一，在 $|v|\ge1/2$ 等于 $v/|v|$，在 $|v|\le1/4$ 为零。写
$$
        U_i=\mathcal N(\bar m_i),\qquad L_i=D\mathcal N(\bar m_i).
$$
本节证明
$$
 \nabla_b U=-4 n_i^0\times j_b^0+r_b,\qquad
 \mathbb E\operatorname{av}_b |r_b|
 \le C\left(\beta^{-2.005}\sqrt{\log\beta}
                       +\beta^{-0.125}/R\right).               \tag{Sb19}
$$
左边及主项都只依赖 $\mathcal F$。注意
$\mathbb E\operatorname{av}_b|\nabla_b\bar m|^2\le C d$，因磁化差的算符在交换下为奇，故末态均值平方由 $C h_b^{\tau_m}$ 控制，再用条件 Jensen。由 Taylor 公式可用 $L_i\nabla_b\bar m$ 代替左边，一次平均误差仅 $O(d)$。

对任意单位向量 $n$，记 $P_n^\perp=I-nn^\top$。对任意态 $\xi$，(Tc6) 还可横向加强为
$$
 |P_n^\perp(\nabla_b m+4n\times j_b)|
 \le C\sqrt{h_b^\xi\,\omega_\xi\big(
          D_i(n)D_j(n)+I-\Pi_i\Pi_j\big)}.                      \tag{Sb20}
$$
相应算符交换奇且消灭双上向量，这是 (Tc6) 的算符计算。在两站物理对称空间中，它还消灭沿 $n$ 总磁量子数为零的向量，因为横向分量只改变该量子数 $\pm1$，而两站物理反对称空间只有权零。两站物理空间及其补均保持不变。故在对称侧只余双下和惩罚部分。用态 Cauchy 不等式即得。

在末级应用 (Sb20) 和 (Sb18)，横向误差一次平均至多 $C\beta^{-2.005}$。对平行误差，若 (Sb14)、(Sb15) 中的偏差均在界内，则 $|L_i n_i^m|\le C\theta$，因为此时 $|\bar m_i|\ge1/2$ 且 $L_i=P_{\widehat{\bar m_i}}^\perp/|\bar m_i|$。用 (Tc6)、(Sb7) 得平行误差乘 $L_i$ 后的一次平均至多 $C\theta\sqrt{d\,l_m^2d}$。例外处用 $C\sqrt{h_b^{\tau_m}}$，代价至多 $C\sqrt{d\beta^{-1.53}}$。所以可从
$-4L_i(n_i^m\times j_b^m)$ 的条件均值起，逐级换轴退回 $\mathcal F$。

对 $l_k\le T$，记 $n=n_i^k,\ n'=n_i^{k-1}$，$a=n-n'$。除概率至多 $C\beta^{-1.53}$ 外，两轴与 $\widehat{\bar m_i}$ 的距离均至多 $C\theta$，由 (Sb14)–(Sb15) 及 $l_{k-1}\le3T$ 即见。在良好处利用
$n\cdot a=|a|^2/2$，得
$$
 |L_i(a\times j_b^k)|
   \le C\big(\theta |a|\,|j_b^k|+ |a|\,|n\cdot j_b^k|\big).
$$
确实两个关于 $n$ 的横向向量的叉积平行于 $n$，其余项用 $|a|\le C\theta$。用 $|j_b^k|\le C\sqrt{h_b^{\tau_k}}$、(Tc6) 及 (Sb7)，良好处一次平均至多 $C\theta l_k d$。其余处至多 $C\sqrt{d\beta^{-1.53}}$。按减半尺度合计
$$
 C\theta T d+C(\log\beta)\sqrt{d\beta^{-1.53}}
                               \le C\beta^{-2.005}.
$$
对 $l_k>T$，如 (Fl10) 的证明，用 (Sb6)、(Sb7) 及 (Tc5) 直接估计换轴代价，总和至多
$$
 C\left(\frac{B\sqrt d}{R}+
      \sqrt{\frac{d\log\beta}{\beta T}}+
                A\sqrt d\,\beta^{-1.325}\right).
$$
最后一项只在 $K$ 层后出现。三项分别为 $O(\beta^{-0.125}/R)$、$O(\beta^{-2.005}\sqrt{\log\beta})$ 和 $O(\beta^{-2.015})$。

还需改进 (Fl11)，否则仅遗忘记录就会产生 $\beta^{-2}$ 误差。对一次完整块测量，三分量使用同一序列 $a_j$。在两站物理子空间，对 $X=J_b$ 的任一分量，将遗忘三轴后的作用同时展开到二阶。置 $F_\alpha=w_i\sigma_i^\alpha+w_j\sigma_j^\alpha$，
$\mu_2=\sum_s a_s^2 s^2$。由 (Fl4) 的对称性，
$$
       X\ \longmapsto\
 X-\frac{\mu_2}2\sum_{\alpha=1}^3[F_\alpha,[F_\alpha,X]]
                 +O(l^{-12}\delta_l^{-4}).
$$
余项为算符范数界，因三阶奇项消去、各旋转角至多 $C l^{-3}\delta_l^{-1}$，三次通道的二阶交叉乘积也属于四阶余项。二阶项交换奇。事实上物理双站上 $X=J_b^\nu$ 是双线性的 Pauli 组合，且在共同旋转下为向量算符。因此
$$
 \sum_\alpha[\sigma_i^\alpha,[\sigma_i^\alpha,X]]
 =\sum_\alpha[\sigma_j^\alpha,[\sigma_j^\alpha,X]]=8X,\qquad
 \sum_\alpha[\sigma_i^\alpha+\sigma_j^\alpha,
                 [\sigma_i^\alpha+\sigma_j^\alpha,X]]=8X .
$$
末式也由 $[\sigma_i^\alpha+\sigma_j^\alpha,J_b^\nu]
=2{\rm i}\sum_\mu\varepsilon_{\alpha\nu\mu}J_b^\mu$ 直接得到。相减便有
$$
       \sum_\alpha [F_\alpha,[F_\alpha,X]]
                  =8(w_i^2+w_j^2-w_iw_j)X .
$$
这里三轴须用相同的二阶频率矩。物理双站的二阶改动仍交换奇，补空间则只用概率界。后者无交叉项，因为 $\Pi_i\Pi_j$ 与流及遗忘通道中的每个酉均对易。

各块依次执行，固定键每级只受有界个块作用。于是本级对平均流的条件均值改动在物理部分至多
$$
          C l^{-6}\delta_l^{-2}\sqrt{h_b^\xi}
                         +C l^{-12}\delta_l^{-4},
$$
其中 $\xi$ 为该级前的态。可把本级所有二阶项直接相加，交叉项仍入四阶余项。双站物理空间的补对改动的贡献至多 $C\omega_\xi(I-\Pi_i\Pi_j)$。逐级一次平均求和，总代价至多
$$
 C\big(\beta^{-1.5}\sqrt d+\beta^{-3}+\beta^{-2.9}\log\beta\big).
$$
$K$ 稀疏层的改动用前述二站范数界仅 $O(\beta^{-2.25})$。

具体退级时，先把 $n_i^k$ 换为 $n_i^{k-1}$，再对上一级记录取条件均值。外面的 $L_i$ 及新轴此时已知，流按刚证的改动界换为 $j_b^{k-1}$。若有插层，先退完整层再退插层。最后只剩 $-4L_i(n_i^0\times j_b^0)$。由 $B$ 层 (Fl7)、第一步稀疏通道及 (Sb15) 前的单站界，
$$
 \mathbb E\operatorname{av}_i\big(1-n_i^0\cdot \bar m_i\big)
  +\mathbb E\operatorname{av}_b q_b^0(n_i^0)\le C B^2d .
                                                               \tag{Sb21}
$$
用 $D\mathcal N(n_i^0)=P_{n_i^0}^\perp$、二阶导数有界及 (Tc5)、(Sb6)，去掉 $L_i$ 的代价至多 $C B\sqrt d/R$。这就证明 (Sb19)。

##### 八　通过极限

由 (Sb1)，(Sb19) 右端乘 $R$ 仍趋零，且 (Sb6) 第一行的附加项乘 $R^2$ 趋零。由 (Sb21)，$\mathbb E\operatorname{av}_i (1-|U_i|+|U_i-m_i^0|^2)\le C\beta^{-0.25}$。当起始态来自 (Tc8) 时，$U$ 在连续检验下依概率趋于相同目标。确实，第零级完整和稀疏通道对任一至多两站的期望改动一致趋零，因而 (Tc8) 的二阶集中传至 $\tau_0$ 的条件均值；上式再将其换为 $U$。

按 (Fl10)–(Fl13) 后的记录选择，得 $\tau_0$ 满足 $D_{\tau_0}/(\beta R)\le s+\epsilon$、$U$ 弱趋于目标，$R\operatorname{av}_b|r_b|\to0$，且 (Sb21) 及上一段的逐记录量趋零。由 (Sb19)、(Tc5)，$R\operatorname{av}_b|\nabla_b U|$ 有界，格胞常值延拓在 $L^1$ 中预紧，极限为单位向量场。在 (Tc4) 取
$A_b=4n_i^0\times\psi_\alpha(i/R)/R$，二次项用 (Sb21) 和 (Tc6)，一次项用 (Sb19) 及分部求和。所得下界正是 (Tc14)。令 $\epsilon$ 趋零给出 (Ht6) 的闭集上界。

若以 $\rho_R$ 起步，(Sb6)、(Sb19) 和 (Tc5) 还给
$$
 \mathbb E\left[\frac{D_{\tau_0}}{\beta R}
       +R\operatorname{av}_b|\nabla_b U|
       +\operatorname{av}_i(1-|U_i|+|U_i-m_i^0|^2)\right]
                          =o(1/\log R).
$$
选择一份记录，沿坐标平移平均可得
$1-|\operatorname{av}_i U_i|=o(1/\log R)$。若 $p$ 为该均值的方向，则 $\operatorname{av}_i|U_i-p|^2=o(1/\log R)$。再由 (Sb21) 的逐记录小量（选择记录时将其中两项一并加入上式），
$\operatorname{av}_i(1-|m_i^0|^2)=o(1/\log R)$，于是
$2(1-p\cdot m_i^0)=|p-m_i^0|^2+1-|m_i^0|^2$ 给出 (Tc15) 所需的总极化界。用 (Tc15)–(Tc18) 的随机标架与 (Tc19) 后的变分论证即得其余结论。若改用 (Fr1)–(Fr2)，应在选择记录时另把 (Sb21) 的两项和 $\operatorname{av}_i(1-|U_i|+|U_i-m_i^0|^2)$ 各自除以其幂次期望上界加入选择，令这些量各保留 $O(\beta^{-1/4})$。这是将各非负量按各自上界归一后一起用平均值选样。如此 $1-|m_i^0|^2$ 的平均才具有 (Fr1) 所需的幂次衰减，$U$ 的位移差则按 (Fr1) 后的格胞论证估计。这里仍未将温度极限与体积极限任意交换。

#### 第 11 章　符号可变的弱场和热力学次序下的全剖面上界

##### 一　结论与输入

采用 (Sl1)–(Sl3)、(Tc2) 的模型，取偶周期盒。以下用原篇已经列为条件的 [Sph] 稀疏缺孔估计、有限坏集绕行引理及前文已证的有限图恒等式。另有一条可选加强使用同文引理 5.1。为隔离外部输入的量词，写明实际所需的条件。对均匀第三轴场 $b\sum_x S_x^3$，$w=e^{-b}, q=1-w$，沿用原篇 (B1) 之前的钉和孔。对于 (L3) 证明中那种稀疏列表及下文同类型的稀疏列表，要求
$$
 \Pr_b(\text{列表的全部站都不是孔})\le\beta^{-9|A|/10},
 \quad |A\cap B_r|\le C_s(1+r)^{1/100}.
 \tag{Ph1}
$$
这里 $A$ 是列表中互异站的集合，$C_s$ 是先选定的绝对常数，可按证明取大。用到 (Ph1) 的场仅包括
$$
 b\in[l^{-13/5},2l^{-13/5}],\quad
   \beta/2\le l\le 2(R^2/\beta)^{9/25},
 \qquad b=\lambda\beta/R^2\quad(\lambda\ge1\text{ 固定}).
 \tag{Ph2}
$$
以下保留 [Sph] 的预印本前提。命题 3.1 的陈述在给定逆温后才指定盒长下限。这里用其证明核对阈值，限于 $S=1/2$、固定充分大的 $C_s$、充分大 $\beta$ 和偶数 $R\ge\beta^2$。按该文 §2.1 (2.2)、§3.1 (3.1)，单槽无向键率为 $1/2$，$b$ 是指数内的无量纲第三轴场，切口的矩阵在去掉因子 $e^{b/2}$ 后为 $\operatorname{diag}(1,w)$。对 (Ph2) 第一类场，
$q\ge b/2\ge c\beta^{117/125}R^{-234/125}$，第二类固定 $\lambda$ 的场有 $q\ge\beta/(2R^2)$，均大于 $R^{-5/2}$。

在 [Sph] 第 3 节置 $L=R$，$A_{\rm loc}=\lceil C_{\rm loc}\beta\rceil$ 为其局域化尺度。于是 (3.7) 的 $11A_{\rm loc}+M_*<\lfloor R/4\rfloor$ 和引理 3.5 截流所需的 $A_{\rm loc}\ll R$ 均成立。按其 §1.4 及引理 3.2–3.5，此处 $c,C$ 只依赖自旋和固定几何，(3.10) 在大 $\beta$ 一致，(3.11) 为 $O(\beta^{-12/5})$ 加拉伸指数尾。写 $\alpha=1/100,k=199/100$，测试点数 $m_T\le C R^\alpha$。其 (3.20) 末项满足
$$
 C m_T R^{1-2k}/q\le C R^{-47/100}\le C\beta^{-94/100}.
$$
其余多项式项的指数为 $-12/5,-149/100,-99/100$。因此整个上界为 $o(\beta^{-9/10})$，对额外钉集及时间网格一致。按原文 (3.14) 完成同一有限向下归纳，将所需确定时刻置于网格即可在本区间用其 (3.3)，即 (Ph1)。这一选择只针对命题 3.1，不改变其他固定温度定理的量词。

每次使用 (Ph1) 时，列表在同一确定时刻预先指定，球计数对所有中心及半径成立。对随机选取的见证须逐个固定后求和。本文不在零场直接使用缺孔概率。

**定理。** 在此条件下，$\beta\to\infty$、$\beta\le\sqrt R$，无须再对 $R$ 给出关于 $\beta$ 的上界。对每个弱闭集 $F$，
$$
 \limsup (\beta R)^{-1}\log\Pr_{\rho_R}\{Y_R\in F\}
      \le-\inf_F I.
 \tag{Ph3}
$$
因而在该预印本前提下，亦得先取 $R\to\infty$ 的上极限、再令 $\beta\to\infty$ 的同一结论。若此迭代上极限违例，逐个 $\beta$ 取超过 $\beta^2$ 且保有严格违例余量的充分大偶盒，即与 (Ph3) 矛盾。没有给出固定有限温度下精确的率函数。证明分两段。先以可变号的横场估计排除从介观尺度至宏观尺度的模长损失。再以强度 $\lambda\beta/R^2$ 的单位方向场把方向变化换成相邻软钉的角差，最后取 $\lambda\to\infty$ 恢复锐常数。两处都无需扣除总热能。

##### 二　有限图的四个基本事实

设 $N=R^3$，$H_t$ 是已触钉圈的孔在时刻 $t$ 所占站集，$H=H_\beta$。这里 $H$ 是站集而非哈密顿量。给定未触钉圈的曝光，记提议链一周核 $K$，$T=q(I-wK)^{-1}$，在孔外补零，$\eta=\Pr_b(0\in H)$，$P=\mathbb E_b T/\eta$。固定图给定圈长 $d$ 时，整圈中钉的概率恰为 $(1-w^d)/(1+w^d)$，各圈独立。故标了是否中钉的圈和时钟联合律在时间圆上平稳，(Ph1) 在任一确定时刻可用。时间反向和空间平移使 $P$ 为对称卷积概率核。记 $X_f=\sum f_i S_i^1$。用普通求和内积，以下均在有限盒中。

1. 由 (B2) 后的横向恒等式，实列 $f$ 满足
$$
 0\le 2q\langle X_f^2\rangle_b
 \le\mathbb E_b\langle f,T f\rangle\le \|f\|_2^2 .
 \tag{Ph4}
$$
中间差为 $q\eta\|f\|_2^2/2$。对任意实列亦有
$$
 \operatorname{Var}_b\Big(\sum f_i1_{i\in H}\Big)
       \le C q^{-1}\|f\|_2^2 .
 \tag{Ph5}
$$
对非负列，给定图钉后 $S_i^3$ 的条件均值是 $1_{i\in H}/2$。用原篇卷二《从横向二次型到稀疏孔与单源势》式 (2) 后的纵向方差界。一般列先拆正负，再用方差平方根的三角不等式和 (Ph4)。这里未用符号可变的横场高斯母函数上界。

2. 对 $|f_i|\le1$，令 $u=T f$，$u_t$ 是沿提议链从 $t$ 对末端 $u$ 作反向热延拓，$u_0=K u$。在孔的强制搬运上值随孔不变，孔间热演化率为每键 $1/2$。令
$$
 E_e=\int_0^\beta 1_{e\subset H_t}|D_e u_t|^2dt,\qquad
 \mathcal E=N^{-1}\mathbb E_b\sum_e E_e .
$$
$D_e$ 为正向差分，每条无向键只计一次。由 (I3)、$u-Ku=(q/w)(f_H-u)$ 及收缩，
$$
 \sum_e E_e=\|u\|^2-\|Ku\|^2
 \le (2q/w)\Re\langle u,f_H-u\rangle\le Cq N.
 \tag{Ph6}
$$
复列取实虚两部分相加。若 $f_i=e^{\mathrm i k\cdot i}$，记 $p=P(k)$。由时间反向及 (Ph4)，$0\le p\le1$。在每站条件于为孔用 Jensen，得到
$$
 \mathcal E\le (2q/w)\eta p(1-p).
 \tag{Ph7}
$$

3. 对实列 $g$，令 $i\to j$ 表示沿轨道相邻的实际钉。原篇 (B10) 前的条件两钉公式给
$$
 \mathbb E_b\sum_{i\to j}(g_i-g_j)^2
       = 2(q/w)\eta\langle g,(I-P)g\rangle .
 \tag{Ph8}
$$
对任意不交 $A,B$，$A$ 至 $B$ 的有向钉边数 $J$ 是若干独立 Bernoulli 之和，见续篇第 20 章 (An6) 的有限图证明。故任意 $r>0$ 有 $\log\mathbb E_b e^{-rJ}\le-(1-e^{-r})\mathbb E_b J$。

4. 实际带场图的 $k$ 阶桥阶乘密度至多 $C^k$，常数与 $\beta$ 和 $q$ 无关，因为插一座桥合圈或分圈，圈权比至多二。以下用它估计稀疏列表、时间间隔和有序路。所有坏集及代表可读实际时钟，不把提议链当成原时钟的条件律。

##### 三　切口上的延拓和低频的锐界

先给两个尺度都能使用的细格估计。在指定时刻 $t$ 取向前或向后一段长度 $s\le s_*$ 的时间，要求位于 $[0,\beta]$ 内。称站坏，若在 $t$ 不为孔，或这段内有实际桥触及它。按最大格距八连通。原篇 (L3) 的见证列表证明给出坏分量直径尾 $C\exp(-c h^\nu)$，直到 $h=R/10$，常数对 $s\le s_*$ 及大 $\beta$ 一致。确实按固定大倍率递归分叉，每一列表有一半缺孔或一半有桥，分别用 (Ph1) 和不交星上的阶乘界，取 $s_*$ 充分小。并有单站坏概率 $O(\beta^{-9/10}+s)$。

按 (L5)、(I5) 及 [Sph] §4.4 的有限坏集几何，膨胀四格填洞，取极大填充体。若有直径大于 $R/100$ 的分量，置延拓为零，该事件概率 $O_M(R^{-M})$ 对任意固定 $M$ 成立。正常时体外站取自身，体内站映到外边界所选好代表，延拓值 $U_t$ 取该代表上的 $u_t$。这里直径检验用周期距离，先排除上述例外，再把每一局部分量及邻域提升至覆盖格。由于各分量直径不超过 $R/100$，相交或相邻的两个膨胀包围盒可在同一周期副本中判断包含性及邻接。所需的有限集结论也可在固定格点周围半径 $R/4$ 的窗口内应用，只保留从该点距离 $R/8$ 以内能遇到的整分量。所得代表映射仅施行一次。两个不同极大体的外边界代表可能落入对方体内，相邻键的路径此时沿第一外边界、逆过该键、再沿第二外边界拼接。对任意站，受填充影响的概率
$$
 \le C(\beta^{-9/10}+s)^{1/2}+O_M(R^{-M}).
 \tag{Ph9}
$$
事实上有一坏站在距根 $O(1+h)$ 内，其分量直径 $h$，对该站的坏概率和直径尾取几何平均后求和。相邻两代表之间有简单好站路，最大位移 $J$ 具有相同类型的拉伸指数尾，由 (L5) 的几何证明可直接得到。

相邻好站间有
$$
 |D_e u_t|\le C s^{-1/2}
 \left(\sum_{e'\sim e}\int_{\text{该时段}}
        1_{e'\subset H_r}|D_{e'}u_r|^2dr\right)^{1/2},
 \tag{Ph10}
$$
求和含该键和触及其两端的键。因为两站在整个时段内不动，热方程的时间导数由相邻差分绝对值之和控制，先在时段取平均再用 Cauchy 即得。用在好站路上时按每条路键到原键的位移分壳，以 Cauchy 将出现该路键的指示和局部能量分开。对全部原键作空间平均后每个位移的能量均同样受整体能量平均控制，不要求 $f$ 平移协变。壳权至多 $C(1+h)^3\Pr(J\ge h)^{1/2}$，可求和。特别地在 $t=\beta$，取固定 $s=s_*$，得到
$$
 N^{-1}\mathbb E_b\sum_e|D_e U_\beta|\le C\sqrt{\mathcal E}.
 \tag{Ph11}
$$
为使 (Ph9) 的损失也随 $\beta$ 消失，此式可改用 $s=\beta^{-1/8}$，右端乘 $C\beta^{1/16}$。

现在取 $k=2\pi n/R$，$n\in\mathbb Z^3$ 固定，$b=\lambda\beta/R^2$。取 $s=\beta^{-1/8}$，在 $0\le t\le\beta-s$ 用向前时段。仅对至少一端受填充影响的原键求和，刚才分壳证明中出现路键的概率还可和 (Ph9) 取几何平均，故
$$
 \frac1{\beta N}\int_0^{\beta-s}
 \mathbb E_b\sum_{\rm 受影响的键}|D_e U_t|\,dt
       \le o(1)\sqrt{\mathcal E/\beta}.
 \tag{Ph12}
$$
此处先在空间、图和时间联合平均上用 Cauchy。每个时刻的能量被长度 $s$ 的时窗覆盖至多 $s$ 的时长，恰抵消 (Ph10) 的 $s^{-1/2}$。这使常数趋于零。

另一方面，
$$
 (\beta N)^{-1}\int_0^{\beta-s}
       \mathbb E_b\langle f,U_t\rangle\,dt=\eta p+o(1).
$$
由 (Ph9) 可先换回孔上的 $u_t$，其余补零。沿热段，归一配对变化至多 $C\sqrt{\beta\mathcal E}$，由热方程及 Cauchy。一次强制跳的配对变化至多 $C|k|/N$，平均共有 $O(\beta N)$ 次。两误差都是 $O_{n,\lambda}(\beta/R)=o(1)$。末端配对均值为 $\eta p$。对延拓作分部求和，未受影响的键以 Cauchy 和 (Ph6) 控制，其他键用 (Ph12)。把三个正向差分的配对作为一个向量取欧氏范数，得到
$$
 \Big(\sum_j |e^{\mathrm i k_j}-1|^2\Big)^{1/2}
      |\eta p+o(1)|\le(1+o(1))\sqrt{\mathcal E/\beta}.
$$
$\eta\to1$ 由 (Ph1)。合并 (Ph7)，对 $p$ 的任一子列极限解此二次不等式，得
$$
 \limsup P(2\pi n/R)\le
          \frac{2\lambda}{2\lambda+|2\pi n|^2}.
 \tag{Ph13}
$$
未将只有固定温度、$R\sqrt b\to\infty$ 的扩散定理外推至这里。

##### 四　任意块内零和横场的定量二次估计

取 (Ph2) 中的 $b\in[l^{-13/5},2l^{-13/5}]$，令 $|f|\le1$ 为确定实列，在边长至多 $C l^{107/100}$ 的一族分割长方块上分别零和。存在绝对 $c>0$ 使
$$
 \frac bN\langle X_f^2\rangle_b\le C l^{-c}.
 \tag{Ph14}
$$
在此范围 $q\ge c R^{-1.872}$， $q^{-9/20}=O(R^{0.8424})=o(R)$。先在切口把 $u$ 延拓为 $|U|\le1$，记
$$
 A=N^{-1}\mathbb E_b\sum_{i\in H}|u_i-U_i|,\qquad
 B=N^{-1}\mathbb E_b\sum_e|D_e U|.
$$
用边长在 $[m,2m]$ 的辅助分块，$m=\lfloor q^{-9/20}\rfloor$，显然 $m=o(R)$。每个辅助块上以 $U$ 的普通块平均替代，$L^1$ 平均损失至多 $Cm B$，由逐坐标路径望远镜即得。剩余只须估计每辅助块内 $\sum f_i1_{i\in H}$ 的绝对值期望，无须与 $U$ 独立。其均值由跨块边界的厚 $O(l^{107/100})$ 层控制，中心部分用 (Ph5)。由 (Ph4) 得
$$
 b\langle X_f^2\rangle_b/N
 \le C\left(A+mB+l^{107/100}/m+(qm^3)^{-1/2}\right).
 \tag{Ph15}
$$
最后两项均为 $O(l^{-c})$。

若 $l\le\beta^{10000}$，用 (Ph9)、(Ph11) 的 $s=\beta^{-1/8}$ 版本和 (Ph6)，得 $A\le C\beta^{-1/16}$，$B\le C\beta^{1/16}\sqrt q$。故 $A\le C l^{-1/160000}$，$mB\le C l^{-13/100+1/16}$。特别这里的指数虽小却是绝对的。只靠此方法，在更大 $l$ 会有一个与 $l$ 无关的误差。下证 $l>\beta^{10000}$ 所需的加强。

**大尺度上的延拓。** 用边长 $[d,2d]$ 的粗格，$d=\lceil C_0\beta\rceil$，$C_0$ 充分大。粗盒称坏，若在其 $20d$ 邻域内出现以下任一事件。

* 切口有半径 30 的细格球含六个不同缺孔站。
* 有从该邻域出发、时间严格递增或严格递减、长度至少 $\lfloor d/10\rfloor$ 的实际桥路。
* 紧接切口之前的 $\beta^{-8}$ 时段有触及该邻域的桥。

粗格坏分量直径尾与 (L3) 同型，常数可统一选取。具体地，按 (L3) 固定大倍率和充分大初始半径，分叉列表的叶点在粗格上两两距离至少 100。对第一项，每叶点至多 $C d^3$ 种见证，每个选定的六站族组合在细格上仍满足 (Ph1) 的球计数，因为每个细格半径 $h$ 的球只可能收到半径 $C(1+h/d)$ 粗格球中叶点的见证，每叶至多六站，且不同叶的见证互异。因此固定 $C_s$ 可以在选 $\beta$ 前统一取大，多点代价至多每叶点 $C d^3\beta^{-54/10}$。第二项截成指定长度 $j=\lfloor d/10\rfloor$ 的路，用不交空间区域的阶乘矩和各自的有序单纯形，每叶点代价至多 $C d^3(C\beta)^j/j!$。第三项同法付 $C d^3\beta^{-8}$。任一全坏列表至少三分之一属同一种，按该类求和即有统一尾界。几何填充和周期例外照第三节在粗格上作，例外概率 $O_M((R/d)^{-M})$。

每个体外好盒选定一个切口孔，体内用外边界的好盒代表，周期例外时延拓置零。令 $U$ 为代表上的切口 $u$。好盒邻域内距离 $O(d)$ 的相关切口孔可由长至多 $C d$ 的局部孔路接通。说明这个确定性事实。在一条坐标折线上，每个缺孔站可换为一个相邻孔，因为其邻域至多五个缺孔。相邻两代表距离至多三，以第一点为中心在最大距离 5 至 10 选一个无缺孔的立方壳，必有一层可用。两点各自的六条正负轴向线段通到此壳，内部互异，至少一条不受阻。在壳上连接即可。跨越几个好盒先按相邻盒分段。全部绕行都落在所检查的邻域内。用 (Ph10) 的 $s=\beta^{-8}$ 及粗格填充体的绕行路，得到
$$
 B\le C\beta^{20}\sqrt q+O_M((R/d)^{-M}).
 \tag{Ph16}
$$
具体地，相邻站的代表间用简单细格路比较。路上细键至原边距离至多 $C d(1+J)$，$J$ 的拉伸指数尾一致。按细格位移求和并用 Cauchy，如 (Ph11)，产生至多 $C d^3$，再乘 $C\beta^4$ 和 $\sqrt{\mathcal E}$ 已足够。

为估计 $A$，置 $h=\lfloor q^{-1/1000}\rfloor$。在当前范围 $d=o(h)$、$h=o(R)$，$\beta\le h$。对指定根 $x$，除概率 $O(h^{-2})$ 事件，所在填充体、比较至代表所需的好盒边界路及各扩大邻域均落在半径 $C h$ 球内。这里使用粗格尾和 $h/d\ge c h^{1/2}$。再排除该球及邻层中实际桥多于 $h^6$、两桥时距小于 $h^{-15}$ 或桥距切口小于 $h^{-15}$ 的事件。用阶乘界，概率至多
$$
 C(\beta h^3 h^{-6}+\beta h^6 h^{-15}+h^3 h^{-15})\le C h^{-2}.
$$
下述比较在余下事件上确定成立。

若根在孔中且所在盒为体外好盒，切口即能作好路比较。否则从根孔沿实际圈正向走至首次空间出体。若从未出体，则根所在圈长度至多 $C h^3$。先只留下实际未标记图中的这一长度限制，再取中钉概率，代价至多 $C b h^3$。若出体，至此至多已经绕行 $C h^3+1$ 周，因为切口位置在闭合前不重复。终点位于好盒，沿孔骨架追至末端切口，只跟随强制搬运。由好盒的有序路限制，位移至多 $d/10+1$。该切口孔用好盒及填充体边界好路接至所选代表。以上所有键均在距根 $O(h)$ 的球内。

写 $E_x^+=\sum_{\operatorname{dist}(e,x)\le C h}E_e$，必要时增大绝对常数。沿每个无跳时段，$u_t$ 的变动不超过 $C\sqrt{\beta E_x^+}$，强制搬运不改变值。实际孔间交换时由其前方长 $h^{-15}$ 的无桥时段和 (Ph10)，跳前相邻两值差至多 $C h^{15/2}\sqrt{E_x^+}$。每次过切口差至多 $Cq$，因 $u-Ku=(q/w)(f_H-u)$。最后的好路可取简单路。每一周至多 $h^6$ 座桥，故
$$
 |u_x-U_x|\le C h^{20}\sqrt{E_x^+}+C h^3 q .
$$
这一步只用了真实圈提供的比较路径，未要求提议链以一定正概率完整走完一周。由 (Ph6) 取平均，
$$
 A\le C(h^{-2}+b h^3+h^{22}\sqrt q).
 \tag{Ph17}
$$
(Ph16) 乘以 $m$ 后亦是 $O(l^{-c})$，因为 $l>\beta^{10000}$ 且 $m\sqrt q\le q^{1/20}$。代入 (Ph15) 完成 (Ph14)。

##### 五　从小二次项到可求和的有符号压力

此步利用原篇 (H3)–(H4) 的解析结构，但必须有定量余量，才能在任意多尺度上使用。先给一个初等引理。

**引理。** $g$ 在固定圆盘内解析，实系数、偶、$g(0)=0$，且
$$
 \Re g(z)\le g(\Re z)\le C|\Re z|,\qquad 0\le g''(0)\le\epsilon .
$$
则有绝对小半径 $r_0>0$ 和常数 $c,C'>0$，使充分小 $\epsilon$ 下
$$
 \sup_{|z|\le r_0}|g(z)|\le C'\exp[-c(\log(1/\epsilon))^{1/3}].
 \tag{Ph18}
$$
常数只依赖给定圆盘和上界。由实部上界和原点锚定，缩小圆盘、重标并除以常数后可设 $g(z)=\sum_{j\ge1} a_j z^{2j}$，$|a_j|\le1$，$|a_1|\le C\epsilon$。例如对正实部函数取分式映射并用 Schwarz 即有该界。取 $m=\lfloor(\log(1/\epsilon))^{1/3}\rfloor$，$D=10\log(2m)$，$A_j=\exp[-D(m-j)_+^2]$。有 $|a_1|\le A_1$。若最大比值 $|a_j|/A_j>1$，它在 $2\le j< m$ 达到。令 $r=\exp[-D(m-j)]$，则
$$
 \sum_{i\ne j}|a_i|r^{2i}\le C e^{-D}|a_j|r^{2j}.
$$
对 $i\le m$ 每项比值至多 $e^{-D(i-j)^2}$，其余是几何尾。若 $a_j<0$，这与 $g(r)\ge0$ 矛盾。若 $a_j>0$，取 $z=r e^{\mathrm i\pi/j}$，则 $\Re g(z)-g(\Re z)$ 的主项至少是 $c j^{-1}|a_j| r^{2j}$，仍矛盾。故全部 $|a_j|\le A_j$，在 $|z|\le1/2$ 将前后半段分开即得 (Ph18)。为核对上述非负性，仅由原不等式亦可推出，因为对实 $x$ 在 $y=0$ 有 $\partial_y^2\Re g(x+\mathrm i y)=-g''(x)\le0$，故 $g$ 凸且偶。

记 $Z=\operatorname{Tr}e^{-\beta H_R}$，$M_3=\sum_i S_i^3$，$b=l^{-13/5}$。在任一 $1\le a\le2$ 的场 $ab$ 下，
$$
 g(z)=(bN)^{-1}\log\langle e^{z b X_f}\rangle_{ab}.
$$
由 (H3) 后的圆盘收缩，$|\Im z|<1/3$ 内无零。$g$ 为偶，测量律给 $\Re g(z)\le g(\Re z)\le|\Re z|/2$，(Ph14) 给 $g''(0)\le Cl^{-c}$。取 $t=r_0 b/2$。为撤去选向场，在 $\Re a>0$ 考察
$$
 F(a)=\frac1{bN}\log
 \frac{\operatorname{Tr}e^{-\beta H_R} e^{abM_3} e^{tX_f}}
      {\operatorname{Tr}e^{-\beta H_R} e^{abM_3}}.
$$
两个对数均由正实轴取实支。无零性仍由同一证明，实横场在第三轴基为圆盘自同构，复对角层以 $e^{-b\Re a}$ 收缩。对 $0< a_0\le 2$，在 $|a-a_0|\le a_0/2$ 有 $|F|\le C$。确实两个迹各除以 $Z$，归一对数的实部在 $|a-a_0|<3a_0/4$ 一致有上界，由算子范数即可。在正实 $a_0$ 处有绝对下界，因纵场与 $H_R$ 对易，横场指数夹在两个标量之间。按前述分式映射控制整个内圆盘。

由 (Ph18) 在 $[1,2]$ 上 $|F|\le C e^{-c M}$，其中 $M=(\log l)^{1/3}$。这也在 $|a-1|\le r$ 上以较小 $c$ 成立，$r=1/64$。具体地在 $[1,1+r]$ 取 $n+1$ 个等距点插值，基多项式绝对值和至多 $C^n$，由分母的 $(r/n)^n j!(n-j)!$ 可见。半径 $1/3$ 圆周的 Cauchy 余项由 $C(2r/(1/3-r))^{n+1}$ 控制。取 $n=\lfloor c' M\rfloor$，$c'$ 充分小。随后中心从 $a_0$ 到 $a_0(1-r)$，以同心半径 $r a_0,2r a_0,a_0/2$ 用三圆不等式。除以固定一致上界后，每步把小量取固定 $\theta\in(0,1)$ 次幂，半径 $2r a_0$ 足以覆盖下一步。三圆不等式直接由在环域比较 $\log|F|$ 与 $\log|a-a_0|$ 的仿射函数得到。经 $j=\lfloor c''\log M\rfloor$ 步，取 $c''>0$ 充分小，得
$$
 a_*=(1-r)^j\le C M^{-c_1},\qquad
 |F(a_*)|\le C e^{-c\sqrt M}.
$$
最后用 $e^{a_* b M_3}\ge e^{-a_* b N/2}I$ 和它与 $\rho_R$ 对易，未选向压力至多 $F(a_*)+a_*$（按 $bN$ 归一）。故有绝对 $c_2>0$，
$$
 \frac1{bN}\log \operatorname{Tr}\rho_R e^{t X_f}
        \le C (\log l)^{-c_2},
 \qquad t=r_0 b/2 .
 \tag{Ph19}
$$
在 (Tc2) 的提升空间中同式右端只需加 $C e^{-a_{\rm pen}}/b$，$a_{\rm pen}=4\log R$。因为横场同轴，每圈的物理贡献是实数 $2\cosh(t\sum_{i\in C}f_i/2)\ge2$，非物理部分为 $g e^{-a_{\rm pen}|C|}$，其中 $g$ 指正交补维数。物理三个分量均可作横轴，选向轴相应旋转即可。

在上述固定水平条带上，另可直接使用 [Sph] 引理 5.1 的 (5.2)，将物理侧 (Ph19) 加强为 $O(1/\log l)$。具体地取 $a=1$，$g$ 在 $|\Im z|<1/3$ 上全纯，$g(0)=0$，实轴上实偶且 $0\le g(x)\le|x|/2$，$\Re g(x+iy)\le g(x)$。由该引理和 (Ph14)，$g''(x)\le e^{C_0|x|}g''(0)\le C e^{C_0|x|}l^{-c}$，其中 $C_0$ 取定后与 $\beta,l,R$ 无关。取 $\kappa>0$ 使 $C_0\kappa< c/2$，积分得 $g(\kappa\log l)=O(1)$。第三轴总分量与零场 Gibbs 态对易，故 $\rho_R\le e^{bN}\gamma_b$，其中 $\gamma_b$ 是相应的归一带场态。与正测量指数相乘取迹，零场归一对数母函数在 $\kappa\log l$ 处至多为 $1+g(\kappa\log l)$。该函数在零处为零且实轴凸，得任一固定正参数处的加强界。此前 (Ph18) 的证明不依赖此条带引理，其给出的 (Ph19) 已足够下文求和。

##### 六　跨越任意多个尺度的饱和

取满足 (Tc7) 的局部事件及有限 $s$。在 (Tc8) 中用 $t=R^{-5/4}$ 作定位，因 $Nt/(\beta R)\to\infty$ 且 $\log R\,Nt^2/(\beta R)\to0$，该证明给出起始态 $\tau$，满足
$$
 D_{\rm in}\le(s+o(1))\beta R,\quad
 N^{-1}\langle H_R\rangle_\tau\le C_s\beta^{-5/2},\quad
 N^{-1}\langle M\rangle_\tau=o(1).
$$
能量界用 (Tc9) 的第一不等式。$\tau$ 在所有固定连续检验上具有 (Tc8) 的二次集中。

将各坐标按二进等分并将端点向下取整。以 $l=R/2^a$ 记立方分割的名义边长，$P_l$ 为逐块普通平均的正交投影，与第二节的核 $P$ 不同。由 $l_0\in[\beta/2,\beta]$ 起，每次取同一二进族中不小于 $l^{107/100}$ 的最小名义边长 $l'$。至首次 $l_*\ge L_{\rm stop}=(R^2/\beta)^{9/25}$ 为止。因此 $R^{27/50}\le l_*\le2R^{(18/25)(107/100)}=o(R)$。令
$$
 V_l=N^{-1}\sum_i\sum_{a=1}^3
              \langle ((P_l\sigma^a)_i)^2\rangle_\tau .
$$
由 (Tc10) 证明中的块平方下界和 (Sl7)，$V_{l_0}\ge1-o(1)$。每一对相邻尺度重新从 $\tau$ 出发，仅在较细分割 $l$ 上用 (Fl3) 作一次三轴测量，块内均匀权、块外零，分辨率 $l^{-1/2}$。记结果态 $\tau_y$，磁化向量列 $m_i^y=\langle\sigma_i\rangle_y$，$|m_i^y|\le1$。则
$$
 \begin{aligned}
 \mathbb E D_y/N&\le D_{\rm in}/N+C\beta l^{-6}
                                  +C l^{-3}\log l,\\
 V_l&\le N^{-1}\mathbb E\|P_l m^y\|^2+C l^{-1},\\
 V_{l'}&\ge N^{-1}\mathbb E\|P_{l'}m^y\|^2-C l^{-5}.
 \end{aligned}                                                    \tag{Ph20}
$$
确实 (Fl4) 的随机旋转使任一至多两站检验在遗忘记录后受 $O(l^{-5})$ 的算符范数误差。块内键完全不变，跨界键比例 $O(l^{-1})$，记录数的对数按 (Tc10) 计。测量后细块每个分量的平均条件方差为 $O(l^{-1})$，即 (Fl3) 的误差加后两次同块测量造成的 $O(l^{-5})$。较粗块只用方差非负。取最后的 $l_*$ 作测量时，第一、二行亦成立。

对给定 $y$ 和分量 $a$ 令 $f=(P_l-P_{l'})m^{y,a}/2$，其模至多一，在 $l'$ 块分别零和。用 Gibbs 变分与 (C18) 的迹上界，
$$
 D_y\ge t\langle X_f\rangle_y
              -\log\operatorname{Tr}\widehat\rho e^{t X_f},
 \qquad \langle X_f\rangle_y=\tfrac14
                \|(P_l-P_{l'})m^{y,a}\|^2 .
$$
此处 $X_f$ 取第 $a$ 轴。可在已知 $y$ 后使用 (Ph19)，因其对所有确定的 $f$ 一致。合并三个分量，$b=l^{-13/5}$，由嵌套正交性和 (Ph20) 得
$$
 V_l-V_{l'}\le C_s\left((\log l)^{-c_2}+l^{-2/5}\log l
             +\beta l^{-17/5}+\frac{\beta l^{13/5}}{R^2}\right).
 \tag{Ph21}
$$
最后一项已吸收惩罚误差。由于 $\log l_j\ge(107/100)^j\log l_0$，前三项的总和是 $o(1)$，与层数无关。最后一项每次至多 $C(R^2/\beta)^{-8/125}\le C R^{-0.096}$，层数 $O(1+\log\log R)$。故 $V_{l_*}\ge1-o(1)$。这里使用小二次项的定量解析传递正是为了消去层数限制。

在 $l_*$ 上取一次新测量。由 (Ph20)，平均相对熵至多 $(s+o(1))\beta R$，因为
$$
 R^2 l_*^{-6}\to0,\qquad
 R^2 l_*^{-3}\log R/\beta\le (R^2/\beta)^{-2/25}\log R\to0.
 \tag{Ph22}
$$
于是最后测量后，在平均的条件态中 $N^{-1}\|P_{l_*}m^y\|^2$ 依概率趋一。按 (Fl5) 的两站误差和 (Tc8)，对连续检验的条件均值依概率趋于 $v$ 的读数。按相对熵非负和 Markov，对每个 $\epsilon>0$ 可选一列末级结果态 $\zeta$，以及每块取 $P_{l_*}m^y$ 归一化所给的单位向量 $n_i$（零向量处任取），使
$$
 D_\zeta\le(s+\epsilon)\beta R,\qquad
 N^{-1}\sum_i(1-n_i\cdot m_i^\zeta)=o(1),\qquad
 n\rightharpoonup v .
 \tag{Ph23}
$$
弱收敛将格点列作格胞常值延拓。最后一式还用了 $|n_i-m_i^\zeta|^2\le2(1-n_i\cdot m_i^\zeta)$。尚未断言 $v$ 的模长。

##### 七　任意取向的锐代价

取 $b=\lambda\beta/R^2$。用 $W=b\sum_i n_i\cdot S_i$ 测试相对熵。每个物理切口因子恰为
$$
 e^{b n_i\cdot S_i}=e^{b/2}(w I+q|\xi_i\rangle\langle\xi_i|),
$$
其中 $\xi_i$ 为该方向向上旋量。按续篇第 20、21 章 (An3)、(Ve15) 的有限图方法展开并取模。相邻钉旋量内积的模为 $\sqrt{1-|n_i-n_j|^2/4}\le e^{-|n_i-n_j|^2/8}$。未中钉圈长为 $d$ 时，提升空间额外贡献 $g e^{-a_{\rm pen}d}$，可以并入物理未中钉项 $2 e^{-bd/2}$，每圈总代价因子至多 $1+C e^{-a_{\rm pen}}$。共同轴压力不超过 $bN/2$。故
$$
 \log\operatorname{Tr}\widehat\rho e^W
 \le bN/2+C N e^{-a_{\rm pen}}+
  \log\mathbb E_b\exp\left[-\frac18\sum_{i\to j}|n_i-n_j|^2\right].
 \tag{Ph24}
$$

先用有向计数得到对全部方向列的粗界。对 $x,y\in[0,\delta]$，
$$
 (x-y)^2=2\int_{0< t< s<\delta}
   (1_{x\le t,y\ge s}+1_{y\le t,x\ge s})\,dt\,ds.
$$
把每个坐标平移至 $[0,2]$，连同 $1/8$，三个坐标总积分权 $3$。将权除以三写成概率 $\nu$，按两阈值诱导的两集合归并则只有有限多个计数 $J_\alpha$。由 Hölder 不等式，
$$
 \log \mathbb E_b\exp(-3\textstyle\int J_\alpha\,d\nu)
 \le \int\log\mathbb E_b e^{-3 J_\alpha}\,d\nu
 \le -(1-e^{-3})\int\mathbb E_b J_\alpha\,d\nu.
$$
第二步是 (Ph8) 后的 Bernoulli 界。因此 (Ph24) 的最后一项至多
$$
 -\frac{1-e^{-3}}{3}\frac{q\eta}{4w}
                    \sum_{a=1}^3\langle n^a,(I-P)n^a\rangle.
 \tag{Ph25}
$$
这本身只控制固定 Fourier 模的弱极限，不能单凭它认定 $|v|=1$。要排除逸向高模的部分，对 $u=T f$ 取任意 $|f|\le1$ 实列，重复第三节的时间延拓，并定义
$$
 U=\beta^{-1}\int_0^{\beta-s_0} U_t\,dt,
 \qquad s_0=\beta^{-1/8}.
$$
由 (Ph6)、(Ph12) 和未受影响边的 Cauchy，$\mathbb E_b N^{-1}\sum_e|D_e U|\le C\sqrt{\mathcal E/\beta}=O_\lambda(1/R)$。要比较 $U$ 与 $u$，将 $u_t$ 在孔外置零。沿热段的 $L^1$ 变化平均至多 $C\sqrt{\beta\mathcal E}$。强制跳若直接按次数估计，则不能在任意 $f$ 上使用。因此只对 (Ph23) 所得的块常值列 $f=n^a$ 作配对。强制跳只有跨块边界时才改变配对，期望代价 $O(\beta/l_*)=o(1)$，因为 $l_*\ge R^{27/50}$、$\beta\le\sqrt R$。于是
$$
 N^{-1}\langle f,\mathbb E_b U\rangle
       =\eta N^{-1}\langle f,P f\rangle+o(1).
$$
(Ph23)–(Ph25) 和 Gibbs 变分给
$$
 \limsup_R \frac1N\sum_a\langle n^a,(I-P)n^a\rangle
                 \le C(s+\epsilon)/\lambda .
$$
三个延拓合成的向量 $\mathbb E_b U$ 逐点模至多一，因为各分量可用同一代表和同一提议核。故
$$
 \limsup_R\|n-\mathbb E_b U\|_{L^2}^2
              \le C(s+\epsilon)/\lambda.
 \tag{Ph26}
$$
固定 $\lambda$ 下 $\mathbb E_b U$ 的格胞延拓 $L^1$ 预紧，由刚证的差分界逐坐标平移再按固定细网格平均即可。由模长界亦在 $L^2$ 预紧。任意放大 $\lambda$，(Ph26) 给出 $n$ 的 $L^2$ 预紧。因而 $n\to v$ 强收敛且 $|v|=1$ 几乎处处。

为恢复锐常数，将 $[-1,1]$ 等分成 $m$ 段，段长 $\delta=2/m$，每段左端点记 $c_j$，定义 $g_j(x)=\min(\delta,(x-c_j)_+)$。有
$$
 x=-1+\sum_j g_j(x),\qquad
 (x-y)^2\ge\sum_j(g_j(x)-g_j(y))^2.
$$
第二式因各差同号。按 (Ph25) 的证明，改用 $3m$ 个 $g_j(n^a)$，总积分权变成 $3/m$。因此同一上界把因子 $(1-e^{-3})/3$ 换为 $c_m=(1-e^{-3/m})/(3/m)$，并以这些截断分量替代原来三个分量。用 (Ph23) 抵消 (Ph24) 的 $bN/2$，余项除以 $\beta R$ 后趋零。强收敛使各截断分量的固定 Fourier 系数收敛。所有 Fourier 项非负，先取有限项，应用 (Ph13) 再扩大，得
$$
 s+\epsilon\ge\frac{c_m\lambda}{4}
  \sum_{a,j}\sum_{r\in\mathbb Z^3}
 \frac{|2\pi r|^2}{2\lambda+|2\pi r|^2}
          |\widehat{g_j(v^a)}(r)|^2 .
$$
送 $\lambda\to\infty$。先用 $m=1$ 得 $v\in H^1$。一般 $m$ 下，各截断梯度平方和等于原梯度平方。可把每个斜坡的导数取为该开段的指示，用平滑函数在段内从下逼近，积分后用光滑链式法则，再按支配收敛取极限。所得各梯度支撑互异，其和是原梯度，由截断和的恒等式即可。故 $s+\epsilon\ge c_m I(v)$。令 $m\to\infty$、$\epsilon\downarrow0$ 即得局部必要条件。按 (Sl5) 同样的弱紧性及子列局部化，得 (Ph3)。

##### 八　低成本正向态及可直接得到的下界

取物理起始态 $\tau=\rho_R$，无需任何定位。(Ph20)–(Ph22) 给出末级记录，其相对熵 $o(\beta R)$，且在记录的单位方向场下平均磁化 $1-o(1)$。在 (Ph24) 中保留同轴压力 $\log\operatorname{Tr}\rho_R e^{bM_3}$，只丢掉非正的夹角项。由 (C18) 和 Gibbs 变分，取 $b=\beta/R^2$ 得
$$
 bN/2-o(\beta R)\le\log\operatorname{Tr}\rho_R e^{bM_3}
                  \le bN/2.
$$
因而物理带场 Gibbs 态 $\gamma_b=\rho_R e^{bM_3}/\operatorname{Tr}\rho_R e^{bM_3}$ 满足
$$
 D(\gamma_b\Vert\rho_R)=o(\beta R),\qquad
 1-\langle\sigma_i^3\rangle_{\gamma_b}=1-\eta\le\beta^{-9/10}.
 \tag{Ph27}
$$
第二式仅用 (Ph1) 的单站情形。$\gamma_b$ 已经平移不变、轴转不变且在第三轴基下为实矩阵。因此 (Tc16) 后的逐键计算可直接使用。若
$$
                  \log R=o(\beta^{9/10}),                     \tag{Ph28}
$$
则用 (Tc17) 的随机标架得到全剖面开集下界。合并 (Ph3) 得 (Ht6)–(Ht7)，亦可照 (Tc19) 后的测量相对熵论证得到 (Va3)–(Va4)。若不加 (Ph28)，对存在满足 (Sl11) 且标架平方差和为 $O_v(R)$ 的逼近列的目标，开邻域下界仍成立。任意拓扑目标在任意尺度下的下界尚不能从上述标架法推出。这里只把热背景从闭集上界中消去。

#### 第 12 章　守恒扇区的熵转移与旋转轨道上的相位

##### 一　扩大守恒量结果的范围

本章将 (Cx1) 及其圈图推论的温区扩大到 $\sqrt R\ll\beta\ll R^2$，并将 (Cx5) 及其前的相对熵结论扩大到全部 (Ra1)。若 $a$ 在端点，后一扩大暂限于下述扇区相对熵，不断言整个扇区在无条件体系中还有零代价。方法是保留量子态在自旋表示重数空间的全部信息，仅改变每个表示中的磁量子数。

取 $-1< z=2a-1<1$。先取目标 $I(v)<\infty$，$\int v_3=z$，
$r=|\int v|>|z|$。取 (Ra1) 下达到 $\delta_v$ 的量子相对熵恢复列。记其全局旋转平均为 $\mu_R$。由于 $H_R$ 旋转不变，平均不增加相对熵。测量极限是 $v$ 的旋转轨道上的均匀分布。具体地，对每个旋转按 (Sp1) 转移，旋转积分用有界收敛。按 (Ra3)，$\mu_R$ 的 $2\mathcal J/N$ 集中在 $r$，故
$$
 P=\mathbf1_{\{\mathcal J\ge|k_R-N/2|\}},\qquad
                 p_R=\operatorname{Tr}P\mu_R\to1 .
$$
改用 $\mu'_R=P\mu_R P/p_R$，极限剖面分布不变，且
$$
    p_R D(\mu'_R\Vert\rho_R)\le D(\mu_R\Vert\rho_R)+\log2 .
                                                               \tag{Ax1}
$$
这是因为两原态均在 $P,1-P$ 下分块对角，按两块的混合熵直接计算。全局旋转平均确实使每个自旋 $j$ 块在表示空间上为完全混合，对重数空间保留某一态，且不同 $j$ 间无矩阵元。由与总自旋平方、第三分量及升降算符对易即得。

对 $\mu'_R$ 中每个 $j$ 块，把表示空间的完全混合态换成第三磁量子数为 $k_R-N/2$ 的单位基向量投影，重数空间的态与块权不动。记所得为 $\sigma_R$。交换能量不变，因 $H_R$ 也只作用于重数空间。熵下降至多 $\log(N+1)$，故
$$
 \limsup_R\frac{D(\sigma_R\Vert\rho_R)}{\beta R}\le I(v).
                                                               \tag{Ax2}
$$
$\sigma_R$ 在 $P_{k_R}$ 中，全局旋转平均恰为 $\mu'_R$。因此每个极限测量律支于
$$
 \mathcal O(v,z)=\{Ov:O\in{\rm SO}(3),\ (O\bar v)_3=z\},
       \quad\bar v=\int v .
$$
事实上平均后的律支于整个旋转轨道，而距该轨道的连续旋转不变非负函数可分离轨道外的点。第三分量则由 (Sp1) 固定。


##### 二　第二个角变量

$\sigma_R$ 同时与 $L_3$ 和 $\mathbf L^2$ 对易。因此极限律在 $\mathcal O(v,z)$ 上处处有支撑。第一种对易已给绕第三轴不变。第二种对易给出绕**剖面自身的平均方向**不变，以下推导这一点。

定义 $X_R(f)=N^{-1}\sum_x f(x/R)\cdot\sigma_x$，令 $M_i=X_R(e_i)=2L_i/N$，$i$ 在这里是坐标。任意固定次有序乘积的期望与对应剖面多项式的期望相差 $O(1/N)$，见 (Va5) 后的重复站计算。直接展开有
$$
 [L_i,X_R(f)]=\mathrm i X_R(e_i\times f),\qquad
 \mathrm i[\mathbf L^2/N,X_R(f)]
   =-\tfrac12\sum_i\{M_i,X_R(e_i\times f)\},
                                                               \tag{Ax3}
$$
花括号为反对易子。对任意剖面多项式 $A$，取其有序版本并用乘积法则，沿极限子列由对易性得
$$
          \int \mathcal X A(w)\,d\nu(w)=0,\qquad
          \mathcal X w(x)=\bar w\times w(x).
$$
该向量场的流保持 $\bar w$，故是围绕它以角速度 $|\bar w|$ 的旋转。对 $A$ 及其沿流的复合也可用这个积分恒等式，因为旋转矩阵 $\exp(t[\bar w]_\times)$ 的幂级数及一阶导数在有界集上一致收敛，$[b]_\times u=b\times u$。对 $t$ 求导得积分不变，因多项式稠密即得律不变。

现在 $r>0$，两种旋转在该轨道上传递。先绕第三轴使平均向量一致，再绕已匹配的平均向量转动以配齐剖面。两种流可交换，因为旋转共轭会同时旋转第二个轴。故 $\nu$ 是均匀双角平均，任一相对开集非空即有正质量。特别 $v$ 在其支撑中。此步骤所用的是与总自旋平方的对易，只有固定第三分量的态未必有第二种不变性。

##### 三　从均匀角到指定相位

对 $v$ 的任一邻域 $U$，取包含它的轨道上目标点的小柱邻域 $C$，使 $v\in C\subset U$。由上节 $\liminf_R\nu_R[\sigma_R](C)>0$。下面说明这个正质量已足以给完整的指数，不产生该质量倒数的额外因子。


若沿某列 $U$ 的 $\rho_{R,k_R}$ 测量概率的对数除以 $\beta R$ 至多 $-I(v)-\delta$，取非负连续函数 $g\le\delta/2$ 支于 $U$，在 $v$ 处为正。取 (Tc19) 后的连续逼近 $F_l\uparrow I$，再截到 $I(v)$。其在 $\mathcal O(v,z)$ 上的极限为 $I(v)$，且 $\max(F_l-I)=0$。在 $U$ 以外，$\rho_{R,k_R}$ 中 $F_l$ 的指数矩至多是无条件指数矩乘 $Z_R/Z_{R,k_R}$。此配分比为 $e^{o(\beta R)}$，因为在 (Ax2) 的构造中取第三分量为 $z$ 的常数单位剖面（$r=1>|z|$），其代价为零，而任何支于扇区的态对 $\rho_R$ 的相对熵均至少为 $\log(Z_R/Z_{R,k_R})$。在 $U$ 内用假设及 $F_l+g\le I(v)+\delta/2$。故扇区下 $F_l+g$ 的指数矩按该速度的对数上极限至多零。这里仅在 $\beta=o(R^2)$ 下用 (Ht7)。按 (Tc19) 后的测量熵界，在扇区用压缩后的测量效应即有
$$
 I(v)\ge\limsup_R D(\sigma_R\Vert\rho_{R,k_R})/(\beta R)
       \ge\int (F_l+g)\,d\nu .
$$
放开 $l$ 矛盾。实际上可用下一段的更强恢复列直接给出相同结论。

**只保持第三轴平均的恢复。** 这部分只需 (Ra1)。设 $\mathcal Z_v$ 是 $v$ 绕第三轴的轨道。取一个实柱多项式 $A(w)$，关于第三轴旋转不变。可使它在 $\mathcal Z_v$ 附近接近 $\pi/2$，在任一指定稍大邻域的补集接近零，误差任意小。先取旋转不变的连续截断函数，再按 (Va5) 后的逼近用光滑检验多项式并作角平均。角平均对有限次的多项式仍是有限个读数的多项式。按同样方式在算符上保序排列、取厄米部并作角平均得到 $A_R$，与 $K$ 对易。它有一致范数界，
$$
              \|[H_R,A_R]\|\le C_A/R,
$$
因为每个 $X_R(f)$ 的单键交换差至多 $C_f/(NR)$，乘积按换位差展开。现在用 $B_1=\sin A_R$、$B_2=\cos A_R$ 这两个测量算符。各自与能量的交换子范数也至多 $C_A/R$，由指数积分公式即得。


记录这一测量后，得到概率 $p_j$ 和条件态 $\sigma_{R,j}$。全程在扇区内，且
$$
 \sum_j p_j D(\sigma_{R,j}\Vert\rho_R)
   \le D(\sigma_R\Vert\rho_R)+C_A\beta/R+\log2                  \tag{Ax4}
$$
由 (Tc10) 的记录熵计算及 $\sum B_j^2=I$。条件态的未归一剖面律分别趋于
$\sin^2(A)\nu,\cos^2(A)\nu$。确实对固定多项式检验，先把正弦与余弦在一致谱区间上按多项式逼近，利用重复站估计即可。所有具有正极限质量的分支，各自的归一化相对熵下极限都至少为 $I(v)$，由 (Va3) 和轨道上能量恒定。因此 (Ax2)、(Ax4) 强制每个这样的分支都达到该代价。第一个分支的极限质量为正，因 $v$ 在支撑中。逐次收紧 $\mathcal Z_v$ 的邻域，把逼近误差取到其平方远小于内邻域的 $\nu$ 质量。再取对角列得到只在 $\mathcal Z_v$ 上的均匀测度，且代价至多 $I(v)$。极限的均匀性来自与 $K$ 对易。这里并未把非对易的 $A_R,H_R$ 同时对角化。

##### 四　平行的平均方向和端点

若 $|\bar v|=|z|<1$，可先以 $\int v'_3=z$ 且 $|\bar v'|>|z|$ 的剖面强 $H^1$ 逼近。取水平单位向量 $a_0$，使 $\int (a_0\cdot v)v_3=0$，并使 $c=\int(1-|a_0\cdot v|^2)>0$。第一条件是水平平面内一个线性方程，若 $c=0$ 则 $v$ 为常数正负轴向之一，由 $H^1$ 和连通性即知，与 $|\bar v|<1$ 矛盾。取
$v_t=(v+t a_0)/|v+t a_0|$，其平均的水平分量沿 $a_0$ 为 $ct+O(t^2)$，第三分量为 $z+O(t^2)$。通过附加的逐点变换 $w\mapsto(w+s e_3)/|w+s e_3|$ 可使平均第三分量精确恢复为 $z$，因为在原点关于 $s$ 的导数为 $\int(1-v_3^2)>0$。故只需 $s=O(t^2)$，所需强收敛和严格长度裕量都成立。用对角列和上节即覆盖平行情形。


对由多条 $\mathcal Z_v$ 构成的绕轴不变律，取有限混合再逼近，如 (Cx5) 前。给出 (Cx5) 所需的扇区恢复列，其中相对熵以下式换为扇区参考态
$$
 D(\tau\Vert\rho_{R,k_R})
   =D(\tau\Vert\rho_R)-\log(Z_R/Z_{R,k_R}).
$$
下界用 (Va3) 及配分比。对测量的 (Cx1) 闭集上界则由同一配分比、(Ht6) 和 (Sp1) 的平面约束给出。相应的着色压缩不变。

若 $a=0,1$，整个 $K=k_R$ 扇区的维数 $\binom N{k_R}$ 是 $e^{o(N)}$。任意态受扇区投影支配，把投影分解成逐站第三轴的标准基向量，它们只有 $o(N)$ 个偏离常数极向的站。对每个固定检验均有一致的 $e^{-cN}$ 偏差界，直接由独立有界和。故所有扇区态均集中到相应极向，由紧性及 $\beta R=o(N)$ 时的速度比较得 (Cx1)。静态问题无此速度约束，相对熵下界用非负性，扇区参考态本身即为唯一目标的恢复列，从而 (Cx5) 也成立。

#### 第 13 章　在单个总自旋量子数上的精确指数

##### 一　量子数不能从收缩区间直接读出

记 $P^{(j)}$ 为 $\mathcal J=j$ 的投影，可取的 $j$ 从 $j_{\min}=0$ 或 $1/2$ 按一递增到 $N/2$，按 $N$ 的奇偶性确定。用
$$
 Z_j=\operatorname{Tr}P^{(j)} e^{-\beta H_R},\quad
 \tau_j=P^{(j)}e^{-\beta H_R}/Z_j,\quad
 F_j=\frac{\log(Z_R(\beta)/Z_j)}{\beta R},\qquad r_j=2j/N .
$$
这里 $Z_j$ 含表示维数 $2j+1$。在 $\sqrt R\ll\beta\ll R^2$ 下，对每个 $\epsilon>0$，
$$
 \sup_{j:\ r_j\le1-\epsilon}
       |F_j-\mathcal B(r_j)|\longrightarrow0,\qquad
 \mathcal B(r)=\frac{\pi^2}2(1-r^2).                           \tag{Jp1}
$$
特别地偶数盒的**单重态全空间**的概率为
$\exp[-(\pi^2/2+o(1))\beta R]$。这是关于一个指定量子数的陈述，包含零及有界小自旋，未以收缩窗口取代该点。若只取此空间中某个指定向量，则无此断言。

这一步需要 (Ra2) 以外的信息。下面为相邻不可约表示建立正反两种跃迁权，证明它们在同一出发态上之差为 $O((1+j)^{-1})$。改变一个单位的条件能量只需在 $R^{-2}$ 尺度估计。逐次变分后，中间权的对数损失可望远镜消去。

##### 二　低相对熵下的流矩阵元

给定有界实系数 $g_b$，令 $J(g)=N^{-1}\sum_b g_b J_b^\alpha$，$J_b$ 取 (Tc4) 的物理流，$\alpha$ 任一方向。若 $D(\tau\Vert\rho_R)\le C\beta R$，而算符 $U,V$ 满足
$$
 \|U\|+\|V\|+\|[H_R,U]\|+\|[H_R,V]\|\le C',
$$
则
$$
       |\operatorname{Tr}\tau U^* J(g) V|\le C''/R .            \tag{Jp2}
$$
常数允许依赖系数上界。在此及下文 $C,C',C''$ 可随固定阈值而变。


证明只需取 $U=V$ 再极化。缩放使 $\|U\|\le1/2$，补上另一个测量算符 $B=(I-U^*U)^{1/2}$。绝对收敛的二项级数给 $\|[H_R,B]\|\le C_1$，求交换子只多出级数次数的因子。以 (Ax4) 的记录论证，两条件态的平均相对熵至多 $C\beta R+C_2\beta+\log2$。令 $p=\operatorname{Tr} U\tau U^*$。若非零，按 (Tc5) 和 Cauchy 不等式，
$$
 \left|\operatorname{Tr}\left(\frac{U\tau U^*}{p}J(g)\right)\right|
 \le C_3\left(\frac{R}{pN}\right)^{1/2}.
$$
乘回 $p$ 即证。这个证明允许 $U$ 与守恒扇区投影不对易。

对光滑实 $f$，令
$T_a(f)=N^{-1}\sum_i f(i/R)\sigma_i^a$。则
$$
 [H_R,T_a(f)]
    =\frac1N\sum_{b=(i,k)}(f(i/R)-f(k/R))
                           (S_i^a-S_k^a)P_b .                 \tag{Jp3}
$$
故交换子是 $R^{-1}$ 乘固定有界系数流的线性组合，范数 $O(R^{-1})$。取有限多个 $T_a(f)$ 的任意固定次多项式 $A$，任意总自旋投影 $P^{(k)}$，按换位差乘积法则及 (Jp2)，
$$
  |\operatorname{Tr}\tau A^*P^{(k)}[H_R,A]|\le C_A/R^2 .
                                                               \tag{Jp4}
$$
的确每一项留出一个 (Jp3) 的流，其余的各乘积和投影构成 (Jp2) 允许的 $U,V$，投影本身与 $H_R$ 对易。若 $A$ 由有界系数的同一有限组单项式构成，常数一致。

##### 三　升降两个方向的比较

若三个自伴算符 $A_a$ 构成旋转向量，即
$$
 [L_b,A_a]=\mathrm i\sum_c\varepsilon_{bac} A_c ,
$$
则 $A_a$ 只把自旋 $j$ 送入 $j-1,j,j+1$ 中允许的项。理由是三分量标号携带自旋一表示，作用映射从该表示与自旋 $j$ 的乘积交织至全空间，按 (Ht3) 前的两链规则分解。下文的向量是 (Jp4) 的多项式，因而 $\|[A_a,A_c]\|=O(1/N)$，将同站交换子逐项展开即可。


取固定有限个这样的向量 $A^\lambda$。定义
$$
 W_j^s=\sum_{\lambda,a}
 \operatorname{Tr}\tau_j A^\lambda_a P^{(j+s)} A^\lambda_a
 \quad(s=+,0,-),\qquad W_j=\sum_s W_j^s .                     \tag{Jp5}
$$
不存在的块权为零，系数统一时各权有常数上界。计算
$$
 \frac12[\mathbf L^2,A_a]=
    A_a+\mathrm i\sum_{b,c}\varepsilon_{bac} A_c L_b .
$$
左乘 $A_a$ 并在 $\tau_j$ 取均值，再求和。最后一项因反对称用 $[A_a,A_c]/2$，$L_b$ 在 $j$ 块上范数至多 $j$。由终点本征值之差得到
$$
     j W_j^+ - W_j^0 -(j+1)W_j^-=O(j/N),
 \qquad
 |W_j^+-W_j^-|\le C/(j+1).                                  \tag{Jp6}
$$
当 $j>0$，
$$
 W_j^0=\frac1{j(j+1)}
 \sum_{\lambda}\operatorname{Tr}\tau_j
        \left(\sum_a A^\lambda_a L_a\right)^2 .                \tag{Jp7}
$$
事实上，保留在 $j$ 块内的向量必为 $L_a$ 乘重数空间上的同一矩阵，因自旋一乘自旋 $j$ 只含一条自旋 $j$ 链，且 $L_a$ 本身给出一非零交织。交织在每对链间至多一维由顶权和降阶规则得。内积 $\sum A_aL_a$ 自伴且与全局旋转对易，故自动保留 $j$ 块，等于上述矩阵乘 $j(j+1)$，得 (Jp7)。$j=0$ 时 $W_j^0=0$。

##### 四　螺旋坐标及小自旋

固定 $0\le r<1$，记 $b=\sqrt{1-r^2}$。对三条坐标方向 $k$，取
$$
 C^k=T(2\cos(2\pi x_k)),\quad S^k=T(2\sin(2\pi x_k)),\quad
 B^k_a=(2b)^{-1}\sum_{c,d}\varepsilon_{acd}
                         (C^k_c S^k_d+S^k_d C^k_c).
 \tag{Jp8}
$$
这九个自伴旋转向量作为固定的 $A^\lambda$。对 (Ra2) 中长度 $r$ 的每条极小螺旋，按相应的剖面多项式读数，只有一组三个向量非零。它们相互正交，长度均为 $b$。故作为 $3\times3$ 算符矩阵的
$$
                   K_{ab}=\sum_\lambda A^\lambda_a A^\lambda_b
$$
在这些剖面上的对应图像恒为 $b^2I_3$。用叉积补上第三个方向尤其是为了包括有界 $j$。


若沿一列 $r_j\to r$ 且 $\limsup F_j\le\mathcal B(r)$，则
$$
         W_j=3b^2+o(1),\qquad
         W_j^0=b^2+o(1)\quad (j>0).                            \tag{Jp9}
$$
因为 $D(\tau_j\Vert\rho_R)=\beta R F_j$，由 (Va3) 的扩展和 (Ra3)，极限测量律支于具有这一长度的能量最小剖面。由宏观多项式与有序读数的比较，
$\operatorname{Tr}\tau_j |K_{ab}-b^2\delta_{ab}|^2=o(1)$，对其伴随亦然。于是 $W_j$ 的式子成立。对 (Jp7)，将分子写成 $\sum_{a,c}\operatorname{Tr}\tau_j L_a K_{ac} L_c$。把 $L_a$ 通过与之对易的 $\tau_j$ 循环移至右端，乘积 $L_c L_a$ 在 $j$ 块内范数至多 $j^2$，故误差除以 $j(j+1)$ 仍为 $o(1)$。这证明 (Jp9)。

由 (Jp6)、(Jp9)，当 $j\ge1$ 时
$$
 W_j^-=\frac{2j-1}{2j+1}b^2+o(1),\qquad
 W_j^+=\frac{2j+3}{2j+1}b^2+o(1).
$$
这里仅沿上述序列使用，有界 $j$ 时亦成立。$j=0,1/2$ 时不存在下降项，(Jp9) 给上升项有正下界。因此可固定 $\delta,c>0$，使对所有充分大盒，
$$
 |r_j-r|<\delta,\quad F_j<\mathcal B(r)+\delta
 \quad\Longrightarrow\quad W_j^s\ge c
 \quad\text{对每个允许的 }s=\pm .                              \tag{Jp10}
$$
否则令阈值趋零取反例序列即违背上式。


##### 五　相邻跃迁的熵代价

设 $j$ 满足 (Jp10) 的两个条件，令 $k=j+s$ 为允许的邻点。在 $j,k$ 块内分别选 $H_R$ 本征基，记本征值为 $E_x,E_y$。对所有 $x,y$ 和全部向量分量取权
$$
 \frac{e^{-\beta E_x}|\langle y,A^\lambda_a x\rangle|^2}{Z_j W_j^s}.
$$
总质量为一。其下 $E_y-E_x$ 的期望按 (Jp4) 求和后除以 $W_j^s$，至多 $C/R^2$。因各分量自伴，取 $\exp[-\beta(E_y-E_x)]$ 的平均并用 Jensen 得
$$
     \frac{Z_k W_k^{-s}}{Z_j W_j^s}\ge e^{-C\beta/R^2}.
                                                               \tag{Jp11}
$$
这里不要求终点已满足 (Jp10)。

取任意目标点列 $j_*$，$r_{j_*}\to r<1$。由 (Ra2) 对固定开邻域取下界，至多 $N+1$ 个取值，故可取起点 $j_0$ 使 $r_{j_0}\to r$ 且 $F_{j_0}\le\mathcal B(r)+o(1)$。逐步沿同一方向移到 $j_*$，共 $o(N)$ 步。若碰到第一个不满足 (Jp10) 左侧的点则到此为止，最后实际走到的点记为 $j'$。只要至少有一步，连乘 (Jp11) 给
$$
 \log\frac{Z_{j'}}{Z_{j_0}}\ \ge\
   -C|j'-j_0|\frac{\beta}{R^2}
   +\log\frac{W_{j_0}^s}{W_{j'}^{-s}}
   +\sum_{j\ {\rm 中间点}}\log\frac{W_j^s}{W_j^{-s}} .
$$
首尾的权比有正下界，终点的反向权由 (Jp11) 自动为正。中间点两权均不小于 $c$，按 (Jp6) 逐项的对数下界为 $-C/(j+1)$。因此后两项合计不低于 $-C'\log(N+1)$。除以 $\beta R$，所有损失趋零。于是 $F_{j'}\le\mathcal B(r)+o(1)$，提前停止不可能。反向由 (Ra2) 的闭区间上界收紧得到。逐列结论加紧性即证 (Jp1)。

这一论证还给一个局部定量界。在任何 $r_j\le1-\epsilon$ 的区间上，任意两个允许点 $j,k$ 有
$$
       |F_j-F_k|\le C_\epsilon
       \left(\frac{|j-k|}{N}+\frac{\log(N+1)}{\beta R}\right)
                                                               \tag{Jp12}
$$
对充分大 $R$ 成立。以 (Jp10) 的邻域有限覆盖该紧区间，取更小的开邻域使 $\mathcal B$ 变化不超过阈值一半，按 (Jp1) 可在每个邻域无条件使用双向估计。将区间划成固定有限个小段，每段及其一格邻域处于某一原邻域内，即得 (Jp12)。


##### 六　去掉逆温上限

事实上 (Jp1)、(Jp12) 在整个 (Ra1) 下都成立。唯一尚用 $\beta\ll R^2$ 的步骤是 (Ra2) 的区间律。该区间律在 (Ra1) 也成立。闭区间上界可取最大概率的一个扇区；若有界代价则对该扇区用 (Va3) 和 (Ra3) 的普通集中，立得所需下界 $F_j\ge\mathcal B(r_j)-o(1)$，取子列理解。开区间下界对任意目标 $r$ 取对应极小剖面的熵恢复态，先作旋转平均。平均态与 $\mathcal J$ 对易，故按 (Ra3)，其量子数落入目标开邻域的概率趋一。应用 (Tc18) 后的两事件熵不等式，参考态中该邻域的下界即得。一般闭集的上界同理按最大概率的一个扇区作子列。这不扩大 (Ht6) 的测量温区。

作为结果，记
$$
 E_R(j)=\min\operatorname{spec}\big(H_R|_{\mathcal J=j}\big).
$$
则对任意固定 $\epsilon>0$，
$$
 \max_{r_j\le1-\epsilon}
  \left|\frac{E_R(j)}{R}-\frac{\pi^2}{2}(1-r_j^2)\right|
 \longrightarrow0 .                                          \tag{Jp13}
$$
只需取 $\beta=R^4$，此时由维数不超过 $2^N$ 得 $|F_j-E_R(j)/R|\le N\log2/(\beta R)$。无须先确立无穷体积的零温极限。并且在 (Jp1) 的扇区态中，所有剖面极限皆支于相应极小螺旋，如 (Jp9) 前的证明。若同时精确指定第三量子数，因旋转平均后回到原 $j$ 态，仍有相同形状约束，另有对应的平均第三分量约束。该结论是极限律的支撑限制。

### 后篇卷2　最低能量与全标号交换

#### 第 14 章　直到单个自旋偏差的统一能量界

##### 一　结论

令 $p=N/2-j$，以无向键率 $1/2$ 为单位。写
$\lambda_R=1-\cos(2\pi/R)$，即单粒子最低非零特征值。本章证明
$$
 \sup_{1\le p\le\lfloor N/2\rfloor}
 \left| \frac{E_R(N/2-p)}
              {\lambda_R p(1-p/N)}-1\right|\longrightarrow0 .
 \tag{Sw1}
$$
特别是 $p=o(N)$ 时，代价首项为 $p$ 个最低非零波数激发的能量，即使 $p$ 发散也成立。下界有独立的有限尺寸版本。作为算符，
$$
 H_R\ge (1-C R^{-6/13})\,\frac{2\lambda_R}{N}
          \sum_{x< y}h_{xy} .                                   \tag{Sw2}
$$
这是关于二态槽的估计。对一般置换群的全部表示或高维自旋槽不作断言。全局平行对称扇区两边均为零。

##### 二　把对角误差降到缺额同阶

因交换能量与总自旋对易，对任一 $j$ 块只需处理第三量子数恰为 $j$ 的态。给定这样的态 $\tau$，令 $m=p/N$。记
$$
 h(z)=N^{-1}\sum_x\langle h_{x,x+z}\rangle_\tau,\quad
 d_i=h(e_i),\quad E=N\sum_i d_i .
$$
由 (Ht2) 的恒等式，
$$
       a:=N^{-1}\sum_z h(z)=\frac{p(N+1-p)}{N^2}.
                                                               \tag{Sw3}
$$
特别 $m\le2a$。这里 $m$ 指降低的自旋数占比。用 $n_x=1/2-S_x^3$ 表示负色投影。对所有 $z$，有
$$
 \begin{split}
 h(z)&=m-K(z)+m1_{\{z=0\}},\\
 K(z)&=N^{-1}\sum_x\left[
 \langle n_x n_{x+z}\rangle_\tau+
       \Re\langle S_x^-S_{x+z}^+\rangle_\tau\right].
 \end{split}                                                   \tag{Sw4}
$$
异点由 (Sl1) 逐项展开，同点因 $K(0)=2m$ 而需补项。两部分均正定，以任意系数线性组合取平方范数后平移平均即得，实部用共轭频率对称化。因此 $K(z)=\sum_k c_k\cos(k\cdot z)$，$k$ 遍历离散环面频率，$c_k\ge0$ 且 $\sum c_k=2m$。由 (Sw3)–(Sw4)
$$
                \sum_{k\ne0}c_k=a+m(1-1/N).
$$
若直接使用三分量内积构造正定核，对角补项不随 $p/N$ 变小。这里的改写使下面的误差对单个激发也相对可控。


##### 三　先空间平滑，再沿坐标作随机位移

取整数 $1\ll l\ll n\ll R$。令 $\mu$ 是两个独立均匀边长 $l$ 格点立方块样本之差的律，故 $\|\mu\|_\infty\le l^{-3}$，$\widehat\mu(k)\ge0$。写 $H_\mu(z)=\sum_u\mu(u)h(z+u)$，由 (Sl9) 的路径比较，
$$
 0\le H_\mu(0)\le C l^2 E/N,\quad
 \sum_{k\ne0}c_k\widehat\mu(k)
        =a-H_\mu(0)+m(\mu(0)-1/N)\ge a-C l^2 E/N.
                                                               \tag{Sw5}
$$
令 $Z$ 为整数上总跳率一的简单对称游走在时刻 $n^2$ 的位移。则
$\mathbb E e^{itZ}=e^{-n^2(1-\cos t)}$，$\mathbb E Z^2=n^2$。对三个坐标分别用此位移，得
$$
 \begin{aligned}
 \sum_i\mathbb E H_\mu(Z e_i)
 &\ge\sum_i\big(\mathbb E H_\mu(Z e_i)-H_\mu(0)\big)\\
 &\ge(1-e^{-n^2\lambda_R})(a-C l^2 E/N)-3m l^{-3}.
 \end{aligned}                                                 \tag{Sw6}
$$
这是因每个非零环面频率至少一个坐标非零，其上 $1-\cos k_i\ge\lambda_R$，而平滑后的系数非负。最后一项是对角补项的最坏损失。

另一方面，$Z e_i+u$ 在环面有总长不超过 $|Z|+3l$ 的简单坐标路径，第 $i$ 方向至多 $|Z|+l$ 步，其他各向至多 $l$ 步。零位移直接用零。由 (Sl7) 后平移平均，
$$
 \sum_i\mathbb E H_\mu(Z e_i)
       \le (n^2+C n l+C l^2) E/N.                              \tag{Sw7}
$$
特别 $n^2$ 的系数为一。合并以上各式并用 $m\le2a$，得
$$
 E/N\ge \lambda_R a\left[
       1-C\left(n^2/R^2+l/n+l^2/R^2+R^2/(n^2 l^3)\right)
                   \right].
$$


取 $n=\lfloor R^{10/13}\rfloor$、$l=\lfloor R^{4/13}\rfloor$，得 (Sw2)。因 $\mathbf L$ 的分量与 $H_R$ 对易，这一最高权空间上的算符界确实适用于整个自旋块。

##### 四　稀少偏差的直接上界

取 $p$ 个负色槽的标准基，用 $A\subset\Lambda_R$、$|A|=p$ 标号。令 $\omega_x=\exp(2\pi\mathrm i x_1/R)$，取单位向量
$$
 \psi(A)=\binom Np^{-1/2}\prod_{x\in A}\omega_x .
$$
其平均能量为
$$
 \langle H_R\rangle_\psi
 =\frac{p(N-p)}{N(N-1)}\sum_{x,i}(1-\Re\bar\omega_x\omega_{x+e_i})
 =\lambda_R\frac{p(N-p)}{N-1} .                                \tag{Sw8}
$$
用每键二色相异概率 $2p(N-p)/(N(N-1))$ 即得。把 $\psi$ 投到 $j=N/2-p$ 的块，该块在此第三分量上就是总升算符 $L_+$ 的核。其余块中 $L_-L_+$ 的最小可能值为 $2j+2$，而
$$
 \|L_+\psi\|^2=
 \frac{p}{N-p+1}\,\mathbb E_{|A'|=p-1}
                  \left|\sum_{x\notin A'}\omega_x\right|^2
       =\frac{p(p-1)}{N-1}.                                   \tag{Sw9}
$$
使用全体相位和零及无放回抽样的平方展开。于是被舍去的质量至多 $p(p-1)/[(N-1)(N-2p+2)]$。因投影与 $H_R$ 对易且 $H_R$ 非负，$p=o(N)$ 时投影归一后的能量至多为 (Sw8) 的 $1+o(1)$ 倍，包含 $p=1$。与 (Jp13) 合用已得 (Sw1)。

##### 五　定量投影的相位选择

还可不用 (Jp13)，给出所有密度统一的显式误差。对上界证明
$$
 E_R(N/2-p)\le (1+C R^{-6/13})\,\lambda_R p(1-p/N)
             \qquad (1\le p\le\lfloor N/2\rfloor).              \tag{Sw10}
$$
以下构造一个备选的相位乘积，它在最小允许自旋块上的投影至少为多项式大小，即使 $p=N/2$ 亦可。令 $M=N$（偶 $N$）或 $N-1$（奇 $N$），取自然坐标 $0,\ldots,R-1$，用排列 $\pi$ 按环上次序列出偶数升序再奇数降序，含首尾相邻在内的相邻差绝对值至多二。取
$$
 q(x)=x_1 R^2+\pi(x_2)R+\pi(x_3),\qquad
 \omega_x=\exp(2\pi\mathrm i q(x)/M).
$$
本节至下节的 $\psi$ 取这些相位。因此相位表是 $M$ 次单位根全表，另在奇数体积时多一个一。每条正向键取相位比的小幅角 $\theta_{xi}$。第一向为 $2\pi/R+O(R^{-3})$，其余方向为 $O(R^{-2})$，即使在接缝处也成立。故 (Sw8) 第一式仍成立，且其值至多 $(1+C R^{-2})\lambda_R p(N-p)/(N-1)$。


写 $j=N/2-p$。我们有
$$
             \|P^{(j)}\psi\|^2\ge\frac{2j+1}{N-p+1}.            \tag{Sw11}
$$
为证之，取
$U=\left(\begin{smallmatrix}a&b\\-\bar b&\bar a\end{smallmatrix}\right)$
为均匀的 $\mathrm{SU}(2)$ 元素。可取 $(a,b)$ 均匀于复二维单位球面，故 $|a|^2$ 均匀于 $[0,1]$。$a^{2j}$ 是自旋 $j$ 块的最高权矩阵元，由 $2j$ 个同向自旋的对称张量积可见。于是
$$
 \|P^{(j)}\psi\|^2
       =(2j+1)\int \bar a^{2j}\langle\psi,U^{\otimes N}\psi\rangle\,dU .
$$
矩阵元正交公式也可直接验证，任意两条链间的映射由一侧左乘表示、另一侧右乘逆表示后作群平均，得到交织；不同自旋时为零，同一自旋时为迹除以维数乘恒等。取各矩阵单位即可，且 $\psi$ 的第三量子数为 $j$。

令 $b_l$ 为 $\prod_x(1+s\omega_x+t\bar\omega_x)$ 中 $s^lt^l$ 系数。对相异的输入、输出负槽集合，若各有 $l$ 个专属元素，共有的 $p-l$ 个可在其余 $N-2l$ 位置选出。相应矩阵元给 $(-|b|^2)^l a^{N-p-l}\bar a^{p-l}$，其相位加权求和即用 $b_l$。因此上式等于
$$
 \frac{2j+1}{\binom Np}
 \sum_{l=0}^p(-1)^l b_l \binom{N-2l}{p-l}
          \int_0^1 y^{N-p-l}(1-y)^l\,dy .                     \tag{Sw12}
$$
在只有 $M$ 次单位根的乘积中，单项式的两次数之差为 $M$ 的倍数，由整体乘以一个本原根知。故奇数体积多出的因子不改变 $b_l$。对全根表，乘积为循环置换矩阵 $C$ 给出的
$\det(I+s C+t C^{-1})$。对 $M\ge3$，行列式展开中除全环同向绕行外，置换只能由相离的最近邻换位和不动点组成。只有后者贡献平衡次数，符号恰为 $(-1)^l$，故 $(-1)^l b_l\ge0$。保留 $l=0$ 即得 (Sw11)。


##### 六　四阶谱误差

令 $E_0=\langle H_R\rangle_\psi$，$f(A)=[(H_R-E_0)\psi](A)/\psi(A)$，以下 $\mathbb E$ 用均匀 $p$ 子集。则
$$
 \mathbb E |f|^2\le C R^{-1},\qquad
 \mathbb E |f|^4\le C R^{-2},\qquad
 \|(H_R-E_0)^2\psi\|^2\le C R^{-1}.                           \tag{Sw13}
$$
确实，令 $\eta_i=1_{\{i\in A\}}$，沿键 $b=(i,k)$ 置 $\theta_b=\arg(\omega_k/\omega_i)$。在 $[(H_R\psi)/\psi](A)$ 中每键贡献
$$
 \tfrac12(1-\cos\theta_b)(\eta_i-\eta_k)^2
    -\tfrac{\mathrm i}2\sin\theta_b(\eta_i-\eta_k).
$$
第一项为 $O(R^{-2})$，第二项把系数沿每条坐标线减去同方向的常数，第一向取 $\sin(2\pi/R)$，其余取零，不改变总和。所得每项也为 $O(R^{-2})$。所以 $f$ 均值零，任意交换两个槽改变它至多 $C R^{-2}$。逐个无放回揭示负色位置，给定此前步骤后两个备选位置的余下排列可由一次换位配对，故实部和虚部的鞅差均受此界。条件下每步的对数指数矩至多 $C t^2 R^{-4}$，由其二阶导是有界变元在倾斜下的方差得出。迭代后优化 $t$ 并积尾，得前两式。

进一步写
$$
 \frac{[(H_R-E_0)^2\psi](A)}{\psi(A)}=f(A)^2+g(A),\qquad
 g(A)=\tfrac12\sum_b
       \frac{\psi(s_b A)}{\psi(A)}[f(A)-f(s_b A)] ,
$$
其中 $s_b$ 为该键交换。每个加项只涉及键两端及其近邻，绝对值至多 $C R^{-2}$。故任意两槽换位也只使 $g$ 改变 $C R^{-2}$ 量级，上述鞅界给 $\operatorname{Var}(g)\le C R^{-1}$。左侧均值为 $\mathbb E |f|^2$，从而 $|\mathbb E g|\le C R^{-1}$，得到第三式。

当 $p\ge N/4$ 时，由 (Sw11) 和 (Sw13)，
$$
 E_R(j)\le E_0+\big(C R^{-1}(N+1)\big)^{1/4}
                   \le E_0+C R^{1/2}.
$$
因为若 $E_R(j)>E_0$，该扇区在四阶谱矩的贡献至少为两者之差的四次方乘投影质量。此时主项至少为 $cR$。若 $N R^{-3/13}\le p< N/4$，投影质量有常数下界，二阶谱矩已给 $E_R(j)\le E_0+C R^{-1/2}$，主项至少为 $c R^{10/13}$。余下 $p$ 用第四节的原相位，(Sw9) 所失质量为 $O(R^{-6/13})$。三种估计合并得 (Sw10)。这也给出了 (Sw1) 的第二条证明链，完全不依赖正温剖面定理。

从 (Sw2) 及 (Sw10) 可见，若 $\beta/R^{4/5}\to\infty$，则 (Jp1) 的**加性**误差可以一致走到 $r_j=1$。确实热迹上界 (Ht1) 给 $\log Z_R(\beta)=o(\beta R)$，保留扇区内一最低能态得所需 $F_j$ 上界。反向用 (Va3) 和 (Ra3)。这一说明没有把相对误差也搬给 $F_j$。

#### 第 15 章　长时间圆上的真实排序与任意初始手术

##### 一　一个无需极端态的长窗极限

本章回到卷一 (P1) 前的加删图过程。时间圆长度 $\beta$ 可以随 $R$ 增加，空间为三维周期盒，奇偶均可。令 $N=R^3$，$D_0=3\beta N/2$，图时间取 $t/D_0$，圈长按周数除以 $N$，记排序为 $x$。先给两个结论。以下常数可依赖固定的 $\alpha$。令
$$
             \tau=C_* R^2\log N,\qquad \delta=\tau/\beta+N^{-1}.
$$
在 $\tau=o(\beta)$ 时，平衡起步的真实过程可以在同一概率空间上与从 $\mathrm{PD}(2)$ 出发的连续圈过程 $X$ 一起构造。$X$ 的率为卷一 (P1) 后公式取 $\lambda=1$，保留各加删号。对任意 $T\ge0$，可使
$$
 \mathbb E\left[1\wedge\sup_{0\le t\le T}\|x(t)-X(t)\|_1\right]
 \le C\left((1+T)^2\delta+\sqrt{\frac{1+T}{N}}\right).
                                                               \tag{Rk1}
$$
除概率至多 $C(1+T)^2\delta$ 外，所有更新的符号、分合类型与时刻一致。这里“更新”指实际接受的操作。还可把切口在时间圆的归一化位置与所用空间键作为两侧相同的独立均匀标记，键在有限格取值。零时刻的置换在全变差意义下趋近权二 Ewens 律。与仅跟踪宏观跳相比，这里包括每条微小圈。

还有一个给出起始整张图后的结论。设 $\xi$ 是依原图任意决定、先对它增删至多 $h$ 桥的结果，避开同时跳和零切口。由 $\xi$ 真正更新，比较过程从其实际排序起步，以同一连续规则更新。记两条件路径律间代价 $1\wedge\sup_{t\le T}\|x(t)-X(t)\|_1$ 的最小耦合期望（下确界）为 $d_T(\xi)$。对 $1\le B\le N$ 整数，
$$
 \mathbb E\sup_\xi d_T(\xi)
 \le C(1+T)\left[B\sqrt\delta+
       \frac{\log(2B)+h+1+T}{B}+\frac h{D_0}\right].
                                                               \tag{Rk2}
$$
可用外期望。故对给定图、增长的观察窗及增长的任意预手术数也有结论，例如 $B=\lfloor\delta^{-1/4}\rfloor$，$T+h=o(\delta^{-1/8})$。取有界窗时可恢复加删号和分合时刻的同步。这里的任意手术不允许依赖未来更新的随机数。下面从置换混合直接证明。并未把固定有限 $\beta$ 的结论沿对角线代入。

##### 二　全群热核的一个初等界

给 $S_N$ 均匀概率。令 $U_{ij}$ 是左乘换位的作用，$K=\sum_{i< j}(1-U_{ij})$。记 $\mathcal V_k$ 为至多 $k$ 个输入标号的像的所有函数的线性张成，$\mathcal V_0$ 为常数，$\mathcal V_{N-1}$ 已是全空间，$\mathcal W_k=\mathcal V_k\ominus\mathcal V_{k-1}$。每层在左右作用下不变。我们有
$$
 K|_{\mathcal W_k}\ \ge\
 \begin{cases}
 k(N-k+1),&1\le k\le N/2,\\
 N(N-1)/4,& N/2< k\le N-1 .
 \end{cases}                                                   \tag{Rk3}
$$
对固定 $k$ 个输入，只看其互异的像。在此空间去掉依赖少一个坐标的函数张成，余下函数对每一坐标在避开其余坐标的 $N-k+1$ 个可能值上和为零。在 $K$ 中仅交换一个已占像和一个未占像的和因此恰给第一行的数，已占像之间的交换另给非负型。这一空间及被去掉的空间均 $K$ 不变。遍历输入集，去掉项均落入 $\mathcal V_{k-1}$，故谱投影到第一行以下的部分在 $\mathcal W_k$ 上为零。

对大 $k$，固定一个输入 $i$ 及其像，余下置换在 $N-1$ 个标号之间均匀。$\mathcal W_k$ 中函数的限制正交于余下至多 $k-2$ 个像的函数，因乘上上述固定像的指示后总共只需 $k-1$ 个像。写 $K$ 为对输入端的全部换位求和（与输出端逐点相同）。对每个 $i$ 舍去其关联项，在每个纤维上归纳得至少 $(N-1)(N-2)/4$ 的型界，因为 $k-1\ge(N-1)/2$，等号可用第一行。对 $i$ 求和每项计 $N-2$ 次，得到第二行。从 $N=2$ 起归纳成立。

令 $H_{\rm perm}=\sum_{x\sim y}(1-U_{xy})/2$，无向键各一次。任意远换位可沿长至多 $3R$ 的格路去而复返，末步不重复，写为至多 $6R$ 个相邻换位。逐因子展开 $1-U_1\cdots U_l=\sum_i U_1\cdots U_{i-1}(1-U_i)$，平方范数用 Cauchy 不等式。对每个有序位移取平移一致的路，再求和，固定键的总使用数至多 $CNR$。于是 $K\le CNR^2 H_{\rm perm}$。又 $\dim\mathcal W_k\le N^{2k}$。由 (Rk3)，取充分大绝对常数 $C_*$ 后，
$$
 \max_{\sigma\in S_N}
     |N!\,\mathbb P_0(\pi_t=\sigma)-1|
 \le \operatorname{Tr}(e^{-tH_{\rm perm}})-1
 \le \sum_{k=1}^{N-1} N^{2k} e^{-ct k/R^2}\le N^{-12}
 \quad(t\ge\tau).                                             \tag{Rk4}
$$
这里 $\mathbb P_0$ 是无圈权的独立 Poisson 图律。第一步用正算符去掉常数后各对角相同及矩阵元 Cauchy 界。这样，即使再乘指数大小的正圈权并归一，相对误差也可控制。

##### 三　初始接线坐标与带删除的混合

以时间圆零处的站为 $N$ 个标号。原图中到 $s-$ 的输运置换记为 $A_s$，一周为 $\pi$。桥位 $(s,\{x,y\})$ 的一对根取 $A_s^{-1}(x), A_s^{-1}(y)$，可独立抛公平硬币定序。无论该位原来有桥还是没有，切换该位均相当于在右侧插入这对根的换位。具体地，多个切换位一起作用时，结果为 $\pi$ 右乘所有相应换位，时间圆中较晚的在左。这是把每次插入挪过原图此前的输运得到的恒等式，删除时在原桥前再插同一个换位即可。特别，当各对根两两不交，图的更新次序任意，均可逐次在同一标号系作右乘。

在圆上预放 $m$ 个不同测试位，一部分强制带桥，一部分作无桥观察。背景为所有率乘 $b\in[1/2,1]$ 的独立图。若各位连同零切口顺次间距至少 $2\tau$，则 $m+1$ 个背景段的输运相对独立均匀的密度各介于 $1\pm N^{-12}$。把分段置换变成 $(A_{s_1},\ldots,A_{s_m},\pi)$ 是双射，因为插入的强制换位都给定。因此在以**含强制桥**的一周置换乘权 $2^{c(\pi)}$ 后，和下列参照律比较仍只有乘法误差
$$
                    (1\pm N^{-12})^{m+1}:                    \tag{Rk5}
$$
参照下各根对独立、各自为均匀有序异点，$\pi$ 独立而服从权二 Ewens 律。此处用未归一的总质量，以均匀置换的平均权 $N+1$ 为单位。该均值由逐个标号插入，在第 $i$ 步有 $i-1$ 个旧位置和权二的新圈位置得到。取 $m=0$ 即得零时刻结论。


##### 四　随机提案表及退火耦合

以 $A$ 取四个倍率的最大值。出生提案率 $A$，每条在图上的桥删除提案率 $A/D_0$，条件于类型按倍率除以 $A$ 接受。先对原始每条桥仅看第一次删除提案。给新桥提案再删除，以及原桥的重复提案，都先舍去。所致失败概率至多 $C T^2/D_0$。事实上出生数均值 $AT$，而原桥数的均值至多 $2D_0$，后者从指定一桥作 Poisson 求和后增桥权比至多二立即得到。

设 $b=e^{-AT/D_0}$。在未乘圈权的图上，未选作删除的背景、选作删除的原桥分别为率乘 $b,1-b$ 的独立图。后者的更新时刻独立配截断指数律。故在图时间标度 $t$ 上，删除提案是强度 $A e^{-At/D_0}\,dt$ 的 Poisson 表，位置独立均匀，且独立于出生表。这是乘权前的计算。乘权后，**整张表**的密度要按含这些原桥的一周圈数重加权。

只须考虑 $(1+T)^2\delta$ 小于一个充分小常数，故 $b\ge1/2$。好表要求总提案数 $m\le N$ 且满足 (Rk5) 的间距。在参照律下坏表概率至多 $C(1+T)^2\delta$，由提案数二阶矩与时间均匀性知。在好表上，有权的联合律对参照联合律的相对误差为 $O(N^{-10})$，用 (Rk4) 处理原始归一常数。因两侧总质量都为一，坏表所占的有权质量也至多同阶。这一步免去了对坏表乘 $2^m$ 的损失。补齐指数强度至常数 $A$ 的代价至多 $CT^2/D_0$。把异点抽样改为两次独立均匀标号，再要求全部 $2m$ 个标号互异，总失败概率至多 $C(1+T)^2/N$。于是除所报失败概率外，图的全部演化可在独立 Ewens 初态、两张独立常率提案表及独立均匀根上用第三节的右乘进行。

给出连续与离散初态的同步构造。独立取密度 $2(1-v)\,dv$ 的 $V_i\in(0,1)$，圆周长 $w_i=V_i\prod_{l< i}(1-V_l)$，余量的均值几何下降，排序为 $\mathrm{PD}(2)$。独立在圆并上按弧长抽 $N$ 个标号，按圆上的次序成圈。所得置换服从上述 Ewens 律。为见之，对指定分块大小 $n_1,\ldots,n_k$，总数 $n$，算这些块各占一不同圆的概率 $p$。按首圆空或首圆分给第 $j$ 个块，有
$$
 (1-\mathbb E(1-V)^n)p(n_1,\ldots,n_k)
 =\sum_j\mathbb E[V^{n_j}(1-V)^{n-n_j}]\, p((n_i)_{i\ne j}).
$$
代 $\mathbb E[V^a(1-V)^b]=2a!(b+1)!/(a+b+2)!$，从 $p(\varnothing)=1$ 归纳得 $2^k\prod_j(n_j-1)!/(n+1)!$。各圈内部的循环次序均匀独立，故结论成立。

先选互异标号作为所有提案根，再用对应的真实圆周点作连续提案。条件于选择的标号表和周长，这些点独立均匀。若表不互异则另抽连续点。剪开出边再交换，所有根标号都还在圈中，故连续和离散两侧分合类型完全一致，接受硬币也可共用。对未用提案点，先前手术只把弧长空间等距分段重排，仍为独立均匀点。这正给连续过程的两类率与均匀切分。出生、删除的键及时间圆标记在参照侧与此过程独立。

切开全部提案点，按左开右闭计标号，与每次交换出边相容。每时刻各圈都是这些基本弧和未切圆的并。各组排序后的 $\ell^1$ 差不超过基本弧和未切圆上经验质量与周长之差绝对值的总和。$2m$ 个指定点带来至多 $4m/N$ 的归一误差，其余标号条件独立，二项方差界给平均误差至多
$$
 N^{-1/2}\left(\sqrt{2m}+\sum_i\sqrt{w_i}\right).
$$
后面级数期望有限，因 $\mathbb E\sqrt{1-V}<1$。对提案表平均，得 (Rk1)。

##### 五　整图给定时的二阶控制

在零切口按 $\pi$ 的各圈顺序串接所有标号，起点和同长顺序按标号确定。把每个标号放在其长度 $1/N$ 的小区间中作均匀抖动。在总长一上取 $B$ 个等宽格。给定图，分别将出生、删除的基础提案测度按根对推到有序格对，记为 $M_+,M_-$。出生侧是均匀键和均匀圆时，删除侧是现有桥的计数测度除以 $D_0$。写 $U$ 为 $B^2$ 个格对上的均匀律。则
$$
 \mathbb E\sum_{a,b}|M_\pm(a,b)-U(a,b)|\le C B\sqrt\delta .
                                                               \tag{Rk6}
$$
事实上对两个提案分别积分。删除侧的异桥和以 Poisson 二阶求和换成两个指定原桥，归一因子正好消去；同桥对的总质量期望至多 $2/D_0$。一阶同理。因为此时只指定至多两桥，坏间隔时可直接用圈权比至多四控制质量。其余用 (Rk5) 即可把一阶及二阶矩测度在总变差和范数下换成独立均匀根的相应测度，代价 $O(\delta)$。每对放回抽样的误差 $O(1/N)$ 已含在内。条件于 $\pi$，放回抽样抖动后正给 $U$，二阶给 $U\otimes U$，即使格依赖 $\pi$ 也成立。对二阶取相同格对的对角和，再展开平方，得 $\mathbb E\sum(M_\pm-U)^2\le C\delta$。这给 (Rk6)。

把初始圈长至多 $2/B$ 的圆全记为坏格涉及的圆，对更长圆把碰到其端点的格记坏，同时把遇到短圆的格也记坏。所有坏格的总长度期望至多 $C\log(2B)/B$。确实，Ewens 律下长度 $r$ 的圈数均值为 $2(N-r+1)/(r(N+1))$，由指定集合成圈再对其余标号求和即得。故短圆总长均值 $O(1/B)$，长圆数期望 $O(\log(2B))$，跨出短圆并的额外格仅在长圆端点处。改回真实律用 (Rk4)。

将预手术的每一对根在**未动过的图**的坐标下列出，碰到这些根的标号小区间的格也全部列坏，附加长度至多 $C h/B$。有限置换右乘虽未必交换，仍只重排这些根的出边。先将每个原标号展开为长度 $1/N$ 的一段，以段的右端为切口，把预手术所得各圈作连续比较过程的初态。周长正是 $\xi$ 的周数归一值。

从原图的基础提案表出发，可用相同提案时钟，重新提议原有桥的删除直到它不存在。因预手术及后续手术造成的桥清单增减，与固定原表不一致的危险率至多 $A(h+q)/D_0$，其中 $q$ 是此前提案总数。用耦合直到失败为止，或用公共部分 Poisson 过程和两个多余部分，期望代价至多 $CT(h+1+T)/D_0$，因为固定表平均总率有界。与连续侧做格对共同部分耦合，按 (Rk6) 总失败概率再增至多 $CT B\sqrt\delta$。连续侧提案始终按初始参数独立均匀抽取，切后按重排解释。若根落入坏格，或任何两个连续提案根的格相同或相邻，宣布失败。代价期望至多
$$
           C T(\log(2B)+h+1+T)/B .
$$
其余情况下各离散根与连续根处于同一个未截断的原弧中，次序相同，离散段的右端离对应点至多 $2/B$。所有新根的标号互异且与预手术不交，因而新换位可越过预手术及此前切换，依次作用于当前出边。每一步接受和分合都可同步。基本弧的总长误差至多 $C q/B$，预手术端点无需移动。取期望并合并各项给 (Rk2)。这些界只依赖原图的 (Rk6) 左侧随机量、原坏格总长、原桥数及 $h$，所以可先取上确界。

#### 第 16 章　从二色谱底到整个置换群的尖锐比较

##### 一　定理与最高权的选法

沿用 (Rk3) 的无向完全图 $K$ 和率 $1/2$ 的三维周期交换生成元的负值 $H_{\rm perm}$。本章证明
$$
 H_{\rm perm}\ \ge\ (1-C R^{-4/13})\,\frac{\lambda_R}{N}\, K,
 \qquad \lambda_R=1-\cos(2\pi/R).                             \tag{Ty1}
$$
这次作用于整个群的正则表示。故任意酉表示均可用，事实上把向量 $v$ 送到函数 $g\mapsto |S_N|^{-1/2}\rho(g^{-1})v$ 即为等距交织。一次谐波达到主常数，因为在坐标置换表示中完全图给 $N$，周期盒给 $\lambda_R$。下文还要用证明中的熵约束，单有 (Ty1) 不能按本文方法识别混合窗。

取局部槽 $\mathbb C^N$ 的 $N$ 次张量幂。每种颜色各一次的词空间恰是正则表示。任一站置换与全局矩阵单位 $T_{ab}=\sum_x e_{ab}(x)$ 对易，$e_{ab}$ 把 $b$ 变为 $a$，杀掉其余颜色。$K$ 为中心元。固定 $H_{\rm perm},K$ 的共同本征空间，内有同时确定颜色数的向量；取颜色数序列在字典序最大的一个非零向量 $v$ 并归一。则
$$
 T_{aa}v=n_a v,\quad T_{ab}v=0\ (a< b),\qquad
 n_1\ge n_2\ge\ldots\ge0,\quad \sum n_a=N .                    \tag{Ty2}
$$
单调性从 $\|T_{ba}v\|^2=n_a-n_b$ 得到。称这样的向量为顶向量，型记 $\nu=(n_1,n_2,\ldots)$。顶向量不必在各色恰一次的空间内。以后在能量计数中也允许取任一满足 (Ty2) 的能量本征向量。

写 $E$ 为能量，$p=N-n_1$，$m=p/N$，$d=\sum_a(a-1)n_a$。令 $h(z)$ 按 (Sw3) 前的平移平均定义，$h_{xy}=(1-P_{xy})/2$，同站取零。则
$$
 a_*:=N^{-1}\sum_z h(z)
 =\frac{\langle K\rangle}{N^2}
 =\frac12\left(1-\sum_a(n_a/N)^2\right)+\frac d{N^2},
 \qquad a_*\ge \max\{m/2,m(1-m)\}.                            \tag{Ty3}
$$
这是因为 $\sum_{a,b}T_{ab}T_{ba}$ 一方面为 $N^2 I+2\sum_{x< y}P_{xy}$，另一方面作用于 $v$ 为 $\sum n_a^2+\sum_{a< b}(n_a-n_b)$。下界分别用 $\sum n_a^2\le n_1N$ 和 $\sum_{a>1}n_a^2\le p^2$。

##### 二　局部对称性限制可用的颜色

证明对每个整数 $1\le b\le N$，
$$
              \sum_{a>b} n_a\le C E (N/b)^{2/3}.             \tag{Ty4}
$$
取 $q=\lfloor b^{1/3}\rfloor$，各坐标均分成 $q$ 段，长度相差至多一。所得 $q^3$ 个块，边长与 $l=R/q$ 可比。对块 $B$，大小 $n$，在这 $n$ 站上的词空间定义 $\mathcal V_k^B$ 为选任意 $k$ 站后、对余下 $n-k$ 站对称的向量的线性张成。令 $D_B$ 在第 $k$ 个正交差上取 $k$。则
$$
 D_B\le C n^{-1}\sum_{x< y\in B}(1-P_{xy})\le C l^2 H_B .     \tag{Ty5}
$$
第一步确由 (Rk3) 得到。分开块内每个固定的颜色数量表，把该表的所有词拉回均匀置换空间。对余下站对称的词系数就是取指定 $k$ 站颜色的函数，等于这些站的原标号的函数再对同色标号群平均。这个平均保持各层，从而正交差嵌入 (Rk3) 的相应正交差。第二步用 (Ht2) 的路径计数与 (Sl7)，不涉及局部维数。单站块取 $D_B=0$。

在 $v$ 上同时分解所有块的 $D_B$，选非零分量满足 $\sum k_B\le C l^2 E$，这由 (Ty5) 求和与期望可得。块的层投影对易于所有 $T_{ab}$，因为对称子空间的张成在矩阵单位及其伴随下均不变。该分量在每个块选出 $k_B$ 个例外站后、对余下站作对称化时，至少有一种选法得到非零向量 $w$，否则它正交于所处的张成空间。$w$ 仍满足 (Ty2)。把它写成多项式，每个对称组用一列变量 $X_{a,g}$，同组内一个颜色 $a$ 的因子为 $X_{a,g}$，每个例外站另用单独的一列。此写法在分组对称空间上单射，每个例外列次数为一。顶向量条件即
$$
 \sum_g X_{i,g}\partial_{X_{a,g}} w=0\qquad (i< a).
$$
故给第 $a$ 行加任意倍第 $i$ 行不改变值。非空对称组数至多 $b$，对变量的稠密开集，前 $b$ 行在这些组列上有满列秩。把第 $b$ 行以下各行在这些组列上的值全消成零。若 $\sum_{a>b}n_a>\sum k_B$，因每个单项式的行次数固定且例外列总次数只有 $\sum k_B$，消去后多项式将恒为零，矛盾。于是得 (Ty4)。这里未用近似的换色操作。

##### 三　对角修正与比较

对 (Ty4) 求和给 $d\le C NE$。令 $n(x)=1-e_{11}(x)$，并将下列两点量在 $x$ 平移平均、在 $v$ 中取期望，$y=x+z$：
$$
 K_0(z)=\frac12\overline{\langle n(x)n(y)+
                  \sum_{a>1}e_{aa}(x)e_{aa}(y)\rangle}
     +\sum_{i< a}\Re\overline{\langle e_{ai}(x)e_{ia}(y)\rangle}.
$$
横线只指平移平均。该函数正定，因各项为平方范数核或其实部。异点展开置换，同点计算矩阵单位乘积，得
$$
 h(z)=m-K_0(z)+(d/N)1_{\{z=0\}}.                             \tag{Ty6}
$$
此处 $K_0(0)=m+d/N$。直接用颜色数代替 $d/N$ 会在全群上失去控制。

按 (Sw5)–(Sw7) 以平滑长 $l_0$ 和随机位移均方根 $s$ 作同样的三方向比较，写 $e=E/N$。明确地，平滑保留的非零频率总权至少
$a_*-C l_0^2 e$，因为修正项 $(d/N)(\mu(0)-1/N)$ 非负。位移后的三个平均和满足
$$
 (s^2+C s l_0+C l_0^2)e
 \ge (1-e^{-s^2\lambda_R})(a_*-C l_0^2e)
        -3(d/N) l_0^{-3}.                                    \tag{Ty7}
$$
这是 (Sw6) 中仅替换对角值、(Sw7) 中沿用任意维路径式。现在 $d/N\le C E=CN e$。取 $s=R^{11/13}$，$l_0=\lfloor R^{7/13}\rfloor$，则 $s^2/R^2,l_0/s,N/(s^2 l_0^3)$ 都为 $O(R^{-4/13})$。移项除以 $s^2$ 得 $e\ge(1-C R^{-4/13})\lambda_R a_*$。由 (Ty3)，每个共同本征值对都满足 (Ty1)。

##### 四　顶向量计数

若 $p>0$ 且 $E\le u p/R^2$，$u\ge1$，把剩余颜色归一成概率 $r_i=n_{i+1}/p$，则
$$
 H(r):=-\sum_i r_i\log r_i\le C(1+\log u),\qquad
 M_\nu=\frac{p!}{\prod_{a>1} n_a!}\le e^{Cp(1+\log u)} .         \tag{Ty8}
$$
由 (Ty4)，$\Pr_r(i\ge b)\le\min(1,C u b^{-2/3})$，沿二进尺度求和得 $\mathbb E_r\log i\le C(1+\log u)$。与归一的 $i^{-2}$ 比较熵给第一式；多项分布中指定次数的概率至多一给第二式。

记 $A_p(u)$ 为正则表示中由上述 $p$、上述能量界的顶向量经全局换基产生的子空间投到每色恰一次后的维数。则
$$
                 A_p(u)\le\binom Np \exp(Cp(1+u)).             \tag{Ty9}
$$
先数给定 $\nu$ 中全部有界能量向量。在这个固定词基中，$e^{-R^2H_{\rm perm}}$ 是交换过程的转移矩阵，忘掉非首色的区别后只剩 $p$ 个标记站的排斥过程。任一词的对角概率至多其二色像的对角概率，每个二色像有 $M_\nu$ 个原像。由 (Ht3)–(Ht4) 的同一耦合链估计，在固定第三分量中每条链只有至多一个向量，故在 $R^2$ 时刻二色的单个固定粒子数热迹至多 $e^C$。所以此型中能量限制下的维数至多 $e^{C+up}M_\nu$。

再看一个顶向量的全部全局换基。将 $g^{\otimes N}v$ 投到每色恰一次，作为 $g$ 的多项式只含每行一次、列次数为 $n_1,n_2,\ldots$ 的单项式，至多 $N!/\prod n_a!=\binom Np M_\nu$ 个，故张成维数至多此数。余下颜色的分拆数至多 $2^p$，将两种计数相乘求和即得 (Ty9)。

这些空间确实覆盖所需谱。对每个能量，所有顶向量的酉换基轨道的张成有不变正交补。若补空间非零，它在全局酉群下不变，微分再复线性延拓得在各 $T_{ab}$ 下不变。取其中字典序最大的非零权空间又给一个顶向量，矛盾。将上述张成投到每色恰一次即得全群相应本征空间。$p=0$ 只产生常数。即使按型相加有重计，(Ty9) 也可用于热迹上界。

#### 第 17 章　满根投影质量与完全图比较的有限修正

##### 投影质量

在 (Sw12) 取 $n=N$、$M=2\lfloor n/2\rfloor\ge4$，则有以下精确值，适用于(Sw11) 所在章第五节的满根表及奇体积时的一个额外相位一。

$$
 \|P^{(j)}\psi\|^2=
 \frac{n-2p+1}{n-p+1}
 \begin{cases}
 n/(n-p),&n\text{ 偶},\\
 \dfrac{n-1}{n}\left(\dfrac{2n}{n-p}-\dfrac{n-2}{n-1-p}\right),
       &n\text{ 奇}.
 \end{cases}
 \tag{Fc1}
$$

事实上 $(-1)^l b_l=\binom{M-l}{l}+\binom{M-l-1}{l-1}$，第二项在 $l=0$ 时取零。这是把圆上的匹配按是否使用一条指定边分类，奇体积额外点不能贡献，因为其余次数差须是偶数 $M$ 的倍数。将 (Sw12) 除以其 $l=0$ 项。若 $n$ 偶，各项为 $r_l(n-1)$，其中 $r_l(m)=\binom{p}{l}/\binom{m}{l}$。若 $n$ 奇，各项为
$\tfrac{n-1}{n}\left(2r_l(n-1)-\tfrac{n-2}{n-1}r_l(n-2)\right)$。利用
$\sum_{l=0}^p r_l(m)=(m+1)/(m+1-p)$ 即得 (Fc1)，此求和式可把 $r_l(m)$ 写成 $\binom{m-l}{m-p}/\binom{m}{m-p}$ 后直接求和。


##### 结论

这里用 (Sw8) 的未经扰动的平面波 $\omega_y=e^{2\pi i y_1/R}$。取 $n=N$，$k=n-2p$，$j=k/2$，
$$
 \Theta_p=\lambda_R p(1-(p-1)/n).
$$
这是 (Ty1) 右端去掉相对误差因子后的二色块数值。令 $E_{\rm pw}$ 为该平面波投到所选 $j$ 再归一的能量。对所有充分大的 $R$ 及 $2\le p\le n/2$，投影非零且一致地有
$$
 \frac{E_R(j)}{\Theta_p}
 \le\frac{E_{\rm pw}}{\Theta_p}
 =1-\frac{(1+2\cos(2\pi/R))(p-1)}{n(n-p+1)}
                  +o\!\left(\frac{p-1}{n^2}\right).
 \tag{Fc3}
$$
这给 (Sw10) 单侧相对误差 $O(1/n)$，因为 $p=1$ 有精确平面波。当 $R$ 大时，每个 $p\ge2$ 均严格低于 $\Theta_p$。特别地，若 $c_R$ 是使 $H_{\rm perm}\ge c_R(\lambda_R/n)K$ 成立的最大系数，则
$$
                    \liminf_R n(1-c_R)\ge3                       \tag{Fc4}
$$
由 $p=\lfloor n/2\rfloor$ 即得。这一障碍只给最佳系数的单侧估计，未识别其实际误差首项。

##### 相干态和单态的删点公式

记 $x=p/n$，取单位乘积向量
$\chi=\bigotimes_y(\sqrt{1-x},\sqrt x\,\omega_y)^{\mathsf T}$。
对 $U=\left(\begin{smallmatrix}a&b\\-\bar b&\bar a\end{smallmatrix}\right)$ 取归一 Haar 积分，设
$$
 \begin{split}
 A&=(1-x)a+x\bar a,\quad
 D_y=2\sqrt{x(1-x)}\,\Im(b\omega_y),\quad L_y=A+iD_y,\\
 P&=\prod_y L_y,\qquad I=\int\bar a^k P\,dU,\qquad
 G_{yw}=\int\bar a^k\prod_{r\notin\{y,w\}}L_r\,dU .
 \end{split}
$$
按 (Sw12) 前的矩阵元正交性，$(k+1)\int\bar a^k U^{\otimes n}\,dU$ 正是投到总自旋 $j$ 且第三权 $j$ 的投影。它只选出 $\chi$ 中的 $p$ 个负槽分量，故
$$
   (k+1) I=\binom np x^p(1-x)^{n-p}\|P^{(j)}\psi\|^2 .
$$
把 $h_{yw}$ 插入同一积分，因 $h_{yw}$ 投到两槽的反对称单态，群在单态上平凡，而这两槽乘积在单态上的质量为 $x(1-x)(1-\Re\bar\omega_y\omega_w)$。因此投影后
$$
  \langle h_{yw}\rangle=x(1-x)(1-c_{yw})G_{yw}/I,\qquad
               c_{yw}=\Re\bar\omega_y\omega_w .                 \tag{Fc5}
$$
$R\ge3$ 时相位的一、二次幂和均为零。以 $1-c_{yw}$ 为权在无序不同站对上归一平均，权和为 $n^2/2$，$c_{yw}$ 的加权平均为 $-1/2$。由完全图二色恒等式 $\sum_{y< w}h_{yw}=p(n-p+1)/2$，有
$$
               \operatorname{avg}_{1-c} G_{yw}/I
                         =(n-p+1)/(n-p).                       \tag{Fc6}
$$

##### 两个群积分的集中

写 $b$ 为单位复圆盘上的均匀点，$a=\sqrt{1-|b|^2}\, e^{i\theta}$，$\theta$ 独立均匀。设 $r=|b|$，
$$
 \mathcal D=\{r\le1/8,\ |A|\ge1/2\},\qquad
 J=\int_{\mathcal D}\bar a^k P\, r^2 A^{-4}\,dU .
$$
我们证明，$2\le p\le n/2$ 时一致有
$$
        I\asymp (n\sqrt p)^{-1},\qquad
        n J/I=\frac{p-1}{p(1-x)^2}+o(1).                       \tag{Fc7}
$$
由 $L_y$ 是自旋相干向量的矩阵元，
$|L_y|^2=(\Re a)^2+((1-2x)\Im a+D_y)^2\le1$。对 $\sum(1-|L_y|^2)$ 求和，利用 $\sum D_y=0$、$\sum D_y^2=2n x(1-x)r^2$，得
$$
 |P|\le\exp\{-\tfrac n2(1-2x(1-x))r^2
                 -2p(1-x)(1-r^2)\sin^2\theta\}.               \tag{Fc8}
$$
删去至多两因子时相同界只多 $e$ 倍。$\mathcal D$ 之外该界为 $O(e^{-c n})$。确实若 $r\le1/8$ 而 $|A|<1/2$，从 $|A|^2=(1-r^2)(1-4x(1-x)\sin^2\theta)$ 得 $p\sin^2\theta\ge c n$。因此在 $\mathcal D$ 内对任意固定 $l\ge0$，$|P|r^l$ 的积分至多 $C_l n^{-1-l/2}p^{-1/2}$。

现在取任意序列，经子列可使 $x\to x_*$，且 $p$ 固定或趋于无穷。置 $b=y/\sqrt n$，以 $d^2y/\pi$ 表平面归一面积元。令 $B=1-x+x e^{-2i\theta}$。在 $\mathcal D$ 上
$$
 \bar a^k P
  =(1-r^2)^{n-p}e^{2ip\theta}B^n
    \exp\left\{\frac{n x(1-x)r^2}{A^2}
                  +O(n x^{3/2}r^3)\right\}.                  \tag{Fc9}
$$
这只是将 $\prod_y(1+iD_y/A)$ 取对数，线性和为零。余项在有界 $y$ 上趋零。将积分中的 $(a,b)$ 同时换号不改值，故可只看 $-\pi/2\le\theta\le\pi/2$，其归一测度 $d\theta/\pi$。

若 $p\to\infty$，再置 $w=\sqrt p\,\theta$。因
$\log B=-2ix\theta-2x(1-x)\theta^2+O(x|\theta|^3)$，(Fc9) 逐点趋于
$$
 \exp[-(1-x_*)^2|y|^2-2(1-x_*)w^2].
$$
由 (Fc8) 控制积分，即 $n\sqrt p\,I$ 趋于严格正有限值。对 $n^2\sqrt p\,J$ 另乘趋于 $|y|^2$ 的因子，故二者之比趋于 $(1-x_*)^{-2}$。

若 $p$ 固定，(Fc9) 逐点趋于
$e^{-|y|^2}e^{2ip\theta+p(e^{-2i\theta}-1)}$。因此 $n I\to e^{-p}p^p/p!$。计算 $n^2J$ 时另乘 $|y|^2e^{-4i\theta}$，极限为 $e^{-p}p^{p-2}/(p-2)!$。比值为 $(p-1)/p$。两种情况均由 (Fc8) 支配，且当 $p\to\infty$ 时的正极限随 $x_*\in[0,1/2]$ 有统一上下界。由子列判别得 (Fc7)。

##### 角向二次项

在 $\mathcal D$ 上展开
$$
 \frac1{L_y L_w}
   =A^{-2}-i(D_y+D_w)A^{-3}
    -(D_y^2+D_yD_w+D_w^2)A^{-4}
    +O(x^{3/2} r^3).
$$
令 $b$ 乘任一 $R$ 次单位根，$P$ 不变，$a,A$ 也不变。对这组旋转平均，线性项为零，括号中的二次和成为
$2x(1-x)(2+c_{yw})r^2$。据 (Fc7)–(Fc8)，得到与站对无关的 $C_{n,p}$ 使
$$
 G_{yw}/I=C_{n,p}-2x(1-x)c_{yw}J/I+O(x^{3/2}n^{-3/2}+n^{3/2}e^{-cn}).
$$
余项一致为 $o((p-1)/n^2)$。代 (Fc6)–(Fc7) 消去常数，
$$
 \frac{G_{yw}}{I}
 =\frac{n-p+1}{n-p}
  -\frac{2(p-1)}{n(n-p)}(c_{yw}+1/2)
  +o((p-1)/n^2).
$$
只有第一坐标的键在 (Fc5) 中非零，均取 $c_{yw}=\cos(2\pi/R)$。求和再除以 $\Theta_p$ 即得 (Fc3)。

#### 第 18 章　交换过程的混合剖面与似然比

##### 一　全群的三个极限

本章用无圈权的三维周期交换过程，每条无向键率 $1/2$。$U$ 指均匀置换，$\pi_t$ 从恒等元起步，$L_t$ 是其对 $U$ 的概率密度，范数均对 $U$ 取。记
$$
 t_R(s)=\frac{\log N+2s}{2\lambda_R},\qquad
 \lambda_R=1-\cos(2\pi/R),\qquad z=e^{-s}.
$$
令 $\phi(x)$ 为六维列向量，由三个坐标 $2\pi x_i/R$ 的正余弦各乘 $\sqrt2$ 组成。其均值零、协方差单位、模平方恒为六。定义
$$
 F(\pi)=N^{-1/2}\sum_x\phi(x)\cdot\phi(\pi x).
$$
对每个固定实数 $s$，
$$
 \begin{aligned}
 \| L_{t_R(s)}-\exp(zF-3z^2)\|_2&\longrightarrow0,\\
 d_{\rm TV}(\pi_{t_R(s)},U)&\longrightarrow
                2\Phi(\sqrt6 z/2)-1,\\
 \|L_{t_R(s)}-1\|_2^2
   =\|L_{2t_R(s)}-1\|_\infty&\longrightarrow \exp(6z^2)-1 .
 \end{aligned}                                                  \tag{Wi1}
$$
$\Phi$ 为标准正态分布函数，$d_{\rm TV}$ 取最大事件概率差。齐性使每个确定起点都有相同距离。故全变差和二次距离的混合时间在主阶 $(\log N)/(2\lambda_R)$，一致相对误差的混合时间在 $(\log N)/\lambda_R$，窗口均为 $\lambda_R^{-1}$ 阶。这是三维周期盒上的断言，未把确定初态的交换热核当作圈权图律。

##### 二　热迹的尾部

欲证
$$
 \limsup_R\operatorname{Tr}_{\rm reg} e^{-2t_R(s) H_{\rm perm}}
                  \le \exp(6z^2).                              \tag{Wi2}
$$
先从 (Ty1)、(Ty3)、(Ty9) 消去所有发散的 $p$。每个型的能量至少为
$$
 e_p=(1-C R^{-4/13})\lambda_R p\max(1-p/N,1/2).
$$
固定充分大常数 $u_0>100$。对 $E\le u_0p/R^2$，该 $p$ 的总贡献至多 $\binom Np e^{C p-2t_R(s)e_p}$。其余按 $u_0 2^l p/R^2< E\le u_0 2^{l+1}p/R^2$ 分段，用 (Ty9) 得
$$
 \binom Np\sum_{l\ge0}\exp\left[Cp(1+2^{l+1}u_0)
                          -2t_R(s)2^l u_0 p/R^2\right].
$$
取 $u_0$ 足够大，这项对所有 $p\ge1$ 的和趋零，因为 $R^2\lambda_R\to2\pi^2$。前一项在 $p\le N/\log N$ 时至多 $C_s^p/p!$，用 $R^{-4/13}\log N=o(1)$。对较大 $p$ 用 $\binom Np\le(eN/p)^p$ 得至多 $\exp(-p\log N/3)$。从而在 (Wi2) 中先只看任一固定 $k_0$ 以下的 $p$，其余贡献在 $k_0\to\infty$ 时一致消失。

$p\le k_0$ 的顶向量产生的每色各一次部分在 (Rk3) 的 $\mathcal V_{k_0}$ 内。确实每个原词除 $p$ 站外全同，因而在剩余站上对称，换基和投影保持这种不变性。这里按输出站的原标号或按输入站的像定义 $\mathcal V_k$ 等价，因为指示 $k$ 个输入分别有指定的 $k$ 个输出也就是逆向的相同指示。因此只需对 $\mathcal W_k$ 的固定 $k\ge1$ 再作锐估计。

##### 三　固定数目的互异标号

令 $\Omega_k$ 是 $k$ 个互异有序格点的集合，取均匀测度。交换同时移动这 $k$ 个点，相邻的两个点可直接交换。记对应正算符为 $H_k$，其型为 $\mathcal E_k$。取子空间 $B_k$ 正交于所有缺至少一个坐标的函数。则
$$
 H_k|_{B_k}\ge (1-C R^{-4/13})\lambda_R k(1-(k-1)/N),\qquad
 \operatorname{Tr}_{\Omega_k}e^{-R^2H_k}\le C_k .                \tag{Wi3}
$$
第一条由 (Rk3) 第一行的固定输入证明与 (Ty1) 得。第二条按 (Ty9) 证明中的忘色法，纤维大小 $k!$。固定输入集合的函数子空间被 $H_{\rm perm}$ 保持，去掉少坐标部分后仍被保持。各输入集合的这些剩余空间投到 $\mathcal W_k$ 张成该层，投影与算符对易，故其热迹至多 $\binom Nk$ 倍 $B_k$ 上的热迹。

还需锐重数。对充分大 $R$，
$$
 \dim 1_{[0,(k+1/2)\lambda_R]}(H_k|_{B_k})\le 6^k,             \tag{Wi4}
$$
这里取谱投影的秩。给出所需的紧性证明。把 $\Omega_k$ 上的函数延拓到全部格点组，每个重合的组按固定坐标次序逐个给点找最近的空位，平局取固定规则。每坐标移动至多 $k$ 格，互异组不动。记延拓为 $f^*$。在全格独立游走的均匀归一化下，
$$
 \|f^*\|_a\le C_k\|f\|_a\quad(a=1,2),\qquad
 \mathcal E_{\rm free}(f^*)\le C_k\mathcal E_k(f).
                                                               \tag{Wi5}
$$
第一条由有界重数。对一条自由步，其两端的延拓选点逐坐标距离至多 $2k+1$。对各对应点用最短格路连接，取这些路之并。在每个连通分支，始末标号集合相同，空位也等数，故可由至多 $C_k$ 次相邻格点交换相连，例如先分解为换位，再沿树实现。略去不改组态的交换。这样每个中途位置与对应原坐标相距至多 $C_k$，给定中途组态至多 $C_k$ 个原自由步可经过。沿路用 Cauchy 界即得。

若 $\|f\|_2^2+R^2\mathcal E_k(f)$ 有界，将 $f^*$ 作网格常数延拓到 $(\mathbb T^3)^k$，可取强 $L^2$ 收敛子列。确实自由离散傅里叶频率按中心代表，$R^2$ 乘其特征值至少是频率平方的常数倍。故高频尾的二次范数平方一致为 $O(M^{-2})$，每个有限频率的网格函数又一致趋于相应连续指数。重合组的格子总体积趋零，强收敛使那里无范数损失，原内积的极限得到保留。极限 $f_\infty$ 满足
$$
             \tfrac12\int|\nabla f_\infty|^2
                         \le\liminf R^2\mathcal E_k(f).
                                                               \tag{Wi6}
$$
为取得系数一，先由 (Wi5) 控制全空间的各个乘 $R$ 的前差分，弱极限为分布导数。在离所有对角线距离大于任一固定 $\epsilon>0$ 的区域，独立移动的型项全在原交换型内，均匀权比趋一。弱下半连续再令 $\epsilon\downarrow0$，对角线零测且极限在全空间为 $H^1$，得到 (Wi6)。

对 $B_k$ 中序列，极限正交于缺坐标的连续函数，故其每个非零傅里叶系数的 $k$ 个三维频率皆非零。自由型的最低连续值为 $2\pi^2 k$，恰 $6^k$ 维，正交补至少 $2\pi^2(k+1)$。若 (Wi4) 失败，取 $6^k+1$ 个正交归一低能向量，对其共同子列和任意固定线性组合用 (Wi6)，与此谱隙矛盾。

因此 $\mathcal W_k$ 在 (Wi2) 中的贡献上极限至多
$$
     \limsup\binom Nk\left[
       6^k e^{-2t_R(s)(1-O(R^{-4/13}))\lambda_R k}
         +C_k e^{-(2t_R(s)-R^2)(k+1/2)\lambda_R}\right]
         =\frac{6^k z^{2k}}{k!}.
$$
加上常数层并用第二节的尾部，得 (Wi2)。


##### 四　有限标号的均匀混合与跳跃噪声

固定 $k$，从任一互异组起步，当 $v/R^2\to\infty$ 时该 $k$ 个标号趋于均匀互异组，全变差误差对起点一致。给出由 (Wi5) 得到的证明。自由傅里叶展开在频率半径 $M$ 内用一阶范数，外部用型，结合延拓及原二阶范数受延拓二阶范数控制，有
$$
 \|f\|_2^2\le C_k M^{3k}\|f\|_1^2+
                     C_k M^{-2} R^2\mathcal E_k(f)\quad(M\ge1).
$$
从点质量起步，令 $f$ 为时刻 $v$ 的密度，$Y=\|f\|_2^2$。$Y'=-2\mathcal E_k(f)$，在 $Y\ge2C_k$ 时取 $M=(Y/(2C_k))^{1/(3k)}$ 得 $R^2Y'\le-c_kY^{1+2/(3k)}$。故时刻 $R^2$ 二阶范数一致有界。再由 (Ty1)、(Rk3) 在非常数空间上给的 $c/R^2$ 间隙得到断言。由于每个时刻交换置换与逆置换同律，观察若干固定输出位的原标号也成立。

写 $\lambda=\lambda_R$。$\pi_v$ 上的 $F$ 是均值衰减率 $\lambda$ 的特征函数，期望为 $6\sqrt N e^{-\lambda v}$。其跳跃鞅 $M_v$ 给出
$$
 F(\pi_t)=6\sqrt N e^{-\lambda t}
            +\int_0^t e^{-\lambda(t-v)}dM_v .
$$
交换输出位 $x,y$ 时，增量为
$$
 \Delta_{xy} F=N^{-1/2}
       (\phi(\pi^{-1}x)-\phi(\pi^{-1}y))\cdot(\phi(y)-\phi(x)).
$$
故 $|\Delta F|\le C/(\sqrt N R)$，可预测二次变差率
$B(\pi)=\tfrac12\sum_{x\sim y}(\Delta_{xy} F)^2\le C/R^2$。均匀律下
$$
 {\mathbb E}_U F^2=6N/(N-1),\qquad
 {\mathbb E}_U B=2\lambda {\mathbb E}_U F^2.
$$
第一式用两点无放回协方差 $-I/(N-1)$；第二式对 $F^2$ 取平稳生成元。$R^2 B$ 为 $O(N)$ 个有界局部量除以 $N$ 之和，均匀律下两条不相交键的协方差 $O(1/N)$，因为至多四次无放回抽样与有放回抽样在此误差内。因此 $B/(2\lambda)$ 在均匀律下二次平均趋六。前述至多四点混合分别应用于一、二阶矩，得到 $v/R^2\to\infty$ 时同样结论，且对初始置换一致。

在 $t=t_R(s)$ 时，从 $t/2$ 以前来的加权二次变差至多 $Ce^{-\lambda t}$。其后用上面一致界积分，得
$$
 \int_0^t e^{-2\lambda(t-v)}B(\pi_v)\,dv\longrightarrow6
 \quad\text{于 }L^1 .
$$
鞅项因此趋于 $\mathcal N(0,6)$。为说明此步无需额外正则性，对加权鞅 $Y$ 和其可预测二次变差 $V$，计算 $\exp(iuY+u^2V/2)$ 的期望增量。补偿跳跃的线性项与漂移相消，二次项由 $V$ 消去。余项绝对值积分至多 $C_u\max|\Delta F|$ 乘一致有界的 $V_t$，因为全程 $V_t\le C$。故特征函数趋于 $e^{-3u^2}$。从恒等置换及从均匀律起步分别给出
$$
 F(\pi_{t_R(s)})\Rightarrow \mathcal N(6z,6),\qquad
 F(U)\Rightarrow \mathcal N(0,6).                              \tag{Wi7}
$$
后者的初项在二次平均下消失。均匀律下任意固定指数矩也收敛。确实逐个揭示像时，不同下一像的补全可用一次交换配对，使 $F$ 的差至多 $C/\sqrt N$。鞅差逐次使用有界变量指数估计，得 $\mathbb E_U e^{u F}\le e^{Cu^2}$。

##### 五　从一维起伏识别整个热核

写 $G=\exp(zF-3z^2)$。由 (Wi7)，$\mathbb E_U G^2\to e^{6z^2}$，而对 $G$ 先截顶再取极限给
$\liminf\mathbb E_U L_{t_R(s)}G\ge e^{6z^2}$。热核对称及齐性给
$$
 \mathbb E_U L_t^2=L_{2t}({\rm id})
       =\operatorname{Tr}_{\rm reg}e^{-2tH_{\rm perm}} .
$$
代 (Wi2) 展开平方差得到 (Wi1) 首式，且热迹上界必须取等。减常数后的核正定，故绝对最大值在对角。最后对 $G$ 算一半的平均绝对偏差即得正态位移的全变差公式，完成证明。

#### 第 19 章　圈权改变下的热核与圈型盲区

##### 一　从均匀置换转到 Ewens 测度

令 $q\ge1$ 为固定整数，$Q_q$ 是置换空间上以 $q^{c(\pi)}$ 加权的均匀律。令 $Q_{q,t}$ 为相同方式加权的无权交换时刻 $t$ 的分布。$q=2$ 时就是本文的时间圆。取 (Wi1) 的 $t=t_R(s),z=e^{-s}$，证明
$$
 \begin{split}
 \| L_t-e^{zF-3z^2}\|_{L^2(Q_q)}&\longrightarrow0,\qquad
 \mathbb E_{Q_q}L_t\longrightarrow1,\\
 d_{\rm TV}(Q_{q,t},Q_q)&\longrightarrow 2\Phi(\sqrt6 z/2)-1,\qquad
 \left\|\frac{dQ_{q,t}}{dQ_q}-1\right\|_{L^2(Q_q)}^2
                              \longrightarrow e^{6z^2}-1 .
 \end{split}                                                   \tag{Ew1}
$$
而对包含**全部**圈长的无标号分拆 $\mathcal C$，甚至有
$$
       d_{\rm TV}\left((\mathcal C)_\# Q_{q,t},
                         (\mathcal C)_\# Q_q\right)\to0.         \tag{Ew2}
$$
故在每个固定窗口偏移上，圈型观察均看不见标号观察的非平凡偏差。带权时间族本身未被断言具有半群性质。(Ew2) 不识别更早的圈型混合时间。

##### 二　低次函数的换测度估计

存在仅依赖 $q$ 的 $A>1$，对所有 $p$ 和 (Rk3) 的 $\mathcal V_p$，
$$
            \|f\|_{L^2(Q_q)}\le A^p\|f\|_{L^2(U)}
                         \qquad (f\in\mathcal V_p).             \tag{Ew3}
$$
下面用有限群直接证明。所需正交事实由对矩阵作群平均得到。不可约复表示间的交织算子或零或为同构，自交织由取任一本征值知为标量。有限群表示取不变内积后按不变正交补分解。对矩阵单位作交织平均，等价不可约表示间留下迹除以维数，不等价者为零。因此矩阵元在均匀律下按不可约类型正交，同型标准矩阵元互相正交且平方范数为维数的倒数。所有矩阵元张成全函数空间，因为正则表示的矩阵元包括各点指示。这也给出特征标内积等于交织维数。

先限制到某不可约表示 $\rho$ 的矩阵元空间，$d_\rho$ 指表示维数。写 $f=\sqrt{d_\rho}\operatorname{tr}(B\rho)$。给定任一 $q$ 色数量表，把站分成对应大小的组，组内置换群的直积记 $J$。等概率抽一个这样的着色，再均匀取保持颜色的置换，得到共轭不变律 $\mu_J$。其相对均匀密度 $\chi_J$ 是给定置换固定的这种着色的个数，即着色置换表示的特征标。各数量表的等权平均恰是 $Q_q$，因为所有固定着色之和为 $q^{c(\pi)}$，每个数量表的平均固定数均为一。

分解 $\chi_J=\sum_\gamma m_\gamma\chi_\gamma$。令 $P_\gamma$ 是 $\rho\otimes\bar\rho$ 中对应类型的正交投影，重数为 $g_\gamma$。$\chi_J$ 为实数，可用其共轭展开，故
$$
 \mathbb E_U[\chi_J\,(\rho\otimes\bar\rho)]
       =\sum_\gamma (m_\gamma/d_\gamma)P_\gamma .
$$
由交织与迹，$P_\gamma$ 在任一因子上的偏迹为 $(g_\gamma d_\gamma/d_\rho)I$。把 $(B\otimes I)$ 与 $(I\otimes\bar B)$ 在正权 $P_\gamma$ 下用迹的 Cauchy 不等式，
$$
 |\operatorname{tr}[(B\otimes\bar B)P_\gamma]|
   \le(g_\gamma d_\gamma/d_\rho)\operatorname{tr}BB^*.
$$
于是
$$
 \|f\|_{L^2(\mu_J)}^2
 \le \sum_\gamma m_\gamma g_\gamma\,\|f\|_{L^2(U)}^2
 =\dim\operatorname{End}_J(\rho)\,\|f\|_{L^2(U)}^2.             \tag{Ew4}
$$
末式可把 $\chi_J$ 对 $|\operatorname{tr}\rho|^2$ 的平均写成对 $J$ 的平均，正是自交织维数。


##### 三　组内自交织数的指数界

若 $\rho$ 的矩阵元出现在 $\mathcal V_p$，则 $\rho$ 出现在互异 $p$ 元组的置换表示中，因为这些指示给出该空间的张成。把后者按底层 $p$ 元集分纤维，纤维是 $S_p$ 正则表示。对每个 $p$ 元集选一个参考排序，群作用就是把纤维送到新纤维，并在内部作用由两种排序决定的 $S_p$ 元素。故分解此正则表示后，$\rho$ 必在如下某个表示 $\mathcal A_\xi$ 内。每个 $p$ 元集携带一份 $S_p$ 的某不可约表示 $\xi$，用上面相同的排序换元。这里用到的 $S_p$ 类型数至多 $2^p$，因不可约特征标是共轭类函数中的正交系，共轭类按整数分拆区分。

$\mathcal A_\xi$ 上的 $J$ 自交织算子按有序的集合对 $(C,D)$ 写成分块矩阵，$|C|=|D|=p$。每个 $J$ 轨道只需决定其中一个块，其余由群作用决定。各色只需记录 $C\cap D,C\setminus D,D\setminus C$ 的大小，故轨道数至多 $(p+1)^{3q}$。固定一对，块必须交织其稳定群在两个纤维上的表示。这个群在 $C$ 上的像为按颜色及是否属于 $D$ 划出的至多 $2q$ 组的全部组内置换，在 $D$ 上同理。若 $J'$ 是 $S_p$ 中这样的分组群，则
$$
 \dim\operatorname{End}_{J'}\xi
       =\frac1{|J'|}\sum_{g\in J'}|\chi_\xi(g)|^2
       \le [S_p:J']\le(2q)^p ,
$$
因不可约特征标二次平均为一。两个纤维间的交织维数由特征标 Cauchy 界也至多 $(2q)^p$。从而
$$
 \dim\operatorname{End}_J(\rho)
 \le\dim\operatorname{End}_J(\mathcal A_\xi)
 \le(p+1)^{3q}(2q)^p.                                        \tag{Ew5}
$$
子表示上的交织算子可在不变正交补延零。另取一组颜色，即 $J=S_N$，同一证明显示每个 $\mathcal A_\xi$ 包含的类型数至多 $(p+1)^3 2^p$。故 $\mathcal V_p$ 中所有类型数至多 $(p+1)^3 4^p$。对各型用 (Ew4)–(Ew5)，再以普通 Cauchy 界和均匀律下的正交性合并，得 (Ew3)。不需要任何表示分支公式。

##### 四　加权逼近与圈型的消失

以 $P_p$ 记均匀空间到 $\mathcal W_p$ 的正交投影。对每个固定 $a>1$，
$$
 \lim_{k\to\infty}\limsup_R
           \sum_{p>k} a^p\|P_p L_t\|_{L^2(U)}=0 .              \tag{Ew6}
$$
确实平方范数等于 $\mathcal W_p$ 上 $2t$ 的热迹，因投影与热核对易，合成核的对角由右平移不变性相同。对每个能量，所有顶向量产生的每色各一次向量投影张成该能量层。缺额为 $j$ 的顶向量只产生 $\mathcal V_j$ 内向量，如 (Wi2) 证明第二节所示。故 $\sum_p(2a)^{2p}\|P_p L_t\|_2^2$ 仍有一致上界。具体地，在每个能量层按缺额从小到大加入生成向量并取正交基，新向量仍在相应 $\mathcal V_j$ 内，加权平方范数至多 $(2a)^{2j}$。第二节的各段求和只需把 $Cj$ 增加 $2j\log(2a)$。再对 $p>k$ 用 Cauchy 即可。

$F^j\in\mathcal V_j$（$j\ge N-1$ 理解为全空间），均匀律下由 (Wi7) 后的指数界有 $\|F^j\|_2\le(C\sqrt j)^j$。故 $G=e^{zF-3z^2}$ 也满足 (Ew6)，逐项展开到 $j$ 时所有 $p\le j$ 的带权范数和至多 $C_a a^j(C\sqrt j)^j$，乘 $z^j/j!$ 可求和。用 (Ew3) 及 (Wi1) 控制有限段，再扔掉尾部即得 (Ew1) 首式。相同证明在任意固定左右平移后的 $Q_q$ 上一致成立，因为平移保持各 $\mathcal V_p$ 和均匀范数。对每个固定 $u$，$e^{uF}$ 的各固定阶正矩在这些测度下也一致有界。

现在给定两个圈型，取同一均匀随机标号序列，各按其长度分段成圈。所得置换各条件均匀，彼此仅在两侧段尾处可能不同。若取一侧圈型来自 $Q_q$，另一侧独立来自 $U$，则 $F$ 值之差不超过 $C(c_1+c_2)/\sqrt N$，其中 $c_i$ 是圈数。由逐个插入法，$Q_q$ 下圈数均值为 $\sum_{i=1}^N q/(q+i-1)=O_q(\log N)$。结合 (Wi7)，$F$ 在 $Q_q$ 下同样趋于 $\mathcal N(0,6)$，$G$ 的一、二阶矩也收敛。因而 (Ew1) 全部成立。同时两侧 $G$ 值之差趋零于一阶平均即 $L^1$，给定第一侧圈型后第二侧的均值仍是 $\mathbb E_U G\to1$。故 $\mathbb E_{Q_q}[L_t\mid\mathcal C]\to1$ 于 $L^1(Q_q)$，得 (Ew2)。

### 后篇卷3　周期圈的尺度与分裂合并

#### 第 20 章　只需扩散阶以上的时间圆

##### 一　圈长比标号更早达到平衡

记 $u=\beta/R^2$。本章给出只需 $u\to\infty$ 的定量估计，允许 $u=o(\log N)$。对固定整数 $q\ge1$ 有
$$
 \left\|\frac{d(\mathcal C)_\# Q_{q,\beta}}
 {d(\mathcal C)_\# Q_q}-1\right\|_{L^2((\mathcal C)_\# Q_q)}
 \le C_q e^{-c u}\qquad(u\ge C_q).                            \tag{Cr1}
$$
更一般地，设 $W$ 是任意确定置换。将热核 $L_\beta$ 左或右平移 $W$，再按共轭类平均，所得函数与常数一之差在 $L^2(Q_q)$ 下也满足右端界。特别地，时间圆上任意多次确定的瞬时置换若都在一个位置并成一次，圈数权的平均对位置接线有这一一致估计。不同位置的多次置换需要另作分析。

##### 二　每个不可约表示只取一次热迹

对每个不可约表示 $\rho$，以 $H_\rho$ 记周期交换算符，$B_\rho(v)=\operatorname{tr}e^{-v H_\rho}$。存在供每个非常数型使用的整数 $p_\rho\ge1$，该型矩阵元属于 $\mathcal V_{p_\rho}$，且对任意固定 $a>1$，
$$
 \sum_{\rho\ne1}a^{p_\rho} B_\rho(v)\le C_a e^{-c v/R^2}
                        \quad(v/R^2\ge C_a).                    \tag{Cr2}
$$
在 (Ty2) 的词张量空间按格点置换的不可约表示分块，各型为表示与重数空间的张量积。每个类型都出现，因为各色各一次给正则表示。$T_{ab}$ 对易于格点作用，故在每个类型只作用于重数空间，这直接由自交织为标量得到。在每一重数空间取一个字典序最高的单位权向量。把它与表示的**全空间**张量相乘，即得到一整份满足 (Ty2) 的向量空间。在此处选定 $p_\rho$ 为其缺额。$p_\rho=0$ 仅可能是常数型。至少一个该型向量在 $N-p_\rho$ 个站的置换下不变，因每个词具有这种性质，对一个非零词系数在其同色站上对称化即可。其矩阵元因而属于 $\mathcal V_{p_\rho}$：固定该不变向量在右的系数只依赖其余站的像，任取右向量可用群平移张成。

给定 $p=p_\rho$，这些选出的各份空间两两正交，能量 $\le w p/R^2$ 的总维数至多 $\exp(Cp(1+w))$，$w\ge1$。确实只用 (Ty9) 的**第一步**固定颜色数热迹和分拆数即可，不用产生所有重数空间。最低能量至少 $c p/R^2$，由 (Ty1)、(Ty3) 在所选向量上使用。先看 $E\le p/R^2$，再分 $2^l p/R^2< E\le 2^{l+1}p/R^2$ 求和，得 (Cr2)。

现在 $L_v$ 的矩阵元展开在 $\rho$ 型上为
$d_\rho\operatorname{tr}(\rho(\pi)^*e^{-vH_\rho})$，这是均匀正交公式和 Poisson 生成元的直接结果。平移只在热算符一侧乘酉矩阵。共轭平均后变成共轭特征标乘一个绝对值至多 $B_\rho(v)$ 的系数。由 (Ew3)、(Cr2) 三角求和得第一节平移结论。取 $W=1$，这正是 $Q_q$ 条件于圈型的 $L_v$，再除以其均值即得 (Cr1)。

##### 三　保留有限个标号的共轭平均

令 $\mathbf r$ 是 $b$ 个互异标号组成的有序列，$J(\mathbf r)$ 是逐个固定它们的置换群，$\mathcal P_{\mathbf r}$ 表示按此群共轭平均。$b$ 固定。证明下面允许 $W$ 依赖于根列的估计：
$$
 \mathbb E_{\mathbf r\ {\rm 均匀}}
   \sup_W\|\mathcal P_{\mathbf r}(L_v(\cdot W)-1)\|_{L^2(Q_q)}
        \le C_{q,b}e^{-cv/R^2}\quad(v\ge C_{q,b} R^2).
                                                               \tag{Cr3}
$$
左平移也同样成立。注意上确界在范数之后。

固定非常数 $\rho$，令 $T=e^{-vH_\rho}$，$B=\operatorname{tr}T$，$X$ 是 $T$ 右乘或左乘一个酉矩阵。将 $\rho$ 限制到 $J(\mathbf r)$，分成 $\eta$ 型，维数 $d_\eta$、重数 $m_\eta$，投影 $P_\eta$。共轭平均后矩阵是每型上的 $I_{d_\eta}/d_\eta$ 乘对应的表示因子偏迹。由此
$$
 d_\rho\|\operatorname{Av}_{J(\mathbf r)} X\|_{\rm HS}^2
      \le d_\rho B\sum_\eta
                 \frac{\operatorname{tr}(P_\eta T)}{d_\eta}.    \tag{Cr4}
$$
这里 $\|\cdot\|_{\rm HS}$ 为矩阵二次范数。为验证之，把 $X$ 写成两个因子 $T^{1/2}$ 与 $T^{1/2}U$ 的乘积（另一顺序同理）。用 $P_\eta$ 夹住后偏迹的迹范数至多原夹块的迹范数，由与作用在重数因子上的酉矩阵对偶可见。此范数再由两因子的二次范数乘积控制，平方至多 $B\operatorname{tr}(P_\eta T)$。偏迹的二次范数不超过其迹范数，给出 (Cr4)。

均匀 $\mathbf r$ 使上述各投影按整体共轭均匀旋转，平均投影为 $m_\eta d_\eta I/d_\rho$，右边期望为 $B^2\sum_\eta m_\eta$。$\sum m_\eta\le\sum m_\eta^2\le C_b^{p_\rho}$ 由 (Ew5) 取 $b$ 个单点组及一剩余组得到。左边正是该型平均后系数函数在均匀律下的平方范数。先取上确界再取期望和平方根，用 (Ew3) 换到 $Q_q$，最后用 (Cr2) 求和即得 (Cr3)。若 $\mathbf r$ 的分布密度相对均匀互异组有固定上界，估计只多一个常数。


##### 四　有限标记的时间圆

取 $m$ 个均匀独立时间，测试键可确定、或独立于背景按时间取。每个测试位预定是否强制有桥，其余是率乘 $b_0\in[1/2,1]$ 的独立交换背景。记录含强制桥的一周置换及 (Rk5) 前的所有根对，随后用一个独立均匀置换把零切口的全部标号一起重命名，置换作相应共轭。以 $q^{c(\pi)}$ 乘权，质量按均匀置换的平均权归一。与参照侧 $Q_q$ 及独立均匀根对的乘积律相比，连同测试位置、时间一起，测度差的总变差和范数至多
$$
     C_{m,q}\left(e^{-c_m u}+\beta^{-1}+N^{-1}\right)
                  \qquad (u\ge C_{m,q}).                     \tag{Cr5}
$$
这里 $m$ 固定，测试键若依赖所有时间，也只要求仍是格点异点对。每个参照根对可规定内部互异。本式比较的是总质量接近一的有限测度。

把时间切口移到最长空档的中点，先用此切口的坐标。最初和最后两段的有效时长都至少 $\beta/(4m)$，$m=0$ 时直接用 (Cr1)。条件于中段，所有根先在第一段末端计算，可能有相同标号。按相等关系化为 $b\le2m$ 个不同标号。经过第一段逆输运，条件于中段后这个互异列对均匀互异列的密度一致有界。这由 (Wi5) 后证明的 $R^2$ 时刻点源二次范数界，分两半用半群和 Cauchy 即可，逆输运同律。

再条件于第一段，一周置换的密度恰是最后段热核右平移，平移量由之前的输运给出。均匀重命名可先对根的逐点稳定群共轭平均，再作整体重命名。圈权不变，故由 (Cr3) 及上述有界密度，误差在总变差和范数下至多 $C_{m,q} e^{-c_m u}$。所得参照侧中 $\pi$ 已是独立的 $Q_q$，给定相等模式后根的不同标号均匀无放回，相等模式按**无权**的先前背景分布取。

任意两异时的根相同，要求较早的指定端点经其间背景及强制桥到达较晚的指定端点。中间至少有一段时长达到两时差的 $1/(m+1)$。单粒子的最大转移概率在时长 $a$ 后至多 $C[(1+a)^{-3/2}+1/N]$，由离散傅里叶展开及 $1-\cos t\ge c t^2$（$|t|\le\pi$）逐坐标求和。其余因子都是双随机矩阵，故可将 $a$ 取成两时间圆距离的 $1/(2m+2)$。即使按空档另选切口，该界对给定时间也成立。对两个均匀时间平均再取并得碰撞概率 $O_m(\beta^{-1}+1/N)$。无放回改为独立的代价另至多 $C_m/N$。

最后把切口搬回原位。令从新切口到原切口的输运为 $A$。新坐标的一周置换为 $\pi$，原坐标的一周置换为 $A\pi A^{-1}$。对在该段以后的测试，根按 $A$ 变换；对落在这段以内的测试，原根为 $A\pi^{-1}$ 作用于新根。因最终还要整体均匀重命名，可以完全略去共同的 $A$，只对后一批根应用 $\pi^{-1}$。这个操作在给定 $\pi$ 时保持独立均匀根律，又与整体重命名等变，故总变差代价不增，得 (Cr5)。

##### 五　真实更新的推论

对真实权二图，(Rk2) 可取
$$
        \delta_* =e^{-cu}+\beta^{-1}+N^{-1}
                                                               \tag{Cr6}
$$
代替 $\delta$，只要 $u\to\infty$。证明时引入一个独立均匀重命名，用新标号决定 (Rk6) 的排列起点和次序。图上根、手术和排序过程本身在这种共同变换下不变。二阶求和仅用到 $m=1,2$，故由 (Cr5) 可照原式得到 $CB\sqrt{\delta_*}$；删除侧同桥项只用原桥数一阶界。归一常数由 (Cr1) 前的平均界处理。原短圈、长圈的坏格期望由 (Cr1) 控制，注意实际坏格总长度至多一，故多出至多 $Ce^{-cu}$。对任何初始手术的同一个上界在重命名后仍控制原上确界，最后再对重命名平均即可。该证明无需把手术位置看成典型位置。

进一步，存在从平衡起步的真实过程与连续 $\mathrm{PD}(2)$ 过程的耦合，使
$$
 \mathbb E[1\wedge\sup_{t\le T}\|x(t)-X(t)\|_1]
 \le C(1+T)\left[B\sqrt{\delta_*}+
          \frac{\log(2B)+1+T}{B}\right]
       + C\left(e^{-cu}+\sqrt{(1+T)/N}\right).                 \tag{Cr7}
$$
先用 (Cr6) 取 $h=0$，接着按圈型用 (Cr1) 换成 Ewens 初态的离散周长。在 (Rk1) 的独立圆上抽 $N$ 个点，按已有圈型条件化即可实现这一初态，另取连续提案。这里还须比较从离散周长出发的**连续**过程与真圆过程。给每个抽样标号展开一段长 $1/N$ 的连续区间；连续均匀提案可先抽标号再抖动。若所有抽出的标号互异，可在真圆侧取相应抽样点为提案，如 (Rk1) 的构造，两侧的次序一致，基本弧再多至多每个提案端点 $1/N$ 的位移。互异失败概率 $O((1+T)^2/N)$ 可并入第一项。这样得到 (Cr7)，包括时刻、分合与加删号可在相应失败界内同步。它未断言增长窗上的任意多个空间键标记同步。

因此不必等到整个标号置换达到全变差混合，已可观察到真实宏观排名的平稳动力学。以上结论和 (P1) 的固定温度结论适用的极限次序不同。

#### 第 21 章　每个正扩散时长的谱计数

##### 一　除去大常数限制

(Cr2) 的常数时长限制来自按所有非首色的任意排列计数。现在以数目可变的小盒消去这一损失。仍按 (Cr2) 每个不可约表示取一份，$s$ 为能量乘 $R^2$ 的上界。则
$$
 \sum_\rho\operatorname{rank}1_{[0,s/R^2]}(H_\rho)
       \le \exp\left(C(1+s)^{6/7}\log(2+s)\right).              \tag{Fn1}
$$
另外对含有此能级的任一类型 $\rho$，$J$ 为固定 $q$ 组的组内置换群，
$$
 \dim\operatorname{End}_J(\rho)
       \le\exp\left(C_q(1+s)^{3/4}\log(2+s)\right).             \tag{Fn2}
$$
不要求各组大小正比例于 $N$。特别是保留有限标号和整数圈权时都可用。

##### 二　小盒内部不再重复计入标号自由度

只需考虑 $s\ge1$。对每个有此能级的类型，用 (Cr2) 的同一份顶向量子空间。由 (Ty3) 和 (Ty1)，$p\le Cs$；由 (Ty4)，
$$
                \sum_{a>b}n_a\le Cs b^{-2/3},\qquad
                h:=\#\{a:n_a>0\}\le C s^{3/5}.               \tag{Fn3}
$$
后者取 $b$ 为 $s^{3/5}$ 的整数近似，超出颜色数则直接用颜色数。于是需考虑的颜色数量表至多 $(Cs+1)^{C s^{3/5}}$，因为首色数由其余决定。若 $s\ge N^2$，(Fn1) 由正则表示总维数直接给出，以下设 $s< N^2$。

按每边 $\lceil s^{1/14}\rceil$ 等分为整段，得 $M\le C s^{3/14}$ 个块，边长与 $l=R s^{-1/14}$ 可比。删去块间及跨缝键，得 $H_0=\sum H_B\le H_{\rm perm}$。在每个固定颜色数量的**全词空间**中按极小极大原理计 $H_0$ 在相同门限以下的维数，即已上界原来该词空间中选取的所有本征向量数。先指定各块的颜色数，可能数至多 $(Cs+1)^{M(h-1)}$。固定块表后，(Ty5) 的 $D_B$ 与 $H_B$ 对易，任一门限内的本征向量可选为
$$
                  \sum_B k_B\le C l^2s/R^2\le Cs^{6/7},
                  \qquad D_B=k_B.                              \tag{Fn4}
$$
这样的 $k_B$ 列表至多 $(1+Cs)^M$ 个。

在大小 $n$ 的块的给定颜色词空间中，所有至多取 $k=k_B$ 个站的颜色函数张成 $\mathcal V_k^B$。对给定的有序颜色列 $a_1,\ldots,a_k$，从有序互异 $k$ 站的形式基向量映到“这 $k$ 站的颜色依次为 $a_i$”的指示，交织站置换。遍历至多 $h^k$ 个颜色列就张成该层及以下的全部函数。因此这一层的热迹至多 $h^k$ 倍块内有序 $k$ 标号的热迹，**不另乘选站数**。

在时长 $l^2$，后一个热迹至多 $k!e^C$。如 (Wi3) 中忘记次序，固定粒子数的二色热迹由 (Ht3)–(Ht4) 控制。为明确开边界下的常数，将这个块的三条整边 $r_i$ 各自按 $\lfloor j r_i/2^d\rfloor$ 切分至单站。非空子盒在未到末层时各边可用 $l/2^d$ 的固定倍数控制（末几层长一也如此）。(Ht2) 只用内键。因此相同的加权合并数估计成立，取 $t=l^2$，每个根自旋链对固定粒子数至多贡献一，得该界。$k=0$ 时热迹为一。

由 (Fn4)，各块的热迹界相乘，再乘 $e^{l^2 s/R^2}$，即得所选块表、层表下的本征值计数至多 $\exp(C s^{6/7}\log(2+s))$。对列表求和时 $3/14+3/5<6/7$。故 (Fn1) 成立。


##### 三　组内交织数只需计稀疏列联表

前述 $\rho$ 已出现在数量表为 $\nu$ 的词空间。该词空间的 $J$ 自交织矩阵在两词的共同 $J$ 轨道上常值。轨道由每组中两词的颜色对次数确定。对 $b=\lceil s^{3/8}\rceil$，两个颜色都不超过 $b$ 的那些格子，除 $(1,1)$ 外次数皆至多 $Cs$，故编码开销的对数至多 $C_q b^2\log(2+s)$。任一颜色大于 $b$ 的记录，按出现次数逐个写其组号和两个颜色，长度至多 $Cs b^{-2/3}$，用 (Fn3) 控制。最后 $(1,1)$ 次数由各组大小决定。于是轨道数满足 (Fn2)，子表示延零得到所需界。

##### 四　有限次数的截断

设 $v/R^2\ge u_0>0$，仍用 (Cr3) 的共轭方式保留 $b$ 个互异的标号。把 $L_v$ 的矩阵元展开中所有能量 $>s/R^2$ 的部分记为 $L_v^{>s}$。对固定 $b,q$ 及 $s\ge1$，
$$
 \mathbb E_{\mathbf r\ {\rm 均匀}}\sup_W
       \|\mathcal P_{\mathbf r} L_v^{>s}(\cdot W)\|_{L^2(Q_q)}
             \le C_{u_0,b,q}e^{-u_0 s/2}.                     \tag{Fn5}
$$
全能量版本去掉右边指数后也成立。确实对每一型按 $R^2 E\in[j,j+1)$ 再切，使用 (Cr4) 及其后的求和。那里对 $\sum m_\eta^2$ 用 (Fn2) 的 $b+1$ 组界，均匀律换成 $Q_q$ 时对单个类型直接用 (Ew4) 与 (Fn2) 的 $q$ 组界。每项至多为其热迹乘 $\exp(C_{b,q}(2+j)^{3/4}\log(3+j))$，(Fn1) 使各项之和为指数尾。余下低能部分属于 $\mathcal V_{\lfloor C(1+s)\rfloor}$，由 (Fn3) 前的 $p$ 界与 (Cr2) 的矩阵元观察即知。这里及下文次数大于 $N-1$ 时取全空间。

#### 第 22 章　扩散时间圆的全部圈长与自由模

##### 一　带短圈修正的全分拆

设 $\beta/R^2\to t\in(0,\infty)$，圈权 $q$ 为固定正整数。令 $C_l=C_l(\pi)$ 为恰长 $l$ 的圈数，置
$$
 h_l=\sum_{k\in\mathbb Z^3}e^{-2\pi^2 t l|k|^2},\quad
 A_t=\sum_{l\ge1}\frac{h_l-1}{l},\quad
 G_q(\pi)=e^{-q A_t}\prod_{l\le N}h_l^{C_l}.
$$
记 $L_\beta^\natural$ 为 (Wi1) 的无权热核密度按共轭平均。则
$$
 \begin{aligned}
 \|L_\beta^\natural-G_1\|_{L^2(Q_q)}&\longrightarrow0,\\
 \frac{\mathbb E_0 q^{c(\pi_\beta)}}{\binom{N+q-1}{q-1}}
      &\longrightarrow e^{(q-1)A_t}
       =\prod_{k\ne0}(1-e^{-2\pi^2 t|k|^2})^{-(q-1)},\\
 \left\|\frac{d(\mathcal C)_\# Q_{q,\beta}}{d(\mathcal C)_\# Q_q}
                 -G_q\right\|_{L^2((\mathcal C)_\# Q_q)}
      &\longrightarrow0 .                                    \tag{Ci1}
 \end{aligned}
$$
$\mathbb E_0$ 指无圈权背景。右端乘积和级数均收敛，因 $h_l-1$ 指数衰减。对于 $q=2$，中式正是自旋半热迹除以基态维数的极限。

还有一个不需计算归一系数的抽样表述。先独立取
$$
             D_l\sim {\rm Pois}\left(q(h_l-1)/l\right).
                                                               \tag{Ci2}
$$
令 $J=\sum_l lD_l$，在 $N-J$ 上另抽一个权 $q$ 的 Ewens 置换，把抽出的 $D_l$ 个 $l$ 圈全添回。若 $J>N$ 可任意处理。所得无标号分拆与真实分拆的全变差趋零。特别地，任意固定有限个长度的圈数趋于独立的均值 $q h_l/l$ 的 Poisson 变量，与按 $N$ 归一的全部宏观排名渐近独立，后者在 $\ell^1$ 中趋于 $\mathrm{PD}(q)$。

##### 二　无权的短圈阶乘矩

先取无权交换。任取有限支撑的非负整数列 $a_l$，置 $k=\sum l a_l$。令 $\gamma\in S_k$ 具有这些圈数，$U_\gamma$ 为按该置换重排有序标号的酉算符。写 $(x)_a=x(x-1)\cdots(x-a+1)$。则
$$
 \mathbb E_0\prod_l(C_l)_{a_l}
     =\frac{\operatorname{Tr}_{\Omega_k}(U_\gamma e^{-\beta H_k})}
                  {\prod_l l^{a_l}}
     \longrightarrow \prod_l (h_l/l)^{a_l}.                  \tag{Ci3}
$$
等式逐个枚举互异站组到其相应重排的概率，每个指定圈有 $l$ 个起始选择，若方向约定相反只需换 $\gamma^{-1}$。

说明固定标号的谱迹极限。按 (Wi5)–(Wi6)，$R^2H_k$ 的任意有界能量归一向量列有强收敛子列，无范数损失，型的下极限至少为自由型。反向在任一有限个连续傅里叶模张成的空间内，逐格限制到互异组。内积及乘 $R^2$ 的型收敛到自由值。因重合及相邻组的比例 $O_k(1/N)$，光滑函数每个自由步和每个交换步的差均为 $O_k(1/R)$，删去或替换这些项误差趋零。由极小极大原理，前任意固定个有序特征值分别趋向自由算符 $-\frac12\sum_{i=1}^k\Delta_i$ 的有序特征值。对下界，若第 $j$ 个极限偏小，则前 $j$ 个正交归一向量的共同强极限张成同维空间，全部线性组合的自由型均低于该门限，矛盾。

各有限能级簇的正交基极限也张成相应自由本征空间。按能级从低到高归纳，正交于之前全部极限，Rayleigh 商又至多为本级，故必须在该本征空间中，维数相同。重排作用在强极限下保持内积，因为互异组上是相同的坐标重排，格子延拓在重合处的二次范数消失。故每个完整能级簇的带重排迹有相应极限。尾部统一可控，因为时长 $t R^2/4$ 的无重排热迹由 (Wi3) 的同一忘序法和 (Ht4) 得到 $C_{t,k}$ 界。自由傅里叶基中对重排取迹，只保留每个圈内频率一致的项，正给 $\prod_l h_l^{a_l}$。得 (Ci3)。


##### 三　把有限矩提升到全分拆

一个同时共轭不变、且属于 $\mathcal V_K$ 的函数，必为 $C_1,\ldots,C_K$ 的多项式，赋 $C_l$ 权 $l$ 时次数至多 $K$。对每个至多 $K$ 条箭头的指定映射指示作共轭平均，即按归一化常数数把箭头图单射嵌入置换的方式。对顶点相同事件容斥，化为若干不要求单射的商图映射数。每个连通分支选一点及一棵树，沿树按置换的正逆幂确定所有像。余边要求该点被若干整数次幂固定。若全是零次，给因子 $N$；否则令 $d$ 为非零次数绝对值的最大公约数，给因子 $\sum_{l\mid d}l C_l$，$d$ 至多该分支边数。由此得断言。反向用 (Ci3) 的圈枚举，每个相应阶乘单项式确在 $\mathcal V_K$。

以 $M_n(q)=\binom{n+q-1}{q-1}$，负指标取零。Ewens 的精确阶乘矩为
$$
        \mathbb E_{Q_q}\prod_l(C_l)_{a_l}
          =\frac{M_{N-k}(q)}{M_N(q)}\prod_l(q/l)^{a_l}.
                                                               \tag{Ci4}
$$
用有序互异站组抽出指定圈后，剩余置换仍按圈数给权，求和即得。比值至多一，固定 $k$ 时趋一。故每个固定次数多项式空间在 $Q_q$ 下的内积矩阵趋于对应的独立 $\mathrm{Pois}(q/l)$ 内积矩阵。后者严格正定，因为多项式在整个非负整数格为零则恒零。另对固定列 $v_l\ge1$，
$$
            \mathbb E_{Q_q}\prod v_l^{C_l}
                 \le \exp\left(q\sum_l(v_l-1)/l\right)         \tag{Ci5}
$$
由二项展开和 (Ci4) 即得，右端有限时两侧之差趋零。

令 $\Pi_K$ 为**均匀律**下投至 $\mathcal V_K$ 的正交投影。在共轭不变空间上，它恰是按上述加权次数截断的正交投影。又 $\mathcal V_K$ 是一批不可约表示的整个矩阵元空间的直和，因为有序标号表示所有矩阵元张成它。故从 (Fn5) 得
$$
 \lim_{K\to\infty}\limsup_R
       \|(1-\Pi_K)L_\beta^\natural\|_{L^2(Q_q)}=0 .              \tag{Ci6}
$$
具体地，(Fn5) 对任意选择的类型子集仍成立，证明全程为逐型求和。被 $\Pi_K$ 删除的类型只能有 $R^2 E> cK$，由 $p_\rho\le C R^2 E$。这一理由没有把换权后的投影当作压缩映射。

固定 $K$，$\Pi_K L_\beta^\natural$ 的系数由 (Ci3) 与 (Ci4) 在 $q=1$ 时的内积矩阵决定。因此系数收敛到独立 $X_l\sim{\rm Pois}(1/l)$ 下 $G_1(X)$ 的同一次数正交投影，因为 $G_1$ 正是把其均值换成 $h_l/l$ 的密度。把这个极限多项式记为 $P_K$。我们还需它在另一套均值 $q/l$ 下也逼近 $G_1$。


为此按形式变量 $w_l$ 展开
$$
             \prod_l e^{-w_l/l}(1+w_l)^{X_l}.
$$
对有限变量的两个这类乘积，独立 $1/l$ 律下乘积期望为 $\exp(\sum_l w_l w'_l/l)$，故不同多重指标的系数多项式正交，每项以对应阶乘单项式除以阶乘为首项。于是 $P_K$ 恰为代 $w_l=h_l-1$ 后保留加权次数至多 $K$ 的项。事实上所有展开项的绝对值和至多 $e^{A_t}\prod h_l^{X_l}$，在任意固定 $q/l$ 独立 Poisson 律下为平方可积，由此既可核对正交投影，也给出在这些律下的二次尾部趋零。对有限 $N$ 取 $X_l=C_l$，$l>N$ 取零。把 $e^{-w_l/l}$ 改为 $e^{w_l/l}$ 后各项为非负阶乘多项式，控制原来的绝对值；其尾部平方的期望由 (Ci4) 至多是独立 $q/l$ 律下对应值，因为阶乘多项式的乘积按共有抽样数展开系数非负。故 $\|P_K-G_1\|_{L^2(Q_q)}$ 也一致趋零。与 (Ci6) 和固定次数系数收敛合并即得 (Ci1) 首式。取期望用 (Ci5)，再归一即得余式；乘积公式只需展开对数。

