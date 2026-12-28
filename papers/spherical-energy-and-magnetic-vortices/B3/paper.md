# B3　上临界场附近的完整磁能与自对偶选择

核查 GF 和 GB 的平面输入，再读 BP 的参数换元。固定内场的结论不能直接替代允许内场变化的变分问题。

GF、GB 采用 E3 的 AB1 所列输入。BP 另用 [Ma]。固定场强比下的样品估计见 B1。V03 的 DH 讨论下临界场。

## GF　固定均匀内场的全能级约化

### GF1　单位与变分问题

令 $Jx=ix$，$x\wedge y=\Im(\bar x y)$，
$$
 A(x)=\pi Jx,\qquad D=-i\nabla-A,\qquad H=D^2-2\pi,\qquad
 (\tau_y u)(x)=e^{-i\pi y\wedge x}u(x+y).
$$
于是 $D\tau_y=\tau_yD$，$\tau_y\tau_z=e^{i\pi y\wedge z}\tau_{y+z}$。常相位、磁平移、正旋转的拉回、反射的拉回再复共轭都是对称。设
$$
 V(s)=-|s|^2+\tfrac12|s|^4,\quad G(s)=(|s|^2-1)s,\quad
 l_\varepsilon(u)=\varepsilon^{-1}(|Du|^2-2\pi |u|^2)+V(u),
 \qquad 0<\varepsilon\le 1 .                                       \tag{GF1}
$$
分支参数和场振幅的约定是 $\psi=\sqrt\varepsilon\,u$，故驻点方程为 $H\psi-\varepsilon\psi+|\psi|^2\psi=0$。如从 $\operatorname{curl} A_0=1$，$A_0(X)=JX/2$ 的
$b|(-i\nabla_X-A_0)v|^2+V(v)$ 出发，取
$$
 X=\sqrt{2\pi}\,x,\qquad
 \varepsilon=2\pi(1-b)/b,\quad v(X)=\sqrt{1-b}\,u(x).
$$
原平均能恰为 $(1-b)^2$ 乘这里的平均能。下文用到 $H$ 的非负性时总在平面紧支、磁周期或平稳平均下。开方块自由边界的能量按 (GF1) 定义。

在面积 $N\in\mathbb N$ 的任意平行四边形上，两基向量 $\lambda_j$ 的磁周期条件是
$\tau_{\lambda_j}u=\omega_j u$，$|\omega_j|=1$。两操作因通量 $2\pi N$ 而交换。以下总将场延到平面，允许任意两相位。平稳场指 $H^1_{\rm loc}(\mathbb R^2;\mathbb C)$ 上在所有 $\tau_y$ 下不变的概率律，要求
$\mathbb E\int_{[0,1]^2}(|Du|^2+|u|^4)<\infty$。
平稳蕴涵常相位不变，因平移交换子产生全部常相位。对协变场产生的标量密度，$\langle\cdot\rangle$ 表示胞平均，或平稳情形的单位方块积分的期望。后一情形也等于任何有界正面积集上平均的期望，对连续有界密度等于原点期望。磁周期场作胞内均匀磁平移并独立乘均匀相位，即得同平均值的平稳场。

### GF2　自由边界与平稳极小律

记 $C_L=(-L/2,L/2)^2$，$m_L^F,m_L^D$ 为其上 (GF1) 的平均在 $H^1$、$H^1_0$ 中的极小值。记 $m_L^P$ 为 $L^2\in\mathbb N$ 时任意指定磁周期相位下的极小值。各个有限域问题都由直接法取到，因固定域上的 $A$ 有界且 $H^1$ 紧嵌入 $L^4$。对每个固定的 $\varepsilon$，
$$
 \lim_{L\to\infty}m_L^F=\lim_{L\to\infty}m_L^D
  =\lim_{\substack{L\to\infty\\L^2\in\mathbb N}}m_L^P
  =\min_{\text{平稳律}}\langle l_\varepsilon(u)\rangle
  =: e(\varepsilon).                                                \tag{GF2}
$$
这里没有送 $\varepsilon$ 到零。

确实，加常数 $C_\varepsilon$ 后的密度 $l^+=l_\varepsilon+C_\varepsilon$ 控制
$c_\varepsilon(|Du|^2+|u|^4)$。先记右侧平稳下确界为 $e$。平稳场限制到方块直接给 $m_L^F\le e$。另在宽一的边带内以梯度有界的截断变为零，按期望多花的总能为 $O(L)$，常数可依赖给定平稳律与 $\varepsilon$，故 $\limsup m_L^D\le e$。磁周期情形用 $m_L^F\le m_L^P\le m_L^D$。

