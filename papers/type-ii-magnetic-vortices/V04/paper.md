### 第七卷　离散弹性、压缩失稳与低频谱

卷间沿用各章公式编号。外引 [V1] 至 [V3] 见全书末参考文献，以下所称各卷为本书卷次。记号依所在章定义。

#### 三角涡旋晶体的离散弹性与有限应变长波极限

##### 一　两种一致性与主结论

用 (DA4) 的局部矩坐标标记修正场 $U_s[X]$，用每个中心的实际物理位移作未知量。固定
$$
 b=\sqrt3/2,\quad e_1=(1,0),\quad e_2=(1/2,b),\quad e_3=e_2-e_1,
 \quad\mathcal C=\{e_1,e_2,e_3\},\quad
 \Lambda=\mathbb Z e_1+\mathbb Z e_2 .
$$
未变形中心为 $ai$，$i\in\Lambda$，$a$ 为物理格距。令 $D_r u_i=u_{i+r}-u_i$，$\|Du\|_p$ 在 $i\in\Lambda,\ e\in\mathcal C$ 上取 $\ell^p$ 范数，每条无向边只计一次。周期问题取一周期内的和。考虑两种标度，始终取 $a$ 充分大。

* 每个固定 $s>1$，用 [V3, DA1–6]，置 $V(r)=A_s K_0(r)$，$\kappa=A_s K_0(a)$。
* $1< s\le 1+\delta_0$，用 (J1)–(J6)，置 $V(r)=W_s(r)$，$\kappa=W_s''(a)$，$\delta_0>0$ 固定充分小。此时常数和格距下限对 $s$ 一致，不对 $(s-1)a$ 再作限制。

两种写法中的 $V$ 是从精确相互作用中取出的径向部分。采用相应定义的 $G_i$，记
$$
 I_i(X)=\frac12\sum_{j\ne i}V(|x_i-x_j|)+G_i(X),\qquad
 \Phi(F)=I_0(F\Lambda),\qquad \Phi_s(a)=\Phi(aI).
$$
$F$ 是从单位参考格到物理平面的矩阵，$I$ 单独使用时为单位矩阵。$\gamma(s)+\Phi(F)$ 为一个原胞的精确能量。若两种写法同时适用，原胞能量和相对能量均相同。这里的 $\Phi_s(a)$ 沿用 (L1)，导数不改变 $s$。每个以 $F$ 为基的均匀格下文都假定在远隔范围，记 $\mathcal E_F(u)$ 为把 $Fi$ 变为 $Fi+u_i$ 的相对能量。$u$ 有限支时，这是两修正场的能量密度逐点相减后积分的整平面能差，净磁通变化为零，周期位移时取一周期能差。二者都恰为相应的 $I_i$ 之差的和。


**定理。** 任给 $M<\infty$，可取 $a_0(M)$，使在 $a\ge a_0(M)$ 时，对 $\|Du\|_\infty\le M$ 的有限支或周期位移有
$$
 \begin{aligned}
 \kappa^{-1}\mathcal E_{aI}(u)
  &=\sum_{i}\sum_{e\in\mathcal C} g(e\cdot D_eu_i)+O_M(a^{-1})\|Du\|_2^2,\\
 c_M\|Dv\|_2^2
 &\le\kappa^{-1}\mathcal E_{aI}''(u)[v,v]\le C_M\|Dv\|_2^2,
 \qquad g(x)=e^{-x}-1+x .                                            \tag{EA1}
 \end{aligned}
$$
首式误差的一、二次变分分别由 $C_M a^{-1}\|Du\|_2\|Dv\|_2$ 和 $C_M a^{-1}\|Dv\|_2\|Dw\|_2$ 控制。没有对 $\|u\|_\infty$ 施加独立上界。

设 $\theta$ 为无量纲格频率，格点 $i$ 上的相位为 $e^{\mathrm i\theta\cdot i}$。置
$$
 q_e=4\sin^2(\theta\cdot e/2),\quad q=\sum_{e\in\mathcal C}q_e,\qquad
 A_\triangle=\sum_{e\in\mathcal C}q_e\, e\otimes e .