反向更一般地取 $L\to\infty$ 时自由平均能趋于有限数 $e'$ 的任意列 $u_L$。在距边界大于 $\sqrt L$ 的内方块 $C'_L$ 均匀取 $y$，局部场取 $w_L=e^{i\theta}\tau_y u_L$，$\theta$ 独立均匀。为使它处处有定义，可预先在原边带宽一内截断后延零。对每个固定整数 $s\ge1$，充分大 $L$ 时
$$
 \mathbb E\int_{B_s} l^+(w_L)
 \le \frac{|B_s|}{|C'_L|}\int_{C_L}l^+(u_L).                        \tag{GF3}
$$
局部 $H^1$ 控制、Rellich 紧性和按整数盘取截断给 $L^2_{\rm loc}$ 上的分布紧性。每个弱极限平稳，因为固定平移只使中心分布改变 $o(1)$ 的总变差，附加常相位由 $\theta$ 吸收。左侧积分作为 $L^2_{\rm loc}$ 上的扩展实值函数下半连续，故极限律集中在 $H^1_{\rm loc}$，有限平均能且能量至多 $e'$。取自由极小者的下极限列得到 (GF2) 和取到性。

若 $e'=e$，则随机窗在强 $H^1_{\rm loc}$ 拓扑下也子列紧，极限都是平稳极小律。为看这一点，把所有整数 $s$ 的局部积分 $\int_{B_s}l^+(w_L)$ 也带作随机坐标，由 (GF3) 仍紧。取联合极限并作 Skorokhod 实现。极限坐标逐一至少为极限场的相应积分，而期望由 Fatou 及 (GF3) 至多为 $|B_s|(e+C_\varepsilon)$，恰是后者的期望，故几乎必然各处取等。逐盘的 $H^1$ 有界和 $L^2$ 收敛给 $L^4$ 收敛，再由能量收敛得 $D w_L$ 强收敛。此论证也适用于未截断的内窗。

**平稳极小律的方程。** 每个平稳极小律的几乎每个样本对任意紧支 $H^1$ 扰动都不能降能。固定 $h\in C^\infty_c(B_s)$，取格距 $d>2s$，独立均匀平移格 $d\mathbb Z^2$ 并在每个格点 $a$ 附独立均匀相位 $\zeta_a$。在 $B_s(a)$ 尝试加 $\tau_{-a}(\zeta_a h)$，只在总能减少时才加。各盘不交。对整个过程作用 $\tau_b$ 只把格点换成 $a-b$，相位乘 $e^{-i\pi b\wedge a}$，故新场仍平稳，平均能有限。置
$$
 \Delta(u,\zeta)=\int_{B_s}[l_\varepsilon(u+\zeta h)-l_\varepsilon(u)].
$$
新旧平均能之差恰为 $d^{-2}\mathbb E\min(0,\Delta(u,\zeta))$。事实上对单位方块求期望时，格点求和再平均平移即 $d^{-2}\int da$，把各盘移回原点用平稳性，对每个盘内点 $z$ 再用 $\int 1_{[0,1]^2}(z+a)\,da=1$。Fubini 由矩条件保证。极小性强制差为零，按相位连续可取 $\zeta=1$，再取各整数盘可数稠密测试及 $H^1_0$ 连续性即得所述断言。因而样本满足
$$
                    Hu+\varepsilon G(u)=0 .                         \tag{GF4}
$$
磁环面极小者的周期延拓也满足此式，由通常的第一变分沿局部坐标盘即知。两类解由二维局部 Sobolev 嵌入和内点椭圆估计光滑。把振幅截到 $\sqrt{1+2\pi/\varepsilon}$ 不增动能，且在超过此值处严格减少其余项（写成模和相位，或用与常相位交换的圆盘度量投影）。对平稳律此操作仍平稳。故两类极小者均有这个初步上界。

### GF3　平面的两个核

以 $P$ 记最低朗道能级投影，$Q=I-P$。设 $c_0=\int_0^\infty e^{-t}\log t\,dt$。在平面使用
$$
 P(x,y)=\exp\{-\pi |x-y|^2/2-i\pi x\wedge y\},\qquad
 R(x,y)=\frac{P(x,y)}{4\pi}\,[c_0-\log(\pi |x-y|^2)] .              \tag{GF5}
$$
两核 Hermitian，对相对坐标有全部指数可积矩，且与 GF1 所列对称交换。它们就是 $P$ 与 $H^{-1}Q$。下面给出不依赖胞形的验证。

置 $a=D_1+iD_2$，则 $a^*a=H$，$aa^*=H+4\pi$，$a u=0$ 的解正是 $e^{-\pi|x|^2/2}f(x)$，$f$ 整。$P$ 输出这类场，且再生其中至多多项式增长者，因在原点取整函数的圆周平均即可，再磁平移。故 $P^2=P$，$HP=PH=0$。在 $y=0$ 把 $H$ 作用于高斯乘径向函数 $F(r)$，除去高斯得到 $-\Delta F+2\pi r F'$。对 (GF5) 的括号除以 $4\pi$，这给 $\delta_0-1$。同样由径向积分和 $c_0$ 的定义，$P R(\cdot,0)=0$。平移及取伴随得
$$
                 HR=RH=Q,\qquad PR=RP=0 .                           \tag{GF6}
$$
这些式子在温和分布上仍然成立。两算子都连续映 Schwartz 空间到自身，写 $y=x+z$ 后微分只落在输入函数和相位上，所需 $z$ 矩都可积，再对偶即可。特别是任意有界解可直接使用 (GF6)。

列出平均版的谱隙与伴随性。对平面紧支光滑 $s$，
$\|Qs\|_2^2=\|a^*aRs\|_2^2\ge 4\pi\|aRs\|_2^2$，又
$\|Qs\|_2^2=(as,aRs)$，故 $\|as\|_2^2\ge4\pi\|Qs\|_2^2$。
对平稳场以 $\chi_L(x)=\chi(x/L)$ 截断，$\chi$ 为非零实光滑紧支函数。取期望并除以 $\|\chi_L\|_2^2$，得到
$$
 \langle |Ds|^2-2\pi |s|^2\rangle
     =\langle |as|^2\rangle\ \ge\ 4\pi\langle |Qs|^2\rangle .       \tag{GF7}
$$
确实，导数落到 $\chi_L$ 的 $L^2(dx\,d\mathbb P)$ 范数为 $O(1)$，投影交换子亦为 $O(1)$，后者用 Minkowski 及
$\|\chi_L(\cdot+z)-\chi_L\|_2\le |z|\,\|\nabla\chi_L\|_2$ 对高斯积分。光滑性由局部近似去掉。对联合平稳且有二阶矩的场，$P,R$ 在平均内积下也自伴，按相对坐标积分，将两点同时平移后由核的 Hermitian 性得到，绝对收敛由 Cauchy–Schwarz 保证。按 GF1 对整组场随机化，磁周期平均同样成立。

### GF4　与周期、相位和小参数无关的界

以下振幅界是 Fournais–Helffer [FH] 定理 3.1(ii) 的换元形式。该文取 $b_{\rm FH}=1/b=1+\varepsilon/(2\pi)$，对 GF1 的 $v$ 再取复共轭即得其规范。为自足，沿其反证法给出证明，末步用 AH2 的指数权。存在绝对常数 $M_0$，使一切有界整平面解 (GF4) 都满足
$$
              \|u\|_\infty\le M_0,\qquad
 \sup_{y\in\mathbb R^2}\|\tau_y u\|_{C^k(B_1)}\le M_k' .             \tag{GF8}
$$
第二式由第一式及内点估计得出。对第一式，先有 $\varepsilon\|u\|_\infty^2\le 2\pi+\varepsilon$。对给定有界解，磁平移近最大点到原点取光滑局部极限，在极限场模平方最大点用
$\tfrac12\Delta |u|^2=|Du|^2-(2\pi+\varepsilon-\varepsilon|u|^2)|u|^2$ 即可。

反设有解的上确界 $k_n\to\infty$。除以 $k_n$ 并如上平移得到 $w_n$，$\|w_n\|_\infty=1$，$|w_n(0)|\to1$。取子列使 $\varepsilon_n\to0$，$\varepsilon_n k_n^2\to\lambda\ge0$。因方程系数一致可控，可令 $w_n\to w$ 于 $C^\infty_{\rm loc}$，则
$$
 |w(0)|=1,\quad |w|\le1,\qquad Hw+\lambda |w|^2 w=0 .
$$
若 $\lambda>0$，以 $\chi^2 w$ 测试得
$$
 \|a(\chi w)\|_2^2+\lambda\int\chi^2 |w|^4
          =\int|\nabla\chi|^2 |w|^2 .
$$
令 $\chi$ 在单位盘为一，沿 $\log r$ 线性减至半径 $T$ 处的零，再外延零，右端至多 $2\pi/\log T$，矛盾。

若 $\lambda=0$，由 (GF6) 得 $w=Pw$。将 $P$ 作用在每个归一方程上，除以 $\varepsilon_n k_n^2>0$，得到 $P(|w_n|^2w_n)=k_n^{-2}Pw_n$，逐点过极限给 $P(|w|^2 w)=0$。置 $\eta(x)=e^{-\delta |x|}$、$I=\int\eta|w|^4$。与 $\eta w$ 配对，用 $Pw=w$ 得
$$
 I\le I^{3/4}\|\eta^{-3/4}[P,\eta]w\|_4\le C\delta I .
$$
最后一步由
$\eta(x)^{-3/4}|\eta(y)-\eta(x)|\le\delta |x-y|e^{\delta|x-y|}\eta(y)^{1/4}$
及高斯卷积界得到，$0<\delta\le1$。取小 $\delta$ 又矛盾。这证明 (GF8)，尤其同时涵盖 GF2 的全部平稳极小律与任意整通量环面极小者。

### GF5　解出高能级与精确能量

给定固定 $M$，在 $Pp=p$，$\|p\|_\infty\le M$ 上，取 $|\varepsilon|\le\varepsilon_M$ 充分小。方程
$$
 U=U_\varepsilon(p)=p+r_\varepsilon(p),\qquad
 r_\varepsilon(p)=-\varepsilon R\,G(U_\varepsilon(p))               \tag{GF9}
$$
在 $\|r\|_\infty\le1$ 内有唯一解，$\|r\|_\infty\le C_M|\varepsilon|$。这是 $L^\infty$ 中的压缩映射，因 $R$ 的核绝对可积且 $G$ 在有界盘上 Lipschitz。解对 $(p,\varepsilon)$ 实解析，$r/\varepsilon$ 延拓为 $-RG(U)$，由实解析隐函数定理即知。压缩迭代也给固定有界集上关于局部一致收敛的连续性。所有 GF1 对称均保持，尤其磁周期相位不变。由 (GF6)，
$$
 PU=p,\qquad HU=-\varepsilon QG(U).
$$
椭圆内估计和高斯投影公式先给 $U$ 的各阶局部中心规范一致界，再由 $Hr=-\varepsilon QG(U)$ 给 $r$ 相应的 $O_M(|\varepsilon|)$ 界。下文常数可随固定振幅界及导数阶数改变。对 (GF8) 中的解 $u$，取 $M\ge 2M_0$，$p=Pu$，(GF6) 已给 $Qu=-\varepsilon RG(u)$，从而小正 $\varepsilon$ 时必有 $u=U_\varepsilon(p)$。剩余方程是 $PG(U)=0$。

回到 $0<\varepsilon\le\varepsilon_M$。在磁周期或平稳情形，约化后的精确标量密度可取
$$
 \mathcal F_\varepsilon(p)=V(U)-\Re(\overline r\,G(U)),\qquad
 \langle l_\varepsilon(U)\rangle=\langle\mathcal F_\varepsilon(p)\rangle .
                                                                       \tag{GF10}
$$
因为平均分部积分和 $Pr=0$ 给
$$
 \langle |DU|^2-2\pi|U|^2\rangle=\Re\langle\bar r HU\rangle
 =-\varepsilon\Re\langle\bar r G(U)\rangle .
$$
平稳分部积分可先乘 GF3 的 $\chi_L^2$ 再除以其积分，边项趋零。此等式只在平均后使用。固定有界的 $p$，若竞争场 $v$ 与 $U$ 联合平稳或同磁周期，$Pv=p$，写 $s=v-U$。一阶项由 $Ps=0$ 和高能级方程严格消失，四次项凸，(GF7) 给
$$
 \langle l_\varepsilon(v)\rangle-\langle\mathcal F_\varepsilon(p)\rangle
       \ \ge\ (4\pi/\varepsilon-1)\langle |s|^2\rangle .              \tag{GF11}
$$
故高能级在固定低能级下已全局极小。对保持这些平均的最低能级变分 $h$，有
$$
 D\langle\mathcal F_\varepsilon(p)\rangle[h]
              =2\Re\langle\overline{G(U)}\,h\rangle.                 \tag{GF12}
$$
例如对有界同磁周期 $h$ 或有界联合平稳 $h$，沿 $p+t h$ 微分，$P Dr[h]=0$ 即得。也可直接使用下面的逐点式。$D$ 作用于泛函时一律指实变分。

### GF6　指数局部性与变分核

以下给出用于处理带符号一次项的核，特别说明其对角线性质。记
$$
 M_U h=DG(U)[h]=(2|U|^2-1)h+U^2\bar h,\qquad
 N_U[h,k]=D^2G(U)[h,k]=2(\bar U h k+U\bar h k+U h\bar k),
 \qquad T=(I+\varepsilon R M_U)^{-1}.
$$
为得到普通有界积分核，对变分方向先插入 $P$，即把映射延伸为 $w\mapsto U_\varepsilon(Pw)$，在 $w=p$ 求导。这在最低能级方向上完全不改变泛函。以下 $h,k$ 可为任意有界输入。令 $U_h=DU[h]$，其余下标同理，则
$$
 \begin{aligned}
 U_h&=TPh, \qquad r_h=-\varepsilon T R M_U Ph,\\
 U_{hk}&=r_{hk}=-\varepsilon T R\,N_U[U_h,U_k],\\
 g&=G(U),\qquad g_h=M_U U_h,\\
 g_{hk}&=M_U U_{hk}+N_U[U_h,U_k].
 \end{aligned}                                                       \tag{GF13}
$$
这里的 $R$ 单独有对数奇点。由 (GF9) 及 (GF10) 的乘积法则，精确变分为
$$
 \begin{aligned}
 D\mathcal F_\varepsilon(p)[h]
   &=2\Re(\bar g Ph)
     +\varepsilon\Re\big(\overline{Rg}\, g_h-\bar g\,R g_h\big),\\
 D^2\mathcal F_\varepsilon(p)[h,k]
   &=2\Re(\overline{g_k} Ph)
     +\varepsilon\Re\big(\overline{Rg_k}\,g_h+\overline{Rg}\,g_{hk}
                 -\overline{g_k}\,R g_h-\bar g\,R g_{hk}\big).
 \end{aligned}                                                        \tag{GF14}
$$
在 (GF12) 的条件下，第一行乘 $\varepsilon$ 的括号取实部后平均为零。这些等式给出直接积分表示，按
$T=\sum_{n\ge0}(-\varepsilon R M_U)^n$ 展开，最右各输入由 (GF5) 的 $P$ 核积分，实线性乘法处保留共轭。

具体地，对 $r_\varepsilon$、$\mathcal F_\varepsilon-V$ 的这一延伸（后者减 $V(Pw)$），每个一、二阶变分都可写为
$$
 \sum_{\sigma\in\{+,-\}^j}
 \int K^\sigma_p(x;y_1,\ldots,y_j)
       \prod_{\nu=1}^j h_\nu^{\sigma_\nu}(y_\nu)\,d^2y_1\cdots d^2y_j,
 \quad h^+=h,\quad h^-=\bar h,\quad j=1,2 ,
$$
其中
$$
 |K^\sigma_p(x;y_1,\ldots,y_j)|
   \le C|\varepsilon|\exp\{-c\textstyle\sum_\nu|x-y_\nu|\}.           \tag{GF15}
$$
函数值一致为 $O(|\varepsilon|)$。对 $U,\mathcal F_\varepsilon$ 本身去掉 $|\varepsilon|$ 即可。若将输入导数写在以 $x$ 为原点的规范，即以 $(\tau_x h_\nu)(z_\nu)$、$z_\nu=y_\nu-x$ 积分，核在所有 $z_\nu$ 变量的每个固定阶导数也满足 (GF15)。

证明如下。取固定 $\mu>0$，令
$$
 B=\int e^{\mu |z|}|R(0,z)|\,d^2z,\qquad
 |\varepsilon|B\sup\|M_U\|\le1/2 .
$$
每个 $T$ 的级数在绝对值核以 $e^{\mu |x-y|}$ 加权后行积分仍可求和，单位项视作点质量。这由三角不等式逐项相乘得到。用 (GF13)–(GF14) 构成的每个积分从输出 $x$ 到至多两个输入各有一条路径，共用部分只积一次。将每条边长之和记为 $S$，有 $\sum_\nu |x-y_\nu|\le 2S$。末端 $P$ 的带权核取上确界，其余边逐条用上述行积分，分叉点的 $M_U,N_U$ 一致有界。于是可留出 $e^{-\mu S/2}$，其余指数余量可支付任意固定次数的 $1+S$ 的幂。输入导数只需微分末端的 $P$，在中心规范相位为 $e^{-i\pi(t-x)\wedge z_\nu}$ 乘与 $z_\nu$ 无关的相位（$t$ 为末端前一点，共轭输入则取共轭相位），微分代价正是这样的多项式。此即无对角线奇点的有界核证明。最后 $g-G(p)=O(|\varepsilon|)$，$g_k-M_p Pk$ 的核也是此阶，故从 (GF14) 减去 $V$ 的相应变分后每项都带小因子。

同样论证允许任何固定阶数 $j$，把上面 $2S$ 换成 $jS$。确实更高变分由 (GF9) 逐次微分，含最高阶的 $M_U$ 移至左边乘 $T$ 解出，其余按二、三次分支的有限种组合处理。对沿参数变化的有界最低能级场族，若各参数导数在空间至多一致多项式增长，上述公式仍可逐点微分。可先将参数族用空间截断后投影，再以这些矩界去截断（预先将所用有界球放大固定倍数）。截断族的各阶局部一致收敛由压缩迭代、(GF13) 和绝对收敛逐级得到。特别是对 $\tau_x p$ 关于 $x$ 和对模板关于旋转的微分都可这样处理，因中心规范下的全纯估计只产生多项式损失。

### GF7　单通量三角支与校准余项

取 AH1 的面积一三角格最低能级态 $\Phi$，$\langle|\Phi|^2\rangle=1$，
$\langle|\Phi|^4\rangle=b_\triangle$。其零点为三角格的某一平移且均简单。磁平移可任意指定两基向量的相位，因相位乘子为 $e^{2\pi i\lambda_j\wedge y}$。在指定相位下最低能级空间为 $\mathbb C\Phi$。确实另一截面除以 $\Phi$ 得到周期亚纯函数，每胞至多一个单极点，留数定理排除该极点，再用有界性。取零点为原点时，六重旋转及沿格对称轴反射再共轭都只将 $\Phi$ 乘常相位。其零点不变，商的模周期且无极点，胞归一固定常数的模。

记 $f_\varepsilon(a)=\langle\mathcal F_\varepsilon(a\Phi)\rangle$，$a$ 实。对固定有界振幅区间，
$$
 \begin{aligned}
 f_\varepsilon(a)&=-a^2+\tfrac12 b_\triangle a^4
                  -\varepsilon a^6 \kappa_\triangle+O(\varepsilon^2),\\
 \kappa_\triangle&=\Re\langle\overline{|\Phi|^2\Phi}\,R(|\Phi|^2\Phi)\rangle>0 .
 \end{aligned}                                                        \tag{GF16}
$$
余量可在固定区间任意次求导。由 (GF9) 的实解析性，$r=-\varepsilon R G(a\Phi)+O(\varepsilon^2)$，代入 (GF10) 即得，注意 $R\Phi=0$。严格正性由 (GF6)–(GF7) 对 $R(|\Phi|^2\Phi)$ 使用，因 $|\Phi|^2\Phi$ 若在同一最低能级空间便与 $\Phi$ 成比例，矛盾。

$a_0=b_\triangle^{-1/2}$ 处 $f_0''(a_0)=4$，故有唯一邻近实解析正根 $f_\varepsilon'(a_\varepsilon)=0$。定义
$$
 \begin{aligned}
 u_{\triangle,\varepsilon}&=U_\varepsilon(a_\varepsilon\Phi),\\
 a_\varepsilon&=a_0+\tfrac32 \kappa_\triangle a_0^5\varepsilon
                         +O(\varepsilon^2),\\
 e_\triangle(\varepsilon)&=f_\varepsilon(a_\varepsilon)
    =-\frac{1}{2b_\triangle}-\frac{\kappa_\triangle}{b_\triangle^3}
                            \varepsilon+O(\varepsilon^2).
 \end{aligned}                                                        \tag{GF17}
$$
(GF12) 在 $\Phi$ 方向给零，常相位不变性在 $i\Phi$ 方向给零，故 $PG(u_{\triangle,\varepsilon})=0$。这就解出完整 (GF4)。此分支给定单通量三角胞及边相位的全部极小者，差一个常相位。事实上 (GF8)–(GF10) 使每个极小者在调相后均由有界 $a\ge0$ 给出，(GF16) 的一致收敛迫使它们趋向 $f_0$ 的唯一非负极小点 $a_0$，再用局部唯一性即可。$u_{\triangle,\varepsilon}$ 保留上述对称，其零点仍恰为原三角格且简单。六重旋转的相位由 $\Phi$ 在零点的一阶项给出，非一，强制分支在此为零。胞内 $C^1$ 小扰动保证在该零点小盘内单射，因其微分一致接近同一可逆实矩阵。远离这些小盘则模有正下界。以指标为 $N$ 的任一子格重复单胞即给面积 $N$ 的竞争者，仍可平移配相位。

最后对固定有界球上的最低能级场 $q$，置
$$
 \mathcal B_\varepsilon(q)
 =\mathcal F_\varepsilon(a_\varepsilon q)-e_\triangle(\varepsilon)
  -\frac{|q|^4-2b_\triangle |q|^2+b_\triangle}{2b_\triangle^2}.
                                                                        \tag{GF18}
$$
它在 $\varepsilon=0$ 恒为零。由 (GF15)–(GF17) 得 $\|\mathcal B_\varepsilon(q)\|_\infty\le C|\varepsilon|$，一、二阶变分满足 (GF15)。所有界对固定球一致，球可在选取小参数前取得足够大，以包括 (GF8) 给出的 $q=Pu/a_\varepsilon$、全部模板和它们的比较线段。模板上有
$$
 \langle\mathcal B_\varepsilon(\Phi)\rangle=0,\qquad
 \langle D\mathcal B_\varepsilon(\Phi)[\Phi]\rangle=0 .                 \tag{GF19}
$$
第二个条件由 $f'_\varepsilon(a_\varepsilon)=0$ 与两个已知胞矩直接得到。

为明确一次项的协变形式，按 GF6 在全输入上使用 $\mathcal B_\varepsilon(Pw)$，由实值性唯一写为
$$
 D\mathcal B_\varepsilon(q)[v](x)=
 2\Re\int K_{\varepsilon,q}(x,y)\overline{v(y)}\,d^2y,\qquad
 K_{\varepsilon,q}(x,x+z)=e^{i\pi x\wedge z}\,k_{\varepsilon,\tau_x q}(z),
 \quad k_{\varepsilon,q}(z)=K_{\varepsilon,q}(0,z).                   \tag{GF20}
$$
这里 $k$ 是 (GF14) 代入 (GF18) 后收集 $\bar v$ 的系数，满足 $Pk=k$（输入已投影，核为再生对偶）。它在 $q\mapsto e^{i\theta}q$ 下乘 $e^{i\theta}$，正旋转时同步旋转 $z$，反射共轭时同步反射并共轭。这些式子均由相应泛函协变及对任意有界输入的一次变分唯一性得到。对每个固定多重指标 $\alpha$，
$$
 \begin{aligned}
 |\partial_z^\alpha k_{\varepsilon,q}(z)|
 &\le C_\alpha |\varepsilon| e^{-c|z|},\\
 |\partial_z^\alpha(k_{\varepsilon,q}-k_{\varepsilon,q'})(z)|
 &\le C_\alpha |\varepsilon| e^{-c|z|}
       \int e^{-c|y|}|q(y)-q'(y)|\,d^2y .
 \end{aligned}                                                        \tag{GF21}
$$
第二式沿线段积分二阶核即得。同理，逐点展开 $\mathcal B_\varepsilon(q)$ 于 $q'$ 的一次项之后余量至多
$$
 C|\varepsilon|\int e^{-c|x-y|}|q(y)-q'(y)|^2\,d^2y .
$$
上述约化尚未比较不同周期和非周期低能级场。进行这一比较时须控制 (GF20) 的带符号平均，仅有 (GF18) 的一致小量界不足以决定精确等号。



## GB　从平面低能级控制到完整能量的精确等号

### GB1　保持对称性的局部扰动

在 GF 的固定均匀内场规范中，令 $p$ 为有确定一致界的平稳最低能级场，记 $d_*^2$ 为 AH3 的平均拟合平方距离。先证明
$$
                 |\mathbb E \mathcal B_\varepsilon(p)(0)|
                                \le C\varepsilon d_*^2 .                \tag{GB1}
$$
这是 (AH4) 的非局部推广。仅用 GF 中约化密度差的一、二阶有矩核界，磁平移、旋转、反射共轭对称性和两个胞平均条件。与局部情形不同，即使取低频，二次项也可能不为零。需要把它放到密度的实变分上。

固定三角态 $\Phi$，先取零集中心在原点且关于某直线对称。记核为 $K_\Phi(x,z)$，它给出
$$
 D\mathcal B_\varepsilon(\Phi)[v](x)=2\Re L_\Phi v(x),\qquad
 L_\Phi v(x)=\int K_\Phi(x,z)\overline{v(z)}\,d^2 z .
$$
它可取为 GF 的协变核。若先只在最低能级上定义导数，就先对增量施加最低能级正交投影再定义核。实线性泛函的共轭线性部分唯一，故保留全部协变性。特别对 $y=z-x$，函数
$$
 H_{\Phi,y}(z)=K_\Phi(z-y,z)/\Phi(z)
$$
为周期函数，忽略零点处的值。的确 $\tau_a$ 作用在场上时，相同的磁相位乘到核的输入位置 $z$ 上，并将 $x,z$ 一起平移，常相位也同时乘上。因此
$H_{\tau_a\Phi,y}(z)=H_{\Phi,y}(z+a)$。格平移只改场的常相位，给所需周期。
由单零点和核界，$\langle |H_{\Phi,y}|\rangle$ 满足 $\int (1+|y|)^m\langle |H_{\Phi,y}|\rangle\,d^2y\le C_m\varepsilon$，$m$ 任意固定。

写 $w=\Phi\bar v$。用 AH3 的 (AH5) 逐个 $y$ 计算，在 $|\xi|<1/4$ 有
$$
 \widehat{L_\Phi v}(\xi)=T_\Phi(\xi)\widehat w(\xi),
 \quad T_\Phi(\xi)=
 \int e^{2\pi i\xi\cdot y}
  \sum_{\gamma\in\Gamma}(H_{\Phi,y})_\gamma Q_{-\gamma}
             e^{\pi(\xi\cdot\gamma+i\det(\xi,\gamma))}\,d^2y .        \tag{GB2}
$$
公式只需 $v$ 为有界最低能级场。可先在 $z$ 作周期磨光，对紧频测试去掉磨光再对 $y$ 积分。左侧用每胞 $L^1$ 收敛及测试函数的迅降，右侧用格系数的高斯衰减和矩界。由格系数高斯下降及上述矩界，符号每个固定阶光滑范数都是 $O(\varepsilon)$。同样，平移相位在两个 Fourier 系数中抵消。旋转同时转动 $\xi$，对参数求导也有相同界。对模板取六重旋转或保持其零点格的镜像加复共轭，都只改变常相位，由相同零点和周期性可知。故 $T_\Phi$ 在六重旋转下不变，对该镜像 $S$ 有
$$
                   T_\Phi(-S\xi)=\overline{T_\Phi(\xi)} .
$$
直接地，$H_{\Phi,S y}(S z)=\overline{H_{\Phi,y}(z)}$，把和中的 $\gamma$ 变为 $-S\gamma$ 即得。旋转和共轭关系对轨道上所有模板按其晶向成立。

取 $v=\Phi$，则 $\widehat w$ 在零窗为 $\delta_0$，故胞平均的一次条件给 $\Re T_\Phi(0)=0$。由镜像可知虚部也为零。
六重对称使二阶齐次项为 $a|\xi|^2$，由镜像 $a$ 实。奇次项为零。把符号分成实偶部分和余下的至少四阶消失部分。对两者分别用 (AH6) 的 $Z_{\Phi,j}$。对第二部分，$Z$ 至少三阶消失，(AH7) 的证明完全不变。对第一部分，$Z(-\xi)=\overline{Z(\xi)}$，且 $Z(0)=0$。其逆变换核实值。这时取 $\Re J_{\Phi,j}$，它只作用于 $\Re(\Phi\bar v)$。当 $v=\Phi$ 时低频仅有常数，当 $v$ 为切向时低频整个为零。后一事实只须将三角态的模平方沿群轨道求导，它在整个轨道的小频窗内都只有系数一的原点质量。因此两个部分的实泛函均满足 (AH7)，右侧常数因子 $M$ 可换成 $\varepsilon$。

现在以 $\phi$ 作 (AH6) 前后的空间平均，对每个样本在其原点最佳拟合 $\Phi$ 展开 $\mathcal B_\varepsilon(p)$。常项为零，因为周期函数均值为零。余项在期望后至多 $C\varepsilon d_*^2$，这是 GF 的二阶导数矩界和 (AH8) 的直接应用。具体地二阶导的核可用与样本无关的正测度控制，令两个增量位置为 $x+y,x+z$，用 Cauchy–Schwarz 将期望控制为
$C(1+|x|+|y|+|z|)^C d_*^2$，再用核的矩和 $\phi$ 迅降。一次项中 $v=p-\Phi$，后者可由胞平均条件去掉。代入 (GB2)，由 (AH9) 的两次重定心和 (AH7) 的实部版本，一次项的期望亦至多 $C\varepsilon d_*^2$。在新中心按同一可测规则拟合，$\tau_{e_j}\Phi(p)$ 与 $\Phi(\tau_{e_j}p)$ 在单位盘的距离不超过两次拟合各自的误差之和。因此 (AH7) 和 (AH8) 控制更换模板的代价，重新选择后的期望由平稳性消去。这证明 (GB1)。

### GB2　整通量、平面与固定场强

采用 AB1 的平面证书与全纯刚性输入，即 [DFS] 推论 2.2 的 (W1)–(W4)、定理 2.5 与引理 2.7–2.8，证书状态见该文备注 2.3 和附录 D。这里只需平面版 (AH10)。存在 $\varepsilon_0>0$，对每个固定 $0<\varepsilon<\varepsilon_0$，有
$$
                         e(\varepsilon)= e_\triangle(\varepsilon).
                                                                         \tag{GB3}
$$
右边为 GF 的完整三角支。平稳极小律几乎必然支在该支的相位、磁平移与旋转轨道上，允许取向混合。任意正整数通量、任意周期形状与相位下，平均能不小于此值，等号当且仅当场本身属于该轨道并满足给定周期条件。在每一通量下均有某个格形取等号。这里没有假设场的零点排成晶格，亦未预先截断能级。

取平稳极小者 $u$，$p=Pu$，$q=p/a_\varepsilon$。按 GF 的先验界，$q$ 有与小参数无关的确定上界，$u=U_\varepsilon(p)$。先依 (GF8) 选定含所有这些输入的有界球，再统一缩小其余各式所需的参数上限。所以
$$
 \begin{split}
 e(\varepsilon)-e_\triangle(\varepsilon)
 &= \frac{\mathbb E\big[|q(0)|^4-2b_\triangle |q(0)|^2+b_\triangle\big]}
          {2 b_\triangle^2}+\mathbb E\mathcal B_\varepsilon(q)(0)\\
 &\ge (c-C\varepsilon)d_*^2
 \end{split}
$$
由 (AH10)、(GB1)，拟合用于 $q$。完整三角支均匀磁平移加独立均匀常相位给平稳竞争者，故左侧非正。小参数时只能取等号，解析延拓给 $q$ 几乎必然为单个全平面三角态。高能级解的唯一性恢复完整场。反过来支在此轨道上的平稳律由空间平均有相同能量。
同样的随机化将每个磁周期竞争者化成平稳场。取等号就使原场在上述轨道上，而指标 $N$ 的任一三角子格容许该场及相应相位。事实上兼容的格只能是取向相合的子格，因为投影零集的平移周期必须保持三角格本身。对相合子格，两条基向量的相位都可任择，通过磁平移的交换子同时调整即可。

按 GF1 的换算，$b$ 在一的某个固定左邻域内，
$$
 g(b)=(1-b)^2 e_\triangle(2\pi(1-b)/b),\qquad
             f(b)=\tfrac14+\tfrac12g(b).                             \tag{GB4}
$$
这里 $g$ 用 [CK] (1.5) 的冻结密度，$f$ 用 [AS] (1.13)。该式给出本邻域内的实解析刻画。三角支实解析性只需在单胞上用 GF 的压缩方程，非线性是实解析多项式，振幅方程在极限正根的一阶导数不为零。此解析性只说左邻域。对其中任何 $\varepsilon>0$ 的该支，高能级部分不为零，否则方程要求 $(|u|^2-1)u=0$，与非恒定连续模矛盾。由 GF2，固定该参数时，对任意达到热力学值的自由大方盒列，典型固定窗在 $H^1$ 距离下依概率靠近该完整支，因所有极限律都支在闭轨道上。对内域光滑解若另有统一的局部正则性，结论可提升至相应强拓扑。

### GB3　固定外场比例的样品内部

令 $\Omega\subset\mathbb R^2$ 为固定光滑有界单连通样品。取 [CK] (1.3) 的二维变场泛函，记 $\kappa$ 为其小参数的倒数，
$$
 \int_\Omega \Big(
  |(-i\nabla-b\kappa^2 A)\psi|^2+\tfrac12\kappa^2(1-|\psi|^2)^2
                   + b^2\kappa^4|\operatorname{curl}A-1|^2\Big).
                                                                    \tag{GB5}
$$
本节 $\psi$ 专指样品序参量。取任意一列全局极小者，$b<1$ 固定于 GB2 的区间，$\kappa\to\infty$。以 $X=\kappa\sqrt b\,x$ 放大。设 $E_\kappa$ 为放大域中的方块，边长趋无穷，方块可依赖极小者，方向任意。也可取整个放大域。均匀抽取其中一点，则在任意固定半径盘并取局部规范后，场对
$$
          \big(\psi,\ \kappa\sqrt b\, A\big)
$$
在 $C^k$ 中到以下轨道的距离依概率趋零（$k$ 任意固定），
$$
 \left(\sqrt{1-b}\ U_\varepsilon(a_\varepsilon\Phi)
                    (X/\sqrt{2\pi}),\quad A_0(X)\right),\qquad
                \varepsilon=2\pi(1-b)/b,                             \tag{GB6}
$$
$\Phi$ 遍历全部三角态。坐标已将抽取点移至原点，$\psi,A$ 均按放大坐标取值。对每个固定窗，概率趋一时，实际涡旋在任意给定小容差内逐个对应于面积 $2\pi$ 的三角格，容许边界容差带。它们在窗内简单且绕数为一。取向允许随中心改变。结论不要求送 $b$ 到一。

证明如下。在放大域记 $a=\kappa\sqrt b\, A$，$h=\operatorname{curl}_X a-1$。乘常数后能量密度为
$b|D_a\psi|^2+\tfrac12(1-|\psi|^2)^2+b^2\kappa^2 h^2$。
与正常态比较，振幅截断，并对 $a$ 作一阶变分，得
$$
 |\psi|\le1,\qquad
 \|D_a\psi\|_2\le C\kappa,\quad \|h\|_2\le C,\qquad
 |\nabla h|\le (b\kappa^2)^{-1}|D_a\psi|.
$$
若采用 Coulomb 规范，仍可允许任意紧支扰动后再变换规范。将 $h$ 拉回固定样品，其 $H^1$ 范数至多 $C/\kappa$，所以放大域上 $\|h\|_4\le C/\sqrt\kappa$。

在距边界趋无穷的中心，任意固定盘上可取
$a=A_0+\nabla^\perp v$，$\Delta v=h$，$v$ 在稍大盘取零边值，差的无旋部分由相位吸收。因此误差为局部 $W^{1,4}$ 小量。标量方程为
$b D_a^2\psi=(1-|\psi|^2)\psi$。
先以截断乘 $\psi$ 作测试得固定内盘上的局部 $H^1$ 界，然后用散度为零和 $a$ 的局部有界性得 $W^{2,2}$ 界，再得任意有限 $p$ 的 $W^{2,p}$ 界。由磁场方程 $\nabla^\perp h$ 等于电流 $\Re(\bar\psi D_a\psi)$ 乘 $-(b\kappa^2)^{-1}$，其中 $\nabla^\perp=J\nabla$，对 $h,v,\psi$ 交替用内估计，得局部任意固定阶导数有界，且 $h$ 连同全部这些导数趋零。
为在不同半径上相容，最后统一选径向规范
$$
 a(X)=A_0(X)+JX\int_0^1 t h(tX)\,dt .
$$
上述估计仍保持，因为规范变换的梯度是两个势的差，固定内盘上在每一固定阶趋零。以上论证也给任意固定内盘上的一致估计，只需中心离边界超过盘半径加一。

抽到距边界有界的中心的概率趋零，因为方块内这样的点必接近方块边界，整个样品情形用光滑边界。赋予独立均匀常相位，径向规范下可沿子列取局部光滑极限律。严格地，在中心到边界距离以内取一半半径使用径向规范，外部截到零，半径依概率趋无穷。中心平移固定 $y$ 对中心分布只引起趋零的总变差，在以概率趋一成立的两中心均有任意预定大盘的事件中，两径向规范的相位差梯度为 $a_{\rm new}(X)-a_{\rm old}(X+y)$，它在固定交叠盘中趋于 $-A_0(y)$，故极限正是在磁平移下平稳的场。任意极限样本（取支集）都在 $A_0$ 下对所有紧支标量变分极小。若一光滑扰动严格降能，局部强收敛即使原样本也能用同一扰动在不变动 $a$ 的情况下降能。用稠密性扩至紧支 $H^1$ 变分。

这样的极限律达到冻结平面的体能。将边长 $L$ 方盒内部换成固定的 (GB6) 三角支，宽一边带光滑过渡回原场。磁动能的乘积法则及两场统一局部界给过渡费用 $O_b(L)$，在期望下也如此。局部极小性遂给平均能不超过 $g(b)+O_b(1/L)$（减去共同的常数 $1/2$），令 $L\to\infty$。由 (GF2)、(GB3) 得每个子列极限律都支在 (GB6) 上。闭轨道的概率断言随之成立。

最后说明完整支的零点。以 $\Phi$ 的一枚零点为心。六十度旋转将 $\Phi$ 乘相应的非平凡六次单位根，因为规范下的全纯因子在原点为单零点。对 $U_\varepsilon$ 的协变性使该点仍是零点，全部格移同理。在每个固定盘，GF 的一致小量和方程给余项在 $C^1$ 为 $O(\varepsilon)$（先用内盘椭圆估计，原点可任取磁平移中心）。缩小一次 $\varepsilon_0$，则每个小零点盘内导数都接近一个可逆保向线性映射，故单射且取向为正。每胞的其余闭集上模有正下界。这两项对 $C^1$ 微扰均保持，零点的存在由边界度数给出。将观测盘略加大即可得所述逐点结论。

用 $n_+(E)$ 计 $E$ 内保向简单零点，允许为无穷。上述结论还给
$$
 \liminf_{\kappa\to\infty}\frac{n_+(E_\kappa)}{|E_\kappa|}
                          \ge\frac1{2\pi}.
$$
确实，对固定大 $L$，内缩 $L$ 后的中心几乎都在好事件上，半径 $L$ 盘内有至少 $L^2/2-O(L)$ 个这样的零点，常数由三角格的固定胞径给出。按中心积分，每个零点贡献至多 $\pi L^2$，令 $L\to\infty$ 即得。没有给坏窗中的零点总数上界。

### GB4　严格占据与可截断质量

[AS] 第 7 页还问能否按 $b$ 与一的距离估计被占据的朗道能级数。这里分开回答非零分量的个数和固定精度所需的截止。以下取 $\Pi_n$ 为第 $n$ 级投影，最低级从零起。胞上范数均取平均。

**非零分量。** 对任意 $\varepsilon>0$，方程 (GF4) 的每个非零磁周期解都占据无穷多个能级。该陈述只需方程，甚至无须三角性或平面证书。事实上，磁周期胞上 $H$ 为紧流形上的非负椭圆算子，由 $H=a^*a$ 和 $aa^*=H+4\pi$，降阶算子 $a$ 将任意正特征值减去 $4\pi$ 且不消去该向量，所以特征值为 $4\pi n$。若 $u$ 仅用至 $n$ 级，$a^{n+1}u=0$。在整平面提升后
$$
   u=e^{-\pi |z|^2/2}F(z,\bar z),\qquad
     F(z,w)=\sum_{j=0}^n f_j(z)w^j ,
$$
$f_j$ 整，这是因为共轭掉高斯后的 $a$ 正比于 $\partial_{\bar z}$。方程使 $|u|^2u$ 同样只用至 $n$ 级。故
$$
    e^{-\pi zw} F(z,w)^2 F^*(w,z)=G(z,w),\qquad
    F^*(w,z)=\sum_{j=0}^n\overline{f_j(\bar w)}z^j,
$$
$G$ 对 $w$ 为次数至多 $n$ 的多项式。此恒等式由 $w=\bar z$ 处的等式逐项比较实解析展开得到，故在两独立复变量上成立。
取 $n+2$ 个不同的 $z$，各使 $F(z,\cdot)$ 和 $F^*(\cdot,z)$ 都非恒零。这只需避开第一组系数的公共零点和第二式某个非零多项式的根。对每个这样的 $z$，整函数 $e^{-\pi zw}F^*(w,z)$ 是有理函数 $G/F^2$，故为多项式。所以这些 $F^*(\cdot,z)$ 为不同指数的非零指数多项式，必线性无关（用常系数微分算子消去其余各项即可）。但它们均在同一至多 $n+1$ 维空间，矛盾。

**三角支的尾质量。** 令 $\varepsilon$ 为 GF1 的小参数，$K$ 为非负整数，
$$
 m_K(\varepsilon)=\frac{\|\Pi_{>K}u_{\triangle,\varepsilon}\|_2^2}
                            {\|u_{\triangle,\varepsilon}\|_2^2}.
$$
有严格正数 $T_K$，使
$$
 \sqrt{m_K(\varepsilon)}=\varepsilon\sqrt{T_K}+O(\varepsilon^2),
 \qquad
 \lim_{K\to\infty}T_K^{1/K}=\tfrac12 .                              \tag{GB7}
$$
第一项余量对所有 $K$ 一致。特别地，若 $K\to\infty$ 且 $K\le(2-\eta)\log_2(1/\varepsilon)$，$\eta>0$ 固定，则
$m_K(\varepsilon)=\varepsilon^2 2^{-K+o(K)}$。对 $0<\gamma<2$，使尾质量至多 $\varepsilon^{2+\gamma}$ 的最小截止为 $(\gamma+o(1))\log_2(1/\varepsilon)$，以 $\gamma$ 两侧两个任意接近的固定参数夹逼即可。未声称在固定非零 $\varepsilon$ 下令 $K$ 任意增大仍有同一指数率。

单胞各级为一维，归一向量为
$\Phi_n=(a^*)^n\Phi/\sqrt{(4\pi)^n n!}$，由 GF7 及升降关系可知。令 $\Gamma=\mathcal L^*$，将平面向量识别为复数。于是
$$
 c_n=\langle\bar\Phi_n |\Phi|^2\Phi\rangle
     =\frac{1}{\sqrt{n!}}\sum_{\ell\in\Gamma}
                e^{-\pi|\ell|^2}(\sqrt\pi\,\ell)^n,\qquad
 T_K=b_\triangle^{-2}\sum_{n>K}\frac{|c_n|^2}{(4\pi n)^2}.             \tag{GB8}
$$
确实，将 $|\Phi|^2$ 展开为 Fourier 级数，用
$a(e^{2\pi i\ell\cdot x}\Phi)=2\pi\ell\,e^{2\pi i\ell\cdot x}\Phi$，
其余两个周期系数的乘积为 $e^{-\pi|\ell|^2}$，见 (AH5)。绝对收敛允许逐阶求导。由对称性，$6\nmid n$ 时 $c_n=0$。用 GF7
$r_\varepsilon=-\varepsilon a_0^3 R(|\Phi|^2\Phi)+O(\varepsilon^2)$
及投影收缩即得 (GB7) 第一式。

为同时控制 (GB8) 中的振荡与长空档，考虑整函数
$$
 F(z)=\sum_{n\ge0}\frac{c_n z^n}{\sqrt{n!}}
     =\sum_{\ell\in\Gamma}e^{-\pi|\ell|^2+\sqrt\pi\,\ell z}.
$$
配方给 $|F(z)|\le C e^{|z|^2/4}$，因为平移格高斯和有界。若 $z=2\sqrt\pi\,\bar m$，$m\in\Gamma$，则
$$
                         F(z)=b_\triangle e^{|z|^2/4}.
$$
这是因为 $\Im(\ell\bar m)$ 为整数，且三角倒格是原格的旋转像。由半径 $\sqrt{2n}$ 的 Cauchy 估计和 Stirling 公式，
$|c_n|\le C(1+n)^{1/4}2^{-n/2}$，给出所需上界。

反向沿一条固定原始格射线取上述特殊 $m$，使
$\lambda=|z|^2/2=K+2K^{2/3}+O(\sqrt K)$，
取最近整数倍即可。设 $p_n=e^{-\lambda}\lambda^n/n!$。精确取值给出
$$
                   b_\triangle\le\sum_n |c_n|2^{n/2}\sqrt{p_n}.
$$
在 $|n-\lambda|>K^{2/3}$ 上右侧贡献为 $o(1)$。确实指数型母函数
$\sum p_n e^{t(n-\lambda)}=\exp(\lambda(e^t-1-t))$
用 $t=\pm c K^{-1/3}$ 给指数小尾概率，$n\le 3K$ 时用 Cauchy–Schwarz 和上述多项式界，$n>3K$ 后用相邻项比的几何界。故窗内至少一个 $n$ 满足 $|c_n|2^{n/2}\ge c/K$。它严格大于 $K$ 且为 $K+O(K^{2/3})$。代入 (GB8) 得到 (GB7) 另一方向，也给每个有限 $K$ 的正性。

还有一个更窄窗口的结论。令 $W(z)=e^{-|z|^2/2}|F(z)|^2$。上面级数换指标给
$F(z+2\sqrt\pi\,\bar m)=e^{\pi |m|^2+\sqrt\pi\,m z}F(z)$，
故 $W$ 光滑周期且 $W(0)>0$。在半径 $\sqrt{2\lambda}$ 的圆上取其均值，
$$
    A(\lambda)=\sum_{n\ge0} a_n p_n,\qquad a_n=2^n|c_n|^2 .
$$
当 $\lambda\to\infty$，$A(\lambda)$ 趋于严格正的胞平均，因为周期 Fourier 级数绝对收敛，每个非零频率的圆平均由一维 Riemann–Lebesgue 引理趋零（投影密度为反正弦律）。令 $\lambda=K$，以 $a_n p_n/A(K)$ 为概率，$(n-K)/\sqrt K$ 的矩母函数为
$$
    \exp\{K(e^{t/\sqrt K}-1-t/\sqrt K)\}
      \frac{A(Ke^{t/\sqrt K})}{A(K)}
           \longrightarrow e^{t^2/2}.
$$
故依分布趋于标准正态。于是每个固定 $\zeta>0$ 对充分大 $K$ 在 $(K,K+\zeta\sqrt K)$ 中必有 $a_n\ge c_\zeta>0$。结合 Cauchy 上界，再令 $\zeta\downarrow0$，得
$\log_2 T_K=-K+o(\sqrt K)$。
因此对 $L=\log_2(1/\varepsilon)$，上述最小截止为 $\gamma L+o(\sqrt L)$，只需取 $K$ 为 $\gamma L\pm\zeta\sqrt L$ 附近的整数比较。

## BP　自对偶涡旋的选择和一致的近临界区

### BP1　模型、条件与结论

把内磁场也作为未知量。全节用 $D_j=\partial_j-iA_j$，$P_A=D_1+iD_2$、$B=\operatorname{curl} A$，$\rho=|\psi|^2$。以下使用 [Ma] 的平面比较输入，具体列在 BP3。尤其依赖该稿的谱乘子和有矩余项论证。先区分两个问题。

* 令 $\lambda=1/(2\kappa^2)$，$\gamma=1-\lambda$，$0<\lambda<1$，外场 $h=1-\gamma\eta$。Gibbs 体能是
$$
     \mathcal E=\left\langle |D_A\psi|^2-\rho+\tfrac12\rho^2
                                      +(B-h)^2/(2\lambda)\right\rangle. \tag{BP1}
$$
* 当 $\lambda=1$，在**全部**自对偶场
$$
                    P_A\psi=0,\qquad B=1-\rho                         \tag{BP2}
$$
中最小化 $\langle\rho^2/2-\eta\rho\rangle$。等价的定密度问题是给定 $\langle\rho\rangle=d$，在同一类中最小化 $\langle\rho^2\rangle$。以下的等价只在所证小正参数区间内，且使用优化后重新确定的 $d$。自对偶本身在临界点不选形状。

角括号表示周期平均或规范等价类上平移平稳律的期望。第一问题还取自由大方盒的体极限。第二问题的平面类取有界光滑自对偶场的平稳律，逐样本有界即可，包括一切周期场。

**结论。** 存在与材料参数和通量都无关的 $\eta_*>0$，使 $0<\eta<\eta_*$ 时，第一问题的精确体能为
$$
 \gamma\eta^2\,\mathfrak j(\lambda,\eta),\qquad
 \mathfrak j(\lambda,0)=-1/(2b_\triangle).                            \tag{BP3}
$$
$\mathfrak j$ 是附着于 $0\le\lambda\le1,\ \eta=0$ 的实解析函数，由下面的单通量三角胞方程给出。第二问题自由密度时的最小值为 $\eta^2\mathfrak j(1,\eta)$。两题均由相应的三角分支达到，任意正整数磁通数在允许调整周期时均可达到。周期等号恰为同一支的相合重复，允许规范和保向刚体运动。平稳等号恰为支在相应轨道的平稳律。第一题平稳取等号的陈述用 [Ma] 命题 5.2 的有界光滑取等号律口径。

在第二题，所有充分小的固定 $d>0$ 亦有此结论。精确最小值可参数表示为
$$
 d=-\partial_\eta\{\eta^2\mathfrak j(1,\eta)\},\qquad
 \min\langle\rho^2\rangle=2\eta^2\mathfrak j(1,\eta)+2\eta d
                            =b_\triangle d^2+O(d^3).                 \tag{BP4}
$$
其平均磁感应强度为 $1-d$，每一个通量子的面积为 $2\pi/(1-d)$。等号要求每个原胞一枚简单涡旋。这里没有假设各涡旋的位置、简单性或最小距离。

[Ma] 定理 7.3 已给出第一题逐个固定 $0<\lambda<1$ 的结论。新的困难是 $\lambda\to1$ 时形状选择的能标退化。即使已有每个固定参数的定理，也没有理由使其邻域包含一条固定 $\eta$ 的曲线。下面证明对整条曲线的比较，直接包括自对偶约束。关键一步是在比较恒等式中只截去大振幅部分，在原能量中保留全部正平方和大振幅代价。这样无需对自对偶模空间预设与 $\sqrt\eta$ 同阶的振幅界。


### BP2　解开单胞中的两个退化参数

由磁导数交换关系，(BP1) 对平稳或周期场等于
$$
 \left\langle |P_A\psi|^2+
   \frac{(B-h+\lambda\rho)^2}{2\lambda}
                   +\gamma(\rho^2/2-\eta\rho)\right\rangle .
$$
只在有界光滑场使用这个恒等式。把物理坐标 $X$ 换成 $x=\sqrt{\tau}X$，联络按一形式换元，此后 $B$ 为新坐标的曲率，原感应强度是 $\tau B$。设 $u=\psi/\sqrt\eta$，$r=|u|^2$，$D=P_Au$，$m=\tau B-h+\lambda\eta r$，$V(r)=r^2/2-r$。归一化密度为
$$
 J=\left\langle A_*|D|^2+B_* m^2+V(r)\right\rangle,\qquad
 A_*=\frac{\tau}{\gamma\eta},\qquad B_*=\frac1{2\lambda\gamma\eta^2}.  \tag{BP5}
$$
在 $\lambda=1$ 则限制 $D=m=0$，取 $J=\langle V(r)\rangle$。只在构造参考场时调节 $\tau$，同参数下比较时一律用参考场的 $\tau$。

在单位面积三角环面上取曲率 $2\pi$ 的参考联络 $A_0$，如 [Ma] §1–2，固定边相位使归一化全纯截面 $T$ 在原点有单零点。$P_{A_0}$ 从 $T^\perp$ 到全部截面同构，按一阶算子理解。这由一维核与 $[P_{A_0},P_{A_0}^*]=4\pi$ 得出。规范取周期 Coulomb 增量，常一形式用平移消去，常相位取 $\langle\bar T u\rangle=a>0$。在单胞作以下精确坐标变换，以 $a,D,m$ 为独立变量，
$$
 \begin{split}
  \tau&=(h+\langle m\rangle-\lambda\eta\langle r\rangle)/(2\pi),\\
  A&=A_0+J_0\nabla\Delta^{-1}
  \{m-\langle m\rangle-\lambda\eta(r-\langle r\rangle)\}/\tau,\qquad
  P_Au=D .                                                        \tag{BP6}
 \end{split}
$$
$J_0$ 表示正向直角旋转，$\Delta^{-1}$ 在零平均子空间取值。基点是 $\eta=0$，$D=m=0$，$u=aT$，$a$ 在 $a_0=b_\triangle^{-1/2}$ 附近。联络对 $u$ 的导数在基点为零，故上式由解析隐函数定理唯一可解，且对 $\lambda\in[0,1]$ 一致。可用 $H^{s+1}$ 的 $u$ 和 $H^s$ 的 $D,m$，$s>2$ 为整数。

令 $F=\langle V(r)\rangle$。以实 $L^2$ 配对记梯度。写 $D=\gamma\eta w$、$m=\lambda\gamma\eta^2 q$，在取梯度后才作此代换。全部驻点方程为
$$
 \begin{split}
  F_a+\gamma\eta\|w\|_2^2\tau_a&=0,\\
  2\tau w+F_D+\gamma\eta\|w\|_2^2\tau_D&=0,\\
  q+F_m+\gamma\eta\|w\|_2^2\tau_m&=0 .                              \tag{BP7}
 \end{split}
$$
这些梯度在同一 $H^s$ 空间解析。具体地，(BP6) 对 $u$ 的线性化是固定增广同构 $(P_{A_0},\langle\bar T,\cdot\rangle)$ 加一个零阶小扰动，后者及实伴随在 $H^s$ 上有小范数，因乘法、平均和 $\nabla\Delta^{-1}$ 及其伴随均有界。故解算子及作用于光滑或 $H^s$ 数据的伴随用相应 Neumann 级数即可。其余链式因子为同一类乘法与积分算子。

在 $\eta=0$ 第一式为 $2b_\triangle a^3-2a=0$，在 $a_0$ 的导数为四。后两式对 $w,q$ 的导数为对角的 $2\tau,I$。这就给出一致的解析解。不同正则度的解由局部唯一性相合。以下估计只需有限多阶，先将 $s$ 取得足够大。逐点光滑也由椭圆方程得到。常联络方向确可由平移消去，因为常曲率联络平移后在平直部分的改变量为平移矢量经可逆反对称矩阵的像，周期增量平均仍为零。旋转六十度保留此分支，故平均能对剪切的一阶导为零，迹方向由 $\tau$ 的驻点处理。固定单胞内对场及一切仿射胞应变都驻定。到 $\lambda=1$ 时驻定按约束或乘子理解。将解代回得到
$$
 \mathfrak j=F+\tau\gamma\eta\|w\|_2^2+
                           \lambda\gamma\eta^2\|q\|_2^2/2 .
$$
特别地，在自对偶端点 (BP6) 以 $a$ 参数化同一三角形状、单通量的小解族。固定物理自对偶场而改变 $\eta$ 只是改变 $u$ 和 $a$ 的归一化，仍属于这族。故在驻点对未归一化最小值求导给 (BP4) 的第一式，$d=\eta/b_\triangle+O(\eta^2)$ 可逆。一旦自由密度的比较得证，等密度比较及等号立即跟随。单零点和其余胞内无零点由 $C^1$ 接近、旋转协变与紧性，如 GB3。


### BP3　平面比较的具体输入

写 $b=b_\triangle$，$U=T/\sqrt b$。采用 [Ma] 修订稿第 2–4、6–7 节的下列输入。式号在本小节指该稿。$W_\ell$ 为沿线段平行移动的两点积，$C_\ell=b^{-1}e^{-\pi|\ell|^2/2}$，$H$ 为在径向规范下除去高斯的对称乘积的四次全纯系数，均按 (8) 附近的定义。$\mathcal N$ 为 (8) 中的 $N_{L_*}$，对平稳场取期望，$\mathcal N[\cdot,\cdot]$ 取实对称极化。$\alpha$ 为该稿 $|H|^2$ 项系数的两倍，严格正。

1. 由命题 4.1 式 (4.1)，存在两个系数 $p_1,p_2$，点乘在复数上取实内积，使
$$
 \langle V(r)\rangle+\frac1{2b}
  =\tfrac12\mathcal N[W-C]+\tfrac{\alpha}{2}\langle |H|^2\rangle
                    +\langle p_1\cdot D+p_2(B-2\pi)\rangle.           \tag{BP8}
$$
对光滑有界集，核及两阶变分有任意多项式矩。另需一个简单的缩放界。在联络的曲率各所需阶有统一界、$u$ 的协变导数含零阶为 $O(\sqrt L)$ 时，$L\ge1$，
$$
                  |p_1|\le C L^{3/2},\qquad |p_2|\le C L^2 .          \tag{BP9}
$$
取该命题证明中的具体系数即可。交换位移从两个或四个带荷因子的乘积开始，微分端点抽出 $P_Au$ 时少一个因子，曲率项不增因子，线段相位模为一。四次系数的局部计算从四个因子开始，抽出一种误差后同样计次。分部积分仅重新分配导数。因此也可把 $u/\sqrt L$ 代入，按二次、四次分别还原。

2. $\mathcal N$ 非负，并控制
$$
 \int_{|\ell|\le1}\left\langle|\chi(\partial)W'_\ell|^2\right\rangle\,d^2\ell
                                                    \le C\mathcal N[W'].
$$
$\chi(\partial)$ 表示空间 Fourier 乘子，光滑符号支于小原点邻域，在更小邻域等于一。这是引理 7.2 开头的谱界。在 $W(U)-C$ 上 $\mathcal N$ 为零，且对仿射胞应变的一阶变分也为零，因非零倒格节点为双零点。使用第 3 节式 (5) 前后的精确与线性分类。对有界全平面最低能级场，
$$
               H=0,\qquad \chi(\partial)(r-1/b)=0                    \tag{BP10}
$$
蕴含属于 $U$ 轨道，其多项式增长线性化解只有四个轨道切向。第二式在精确分类中已足以把多项式增长的场变为有界场。取非负 Schwartz 核 $\omega$，原点为正，积分一，Fourier 支在 $\chi=1$ 内（小频函数逆变换的模平方）。则 $\omega*r=1/b$，局部均方有界，最低能级内估计给逐点有界。

3. 采用第 6 节的物理版引理 6.1 及 (6.3)–(6.6) 的重构。记
$$
 v=(u,D_1u,D_2u)^t,\quad S=vv^*,\quad j_i=\Im(v^* D_i v),\quad n=(S,j,B).
$$
参考场用 BP2 的分支。在固定半径 $R_0\ge 12$ 的盘上，记 $d(x)$ 为 $n$ 到参考轨道的 $C^2$ 距离，此后与 (BP4) 的平均密度区分。平移与旋转同时作用在张量分量上。设可观测量和局部重构满足 BP4 所证的传播界，包络为 $E$，包括好拟合处的参数速度控制与远处失配的代价。对光滑有界集上的不变有矩密度，若参考场上胞平均、场一阶变分、仿射胞应变变分均为零，且密度及所需导数有 $O(\eta)$ 界，则期望为 $O(\eta\langle E^2\rangle)$。这里还需要 (6.1) 型拟合估计。下文说明用于截断后的精确版本。参考场假设由 $T$ 的简单零点、强度的离散稳定子和 (BP6) 的光滑依赖保证。具体地，极限轨道在单位盘上的三个切向独立，否则解析延拓产生连续对称。紧性给一致正 Gram 下界。并有 $|v|$ 在参考场上一致离零。

具体地，[Ma] 第 4–5 页引理 2.2 用到了 [O] 特定的模 36 插值构造、无限纠正的逆和定量的二阶接触下界。单引 [O] 的定理 1.2 结论不足。这里还使用该节所引 [O] §§3–6 的插值与接触界。这些输入包含 [Ma] §2 的数值及解析前提，不把该文的无界参数一致性、约束极小性或新的谱证书作为输入。

### BP4　局部控制与截断

实际上证明下面的稳定性。固定 $\lambda\in(0,1]$。在物理坐标中取有界光滑、平稳的 Euler 场
$$
 -D_A^2\psi=(1-\rho)\psi,\qquad
        \nabla B=2\lambda J_0\Im(\bar\psi D_A\psi).                  \tag{BP11}
$$
第一题只需 $|\psi|,|B|\le1$ 的场。在 $\lambda=1$ 只取 (BP2)，自动满足 (BP11)。存在与参数无关的 $c>0$，对所有充分小的 $\eta>0$ 有
$$
                   J-\mathfrak j(\lambda,\eta)\ge c\langle d^2\rangle .
                                                                          \tag{BP12}
$$
$d$ 在 (BP5) 的放大坐标取值。

先解释充分性。[Ma] 命题 5.2 中自由方盒紧性与平稳取等号部分在每个固定正参数下使用。只需 $h<1$ 的存在和 Euler 方程，不用其中依赖材料常数的近临界振幅估计。该处 (5.5) 的圆盘迭代在固定参数给局部有界性，足以取极限。若某支撑点有不为零的紧支一阶变分，取足够小的固定带号扰动，在一个圆盘内严格节省能量。在定心径向规范中允许调常相位，局部 $C^1$ 邻域内同一扰动仍节省至少 $c>0$，该邻域概率 $p>0$。在大方盒中取正密度的不相交同半径圆盘，邻域事件发生即在盘内按局部规范加紧支扰动，盘缘不变，可共同实施。逐样本的方盒下确界不超过旧能量减去 $c$ 乘成功盘数，取期望后每面积节省有正下界，矛盾。不需独立性或可测选择一系列变分。对任意有限能量的磁周期场先限制到方盒，令边长趋无穷即得下界。等号场在本环面上对所有场变分极小，截模和 Coulomb 局部椭圆正则性给光滑，才作均匀平移。此举也处理不在原始光滑平稳类的周期竞争者。

由径向截断得 $|\psi|\le1$。对物理场记 $q=1-B-\lambda\rho$，直接由 (BP11) 得
$$
 (\partial_1+i\partial_2)q=-2\lambda\bar\psi P_A\psi,\qquad
    (-\Delta+2\lambda\rho)q=2\lambda(|P_A\psi|^2+\gamma\rho^2).
$$
对复共轭和反向联络同理。两个负部为有界次调和函数，故为常数，非零场上只能为零。恒零样本的能量非负，不可能有正概率，因为其余部分条件化后也是竞争者，且参考值严格负。自对偶的非零有界场亦由标量方程得 $\rho\le1$（$\Delta\rho\ge2(\rho-1)\rho$），零场有 $B=1$。从而上述界足用。若 (BP12) 给出 $J=\mathfrak j$ 时的等号，平稳性和连续性给所有盘距离为零。相交盘的参考场相合，由轨道嵌入和 [Ma] (6.3) 的规范重构给全平面相合。周期场随机平移即为平稳竞争者，先得普遍下界，取等号时也必属于该轨道。单胞给出相合重复，验证 BP1。

以下返回放大坐标。设
$$
 R(x)=\int_{\mathbb R^2} e^{-\sqrt{1+|y|^2}}r(x+y)\,d^2y,\qquad
 \mathcal D=\langle d^2\rangle .
$$
有 $R(x+z)\le e^{|z|}R(x)$，各阶导数模至多 $C_j R$。由 (BP11) 和物理界，放大后的 $B$ 及导数有统一界，并有
$$
 |D_A^j u(x)|\le C_j\left(\int_{B_2(x)}r\right)^{1/2},\quad
 d(x)^2\le C\left(1+\int_{B_{R_0+2}(x)}r^2\right),\quad
 \langle(R-C_0)_+^2\rangle\le C\mathcal D .                          \tag{BP13}
$$
在第一式 $D_A^j$ 表任意 $j$ 阶协变导数。取盘内 Coulomb 规范由曲率界得 $W^{1,p}$ 势界，利用未除 $\sqrt\eta$ 的标量方程和磁场一阶方程自举，再对 $u$ 用线性内估计。最后一式由 $r(x)\le C+d(x)$ 和卷积给出。这里及以下 $C_0$ 取得比所有参考场的 $R$ 上界以及卷积中的常数上界大一。

令 $g$ 为 $[0,\infty)$ 上光滑截断，在 $[0,1]$ 为一，在 $[2,\infty)$ 为零，取值在 $[0,1]$。对 $L>2C_0$ 置
$$
 g_L=g(R/L),\qquad u_L=g_L u,\quad r_L=|u_L|^2,\quad
 D_L=P_Au_L,\quad m_L=\tau B-h+\lambda\eta r_L .
$$
不截断联络。$u_L$ 的各固定阶协变导数为 $O(\sqrt L)$。截断场只用来代入 (BP8)。

记录 (6.1) 在此的核验。取 $p>2$，
$$
 E(x)^2=d(x)^2+\int(1+|y|)^{-p}d(x+y)^2\,d^2y,\qquad
                     \langle E^2\rangle\le C_p\mathcal D .
$$
以中心 $x$ 的最佳参考场为基准，$n$ 在 $B_s(x)$ 上离它的任意固定阶 $C^j$ 距离至多 $C_j(1+s)^{k_j}E(x)$。先取二阶。在每个单位格中挑出 $d\le C(1+s)^{p/2}E(x)$ 的中心。沿相邻格链比较拟合，在共同单位盘上用 BP3 的一致逆估计，再把各对之差直接传到目标盘，费用仅按距离多项式增长，最后相加。某一步过大时参考场自身的有界性就够。对更高阶，在固定扩大盘的二阶误差小时按 [Ma] (6.3) 重构、取共同径向规范、用 (BP11) 对差自举。这里标量方程的系数为 $(1-\eta r)/\tau$，磁场梯度右端的系数为 $2\lambda\eta/\tau$，在接近参考场的盘上一致光滑。若扩大盘误差不小，用 (BP13) 第一式和 $r$ 的二阶比较。因为 $S,j$ 关于场及其协变导数至多二次，所得上界至多线性依赖该盘上的 $1+\sup r$，可由前述多项式界吸收常数。这给出所称估计。带荷场在共同径向规范中亦同，先在中心对齐相位，沿半径积分规范势的差。若在半径上某处离开重构邻域，则 $1\le C(1+s)^kE(x)$，直接按 (BP13) 估计。

同一比较适用于 $u_L$ 及其可观测量。确实 $R$ 连同各固定阶导数与参考值之差至多 $C_j(1+s)^{k_j}E(x)$。截断不为一处已有 $L\le C(1+s)^k E(x)$，故直接用截断场界即可。在截断场的轨道邻域作 [Ma] §6 的光滑拟合和相位对齐，在远处作光滑切除。应用 BP3 第三项时右端可一律取 $C_L\eta\mathcal D$。说明这一点以避免借用截断场的 Euler 方程。该证明只用同一中心的拟合误差、参数速度和传播至其他盘的误差。前两项在好邻域由光滑拟合正规方程至多 $C_LE(x)$，第三项由上段控制。切除过渡区或相位选取失败处 $1\le C_LE(x)$，远处失败只增多项式因子。故重构 Taylor 余项以及移动拟合的散度误差均以 $C_L\eta E(x)^2$ 控制，散度由平稳性消去。

### BP5　比较中保留原平方

在 $u_L$ 的拟合上延拓 [Ma] (11) 的六个量
$$
  K=D_{\rm ref},\quad M=m_{\rm ref},\quad Z=H_{\rm ref},\quad
  Y=W_{\rm ref}-W_{\rm ideal},\qquad P_i=p_{i,\rm ref}\quad(i=1,2).
$$
这里“ideal”是同一位置和晶向的 $U$。延拓时用同一光滑切除，将 $K,P_1$ 乘以对齐相位，$Z$ 乘其平方。$p_i,H,W$ 无下标时本节均在 $u_L$ 上计算。令
$$
 \begin{split}
 T_L={}&A_*\langle |D-K|^2\rangle+B_*\langle |m-M|^2\rangle\\
       &+\tfrac{\alpha}{2}\langle |H-Z|^2\rangle
              +\tfrac12\mathcal N[W-C-Y],\\
 I_L={}&\langle(p_1-P_1)\cdot(D-K)
                       +\tau^{-1}(p_2-P_2)(m-M)\rangle .
 \end{split}                                                         \tag{BP14}
$$
$D,m$ **始终取未截断的值**。在 $\lambda=1$，前两个平方及 $I_L$ 均定义为零。设
$$
 X=2A_*K+P_1,\qquad Y_0=2B_*M+P_2/\tau.
$$
这两式按 (BP7) 用 $2\tau w,q$ 的共同拟合延拓理解，故在端点也有定义。

有 $X,Y_0=O(\eta)$，包括拟合所需导数。事实上在参考场上振幅及联络的极限为 $U,A_0$。$Z,Y$ 为 $O(\eta)$，$K,M$ 分别为 $O(\gamma\eta)$ 和 $O(\lambda\gamma\eta^2)$。记 $\tau_0=(2\pi)^{-1}$。记 $p_i^0=p_i(U,A_0)$。在 (BP8) 取 $u_c(x)=U(cx)$、$A_c(x)=cA_0(cx)$ 并在相应胞平均，左侧不变，$P_{A_c}u_c=0$、$B_c=2\pi c^2$。$c=1$ 处 $H=0$，$W-C$ 对每个 $\ell$ 的零模为零，非零倒格频率上 $L_*$ 及一阶导皆为零，故两个平方对 $c$ 的一阶导为零。由材料坐标微分得 $4\pi\langle p_2^0\rangle=0$。再回单位胞，在 (BP6) 的 $\eta=0$ 基点有
$$
\delta B=(\delta m-\langle\delta m\rangle)/\tau_0,\qquad
\delta F=\langle p_1^0\cdot\delta D+(p_2^0/\tau_0)\delta m\rangle.
$$
由 (BP7) 立即有 $2\tau_0w_0+p_1^0=0$、$q_0+p_2^0/\tau_0=0$。对 $\lambda=0,1$ 也直接成立。用 $\eta$ 的一阶光滑性和轨道的空间光滑性，得两个参考组合及所需参数导数为 $O(\eta)$。同一拟合、同一切除、同一相位因子使消去延拓到所有输入。这一证明不需任何能量极小性。

定义 $\langle f_L\rangle$ 为下列有符号平均，极化取对称实密度，
$$
 \begin{split}
 &\langle X\cdot(D_L-K)+Y_0(m_L-M)
   + A_*|K|^2+p_1\cdot K+B_* M^2+p_2 M/\tau\rangle\\
 &+\langle p_2\{(h-\lambda\eta r_L)/\tau-2\pi\}
                  +\alpha Z\cdot H-\tfrac{\alpha}{2}|Z|^2\rangle\\
 &+\mathcal N[W-C,Y]-\tfrac12\mathcal N[Y]-1/(2b)-\mathfrak j .
 \end{split}                                                         \tag{BP15}
$$
含 $K,M$ 的奇异乘积按 (BP7) 取连续延拓。固定 $L$，由上述消去，各项（最后两个常数合并）的密度和有矩导数为 $O_L(\eta)$。对照参考场，把 (BP15) 看作截断**之后**的场函数。它就是 [Ma] (14) 的代数展开，参考场上平均为零且对场和胞应变的一阶变分为零。直接地，在不截断的同一个输入场上，(BP5) 减去参考值等于 (BP14) 两项加 (BP15)。在参考场上 (BP14) 都是双零因子或参考谱零点平方，故结论由驻点性给出。周期场的一阶条件对紧支变分亦成立，因为取变分后作用到测试函数的伴随系数本身周期。端点由连续性保留这些对**任意**输入变分的消去，这里先用 (BP15) 的光滑延拓再取端点，未对受约束能量作任意变分。由 BP4 得
$$
 |\langle f_L\rangle|\le C_L\eta\mathcal D,\qquad
 \sum_i\langle |p_i-P_i|^2\rangle\le C_L\mathcal D .                  \tag{BP16}
$$
第二式只需一阶有矩估计和同一传播界。在拟合失败处用 $1\le C_LE(x)$。于是 $|I_L|\le T_L/2+C_L\eta\mathcal D$，用到了 $A_*^{-1}\le C\eta$ 和 $B_*^{-1}\le 2\eta^2$。

现在对不同输入展开，得到精确式
$$
 \begin{split}
 J-\mathfrak j={}& T_L+I_L+\langle f_L\rangle+\langle V(r)-V(r_L)\rangle\\
 &+\langle(p_1-X)\cdot(D_L-D)+(p_2/\tau-Y_0)(m_L-m)\rangle .
 \end{split}                                                         \tag{BP17}
$$
可直接按 $D$、$m$ 的次数合并检验。在 $\lambda=1$ 代 $D=m=K=M=0$ 后同样由 (BP8) 得到。

由 (BP13)，$\Pr(R>L)\le C\mathcal D/L^2$，$\langle r\,1_{R>L}\rangle\le C\mathcal D/L$。因 $r_L\le r$，势差项至少为
$$
               \tfrac14\langle r^2 1_{R>2L}\rangle-C\mathcal D/L^2 .
$$
$m_L-m$ 项用 $\lambda\eta|r-r_L|$ 控制，损失不超过 $C_L\eta\mathcal D$。再分解
$$
           D_L-D=(g_L-1)D+u(\partial_1+i\partial_2)g_L .
$$
对第一项写 $D=(D-K)+K$，以 (BP9)、概率界和 Young 不等式充其量损失 $T_L/4+C_L\eta\mathcal D$。端点这一项直接为零。第二项只在 $L< R<2L$ 上，$|\nabla g_L|\le C$，在那里 $|u|\le C\sqrt L$。由 (BP9)，此项损失至多 $C L^2\Pr(L< R<2L)$，$C$ **不依赖于** $L$。合并后
$$
  J-\mathfrak j\ge \tfrac14 T_L+\tfrac14\langle r^2 1_{R>2L}\rangle
      -(C_L\eta+C/L^2)\mathcal D-C L^2\Pr(L< R<2L).                  \tag{BP18}
$$
若直接截断原动能，便会出现乘以 $A_*$ 的过渡损失，在自对偶极限不能用这个论证。

### BP6　排除向无穷振幅逃逸

反设在某列 $\eta_i\downarrow0$，$0<\lambda_i\le1$，有 $\mathcal D_i>0$ 且 $J_i-\mathfrak j_i\le o(1)\mathcal D_i$。在原点以 $d_i(0)^2/\mathcal D_i$ 加权得概率 $\nu_i$。将 $R_i(0)$ 在 $\nu_i$ 下的分布在 $[0,\infty]$ 上取弱极限 $\nu$。取固定 $C_1>2e^{R_0+2}$。对充分大固定 $L$，由 (BP13) 和平稳性，
$$
 \nu_i(R_i>C_1L)\le C/L^2+
              C\,\langle r_i^2 1_{R_i>2L}\rangle/\mathcal D_i.        \tag{BP19}
$$
因为在该事件上，积分盘中处处有 $R_i>2L$。另一方面由 (BP13)，
$$
    \sum_{k\ge k_0} 4^k \Pr(2^k< R_i<2^{k+1})\le C\mathcal D_i .
$$
可先对这些项分别除以 $\mathcal D_i$ 后逐个 $k$ 取极限，极限序列可和。对每个固定 $L=2^k$，让 $i\to\infty$，(BP18) 控制 (BP19) 右端，左端下极限至少为 $\nu((C_1 L,\infty])$。再使 $k\to\infty$，得到 $\nu(\{\infty\})=0$。同一 (BP18) 和对角选择给出 $L_i=2^{k(i)}\to\infty$，使
$$
                        T_{L_i}=o(\mathcal D_i).
$$
这里允许 $C_L$ 任意快增长。只在每个固定 $L$ 后才令 $i\to\infty$。

取 $G_i$ 为非负函数
$$
 |D-K|^2+|m-M|^2+|H-Z|^2+
           \int_{|\ell|\le1}|\chi(\partial)(W-C-Y)_\ell|^2\,d^2\ell .
$$
在自对偶端点前两项恒零。由 BP3 和 (BP14) 有 $\langle G_i\rangle=o(\mathcal D_i)$。依 $\nu_i$ 选样本和平移中心，使
$$
 R_i(0)\le C,\qquad E_i(0)\le C\delta_i,\qquad
 \int(1+|y|)^{-p}G_i(y)\,d^2y=o(\delta_i^2),\quad
                      \delta_i=d_i(0)>0 .                            \tag{BP20}
$$
第一项由紧性，后两项对平方比和积分比分别用期望界与 Markov 不等式。$\delta_i$ 因而也有界，因固定盘中的 $r_i$ 由 $R_i(0)$ 控制。每一固定盘上最终截断恒为一。

在原点取共同径向规范。若 $\liminf\delta_i>0$，由 BP4 和 (BP20) 有光滑局部子列极限，满足 $P_{A_0}u=0$、$B=2\pi$、$H=0$。这里 $m\to0$ 和 $\eta r\to0$ 给曲率结论。$|\ell|\le1$ 时 $W$ 有统一空间多项式增长界，由 BP4 的传播估计和 $|g_L|\le1$ 可知，$Y$ 则一致为 $O(\eta)$。故可在迅降卷积中取极限。由对 $\ell$ 的连续性，低频残差在 $\ell=0$ 也为零。于是 (BP10) 与局部距离有正下界矛盾。

否则取子列 $\delta_i\to0$，减去原点最佳拟合参考场，调准中心相位，除以 $\delta_i$。BP4 给归一差在任意固定盘上的光滑紧性及全局多项式界。在固定盘上，拟合的 $K,M,Z,Y_\ell$ 与该参考场自身取值的差除以 $\delta_i$ 一致为 $O_s(\eta_i)$，$s$ 为盘半径，$|\ell|\le1$。确实在邻域内用拟合和对齐的光滑性，参考量及参数导数本身皆为 $O(\eta_i)$。对 $Y_\ell$ 在远处仍有除后的多项式界，因若差别已大到离开拟合或截断邻域，则有 $1\le C(1+s)^k\delta_i$。$W_\ell$ 的归一差也有这一类型的多项式界，线段平行移动的相位差至多为势差的线积分。参考场的 $W-C-Y$ 为 $W_{\rm ideal}-C$，故低频投影为零。

记参考值以上标 $b$ 标出。因为
$$
  \tau(B-B^b)=m-m^b-\lambda\eta(r-r^b),
$$
曲率的归一差趋零，故径向规范中的势的归一差也趋零。(BP20) 给出的其余归一残差趋零表明截面的归一差极限为最低能级，满足 (BP10) 的线性化方程，低频项仍先取卷积极限后取 $\ell=0$。因此只是轨道切向。把原点的参考场沿该切向的群参数移动 $\delta_i$，利用 BP2 中依赖的光滑性，固定盘的 $n$ 误差在 $C^2$ 下变为 $o(\delta_i)$，与距离定义矛盾。这就证明 (BP12)。

本论证也表明，归一能量差趋零的上述平稳解在典型窗收敛到对应分支，且有均方误差估计。它没有把任意整平面局部极小解逐点分类，没有涉及固定预设的不相合胞形，也未把 $\eta$ 推到整个混合相。