$$
记 $\mathcal L_F$ 为 $\mathcal E_F''(0)$ 对应的算子，$\mathcal L=\mathcal L_{aI}$。在整个频率环面上有
$$
 \begin{aligned}
 \tfrac14 qI\le A_\triangle(\theta)&\le\tfrac34 qI,\\
 \mathcal L(\theta)
 &=\kappa A_\triangle(\theta)+O(\kappa q/a),\\
 \mathcal L(\theta)
 &=V''(a) A_\triangle(\theta)
   +\frac{V'(a)}a\big(qI-A_\triangle(\theta)\big)
                   +O(\kappa e^{-ca} q).                              \tag{EA2}
 \end{aligned}
$$
最后余项各固定阶频率导数有 $C_j\kappa e^{-ca}$ 的绝对界。特别，令 $\mathcal L_F^{[2]}(\theta)$ 为零频率处的二次齐次项，则
$$
 \begin{split}
 v^T\mathcal L_F^{[2]}(\theta)v
    &=D^2\Phi(F)[v\otimes\theta,v\otimes\theta],\\
 \mathcal L^{[2]}(\theta)
    &=\tfrac38\kappa\big(|\theta|^2I+2\theta\otimes\theta\big)
                                +O(\kappa |\theta|^2/a).               \tag{EA3}
 \end{split}
$$
秩一等式也适用于下文的非正三角格。它用原胞能量，未除以面积。下面还给出精确的有限应变 Cauchy–Born 极限与误差界。


##### 二　把所有余项写成相对位移的光滑函数

以下引理还允许 $\|F-aI\|+\|Du\|_\infty\le M_0(1+\log a)$，$M_0$ 固定。对每个 $r\in\Lambda$ 选由 $\pm e_1,\pm e_2$ 构成、步数至多 $C|r|$ 的路径。因此 $x_{i+r}-x_i=Fr+D_r u_i$，其长在 $(a\pm C M_0(1+\log a))|r|$ 之间。用
$$
       Y_i=(x_{i+r}-x_i)_{r\in\Lambda\setminus\{0\}}
$$
作为以 $i$ 为根的自变量。对每个固定整数 $k_0\ge 2$，有相同局部展开
$$
 \begin{aligned}
 I_i(X)&=\tfrac12\sum_{|e|=1}V(|Y_{i,e}|)+\sum_{l\ge1}R_l(Y_i),\\
 R_l&=R_l((Y_{i,r})_{0<|r|\le l}),\\
 \sum_{k=0}^{k_0}|\partial^k R_l|_1&\le C\kappa e^{-ca}e^{-cal}.
                                                                         \tag{EA4}
 \end{aligned}
$$
$|\cdot|_1$ 表示将全部坐标导数分量的绝对值相加，$c$ 可依赖 $k_0$。每个 $R_l$ 仍与格点对称群及空间正交变换相容。估计也允许有限局部坐标逐个再变动至多一，取更大的 $a_0$ 即可。

**二阶界。** 对 $G_i$，保留所有 $|r|\le l$ 的标签作有限组，以相邻两次保留值之差入 $R_l$。在 $l=0$ 时为单点，值零。两次保留在物理半径 $(l-1)a/2$ 内相同。故由 (DA9) 及其导数界，或由 (J3)，在至多二阶导数下有
$$
           C d_s \exp(-(1+\eta)a-\eta a l)
$$
的界，取 $\eta>0$ 足够小。这里 $d_s$ 在固定参数情形为一，在联合情形为 $s-1$。$l=1$ 直接用无重合要求的界，两种情形的真实分离下界都只损失 $O(1+\log a)$。这与 (DG2) 和 (J25) 不同之处在于已经固定全局标签，故可以按标签硬截断而无需在移动的物理半径处切换标号。两体非最近邻项将 $l-1<|r|\le l$ 的项放入 $R_l$，用 $|r|\ge\sqrt3$、(J26) 及 $1-e^{-(\sqrt s-1)y}\le (s-1)y$，或固定参 $K_0$ 尾，即有同一界，且对任何固定阶均成立。所有固定次幂因子由稍小的 $\eta$ 吸收。

**高阶所需的粗界。** 说明对上述有限保留组 $G_i/d_s$ 的任意预给阶位移导数可先取关于 $l,a$ 的多项式界。这里只在一个固定半径的小坐标盒内取导数，求导方向可先取单个坐标单位向量。

1. 用 (DA4) 的随动盘拉回。在固定高阶一致局部 Sobolev 空间内，方程的任意指定有限阶位置导数有界。确各过渡环上角相位固定，单核的空间导数在核盘有界，真空区的尾可绝对求和，拉回系数的导数由固定截断控制。拉回的弱式及其内估计与 (DA5) 一致。对方程逐次微分，最高阶未知量总是作用以同一可逆线性化，其余项都是已经控制的导数的有限积。提高起始空间阶数后可回到固定位置取导数。联合窗口上再取一次 $s$ 导数同样成立，只使用一次单核参数微分和任意所需固定阶空间导数，见 (J7)–(J10)。
2. 在所有核的固定大盘外，这些场的真空偏差及其上述导数在局部标架有 $C\exp(-c\,{\rm dist}(x,X))$ 的界。对未微分解是 (DA5) 后的局部比较或联合版本。对位移导数，将固定点位的线性化方程在离核距离一半的盘内截断。内部的源由低阶导数和未修正场的导数构成，按归纳有指数小界。截断环上只需刚得的一致局部界。以盘心为基点用 DA3 的指数权逆，面积幂损失吸收在较小的指数里。$s$ 微分的真空常值也为零，同理归纳。
3. 按 (DA8) 或 (J19) 所用的密度分解，权 $\omega_i$ 的固定阶位置微分至多 $C_k\omega_i$，由分母求导及各 $\varphi_j$ 的同一界得到。密度和各导数在核盘有粗界，在外域有上面的距离衰减。固定阶的有限组求和至多损失点数的固定次幂，未求导因子之积用各尾的可和性控制。按最近中心积分，面积代价至多再乘点数。故粗界成立。联合窗口的因子 $d_s$ 取自 $\widetilde G_{i,s}-\widetilde G_{i,1}$ 的参数积分，不能假定未减值的临界密度逐点为零。


现沿有限个坐标的线性组合，考察 $R_l/d_s$ 限制在一条直线所得函数。其绝对值至多 $C e^{-A}$，其中 $A=(1+\eta)a+\eta al$，$m$ 阶导数有多项式界。用步长 $h=e^{-A/m}$，在 $0,h,\ldots,(m-1)h$ 处写 $m-1$ 阶 Taylor 多项式并反解系数，$j< m$ 阶导数至多为
$$
          C_m(1+a+l)^{C_m} e^{-(1-j/m)A}.
$$
取 $m$ 充分大使 $(1-k_0/m)(1+\eta)>1$，极化并求各坐标分量和再乘的也只有多项式。最后 $\kappa\ge c d_s e^{-a}/\sqrt a$，证得 (EA4)。此法避免要求所有高阶导数都有同一衰减率。

##### 三　能量变分与全场 Hessian 的接口

对每个局部项减去 $u=0$ 处的值及一次项。一次项中每个固定 $r$ 的系数与 $i$ 无关，$\sum_i D_r u_i=0$，故求和后不改相对能。周期情形按所有格点的周期延拓评价局部项。无穷和可换序，因为沿上述路径
$$
      \|D_r u\|_p\le C|r|\|Du\|_p,\qquad 1\le p\le\infty.              \tag{EA5}
$$
有限支时一次项用 $p=1$，二阶及以上用两个 $\ell^2$ 因子、其余 $\ell^\infty$ 因子。具体地，逐坐标取 (EA4) 的上界再求和，即使不同位置处系数不相同，也只多出 $(1+l)^{2k}$ 量级的计数，对第 $k$ 阶估计仍可求和。二次余项形式亦可定义在 $\|Du\|_2<\infty$ 的位移上，不需分别求和可能发散的一次项。直接用 $\ell^2$ 上的格边场 $Du$，其无旋关系在频率侧使它几乎处处等于同一二维向量乘各差分符号，故下述 Fourier 强制界也适用。

每个均匀格 $F\Lambda$ 都给出真驻点。乘子在绕每个格点半转时须变成自身相反数，故全为零。有限支位移 $v$ 在此处给出场的导数 $Jv$，可取同一线丛上水平代表。把移动标架在核盘内与旧盘作光滑族同构，外部只用共同的未移动标架。可用固定盘重叠环上的小相位差作实提升并平滑延拓到盘内，等价于 (DA5) 后拉回再回到固定空间点。远离移动核的所有盘上，场及所需导数的变化由 DA3 或 (J10) 的局部比较指数衰减。故在固定丛上可先微分两次并将各项积分，导数有有限协变一阶范数。水平投影解 $(-\Delta+|P|^2)\chi=G_U\dot U$，$G_U(\xi,\alpha)=\Im(\overline P\xi)-{\rm div}\,\alpha$。由 DA3 的单核盘分割与真空正性，这一投影有界。用驻点处规范方向与 Hessian 任意配对为零，得到
$$
 \begin{gathered}
 \langle E_s''(U)Jv,Jw\rangle=\mathcal E_F''(0)[v,w],\\
 E_s''(U)Jv=-C'(U)^*\dot\lambda_v,\qquad
 C'_i(U)Jv=-\mathcal M_i v_i,\qquad
 \mathcal M_i=\left.\partial_y C_y(U)\right|_{y=Fi}.                  \tag{EA6}
 \end{gathered}
$$
后两式由物理场方程和矩方程微分，因原乘子全零，不留测试核移动项。$\mathcal M_i$ 以单核的可逆矩阵为极限。尤其中心变化与水平零矩方向的 Hessian 交叉项恰为零。相同论证对任一磁周期超胞成立。这里的导数是矩中心导数，不须把任意形变后的真实零点直接当矩坐标。

##### 四　精确符号与离散强制性

在 $Y_r=Fr$ 处写局部密度对相对向量的 Hessian 块为 $H_{rt}$，包括最近邻。其相对于参考格的任意固定阶距离矩绝对可和。对每个 $r$ 令 $z_r=\exp(\mathrm i\theta\cdot r)-1$。将两次差分 Fourier 展开得到
$$
       \mathcal L_F(\theta)=\sum_{r,t\ne0}\overline{z_r}\,z_t H_{rt}.
                                                                        \tag{EA7}
$$
一般固定远隔格的距离矩可直接得到。设 $m_F$ 是 $F$ 的最小奇异值，它严格为正，否则格像有整数核或有任意近的不同点。取 $F$ 的小邻域，保持远隔条件及至少 $m_F/2$ 的最小奇异值。截断到第 $l$ 层与再多保留一层在物理半径 $m_F(l-1)/2$ 内相同。(DA9) 或 (J3) 的局部性使相邻截断之差及至二阶局部导数受 $C_F(1+l)^C e^{-c m_F l}$ 控制，两体尾亦然。指标求和与仿射微分仅多付多项式因子，故逐项二次微分和所有固定阶距离矩收敛。这里不要求对任意格基统一常数。

位置半转给 $H_{-r,-t}=H_{rt}$，故这是实对称偶函数。由 $|z_r|\le C|r|\sqrt q$ 和 (EA4)，余项符号有 (EA2) 所称界。展开 $z_r$ 到一次即得 (EA3) 的秩一等式，因为对 $F$ 沿 $v\otimes\theta$ 微分时相对向量速度恰是 $v(\theta\cdot r)$。最近邻两体势每边的长度 Hessian 为
$$
         V''(a)e\otimes e +\frac{V'(a)}a(I-e\otimes e).
$$
同一无向边两个端点的半权合成一，得 (EA2) 最后一式。$V''(a)/\kappa=1+O(1/a)$，$V'(a)/\kappa=-1+O(1/a)$，用 (J26) 或 $K_0$ 渐近。直接展开三方向四次矩有
$$
 \sum_{e\in\mathcal C}(\theta\cdot e)^2 e\otimes e
            =\tfrac38(|\theta|^2 I+2\theta\otimes\theta).
$$


为证明频率环上的一致正性，记 $q_j=q_{e_j}$。它们是复平面三点 $1,\exp(\mathrm i\theta\cdot e_1),\exp(\mathrm i\theta\cdot e_2)$ 之间的距离平方。因此
$\sum q_j^2\le2\sum_{j< l}q_jq_l$，
由三角形面积平方非负即得。$A_\triangle$ 的迹为 $q$，两个特征值之差的平方为 $\sum q_j^2-\sum_{j< l}q_jq_l\le q^2/4$。这给 (EA2) 的首式。两个常数均精确，取一个 $q_j=0$ 而另外两个相等非零即可。故
$$
 \tfrac14\|Du\|_2^2\le \sum_i\sum_{e\in\mathcal C}|e\cdot D_eu_i|^2
                                    \le \tfrac34\|Du\|_2^2.            \tag{EA8}
$$
同一证明适用于任意有限指数子格上的周期问题。

在 $|w|\le M$，令 $R=|ae+w|$。则 $R=a+e\cdot w+O_M(1/a)$，方向为 $e+O_M(1/a)$。由 (J26) 及
$$
 \frac{1-e^{-(\sqrt s-1)R}}{1-e^{-(\sqrt s-1)a}}
                    =1+O_M(1/a)
$$
（用对数导数至多 $1/r$）或固定参 Bessel 渐近，$V''(R)/\kappa=e^{-e\cdot w}+O_M(1/a)$，$V'(R)/(R\kappa)=O_M(1/a)$。故归一化的每边 Hessian 与 $g(e\cdot w)$ 的 Hessian 相差 $O_M(1/a)$。结合 (EA4)–(EA5)，沿 $u$ 积分两次即得 (EA1) 的近似及导数界。因 $g''(x)=e^{-x}\ge e^{-M}$，用 (EA8) 得强制性。特别在给定边差管内，零位移模常数是唯一平衡的周期位移。对有限支位移若其第一变分对所有有限支测试均为零，同样只能是零位移。

##### 五　仿射响应和物理压强

记 $\operatorname{sym}G=(G+G^T)/2$。左侧空间旋转不改变 $\Phi$，右侧参考格的六重对称保持 $\Phi$，故 $D\Phi(aI)[G]=\Phi_s'(a)\operatorname{tr}G/2$。置
$$
 \begin{split}
 \Psi_a(G)&=\frac{\Phi(aI+G)-\Phi_s(a)-\tfrac12\Phi_s'(a)\operatorname{tr}G}{\kappa},\\
 p&=-\frac{\Phi_s'(a)}{2ba},\qquad
 \Psi_a^p(G)=\Psi_a(G)+\frac{bp}{\kappa}\det G .                      \tag{EA9}
 \end{split}
$$
$p$ 是物理压强。由于 $\det(aI+G)=a^2+a\operatorname{tr}G+\det G$，$\kappa\Psi_a^p$ 正好是 $\Phi$ 加 $p$ 倍物理原胞面积后的增量。故它的 Hessian 在零处与所有反对称方向交叉为零。秩一检验不受面积二次项影响。

精确地说，有 $C_L,C_T$ 使
$$
 \begin{aligned}
 \mathcal L^{[2]}(\theta)&=C_T|\theta|^2 I+(C_L-C_T)\theta\otimes\theta,\\
 \kappa D^2\Psi_a^p(0)[G,G]
 &= (C_L-2C_T)(\operatorname{tr}G)^2+2 C_T|\operatorname{sym}G|^2,\\
 C_L-C_T&=\tfrac14(\Phi_s''(a)-\Phi_s'(a)/a).                         \tag{EA10}
 \end{aligned}
$$
确在对称矩阵上，六十度旋转的共轭作用保持迹，在无迹平面上转过一百二十度，故不变二次型在无迹平面为标量，迹分量与无迹分量之间也无交叉项。代入 $G=v\otimes\theta$ 用 (EA3) 定出系数，再代入 $G=I$ 即得末式。还有
$$
 \begin{aligned}
 C_L&=\tfrac98 V''(a)+\tfrac38 V'(a)/a+O(\kappa e^{-ca}),\\
 C_T&=\tfrac38 V''(a)+\tfrac98 V'(a)/a+O(\kappa e^{-ca}),
 \end{aligned}
$$
由 (EA2) 的二阶频率导数得到。由此 $C_L/C_T\to3$ 在联合窗口亦一致。


对 $|G|\le M$，由 (EA4) 及逐边估计得
$$
 \begin{split}
 \Psi_\infty(G)&=\sum_{e\in\mathcal C}g(e\cdot G e),\\
 \|\Psi_a-\Psi_\infty\|_{C^2}+
               \|\Psi_a^p-\Psi_\infty\|_{C^2}&=O_M(1/a).               \tag{EA11}
 \end{split}
$$
此处 $bp/\kappa=O(1/a)$ 由最近邻展开即得。$\Psi_\infty$ 在有界对称矩阵集上一致强凸，因三条直线上的二次取值决定一个对称矩阵。把 $aI+G$ 极分解成正旋转乘 $aI+S$，$S$ 对称且 $|S|=\operatorname{dist}(aI+G,aSO(2))\le M$，范数为 Frobenius 范数。用 $\Psi_a^p(G)=\Psi_a^p(S)$，在零点值和导数均为零，故
$$
           \Psi_a^p(G)\asymp_M \operatorname{dist}(aI+G,aSO(2))^2 .
$$
这个点态估计针对加压后的密度。对周期位移梯度，面积的二次项积分为零，由光滑时分部再以一阶范数逼近即可。

##### 六　长波限下真实原胞能量的变分收敛

取固定的参考环面 $\Omega=\mathbb R^2/\Lambda$，面积 $b$。令 $h=1/N$，$N$ 为正整数。取节点值 $f_i$ 于 $hi$，作三角网连续分片仿射插值，仍记 $f_h$。归一化为均值零。用
$$
     u_i=f_i/h,\qquad
     \mathfrak E_{h,a}(f_h)=\frac{h^2}{\kappa}\mathcal E_{aI}(u),
     \qquad \partial^h_r f_i=(f_{i+r}-f_i)/h .                        \tag{EA12}
$$
这里 $\mathcal E$ 取 $N\Lambda$ 周期总量。位移与波长同时放大，所保留的有限量是每跨一个原胞增加的物理位移。相对于原格距的应变为 $a^{-1}\nabla f_h$，特别不声称在 $a\to\infty$ 时允许固定正比例的相对压缩。

**定理。** 约束 $\max_{i,e\in\mathcal C}|\partial^h_e f_i|\le M$，在约束外取正无穷。恰等价于插值后 $\max_{e\in\mathcal C}|\nabla f_h\,e|\le M$ 几乎处处。若 $s,a$ 固定满足上述下限，$h\to0$ 时的 $\Gamma$ 极限在均值零的 $L^2(\Omega)$ 上为
$$
 \mathfrak E_a(f)=\frac1b\int_\Omega\Psi_a(\nabla f),
 \qquad \max_{e\in\mathcal C}|\nabla f\,e|\le M,                      \tag{EA13}
$$
域限于有界梯度的周期函数，其余取正无穷。若同时 $a\to\infty$，在任一所述窗口只须将 $\Psi_a$ 换成 $\Psi_\infty$。所有这些极限皆等强制，即有界能量列在 $L^2$ 中相对紧。若收敛列达到有限的极限能量，则梯度在 $L^2$ 中强收敛。

**光滑采样。** 对任一满足约束的光滑 $f$，令 $S_h f$ 是采样插值再减均值，仍满足边差限制。对任意分片仿射周期测试 $w_h$ 有
$$
 \begin{aligned}
 |\mathfrak E_{h,a}(S_h f)-\mathfrak E_a(f)|&\le C_f h,\\
 \left|\mathfrak E_{h,a}'(S_h f)[w_h]
       -\frac1b\int_\Omega D\Psi_a(\nabla f):\nabla w_h\right|
                                      &\le C_f h\|\nabla w_h\|_2.     \tag{EA14}
 \end{aligned}
$$
第一变分取约束截断前的值。$C_f$ 可依赖 $M,\|f\|_{C^2}$，对材料和格距的依赖按两种窗口理解。


证明时将局部密度逐项减去常数和一次项并除以 $\kappa$，以 $\mathcal V$ 表示所得函数，相对自变量为 $(D_r u_i)_r$。故 $\Psi_a(G)=\mathcal V((Gr)_r)$。每个 $l$ 层的坐标导数在 $\max |G e|\le M$ 上有 (EA4) 的归一化距离矩界，最近邻在 $M$ 固定时导数一致有界。有限标签向量盒 $|D_r u_i|\le C M |r|$ 内只需对实际采样向量和仿射向量之间的线段作估计，这两端均来自全格有界边差的位移，其凸组合仍满足边差限制。因
$$
      |\partial^h_r f_i-\nabla f(hi)r|\le C_f h |r|^2 ,
$$
以仿射向量替代局部输入，每点密度和任意固定距离矩加权的一阶系数和的误差均为 $O_f(h)$。密度的 Riemann 和给第一式。对测试函数，
$$
        h^2\sum_i\sum_{e\in\mathcal C} |\partial^h_e w_i|^2
                   =\frac{3}{2b}\int_\Omega|\nabla w_h|^2,            \tag{EA15}
$$
其中对 $i$ 求周期和，对 $e$ 遍历三方向。确逐三角形的三个边差平方之和为梯度平方的 $3/2$ 倍，每边计两次。由 (EA5) 及 (EA15)，代入 $\partial_r^h w_i$ 后上述系数误差仍在第二式容许范围内。

令 $\sigma_r(x)=\partial_r\mathcal V((\nabla f(x)t)_t)$，下标 $r$ 表示对第 $r$ 个向量坐标求导。这些向量及其一阶空间导数的任意固定距离矩绝对和有界。将 $\partial^h_r w_i$ 按 (EA5) 的路径拆成最近邻差，对每步平移求和指标并把系数移回原点，代价至多 $C h |r|^2\|\nabla\sigma_r\|_\infty\|\nabla w_h\|_2$。对于每个最近邻方向，用相邻两三角形上的 $\nabla w_h\,e=\partial_e^h w_i$ 和面积 $bh^2/2$，把每个边和换成积分，还只损失同阶误差。步向量之和为 $r$，故所得积分恰为
$b^{-1}\sum_r\int\sigma_r\cdot(\nabla w_h\,r)$。这给 (EA14)。

**下限与恢复。** 由 (EA1)、(EA15) 和均值归一化得等强制性。若 $f_h\to f$ 于 $L^2$ 且能量有界，取子列有一阶弱收敛，极限仍满足闭凸的逐方向限制。令 $f^*$ 为任意满足约束的光滑函数。对 $S_h f^*$ 作 (EA1) 的强凸下界及 (EA14) 的替代，得到
$$
 \mathfrak E_{h,a}(f_h)\ge
 \mathfrak E_a(f^*)+\frac1b\int_\Omega
 D\Psi_a(\nabla f^*):\nabla(f_h-S_h f^*)
        +c_M'\|\nabla(f_h-S_h f^*)\|_2^2-O_{f^*}(h).
$$
联合极限用 (EA11) 可在前两项中用 $\infty$ 代替 $a$，误差 $O_M(1/a)$。先取 $h\to0$，再用周期非负磨光使 $f^*\to f$ 于一阶范数，并始终保持约束。故下极限至少为目标能量加 $c_M'\liminf\|\nabla(f_h-f)\|_2^2$。此证明在每条子列上成立，给出达到极限值时的强收敛。用同一磨光再按 (EA14) 对角采样得到恢复列。

特别，对于光滑有限应变场，直接联合近似的能量与对偶一阶残差均有 $O_f(h+1/a)$ 界。若光滑 $f$ 驻定于 (EA13) 减去给定的有界线性荷载（两处驻定均要求对全部测试一阶变分为零，单凭活跃约束下的变分不等式不够），且相应离散问题对同一荷载在约束集上取极小，则离散极小解与 $S_h f$ 的梯度二范数误差为 $O_f(h)$。对 $\mathfrak E_\infty$ 驻定的 $f$，误差为 $O_f(h+1/a)$。确在离散极小者与 $S_h f$ 之间用 (EA1) 的一阶强单调性，极小者的一阶变分向 $S_h f$ 非负，而采样的一阶残差由 (EA14) 控制，消去一阶距离因子即可。周期问题按磁通守恒，以上诸式仍适用于同一外场下的相对 Gibbs 能。


##### 七　自对偶流形上的势能

还有一个由上述证明直接给出的端点结论。在 $s=1$，只考察由 (J12) 确定的自对偶场族 $U_1[X]$ 上
$$
       \mathcal P(U)=\int\tfrac18(1-|P|^2)^2
$$
的周期能量或有限改动的相对能量。按 (J29)，将单核常数换成 $\gamma'(1)$，在本章用
$$
       V=\widehat W_1,\qquad \kappa=\widehat W_1''(a),\qquad
       G_i=\left.\partial_s\widetilde G_{i,s}\right|_{s=1}
                                                                        \tag{EA16}
$$
定义 $I_i,\Phi,\mathcal E_F$。则 (EA1)–(EA5)、(EA7)–(EA15) 均成立，压强也相应仅指这一势能的面积响应。

确 (J29) 给出精确能量恒等式，(J3) 的参数导数版本和 (J27) 给 (EA4) 的低阶输入，上述粗高阶导数界只用一次参数微分，故也适用于 (EA16)。所有关于径向导数的估计按 (J26) 除以 $s-1$ 后逐点取极限即得，一致误差不变。其余证明逐项适用。若取任意固定大格距，联合窗口的 $\mathcal E_F/(s-1)$ 对有限改动或周期位移及其任意预给固定阶导数收敛到此处的 $\mathcal E_F$ 与相应导数。对有限保留组这是随动盘的隐函数定理及参数积分，对可数项再用 (EA4)–(EA5) 的一致可和界。指定高阶时，格距门槛可依赖该阶。

本节讨论的是材料参数的一阶选择势。$E_1$ 本身沿这些自对偶场的保通量变化恒定。(EA6) 的原场 Hessian 与中心 Hessian 关系不应把 $E_1$ 与 $\mathcal P$ 混用。

#### 等面积压缩下的首次失稳与非线性阈值

##### 一　晶格和结论

用 (EA1)–(EA7) 的物理格距 $a$、两种材料参数范围、实际局部矩和精确能量。取单位坐标向量 $\mathbf x=(1,0)$、$\mathbf y=(0,1)$。令
$$
 X=a-t,\qquad Y=a^2/X,\qquad F_t=\operatorname{diag}(X,Y),
 \qquad 0\le t\le\log a .                                           \tag{EY1}
$$
这是一条原胞面积及通量都不变的均匀变形路径。每个 $U_s[F_t\Lambda]$ 都是无约束驻点，见 (EA6)。下面比较的是**在给定的压缩背景上**作有限支位移或任意超胞周期位移。符号 $\theta$ 始终对参考格 $\Lambda$ 取，不随压缩改变坐标。

令
$$
  T=\frac23\log(3a/8),\qquad
  \omega=\begin{cases}
   0 &\text{固定参磁尾写法},\\
   z/(e^z-1),\quad z=(\sqrt s-1)a &\text{联合写法}.
  \end{cases}
$$
**定理。** 对充分大 $a$，有唯一的线性稳定临界值 $t_c$，满足
$$
 \begin{split}
 t_c=T+\frac{2}{3a}
   \left[-\frac98 T^2+
       \left(-\frac34+\frac32\omega\right)T+\frac16-\omega\right]
               +O((1+T)^3/a^2).                                    \tag{EY2}
 \end{split}
$$
其含义如下。

1. 当 $t< t_c$ 时，中心 Hessian 对边差平方强制。当 $t=t_c$ 时，每一非零频率处仍严格正定，在零频率附近的小特征值与
$$
               V''(r)\big(\theta_x^4+\theta_y^2\big),
               \qquad r=(X^2/4+3Y^2/4)^{1/2}
$$
可比。临界软方向为沿压缩轴的长波、垂直于压缩轴的位移。当 $t_c< t\le\log a$ 时，有负的有限支二阶变分。
2. 定义
$$
 \mathfrak r(t)=\sup\left\{\rho\in[0,1]:
    \mathcal E_{F_t}(u)\ge0\ \text{对所有有限支且 }\|Du\|_\infty\le\rho
                                      \text{ 的 }u\right\}.
$$
存在固定 $c_0>0$，在 $0< t_c-t< c_0$ 有
$$
                      \mathfrak r(t)\asymp\sqrt{t_c-t}.              \tag{EY3}
$$
在 $t=t_c$ 已有 $\mathfrak r=0$。这一断言限制边差，并不要求位移振幅或扰动区域直径有共同上界。
3. 沿保面积的简单剪切 $F_t+\tau\mathbf y\otimes\mathbf x$，原胞能量在 $t_c$ 处有超临界分岔。两个出现的均匀格在这一条剪切线上为局部极小，却均有负的斜向长波二阶变分。因此单独在一维剪切曲线上检验稳定性会给出错误结论。
4. 上述有限支负方向均给出原场的紧支负方向。二次型对中心非负时，全场也无紧支负二阶方向。这些结论不要求这些受压晶格在所有同密度场中全局极小。
5. 在临界点，矩位移的振幅有一致的正稳定半径，同时有一致的有限上界。决定这一现象的各向异性长波变分极限见 (EY21)，其中横向二阶梯度的代价和负四次应变项同时出现。
6. 在水平周期 $N$、竖向周期 $2bN^2$ 的参考格上，线性阈值向后偏移 $(\pi^2/6+o(1))N^{-2}$。在边差至多 $M/N$ 的限制下，$M$ 固定充分小，离散非线性极小值从零变负的临界点与精确有限周期线性阈值重合。第一谐波的位移边差及极小值的渐近式见 (EY27)。


##### 二　判别整个频率环面

令 $r_1=X,\ r_2=r$，$A_j=V''(r_j)$，$B_j=-V'(r_j)/r_j$，此处 $A_j$ 为两类边的刚度，与 (J1) 的磁系数不同。置
$$
 c=\frac{X}{2r},\qquad d=\frac{bY}{r},\qquad
 P=c^2 A_2-d^2 B_2,\quad Q=d^2 A_2-c^2 B_2,\quad M_{12}=cd(A_2+B_2).
$$
三条正向边的方向依次是 $(1,0),(c,d),(-c,d)$。记
$$
 x=\theta_x,\quad y=b\theta_y,\quad
 p=4\sin^2(x/2),\quad p_\pm=4\sin^2((y\pm x/2)/2),\quad
 Z=p_++p_--p/2 .
$$
取 $|x|\le\pi,\ |y|\le\pi$ 的代表，跨越 $x$ 的边界时 $y$ 可能需同时平移 $\pi$。有
$$
 \begin{split}
 Z&=2|e^{\mathrm i y}-\cos(x/2)|^2\asymp x^4+y^2,\\
 p_+-p_-&=4\sin(x/2)\sin y,\qquad
                 |p_+-p_-|\le C\sqrt{pZ}.
 \end{split}                                                        \tag{EY4}
$$
首式在 $|x|\le\pi/2$ 用 $1-\cos(x/2)\asymp x^2$ 和 $1-\cos y\asymp y^2$。其余范围 $Z$ 有正下界。

按 (EA4)、(EA7)，有精确等式
$$
 \mathcal L_{F_t}=
 \begin{pmatrix}
   A_1 p+P(p_++p_-) & M_{12}(p_+-p_-)\\
   M_{12}(p_+-p_-) & -B_1p+Q(p_++p_-)
 \end{pmatrix}+R_t(x,y).                                           \tag{EY5}
$$
余矩阵及其至四阶频率导数、再加一次 $t$ 导数均为 $O(A_2 e^{-\sigma a})$，$\sigma>0$。确在整个 (EY1) 上 $\kappa/A_2$ 至多增长如 $a$ 的固定次幂。对 $t$ 求导只在 (EA4) 多用一次位置导数并增加参考距离的一次幂。下文用 $S^{\prime\prime}$ 或六阶频率导数时同理预取更高固定阶数。两坐标反射是参考格的对称，作用到物理场时配合共轭及联络变号，不改能量。因此对角分量在每个坐标分别为偶函数，非对角分量分别为奇函数。令 $D=\partial_x^2 R_{t,22}(0,0)/2$，则
$$
 \begin{aligned}
 |R_{t,11}|&\le C A_2 e^{-\sigma a}(p+Z),\\
 |R_{t,12}|&\le C A_2 e^{-\sigma a}\sqrt{p Z},\\
 |R_{t,22}-Dp|&\le C A_2 e^{-\sigma a} Z.                             \tag{EY6}
 \end{aligned}
$$
这是用零频率值为零、在 $x$ 轴作四阶估计、离轴作二阶估计和 (EY4) 直接得到。最后一个界保留了决定临界点的二阶系数 $D$。

定义无量纲的精确剪切系数
$$
 S(t)=\frac{Q/2-B_1+D}{A_2}
     =\frac1{A_2}\partial_\tau^2
                 \Phi(F_t+\tau\mathbf y\otimes\mathbf x)\big|_{\tau=0}.
                                                                        \tag{EY7}
$$
末式为 (EA3)。下文证明，在整条路径上稳定性的符号完全由 $S$ 决定。对任意预先固定的有界 $t$ 区间，(EA1) 的边刚度证明适用于均匀预应变 $(F_t-aI)i$，因只用边差有界及 (EA8)。故在这些区间强制且 $S>0$。


另一方面，
$$
 \frac{A_1}{A_2}=e^{3t/2}\big(1+O((1+t)^2/a)\big),\quad
 \frac P{A_2}\to\frac14,\qquad
 \frac Q{A_2}\to\frac34,\qquad |M_{12}|/A_2\le C,
$$
一致于 (EY1)，由 $r-X=3t/2+O(t^2/a)$ 和 (J26) 或 Bessel 渐近得出。当 $t$ 超过固定大常数时，(EY5) 第一对角元与 $A_1p+A_2 Z$ 可比。非对角元平方除以它至多为 $C(A_2/A_1)A_2 Z$，可吸收到 $QZ$ 中。这个估计即使把第一对角元先留出一半也成立。因此 $S\ge0$ 时得到双边型界
$$
  \mathcal L_{F_t}(\theta)\asymp
        \operatorname{diag}\big(A_1 p+A_2 Z,\ A_2(S p+ Z)\big).       \tag{EY8}
$$
当 $S<0$，在 $y=0$，充分小的非零 $x$ 处第二对角元严格负。可用有限支测试实现这一负号。确取相应平面波乘以半径 $L$ 盘指示函数，二次型除以格点数后趋于所选符号值。每个固定位移的越界比例趋零，(EA4) 的距离矩界给支配收敛。复化波的实部或虚部至少有一个给负值。

在 $S=0$，(EY8) 的第二分量仅在零点为零。于轴上第二对角元精确为
$$
       \big(Q/32+O(A_2 e^{-\sigma a})\big)x^4+O(A_2 x^6),
$$
因为 $2(1-\cos(x/2))^2=x^4/32+O(x^6)$，且余项有任意固定阶频率导数。非对角元在轴上恒为零。这个四阶系数来自有限格距的离散结构。

##### 三　临界参数

整个区间上
$$
 S=\frac38+O((1+t)/a)
                  -\frac{e^{3t/2}}a(1+O((1+t)^2/a)).
$$
因此所有根均为 $T+o(1)$，且存在根。在该邻域
$$
             S'=-\frac{9}{16}+o(1).
$$
确 $r'=1/2+O(t/a)$，$V'''/V''=-1+O(1/a)$，$V''/V'=-1+O(1/a)$，故 $\partial_t\log(B_1/A_2)=3/2+O((1+t)/a)$。$Q/A_2$ 的导数为 $O(1/a)$，(EY6) 的指数误差及 $D/A_2$ 均可对 $t$ 微分而保持指数小。于是根唯一。相同计算在 $|t-t_c|\le c_0$ 给出 $|S|\asymp |t-t_c|$，并有 $S''=O(1)$。

为核对 (EY2)，在下列三式中误差均为 $O((1+t)^3/a^2)$ 或更小，
$$
 \begin{aligned}
 r-X&=\tfrac32t+\frac{9t^2}{8a}+O(t^3/a^2),\\
 \log\frac{Q}{2A_2}
   &=\log(3/8)+\frac{t-1/3}{a}+O((1+t)^2/a^2),\\
 \log\frac{B_1}{A_2}
   &=r-X-\log a+
    \frac{(7/4-3\omega/2)t-1/2+\omega}{a}+O((1+t)^2/a^2).
 \end{aligned}
$$
第二式用 $d^2=(3/4)(1+t/a)+O(t^2/a^2)$。第三式取 (L7) 的 $j=1,2$，指数外的平方根因子与 $1/X$ 贡献 $(7/4)t/a-\log a$。双质量差的对数比由 (L5) 贡献 $-3\omega t/(2a)$。修正系数中 $\xi$ 相消，余下 $(-1/2+\omega)/a$，把 $\Theta((\sqrt s-1)r)$ 或 $\Theta((\sqrt s-1)X)$ 中的长度统一换为 $a$ 所付代价由 $\sup |z\Theta'(z)|<\infty$ 控制。固定参数只用 $K_0$ 保留项即令 $\omega=0$。令后两对数相等到指数误差，先得 $t_c=T+O((1+T)^2/a)$，再回代一次即 (EY2)。


##### 四　有限支位移的局部变量与精确到四次的误差

下面同时求出固定有界边差和趋零边差下的非线性阈值。置
$$
 w_i=D_{e_1}u_{i,y},\quad \alpha_i=D_{e_1}u_{i,x},\qquad
 (\beta_i,v_i)=u_{i+e_2}-(u_i+u_{i+e_1})/2 .
$$
这里 $u_{i,x},u_{i,y}$ 是物理正交坐标分量。把三条边分配给以 $i,i+e_1,i+e_2$ 为顶点的上向三角形，恰好各计一次。两条向上斜边的位移增量为
$(\beta_i\pm\alpha_i/2,v_i\pm w_i/2)$。
由 (EY4)，$\sum_i(\beta_i^2+v_i^2)$ 的 Fourier 权重为 $Z/2$。特别有重要的整体估计
$$
                 \left|\sum_i\beta_i w_i\right|
                        \le \|\alpha\|_2\|v\|_2.                      \tag{EY9}
$$
确两侧用的是同一对差分符号的模之积，把两个乘子的绝对值对换后用 Cauchy 不等式即可。不能把四个局部变量当作彼此独立的应变。

取 $|t-T|\le C_0$，$C_0$ 固定任意大，故 $A_1/A_2\asymp a$。下文令 $c_*=\tfrac12,\ d_*=\sqrt3/2$，仅表示极限方向余弦。定义
$$
 \begin{aligned}
  f(\beta,v,w)&=2\big(e^{-d_*v}
                  \cosh(c_*\beta+d_*w/2)-1+d_*v\big),\\
  \lambda_a&=3/8-S(t).
 \end{aligned}                                                       \tag{EY10}
$$
$\lambda_a$ 保留精确二次临界值，若 $t=t_c-\Delta$ 且 $\Delta$ 有界，则
$\lambda_a=(3/8)e^{-3\Delta/2}+o(1)$。
对任意固定 $\rho>0$，$\|Du\|_\infty\le\rho$ 时，有
$$
 \begin{split}
 \frac{\mathcal E_{F_t}(u)}{A_2}
   &=\sum_i\left\{H_a(\alpha_i)+f(\beta_i,v_i,w_i)
                                  -\frac{\lambda_a}{2}w_i^2\right\}
       +\mathcal R,\\
 H_a(z)&=\frac{V(X+z)-V(X)-V'(X)z}{A_2}\asymp_{\rho,C_0} a z^2,\\
 |\mathcal R|&\le o(1)\sum_i(a\alpha_i^2+\beta_i^2+v_i^2+w_i^2).
 \end{split}                                                        \tag{EY11}
$$
$o(1)$ 随 $a\to\infty$，按规定的窗口一致。确对横边先取纯轴向部分 $H_a$，再将 $V(\sqrt{(X+\alpha)^2+w^2})$ 对 $w$ 展开。其二阶项为 $V'(X+\alpha)w^2/(2(X+\alpha))$，以 $-B_1 w^2/2$ 替代的归一化误差至多 $C|\alpha|w^2$，四次余项为 $O(w^4/a)$。这是因为 $V^{(j)}(X+O(1))=O(A_1)$ 且 $A_1/A_2=O(a)$。对斜边先忽略 $\alpha$，如 (EA1) 在有界位移上用极限方向及指数势即可给出 $f$。忽略 $\alpha$ 的代价受 $C|\alpha|(|\alpha|+|\beta|+|v|+|w|)$ 控制，此项及横边的混合项可用 $O(a^{-1/2})$ 乘 (EY11) 的平方和吸收。最后 $B_1/A_2=\lambda_a+o(1)$，(EA4) 对其余相互作用适用。这给 (EY11)。

当 $\rho\to0$ 时还需以下更锐的估计。若 $a\to\infty$ 且 $\rho\to0$，两者无相对速度要求，则
$$
 \begin{aligned}
 \frac{\mathcal E_{F_t}(u)}{A_2}
   =\sum_i\Big\{&
     \frac{A_1}{2 A_2}\alpha_i^2+\frac14\beta_i^2+\frac34 v_i^2
     +\frac{S(t)}2 w_i^2
      -\frac{3\sqrt3}{32}v_i w_i^2+\frac3{1024} w_i^4\Big\}\\
    &+o(1)\sum_i(a\alpha_i^2+\beta_i^2+v_i^2+w_i^4).
 \end{aligned}                                                       \tag{EY12}
$$
注意误差中不含裸的 $w_i^2$。给出证明。

**二阶。** 用 (EY5)–(EY6)，横向的纯 $p$ 系数恰为 $S$，剩下的 $Z$ 系数除以 $A_2$ 后是 $3/4+o(1)$。纵向对应系数用 $A_1/A_2\asymp a$ 和 $P/A_2=1/4+o(1)$。非对角项的和由 (EY4) 控制为 $C\|\alpha\|_2\|v\|_2$，故满足误差要求。二次能量是二阶型的一半。


**最近邻高阶。** 横边纯轴向高次误差至多 $C\rho a\alpha^2$，混合项及余项仍用上文 $C(|\alpha| w^2+w^4/a)$ 的界。两斜边的 Taylor 系数归一以后到任意预给阶均趋向按极限方向得到的指数势系数。可由 (J26) 对各阶导数和长度的链式法则，或固定参 Bessel 公式看出。五次余项一致由 $C\rho(\alpha^2+\beta^2+v^2+w^4)$ 控制。三次项中只需保留 $v w^2$。确含两次以上 $\alpha,\beta,v$ 的项直接控制，有 $\alpha w^2$ 时用 $a^{-1/2}$ 吸收，而 $w^3$ 和 $\beta w^2$ 由两斜边的反射对称分别严格消失。四次项中只需保留 $w^4$，因为如 $|\beta|\,|w|^3\le \rho(\beta^2+w^4)/2$。从 (EY10) 得这两个系数为 $-d_*^3/4$ 和 $d_*^4/192$，即 (EY12) 的数值。

**非最近邻高阶。** (EA4) 的第 $l$ 层三次、四次余项的系数在除以 $A_2$ 后小于 $C e^{-\sigma a-\sigma al}$，已吸收计数幂。由路径估计
$$
  \sum_i|D u_i|^4\le C\sum_i(\alpha_i^2+\beta_i^2+v_i^2+w_i^4)
$$
（左边在三个方向求和），故四次余项满足所需界。三次项中只要有一个纵向分量，给它用二范数，其余两项用四范数，即可由 (EA5) 控制。纯横向三次项不能直接取绝对值。对每个参考向量 $r$ 使用
$$
      \|D_r u_y-r_x w\|_2\le C(1+|r|)^2\|v\|_2.                       \tag{EY13}
$$
确 $|e^{\mathrm i\theta\cdot r}-1-r_x(e^{\mathrm i x}-1)|\le C(1+|r|)^2(x^2+|y|)$，而 $x^2+|y|\asymp\sqrt Z$。同时两项各自的四范数由 $C(1+|r|)\|D u_y\|_4$ 控制。将每个横向差分都换为 $r_x w$，用一次二范数与两次四范数估计替代误差。全换完的纯立方项等于该层在均匀简单剪切上的三次导数乘 $w_i^3/6$，其系数由反射对称为零。这就证明 (EY12)。这一步使用真实局部能量的对称性，避免了在 $t_c-t$ 极小时用固定的指数余项掩盖符号。


##### 五　有限边差管的精确渐近边界

对于固定 $\rho>0$（也可大于一），置
$$
       L(\rho)=\frac4{\rho^2}\log\cosh\frac{\sqrt3\,\rho}{4},
        \qquad \Delta(\rho)=\frac23\log\frac{3/8}{L(\rho)}.            \tag{EY14}
$$
$L$ 从 $3/8$ 严格降至零。确对 $z>0$ 有 $z\tanh z<2\log\cosh z$，对两边微分可证。设 $a\to\infty,\ t_c-t\to\Delta$ 有限。

* 若 $\Delta>\Delta(\rho)$，则充分大时在 $\|Du\|_\infty\le\rho$ 内有 $\mathcal E_{F_t}(u)\ge c A_2\|Du\|_2^2$，常数可依赖严格间隙与 $\rho$。
* 若 $\Delta<\Delta(\rho)$，则充分大时在此管内有有限支位移使 $\mathcal E_{F_t}(u)<0$。

**下界。** 令 $H(z)=2\log\cosh z$，$k=d_*/2$。在 (EY10) 中对 $v$ 取极小，得
$$
  \min_v f(\beta,v,w)=H(c_*\beta+kw),\qquad
  v_{\min}=d_*^{-1}\log\cosh(c_*\beta+kw).
$$
我们证明对 $|w|\le\rho$ 总有
$$
 H(c_*\beta+kw)\ge \frac{H(k\rho)}{\rho^2}w^2
              +\frac{H'(k\rho)}{\rho}c_*\beta w .                     \tag{EY15}
$$
确 $H^*(p)=\sup_z(pz-H(z))$ 在 $|p|<2$ 有二阶导数 $1/[2(1-p^2/4)]$，且于零处值及一阶导数为零。因此 $H^*(p)/p^2$ 是 $|p|$ 的递增函数。取 $p=H'(k\rho)w/\rho$，用 $H(z)\ge pz-H^*(p)$ 并在 $w=\rho,\beta=0$ 处取等，得 (EY15)。

用 (EY9)，(EY15) 求和后的混合项可由 $O_\rho(a^{-1/2})\sum(a\alpha^2+v^2)$ 控制。要保留全部方向的正下界，对 $f$ 留出固定小比例 $\eta>0$。这部分由有界变量上指数势的严格凸性给出 $c_\rho\eta(v^2+(c_*\beta+kw)^2)$。其余比例 $1-\eta$ 用 (EY15)，因 $\lambda_a\to (3/8)e^{-3\Delta/2}< L(\rho)$，可取 $\eta$ 使 $w^2$ 系数仍严格为正。再用 (EY11) 即得下界。

**上界的实现。** 先记录从仿射密度到有限支扰动的直接步骤。对任意固定的充分大 $a$，在 $\|F-aI\|=O(\log a)$ 的背景，定义
$$
        B_F(G)=\Phi(F+G)-\Phi(F)-D\Phi(F)[G].
$$
若有秩一 $G=d_0\otimes\xi$ 满足 $\max_{e\in\mathcal C}|Ge|<\rho$ 和 $B_F(G)<0$，就有严格落在边差管内的有限支位移给出负能差。确取一维周期锯齿，斜率一占比 $\epsilon$，其余为 $-\epsilon/(1-\epsilon)$，乘 $d_0$ 并把自变量取作 $\xi\cdot x$。因 $B_F(0)=D B_F(0)=0$，足够小的固定占比使平均能差为负。轻微磨光保持斜率限制和严格负号。在大方窗内保留此函数、于窗边宽为边长平方根的带内截为零，因振幅有界，额外梯度趋零，且边带面积为低阶。窗内平均趋于周期平均，可沿 $\xi$ 切片或在某个非零分量方向上作整周期积分。因此得到一个光滑紧支 $f$ 满足 $\int B_F(\nabla f)<0$。最后取 $u_i=f(hi)/h$，则
$$
 h^2\mathcal E_F(u)\longrightarrow b^{-1}\int_{\mathbb R^2}
                                       B_F(\nabla f).
$$
这是 (EA14) 的同一采样论证，也可先固定每个局部层作 Riemann 和，随后用 (EA4)–(EA5) 对尾部给出可和的 $C_f(1+l)^C e^{-\sigma a l}$ 界。此处先固定 $s,a,t$ 后选窗与采样尺度，不须误差在窗口设定之前统一小于负能差。

当 $\lambda_a$ 的极限大于 $L(\rho)$，取 $0< w<\rho$ 使该极限仍大于 $L(w)$。选
$$
   G=\mathbf y\otimes(w\mathbf x+(v/b)\mathbf y),\qquad
                 v=d_*^{-1}\log\cosh(k w).
$$
则 $\beta=\alpha=0$ 且 $0< v< w/2$，所以 $\max_e|Ge|=w$。在此仿射应变上重作 (EY11) 的每边计算，各层先扣除一次项，得
$$
            B_{F_t}(G)/A_2=\tfrac12(L(w)-\lambda_a)w^2+o(1)<0 .
$$
这就完成上界证明。取 $v=0$ 的纯剪切不能给这个阈值。


##### 六　靠近线性阈值的任意小边差

不仅有 (EY3)，还成立不限制相对速度的极限
$$
 \mathfrak r(t)=\big(4\sqrt3+o(1)\big)\sqrt{t_c-t},\quad
               a\to\infty,\quad t_c-t\downarrow0.                    \tag{EY16}
$$
为此配方
$$
 \frac34 v^2-\frac{3\sqrt3}{32}v w^2+\frac3{1024}w^4
       =\frac34(v-\tfrac{\sqrt3}{16}w^2)^2-\frac3{512}w^4.
$$
把 (EY12) 的误差先并入三个平方项，再配方。对边差至多 $\rho\to0$ 的位移得
$$
 \mathcal E_{F_t}(u)/A_2\ge
       \big[S(t)/2-(3/512+o(1))\rho^2\big]\sum_i w_i^2 .
$$
又 $S(t)=(9/16+o(1))(t_c-t)$，故给出 (EY16) 的下界。

对上界仍取上节的秩一 $G$，但这次取 $v=(\sqrt3/16)w^2$。每个局部层在仿射检验中精确计算其二阶项。由 (EA3) 纯 $w^2$ 系数就是 $S/2$，$vw$ 交叉项由反射为零，$v^2$ 系数由两斜边给 $3/4+o(1)$。高次项按 (EY12) 的两边展开，非最近邻的纯 $w^3$ 严格为零。故
$$
          B_{F_t}(G)/A_2=\tfrac12 S(t)w^2-(3/512+o(1))w^4.
$$
取 $w$ 略大于 $4\sqrt3\sqrt{t_c-t}$，得到 (EY16) 的上界。以上所有误差都是 $a\to\infty,\ \rho\to0$ 意义下的一致误差，因此也给出了对所有充分大 $a$ 及 $0< t_c-t< c_0$ 的两正常数界。于 $t=t_c$，固定充分大 $a$ 后，$w$ 可任意小而仍有负能差，因四次系数被一致的负常数隔离。这证明 (EY3) 的临界断言。作为核对，(EY14) 在零处有 $\Delta(\rho)\sim\rho^2/48$。只用固定管宽的结论不能推出 (EY16)。

##### 七　简单剪切分岔和斜向不稳定

令
$$
 U_t(\tau,\zeta)=A_2^{-1}
 B_{F_t}\big(\mathbf y\otimes(\tau\mathbf x+\zeta\mathbf y)\big).
$$
这里 $U_t$ 仅指归一化原胞能量增量。它对 $\tau$ 为偶函数，沿 $\zeta=0$ 的被减一次项为零，且行列式保持 $a^2$。在 $|t-T|\le C_0$ 及固定小变量盒上，
$$
 U_t(\tau,\zeta)
   =2\big(e^{-d_*b\zeta}\cosh(k\tau)-1+d_* b\zeta\big)
                     -\tfrac12\lambda_a\tau^2+o(1)                   \tag{EY17}
$$
在至六阶变量导数下均成立。确取 (EA4) 的阶数至六，横边长度为 $\sqrt{X^2+\tau^2}$，扣除二阶后的贡献在固定小盒内连同六阶导数为 $O(1/a)$。斜边按 (J26) 或单质量渐近和链式法则得到其极限，前项中的 $k=d_*/2$。同时精确有 $U_{t,\tau\tau}(0,0)=S(t)$。故在原点
$$
 U_{t,\zeta\zeta}\to 9/8,\qquad
 U_{t,\tau\tau\zeta}\to-9/32,\qquad
 U_{t,\tau\tau\tau\tau}\to 9/128 .
$$
对简单剪切的一阶导数除以 $\tau$，视为 $\tau^2$ 的函数。它在零处值为 $S(t)$，且对 $\tau^2$ 的导数在小邻域中有一致正下界。因而 $0< t-t_c< c_0$ 时有且仅有两条非零小分支，且
$$
       \tau_\pm=\pm\big(4\sqrt3+o(1)\big)\sqrt{t-t_c}
       \quad(a\to\infty,\ t-t_c\downarrow0).                          \tag{EY18}
$$
两支在该单变量线上有严格正二阶导数。由于 $t< t_c$ 时无非零小根，这是沿简单剪切的超临界分岔。每个均匀格本来就是场的驻点，这里的分岔指额外的均匀剪切应力为零。

在这些分支上检验完整的秩一变化。利用一阶驻定式消去 $S(t)$，有
$$
 \begin{aligned}
 U_{t,\tau\tau}&=(3/128+o(1))\tau_\pm^2,\qquad
 U_{t,\tau\zeta}=(-9/32+o(1))\tau_\pm,\\
 U_{t,\tau\tau}-U_{t,\tau\zeta}^2/U_{t,\zeta\zeta}
             &=(-3/64+o(1))\tau_\pm^2 .
 \end{aligned}                                                       \tag{EY19}
$$
特别，对充分大 $a$ 与充分小的正 $t-t_c$，取波矢方向 $\mathbf x-(U_{t,\tau\zeta}/U_{t,\zeta\zeta})\mathbf y$、极化 $\mathbf y$，由 (EA3) 得负的长波系数。这两支均对充分长的斜向扰动不稳定。这里只需固定分支点后把频率取到足够小。


##### 八　回到原场

以上负能差均在修正场的矩坐标中实际实现，按 (DA10) 后或 (J6) 后的有界接回，净磁通变化为零，能差可保留严格负号。这里有限支指矩中心的移动。截断接回后不要求仍精确满足所有矩约束。负二次方向由 (EA6) 产生有限协变一阶范数的场变分，再以紧支光滑截面及一形式逼近即可。相反，若中心 Hessian 非负，先对紧支场变分投影到 $G_U=0$。其矩微分仍只有有限支，因为矩不随规范改变。按 (EA6) 选取有限支 $v$，用 $Jv$ 的矩抵消该矩，剩余为水平零矩方向。场导数 $Jv$ 只需有有限协变一阶范数。剩余的水平零矩方向由 DA3 的约束强制界严格控制，确对 (DA4) 的解和导数均有与背景的指数小偏差，在 $G_U=0$ 下原 $G$ 项可吸收，联合窗口用 (J10)。交叉项恰为零，故原场 Hessian 非负。

因此在临界点，非负二阶型和任意小边差下的负能差可以同时成立。构造后者时允许扩大空间范围和增大总位移。它不直接给出固定强范数邻域中的非线性失稳结论。


##### 九　临界附近两种波长的变分极限

(EY8) 在临界点的小特征值给出 $|\theta_y|\sim|\theta_x|^2$ 的平衡。现在让 $h=1/N\to0$，$N$ 为正整数，取
$$
 a\to\infty,\qquad \frac{t_c(a,s)-t}{h^2}\longrightarrow\sigma\in\mathbb R .
$$
这里使用精确临界值。用 (EY2) 的截断式代替它时须额外保证该式误差为 $o(h^2)$。材料仍允许在联合窗口中无速率限制地趋向临界参数。此时 $S(t)/h^2\to 9\sigma/16$。

取参考周期 $Ne_1, N^2(2e_2-e_1)$，缩放后的环面为 $\Omega_*=[0,1]\times[0,2b]$ 对边相接。令 $z_i=(hi_x,h^2i_y)$，把位移逐行按常值延拓到以 $z_i$ 为心的 $h\times b h^2$ 半开矩形，得到 $u_h$。这些矩形无重叠铺满环面，相邻两行横向错开半格。用零均值归一化，在固定 $M>0$ 下令
$$
        \mathcal F_h(u_h)=\frac{1}{h A_2}\mathcal E_{F_t}(u),
                \qquad \|Du\|_\infty\le M h .                       \tag{EY20}
$$
能量取整个周期之和，域外取正无穷。

**定理。** (EY20) 在零均值的 $L^2(\Omega_*;\mathbb R^2)$ 上等强制，且 $\Gamma$ 收敛到以下泛函。极限的有限域由 $u=(g(y),f(x,y))$ 组成，分量均值为零，周期分布导数满足
$$
   g_y,f_y,f_{xx}\in L^2,\qquad |f_x|\le M\ \text{几乎处处}.
$$
在此域上，
$$
 \mathcal F_\sigma(g,f)=\frac1b\int_{\Omega_*}\left\{
       \frac{b^2}{4}g_y^2+\frac3{256} f_{xx}^2
       +\frac9{16}\left(f_y-\tfrac18 f_x^2\right)^2
       -\frac3{512} f_x^4+\frac{9\sigma}{32} f_x^2
                                              \right\}\,dx\,dy .    \tag{EY21}
$$
域外仍取正无穷。这里 $f_{xx}$ 的系数与 (EY8) 后轴上符号的四阶系数相差恰好二次能量的因子 $1/2$ 以及归一化。特别，单独将精确仿射密度代入局部梯度会漏掉同阶的一项。

**紧性。** 以下离散场的 $L^p$ 范数均用上述矩形的面积 $bh^3$ 作权。若能量有共同上界，(EY12) 中 $|w|/h\le M$，$S/h^2$ 有界，负四次及混合项可用配方控制。将被积式按 $h^4$ 归一化，于是
$$
   \left\|\sqrt a\,\alpha/h^2\right\|_2+
      \|\beta/h^2\|_2+\|v/h^2\|_2\le C .                             \tag{EY22}
$$
特别，(EY12) 的总归一化误差为 $o(1)$，能量亦有共同下界。水平和垂直的二阶及一阶估计为
$$
 \|D_{e_1}^2 u_h/h^2\|_2+
 \|D_{2e_2-e_1}u_h/h^2\|_2\le C .
$$
确由 (EY4)，两差分的符号模 $p$ 与 $|e^{2\mathrm i y}-1|$ 均由 $C\sqrt Z$ 控制，此处 $x,y$ 仅在符号公式中指频率变量。应用 (EY22) 及 Parseval 即得。水平平移整格 $h$ 的误差还有逐点界 $Mh$。对任意平移向量先按 $h,2bh^2$ 的整倍数平移，各步用三角不等式，再平移不足这两种步长的余部。余部至多跨过两行，各点所对应的两个格点之间只差有界步数，仍有 $O_M(h)$ 的逐点界。因此 $L^2$ 平移误差至多为 $C(|\text{平移向量}|+h)$。对平移向量取平均并用均值为零得 $L^2$ 有界，再用任意小尺度的光滑卷积逼近得所需相对紧性。

**极限识别。** 沿收敛子列，对差分与光滑测试函数作分部求和。因矩形按任一格矢的缩放平移都严格相合，等价于对测试函数作反向平移。水平一阶差分给出第一分量不依赖 $x$、$w/h\rightharpoonup f_x$ 及 $|f_x|\le M$。二阶和垂直差分给出 $f_{xx},f_y,g_y\in L^2$。又有
$$
 \alpha/h^2\to0,\qquad
 \beta/h^2\rightharpoonup b g_y,\qquad
 v/h^2\rightharpoonup b f_y-\tfrac18 f_{xx}
                        \quad\text{于 }L^2.                         \tag{EY23}
$$
最后一式可从 $e_2$ 对应的平移 $(h/2,bh^2)$ 的二次 Taylor 项减去水平整步的相应项的一半读出。水平一阶项抵消，二阶系数为 $1/8-1/4=-1/8$。再由
$$
 \|w/h\|_2^2=\left\langle u_{h,y},
           D_{-e_1}D_{e_1} u_{h,y}/h^2\right\rangle
      \longrightarrow \langle f,-f_{xx}\rangle=\|f_x\|_2^2
$$
得到 $w/h\to f_x$ 于 $L^2$。此处 $u_{h,y}$ 为第二分量，第二个配对因子由二阶界弱收敛。由逐点上界还有任意有限次幂的强收敛。

**下界与恢复。** 代入 (EY12)，保留非负的 $\alpha^2$ 项作下界余量，对 $\beta,v$ 的平方取弱下极限，三次、四次项直接收敛。由
$$
       \int_{\Omega_*}f_y f_{xx}=\int_{\Omega_*} f_x^2 f_{xx}=0
$$
可将横向曲率项从配方的平方项中分开。光滑时两个等式分别由分部积分及周期性得到，有界斜率下一般情形用保持此界的周期磨光即可。这给 (EY21) 的下界。对光滑极限且 $|f_x|\le M-\epsilon$，直接在 $z_i$ 采样、扣除均值，$\alpha=0$ 精确成立。两条斜边的纵向增量为 $O(h^2)$，横向增量为 $\pm h f_x/2+O(h^2)$，故所有边差满足限制。Taylor 展开给 (EY23) 的强收敛及能量收敛。对一般极限，先把 $f$ 乘略小于一的因子，再周期磨光两分量，作对角采样即可。若原收敛列达到有限的极限能量，平方项不能有损失，因此 (EY23) 中两处弱收敛皆为强收敛，还必有 $\sqrt a\,\alpha/h^2\to0$ 于 $L^2$。

各离散约束问题在零均值下有极小者。上面的紧性、下界和恢复列逐项给出极小值收敛和极小者的子列收敛。



##### 十　有限周期的阈值偏移与第一条起皱分支

用与 (EY20) 相同的周期。有限周期**二次型**首次出现附加零点的背景满足
$$
       t_{c,N}=t_c+\left(\frac{\pi^2}{6}+o(1)\right)h^2,
              \qquad h\to0,\quad a\to\infty.                       \tag{EY24}
$$
除常数外，此处零空间由 $x=\pm 2\pi h,\ y=0$ 处极化 $\mathbf y$ 的共轭波给出，实维数为二，$x,y$ 取 (EY4) 的频率约定。

确允许的频率满足 $x\in 2\pi h\mathbb Z,\ y\in\pi h^2\mathbb Z$，在代表区内取值。$x=0$ 的非零波在所考察邻域均为正。当 $x\ne0$，由 (EY4)
$$
    \frac Zp=\frac12\tan^2(x/4)
              +\frac{\cos(x/2)(1-\cos y)}{\sin^2(x/2)} .
$$
最小值为 $(\pi^2/8+o(1))h^2$，在上述共轭波达到，其余点至少高出 $c h^2$。确当 $|x|\ge4\pi h$ 用首项，$|x|=2\pi h,\ y\ne0$ 时用 $|y|\ge\pi h^2$。消去纵向正块后，剩余标量除以 $A_2 p$ 为
$$
               S(t)+(Q/A_2+O(1/a)) Z/p ,
$$
其中 $|t-t_c|\le c_0$，按 (EY5)–(EY6) 及 $A_1/A_2\asymp a$，误差一致。在轴上非对角为零，最小比值的波所对应标量的 $t$ 导数在 $t=t_c+O(h^2)$ 时为 $-9/16+o(1)$，误差微分用 (EY6) 同法。故第一次失稳确在这对波，且偏移系数为 $(3/4)(\pi^2/8)/(9/16)=\pi^2/6$。这是一条对精确离散二次型的结论。

还能确定 (EY21) 的非线性极小者。取 $0< M\le1/4$，置 $\sigma_0=-\pi^2/6$。若 $\sigma\ge\sigma_0$ 则唯一极小者是零。若 $\epsilon=\sigma_0-\sigma>0$ 充分小，可依赖 $M$，则极小者除水平平移外唯一，且
$$
 \begin{aligned}
   g=0,\qquad f=f(x),\qquad
   f_x(x)&=8\sqrt\epsilon\cos(2\pi x)+O(\epsilon^{3/2}),\\
   \min\mathcal F_\sigma&=-9\epsilon^2+O(\epsilon^3).
 \end{aligned}                                                       \tag{EY25}
$$
首式误差在一维 $H^2$ 中成立。依第九节，任一固定的这种 $\sigma$ 下，离散约束极小者在所示缩放中趋向这个平移轨道。

**排除纵向花样。** $g$ 仅有正梯度能，必为零。分解 $f=F(x)+q(x,y)$，其中 $F$ 是 $y$ 平均。均值和斜率约束对 $F$ 仍成立。置
$$
      A=\|q_{xx}\|_2^2-4\pi^2\|q_x\|_2^2,\qquad B=\|q_y\|_2^2 .
$$
均为非负，且
$$
             \|q_x\|_2^2\le 3B+A/(12\pi^2).
$$
水平第一谐波用竖向非零频率至少为 $\pi/b$，其余非零水平谐波用 $|2\pi j|^2-4\pi^2\ge12\pi^2$。展开 (EY21)，纯四次项系数为正的 $3/1024$，对 $y$ 平均后由凸性只会下降。三次项的绝对值在积分后至多为
$$
 \frac9{64}\left|\int q_y(f_x^2-F'^2)\right|
     \le\frac9{32}M\sqrt B\|q_x\|_2 .
$$
这里各能量都先乘 $b$。于是对于 $\sigma\ge\sigma_0-1/100$，
$$
 \begin{aligned}
  b\big(\mathcal F_\sigma(0,f)-\mathcal F_\sigma(0,F)\big)
    &\ge \frac3{256} A+\frac9{16}B
              -\frac9{3200}\|q_x\|_2^2-\frac9{32}M\sqrt B\|q_x\|_2\\
    &\ge c(A+B).
 \end{aligned}
$$
末步用上述频率界及 $2\sqrt{AB}\le A+B$。而 $B=0$ 就强制 $q=0$。

**一维选择。** 令 $\phi=F'$，则剩下的是在周期一、均值零、$|\phi|\le M$ 的 $H^1$ 中极小化
$$
        2\int_0^1\left\{\frac3{256}|\phi'|^2+
                 \frac{9\sigma}{32}\phi^2+\frac3{1024}\phi^4\right\}.
$$
若 $\sigma\ge\sigma_0$，由一维 Poincaré 及四次项得唯一性。若 $\epsilon>0$，小幅第一谐波给负能量。对极小者，负能量与同一 Poincaré 界给
$\|\phi\|_4^4\le C\epsilon\|\phi\|_2^2$，从而 $\|\phi\|_{H^1}=O(\sqrt\epsilon)$。因此斜率限制在 $\epsilon$ 足够小时不活跃。一维弱方程和均值约束给出
$$
 -\phi''-(4\pi^2+24\epsilon)\phi
       +\tfrac12\left(\phi^3-\int_0^1\phi^3\right)=0.
$$
先得 $\|\phi\|_{H^2}=O(\sqrt\epsilon)$。平移后写 $\phi=R\cos(2\pi x)+\eta$，$R\ge0$，$\eta$ 与常数及第一谐波正交。投影到该正交补后，$-\partial_x^2-4\pi^2$ 从其 $H^2$ 部分到 $L^2$ 部分有有界逆。隐函数定理给唯一解析 $\eta(R,\epsilon)$，其 $H^2$ 范数为 $O(R^3)$。唯一性使它关于 $x$ 偶、关于 $R$ 奇。故正弦方程自动成立，余下余弦方程为
$$
                 R\big(-24\epsilon+3 R^2/8+O(R^4)\big)=0 .
$$
括号关于 $R^2$ 解析。因极小值为负，只能取唯一小正根 $R^2=64\epsilon+O(\epsilon^2)$。代回能量，零阶二次型消去第一谐波，$\eta$ 对该项的贡献是 $O(\epsilon^3)$。由余弦二次、四次平均分别为 $1/2,3/8$ 得 (EY25)。该分支是缩放后极限泛函的极小者，未断言每个有限周期的极小者有精确连续平移简并。



##### 十一　边差稳定半径与位移稳定半径的区别

在 $t=t_c$ 定义
$$
  \mathfrak A_c=\sup\{R\in[0,a/4]:\ \mathcal E_{F_{t_c}}(u)\ge0
          \ \text{对每个有限支且 }\sup_i|u_i|\le R\ \text{的 }u\}.
$$
上限 $a/4$ 仅保证任意这种配置仍远隔。存在与 $a$ 无关的常数使
$$
                        0< c\le\mathfrak A_c\le C.                    \tag{EY26}
$$
在联合窗口中常数对 $s$ 亦一致。上界即使额外强加任意预给的正边差上界也成立。与 (EY3) 合看，振幅与边差的限制在临界点给出两种不同的稳定结论。

**下界。** 离散分部求和给
$$
 \begin{aligned}
 \sum_i w_i^4
  &=\sum_i u_{i,y}(w_{i-e_1}^3-w_i^3)\\
  &\le 3\|u\|_\infty\Big(\sum_i w_i^4\Big)^{1/2}
                          \|D_{e_1}^2 u_y\|_2 .
 \end{aligned}
$$
最后一步对立方差用 $|p^2+pq+q^2|\le 3(p^2+q^2)/2$。又由 (EY4)，$p\le 8\sqrt{Z/2}$，故 $\|D_{e_1}^2 u_y\|_2\le 8\|v\|_2$。若位移上界充分小，边差也小，(EY12) 中 $S=0$，全部四次项及混合项由 $C(\|u\|_\infty+\|u\|_\infty^2)\|v\|_2^2$ 控制。取 $a$ 充分大、位移上界充分小，即得
$$
   \mathcal E_{F_{t_c}}(u)\ge c A_2\sum_i(a\alpha_i^2+\beta_i^2+v_i^2).
$$
有限支非零位移时严格为正。这里用的 $\ell^2$ 范数不含第九节的面积权重。

**上界。** 在整平面上先构造一个固定光滑紧支标量函数 $f$ 使
$$
  \int_{\mathbb R^2} H(f_x,f_y)<0,\qquad
          H(p,q)=\frac9{16}(q-p^2/8)^2-\frac3{512}p^4 .
$$
确 $H(1,1/8)<0$ 且 $H(0,0)=D H(0,0)=0$。用第五节的稀疏锯齿构造，方向 $(1,1/8)$，小占比取斜率一，大占比取补偿斜率，然后磨光并在大方窗截断即可。再令 $f_L(x,y)=L f(x/L,y/L)$，则 $H$ 的积分变为原来的 $L^2$ 倍，$\int |\partial_x^2 f_L|^2$ 保持不变。固定一个足够大的 $L$，使
$$
          \int_{\mathbb R^2}\left[\frac3{256}
             |\partial_x^2 f_L|^2+H(\partial_x f_L,\partial_y f_L)\right]<0 .
$$
取 $u_i=(0,f_L(h i_x,h^2 i_y))$，它有有限支、振幅至多 $\|f_L\|_\infty$、边差至多 $C_L h$。在 $a\to\infty,\ h\to0$ 时，(EY12) 与 (EY23) 的直接采样计算给出 $\mathcal E_{F_{t_c}}(u)/(hA_2)$ 收敛到上述负积分除以 $b$。整平面仅需在包含固定支撑的有界窗作 Riemann 和，(EY12) 的整体误差已包括窗外的远程贡献。无速率限制的联合收敛保证存在 $a_*,h_*>0$，对每个 $a\ge a_*$ 及每个 $0< h< h_*$ 都有负能量。这证明 (EY26) 及其额外边差限制下的上界。

这里的非线性稳定下界针对实际矩约束的修正场。由第八节，严格负能差可传回紧支场扰动。未将中心振幅约束替换为任意场扰动的小范数假设。


##### 十二　精确离散阈值处的非线性选择

仅凭第九节的极限不能判定有限周期中能量为负的微小扰动是否会在线性失稳前出现，或临界附近 (EY25) 是否须先取连续极限。以下给出在更窄边差管中的精确答案。

固定 $K>2$，取 $|t-t_c|\le K h^2$，令
$$
       \delta_N=\frac{t-t_{c,N}}{h^2},\qquad n=2h^{-3}.
$$
$n$ 为周期内参考点数。存在 $M_*>0$，当 $0< M\le M_*$、$a,N$ 充分大时，(EY20) 有以下性质。

* 若 $\delta_N\le0$，零位移是零均值下唯一极小者，包括恰在 $t_{c,N}$ 时。
* 若 $\delta_N>0$，极小值严格为负。若再令 $\delta_N\to0^+$、$a,N\to\infty$，则对固定 $M$ 有
$$
  \min\mathcal F_h=-(9+o(1))\delta_N^2,\qquad
  \max_i |w_{0,i}|=(8+o(1))h\sqrt{\delta_N}.                          \tag{EY27}
$$
此处 $w_0$ 是极小者的水平横向边差 $w$ 在 (EY24) 所指定第一对波上的正交投影。误差不要求 $\delta_N$ 与 $h,1/a$ 或势的指数余项之间满足任何大小顺序。结果对联合材料窗口仍一致。

**软波分解。** 本节范数均取每周期不加权的和。以 $u^0$ 表示仅保留第二分量第一对波的位移，$u^1=u-u^0$。按此分解写 $v=v_0+v_1,\ w=w_0+w_1$。设
$$
  D_*^2=\sum_i(a\alpha_i^2+\beta_i^2+v_{1,i}^2),
           \qquad W^2=\left(\sum_i w_i^4\right)^{1/2}.
$$
第一对波上的精确二阶能量除以 $A_2$ 为 $\lambda_N(t)\|w_0\|_2^2/2$，第十节的微分估计给
$$
       \lambda_N(t)=-(9/16+o(1))h^2\delta_N .
$$
交叉二阶型为零，因在水平轴上符号对角。对所有 $\delta_N\le0$ 和充分小的正 $\delta_N$，其余二阶能量除以 $A_2$ 后与 $D_*^2$ 可比。确在其余 $p>0$ 的波上，$Z/p$ 比最小值至少多 $c h^2$，故消去正块后仍控制 $Z$ 的固定比例。$p=0$ 时直接用 (EY5)–(EY6)。也可先留出正块一半，非对角估计仍只损失 $O(Z/a)$。此外
$$
 \begin{aligned}
  \|w_1\|_2&\le C h^{-1}D_* ,&
  \|w_j\|_\infty&\le C M h,\qquad \|w_j\|_4\le C W,\quad j=0,1,\\
  \|v_0\|_p&\le C h\|w_0\|_p,\qquad 1\le p\le\infty .
 \end{aligned}                                                       \tag{EY28}
$$
第一式用 $p h^2\le C Z$（这里 $p$ 为符号）。第二组由投影仅取一对波，其各次范数的算子界至多二。末式由该波上 $v_0$ 对 $w_0$ 的乘子模为 $\tfrac12|\tan(\pi h/2)|$ 得到。

**非线性余项须重新估计。** 记 $Q_t(u)=\mathcal E_{F_t}''(0)[u,u]/(2A_2)$，有
$$
 \left|\,\mathcal E_{F_t}(u)/A_2-Q_t(u)-\tfrac3{1024}W^4\,\right|
            \le C M D_*^2+o(1)(D_*^2+W^4).                          \tag{EY29}
$$
此处不能直接用 (EY12) 的整体误差，因为 $\|v_0\|_2^2$ 可能远大于 $W^4$。分项证明如下。

一切四次及以上的项在保留纯 $w^4$ 的主系数后均有 $o(1)(D_*^2+W^4)$ 的界。确由 (EY28) 及边差上界，
$$
    \sum_i(\alpha_i^4+\beta_i^4+v_i^4)\le C h^2 D_*^2+C h^4 W^4 .
$$
故斜边上使用四范数及 Hölder 后，除纯 $w^4$ 外均有额外小因子。横边高阶中的纯轴向项有 $O(a\alpha^4)$ 界，混合四次项有 $O(\alpha^2w^2)$ 界，纯横向及其剩余项有 $O(w^4/a)$ 界，直接由第四节先对 $w$ 的展开得到。其他层用 (EA4)–(EA5) 和 $\sum |Du|^4\le C(W^4+h^2D_*^2)$ 即可。

对三次项，为便于控制远相互作用，称 $D_r u_x$ 和 $D_r u_y-r_x w$ 为两种需单独估计的因子。对 $u^1$，这两种因子的二范数至多为 $C_r D_*$，其余普通差分至多为 $C_r h^{-1}D_*$，所有差分的无穷范数至多为 $C_r M h$。这些分别由 (EY13)、(EA5) 和 (EY28) 得到。对 $u^0$，两种因子的四范数和无穷范数至多分别为 $C_r h W,\ C_r M h^2$，普通差分则分别为 $C_r W,\ C_r M h$。确第一对波上 $e^{\mathrm i r_x x}-1-r_x(e^{\mathrm i x}-1)$ 至多为 $C_r h^2$。以上各 $C_r$ 只按参考距离多项式增长。

非最近邻各层的纯 $w^3$ 系数如第四节严格为零。因此每个三次乘积至少有一个上述特殊因子。若全取 $u^0$，周期和因三波频率不可能相加为零而消失。若含一个 $u^1$，对它用二范数、其余用四范数，总和至多为距离多项式乘 $D_*W^2$，因为若普通差分损失 $h^{-1}$，则必从一个 $u^0$ 因子补回 $h$。若含至少两个 $u^1$，对其中两个用二范数，剩下用无穷范数，选中的两个优先包含特殊因子。总和至多为距离多项式乘 $M D_*^2$。这些乘积的系数还有 (EA4) 的指数小量，故满足 (EY29)。

最近邻中，横边 $O(a\alpha^3)$ 和 $O(\alpha w^2)$ 的三次项分别由 $C M h D_*^2$ 和 $C a^{-1/2}D_* W^2$ 控制。斜边中 $\alpha w^2$ 同理，含至少两个 $\alpha,\beta,v$ 的三次项可沿用上段估计。因这三个变量都是特殊因子的线性组合，在只含一个 $u^1$ 时现多出一个 $h$。$w^3,\beta w^2$ 由反射严格消失。只剩系数一致有界的 $\sum v w^2$。

含至少两个 $u^1$ 的部分已有 $C M D_*^2$ 的界，纯 $u^0$ 的部分为零。只含一个 $u^1$ 的项为
$$
                  \sum_i(v_{1,i}w_{0,i}^2+2v_{0,i}w_{0,i}w_{1,i}).
$$
由于 $v_1$ 均值为零，只需看 $x=\pm4\pi h,\ y=0$ 的二次谐波。水平轴上 $v$ 对 $w$ 的乘子为 $m(x)=-\mathrm i\tan(x/4)/2$。把每个三波频率组的系数相加，所得因子恰为
$m(-2x)+2m(x)=O(h^3)$，其中 $x=\pm2\pi h$。故绝对值至多为 $C h^3\|w_1\|_2\|w_0\|_4^2\le C h^2 D_*W^2$。这项相消使 (EY29) 在无限靠近精确阈值时仍可使用。

**极小化。** 取 $M_*$ 小以吸收 $C M D_*^2$，再取 $a,N$ 充分大。$\delta_N\le0$ 时，由 (EY29) 立得唯一性。$\delta_N>0$ 时取任意充分小的纯第一波即可得严格负值。若 $\delta_N\downarrow0$，对极小者有
$$
     D_*^2+W^4\le C h^2\delta_N\|w_0\|_2^2
             \le C h^2\delta_N\sqrt n\, W^2,
      \qquad
     \|w_0\|_\infty\le C h\sqrt{\delta_N}.
$$
于是由四次幂的凸性
$$
  W^4\ge\sum_i w_{0,i}^4-4\|w_0\|_\infty\|w_0\|_4^2\|w_1\|_2
       \ge\sum_i w_{0,i}^4-O(\sqrt{\delta_N})(D_*^2+W^4).
$$
写 $w_{0,i}=R\cos(2\pi h i_x+\varphi)$，则 $R=O(h\sqrt{\delta_N})$，二次、四次离散平均为 $R^2/2,3R^4/8$。由 (EY29) 得
$$
 \frac{\mathcal E_{F_t}(u)}{n A_2}
    \ge c D_*^2/n-\frac9{64}h^2\delta_N R^2
               +\frac9{8192} R^4-o(h^4\delta_N^2).
$$
右侧关于 $R^2$ 的多项式在 $64 h^2\delta_N$ 达最小值 $-9h^4\delta_N^2/2$。取相应的纯第一波作为测试，水平边差振幅为 $R$，斜边差至多为 $C R$，故当 $\delta_N\to0^+$ 时满足固定 $M$ 的约束。由 (EY29) 得到匹配上界。配方后有 $D_*^2/n=o(h^4\delta_N^2)$，$R^2=(64+o(1))h^2\delta_N$。格点余弦最大绝对值趋一，且 $n h^3=2$，即得 (EY27)。整个推导保留了实际格距及修正场的精确二阶项。


**延拓到整个压缩区间。** 在上述固定小 $M$ 下，关于极小值是零还是负数及零位移唯一性的判定实际上适用于 (EY1) 的整条路径。这里只须处理 $|t-t_c|>K h^2$。对 $t\ge t_c+K h^2$，第一波给负二阶方向。确在 $t_c$ 右侧固定小邻域可使 $-S'(t)>0.52$，而第十节第一波中 $QZ/(A_2 p)$ 连同余项至多为 $(3\pi^2/32+o(1))h^2$。因 $K>2$ 即得负号。再往右，第三节的估计给 $S$ 一致严格负，轴上 $Z/p=O(h^2)$ 的修正仍一致小。

对 $T-C_0\le t< t_c-K h^2$，取 $C_0$ 为足够大的固定数，由第三节及 $S(t)=3/8-e^{3t/2}/a+o(1)$ 在该窗口的一致性，得 $S(t)\ge c h^2$。第四节 (EY12) 中配方并用 $|w|\le M h$，减小 $M_*$ 即得严格正性。最后，$0\le t< T-C_0$ 时 $A_1/(a A_2)\le C e^{-3 C_0/2}$。在整个边差管内，每条边长沿线段的纵向刚度至少为 $c A_2$，横向负刚度的绝对值至多 $C A_1/a$，方向与参考方向相差 $O((1+\log a)/a)$。这是 (J26) 或单质量渐近在长度变化有界下的直接结论，常数独立于 $C_0$。先将纵向刚度下取为 $c A_2$，再以参考方向代替，结合 (EA8) 与 (EA4)，取 $C_0$ 足够大便得关于全部边差的严格正二阶下界。沿位移线段积分即证。

##### 十三　自对偶端点的受压格

对于 (EA16) 在自对偶流形上的势能，同样有本章所有中心能量、中心符号、仿射应力及其变分极限的结论。在 (EY2) 应取 $\omega=1$。确 (L7) 在除去共同的 $s-1$ 因子后可取 $m\downarrow1$，此时 $\Theta(0)=1$。其余径向估计及 (EA4) 见 (EA16)。第八节关于完整场的推论只针对 $s>1$ 的原能量。端点的有限支扰动是实际矩坐标的有限支变化，其所诱导的自对偶场在远处一般仍略有改变。

在联合参数右邻域内，固定充分大的 $a$，则由 (EA16) 所述导数收敛与 (EY7) 根的单性，$t_c(a,s)$ 收敛到上述端点的 $t_c(a,1)$。可先在端点根的两侧用 $S$ 异号，再用每个参数上根唯一。同样适用于固定充分大 $N$ 的 $t_{c,N}$。

#### 无限磁晶体的两个声学带

##### 一　参数范围和主结论

取前章的 $\Lambda,\mathcal C$ 和 $a$。记 $b=\sqrt3/2$，$U=(P,A)=U_s[a\Lambda]$。本章和下章取以下两种参数范围。

* 固定任意 $s>1$，物理格距 $a$ 充分大，置 $\kappa=A_s K_0(a)$。
* $1< s\le 1+\delta_0$，$a\ge a_0$，$\delta_0>0$ 充分小而 $a_0$ 充分大，置 $\kappa=W_s''(a)$，$W_s$ 如 (J1)。各估计在此范围上一致，允许 $(s-1)a$ 任意大小。

若固定参数恰在第二范围，可使用第二种标度。记 $G=G_U=\mathscr D_U^*$，$D=D_V C(U)$ 是场变量的矩微分，矩同 (DA4)。$R=E_s'$ 表示局部 Euler 表达式。在晶格上每点有半转对称性，乘子 $\lambda_i$ 是协变的平面向量，故 $\lambda_i=0$，即 $R(U)=0$。本文考察实二次型的复化，写
$$
 L=E_s''(U)+\mathscr D_U G,\qquad
 T_v=(-D_{A,v}P,-\iota_v dA),\qquad v\in\mathbb R^2 .                 \tag{AC1}
$$
$T_v$ 是把整晶格向 $v$ 平移的水平导数。以 $\theta$ 作格点频率，位移在第 $i$ 个格点的相位为 $e^{\mathrm i\theta\cdot i}$，其中 $i\in\Lambda$，$\mathrm i^2=-1$。物理频率为 $\theta/a$。记频率基本域为零点的 Voronoi 区域，略去它边界上的重复标记。令
$$
 q(\theta)=\sum_{e\in\mathcal C}4\sin^2(\theta\cdot e/2),\qquad
 A_\triangle(\theta)=\sum_{e\in\mathcal C}
                           4\sin^2(\theta\cdot e/2)\, e\otimes e .
$$
记 $\mathcal L$ 为约束能量关于中心的 Hessian，前章给出了
$\mathcal L(\theta)=\kappa A_\triangle(\theta)+O(\kappa q(\theta)/a)$。
所有固定阶 $\theta$ 导数的绝对界为 $C_j\kappa$，由同章二阶相互作用的距离矩界得到。


**定理。** 存在 $c_*>0$，每个磁 Bloch 纤维在 $[0,c_*)$ 中恰有两个特征值，含重数。没有负谱。小特征值都是物理水平谱，记为 $\lambda_1(\theta)\le\lambda_2(\theta)$，则
$$
 \begin{aligned}
 \lambda_j(\theta)&=\frac{\kappa}{\gamma(s)}
                 \lambda_j(A_\triangle(\theta))+O(\kappa q(\theta)/a),\\
 c\kappa q(\theta)&\le\lambda_j(\theta)\le C\kappa q(\theta).
 \end{aligned}                                                        \tag{AC2}
$$
右边第一式中对矩阵的 $\lambda_j$ 亦按升序取值。不要求两个带在整个频率域分离。零频核恰为两个协变平移。在某个全频率域光滑正交标架下，精确低带为实对称偶矩阵 $\mathcal B$，满足
$$
 \|\partial_\theta^\alpha\mathcal B\|\le C_\alpha\kappa,\qquad
 \mathcal B(\theta)=
    \frac{\mathcal L_2(\theta)}{\mathfrak m}+O(\kappa|\theta|^4),\quad
 \mathfrak m=\int_{\rm cell}|T_{(1,0)}|^2.                            \tag{AC3}
$$
$\mathcal L_2$ 是 $\mathcal L$ 的二次齐次项。高频支有一致正隙，所用范数为每胞的 $L^2$ 范数，不除以面积。下章将计算 $\mathfrak m$ 及长波系数之间的精确关系。

##### 二　纤维和静态消元

先取实场差。晶格平移将 $U$ 变为与之规范等价的场。将平移与回到 $U$ 的圆值规范复合，所得场差作用记为 $S_i$，对标量作相同移相，对联络差只作平移。固定 $U$ 的规范必为恒等，因为联络不变要求规范局部常值，且 $P$ 不恒为零。故这些作用精确满足 $S_i S_j=S_{i+j}$。同理六重旋转和配共轭反射具有相应的实正交作用，保持全部带规范的型。实复化用额外的复标量，不能把 (AC1) 中对 $P$ 的实线性化当成通常的复线性化。


用以零为心的实空间 Voronoi 原胞 $Q$，对场列 $(S_{-i}w)|_Q$ 取格点 Fourier 变换，频率环面的 Haar 测度归一为一。Parseval 等式给全场 $L^2$ 分解。光滑场的相邻胞迹按相位匹配，故一阶型定义域为相应带相位的胞上 $H^1$。反过来先对这种截面取逆变换再按胞拼合，迹相等给全域一阶截面。协变 Sobolev 范数按第一卷和 (DA2) 的固定半径局部标架计算，晶格胞不必有势有界且使 $P$ 普通周期的全局规范。纤维乘 $e^{\mathrm i\theta\cdot x/a}$ 可由零相位域得到，协变导数只多常数 $\mathrm i\theta/a$。

$L$ 的主部为标量协变负 Laplace 和联络差分量的普通负 Laplace，低阶系数在局部标架连同各阶导数一致有界。用闭型构造自伴实现，椭圆估计给定义域 $H^2$，每个纤维有紧预解。以下各固定阶局部估计可在拼合后的单位盘作，再取有界重叠覆盖，所得常数不依赖 $a,\theta$。在驻点上 $E_s''(U)\mathscr D_U=0$，故 $L$ 保持 $\ker G$ 和其正交补。后者由 $\mathscr D_U(-\Delta+|P|^2)^{-1/2}$ 等距等价于标量算子 $-\Delta+|P|^2$ 的空间，限制算子正是该标量算子。这是由 $G\mathscr D_U=-\Delta+|P|^2$ 得到，标量算子有一致正隙，由每核圆盘及外部的分割证明。其相位为复化的格点相位，标量规范参数本身不需磁移相。

取 $D$ 在每个胞内对同心矩的实线性微分。设 $K=-\partial_X C_X(U)$ 只对显式位置自变量微分，是每个格点相同的二阶方阵。它与单核位置矩阵相差指数小，因标准乘积及其校正连同任意固定阶空间导数在该矩支集上与单核相差指数小。故 $K$ 可逆且逆一致有界。写 $\mathcal D=K^{-1}D$，每胞两个实分量。由 [V3] 中 (DA4) 后与第四卷 (J10) 前的带矩强制估计，对全部纤维同时有
$$
      \langle L z,z\rangle+C|\mathcal D z|^2\ge c\|z\|_{H^1}^2.        \tag{AC4}
$$
确先在半径 $M,2M$ 内外分割，真空的质量下界为一，远域实际下界可取 $1-O(e^{-cM})$，再计入分割误差，核盘用一度带矩型，靠近端点时用临界单核正隙及光滑延拓，取 $M$ 大再取 $a$ 充分大。胞界切缝由相位拼合，不生额外边界项。

对任一中心变化 $v$ 取解
$$
       LJv=\mathcal D^*B_0v,\qquad \mathcal D Jv=v .                   \tag{AC5}
$$
本式 $B_0v$ 表示待定的离散反力。解唯一，由 (AC4) 在零矩空间上的强制性以及由盘内两个固定测试给出的有界矩右逆而得。规范测试给 $GJ=0$。解在全空间及任一纤维中对 $v$ 从二范数到任一固定阶范数有一致界。若仅移动一个核，(DA4) 的带小指数权证明给出各列在该核局部化的界 $C_j e^{-c|x-ai|}$，包括任意固定阶协变导数。


**反力等于约束 Hessian。** 先对有限支速度在全空间作微分。在局部固定规范 $G(V-U)=0$ 下，附近的约束解由
$$
 R(V)+G^*G(V-U)+ D_V C_X(V)^*\lambda=0,\qquad C_X(V)=0
$$
求出。由 (AC4) 的带矩逆、局部高阶代数估计及小权矩阵可逆性，在全空间 $H^k\oplus\ell^2$ 以及一致局部版本中都有唯一邻近解，$k\ge3$。规范测试给 $G(V-U)=0$，用带小扰动的 $-\Delta+\Re(\bar P P_V)$ 的一致逆。所得场与原 (DA4) 的移心分支一致至规范。具体在单核盘平移、外部保持真空相位，按 (DA4) 的位置微分标架得到该分支相对于 $U$ 的小扰动。再解小规范方程，微分为上述标量带正隙算子，隐函数定理给小规范，回到固定切片。有限支下也可直接用固定切片解，与移动的乘积在局部标架内比较后，按同样方式规范回 (DA4) 的唯一性范围。固定切片的扰动在到变化支集的小正指数权下仍小，由带权逆及收缩可见。因此相对能量可直接微分，无穷远分部无边界项。矩方程的微分给 $\mathcal D V'=v$，场方程给 $L V'=-D^*\lambda'$。由唯一性 $V'=Jv$。因为原乘子为零，约束能量二阶微分为
$$
        \mathcal L=J^*LJ=B_0,\qquad LJ=\mathcal D^*\mathcal L.         \tag{AC6}
$$
等式从有限支扩到全空间，再由平移不变性及列的指数局部化扩到每个纤维。二次型遂有精确分解
$$
        \langle L(Jv+w),Jv+w\rangle
             =\langle\mathcal L v,v\rangle+\langle Lw,w\rangle,
                       \qquad \mathcal D w=0 .                        \tag{AC7}
$$
这是型的正交分解，一般并非场 $L^2$ 的正交分解。尤其不能径直把 $\mathcal L$ 的本征值视为场的本征值。

这个分解也适用于稀薄的其他 Bravais 格。只需最短距离趋于无穷、各点的半转对称及相同的局部约束。即使 $\mathcal L$ 不正，(AC4) 与 (AC7) 仍逐纤维给出场的负指数与核维数恰等于离散型的相应数目。若某纤维有负值，连续性给出开频率集上有负值。逆变换后取实部或虚部，再用紧支逼近，即得原场上的紧支负变分。此处可去掉规范惩罚，它只会使二次型更小。

**平移质量。** 利用 (AC5) 在一个核的半径 $a/4$ 盘内同单涡旋比较。以从该核的协变平移在半径 $a/5$ 截断所得两列作试解，其他格点外相位已移走。它们在矩的误差及场的方程误差上，任意固定阶范数均为 $O(e^{-ca})$。确截断带内单涡旋导数指数小，而盘内背景由 (DA5) 或 (J10) 和乘积尾界指数接近单核。由带矩逆及局部估计，解与试解差同阶。在纤维中试解都支在胞内，可直接延拓。全空间中还保留距该核的小指数权，必要时减小指数。由 (M2) 的定义及 (M9) 前的单核质量计算，
$$
 M(\theta)=J(\theta)^*J(\theta)=\gamma(s) I+O_{C^j_\theta}(e^{-ca}).   \tag{AC8}
$$
确离散 Fourier 级数的非对角系数由两列的指数尾重叠得 $C e^{-ca|i-j|}$，可加任意固定阶格点距离矩。零频处 $J(0)v=T_v$，由平移不变性、矩微分和水平条件直接验 (AC5)。此处 $GT_v=0$ 正是磁方程。六重旋转迫使 $M(0)=\mathfrak m I$。


##### 三　低带标架和整个频率域上的误差

由 (AC7) 得非负性。矩零空间余维二，由 (AC4) 该空间有一致隙；在 $J$ 的像上按 (AC6)–(AC8) 有 $O(\kappa q)$ 的 Rayleigh 商。故可取固定圆 $|z|=r_0$ 将恰两个小特征值圈住，且距全部谱有固定正距离。在所有纤维上都可取同一个 $r_0$，亦小于纯规范谱的下界。记圆内谱投影为 $\Pi(\theta)$。

下述算子关于 $\theta$ 的任意固定阶导数范数均有一致界。$J$ 用离散列证明；对 $\Pi$ 和
$$
       W=(L|_{\operatorname{ran}(1-\Pi)})^{-1}(1-\Pi)\mathcal D^*
$$
用预解证明。确将纤维移到零相位域，$L$ 的变动是系数一致有界的至多一阶算子，第一和第二阶参数导数各有 $C/a$ 与 $C/a^2$ 的界。圆上预解由谱距离及椭圆估计从 $L^2$ 到 $H^2$ 有界，故可以逐次求导。投影积分后，$\Pi$ 从 $L^2$ 到任一固定阶 $H^j$ 的一致界也可将被积函数换为 $(L+1)^{-m}(z+1)^m(z-L)^{-1}$，$m$ 取充分大。对 $W$ 用 $(L+\Pi)^{-1}(1-\Pi)$，$\mathcal D^*$ 的两列光滑且在胞内部紧支。坐标变换 $e^{\pm\mathrm i\theta\cdot x/a}$ 的全部参数导数在 $Q$ 上有界。变回以胞的实际截面表示的算子后，关于频率是周期光滑的，因相位边界条件本身周期，亦可在每个频率的邻域直接作同一局部变换。上述论证还给小的固定复频率邻域内的全纯延拓及一致界，利用 Neumann 级数即可；复频率下用从实参数延拓的伴随式。

由 (AC6) 有
$$
 (1-\Pi)J=W\mathcal L,\qquad
 Z=\Pi J,\quad M_0=Z^*Z=M-\mathcal L W^* W\mathcal L .
$$
所以 $M_0$ 一致正定。置
$$
 \begin{split}
       \mathcal U&=Z M_0^{-1/2},\\
       \mathcal B&=\mathcal U^*L\mathcal U
       =M_0^{-1/2}(\mathcal L-\mathcal L W^*LW\mathcal L) M_0^{-1/2}.
 \end{split}                                                         \tag{AC9}
$$
这里逆平方根可在 (AC8) 的正标量阵附近用级数定义。$\mathcal U$ 为全频率域正交标架，值在胞上任意固定阶 Sobolev 空间内有界。实结构使 $-\theta$ 处为 $\theta$ 处的复化共轭，半转在位移空间作用为 $-I$，故 $\mathcal B$ 及 $M_0$ 均为偶、实对称。任一晶格点群变换 $g$ 有 $\mathcal B(g\theta)=g\mathcal B(\theta)g^T$，反射使用前述配共轭的实作用。可微性和 (AC8)–(AC9) 给
$$
 \mathcal B=\gamma(s)^{-1}\mathcal L
            +O\big(e^{-ca}\kappa q+\kappa^2q^2\big) .
$$
所有固定阶导数为 $O(\kappa)$，且 $\mathcal B$ 的二次项恰为 $\mathcal L_2/\mathfrak m$，因为 $\mathcal L$ 在零点至少为二阶，$J(0)$ 在零空间内。偶性排除三次项。这就证明 (AC2)–(AC3)。全空间没有平方可积的非零平移零模，因为零频单点的测度为零。此结论也适用于模规范的商空间，未取商的规范方向除外。

另有一个针对非正晶格的推论。若周期组仍有一胞一核的半转，$J^*J$ 一致正，离散 Hessian 在全频域范数为 $o(1)$，则上述消元公式保留。频率导数的界还须有相应标号距离矩，其常数可依赖所选格基。由 (AC7) 和 $v=\mathcal D(Jv+w)$，下谱界为 $-o(1)$。故两小特征值与其余正谱仍有定隙。特别当离散两个本征值一个为零而另一个非零时，场的零模并不被其他频带移走。

#### 长波扩散、磁压与响应的恒等式

本章的 $h$ 是由晶体格距确定的共轭外场，不将一般驻定的稀薄晶格都视作某一预先固定外场的极小态。沿用 (L1)，
$$
 W(a)=\gamma(s)+\Phi_s(a),\quad
 \overline B=\frac{2\pi}{ba^2},\qquad
               2\pi h=W(a)-a W'(a)/2 .                               \tag{WA1}
$$
这里 $W$ 表示每胞总能量，勿与两体函数 $W_s(r)$ 混用。后一关系可由对平均能量 $W/(ba^2)$ 取 $\overline B$ 导数得到。导数固定 $s$。

**定理。** 对 (AC1) 的两类参数成立
$$
 \begin{split}
  \mathfrak m&=2\pi h,\\
  \mathcal B(\theta)&=\frac{1}{a^2}
        \left(d_T |\theta|^2 I+(d_L-d_T)\theta\otimes\theta\right)
                                      +O(\kappa|\theta|^4),\\
  d_L-d_T&=\frac{\overline B}{h}\frac{dh}{d\overline B},\\
 (d_L,d_T)&=\frac{3a^2\kappa}{8\gamma(s)}
                            \big((3,1)+O(1/a)\big).
 \end{split}                                                         \tag{WA2}
$$
两个 $d$ 按物理长度计量，$T$ 表示垂直于波矢，$L$ 表示平行于波矢。第三式为精确关系。它涉及磁感应曲线的斜率，单靠此曲线不能分别决定剪切和纵向系数。

##### 一　每胞平移的范数

由六重对称性，(AC1) 中的质量为
$$
             \mathfrak m=\tfrac12\int_Q|D_A P|^2+\int_Q B^2 .
$$
将 $U$ 在格距 $a$ 上施以 $x\mapsto t x$ 的放大，标量在 $tx$ 处仍为 $P(x)$，联络在该处为 $A(x)/t$。变换后的每胞能量为
$$
 \tfrac12\int_Q|D_A P|^2+
          \tfrac1{2t^2}\int_Q B^2+\tfrac{s t^2}{8}\int_Q(1-|P|^2)^2 .
$$
其在 $t=1$ 的导数等于 $a W'(a)$。给出变胞时的理由。将格距 $ta$ 的真实分支也拉回固定环面，二者在 $t=1$ 相同。可对两者在相同的度一线丛上取可微表示。具体以原胞及邻近有限个胞的固定盘覆盖，经伸缩后用 (DA4) 或 (J10) 的局部比较，仿射速度在远胞按格点距离至多线性增长，故局部导数可由截断速度按指数局部性求和。重叠的实相位变化导数构成加性余循环，因三重交叠相位和的整数倍不随 $t$ 改变；用固定单位分解求原函数，即把过渡函数取成在 $t=1$ 一阶不变。在邻域中对过渡函数相对 $t=1$ 的小相位提升同样处理，可令其恒定。这样两条曲线的导数之差正是固定胞上的场变分，联络差是一形式，包括可能的常值部分。该一阶能量变分因驻性为零，边界配对由周期抵消。于是
$$
        aW'(a)=-\int_Q B^2+\frac{s}{4}\int_Q(1-|P|^2)^2 .
$$
这与动能项合并即得 (WA2) 第一式。磁能的因子取自规范平移的联络分量，若只保留复标量平移会漏掉它。


上述可微性也可完全在固定胞上获得。取水平规范，加上两个平移矩，(AC4) 给固定胞的带矩逆。对拉回的带度量能量在同一丛上用隐函数定理，加入原胞中心处的两个矩为零，矩函数按物理坐标随胞伸缩。沿规范测试后规范惩罚消失，沿带协变校正的整胞平移测试，因一阶矩对平移可逆，两乘子为零。可用联络沿短平移路径的平行移动取得丛上的平移提升，导数为协变平移，故没有另定平直联络的限制。将解伸回平面，它在各核盘仍接近标准单核，外域仍接近真空，满足中心矩条件。对每个固定的 $a$ 先将 $|t-1|$ 取充分小，按 (DA4) 的局部唯一性识别为 $U_s[ta\Lambda]$。这个证明不需要参数邻域大小对 $a$ 一致。

##### 二　仿射能量和长波矩阵

写 $\mathcal W(F)=\gamma(s)+\Phi(F)$ 为单胞能量。令 $J$ 暂表平面直角旋转，在本节不作 (AC5) 的移心微分。$Q_a(H)=D^2\mathcal W(aI)[H,H]$ 在 $H\mapsto gHg^{-1}$ 下对二面体群不变。因为保向旋转在无迹对称阵上以双角作用，反射改变斜对称分量的符号，故
$$
             Q_a(H)=A(\operatorname{tr}H)^2
                  +B_1|\operatorname{sym}H|^2+C|\operatorname{skew}H|^2
$$
只需三个标量。各阵范数为 Frobenius 范数。取 $H=I$，再用 $\mathcal W(a\exp(tJ))$ 为常数，得到
$$
             4A+2B_1=W''(a),\qquad 2C=W'(a)/a .
$$
后一等式保留了预应力，即使对刚体旋转不变，也不能令 $C$ 自动为零。对 $H=v\otimes\theta$，纵、横系数分别为 $A+B_1$ 和 $(B_1+C)/2$。由仿射能量与长波矩阵的秩一恒等式，$Q_a(v\otimes\theta)=v^T\mathcal L_2(\theta)v$。所以
$$
       d_L-d_T=\frac{a^2}{4\mathfrak m}
                      \left(W''(a)-\frac{W'(a)}a\right)
                =-\frac{a}{2h}\frac{dh}{da}.
$$
代入 (WA1) 得第三式。格点的三方向恒等式
$$
 \sum_{e\in\mathcal C} (e\cdot\theta)^2 e\otimes e
                =\tfrac38(|\theta|^2 I+2\theta\otimes\theta)
$$
与 (AC2)–(AC3)、(AC8) 即给余式。对固定的小 $\theta$，这两个物理通道正是 $L$ 的两个低带在 $\theta\to0$ 的横、纵极限。更精确地，非零且充分小的 $\theta$ 上，标架坐标中的两带投影与横、纵投影分别相差 $O(|\theta|^2)$。因为二次主项间的隙为 $\gtrsim\kappa|\theta|^2$，把 (AC3) 的四次余项除以该隙即可。

##### 三　对低场测量的推论

令 $\mu=2\pi h-\gamma(s)$。在上述整个范围有
$$
 \mu=\tfrac32 a\kappa (1+O(1/a)),\qquad
 d_T=\tfrac14 a\,\mu/\gamma(s)\,(1+O(1/a)),\qquad
 d_L=3d_T(1+O(1/a)).                                                  \tag{WA3}
$$
确最近邻六边给 $\Phi_s=3V(a)$ 和 $\Phi_s'=3V'(a)$ 的首项，远边及局部余项有严格指数余量，$V$ 沿用仿射能量章。$V,-V',V''$ 在该点等于 $\kappa(1+O(1/a))$，包括 $(s-1)a\to0$ 的情形，见 (J27) 和 (LS7)。用 (WA1)–(WA2) 即得。特别 $h$ 随 $\overline B$ 严格增加。当 $\mu\downarrow0$ 时，两物理扩散常数都趋零。若同时接近临界且格距只保持大而有界，最后一断言由 $\kappa=O_a(s-1)$ 同样成立；一般列可分取有界或趋于无穷的格距子列。这里极限始终保持在本章稀薄窗口。

### 第八卷　非线性弛豫、相位漂移与有限应变动力学

#### 稀薄无限晶格的非线性扩散稳定性

##### 一　结论

本章讨论 (AC1) 的两个参数范围，均取 $a$ 足够大。没有奇偶性假设。把每个晶胞的场差拉回 $Q$，记
$$
       X^m_p=\ell^p(\Lambda;H^m(Q)),\qquad
       \|w\|_{m,p}=\big\|(\|S_{-i}w\|_{H^m(Q)})_i\big\|_p .
$$
场差已经是全空间截面，取分布导数后再分胞积分。用磁协变导数，以光滑局部标架给出的等价范数亦可。$p=2$ 恰为全域 Sobolev 范数。下标 $\infty$ 表示胞上范数的上确界。记 $D_\Lambda$ 为三条格向的所有一阶有限差分，$D_\Lambda^j$ 可混合选取 $j$ 次。令
$$
                      T=1+\kappa t,\qquad
       \alpha_{p,q}=1/p-1/q,\qquad 1\le p\le q\le\infty .
$$
这里 $\kappa$ 是稀薄相互作用的能量尺度，不能将它与材料参数混淆。

**定理。** 取任一固定整数 $m\ge3$。有常数 $\eta,c,C>0$，当初场有一个代表 $U+w_0$ 满足 $\|w_0\|_{m,2}\le\eta$ 时，(H1) 在规范
$$
                         \Phi=-G_Uw,\qquad w=V-U                         \tag{ND1}
$$
下有唯一整体小解，$w\in C([0,\infty);H^m)$，正时刻光滑。它在 $H^m$ 趋零。令 $\mathcal U$ 为 (AC9) 的全空间算子，$x=\mathcal U^*w$。存在与时间无关的光滑映射 $\mathcal V$，取值于高带，满足 $\mathcal V(0)=0$，以及高带变量 $y$ 使
$$
                     w=\mathcal U x+\mathcal V(x)+y .                  \tag{ND2}
$$
对 $p=2$，以及当 $\|w_0\|_{m,1}<\infty$ 时的 $p=1$，记 $A_p=\|w_0\|_{m,p}$。无需 $A_1$ 小。对 $q=p,\infty$，
$$
 \begin{aligned}
 \|D_\Lambda^j x(t)\|_q&\le C A_p T^{-\alpha_{p,q}-j/2},
                                                  &&0\le j\le2,\\
 \|y(t)\|_{m,q}&\le C A_p(e^{-ct}+\kappa T^{-1-\alpha_{p,q}}),\\
 \|w(t)\|_{m,q}&\le C A_p T^{-\alpha_{p,q}} .                         \tag{ND3}
 \end{aligned}
$$
常数可在近临界窗口一致选取。有限 $A_1$ 时还存在 $\mathbf m_\infty\in\mathbb R^2$，有扩散主项
$$
 \begin{split}
 \|w(t)-\mathcal U[e^{-t\mathcal B}(\mathbf m_\infty\delta_0)]\|_{m,q}
        &=o(T^{-(1-1/q)}),\qquad q=1,\infty,\\
 \left|\mathbf m_\infty-\sum_i(\mathcal U^*w_0)_i\right|
        &\le C A_1 A_2 .
 \end{split}                                                         \tag{ND4}
$$
这里 $\delta_0$ 是格点零处的单位质量。最后的渐近指每组固定数据。下章写出连续空间内的等价热核及不经选择规范即可观测的矩与磁感应响应。

一个主要困难是 $\kappa$ 可以同时随 $a$ 和 $s$ 衰减。在原始场坐标中只将二次非线性估计成 $O(w^2)$，慢时间窗内会出现 $1/\kappa$。为得到一致扰动半径，以下用精确的静态约束分支吸收局部变形，而不把它当作流的不变流形。


##### 二　线性估计

先列两个卷积不等式。在下文所需的固定有限阶内，任意 $j\ge0$、$1\le p\le q\le\infty$，
$$
 \begin{split}
  \|D_\Lambda^j e^{-t\mathcal B}\|_{\ell^p\to\ell^q}
                   &\le C_j T^{-\alpha_{p,q}-j/2},\\
  \|e^{-tL}(1-\Pi)\|_{X^{m-l}_q\to X^m_q}
                   &\le C e^{-c_0t}(1+t^{-l/2}),\quad l=0,1 .
 \end{split}                                                         \tag{ND5}
$$
另有 $\mathcal U:\ell^q\to X^r_q$ 及 $\mathcal U^*: X^0_q\to\ell^q$ 一致有界，$r$ 为任意固定非负整数。

证明第一式。零频附近 $\mathcal B/\kappa$ 的实部下界为 $c|\theta|^2$，一阶导数为 $O(|\theta|)$，更高导数有界。离开此处有正常数下界。微分矩阵指数时依次插入各阶符号导数，时间单纯形积分的指数因子始终保留 $e^{-c\kappa t|\theta|^2}$。每个一阶导数花费 $C\kappa t|\theta|$，每个更高阶的花费至多 $C_r\kappa t$。分给这些多项式因子一半高斯衰减后，乘上 $j$ 次差分符号，任意 $l$ 阶导数的频率一范数为 $O(T^{(l-j)/2-1})$。这对 $\kappa t\le1$ 用紧频域直接成立。分部积分给出核的逐点界
$$
              C_{N,j} T^{-1-j/2}(1+|i|/\sqrt T)^{-N}                  \tag{ND6}
$$
对每个固定 $N$ 成立。离散 Young 不等式即给所需估计。$\mathcal U$ 的界由 (AC9) 光滑周期矩阵逐胞 Fourier 反演得出，核有任意多项式距离矩。

第二式需要避免在短时间把分胞上截断的函数当成全局 $H^m$。令 $\widetilde L=L+\Pi$，由 (AC2) 其全域谱有定隙。对格点 $i$ 取实光滑权
$$
 \rho_i(x)=\exp\big(-\delta\sqrt{1+|x/a-i|^2}\big)
$$
并可先将对数在大距离处平滑截断。此处 $\delta>0$ 为固定小数。我们证明 $\rho_i\widetilde L\rho_i^{-1}$ 在全空间 $H^r$ 上有一致的椭圆热估计及正隙衰减。局部二阶项共轭后仅多出范数 $O(\delta)$ 的一阶项。对 $\Pi$ 用 (AC9) 后的复频率延拓，$\mathcal U$ 的各列在第 $j$ 胞上的 $H^r$ 范数以 $Ce^{-c|j|}$ 衰减，来自移动 Fourier 积分路径。故 $\Pi$ 的胞间核从 $L^2$ 到 $H^r$ 同样指数衰减，乘权共轭后的差在 $L^2\to H^r$ 范数为 $O(\delta)$。确同一核块可把两权之比在对应胞心处提出，剩下的乘法算子与常数一相差 $O(\delta)$，而胞心比减一至多为 $C\delta|i_1-i_2|e^{\delta|i_1-i_2|}$。全域微分先对光滑输入使用这些块界，再由稠密性推广。

给出所用热估计的细节。以 $\widetilde L$ 的幂定义 Hilbert 范数 $\|\widetilde L^{r/2}u\|_2$。对整数阶它与上述 $H^r$ 一致等价。零阶直接成立，一阶由 (AC4)、正隙和 Gårding 估计，二阶以上由全域椭圆估计以及 $\Pi$ 的光滑界递推。若共轭后的扰动记为 $B_\delta$，则 $\|B_\delta v\|_{H^r}\le C\delta\|v\|_{H^{r+1}}$。在 $r$ 阶能量等式中以 Cauchy 不等式吸收，即得
$$
 \frac{d}{dt}\|u\|_{r,\widetilde L}^2+
                    c\|u\|_{r+1,\widetilde L}^2\le0 .
$$
先对光滑数据和截断权计算即可。用 $r=m-1$ 和 $m$ 的两式，先积分低阶式再用高阶式的单调性，得额外一阶时 $Ct^{-1/2}$，长时间用半群相乘。共轭的 $1-\Pi$ 在各阶一致有界，且 $e^{-t\widetilde L}(1-\Pi)=e^{-tL}(1-\Pi)$。去掉权截断后，第 $i$ 胞范数被右边时间因子乘输入的各胞范数按 $Ce^{-\delta|j-i|}$ 求和所控制。这就给 (ND5)。对一致局部有界而非平方可积的输入，此估计定义局部极限，可将输入以扩展的平滑截断逼近，尾部由同一权控制。


##### 三　静态图的局部化与力误差

称对格点列的映射为局部的，当下文使用的各阶偏导数关于所有输入格点至输出格点的距离之和有指数衰减。输出在场空间时用该胞的 $H^m$ 范数。以下只使用固定的有限阶，指数可随最高阶减小。为简化逐点界，以 $P f$ 表示按 $C e^{-c|i|}$ 卷积非负列，$C,c$ 可以逐行调整。此处 $P f$ 不表示序参量。任意固定次迭代仍可由这种卷积控制。

令 $u$ 为逐点小的中心位移，写
$$
     U+Z(u)=U_s[(ai+u_i)_{i\in\Lambda}],\qquad GZ(u)=0,\quad Z(0)=0 .
$$
右边按 (AC5) 的固定切片取代表，此处 $Z$ 不再表示 (AC9) 中的线性映射。记 $\mathcal E(u)$ 为靠近此晶格的约束相对能量，$f(u)$ 为它对 $u$ 的梯度。无限支时用单点导数定义 $f$，不需能差收敛。令 $D(u)=D_V C_{a\Lambda+u}(U+Z(u))$，$K(u)=-\partial_X C_X(U+Z(u))|_{a\Lambda+u}$，后者仅取显式偏导。$K(u)$ 为逐胞一致可逆方阵。置 $\mathcal D(u)=K(u)^{-1}D(u)$，有
$$
          Z'(0)=J,\qquad R(U+Z(u))=\mathcal D(u)^* f(u),\qquad
                         f(0)=0,\quad f'(0)=\mathcal L .               \tag{ND7}
$$
事实上 $D(u)Z'(u)=K(u)$，故 $f=-K(u)^*\lambda(u)$。对有界列的单点扰动，移心导数指数局部化，故仍可在全空间求导相对能量。这也由有限支列逼近及 (J24) 和固定参数版本得出。因而 $f(u)$ 只依赖位置差，且在离散指标平移下等变。

$Z,\lambda,\mathcal D$ 都是光滑且局部的。细述局部性。固定切片的线性化在 $u=0$ 是 (AC5) 的带矩系统。按 (DA4) 用距离小指数权得到全局、不依赖于胞数的局部逆，含高阶估计。$u$ 一致小时，方程的变动系数和各紧支矩的变动是小扰动，带权后仍小。变动第 $i$ 个位置在方程中给出的显式源仅在该核固定盘内。故解的相应一阶导数在单位盘的范数以 $Ce^{-c|x-ai|}$ 衰减。高阶微分时，每个源为若干低阶导数的乘积，或在被微分的某个核盘局部化。由归纳，剩余线性求逆以距观察盘的小指数卷积处理。若输入的总个数为 $k$，将指数减小到原来的 $1/(2k+2)$ 即可同时保留至每个输入点的指数，因
$\sum_{\alpha=1}^k|x-ai_\alpha|\le k|x-z|+\sum_\alpha|z-ai_\alpha|$。
逐胞平方积分与对输入点求和均有一致界，因为只有固定个数的相邻胞距观察胞心不到 $2a$，远处积分可保留一半物理指数。混合位置和一次材料微分同样成立；在中心盘随动标架和真空外标架下，(J10) 的系数及背景的材料导数局部有界，固定切片 $G_U$ 也用相应材料的 $U$。单点坐标微分的局部化断言对有界方向求和确给全导数，可先对显式位置源逐点求和后用带权解的唯一性，再逐阶重复。无须以有限支列在 $\ell^\infty$ 范数下稠密为前提。

特别 $f$ 的任意预给固定阶坐标导数有界，联合窗口还可提出 $s-1$，因为 $s=1$ 的同号约束场乘子恒零，见 (J12)–(J13) 和相应证明。为获得更小的 $\kappa$ 因子，我们需要
$$
   |(f(u)-\mathcal L u)_i|\le C\kappa (P |D_\Lambda u|)_i^2,\qquad
   |(\mathcal L u)_i|\le C\kappa (P |D_\Lambda^2 u|)_i.                \tag{ND8}
$$
这里格差的大小对所有指定格向取和。


由 (EA4) 取 $k_0=3$。最近邻径向函数在 $a+O(1)$ 上至三阶导数均为 $O(\kappa)$，其余相对坐标项有可求和的格距指数矩。故 $f_i$ 对 $u_j,u_k$ 的二阶导数受
$C\kappa e^{-c(|i-j|+|i-k|)}$ 控制。确求和根须在相互作用范围内到达 $i,j,k$，根数至多给多项式损失。平移不变性允许在两微分槽各自减去 $u_i$，沿固定格点路径逐步求差，把步数因子吸收入稍小指数。这就证明 (ND8) 第一式。$\mathcal L$ 的卷积核偶、总和零且有 $\kappa$ 倍的指数界；一对相反位移作用在 $u$ 上是二次差分，再沿路径展开，得第二式。

##### 四　将中心重新参数化

取 $x=\mathcal U^* Z(u)$ 为静态图的坐标。其零点微分为
$$
             B=\mathcal U^* J=M_0^{1/2}.
$$
由 (AC8)–(AC9)，$B$ 及其逆都是有统一指数核界的格点卷积。确 $\mathcal L$ 的指数距离矩一致，故 (AC9) 在小复条带仍为一致正标量的小扰动，矩阵根及其逆在其中解析。$x$ 的非线性部分是局部的且从二阶起步，故在足够小的 $\ell^\infty$ 球上可取逆 $u=\Psi(x)$。该逆仍是局部的。具体对各个小权 $e^{c|i-j|}$，偏离 $B$ 的微分在加权空间中是 $O(\|u\|_\infty)$，逆的一阶导数按 Neumann 级数有同一界型，二阶微分由一阶逆、二阶导数及两次一阶逆相乘得到。以后逐阶重复，任意固定阶可减小指数。所有这些映射在实空间实值。

定义
$$
 Z(\Psi(x))=\mathcal U x+\mathcal V(x),\qquad
 \Pi\mathcal V=0 .
$$
有 $\mathcal V'(0)=(1-\Pi)J B^{-1}=W\mathcal L B^{-1}$，因此对于 $p=1,2,\infty$，
$$
 \|\mathcal V(x)\|_{m,p}\le C\left(
    \kappa\|D_\Lambda^2 x\|_p+\|x\|_\infty\|x\|_p\right),\qquad
 \|\mathcal V'(x)\|_{\ell^p\to X^m_p}\le C(\kappa+\|x\|_\infty).         \tag{ND9}
$$
用到 $W$ 的指数核界，由 (AC9) 的频率论证。对非线性部分用 Taylor 及局部性。$\Psi$ 对格点平移等变，所以
$$
 \begin{aligned}
 |D_\Lambda\Psi(x)|_i &\le(P |D_\Lambda x|)_i,\\
 |D_\Lambda^2(\Psi(x)-B^{-1}x)|_i
  &\le C\{\|x\|_\infty(P|D_\Lambda^2x|)_i+(P|D_\Lambda x|)_i^2\}.
 \end{aligned}                                                       \tag{ND10}
$$
第二式由对两种格点移位各作一次均值公式得到。第一微分作用在双差上，系数由减去线性项后的一阶小量控制；两个单差各进一个二阶微分槽。相同估计对有限线性组合的相反方向差分也成立。

以上控制给
$$
 \begin{split}
 |f(\Psi(x))-\mathcal L B^{-1}x|_i&\le C\kappa\, A_i(x),\\
 A_i(x)&=\|x\|_\infty(P|D_\Lambda^2x|)_i+(P|D_\Lambda x|)_i^2 .
 \end{split}                                                         \tag{ND11}
$$
同一估计也适用于 $\mathcal D(\Psi(x))^* f(\Psi(x))$ 减去其线性项，左边按胞上任意固定阶范数理解，因为局部紧支列与初始列的差至多 $C\|x\|_\infty$。其线性项在 $\mathcal U^*$ 投影下恰是 $\mathcal B x$，由 (ND7)、(AC9) 及 $\Pi\mathcal V'=0$ 得到。


##### 五　演化估计

记 (ND1) 的场方程为 $w_t=\mathcal A(w)=-Lw+\mathcal N(w)$。确由 (H1)，
$$
 \mathcal N(w)=-R(U+w)+Lw-\mathscr D_{U+w}G w.
$$
这是从二阶起的局部多项式，至多含一次空间导数，系数在局部标架一致有界。$m\ge3$ 时在单位盘上 $H^{m-1}$ 是乘法代数，故在小球中
$$
 \|\mathcal N(v+y)-\mathcal N(v)\|_{m-1,q}
 \le C(\|v\|_{m,\infty}+\|y\|_{m,\infty})\|y\|_{m,q}.               \tag{ND12}
$$
乘积估计可先在半径二的盘到同心单位盘作，再对有界重叠盘求平方和；每个大胞只需邻近固定个数的胞。由 (ND5) 的二范数版和短时间的可积奇性，Duhamel 方程在全局 $H^m$ 小球中局部唯一可解，固定小球有统一短时间，且解连续依赖于初场。这里也可对任意有界 $H^m$ 球取较短时间。正时刻光滑由热方程正则性，具体用短时取得小于一阶的额外增益，再在缩短的正时段反复使用乘法估计，每次可取半阶，分数阶由局部 Sobolev 插值给出。有 $X^m_1$ 初值时，对 Duhamel 同时使用 (ND12) 的一范数估计，先在有限时间保持该范数，无需它小。上述局部解为原方程选定时间规范中的解，把 $\Phi$ 在有限时段以相反号积分即得时间规范 $\Phi=0$ 的表示。本文所有收敛在 (ND1) 中表述。

令 $V_0(x)=\mathcal U x+\mathcal V(x)$ 为上节的静态图。$\mathcal A(V_0)=-\mathcal D(\Psi(x))^* f(\Psi(x))$，因为 $GV_0=0$。写
$$
 \dot x=-\mathcal B x+N,\qquad \dot y=-L y+F,\qquad \Pi y=\Pi F=0.    \tag{ND13}
$$
其中 $N=\mathcal U^*\mathcal A(V_0)+\mathcal Bx+\mathcal U^*(\mathcal N(V_0+y)-\mathcal N(V_0))$，且
$$
       F=(1-\Pi)\{\mathcal A(V_0)+\mathcal N(V_0+y)-\mathcal N(V_0)\}
                                      -\mathcal V'(x)\dot x.
$$
$-Ly$ 完全在高带，这是选择精确低带坐标的好处。导数等式也可先对正时间验证，再在积分式中趋到零。由 (ND9)–(ND12) 得
$$
 \begin{aligned}
 \|N\|_q &\le C\{\kappa\|A(x)\|_q+
                    (\|x\|_\infty+\|y\|_{m,\infty})\|y\|_{m,q}\},\\
 \|F\|_{m-1,q}&\le C\{\kappa(\|D_\Lambda^2 x\|_q+\|A(x)\|_q)
                  +(\|x\|_\infty+\|y\|_{m,\infty})\|y\|_{m,q}\}.
 \end{aligned}                                                       \tag{ND14}
$$
这里 $\|\mathcal Bx\|_q\le C\kappa\|D_\Lambda^2 x\|_q$，因 (AC9) 给 $\mathcal B/\kappa$ 在小复条带一致有界，且核为总和零的偶函数。注意 $F$ 中的线性驱动 $\kappa D_\Lambda^2x$，一般不能将其删除。


##### 六　一致小球与衰减

先以 $p=2$ 作连续性论证。对 $x$ 取 (ND3) 第一行的所有加权上确界，记最大值为 $X_p$，对 $y$ 取第二行加权上确界为 $Y_p$，时间限制在任一有限存在区间。取 $0< c< c_0/4$，$\kappa\le1$。记 $M_p=X_p+Y_p$。在 $M_2$ 不超过固定小常数时，用 $p=2$ 的上确界控制乘积中的一个因子，用 $p$ 组的 $q$ 范数控制另一个，得
$$
 \begin{split}
 \|N(t)\|_q
       &\le C M_2 M_p(e^{-ct}+\kappa T^{-3/2-\alpha_{p,q}}),\\
 \|F(t)\|_{m-1,q}
       &\le C\kappa X_p T^{-1-\alpha_{p,q}}+
                    C M_2 M_p(e^{-ct}+\kappa T^{-3/2-\alpha_{p,q}}).
 \end{split}                                                         \tag{ND15}
$$
例如一阶差分的乘积得 $T^{-1}\,T^{-1/2-\alpha_{p,q}}$，$y$ 的慢尾与 $x$ 的乘积给出相同幂次。无需 $M_1$ 小。对 $F$ 用 (ND5)，由
$T(t)/T(s)\le1+(t-s)$ 和 $\int_0^1 r^{-1/2}dr<\infty$ 得
$$
             Y_p\le C(A_p+X_p+M_2 M_p).
$$
初值的 $y$ 范数由 (ND9) 控制。

对 $N$ 的 Duhamel 项分成 $s\le t/2$ 和 $s\ge t/2$。前段用 $p$ 范数，其时间积分至多 $C M_2 M_p$，再用 (ND5) 从 $p$ 到 $q$。后段用 $q$ 到 $q$。指数项可任意多项式衰减，慢项所需积分不超过
$$
      C T^{-3/2-\alpha_{p,q}}\int_0^{\kappa t/2}
                        (1+r)^{-j/2}\,dr .
$$
$j=0,1,2$ 时分别至多 $C T^{-\alpha_{p,q}}$ 乘 $T^{-1/2},\,T^{-1},\, T^{-3/2}\log(2T)$，均可吸收。因而
$$
       X_p\le C(A_p+M_2 M_p),\qquad
                     M_p\le C_1(A_p+M_2M_p).                           \tag{ND16}
$$
先取 $p=2$。缩小 $A_2$，$M_2$ 从零时的 $C A_2$ 界不能首次达到 $2 C_1 A_2$，这里 $C_1$ 已放大到涵盖初始界。所有加权范数在有限区间连续，取上确界后亦然。$H^m$ 延拓、图的坐标以及所用小量范围因而全时间有效。再取 $p=1$，用已得的 $M_2$ 吸收。对 $w$ 用 (ND9) 即得 (ND3)。

对于仅给 $A_2$ 的情形，$e^{-t\mathcal B}$ 在 $\ell^2$ 上强趋零，由频率域支配收敛，且 $\int\|N\|_2\,dt<\infty$。在 Duhamel 式中先切去很小的输入尾，再对固定初段作强收敛，得 $\|x(t)\|_2\to0$。由 (ND9) 和 $Y_2$ 界，$\|w(t)\|_{m,2}\to0$。这一收敛没有给任意平方可积数据指定统一的正幂次速度。

##### 七　质量和扩散主项

有限 $A_1$ 时定义
$$
         \mathbf m_\infty=\sum_i x_i(0)+\int_0^\infty\sum_i N_i(s)\,ds .
                                                                         \tag{ND17}
$$
绝对收敛和 (ND4) 的偏差界由 (ND15)–(ND16) 得到。它也是 $\sum_i x_i(t)$ 的极限，因为 $\mathcal B(0)=0$。对固定 $s$ 和固定格点 $i$，$e^{-(t-s)\mathcal B}\delta_i$ 与 $e^{-t\mathcal B}\delta_0$ 作为矩阵核的差为 $o(T^{-(1-1/q)})$ 于 $q=1,\infty$。确空间差由 (ND6) 的一阶式，时间差由多乘 $\mathcal B$ 的同一证明，多得 $C\kappa/T$ 的因子。对初值及时间积分的前段用支配收敛，后段用 (ND16) 证明中 $j=0$ 的额外半幂，得到 $x$ 的 (ND4) 形式。最后由 (ND9) 及 (ND3)，$\mathcal V(x)$ 和 $y$ 均为低一阶，证明 (ND4)。

任给小向量 $z$，取 $w_0=\mathcal U(z\delta_0)$，则 $\mathbf m_\infty=z+O(|z|^2)$。因而主项一般不为零，下面的热核公式将给出 (ND3) 中 $p=1,q=\infty$ 时未作差分的主场及其平移位移之 $T^{-1}$ 幂的最优性。

#### 扩散核与可直接观测的磁响应

采用 (ND1)–(ND17)，本章的 $\mathbf m_\infty$ 为有限 $A_1$ 数据的极限向量。设
$$
   \tau=\kappa t,\qquad \ell_t=a\sqrt{\tau},\qquad
   D_T=d_T/(a^2\kappa),\quad D_L=d_L/(a^2\kappa),\quad
   G_D(z)=\frac{1}{4\pi D}\exp(-|z|^2/(4D)).
$$
由 (WA2) 两个无量纲常数有固定正上下界。定义矩阵热核
$$
 \begin{split}
 H(z)&=\frac{1}{(2\pi)^2}\int_{\mathbb R^2}e^{\mathrm i k\cdot z}
       \exp\big(-D_T|k|^2 I-(D_L-D_T)k\otimes k\big)\,dk\\
 &=G_{D_T}(z)I+\nabla^2\int_{D_T}^{D_L}G_r(z)\,dr .
 \end{split}                                                        \tag{MR1}
$$
第二行来自投影到 $k$ 及其垂向，按扩散系数积分消去 $|k|^{-2}$。特别 $H$ 为光滑迅速衰减矩阵，不必对两个奇异方向投影分别作空间绝对估计。

**定理。** 对充分小的 $A_2$ 及有限 $A_1$，每胞在 $ai$ 附近的矩中心记为 $ai+u_i^{\rm obs}(t)$，按 (DA4) 的矩定义。置
$$
       z_i(t)=\frac{b}{\tau\sqrt{\mathfrak m}}\,
                        H(i/\sqrt\tau)\mathbf m_\infty .
$$
则
$$
 \begin{split}
    u_i^{\rm obs}(t)&=z_i(t)+o(\tau^{-1}),\\
       (S_{-i}w)|_Q&=T_{z_i(t)}|_Q+o_{H^m(Q)}(\tau^{-1}),\\
 B_{V(t)}(ai+\cdot)-B_U(\cdot)&=-z_i(t)\cdot\nabla B_U(\cdot)
                             +o_{H^{m-1}(Q)}(\tau^{-1}).
 \end{split}                                                        \tag{MR2}
$$
余项对胞指标一致，而且三式余项按胞取绝对范数之和均为 $o(1)$。后者控制整个扩散团的响应。给定任意 $\psi\in C_c^\infty(\mathbb R^2)$，有
$$
 \lim_{t\to\infty}\frac{\ell_t}{2\pi}
       \int_{\mathbb R^2}\psi(x/\ell_t)(B_{V(t)}-B_U)(x)\,dx
      =\frac1{\sqrt{\mathfrak m}}\int_{\mathbb R^2}
                G_{D_L}(z)\,\mathbf m_\infty\cdot\nabla\psi(z)\,dz .    \tag{MR3}
$$
所以局部磁峰的运动含两支，平滑大窗测得的磁通首项只含纵向扩散常数。这里局部指以晶胞为观察单位，不假设磁峰点与所用矩中心严格重合。

##### 一　离散核到连续核

记 $K_t$ 为 $e^{-t\mathcal B}$ 的卷积核。对 $\tau\ge1$ 有
$$
  \left|K_t(i)-\frac b\tau H(i/\sqrt\tau)\right|
       \le C_N \tau^{-2}(1+|i|/\sqrt\tau)^{-N}                        \tag{MR4}
$$
对任意固定 $N$ 两种参数范围一致。同式作 $j$ 次格点差分，右端可再乘 $\tau^{-j/2}$。

确格点反演的密度为 $b/(2\pi)^2$。在频率环面用支在零点小邻域且在更小邻域为一的光滑截断。其外部分及任意固定阶差分和 Fourier 分部项有 $C_N e^{-c\tau}(1+|i|)^{-N}$ 界。内部改变量 $k=\sqrt\tau\,\theta$。由 (AC3) 的逐阶界，指数里的矩阵与 (MR1) 中二次型之差连同固定阶 $k$ 微分均为 $O_N(\tau^{-1}(1+|k|)^4)$。这是四阶 Taylor 余项在至四阶导数下的估计，更高阶直接用 $\tau^{1-l/2}$。两个矩阵均大于 $c|k|^2 I$。用矩阵指数的 Duhamel 差值式并分配高斯衰减，各阶导数的 $L^1_k$ 范数差至多 $C_N/\tau$，包括把二次模型的截断去掉的误差。乘差分符号时各阶导数界多得 $\tau^{-j/2}$ 及固定多项式。按 $k$ 分部积分即证。


##### 二　两种观测

$\mathcal U$ 从格点到胞上场的核有统一指数矩。用 (ND3) 的 $j=1$ 估计，作用于 $x(t)$ 时可逐胞将邻近输入换为 $x_i(t)$，代价在 $X^m_q$ 至多 $C A_1 T^{-(1-1/q)-1/2}$，$q=1,\infty$。零频值为 $T_v/\sqrt{\mathfrak m}$，由 (AC8)–(AC9)。以 (ND9) 和 (ND3) 丢去高带项，再用 (ND4)、(MR4) 得第二式。磁感应取联络分量的旋度，$\operatorname{curl}(-\iota_v dA)=-v\cdot\nabla B_U$，故有第三式。

对矩用 $K$ 一致可逆和隐函数定理。位置增量的线性项为 $\mathcal D w$，余项至多为固定核盘上 $C\|w\|_{H^m}^2$。由 $\mathcal D T_v=v$、(ND3) 及第二式即得第一式。因 $m\ge3$ 也能在每个小核盘中以真实简单零点为标记，原胞中心的零点由半转对称和唯一性在原点，单核的简单性及 (DA5) 或 (J10) 给统一可逆的空间微分。求根的余项为 $O(\|w\|_{C^1}^2)$，而 (AC1) 在零点的标量分量为 $-v\cdot\nabla P$，故同样的 $z_i$ 给出真实零点的首项。核盘以外场模有统一正下界。$H(0)=(D_L^{-1}+D_T^{-1})I/(8\pi)$，所以 $\mathbf m_\infty\ne0$ 时，原点所在胞已给出 $\tau^{-1}$ 阶的下界。由 (ND17) 后的例子，任意小初值范围内此界可达。

证明 (MR3) 时不能简单将第三式的误差乘 $\ell_t$。先将旋度分部到测试函数上。左边取极限前等于
$$
    -\frac{1}{2\pi}\int(\nabla^\perp\psi)(x/\ell_t)
                                      \cdot(A_{V(t)}-A_U)(x)\,dx .
$$
第二式在 $X^m_1$ 中的误差为 $o(1)$，固定 $a,s$ 时足以控制该积分。$T_v$ 的联络分量为 $(v_2,-v_1) B_U$，且 $\int_Q B_U=2\pi$。测试函数梯度在每胞用胞心值替代的误差至多 $C_\psi a/\ell_t$ 乘有界的 $\sum_i |z_i|$。故只余 $\sum_i z_i\cdot\nabla\psi(i/\sqrt\tau)$，按 Riemann 和趋于 $(1/\sqrt{\mathfrak m})\int H\mathbf m_\infty\cdot\nabla\psi$。由 (MR1) 的纵向投影即得所述恒等式。这里磁通、零点及相应的矩与规范无关。

##### 三　质量的内在性

若同一个初场在 (ND1) 中用两个相邻的小规范代表求解，则上述质量一致。这里给出局部规范等价的直接证明。设两代表起初由实相位 $\chi_0$ 联系，$\chi_0$ 在 $H^{m+1}$ 中充分小，均满足定理假设。沿第一条解求标量方程
$$
 \dot\chi=\Delta\chi-\Im\!\left(\bar P(e^{\mathrm i\chi}-1)
                           (P+w_P)\right),\qquad\chi(0)=\chi_0 .        \tag{MR5}
$$
右边为 $-G_U(g_\chi(U+w)-U)+G_U w$，故变换后的场也满足 (ND1)。以 $-\Delta+|P|^2$ 的幂定义 $H^m$ 范数，常系数时间部分有定隙，非线性余项的 $H^m$ 范数至多
$C(\|w\|_{m,2}+\|\chi\|_{H^m})\|\chi\|_{H^m}$，
用局部标架测标量积。用 (ND5) 证明中的一阶平滑及指数衰减作 Duhamel 估计，得到 $H^{m+1}$ 范数指数衰减，先在短时解再按加权上确界吸收。于是变换确为第二条解。在任一 (MR2) 的矩中心上两解给相同的位移，取 $i=0$ 并用 $H(0)$ 可逆就得质量一致。没有要求规范趋向同一个全局线性化平移代表。

还可从大窗磁通单独恢复这个向量。取紧支截断的两个坐标函数作 (MR3) 的 $\psi$，先令 $t$ 趋于无穷，再令截断半径趋于无穷。高斯衰减及一致有界的梯度给出两个极限，乘 $\sqrt{\mathfrak m}$ 恰为 $\mathbf m_\infty$ 的两分量。这种恢复不需要先选择涡旋中心。

#### 有限弹性能、慢漂移与局部相位的选择

本章去掉对位移本身的可积性和一致小量要求。二维中这会改变结论。可以控制应变并且证明每个有限观察窗内都会越来越接近某个平移的同一晶体，但即使初始能量差任意小，也不一定趋于一个固定平移。以下给出判断长期平移的公式及一个不收敛的真实轨道。

##### 一　初值和定理

沿用 (AC1) 的窗口。记 $D_\Lambda$ 为三条格边的差分，二次差分亦取全部组合。在无歧义处简写为 $\nabla_d$。位移 $u:\Lambda\to\mathbb R^2$ 只要求 $\|\nabla_d u\|_2$ 有限且足够小。则
$$
      X(u)=(ai+u_i)_{i\in\Lambda},\qquad U(u)=U_s[X(u)]
$$
定义良好，因为任意两点的相对距离改变至多 $C\|\nabla_d u\|_\infty |i-j|$。$u_i$ 可无界，晶格的标号在演化中连续跟随。取 $U(u)$ 关于每个中心位置的水平导数 $J(u)$，定义和一致性在下一节说明。对 $U=U(u)$ 写 $G_U=\mathscr D_U^*$，用以它为背景的全域协变 Sobolev 范数。

**定理。** 给定整数 $m\ge3$。若初场取为
$$
 V_0=U(u^0)+w^0,\quad G_{U(u^0)}w^0=0,\quad J(u^0)^*w^0=0,\qquad
     \|\nabla_d u^0\|_2+\|w^0\|_{H^m}\le\eta,                         \tag{DR1}
$$
其中 $\eta>0$ 充分小，则有 (H1) 的全时间解，在相应的共同时间规范中
$$
  V(t)=U(u(t))+w(t),\qquad G_U w=0,\quad J(u)^*w=0 .
$$
初始位移可含任意常数，门槛及下列 $C$ 在两种窗口内和 (AC1) 有同样的一致性。置
$$
             A(t)=\|\nabla_d u(t)\|_2,\qquad
             H(t)=\|\nabla_d^2 u(t)\|_2,\qquad Y(t)=\|w(t)\|_{H^m}.
$$
则有
$$
 \begin{gathered}
 \sup_t(A(t)^2+Y(t)^2)+
       \int_0^\infty(\kappa H(t)^2+Y(t)^2)\,dt
                   \le C(A(0)^2+Y(0)^2),\\
    \lim_{t\to\infty}(A(t)+Y(t))=0,\qquad
    \lim_{t\to\infty}\sup_i|u_i(t)-(e^{-t\mathcal A}u^0)_i|=0,        \tag{DR2}\\
                  \mathcal A=M^{-1}\mathcal L,\qquad M=J(0)^*J(0).
 \end{gathered}
$$
$\mathcal A$ 是静态平移质量与约束 Hessian 的组合，不是强行假定静态图不变所得到的精确动力学。第一行适用于各组参数，后两极限逐解成立。有限时间上 $u-u^0$ 在 $\ell^2$ 连续，$w$ 在局部选定规范下在全域 $H^m$ 连续。给定 (DR1) 的坐标，在所述小量类的相应切片上，(DR9)–(DR10) 的温和解唯一。

无横向误差的初值 $w^0=0$ 已包括所有应变二范数足够小的精确约束场。若给定背景位移后还有一般小 $H^m$ 场差，可以重新取规范及小的 $\ell^2$ 位置增量满足 (DR1)。由此改变的线性演化在上确界范数下趋零。

当 $w^0=0$ 时，初始弹性能的定义是用 (EA4) 的局部能量扣掉仿射参考态的常数项和一阶项后求和。按 (EA1) 的证明，它与 $\kappa\|\nabla_d u^0\|_2^2$ 可比。一般位移没有把两个无限总能量直接相减的意义。无穷远的标号、闭合位错和不同取向间的界面不在上述单值小应变假设之内。


##### 二　移动的背景

这里给出无需 $u$ 一致小的局部算子估计。$K_i(u)$ 和 $\mathcal D(u)$ 如 (ND7)，用以 $X_i=ai+u_i$ 为中心的矩。$X$ 仅为记号，所有 $\ell^p$ 仍按标号 $\Lambda$ 取。设 $f_i(u)$ 为精确约束能量关于第 $i$ 个位置的导数。给定任意核组 $X$ 和足够小的有界位置增量 $h$，在 $G_{U(u)}$ 切片上对 $U(u+h)$ 取光滑代表。如 (AC5) 后的固定切片方程，只需将参考点换为 $X$。带矩的线性化此时多出乘子乘矩二阶导数，场梯度未必为零。各核盘与单核指数接近，乘子指数小，故 (AC4) 的分割与逆仍成立。规范测试矩不变，给出同一固定切片。对 $h\in\ell^2$，场增量在任意预给固定阶空间中为 $O(\|h\|_2)$。局部唯一性如 (DA4)，在其他规范代表上作同时变换即可。取 $h=0$ 的微分即得 $J(u)$，它在此点水平，且
$$
   G_U J(u)=0,\qquad
   \mathcal D(u)J(u)=I,\qquad R(U)=\mathcal D(u)^* f(u).              \tag{DR3}
$$
后两式按矩与能量微分而得，亦见 (ND7)。右端 $f$ 可由 (EA4) 的相对坐标和直接逐点计算。

记 $J_i$ 为一个格点的两列，沿水平速度 $Jv$ 的列微分为 $\dot J_i[v]$。若换随时间变化的代表，取相应的协变时间微分，即从标量分量减去无穷小移相。则有
$$
 \begin{split}
 |J_i(x)|&\le C e^{-c|x-X_i|},\\
 |\dot J_i[v] (x)|&\le C\sum_j e^{-c(|x-X_i|+|x-X_j|)} |v_j|.
 \end{split}                                                         \tag{DR4}
$$
对所有预给固定阶的空间协变导数也成立。第一式由带矩逆，第二式先对固定切片内的二次微分用 (ND7) 后的权证明。将一般位置的微分再投影到 $G_{U(u+h)}=0$ 时，需解
$$
    (-\Delta+|P_{U(u+h)}|^2)\chi=G_{U(u+h)}\partial_{h_i}U .
$$
在 $h=0$ 右端零，其微分为两列的局部乘积及 $G_U$ 作用于二次微分。标量逆也有小指数权界，即得 (DR4)。此说明避免把固定背景切片内的一切导数都视为水平。对 $\mathcal D(u)^*$ 的位置微分同样有第二式，因列支在对应核盘，只有显式移心、场导数和可逆二阶矩阵的导数。

令 $M(u)=J(u)^*J(u)$。每个核盘内与单核的截断平移比较，如 (AC8) 的证明，得
$$
 |M(u)_{ij}-\gamma(s) I\mathbf1_{i=j}|
                 \le C e^{-ca}e^{-c|i-j|}.
$$
$M(u)$ 及其逆因而在全部 $\ell^p$ 上一致有界，逆有相同类型的核界。更有
$$
    |[(M(u)-M(0))v]_i|
        \le (P|\nabla_d u|)_i(P|v|)_i ,                              \tag{DR5}
$$
逆矩阵之差也有同一界。记号 $P$ 沿用 (ND8)。确导数 $\partial_k M(u)_{ij}$ 由 (DR4) 有 $Ce^{-c(|i-j|+|i-k|)}$ 界。共同平移不改变此 Gram 矩阵，故在该行可对导数方向减去 $u_i$。为将此应用于无界位移，先把 $u$ 的两个分量各自截断于 $[-R,R]$，这不增加单边差。按线段积分并用格点路径得 (DR5)，再令 $R\to\infty$。对每个固定有限邻域，组最终一致，(DA4) 的指数局部性及其导数或 (DR4) 的带矩问题局部极限给所需收敛，外尾绝对一致。逆的结论由逆差恒等式及放宽卷积指数。以下对刚体不变的局部系数亦可用相同截断。

记 $L_u=E_s''(U)+\mathscr D_U G_U$。存在一致强制性
$$
           \langle L_u w,w\rangle\ge c\|w\|_{H^1}^2,\qquad J^*w=0 .    \tag{DR6}
$$
确在各核盘的平方分割上，单核平移正交补有隙。将单核的截断平移与 $J_i$ 替换，误差在 $\ell^2$ 配对范数中至多 $C(e^{-cR}+e^{-ca})\|w\|_2$，这里 $R$ 是固定大核盘半径，由 (DR4) 及单核比较按行列和控制。外域和截断误差同 (AC4)。先取 $R$ 大再取格距大即可。这一步没有依赖背景本身驻定。

对初值的重定心，在 $V=g_\chi^{-1}(U(u+h)+w)$ 中要求 $G_{U(u+h)}w=0$ 与 $J(u+h)^*w=0$。以 $G_{U(u)}$ 固定切片取附近 $U(u+h)$。零场差下对 $\chi,h$ 的方程微分的非零块是 $-\Delta+|P_U|^2$ 与 $-M(u)$，分别在 $H^{m+1}\to H^{m-1}$ 及 $\ell^2\to\ell^2$ 一致可逆。各非线性导数由上述列界和局部乘法一致控制，故小解有 $O(\|V-U\|_{H^m})$ 的相应范数。重定心的增量在 $\ell^2$，而由 (AC8) 和下节的核界，$e^{-t\mathcal A}$ 从 $\ell^2$ 到 $\ell^\infty$ 的范数趋零。


##### 三　精确力在仿射背景上消失

仅使用 (ND8) 的二次界，在本章的能量空间会漏掉一个低频因子。我们使用另一条消去
$$
  |f_i(u)-(\mathcal L u)_i|
       \le C\kappa(P|\nabla_d u|)_i(P|\nabla_d^2 u|)_i,\qquad
  |f_i(u)|\le C\kappa (P|\nabla_d^2u|)_i .                             \tag{DR7}
$$
确以 $i$ 出发的两条独立基边的一次差分为列，在该基上定义线性映射 $F_i$，作仿射比较位移 $p_j=u_i+F_i(j-i)$。任一仿射组都关于每个格点半转对称，故 $f(p)=0$，而相反位移对的抵消给 $\mathcal Lp=0$。沿 $p$ 至 $u$ 的线段求导，在第 $i$ 行得到
$$
   (f(u)-\mathcal L u)_i
          =\int_0^1 [\{f'(p+\sigma(u-p))-\mathcal L\}(u-p)]_i\,d\sigma .
$$
由 (EA4)，$f$ 的二阶导数块有 $C\kappa e^{-c(|j-i|+|k-i|)}$ 界。将花括号再沿从零起的线段积分，第一槽内的方向可减去常数 $u_i$。其到任一 $j$ 的差由格点路径沿途一次差分及 $F_i$ 控制。第二槽 $u_k-p_k$ 由同一路径中把每步的差分减去在 $i$ 的相应差分、再沿路径逐步相减给出，至多 $C(1+|k-i|)^2$ 项，都是距离 $i$ 至多 $C(1+|k-i|)$ 处的二次差分。选路径时仅用正负两基边，负向边要先向后平移一格，亦只多一次差分。所有多项式损失可由指数吸收。这些针对无界方向的微分可逐项在 (EA4) 的有限模板上作，绝对可和的距离矩给极限。对 $\mathcal L u$ 用 (ND8) 的第二式就得 (DR7)。另由 (EA4) 有 $\|f'(u)\|_{2\to2}\le C\kappa$。

记 $\mathcal A=M(0)^{-1}\mathcal L$，其半群有 (ND5) 第一式及 (ND6) 的相同界。确每个频率以 $M(0;\theta)^{1/2}$ 共轭后，符号为实对称非负，具有 (AC2) 的上下界、偶性和相同的归一化导数界。共轭与逆均具有任意阶的一致频率微分界。核有一阶以上距离矩，故能作用于任意至多线性增长的位移，并保持常数。特别
$$
       \|\nabla_d e^{-t\mathcal A}u^0\|_2\to0 .
$$
此外 $e^{-t\mathcal A}u^0-u^0\in\ell^2$ 对每个有限 $t$ 成立，因为 $\mathcal A u^0\in\ell^2$。格点生成元的型满足
$$
         \Re\langle \nabla_d u,\mathcal A\nabla_d u\rangle
                                    \ge c\kappa H^2 .                 \tag{DR8}
$$
在这里直接用 (AC8) 给出的 $M^{-1}=\gamma^{-1} I+O(e^{-ca})$ 和 (AC2) 的离散型估计，扰动乘上 $\mathcal L$ 仍有 $\kappa q$ 因子，可在标准二范数中吸收。


##### 四　时间切片方程

令 $v=\dot u$，$J=J(u)$。取相对时间规范使 $\partial_t U=Jv+\mathscr D_U\phi$。这总可以局部做到。确在一张固定切片图上取 $U(u)$，其时间导数减去水平投影就是 $\mathscr D_U\phi$，$\phi$ 由标量带隙逆求出且 $\|\phi\|_{H^{m+1}}\le C\|v\|_2$。记 $\nabla_t$ 在标量场差上为 $\partial_t-\mathrm i\phi$，在一形式差上为普通 $\partial_t$。真实时间势为 $\phi+\Phi$。写 $G=G_U$，$\mathscr I_w\chi=(\mathrm i w_P\chi,0)$，$G'_w=\mathscr I_w^*$，并记
$$
   N=R(U+w)-R(U)-E_s''(U)w .
$$
它满足 $\|N\|_{H^{m-1}}\le C Y^2$。我们求解
$$
 \nabla_t w=-R(U)-L_u w-N+\mathscr D_{U+w}\Phi-Jv .                   \tag{DR9}
$$
所加的 $-\mathscr D_U G w$ 在目标切片为零，保证方程强抛物。

对 $Gw=0$、$J^* w=0$ 分别微分得到
$$
 \begin{aligned}
 G\mathscr D_{U+w}\Phi
     &=-G'_w R(U+w)-G'_{Jv}w,\\
 M(u)v&=-f(u)-J^*E_s''(U)w-J^* N+
                   J^*\mathscr I_w\Phi+(\dot J[v])^*w .
 \end{aligned}                                                       \tag{DR10}
$$
第一式用 $G_{U+w} R(U+w)=0$，第二式用 $J^*R(U)=f(u)$。即使先在切片外按这两式求解，(DR9) 也给
$\partial_t(Gw)=-G\mathscr D_U(Gw)$、$\partial_t(J^*w)=0$，
故初始约束保持。$\dot J$ 在本章始终指 (DR4) 的协变列导数，不在位置方程中遗漏相位微分。

关键是 $J^*E_s''w$ 中有一个 $\kappa$。对 (DR3) 的最后一式沿水平曲线微分再取伴随，得到
$$
       J^*E_s''(U)w=f'(u)\mathcal D(u)w+\mathcal C(w,f),\qquad
 \langle\mathcal C(w,f),z\rangle=\langle w,
                      (\nabla_z\mathcal D^*) f\rangle .               \tag{DR11}
$$
这里 $f'$ 对称，$\nabla_z$ 用水平微分。其余项由 (DR4) 型列界满足
$\|\mathcal C(w,f)\|_1\le C Y\|f\|_2$。
例如把固定盘上 $w$ 的局部二范数列与 $f$ 逐项相乘，以离散指数核作卷积，再用 Cauchy 不等式。相同列界给 $\|(\dot J[v])^*w\|_1\le C Y\|v\|_2$，而 $\|J^* N\|_1\le CY^2$，最后一界按单位盘的 Sobolev 范数平方和控制。

由 (DR7) 及 $\|f'\|\le C\kappa$，(DR10) 的第一式是小扰动的标量强制问题，第二式有 $M(u)$ 的一致逆。具体有
$$
 \begin{split}
 \|\Phi\|_{H^m}&\le C Y(\kappa H+Y+\|v\|_2),\\
 \|v\|_2&\le C(\kappa H+\kappa Y+Y^2+Y\|\Phi\|_{H^m}+Y\|v\|_2).
 \end{split}
$$
确 $G'_w$ 只乘以 $w_P$，用 $R(U+w)$ 的 $H^{m-2}$ 范数。对小 $Y$ 这是可逆的块方程，先解 $\Phi$ 代入第二式，其线性修正可由 Neumann 级数吸收。于是
$$
 \begin{split}
 \|v\|_2&\le C(\kappa H+\kappa Y+Y^2),\qquad
 \|\Phi\|_{H^m}\le C Y(\kappa H+Y),\\
 \|v+\mathcal A u\|_2&\le C(\kappa A H+\kappa Y+Y^2) .                \tag{DR12}
 \end{split}
$$
末式使用 (DR5) 及 (DR7)，且 $H\le C A$。

**局部存在。** 以当前初始背景的固定切片图取未知量 $u-u_{\rm start}\in\ell^2$ 和 $w\in H^m$，相对位移小的球上 (DR10) 的解是局部 Lipschitz 映射到 $\ell^2\oplus H^m$。这是由前述光滑带矩方程、(EA4) 及带小扰动的逆得到的。$L_u-L_{u_{\rm start}}$ 至多一阶，系数随位移在一致局部各固定阶中 Lipschitz，$\mathscr D_{U+w}\Phi$ 只用一次空间微分，其余局部项均到 $H^{m-1}$。以固定的 $L_{u_{\rm start}}$ 加正常数为线性部分，按 (ND5) 的二范数短时平滑估计，取积分方程作压缩即得局部解。常数在小量范围内一致。正时刻的高阶光滑由同一热方程估计逐步提高，位置列和乘子列作用在任意高阶固定局部空间均有界。因 $Gw$ 方程的二范数能量唯一性及 (DR10) 的第二式，约束保持。换图只需一个共同光滑规范，列及时间微分按等变性转换，所以得到所述切片意义的唯一性和拼接。以上也容许从正时刻作下面的能量估计，再用初值连续性趋回零。


##### 五　耗散

以 $\nabla_d u$ 和位置方程的一次差分配对。由 (DR8)、(DR12) 和离散分部，
$$
       \tfrac12(A^2)'\le -c\kappa H^2+
                             C H(\kappa A H+\kappa Y+Y^2).            \tag{DR13}
$$
为保留 $Y$ 的一致耗散，取协变空间导数定义的 $m$ 阶平方范数，加一个充分大但固定的零阶平方范数，记为 $Y_*^2\asymp Y^2$。以下证明
$$
       (Y_*^2)'\le -c\|w\|_{H^{m+1}}^2+C\kappa^2 H^2 .                \tag{DR14}
$$
在零阶配对中，(DR6) 给一致 $H^1$ 强制性。$\mathscr D_U\Phi$ 和 $Jv$ 的配对为零。$\mathscr I_w\Phi$ 和 $N$ 至多贡献 $C(Y+\|\Phi\|_{H^m})\|w\|_{H^1}^2$，因非线性至多含一个场的一阶微分，另一因子由小的一致范数控制。$R(U)$ 的项用 (DR3)、(DR7) 及 Young 不等式，花费小部分强制性和 $C\kappa^2 H^2$。

高阶配对的主项为负的 $m+1$ 阶导数平方。交换空间导数只引入曲率及其导数，交换时间导数和 $D_{A,j}$ 只引入 $-\mathrm i (Jv)_{A,j}$，后一项所有所需导数至多 $C\|v\|_2$。因此系数与交换项用任意小部分最高阶平方及 $C Y^2$ 控制，此处 $\|v\|_2$ 一致有界。将一次导数分部到测试场，(DR9) 的其余源项用 $H^{m-1}$ 范数即可，故再花费小部分最高阶平方及 $C(\kappa^2H^2+Y^2)$。在 $Y^2\le\delta\|w\|_{H^{m+1}}^2+C_\delta\|w\|_2^2$ 中取小 $\delta$，该插值由统一单位盘分割给出。最后加足够大倍零阶不等式，即得 (DR14)。

对 (DR13) 的 $H Y^2$ 用 $H\le C A$，对 $\kappa HY$ 用小部分 $\kappa H^2$ 及 $C\kappa Y^2$。合并 (DR14)，先取格距大保证 $\kappa$ 小，再取 $A,Y$ 小，得到
$$
       (A^2+Y_*^2)'\le-c\big(\kappa H^2+\|w\|_{H^{m+1}}^2\big).        \tag{DR15}
$$
这就保证 (DR1) 出发的解全部时间不离开小量范围。位置增量在有限时间由 (DR12) 控制，不会阻碍局部延拓。由 (DR14) 的指数卷积还得 $Y(t)\to0$。注意初始横向误差不必压低到 $\sqrt\kappa$ 量级。

##### 六　相位渐近的关键分解

由于 $\ell^2\to\ell^\infty$ 的线性核仅衰减为时间负二分之一次，直接对 (DR12) 用时间二范数会遇到对数发散。为此分离一个二次差分源，写
$$
 \dot u+\mathcal A u=-M(0)^{-1}\mathcal L\, \mathcal D(u)w
                               +F_1+F_{4/3}.                           \tag{DR16}
$$
实际的两个源满足
$$
 \|F_1\|_1\le C(Y^2+\kappa H Y),\qquad
 \|F_{4/3}\|_{4/3}\le C\kappa A (H+Y).                                \tag{DR17}
$$
前者时间可积，后者时间平方可积，均有空间二范数意义。具体按 (DR10) 和 (DR11)，把 $\mathcal C(w,f)$、$J^* N$、$J^*\mathscr I_w\Phi$、$(\dot J[v])^*w$ 乘 $M(u)^{-1}$ 后归入 $F_1$，由列界和 (DR12) 即得。$M(u)^{-1}f(u)-M(0)^{-1}\mathcal L u$ 用 (DR5)、(DR7)，一次差分卷积取四范数，二次差分取二范数。余下仅须用
$$
 \|(M(u)^{-1} f'(u)-M(0)^{-1}\mathcal L)z\|_{4/3}
                                 \le C\kappa A\|z\|_2 .
$$
这由 (DR5) 及 (EA4) 沿位移线段对 Hessian 积分得到，和 (DR7) 同样只在一个槽作一次差分，另一槽取 $z$ 本身就足够。给 $z=\mathcal D(u)w$ 即得 (DR16)–(DR17)。


置 $T=1+\kappa t$。由 (ND5) 同一频率分解，
$$
 \|e^{-t\mathcal A}\mathcal A\|_{2\to\infty}\le C\kappa T^{-3/2},
 \quad \|e^{-t\mathcal A}\|_{4/3\to\infty}\le C T^{-3/4},
 \quad \|e^{-t\mathcal A}\|_{1\to\infty}\le C T^{-1}.                 \tag{DR18}
$$
第一式多出的符号在频率原点二阶为零，按频率二范数积分即可。$\mathcal D(u)w$ 在时间和格点的乘积测度下平方可积。故 (DR16) 的 Duhamel 项在 $\ell^\infty$ 趋零。确前两个核在时间平方可积，最后一项用 $F_1$ 的时间可积性。三项均可先切去源的晚时尾部，所余在固定时间区间上的积分随终时趋零。

再记 (DR16) 右端合并为 $S$，则 $\int_0^\infty\|S\|_2^2\,dt<\infty$，因 (DR17) 的第一项还一致有界。以 $t_0$ 为新初时，零初值在该源下的解 $z$ 满足
$$
 \sup_{t\ge t_0}\|\nabla_d z(t)\|_2^2
              \le C\kappa^{-1}\int_{t_0}^\infty\|S\|_2^2\,dt .
$$
这是 (DR8) 与离散分部的结果。先固定 $t_0$，齐次部分的应变由 Fourier 支配收敛趋零，再取 $t_0\to\infty$ 即得 (DR2)。

##### 七　时间相位与增长极限

写 $K_t$ 为 $e^{-t\mathcal A}$ 的二阶矩阵值卷积核。由第三节及 (ND6)，
$$
 \sum_i K_t(i)=I,\qquad
 \|K_t(i)\|\le C_N T^{-1}(1+|i|/\sqrt T)^{-N}.                         \tag{DR19}
$$
定义
$$
       z(t)=\sum_j K_t(-j)u_j^0,\qquad
       \mathbb T_a=\mathbb R^2/(a\Lambda).
$$
**结论。** 在任一固定空间窗内，真实场在局部规范下与平移 $z(t)$ 的静态三角场之差趋于零。时间趋于无穷时模规范的 $H^m_{\rm loc}$ 聚点恰由 $z(t)\bmod a\Lambda$ 的聚点给出，相位可从每胞的单零点读出。可能的相位聚点集恰为 $\mathbb T_a$ 的所有非空紧连通子集。任给上述集合，初值可取为 $w^0=0$ 且应变二范数任意小。

先证对任何 (DR1) 初值有
$$
   \sup_i |u_i(t)-u_i^0|=o(\sqrt{\log(2+T)}).                          \tag{DR20}
$$
对有限应变二范数的格函数 $g$ 有
$$
 \sup_i|g_{i+r}-g_i|\le C\|\nabla_d g\|_2\sqrt{\log(2+|r|)}.
$$
确由差分的相容关系，其 Fourier 变换必有形式 $(e^{\mathrm i\theta\cdot e}-1)b(\theta)$，对每条边方向 $e$ 取同一 $b$，且 $q^{1/2} b\in L^2$。沿有限路径相加，从 $i$ 到 $i+r$ 的差为频率乘子 $e^{\mathrm i\theta\cdot r}-1$ 作用于 $b$ 后的 Fourier 系数。用 Cauchy 不等式并在半径 $(1+|r|)^{-1}$ 内外估计 $\int |e^{\mathrm i\theta\cdot r}-1|^2/q$ 即得。这里的大 $O$ 可改为小 $o$，因为先割掉原点小盘后该上界与 $r$ 无关，而盘内 $q^{1/2}b$ 的二范数可任意小。由 (DR19) 分距离壳加和，有
$\sup_i |(K_t*g)_i-g_i|=o(\sqrt{\log(2+T)})$。
应用于 $u^0$，再用 (DR2) 即得 (DR20)。

取 $j(t)\in\Lambda$ 使 $aj(t)+z(t)$ 留在有界原胞中，故 $|j(t)|=O(1+\sqrt{\log(2+T)})$。由 (DR19) 和初始应变估计，
$$
 \|\nabla_d(K_t*u^0)\|_\infty\le CT^{-1/2}\|\nabla_d u^0\|_2 .
$$
这和 (DR2) 表明对任意固定 $R$，
$$
       \sup_{|k|\le R}|u_{j(t)+k}(t)-z(t)|\longrightarrow0 .          \tag{DR21}
$$
用 $j(t)$ 重新编号，核群互距下界为 $(a-C\eta)|i-i'|$，因此局部窗口不会接收到远端遗漏的核。按 (DA4) 的局部性，先在固定大盘中比较中心，后把盘外指数尾界趋零，得到约束场与所给平移场的局部收敛。亦可先用 (DR15) 的应变一致小界，只在大盘内用 (DR4) 控制位移影响，盘外沿对齐后的线段以线性增长乘指数尾求和。最后 $Y\to0$，故真实场在每个固定窗适当选择共同规范后差在 $H^m$ 中趋零，特别在 $C^1$ 中趋零。静态三角场的单零点位于每个标号中心，由半转对称及 (MR) 中的单核论证可见，两个非同余平移不能规范等价。$z(t)$ 连续，其在紧环面上的聚点集是连通紧尾闭包的递降交，非空且连通。


反过来，给定非空紧连通子集 $B\subset\mathbb T_a$，取一条速度至多一的折线路径，使正向聚点集恰为 $B$。作法是依次访问 $B$ 的 $1/n$ 有限网，各段用 $B$ 内步长至多 $1/n$ 的有限链连接，段间从上一终点出发，链点间走短测地线。这样的链因可达等价类在 $B$ 中相对开闭而存在。每轮至少停留一单位时间。该路径不要求处处在 $B$ 中，离 $B$ 的距离趋零就已足够。取其连续提升 $\zeta:[0,\infty)\to\mathbb R^2$。令
$$
      u_i^0=\zeta(\varepsilon\log\log(e^e+|i|)),\qquad w^0=0 .
$$
一次差分由 $C\varepsilon/((e^e+|i|)\log(e^e+|i|))$ 控制，故 $A(0)\le C\varepsilon$，而且
$$
        z(t)-\zeta(\varepsilon\log\log(e^e+\sqrt T))\to0 .             \tag{DR22}
$$
确在 $|j|< T^{1/4}$，(DR19) 给差的总贡献至多 $CT^{-1/2}(1+\log\log(e^e+T))$。从 $T^{1/4}$ 至 $\delta\sqrt T$，两自变量之差一致有界，贡献至多 $C\delta^2$。在 $[\delta\sqrt T,\delta^{-1}\sqrt T]$ 差一致趋于零，外侧由 $C(1+\log(1+|j|/\sqrt T))$ 和 (DR19) 使贡献在 $\delta\downarrow0$ 时一致趋零。用了 $\sum K_t=I$，无须矩阵核保正。由 (DR22) 及时间参数连续无界，得所需全部聚点。特别，即使只在短线段上来回运动也可不收敛。此现象已出现在有界且始终任意小的初始位移中。

最后 (DR20) 的对数幂不能减小。取 $u_i^0=\varepsilon e_1(\log(e^e+|i|))^\alpha$，$0<\alpha<1/2$。其应变按 $\int^\infty r^{-1}(\log r)^{2\alpha-2}\,dr$ 可和。将卷积除以 $\varepsilon(\log(e^e+\sqrt T))^\alpha$，同样的内外分区或支配收敛给极限 $e_1$，故原点标号的位移增长可达到任意低于 $1/2$ 的正对数幂。此处用连续跟随的标号，实际局部晶格只看模 $a\Lambda$ 的相位。

#### 从磁热流到有限应变非线性弹性方程

##### 一　两个同时放大的量

前面两种稳定性定理分别限制全域场差或总应变。这里让总应变二范数达到晶格线尺度的量级，位移与波长同时增大。问题是在扩散时间上，真实磁热流会否遵循 (EA13) 的非线性弹性动力学。仅作静态 $\Gamma$ 收敛不能回答这一点。

取 (EA12) 的 $h=1/N$，标号按 $\Lambda/N\Lambda$ 计，物理环面为 $\mathbb R^2/(aN\Lambda)$，总磁通 $2\pi N^2$。$h$ 在本章是小网格参数。令 $p$ 为参考环面 $\Omega$ 上的二维向量值函数，不强制其均值为零。每个固定梯度上界 $M_0$ 下，取 (AC1) 的两种窗口之一，$a$ 充分大，依赖于 $M_0$。对 $F=aI+G$，$|G|\le M_0+2$，定义
$$
 \begin{split}
 \mathsf m_a(G)_{kl}
 &=\int_{Q_F}\left\{\Re(\overline{D_{A,k}P}D_{A,l}P)+B^2\delta_{kl}\right\},\\
 \mathsf m_a(\nabla p)\,\partial_\tau p
     &=\operatorname{div}D\Psi_a(\nabla p),\qquad
                \tau=\kappa h^2 t.                                   \tag{CB1}
 \end{split}
$$
第一行取 $U_s[F\Lambda]$ 及其一个原胞，第二行散度对参考坐标，$\Psi_a$ 用 (EA11) 的无压写法。特别是质量张量按局部应变取值。以下 $D$ 单独作用在格函数上表三条边差，$\nabla$ 留给连续导数。

**定理。** 设 (CB1) 在 $0\le\tau\le T_*$ 有光滑解，梯度至多 $M_0$。在该时间窗内定义
$$
   \bar u_i(t)=h^{-1}p(hi,\kappa h^2t),\qquad V(0)=U(\bar u(0)).
$$
则从此精确约束场出发的原方程 (H1)，对充分小的 $h$ 有如下逼近。用 (DR1) 的移动切片写 $V=U(u)+w$，置 $e=u-\bar u$。有
$$
 \begin{split}
 \sup_{0\le t\le T_*/(\kappa h^2)}
 \left(\|De(t)\|_2+h\|e(t)\|_2\right)&\le C h,\\
 \sup_{i,t}|e_i(t)|&\le C h\sqrt{1+|\log h|},\\
 \sup_t\left(\|w(t)\|_{H^m_{\rm ul}}+h\|w(t)\|_{H^m}\right)&\le C\kappa h.
                                                                         \tag{CB2}
 \end{split}
$$
$\ell^2,H^m$ 都取一整个超胞的未归一化范数，$m\ge3$ 为固定整数。$H^m_{\rm ul}$ 取单位盘局部范数的上确界。常数允许依赖 $m,T_*$ 及 $p$ 的固定有限阶光滑界，除此按 (AC1) 一致。光滑界可取空间至六阶、时间至二阶及其混合导数。欧氏矩阵范数与基边差给出的界相互转换时允许增大格距下限。


故标号的**未缩放**位置误差一致趋零。真实零点相对于 $(ai+\bar u_i)$ 也有此精度。对 $h u$ 作分片仿射插值，它与 $p$ 的同节点插值相差 $O(h^2)$，在全时间窗的一阶 Sobolev 范数中成立。零时刻没有附加的法向校正。若再令 $a\to\infty$，宏观方程变为
$$
       \gamma(s)\,\partial_\tau p
           =\sum_{\ell\in\mathcal C}\ell\,\partial_\ell
                           \big(1-\exp(-\ell\cdot\partial_\ell p)\big), \tag{CB3}
$$
其中 $\partial_\ell=\ell\cdot\nabla$。若 $s$ 也变化，对固定极限取相应的 $\lim\gamma(s)$。将 (CB2) 中的参考解直接换成 (CB3) 的解时，需另计宏观方程的误差，不能把它不经缩放当成 $o(1)$ 的物理位移。

##### 二　精确质量

在均匀胞上有恒等式
$$
 \begin{split}
 \mathsf m_a(G)&=\sum_{j\in\Lambda} M(F)_{0j}\\
        &=(\gamma(s)+\Phi(F))I-D\Phi(F)F^T,\qquad F=aI+G,             \tag{CB4}\\
 \|\mathsf m_a-\gamma(s) I\|_{C^k(|G|\le M_0+2)}&\le C_k a\kappa .
 \end{split}
$$
此处 $M(F)$ 为 (DR5) 的 $J^*J$ 在仿射组的值。整组平移的水平导数是 (AC1) 的 $T_v$，由 (DR4) 绝对求和即得第一行。在固定丛上以线性变换 $x\mapsto(I+tH)x$ 送胞，联络按一形式变换。用 (WA2) 后带矩逆的固定胞论证，真实场对这一变形的一阶能量导数与搬运场相同。设 $\mathcal W=\gamma+\Phi(F)$。一阶面积因子给 $\mathcal W\operatorname{tr}H$，逆度量给 $-\int_{Q_F}\Re(\overline{D_{A,k}P}D_{A,l}P)H_{kl}$，二形式的平方另给 $-\int_{Q_F} B^2\operatorname{tr}H$，其中重复指标求和。与 $D\Phi(F):HF$ 比较即得第二行。导数估计由 (EA4) 和最近邻的导数界得到。各向同性时这就是 $\mathsf m_a(0)=2\pi h_{\rm ext}I$，其中 $h_{\rm ext}$ 按 (WA1) 取。


##### 三　移动背景上的局部微分

以下在 $\|Du\|_\infty\le M_1$ 的集合中工作，$M_1$ 是足以容纳采样组、附近的小应变扰动及各点仿射比较的固定常数。所有用到的 (DR3)–(DR6)、(DR9)–(DR11) 在这里成立。分离距离至少 $a-CM_1$，原证明不要求 $u$ 的二范数小。超胞取周期延拓，各列按周期求和。特别地，记
$$
 Q=1-JM^{-1}J^*,\qquad
 \mathcal H= Q L_u Q + (1-Q),\qquad L_u=E_s''(U)+\mathscr D_U G_U .
$$
$Q$ 只去掉平移列。$\mathcal H$ 自伴，有一致正隙，型强制于 $H^1$，由 (DR6) 及 $1-Q$ 的各阶平滑界即得。

**局部性引理。** 场范数可以按单位盘的有界重叠分割成块，阵列范数按标号成块。以下用到的算子和固定有限阶导数具有如下界。

* 输入和输出的块中心若为 $x,y$，位置微分的标号为 $j_1,\ldots,j_r$，作用在单位方向上，则块范数由
$$
 C\exp\left[-c\Big(|x-y|+\sum_{\ell=1}^r |x-X_{j_\ell}|\Big)\right]       \tag{CB5}
$$
控制。标号块的物理位置取 $X_i$。多槽算子对每个输入块多一个相应距离。超胞上按所有提升加和。
* (CB5) 适用于 $J,\mathcal D$ 及其伴随、$M^{\pm1},Q$、带隙标量逆 $(G_U\mathscr D_U)^{-1}$，也适用于 $e^{-t\mathcal H}Q$，后者另有 $C e^{-ct}$ 因子。空间阶数按 (DR4) 取，标量逆增两阶，热算子同阶。下文热积分的输入都是各阶光滑局部源。
* 对于 $f/\kappa$ 或其导数，距离用标号距离。与上两项组合时，在每个场输出仍有到最近核的物理指数尾，在余下格点求和中用标号距离。
* 导数在标量场上取水平变化的协变微分，在一形式场差及数值函数上取普通微分。例如 $\nabla_v W$ 是以位置速度 $v$ 使 $U$ 水平移动时 $W$ 的变化，恰与 (DR9) 的 $\nabla_t$ 相配。


证明先在平面上作。列界的高阶版本按 (DR4) 的固定切片带矩方程归纳。未微分的带矩逆在小指数权上有界，权可取到任意给定块的光滑化距离。固定切片的各次方程右端是显式移心项和低阶位置导数的局部积。每个位置指标必须出现在其中一个因子中，故指数相乘控制该点到所有这些指标的距离和。应用带矩逆，按单位盘分块卷积，再以三角不等式减小指数，即得下一阶。高阶水平修正只增加对标量带隙方程的同类微分。在固定切片图内，位置联络系数是 $(G_U\mathscr D_U)^{-1}G_U \partial_j U$，其导数由相同归纳给界。迭代按给定次序，不必交换两个协变微分。于是 $J,\mathcal D,M$ 均有 (CB5)。$M$ 的非对角元有物理距离指数界，乘小距离权仍指数小于格距，故按固定对角块求 Neumann 级数即给其逆。导数用逆差公式。$\mathcal H$ 与 $L_u$ 之差为具有同样界的平滑算子，因为投影的两端都是局部光滑列。

对于热算子，乘光滑指数权 $e^{\epsilon d}$ 共轭，$d$ 取到一个块的平滑距离，正阶导数一致有界，可先截平。共轭所生的差从 $H^1$ 到二范数为 $O(\epsilon)$，平滑项按 (CB5) 的核差估计。由正隙吸收，得二范数指数衰减。未共轭算子在固定阶的短时同阶界及增一阶的 $C t^{-1/2}$ 界由谱定理和椭圆估计。共轭后在零到一时间上用 Duhamel 与上述一阶扰动，卷积核 $C t^{-1/2}$ 可在短区间吸收。迭代固定次数得到时一的二范数到各阶平滑，从而同阶有指数衰减，去权给块界。对位置取导数时，热积分每次插入 $\mathcal H$ 的正阶位置导数，至多一阶空间算子，因为主部固定。其系数有相应指标的指数界。按时间先后让前一段热算子增一阶，所得单纯形积分只含可积的长度负二分之一次幂，卷积后仍指数衰减。按空间块作卷积即得 (CB5)。这里可先在固定背景切片求导，再加上位置联络在输入输出端的作用。对无限背景先作有限组位置变化，该证明只用有限阶导数，常数与组的大小无关。


在纯格点部分使用 (EA4)。作复合时，从场输出 $x$ 循最后一段物理核回溯到某个格点，留出一半指数作 $e^{-c\operatorname{dist}(x,X)}$，其余用 $|X_i-X_j|\ge c a |i-j|$ 转到标号。特别在 $X_i$ 的 Voronoi 区域上，若输入经标号核作用于数列 $z$，所得单位盘输出有
$$
         C e^{-c|x-X_i|}(P|z|)_i,\qquad
           (Pz)_i=C\sum_j e^{-c|i-j|}z_j .                            \tag{CB6}
$$
因为 $|X_i-X_j|\le2|x-X_j|$，在胞缘的有界盘重叠只改变常数。对导数的每个槽可多放一个 $P$，指数和常数容许按固定次复合改变。无输入而含 $f/\kappa$ 的项可先把它估成有界数列。周期提升后的和收敛，给超胞上的同一结论。确带矩解和标量逆由唯一性与周期延拓相容，热核对周期输入的和解同一周期初值问题，由超胞唯一性一致。这样 (CB6) 的全域二范数只花费格点二范数，不会多出原胞直径的因子。

**仿射比较规则。** 以下会多次用到两个推论。称一个格点输出或场截面 $Z$ 具有尺度 $d$，意指其本身和所需各阶位置导数有 (CB5)–(CB6) 型界乘 $d$，其中格点输出仅用 $P$。若对每个仿射组都为零，则在平滑采样组 $\bar u$ 上有 $O(dh)$ 的逐点界，场截面另带 (CB6) 的尾。确在每个 $i$ 取
$$
             p^i_j=\bar u_i+\nabla p(hi,\tau)(j-i)
$$
作仿射基准，输入差为 $O(h|j-i|^2)$。沿线段求协变导数，中心 $i$ 不动，(CB5) 中到其余中心的权在固定 $i$ 附近可按 (CB6) 控制。即使输出盘在原胞边上，沿途其他中心至该盘的距离也保留原距离的固定倍数减一常数。确相对位移变化为 $O(|j-i|)$，而初始距离至少 $ca|j-i|-O(1)$。对任意预给多项式增长方向，上面各式可由有限截断取极限，详见下段。


具体而言，两条无界位移之间的插值可先只在 $i$ 附近作，在 $R$ 到 $2R$ 之间以梯度 $O(R^{-1})$ 的函数截断。因在 $i$ 对齐、增长至多线性，边差界仅乘固定数。比较半径 $R$ 和 $2R$ 时，所有带外圈指标的导数贡献至多多项式乘 $e^{-cR}$，故在固定盘的水平提升下局部 Cauchy，极限由局部唯一性和算子的指数局部性识别。对热积分也可先截时间，再用同一权界控制尾。对纯微分方向只需在有界截断下求导再按 (CB5) 取极限。故下列 Taylor 展开对仿射背景也合法。

仍设 $Z$ 在各仿射组为零，具有上述尺度与有限截断极限性质。对共同平移不变的格输出，或共同平移协变的场输出，另有
$$
 \left\|\frac{Z(u)-Z(\bar u)}d\right\|_2
           \le C(\|D^2e\|_2+h\|De\|_2),\qquad e=u-\bar u.             \tag{CB7}
$$
这里场的差在各个 $i$ 分别对齐中心后比较，范数取各胞中 (CB6) 型局部估计的平方和；我们只用它估计 $Z(u)$ 的大小。为精确说明，先改变仿射梯度，取 $i$ 处两基边的 $e$ 差定义线性映射 $E_i$。从 $\bar u$ 变成 $\bar u+E_i(j-i)$ 的过程中，在每个中间组把导数同 $p^i+\sigma E_i(j-i)$ 处的导数比较。后一导数沿此仿射方向为零。由二次导数的距离矩，前者有 $Cdh|E_i|$ 界。再加上 $e_j-e_i-E_i(j-i)$，按 (DR7) 的格点路径估为 $Cd(P|D^2 e|)_i$。场情形保留单位盘的指数尾及固定阶局部范数，沿线段取水平标架；比较导数是对具有相同位置方向的截面再取一次协变导数，仿射参照的零值与标架无关。标准协变 Sobolev 范数的改变由沿途 $J$ 的联络分量控制，局部代价至多多项式，亦可在以 $i$ 为最近中心的盘上用 (DR4) 得一致界。最后还原中心的共同平移。此证明也表明，若 $Z(\bar u)=O(dh^3)$，则
$$
                       \|Z(u)\|_2\le C d(H+hA+h^2),
 \qquad H=\|D^2 e\|_2,\quad A=\|De\|_2 .                              \tag{CB8}
$$
上式场范数可取证明中所需的任意固定阶，对格点输出则是普通离散二范数。每次 $\ell^\infty$ 到 $\ell^2$ 的 $h^{-1}$ 损失来自 $N^2$ 个胞。


##### 四　仿射消去和三阶一致性

定义 $v_0(u)=-M(u)^{-1} f(u)$，尺度为 $\kappa$。有
$$
       v_0(\bar u)_i=\kappa h\,\partial_\tau p(hi,\tau)+O(\kappa h^3).
                                                                         \tag{CB9}
$$
在 $i$ 对齐中心，把采样增量写为
$$
          P_j(\epsilon)=\int_0^1\nabla p(x+r\epsilon j,\tau)j\,dr,
                      \qquad x=hi.
$$
在 $\epsilon=0$ 是仿射组，三次 $\epsilon$ 导数的各槽都只有多项式增长。因 $P_j(-\epsilon)=-P_{-j}(\epsilon)$，任一在空间半转连同标号反演下为向量的格输出，在原点的值是 $\epsilon$ 的奇函数。对 $v_0$，零阶项为零且二阶项为零，一阶项只需对 $f$ 求导。仿射背景的力线性化是 $\mathcal L_F$，输入 $D^2 p(x)[j,j]/2$。相反标号的抵消和 (EA3) 给
$$
   (f(P(\epsilon)))'_0(0)
          =-\operatorname{div}_x D\Phi(aI+\nabla p(x,\tau)).
$$
左端指先对 $\epsilon$ 微分再取零标号。确符号的二次项等于各卷积系数乘 $-(\theta\cdot j)^2/2$ 的和，(EA3) 的极化正给上式。对其余标号有同一结果，因输入平移只多一个仿射函数。因此 $M(F)^{-1}$ 作用于此常量给 $\mathsf m_a^{-1}$ 作用于它。代入 (CB1) 即得 (CB9)。同理，在所有标号 $j$ 有局部展开
$$
 v_0(P(\epsilon))_j=\kappa\{\epsilon V+\epsilon^2 L j+
                  O(\epsilon^3(1+|j|)^q)\} ,                         \tag{CB10}
$$
其中 $V=\partial_\tau p(x,\tau),\ L=\nabla\partial_\tau p(x,\tau)$，$q$ 为某个固定整数。只须将 (CB9) 的计算中心移到 $x+\epsilon j$。在场的局部展开中保留多项式权即可。


##### 五　随初始层共同演化的两项校正

仍用 (DR9)–(DR11) 的记号。以下 $\partial_t^0$ 表示固定配置，只对热核时间变量求导。对每个固定 $u$ 定义
$$
 \begin{split}
 B_1(u,t)&=-\int_0^t e^{-(t-r)\mathcal H}Q R(U)\,dr,\\
 \phi_2&=-(G_U\mathscr D_U)^{-1}
       \{G'_{B_1}(R(U)+E_s''(U)B_1)+G'_{Jv_0} B_1\},\\
 B_2(u,t)&=\int_0^t e^{-(t-r)\mathcal H}Q
       \{-N_2(B_1)+\mathscr D_U\phi_2-\nabla_{v_0}B_1\}(u,r)\,dr,\\
 B&=B_1+B_2 .                                                       \tag{CB11}
 \end{split}
$$
$N_2$ 是 $N$ 齐次二次项。这里 $B$ 暂为场差，非磁感应。两项校正均从零出发，$QB_j=B_j$。不要求 $G_U B_j=0$，实际解仍有 $G_U w=0$。由 (CB5)–(CB6)，$B_1$ 尺度为 $\kappa$，$B_2,\phi_2$ 尺度为 $\kappa^2$，所有常数对 $t\ge0$ 一致。它们在仿射组消失。在采样组上有更细的界
$$
       B_1=O(\kappa h),\quad \phi_2,B_2=O(\kappa^2 h^2),
           \qquad \nabla_{v_0} B_2=O(\kappa^3 h^3).                   \tag{CB12}
$$
本节的逐点场界始终包含单位盘上所需各固定阶范数和到最近中心的指数尾。

第一项由仿射消去。对 $\nabla_{v_0} B_1$，按 (CB10) 先取 $v_0$ 的常量首项。在仿射组 $B_1$ 为零，故此处沿任何共同平移的导数为零，输入替换损失 $O(h)$。剩余速度已有 $\kappa h^2$ 的距离矩界。故此项为 $O(\kappa^2 h^2)$，第二项估计随之成立。


最后对 (CB10) 中的一次标号多项式 $Lj$ 仍用仿射组上沿仿射变化导数为零，故只需处理共同平移方向。对任一协变场差截面 $Z$，沿共同平移 $c$ 的水平微分等于负的空间协变导数 $-D_{A,c}Z_P$ 及 $-\partial_c Z_A$，再加标量分量上的相位修正，修正系数由
$(G_U\mathscr D_U)^{-1} G_U T_c$
给出，符号随取向而定。确先把整组真实平移，加一个无穷小规范使背景导数为 (AC1) 的 $T_c$，再作水平投影即可。修正系数在一致局部各阶由 $C|c|$ 控制。故这一导数不损失 $B_2$ 的 $h^2$ 阶。乘速度首项，连同 (CB10) 的余项，得到 (CB12) 末式。

定义两个代入误差
$$
 \begin{split}
 Z_v={}&-f'(u)\mathcal D B-\mathcal C(B,f)
          -J^*N(B)+J^*\mathscr I_B\phi_2+(\dot J[v_0])^*B,\\
 Z_b={}&Q\left[-R(U)-L_u B-N(B)+\mathscr D_{U+B}\phi_2
                         -\partial_t^0 B-\nabla_{v_0}B\right].        \tag{CB13}
 \end{split}
$$
$Z_v$ 尺度为 $\kappa^2$，$Z_b$ 尺度为 $\kappa^3$。后者是因为由 (CB11) 精确约成
$$
      Z_b=Q\big[-N(B)+N_2(B_1)+\mathscr I_B\phi_2-\nabla_{v_0}B_2\big].
$$
于是 $Z_b(\bar u)=O(\kappa^3 h^3)$。对 $Z_v$，除第一项外均至少二次小。第一项在仿射背景的线性项是 $-f'(F)\,[\mathcal D B]'$，其中导数对 $\epsilon$ 求。内层导数是全格常量，因为 $\mathcal D B$ 是共同平移不变的格输出，仿射组上为零，二次多项式输入的平移只多仿射函数。外层恰消去常量。现在 $Z_v$ 的全部项都对半转按向量变换，二次项亦消失。故 $Z_v(\bar u)=O(\kappa^2 h^3)$。由 (CB8) 得
$$
       \|Z_v(u,t)\|_2+\kappa^{-1}\|Z_b(u,t)\|_{H^{m-1}}
                  \le C\kappa^2(H+hA+h^2).                           \tag{CB14}
$$
保留第二校正是为了使 $\nabla_{v_0}B_1$ 在移动坐标中的二阶贡献也被扣除。只解一个静态法向逆，初始层同样会留在误差中。


##### 六　真实解与校正的差

令
$$
    y=w-B(u,t),\quad Y=\|y\|_{H^m},\quad
    \delta v=v-v_0(u),\quad \delta\Phi=\Phi-\phi_2(u,t),
    \qquad S=H+hA+h^2 .
$$
在 $A+Y$ 足够小的区间内，$J^*y=0$，且有
$$
 \begin{split}
 \|\delta v\|_2 &\le C(\kappa^2 S+\kappa Y+Y^2),\\
 \|\delta\Phi\|_{H^m}
     &\le C\{\kappa^3 S+(\kappa+Y)(Y+\|\delta v\|_2)\}.              \tag{CB15}
 \end{split}
$$
为说明常数不带超胞大小，先将 (DR10) 第一式写成
$$
 (G_U\mathscr D_{U+w})\delta\Phi
  =-G'_w R(U+w)-G'_{Jv} w-(G_U\mathscr D_{U+w})\phi_2 .
$$
取 $w=B,\,v=v_0$ 时右端是尺度 $\kappa^3$ 的截面，因为 (CB11) 消去二次项。它在采样组上由 (CB12) 有 $O(\kappa^3 h^3)$ 界，在任意仿射组为零，故在 $H^{m-2}$ 中至多 $C\kappa^3 S$。其余项由一致局部乘法估计，在一个因子取全域范数，其余取单位盘上确界。$B,R(U),Jv_0$ 的后者均为 $O(\kappa)$。得第二式，使用标量带小扰动的正隙逆。同理在 (DR10) 第二式中用 (DR11)，代入 $B,v_0,\phi_2$ 后误差为 (CB14) 的 $Z_v$。差值贡献至多
$$
       C(\kappa+Y)(Y+\|\delta v\|_2+\|\delta\Phi\|_{H^m}),
$$
由 $J$ 的列界、$f'$ 的 $\kappa$ 界和上述乘法估计。以一致逆和小量吸收即得 (CB15)。


从 (DR9) 直接减 (CB13)，有
$$
 \begin{split}
 Q\nabla_t y={}&-Q L_u y+Z_b\\
 &+Q\{-N(B+y)+N(B)+\mathscr D_{U+w}\delta\Phi
                     +\mathscr I_y\phi_2-\nabla_{\delta v}B\}.
 \end{split}
$$
右端除 $-Q L_u y$ 外的 $H^{m-1}$ 范数至多
$C(\kappa^3 S+(\kappa+Y)Y)$，因为 $\nabla_{\delta v}B$ 从格点二范数到场范数有 $C\kappa$ 界。补回投影时
$$
      (1-Q)\nabla_t y=-J M^{-1}(\dot J[v])^* y
$$
的范数至多 $C\|v\|_\infty Y\le C(\kappa+Y)Y$。把主项换成 $-\mathcal H y$，按 (DR14) 的空间能量证明，有等价平方范数 $Y_*^2$ 使
$$
      (Y_*^2)'\le -c\|y\|_{H^{m+1}}^2+C\kappa^6 S^2 .                 \tag{CB16}
$$
确 $Q L_u Q-L_u$ 在高阶只增加一致有界的平滑项，零阶配对仍由 (DR6) 强制。时间与空间协变导数的交换只用 $Jv$ 在单位盘上的界。由于保留了 $Q$ 上的规范惩罚，完全不需要 $G_Uy$ 为零。

上述过程可从零初始 $e,y$ 出发。每个固定超胞上 (DR9)–(DR10) 的短时构造同于 (DR12) 后的论证，标量与速度块逆只用 $w$ 在一致局部空间小。特别在后续延拓中不须令整个超胞的 $\|w\|_{H^m}$ 小于与 $p$ 无关的阈值。对固定有限 $a,N$，若这些一致局部界、小应变误差及 $Y$ 维持，局部时间可以重新统一选取。切片变化允许在同一度 $N^2$ 线丛上使用任意平直联络差。


##### 七　相对梯度的不等式

从 (CB7)、(CB9)、(CB15)，
$$
 \begin{split}
 \dot e&=-\gamma^{-1}(f(u)-f(\bar u))+r,\\
 \|r\|_2&\le C\{\kappa h A+
         \kappa(e^{-ca}+\kappa)H+\kappa h^2+\kappa Y+Y^2\}.          \tag{CB17}
 \end{split}
$$
此处 $\gamma=\gamma(s)$。用到
$\|f(u)-f(\bar u)\|_2\le C\kappa(H+hA)$ 及
$\|(M(u)^{-1}-M(\bar u)^{-1}) f(\bar u)\|_2\le C\kappa h A$。
后者用 (DR5) 的线段证明和 $\|f(\bar u)\|_\infty\le C\kappa h$，前者在 (CB7) 中取 $Z=f$。另有 $\|M(u)^{-1}-\gamma^{-1}I\|\le C e^{-ca}$，来自单核比较。

对任一边 $l$，设 $u^\sigma=u+\sigma D_l u$，$\bar u^\sigma$ 同样定义。由平移指标的等变性，
$$
 D_l(f(u)-f(\bar u))=\int_0^1
       \left[f'(u^\sigma) D_l e+
           (f'(u^\sigma)-f'(\bar u^\sigma))D_l\bar u\right]d\sigma .
$$
与 $D_l e$ 配对，第一项由 (EA1) 给下界 $c\kappa\|D D_l e\|_2^2$。第二项绝对值至多
$$
 C\kappa\|D D_l e\|_2\|D e\|_2\|D D_l\bar u\|_\infty
                      \le C\kappa h A\|D D_l e\|_2 ,
$$
因为 (EA4) 的三次能量变分每个位置槽都可取格边差。对 $r$ 离散分部，由 (CB17) 得
$$
     (A^2)'\le -c\kappa H^2+
          C\kappa(h^2 A^2+h^4+Y^2)+C H Y^2.                          \tag{CB18}
$$


用 $H\le C A$，将 (CB16) 与 (CB18) 合并，记 $E=A^2+Y_*^2$，
$$
       E'+c(\kappa H^2+Y^2)\le C\kappa h^2 E+C\kappa h^4 .
$$
因 $E(0)=0$，在目标区间上
$$
       \sup E+\int(\kappa H^2+Y^2)\,dt\le C_{T_*}h^2 .               \tag{CB19}
$$
对充分小 $h$ 即闭合了全部先验小量。由 (CB16) 的指数卷积及 $S\le C h$ 进一步有 $\sup Y\le C\kappa^3 h$。代回 (CB17)，$\sup\|\dot e\|_2\le C\kappa h$，且 $\int \|\dot e\|_2^2dt\le C\kappa h^2$，后者用 $\sup Y^2\int Y^2$ 控制四次项。故 $\|e\|_2\le C$。零频率平均至多 $Ch$，其余由超胞 Fourier 展开及
$$
       N^{-2}\sum_{\theta\ne0}q(\theta)^{-1}\le C(1+\log N)
$$
得到 (CB2) 的位移上确界。最后由 (CB7)、(CB12) 及 $Y$ 的界得到 $w$ 的一致局部及超胞界。对连续插值用 (EA15) 及三角形上的范数等价即可。

真实零点的结论还需核对一件事。对于非仿射组，$U(u)$ 的零点不必正好等于给定矩中心。但本节有 $\|D^2u\|_\infty\le Ch$。在每个核处取局部仿射组，用 (DR4) 及 (DR7) 的二次差分路径证明，固定核盘上的场与该仿射组的差在适当规范中为 $O(h)$。仿射组的零点在中心且简单，离开各小盘场模有统一正下界。因 (CB2) 也控制 $w$ 的 $C^1$ 小量，得到每核恰有一个简单零点且离矩中心 $O(h)$。至此 (CB2) 全部成立。


##### 八　宏观方程与双极限

给出可检验的时间窗。对任意固定光滑初值，在两类参数窗口内有一个统一的正宏观存在时间。若 (CB3) 的一个固定参数极限解在 $[0,T_*]$ 上保持光滑，取 $a\to\infty$ 且 $\gamma(s)\to\gamma_*$，则同初值的 (CB1) 在该区间对充分大 $a$ 也存在，且对任意预给固定阶的空间范数有
$$
       \|p-p_\infty\|_{C^k}
             \le C(1/a+|\gamma(s)-\gamma_*|).                         \tag{CB20}
$$
若初值依赖参数，要求其在 $H^r$ 中充分接近极限初值，右端相应加上此初值误差。对所求的 $C^k$ 范数，取整数 $r\ge6,\ r>k+1$。稀薄门槛可随所用有限微分阶数改变。特别是 (CB2) 与 (CB20) 并不要求 $a$ 和 $h^{-1}$ 有任何相对增长条件，在同时极限时对**缩放后**的插值作比较。

下面给出存在性论证。将方程写成
$$
 p_\tau=\mathsf A(\nabla p):\nabla^2p,\qquad
                 \mathsf A=\mathsf m_a^{-1}D^2\Psi_a .
$$
在有界梯度集上，$\mathsf A$ 连同任意预给阶导数，与
$\gamma^{-1}D^2\Psi_\infty$ 相差 $O(1/a)$。高阶版本由 (EA4) 以及近邻 $V(a+r)/\kappa=e^{-r}+O_M(1/a)$ 在 $|r|\le M$ 上逐次求导得到。具体在联合窗口对两条 $K_0$ 尾的差先按质量积分，或用 (J26) 的积分式。每次微分额外的质量幂与一之差由 $C_j(\sqrt s-1)$ 乘较重尾控制，相比 $1-e^{-(\sqrt s-1)a}$ 至多为 $C_j/a$。单条尾的导数比由 $K_0$ 方程及 $K_1/K_0=1+O(a^{-1})$ 递推。乘子 $\mathsf m_a^{-1}$ 用 (CB4)。特别对向量函数 $z$，有
$$
 \int_\Omega \nabla z:\mathsf A(\nabla p):\nabla z
                   \ge c\int_\Omega|\nabla z|^2.                    \tag{CB21}
$$
确主项逐点控制 $|\operatorname{sym}\nabla z|^2$，对周期函数其积分至少为全梯度平方的一半，按 Fourier 的秩一界即可。该不等式不要求随 $x$ 变化的 $\mathsf A$ 在全部矩阵上点态正定。


作 Fourier 有限维截断。记 $\langle\cdot\rangle$ 为归一化空间平均，$p^\circ=p-\langle p\rangle$。取整数 $r\ge6$，对 $1\le|\alpha|\le r$ 求导配对，(CB21) 给出
$$
 \frac d{d\tau}\sum_{1\le|\alpha|\le r}\|\partial^\alpha p\|_2^2+
           c\|p^\circ\|_{H^{r+1}}^2
         \le C(\|p^\circ\|_{H^r})\|p^\circ\|_{H^r}^2 .                \tag{CB22}
$$
确从主项分部产生的系数导数至多 $C|\nabla^2p|$，交换项的二范数至多
$C(\|p^\circ\|_{H^r})\|p^\circ\|_{H^{r+1}}$。对后者逐项展开，除一个最高导数因子外可将其余取上确界，两个最高因子同阶的情形亦可各取四范数。具体每项为若干 $\nabla^{1+j_i}p,\ j_i\ge1$ 与 $\nabla^{2+l}p$ 的乘积，$\sum j_i+l\le r$，故 $r\ge6$ 时至多一个因子导数高于 $r-2$。截断与导数交换且测试函数已截断。系数有界时均值速度由 $C\|p^\circ\|_{H^2}$ 控制，$p_\tau$ 在 $H^{r-2}$ 有界。由此得到统一短时间，在该时间上梯度留在预给稍大区间。对固定 Fourier 系数取收敛子列，以高频尾估计得 $C_\tau H^{r-1}$ 收敛，故方程成立。可从任意指定大 $r$ 起作此证明。对更高阶逐阶用 (CB22) 的乘积证明，最高导数项和次高导数项的其余系数只需前一阶界，故共同存在时间不必缩短。


两个解相减，对差用同一估计。换系数项
$(\mathsf A(\nabla p)-\mathsf A(\nabla \tilde p))\nabla^2\tilde p$
取 $H^{r-1}$，在两解的 $H^r$ 有界且 $\tilde p$ 的 $H^{r+1}$ 有界时至多 $C\|p-\tilde p\|_{H^r}$，再分部一次给任意小耗散及常数乘差平方。连同均值的方程给光滑解唯一性。若还换材料系数，另生的同阶源至多 $C(1/a+|\gamma(s)-\gamma_*|)$。以 $\tilde p=p_\infty$，先假设差的 $H^r$ 至多一，使用 Gronwall 不等式即可将此假设严格改善并延拓到 $T_*$，给 (CB20)。

##### 九　全时间的追踪与末态

若 $R_0=\|p^\circ(0)\|_{H^{16}}$ 足够小，(CB2) 的时间上界可以取为无穷。更精确地，有 $d>0$ 及常向量 $p_*,e_*$ 使
$$
 \begin{split}
 \|p(\tau)-p_*\|_{H^{16}}&\le C R_0 e^{-d\tau},\\
 |e_*|&\le C h R_0,\qquad
 \|De\|_2+h\|e-e_*\|_2\le C h R_0 e^{-d\tau},\\
 \sup_i|e_i-e_*|&\le C h R_0\sqrt{1+|\log h|}\ e^{-d\tau},\\
 \|w\|_{H^m_{\rm ul}}+h\|w\|_{H^m}&\le C\kappa h R_0 e^{-d\tau}.
                                                                         \tag{CB23}
 \end{split}
$$
故在固定超胞中最终平移为 $p_*/h+e_*$，模 $a\Lambda$。特别**取宏观极限和取无限时间末态**，在跟随标号的缩放位移上给同一结果。


证明时重看 (CB22)。所有交换项在配对后有 $C\|p^\circ\|_{H^r}\|p^\circ\|_{H^{r+1}}^2$ 界，故可吸收。由 Poincaré 不等式得到指数衰减，均值速度可积，由此有第一式。所需时空混合导数按方程同样控制。记 $R=R_0 e^{-d_0\tau}$，先取宏观衰减率 $d_0$。在上述估计中，各次使用 $\nabla^2p$ 或更高阶导数时都可多保留一个 $R$。具体在 (CB7)–(CB8) 中将 $hA,h^2$ 换成 $hR A,h^2 R$，在 (CB12) 中右端均可乘 $R$。因为一切仿射采样时余项为零，(CB9) 及 (CB13) 的三次 Taylor 差也都含有至少一个非平凡空间导数。于是 (CB16) 取 $S=H+hRA+h^2R$，(CB17) 的 $hA,h^2$ 项多乘 $R$。在 (CB18) 中，主项交换 $D_l$ 时的余项只用 $D D_l\bar u=O(hR)$。得到
$$
       E'+c(\kappa H^2+Y^2)
                 \le C\kappa h^2 R^2 E+C\kappa h^4 R^2 .
$$
由 $H\ge c h A$，第一项吸收，故
$$
     E(t)\le C h^2 R_0^2 e^{-2d_1\tau},\quad
     \int_0^\infty e^{2d_1\tau}(\kappa H^2+Y^2)\,dt\le C h^2 R_0^2
$$
取 $0< d_1< d_0$ 足够小。再用 (CB16) 得 $Y\le C\kappa^3 h R_0 e^{-d_1\tau}$，(CB17) 给 $\int e^{2d_1\tau}\|\dot e\|_2^2dt\le C\kappa h^2 R_0^2$。由加权 Cauchy 不等式，$e$ 在二范数中趋于常量 $e_*$，且 $\|e(t)-e_*\|_2\le C R_0 e^{-d_1\tau}$，其中常量性用 $A\to0$。由 $e(0)=0$ 得 $|e_*|\le Ch R_0$。最后依第七节的 Fourier 估计及局部比较即得 (CB23)。这里不须排除超胞的常值平移。

#### 零均值形变的净平移与六边形能量界

##### 一　时间积分产生的位移

取 (CB23) 的周期情形。保持平移自由度，令
$$
   \mathfrak m I=\mathsf m_a(0),\quad
   \mathcal S(G)=(C_L-2C_T)\operatorname{tr}(G) I+
                                      2 C_T\operatorname{sym}G .
$$
$C_L,C_T$ 均取原胞弹性系数 (EA10)，未除以 $\kappa$。对 (CB1) 的质量有
$$
              D\mathsf m_a(0)[G]=-a\,\mathcal S(G).                   \tag{NP1}
$$
事实上 (CB4) 不受把 $\Phi(F)$ 换为 $\Phi(F)+c\det F$ 的影响，因为 $D\det(F)F^T=(\det F)I$。取 (EA9) 的压强项使新能量在 $aI$ 处驻定，则 (EA10) 给出的 Hessian 乘 $-a$ 正是 (NP1)。

取任一光滑均值零的 $P_0:\Omega\to\mathbb R^2$，宏观初值 $p(0)=\epsilon P_0$。定义
$$
 \begin{gathered}
 \Lambda^*=\{k:k\cdot\Lambda\subset2\pi\mathbb Z\},\quad
 P_0(x)=\sum_{k\in\Lambda^*_+}
       (A_k\cos(k\cdot x)+B_k\sin(k\cdot x)),\\
 n_k=k/|k|,\qquad t_k=(-n_{k,2},n_{k,1})
 \end{gathered}
$$
其中 $\Lambda^*_+$ 在每对非零相反频率中任选一个。**净平移公式**为
$$
 \begin{split}
 p_*&=\epsilon^2\mathcal P(P_0)+O(a\kappa|\epsilon|^3),\\
 \mathcal P(P_0)&=-\frac{a C_T^2}{\mathfrak m(C_L+C_T)}
             \sum_{k\in\Lambda^*_+}|k|\det(A_k,B_k)t_k.                \tag{NP2}
 \end{split}
$$
常数在 $P_0$ 的有界 $H^{16}$ 集上一致。$p_*$ 是 (CB23) 的常向量。先在宏观方程中令质量为常数会使均值守恒，漏掉整个效应。


为证明此式，将 (CB1) 在空间上取平均并对时间积分，得
$$
 \mathfrak m p_*=
      -\int_0^\infty\langle(\mathsf m_a(\nabla p)-\mathfrak m I)
                                                    p_\tau\rangle\,d\tau .
$$
令 $p_1$ 为在零处线性化、从 $P_0$ 出发的解。由 (CB23)，在 $H^6$ 中
$$
 \|\nabla(p-\epsilon p_1)\|+\|\partial_\tau(p-\epsilon p_1)\|
                             \le C\epsilon^2 e^{-d\tau}.
$$
确两解差满足常系数热方程，源为
$(\mathsf A(\nabla p)-\mathsf A(0)):\nabla^2p$，在 $H^9$ 中有 $C\epsilon^2 e^{-2d\tau}$ 界。对均值外所有频率用正隙，均值只需时间导数，适当缩小 $d$ 即得。用 (CB4)、(NP1) 代入平均式，二次项即为
$$
       \mathcal P(P_0)=\frac a{\mathfrak m}
            \int_0^\infty\langle\mathcal S(\nabla p_1)
                                      \partial_\tau p_1\rangle\,d\tau . \tag{NP3}
$$
其余至多 $C a\kappa|\epsilon|^3$。在 $n_k,t_k$ 标架上，单个频率的纵横分量分别记为 $f,g$，衰减率为
$\alpha=C_L|k|^2/(\mathfrak m\kappa)$，
$\beta=C_T|k|^2/(\mathfrak m\kappa)$。
纵分量平均含 $f'f_\tau,g'g_\tau$，均为零，其中撇号是沿 $n_k$ 的空间导数。横分量为
$$
 \langle C_T g' f_\tau+(C_L-2C_T) f'g_\tau\rangle
    =\tfrac12|k|\det(A_k,B_k)
             (-C_T\alpha+(C_L-2C_T)\beta)e^{-(\alpha+\beta)\tau}.
$$
时间积分并用不同频率间的正交性即得 (NP2)。特别，两分量相差四分之一周期时可以有净位移，反转其一可反转净位移。没有施加含时外力。


##### 二　最佳二次效率

定义二次能量及常数
$$
 \begin{split}
  \mathcal Q(P_0)&=\tfrac12\langle\nabla P_0:\mathcal S(\nabla P_0)\rangle,\\
  d_a&=\frac{2a C_T^2}{\mathfrak m(C_L+C_T)\sqrt{C_L C_T}},\qquad
               k_0=4\pi/\sqrt3 .
 \end{split}
$$
令 $\mathscr H$ 为顶点 $d_a t_k/k_0$ 的正六边形及其内部，遍历 $|k|=k_0$ 的六个频率。平面的范数 $|z|_{\mathscr H}$ 以 $\mathscr H$ 为闭单位球。则
$$
 \{\mathcal P(P_0):\mathcal Q(P_0)\le1\}=\mathscr H,\qquad
 \min_{\mathcal P(P_0)=z}\mathcal Q(P_0)=|z|_{\mathscr H}.             \tag{NP4}
$$
可在光滑均值零函数中取最小值。允许 $H^1$ 不改变等式。

确单频能量为
$$
 E_k=\frac{|k|^2}{4}\{C_L((A_k\cdot n_k)^2+(B_k\cdot n_k)^2)
                    +C_T((A_k\cdot t_k)^2+(B_k\cdot t_k)^2)\}.
$$
把两行分别乘 $\sqrt{C_L},\sqrt{C_T}$，有
$2\sqrt{C_L C_T}|\det(A_k,B_k)|\le 4 E_k/|k|^2$，两行等长且正交取等。因此单频的净位移在 $E_k[-d_a t_k/|k|,d_a t_k/|k|]$ 上。除最短壳外皆有 $|k|\ge\sqrt3\, k_0$，因倒格矢平方模的比值是 $p^2-pq+q^2$，正整数值除一外至少三。故其单位能量端点严格在六边形内。累加即得包含关系。反向用相邻两顶点作正组合，分配相应能量，取
$A_k$ 沿 $n_k$、$B_k$ 沿 $t_k$ 且加权后等长，行列式的符号任选。只需两个最短波即得最小值。$H^1$ 情形按能量绝对收敛。特别
$$
        d_a=\frac{a}{2\sqrt3\,\gamma(s)}(1+O(1/a)).
$$


##### 三　真实场的末态代价

为指定物理位移而调整超胞尺度时，有一个使 (NP2) 的位移恰为一阶有限量的标度。固定 (AC1) 中允许的 $s,a$，取 $h=1/N$，初始场为
$$
   V_N(0)=U(u^0),\qquad u^0_i=h^{-1/2}
               (P_N(hi)-\langle P_N\rangle_N),                         \tag{NP5}
$$
$\langle\cdot\rangle_N$ 为格点平均，$P_N$ 为光滑、积分均值零且 $H^{16}$ 一致有界的周期函数。设 $Z_N$ 是 (CB23) 给出的末态连续标号平移，$\Delta E_N$ 是初始超胞相对于同磁通三角晶格的全场总能差。则
$$
   Z_N=\mathcal P(P_N)+o(1),\qquad
                 N^{-1}\Delta E_N=\mathcal Q(P_N)+o(1).               \tag{NP6}
$$
因而对任何 $z\in\mathbb R^2$，
$$
    \inf_{\{P_N\}:\ Z_N\to z}\ \liminf_N N^{-1}\Delta E_N
          =|z|_{\mathscr H}.                                         \tag{NP7}
$$
实则有达到此界并对所有充分大 $N$ 满足 $Z_N=z$ 的序列。若只指定真实终态相位 $z\bmod a\Lambda$，则右端取
$\min_{j\in\Lambda}|z+aj|_{\mathscr H}$，同样可达。

为证明 (NP6)，在 (CB23) 用初值 $\sqrt h P_N$，再整体平移扣除格点均值。频率展开给
$|\langle P_N\rangle_N|\le C N^{-16}$，
因为只有 $N\Lambda^*$ 上非零频率可贡献，Cauchy 不等式和 $H^{16}$ 一致界即可。由 (NP2) 和 (CB23)，
$$
         Z_N=\mathcal P(P_N)+O(a\kappa\sqrt h+h^{3/2}+h^{-1/2}N^{-16}).
$$
能量方面，在 (EA4) 的各局部密度中扣去一次项，作二阶 Taylor 展开。各边差为 $\sqrt h\,\nabla P_N(hi)\ell+O(h^{3/2}|\ell|^2)$，三次余项和梯度近似误差每胞至多 $C\kappa h^{3/2}$。二次项的和乘 $h$ 为
$\tfrac12\langle D^2\Phi(aI)[\nabla P_N,\nabla P_N]\rangle+O(\kappa h)$。
面积二次项的平均为零，故由 (EA10) 得到 (NP6)。


下界由 (NP4)–(NP6) 给出。对模晶格的版本，因为 $Z_N$ 一致有界，取达到下极限的子列再取一个固定提升即可。为证精确可达，取相邻两个顶点 $v_1,v_2$，使 $z$ 落在其非负锥中。用实系数表示任意 $x=c_1(x)v_1+c_2(x)v_2$。把上节两波振幅分别取为常数乘 $\sqrt{|c_j|}$，并把正负号赋给正弦振幅。得到在 $x$ 上连续的有限 Fourier 多项式 $P(x)$，满足
$$
    \mathcal P(P(x))=x,\qquad
            \mathcal Q(P(x))=|c_1(x)|+|c_2(x)|.
$$
右端在 $x=z$ 等于 $|z|_{\mathscr H}$，边界射线和零也适用。在 $z$ 的固定闭圆盘上 (NP6) 一致。对固定 $N$，$Z_N(x)$ 连续，因为有限时间上切片解连续依赖初值，而 (CB23) 保证终态极限在该圆盘上一致。故当 $N$ 大时，映射 $x\mapsto z+x-Z_N(x)$ 将闭圆盘映入自身，由 Brouwer 不动点定理存在 $x_N$ 使 $Z_N(x_N)=z$。必有 $x_N\to z$，得到所求能量极限。取最佳提升即可证明相位版本。若要求初始真实零点的平均位移为零，可另作 $O(h^{3/2})$ 的共同平移修正，因 (NP5) 的二次边差即为此阶，(CB2) 后的零点论证给出同阶的连续偏差，仍适用上述不动点证明。

(NP7) 针对给定标度的平滑长波约束场初值。它没有排除含有空位、位错或独立的初始法向激发的路径以另一种代价达到相同相位。六边形来自最低壳的速度与能量之比，线性扩散矩阵在二次阶仍是各向同性。

