# E4　零点堆积的幂次边界与紧曲面极限

HB 处理大幂，XG 处理紧曲面，HC 处理小幂。不同指数的对象与极限次序分别在各节说明。

二附近的全体竞争者比较在 E3。HC 的高斯前提回查 D1。

## HB　大幂下的格子退化与全幂三角猜想

### HB1　结论

记 [Hed] 定义 7.1.1 的平面量的增益为
$G_\beta=1-\rho_\beta(\mathbb C)$。对胞面积一的格 $\Lambda$，取单零点周期模最低能级场 $U_\Lambda$，令
$$
 G_\beta(\Lambda)=
 \frac{\langle|U_\Lambda|^\beta\rangle^2}
      {\langle|U_\Lambda|^{2\beta}\rangle}.
$$
这恰是 [Hed] 猜想 7.1.2 所涉试探的归一化。因为调节正振幅使二次损失最小就得到此商，且全纯因子能在每个固定盘上以多项式任意精确逼近，
$G_\beta\ge\sup_\Lambda G_\beta(\Lambda)$。
使用 [Hed] 的整函数乘标准高斯或其按幂吸收进指数后的写法给出相同问题，见 AH1。下述结果不使用平面高斯证书。
$$
 \begin{split}
 \sup_{\Lambda} G_\beta(\Lambda)
     &\sim \sqrt{\frac{4\pi}{\beta\log\beta}},\\
 \sup_{\Lambda\in K}G_\beta(\Lambda)
     &\le C_K\beta^{-1/2-\eta_K},\qquad
 G_\beta=o(\beta^{-1/2})\qquad(\beta\to\infty).                       \tag{HB1}
 \end{split}
$$
$K$ 为格形状模空间中任意紧集，$\eta_K>0$。特别地，对所有充分大的固定正幂，三角格被另一格严格胜过，**猜想 7.1.2 的全称断言为假**。此结论与 AH1 给出的局部肯定答案可以同时成立。它没有判定 [Hed] 问题 6.1.3 的一次幂。

### HB2　平面场取到最大值的几何

设 $U=e^{-\pi|z|^2/2}f(z)$，$f$ 整，$0<\|U\|_\infty<\infty$。若全局最大点在有限处聚集，则其集合只能是一条直线或一个圆。确实，极大点上
$$
                   S(z):=\frac{f'(z)}{\pi f(z)}=\bar z .
$$
置 $S^\#(z)=\overline{S(\bar z)}$。$S^\#\circ S=z$ 在聚点的邻域恒成立，因为聚点亦是正最大点，两个函数在对应点均无极点。以 $S$ 的全部极点为除外集，其余是连通域，复合为亚纯函数，故恒等式在该域保持。所以 $S$ 在去极点平面上单射，不可能有两个极点（它们的穿孔邻域都覆盖充分大的有限值）。它在无穷远也没有本性奇点，否则任意远处的像都稠密，与某个固定小盘的开像相交。这证明 $S$ 为一次分式函数。若有极点 $z_0$，则
$S(z)=c+m/(\pi(z-z_0))$，$m$ 为正整数。求解 $f$ 得
$|U|=C |z-z_0|^m e^{-\pi|z-\bar c|^2/2}$，除非 $z_0=\bar c$，每条以 $z_0$ 为中心的定半径圆上最大点都落在同一条射线上，径向对数严格凹，只能有一个最大点。重心重合时为圆。无极点时 $\log |U|$ 为迹等于 $-2\pi$ 的实二次多项式加低次项，最大点聚集只能给直线。

双周期模排除上述两种聚集情形。平稳场若模有界于一，则几乎必然 $\{|U|=1\}$ 在每个紧集内有限。若有正概率出现一条直线或圆组成整个最大点集，则在此平移不变事件上条件化，得到随机直线或随机圆的平移不变概率。对每个实现，半径一管状邻域在大盘中的面积占比趋零，平稳性和支配收敛推出原点在该邻域的概率为零。对有理点求并即矛盾。

### HB3　紧形状族

令格子场的模最大值归一到一。对紧形状族有
$$
   |\{ |U_\Lambda|> e^{-s}\}\cap\mathrm{cell}|
                   \le C s^{1/2+\eta}\quad (0< s<1) .               \tag{HB2}
$$
在任一最大点，$\Delta\log |U_\Lambda|=-2\pi$，故可选一坐标方向 $y$ 使负对数模 $H$ 在该方向二阶导数正且有下界。附近解 $H_y(x,Y(x))=0$，并有
$H(x,y)\ge h(x)+c(y-Y(x))^2$，其中 $h(x)=H(x,Y(x))$ 非负实解析。由 HB2 节，该点是孤立最小点，故 $h$ 某个有限正阶 $m$ 的导数在小邻域绝对值有正下界。该性质在邻近格上保持，平移固定一枚零点，利用 HB4 的显式级数在紧参数中光滑依赖，最大值归一只改加法常数。于是 $h\le s$ 的横向长度至多 $C s^{1/m}$。确实若该集长 $l>0$ 可选 $m+1$ 个间隔至少 $c_m l$ 的点，取差商得某处 $m$ 阶导数至多 $C_m s/l^m$。参数及周期胞的紧性给有限个这样的局部估计，其余处远离最大值。这证明 (HB2)。

由最大点的统一二阶导数界，$\langle |U_\Lambda|^{2\beta}\rangle\ge c/\beta$。把一次矩按 $s=4\log\beta/\beta$ 处截断，近区用 Cauchy–Schwarz，远区至多 $\beta^{-4}$，由 (HB2) 即得 (HB1) 的紧集估计，必要时缩小 $\eta$。

### HB4　长周期胞的精确渐近

旋转使最短向量为水平向量 $1/L$，另一基向量取 $\sigma/L+iL$，$|\sigma|\le1/2$。这是把原始最短向量补成保向整数基，再减横向整数倍。令 $t=2\pi L x$，场取为
$$
 U(x+iy)= e^{i\pi xy}\sum_{n\in\mathbb Z}e^{i\pi\sigma n^2+int}
                                  e^{-\pi(y+nL)^2}.                \tag{HB3}
$$
除去规范径向因子是整函数，由换指标验证模周期。与 AU1 同样每胞一单零，故除了平移及振幅因子即为所需模。胞平均是对 $t$ 取圆平均、对 $|y|\le L/2$ 积分再除 $L$。

现取 $L\to\infty$，令 $q=e^{-\pi L^2}$，$\alpha=\pi\sigma$。在 $|y|\le1$，$\log|U|$ 为 $-\pi y^2$ 加以任意有限阶范数都趋零的余项，一致有唯一局部峰 $y=Y(t)$。在 $1\le |y|\le L/2$，逐项取绝对值可界以 $3 e^{-\pi y^2}$（两条最邻近项各至多 $e^{-\pi y^2}$，其余为几何尾）。
令 $h(t)=\log |U(x+iY(t))|$，$\mathcal A$ 表示角平均。对 $s=\beta,2\beta$，竖向积分一致为
$(1+o(1))e^{s h(t)}/\sqrt s$，因为 $Y=o(1)$，二阶导数一致趋于 $-2\pi$，外部尾积分指数小。因此
$$
 G_\beta(\Lambda)=(1+o(1))\frac{\sqrt2}{L\sqrt\beta}
          \frac{(\mathcal A e^{\beta h})^2}{\mathcal A e^{2\beta h}}. \tag{HB4}
$$
在 $C^5$ 角范数中有
$$
 h=2q\cos\alpha\cos t
    -2q^2\cos(2\alpha)\cos^2 t+
       4\pi L^2 q^2\sin^2\alpha\sin^2 t+O(L^4 q^3).                 \tag{HB5}
$$
为核对余项，将竖向高斯提出。在 $|Ly|\le1$，余因子为
$1+q e^{i\alpha}(e^{it-2\pi Ly}+e^{-it+2\pi Ly})+O(q^4)$，
导数按 $Ly,t$ 亦然。取实对数后在零处的 $y$ 导数为 $4\pi L q\sin\alpha\sin t+O(L q^2)$。在 $|y|\le C Lq$ 上二阶导为 $-2\pi+O(L^2q)$（已放回竖向高斯），隐式方程给
$Y=2Lq\sin\alpha\sin t+O(L^3q^2)$，可在变量 $Ly$ 中将方程写为导数 $O(L^2q)$ 的压缩映射再逐次微分。代回得 (HB5)。

取 $\sigma=1/2$ 且 $2\pi L^2=\log\beta+2\log\log\beta$，则 $\beta h=o(1)$，给出 (HB1) 的第一式下界。对上界，角商至多一，故只需排除某固定 $\epsilon>0$ 下 $2\pi L^2\le(1-\epsilon)\log\beta$ 的子列（最后令 $\epsilon\downarrow0$）。有界 $L$ 由 HB3 节已排除。其余令 $A=\max(q\cos\alpha,L^2 q^2)$，则 $\beta A$ 至少为 $\beta^\epsilon$。由 (HB5)，$h/A$ 的任何子列都可再取子列在 $C^5$ 收敛到非恒定的次数至多二的三角多项式。如果第一谐波消失，则 $\cos\alpha\to0$，第二谐波系数非零。故每一点都有一至四阶中的某阶导数局部离零，以有限覆盖及 HB3 的差商估计，距最大值至多 $s$ 的集合长度为 $O(s^{1/4})$。按 HB3 末的截断对角商用参数 $\beta A$，得
$O((\log(\beta A)/(\beta A))^{1/4})$，贡献低阶。证明完毕。若限制矩形格，$\sigma=0$，用 $A=q$ 重复上述证明，临界尺度改为 $\pi L^2\sim\log\beta$，下界可取 $\pi L^2=\log\beta+2\log\log\beta$，最优增益等价于 $\sqrt{2\pi/(\beta\log\beta)}$。

### HB5　不预设周期的上界

取 $\beta\to\infty$，如 AH2 取平稳极小场 $u_\beta$。存在性和不超过原圆盘费用的证明对每个固定 $\beta$ 都适用，无须 (AH2) 的一致界。振幅优化给
$\mathbb E X_\beta=\mathbb E X_\beta^2=g_\beta\le1$，
$X_\beta=|u_\beta(0)|^\beta$，$G_\beta\le g_\beta$。可用正增益的三角态竞争排除零解。

这些场的律紧，因固定盘上的二次矩一致有界。沿任意弱收敛子列，可由局部一致拓扑中的 Skorokhod 表示取几乎必然收敛的实现。平稳极限 $u$ 全平面模至多一，由每点 $2\beta$ 阶矩至多一和稠密集即得。按 HB2 节，几乎必然 $\{|u|=1\}$ 在闭单位盘上有限。记 $M_\beta$ 为样本在半径二盘上的模上确界。半径 $1/\sqrt\beta$ 盘的局部均值给 $\mathbb E M_\beta^{2\beta}\le C\beta$，因中心标架下高斯权的 $2\beta$ 次幂比值在这些小盘有界。因此 $M_\beta>2$ 的样本概率指数小。

对其余样本，在单位盘中 $|u_\beta|\ge1/2$ 的每一点，有一坐标方向使 $\log |u_\beta|$ 的二阶导数至多 $-\pi$。局部全纯估计给三阶导数的统一界，故在固定小邻域，该方向仍至多 $-\pi/2$。按固定网格分成充分小的方块，在每个遇该集的块中选一种方向。
取整数 $j\ge0$，看 $2^{-j}\le |u_\beta|^\beta\le2^{1-j}$ 且 $|u_\beta|\ge1/2$ 的集合。沿上述坐标方向，总长度至多 $C/\sqrt\beta$，这是二阶差商估计，因对数宽度至多 $(\log 2)/\beta$。故在单位盘面积至多 $C/\sqrt\beta$。对每个固定 $j$，由局部一致收敛，最终只需在极限的有限多个最大点的任意小邻域内作同样估计，另一个方向的投影长度可任意小，故实际为 $o(\beta^{-1/2})$。

按平稳性，$g_\beta$ 是 $2X_\beta-X_\beta^2$ 在单位盘上的积分平均的期望。舍去负部，$M_\beta>2$ 只花指数小误差，其余在模小于 $1/2$ 时亦然。余下各层乘 $2^{2-j}$ 求和并用支配收敛，得 $\sqrt\beta g_\beta\to0$。这证明 (HB1) 最后部分，也证明 [Hed] 备注 7.1.4 的无穷端极限。无约束上界与格子试探之间仍有对数尺度的空隙。

### HB6　有限幂见证

甚至可取 $\beta=52$。取 $\sigma=1/2$，以 $a=L^2$ 记形状。令 $q=e^{-\pi a}$，$k=26,52$，定义
$$
 c_s=[z^s]\left(\sum_{n\in\mathbb Z}
        (-1)^{n(n-1)/2}q^{n^2}z^n\right)^k,\qquad
 I_{2k}(a)=\frac1{\sqrt{2ka}}
       \sum_{s=-k/2}^{k/2-1} e^{2\pi a s^2/k}c_s^2 .                 \tag{HB6}
$$
这里 $I_{2k}=\langle |U|^{2k}\rangle$，$U$ 用 (HB3) 未另行归一。确实，先对 $U^k$ 作横向 Parseval，和为 $s$ 的频率组去掉因子 $i^s$ 后只留下实符号。将竖向指数配方，出现 $e^{-2\pi k(y+Ls/k)^2}e^{2\pi a s^2/k}$。将全部 $n$ 同时加一，$s$ 增加 $k$，加权平方系数保持不变，故同余类内的积分拼成整条实线，得到 (HB6)。按 $G_{52}=I_{52}^2/I_{104}$ 有
$$
 \begin{split}
 0.19162224&< G_{52}(\sigma=1/2,a=\sqrt3/2)<0.19162225,\\
 0.19331201&< G_{52}(\sigma=1/2,a=1)<0.19331202 .
 \end{split}                                                        \tag{HB7}
$$
第一行是三角格。两行在整数运算下已经严格分开。

为便于直接复算，以下为完整区间算法。所有有理端点每步向外舍入到 $10^{-70}$ 的整数倍，乘除按四端点极值（只除以严格正区间），平方根用整数开方下取整和再加一单位上界。

1. 用 $\pi=16\arctan(1/5)-4\arctan(1/239)$，各取前七十项交错级数，下一项模小于一单位。所有所需指数可用 $0\le x\le4$ 的 $e^x$、整数次幂和倒数得到。对 $e^x$ 从 $b=1$ 开始，对 $j=128,\ldots,1$ 以 $1+xb/j$ 代 $b$，最后上端加一单位，因 $2\cdot4^{129}/129!<10^{-70}$。
2. 先算 $q=1/e^{\pi a}<1/10$，将 (HB6) 中 $|n|\le6$ 的十三项从常数多项式一开始反复卷积 $k$ 次，每步直接同幂相加。对每个得到的 $c_s$ 两端各放宽 $10^{-41}$。确实单次被略去的绝对和小于 $4\cdot10^{-49}$，总绝对和小于 $5/4$，故幂的 $\ell^1$ 误差至多 $4\cdot10^{-49} k(5/4)^{k-1}<10^{-41}$。
3. 以 $e^{2\pi a/k}$ 的 $s^2$ 次幂作权，按 (HB6) 先加权求和再除以 $\sqrt{2ka}$。依次作两行 $a$，所得商区间乘 $10^8$ 后下端向下取整与上端向下取整分别同为 $19162224,19331201$，下端均严格大于该整数。这一检验不需要大幂展开的任何余项常数。

### HB7　连续反例区间

将 (HB6) 的区间算法用于 $1\le k\le52$，奇数 $k$ 用从 $-\lceil k/2\rceil$ 至 $\lfloor k/2\rfloor-1$ 的所有代表。记错层格、三角格按上式得到的矩分别为 $A_s,T_s$。复算所得整数表中每个值 $b$ 表示严格区间 $(b,b+1)\,10^{-10}$。

| $s$ | $10^{10}A_s$ 的下取整 | $10^{10}T_s$ 的下取整 |
| ---: | ---: | ---: |
| 48 | 3459250626 | 11931679903 |
| 50 | 3505145973 | 12687360346 |
| 52 | 3555487300 | 13509156275 |
| 98 | 5995892216 | 74330126769 |
| 100 | 6169686350 | 80694717963 |
| 104 | 6539422770 | 95238055541 |

令 $\beta=50+x/2$，$1\le x\le4$。由 Hölder，$s\mapsto\log I_s$ 凸，在弦内用上界，在弦外用下界。对错层格分子用 $48,50$ 外推，分母用 $100,104$ 内插。三角格分子用 $50,52$ 内插，分母用 $98,100$ 外推。得到
$$
 \begin{aligned}
 G_\beta(\text{错层})^4&\ge
 R(x)=\frac{A_{50}^{8+2x}}{A_{48}^{2x}A_{100}^{4-x}A_{104}^x},\\
 G_\beta(\triangle)^4&\le
 S(x)=\frac{T_{50}^{8-2x}T_{52}^{2x}T_{98}^{2x}}{T_{100}^{4+2x}} .
 \end{aligned}
$$
直接以表中区间端点交叉相乘，得到
$$
 \begin{array}{c|rr}
 x&10^{10}R(x)\ \text{严格下界}&10^{10}S(x)\ \text{严格上界}\\ \hline
 1&15232400&15231519\\
 4&13844709&13558246
 \end{array}
$$
两边对数关于 $x$ 都仿射，故所列整段均严格胜出。这没有确定首次失优指数，也没有断言该格在整段最优。与大幂渐近合用时，中间尚未覆盖的幂也不能据此补齐。

## XG　紧曲面上的指数 Green 能

### XG1　问题和结论

现不取平面格最优性或晶界能的任何假设。令 $X$ 为紧连通 Riemann 曲面，$\sigma$ 光滑正概率面积，取相应共形度量，$d$ 为其距离。按 [HX] (1.1.1)–(1.1.4)、(6.1.1)，
$$
 dd^c U(\cdot,w)=\delta_w-\sigma,\quad \int U(\cdot,w)\,d\sigma=0,\quad
 V_W=\sum_{j=1}^N U(\cdot,w_j),\qquad
 \Theta_{N,p}=\inf_W\int e^{p V_W}\,d\sigma,\qquad
 \Theta_{N,\infty}=\inf_W\|e^{V_W}\|_\infty .
$$
这里 $dd^c=(i/\pi)\partial\bar\partial$，允许点重合。结果如下。

* 对每个固定 $0< p<\infty$ 及所有 $N\ge2$，每个极小组都有
$$
  \min_{i\ne j}d(w_i,w_j)\ge c N^{-1/2},\qquad
  \max_x d(x,W)\le C N^{-1/2},\qquad
  e^{V_W(x)}\asymp\min(1,\sqrt N d(x,W)).                            \tag{XG1}
$$
这部分结论已有 [TiS]、[TiC] 对 [HX] 问题 7.1.6 及其后覆盖问题的论证。下文补齐后面比较不同指数所用的估计。常数可随 $X,\sigma,p$ 改变。
* 对每个这样的 $p$ 及端点 $\infty$，$\Theta_{N,p}$ 都有与曲面无关的极限。极限由平面平稳场上的变分问题给出，见 XG5。这回答 [HX] 问题 6.1.1 的极限存在部分，没有给出其完整显式数值。

### XG2　局部截面与校正

记 $d_N=\sqrt N d$，$dA=N d\sigma$。次数 $N$ 的有效除子 $W$ 给全纯线丛和典范截面 $P$，以 $|P|=e^{V_W}$ 指定光滑 Hermitian 度量，光滑性由每个零点附近减去显式对数项得出。局部全纯标架模写成 $e^{-\varphi}$，则 $dd^c\varphi=dA$。反过来任意非零同丛全纯截面 $S$ 满足
$$
    V_{\operatorname{div}S}=\log |S|-\int\log |S|\,d\sigma
$$
因为两边同拉普拉斯且同均值。这允许用固定丛中的任意全纯变分，尽管原问题还可改变丛。

在任意中心取长度因子为一的放大共形图。对固定大小盘，可选局部标架使
$$
    \varphi(z)=\tfrac\pi2|z|^2+O(N^{-1/2}|z|^3).
$$
在有限原图中解一次光滑势，乘 $N$ 后与原势的差调和，可由全纯换架消去，中心 Taylor 展开再消去常数、线性项和调和二次项即可。由此在放大单位球有任意 $p>0$ 的局部均值上界
$|S(x)|^p\le C_p\int_{B_1(x)} |S|^p\,dA$ 及局部 Cauchy 界。

以下说明所需校正及其常数。给线丛值 $(0,1)$ 形式 $f$，取
$u=\bar\partial^*(\bar\partial\bar\partial^*)^{-1} f$。则 $\bar\partial u=f$，且
$$
     |u(y)|\le C\sup_z e^{-\eta d_N(y,z)}|f(z)|                      \tag{XG2}
$$
对某固定 $\eta>0$ 和全部充分大的 $N$ 成立。
为说明一致谱隙，在图中记长度因子为 $\lambda$，写 $v=v_{\bar z}d\bar z$（省去全纯标架）。升指标后 $s=\lambda^{-2}v_{\bar z}$ 是原丛张量全纯切丛的分量，权为 $e^{-2\psi}$，$\psi=\varphi-\log\lambda$。$\|\bar\partial^*v\|_2^2$ 为常数倍
$\int |(\partial_z-2\psi_z)s|^2 e^{-2\psi}d^2z$。
将导数换序，即等于同常数倍的
$$
 \int \big(|\partial_{\bar z}s|^2+2\psi_{z\bar z}|s|^2\big)
                         e^{-2\psi}d^2z.
$$
这是对偶分部，局部式中各积分密度均坐标不变，可插单位分解，导数落在分解上的项相加为零。因 $2\psi_{z\bar z}=(\pi+O(N^{-1}))\lambda^2$，得到 $\|\bar\partial^*v\|_2^2\ge c\|v\|_2^2$。紧曲面上强椭圆自伴算子因而可逆。

取 $v=(\bar\partial\bar\partial^*)^{-1}f$ 和 $w=e^{-2\eta d_N(y,\cdot)}$。方程与 $w^2 v$ 配对取实部，右侧展开 $\bar\partial^*(w^2 v)$，导数误差至多 $C\eta\|w v\|_2\|w u\|_2$。又由对 $w v$ 的谱隙，
$\|w v\|_2\le C(\|w u\|_2+\eta\|w v\|_2)$。取小 $\eta$ 得 $\|w u\|_2\le C\|w f\|_2$。Lipschitz 权用弱乘法法则合法。
因放大球体积至多 $C r^2$，该上界至多 (XG2) 右侧。再在单位盘用标量 $\bar\partial$ 方程，将 $f$ 用局部 Cauchy 核求解（核局部可积），对余下全纯部分用内盘均值，即得 (XG2)，也适用于有界 $f$。

取充分大固定半径上的局部标架，其模在外半环至多 $Ce^{-cL^2}$，将其光滑截断后按 (XG2) 校正。得到每个 $y$ 的全纯峰 $H_y$，满足
$$
   |H_y(z)|\le C e^{-\eta' d_N(y,z)},\qquad
                   |H_y|\ge c>0\ \text{于 } B_\epsilon(y).          \tag{XG3}
$$
取固定 $\epsilon$ 极大分离网 $\mathcal Y$。任意正函数 $b$ 若 $\log b$ 在放大距离下 Lipschitz 常数小于 $\eta'/2$，取独立均匀相位 $\xi_y$。则
$Z=\sum_{y\in\mathcal Y} \xi_y b(y)H_y$ 满足 $|Z|\le C b$，且对每个固定截面 $T$
$$
        \mathbb E\log |T+Z|\ge\log \max(|T|,c' b)                     \tag{XG4}
$$
逐点成立。第一式用装球求和，第二式先对最近中心以外的所有变量作圆平均，再对该中心作圆平均。此处用单变量 Jensen 公式。对数的负部交换积分可先用正部有界和 Tonelli。

### XG3　等对数均值约束下的上界

先在任意丛用 (XG4) 取 $T=0,b=1$，可得 $\Theta_{N,\infty}\le C$，亦可采用 [HX] 定理 1.1.2。设 $P$ 对有限幂极小，$B=\Theta_{N,p}\in[1,C_p]$。
对每个全纯竞争者 $S$ 用原极小性及指数切线有
$$
 \int (|S|^p-|P|^p)dA\ge pB\int(\log |S|-\log |P|)\,dA .           \tag{XG5}
$$

取 $w(y)=e^{-\delta d_N(x,y)}$，$x$ 使 $\int w |P|^p dA=I$ 最大，$\delta>0$ 稍后固定为小常数。取
$$
 D(y)=\sup_z |P(z)| e^{-\kappa d_N(y,z)},\quad
                   0<\kappa<\tfrac18\min(\eta,\eta').
$$
有 $D(y)^p\le C_p\int e^{-p\kappa d_N(y,z)}|P(z)|^p\,dA(z)$，由单位盘均值估计。对固定 $\alpha>0$ 及充分小 $\delta$，
$$
                    \int w^\alpha D^p dA\le C_{\alpha,p} I.           \tag{XG6}
$$
常数与小 $\delta$ 无关。先用上式与三角不等式归结为控制 $\int w^\alpha |P|^p$。每个 $1/\delta$ 盘的积分至多 $eI$，按距 $x$ 的整倍环分解，第 $j$ 环至多 $C(1+j)^2$ 个这样的盘覆盖，由原紧曲面的面积倍增界即可。

以 $(1-w/2)P$ 为起点，减去其 $\bar\partial$ 误差的 (XG2) 解 $u$，得到全纯 $T$。因 $|\nabla w|\le\delta w$，有 $|u|\le C\delta wD$。再取 (XG4) 的 $b=\sqrt{\delta w}D$，$\log b$ 满足所需界。令 $S=T+Z$。
在 (XG5) 右边，因
$(1-w/2)|P|\le |T|+C\sqrt{\delta w}\, b\le (1+C'\sqrt{\delta w})\max(|T|,c'b)$，
取期望后对数损失至多 $C(w+\sqrt{\delta w})$，积分至多 $C\delta^{-2}$。在左边，令 $\gamma=\min(1,p)$，因 $|P|\le D$，有
$$
 |S|^p\le(1-c_p w)|P|^p+C_p(\delta w)^{\gamma/2} D^p .
$$
由 (XG6) 后项积分至多 $C_p'\delta^{\gamma/2} I$。故先固定充分小的 $\delta$ 即得 $I\le C_p''$。局部均值估计证明 $\|P\|_\infty\le C$。

再取 $S=P+\xi H_y$，$\xi$ 为单个均匀相位。左侧上界由 (XG3) 和刚证的上界给出常数，右侧取期望后精确给
$pB\int \log^+(|H_y|/|P|)\,dA$。
故每个固定半径盘上 $\int|\log|P||\,dA$ 一致有界。和 AZ1 一样用全纯紧性，得到每个固定盘上零点重数和一致有界。若存在半径 $L$ 的无零盘，则在其中 $dd^c \log|P|=-dA$。取非负光滑截断，半盘内为一，$dd^c$ 密度至多 $C/L^2$，分部得 $c L^2\le C$，取固定充分大 $L$ 且 $N$ 充分大即矛盾。这证明覆盖。

### XG4　近重根的统一下降

以反证法取极小组含相距 $o(a)$ 的两点，$a=N^{-1/2}$，$N\to\infty$。在固定大小的未放大图上将两点的坐标中点取为原点，两点记为 $\pm\sqrt q$，$|q|=o(a^2)$。取固定小 $t>0$，代为 $\pm\sqrt{q+t^2a^2 e^{i\theta}}$，作 $\theta$ 平均。这个选择将 [HX] 定理 7.1.5 正重合处的对称变分改成**以旧二次因子的常数项为心**，使得远场的一阶项精确抵消。

在 $|z|\ge4ta$（含图外）写两点给出的势变化为 $\Delta V$。称 $r$ 为 $|z|$ 截至固定小半径的值，图外取该半径。有
$$
 \begin{split}
 \mathbb E_\theta \Delta V
    &=-\pi m(0)\big(\mathbb E_\theta|q+t^2a^2 e^{i\theta}|-|q|\big)
                          +O(t^4 a^4),\\
 |\Delta V|&\le C t^2 a^2/r^2 .                                     
 \end{split}                                                        \tag{XG7}
$$
其中原面积密度为 $m$。事实上局部两点对数奇性为 $\log|z^2-q|$，圆平均增量为零，绝对增量至多 $Ct^2a^2/r^2$。去掉该项后，对单个源坐标的光滑部分用三阶 Taylor，奇次相消，纯二次对称和为 $q$ 的实线性函数，其变化均值为零。由 Green 对称性及 $dd^c$ 规范，混合二次系数为 $-\pi m(0)/2$，且与观测点无关。图外直接对光滑核用同样展开。联合光滑性在固定较小的双图内成立（亦由扣去局部势后在两个变量上分别调和得出）。

在 $|z|\le a$ 由 XG3 和除去两个线性因子得 $|P|\le C|z^2-q|/a^2$（在固定放大盘上用最大值原理）。对新组同样有界于 $C|z^2-q-t^2a^2 e^{i\theta}|/a^2$，由光滑部分之差有界。因此内盘 $|z|<4ta$ 的能量变化至多 $C_p a^2 t^{2+2p}$。外部原能量积分至少 $1/2$，(XG7) 的一次项给严格下降至少 $c_p t^2a^2$。指数展开余项的积分至多
$$
 C_p t^4a^4\left(\int_{4ta}^a (r/a)^{2p}r^{-3}dr+
                    \int_a^1 r^{-3}dr+1\right)
 \le C_p a^2 t^4\left(1+\int_{4t}^1 s^{2p-3}ds\right)
 =o_{t\downarrow0}(a^2t^2).
$$
先取固定充分小 $t$，再使 $|q|/(t^2a^2)$ 充分小，平均严格下降，矛盾。对有限个小 $N$，用 [HX] 定理 7.1.5 和紧性即可。最后 (XG1) 的逐点双侧界由 XG3 的局部紧性和分离得出。局部极限不恒零，只有单零点，除去略大盘内对应线性因子后余因子上下有界，因分离，至多一个距离能趋零。

### XG5　统一的平面极限

令 $\mathcal P$ 为 AH2 的平稳平面最低能级场，具有非随机有限的振幅上界，且 $\mathbb E\log |u(0)|=0$。允许每个分布有自己的上界。此集合非空（均匀磁平移加均匀相位的三角态，再调整常数）。则
$$
 \lim_{N\to\infty}\Theta_{N,p}(X)=
 \begin{cases}
 \displaystyle\inf_{u\in\mathcal P}\mathbb E |u(0)|^p,&0< p<\infty,\\
 \displaystyle\inf_{u\in\mathcal P}\operatorname {ess\,sup}|u(0)|,&p=\infty .
 \end{cases}                                                       \tag{XG8}
$$

先取给出下极限的极小组。在两种情形取 $|P|=e^{V_W}$，均有一致上界。取 $\sigma$ 随机中心、均匀正向标架和独立相位，在 XG2 的规范下取局部极限。由全纯紧性，沿子列得到平稳场。为核对最后一点，在固定盘内将中心在初始框架中移动固定向量 $b$，取测地流并平行移动框架，分布不变（正交标架在曲面上等同单位切向量，沿所定方向的测地流保持 Liouville 测度）。新旧坐标间的保向全纯换元以 $C^1_{\rm loc}$ 收敛到 $z\mapsto z+b$，由图的光滑界得到。两局部全纯分量之比在换元后有全纯无零的转移因子，其对数模由权的差给出，趋于 $-\pi\Re(\bar b z)-\pi|b|^2/2$。恒相位并入所抽取的均匀相位，故恰得磁平移。
由对数上界及截断得 $\mathbb E\log|u(0)|\ge0$。再向下缩放使均值为零，有限幂费用不超过下极限，端点由逐点上界同样成立。这给 (XG8) 的下界，不要求端点有分离。

反向固定平面场 $u$，振幅上界取 $M$，端点可用原点本性上确界，由平稳性对可数稠密集再用连续性即可。取 $0<\epsilon<1/4$，以 (XG4) 的 $b=\epsilon$ 保底，以下 $c_*$ 为该式的正常数，令 $\eta_0=c_*\epsilon^2$。先取 $L\gg1$ 使 $CM/L<\eta_0$，再取 $T\gg L$。以边长在 $[T,CT]$ 的放大共形方块铺满曲面至余面积 $o_N(N)$，用有限原图分割成分片光滑区域，各按固定网距 $C_1 T/\sqrt N$ 划方块，只用整块。按中心长度单位重定后每块有 XG2 的标架，权与平面权相差 $o_N(1)$，该极限在 $T$ 固定后取。每块独立抽取一个平面场样本，把整函数因子置于该标架中，再用宽 $L$ 的内边带截断至零，导数至多 $C/L$。得光滑初值，利用 (XG2) 一次全局校正后成全纯 $T_0$。其模与未校正模相差至多 $\eta_0$，上界 $M+2\eta_0$，各块内部与原样本模相差至多 $2\eta_0$。余区及边带面积占比至多 $CL/T+o_N(1)$。

取 $S=T_0+Z$。逐点用 (XG4)，内部有
$$
 \mathbb E_\xi\log |S|\ge\log |u|-\log(1+2\epsilon),
$$
因 $|u|\le |T_0|+2c_*\epsilon^2$。全域下界为 $\log(c_*\epsilon)$，全域模上界为 $M+C\epsilon$。取全部期望，由平稳性及平均对数为零，
$$
 \mathbb E\int\log |S|\,d\sigma\ge
 -2\epsilon-(CL/T+o_N(1))|\log(c_*\epsilon)| .
$$
有限幂另有
$$
 \mathbb E\int|S|^p d\sigma
 \le \mathbb E|u(0)|^p+C_{M,p}\big(\epsilon^{\min(p,1)}+L/T+o_N(1)\big).
$$
对每次实现，$\log\Theta_{N,p}$ 至多为 $\log\int |S|^p\,d\sigma-p\int\log|S|\,d\sigma$。取期望并对第一项用 Jensen。端点改用确定的模上界。依次令 $N\to\infty$、$T\to\infty$、$\epsilon\downarrow0$，就得反向。此处的 $\infty$ 是直接证明，未交换两个未经证明可交换的极限。

### XG6　对数范数与大幂端点

设
$$
 h_N(p)=p^{-1}\log\Theta_{N,p}\quad(0< p<\infty),\qquad
 h_N(\infty)=\log\Theta_{N,\infty},\qquad h_N(0)=0 .
$$
以下证明对每个 $N\ge1$、每个有限 $p\ge1$ 和每个该幂的极小截面 $P$，按 $|P|=e^{V_W}$ 归一后有
$$
 \|P\|_\infty^p\le C p^4\Theta_{N,p},\qquad
 0\le h_N(\infty)-h_N(p)\le \frac{\log C+4\log p}{p}.                 \tag{XG1a}
$$
XG3 固定 $\delta,\kappa$ 的估计没有直接给出这个量词。第二式由概率面积的范数单调性及第一式得出。

保留 XG3 的 $B,I,w,D$，将参数换成
$$
   \kappa=\kappa_0/\sqrt p,\qquad \delta=\delta_0/p,\qquad
   b=\delta\sqrt w\,D.
$$
先取固定小 $\kappa_0$，再令 $\delta_0$ 小于 $\kappa_0/2$ 并满足 XG2、XG4 所需小量条件。半径 $c/\sqrt p$ 的放大盘上 $p\varphi=O(1)$，因此局部次均值给
$$
 |P(z)|^p\le Cp\int_{B_{c/\sqrt p}(z)}|P(t)|^p dA(t),\qquad
 D(y)^p\le Cp\int e^{-\kappa_0\sqrt p\, d_N(y,t)}|P(t)|^p dA(t).
$$
第二式的半径移位只损失 $e^{c\kappa_0}$。乘 $\sqrt{w(y)}$ 后先积 $y$，留下的核积分不超过 $C/p$，恰能抵去前置的 $p$。XG3环覆盖给
$$
           \int \sqrt w\,D^p dA\le C I
$$
且 $C$ 与 $p,\delta_0,N$ 无关。校正 $|u|\le C\delta w D=C\sqrt w\, b$，故期望对数损失至多 $C\sqrt w$，积分 $O(\delta^{-2})$。同时
$$
 \begin{split}
 |S|&\le(1-w/2)|P|+C\delta\sqrt w\,D,\\
 |S|^p&\le(1-w/2)|P|^p+
               Cp\delta e^{Cp\delta}\sqrt w\,D^p .
 \end{split}
$$
后式由均值定理及 $(1+C\delta)^{p-1}\le e^{Cp\delta}$ 得出。取 $\delta_0$ 足够小，以使积分误差不超过 $I/4$。由 (XG5)，
$$
 I/4\le Cp B\delta^{-2}\le C'p^3 B.
$$
任一 $B_{c/\sqrt p}(z)$ 上 $|P|^p$ 的积分至多 $e^{c\delta}I$，再用均值得 (XG1a)。有限个小 $N$ 用同一小盘估计及 $\int |P|^p dA=NB$，吸收小次数上限。特别地，$\Theta_{N,\infty}$ 一致有界使 $\|P\|_\infty$ 对 $p\ge1$ 一致有界。

记 $h$ 为 (XG8) 相应的对数范数极限，$h(0)=0$。由 (XG1a) 可交换 $p\to\infty$ 与 $N\to\infty$，也允许任何 $p_N\to\infty$。对 $0< a\le p\le q\le b<\infty$，以 $p$ 的极小截面测试 $q$，得
$$
 0\le h_N(q)-h_N(p)\le(1-p/q)(\log C_{a,b}-h_N(p)).
$$
在 $0$ 端，任取一个有界、对数均值为零的平面场即可由支配收敛得 $h(p)\to0$。亦可取 $p=1$ 的曲面极小组，利用 (XG1) 和球面积上界得
$\sigma\{V_W<-t\}\le Ce^{-2t}$ 对大 $t$ 一致。故 $\int V_W^2d\sigma\le C$，$\sup V_W\le C$，Taylor 展开给 $0\le h_N(p)\le Cp$ 对 $0< p\le1$ 一致。单点次数的固定小 $N$ 也可直接用其对数奇性处理。因此 $h$ 在紧化区间 $[0,\infty]$ 连续。每个 $h_N$ 对变量 $p$ 单调，由极限的有限分割夹逼得
$$
             \sup_{p\in[0,\infty]}|h_N(p)-h(p)|\longrightarrow0.
$$
XG5 下极限中缩放得到的平稳场必达极小，由对数模的拉普拉斯不可能有常正模。于是，用较大幂的极小律测试较小幂，得 $h$ 严格递增。这里全指数的一致性适用于 $h_N$ 和 $e^{h_N}$。原始 $\Theta_{N,p}$ 随 $p\to\infty$ 发散，不能连续接到 $\Theta_{N,\infty}$。

### XG7　不同曲面与次数的直接比较

沿用XG6归一。给两张固定紧曲面 $X,Y$ 及光滑正概率面积，给 $p_0>0$。用上标指明曲面。下文只用 XG2、XG3 及上节的一致上界，证明存在 $C=C(X,Y,p_0)$ 使
$$
  \sup_{p_0\le p\le\infty}|h_N^X(p)-h_m^Y(p)|
          \le C\,\min(m,N)^{-1/5}.                                    \tag{XG2a}
$$
取 $Y=X$，令 $m\to\infty$ 即给 (XG8) 相应的收敛速度。对任意有限固定幂亦可还原为 $\Theta_{N,p}$ 的同阶误差，常数此时可随幂改变。

#### 1. 源、靶的共形坐标

写 $n=\min(m,N)$，只需考虑大 $n$。取 $T=n^{1/5}$。在任一原图中写面积为 $\rho(y)d^2y$。对次数 $k=m$ 或 $N$，在图的固定紧子集内，使用
$$
 F_{y,k}(z)=y+\alpha(y)z/\sqrt k+\beta(y)z^2/k,\quad
 \alpha=\rho^{-1/2},\qquad
 \beta=-\tfrac12(\partial_y\log\rho)\alpha^2 .
$$
$\partial_y$ 为 Wirtinger 导数。$\log(k\rho(F)|F'|^2)$ 在零点值及一阶项均消失，因为一次导数的系数为 $(\alpha\partial_y\log\rho+2\beta/\alpha)/\sqrt k$。在 $|z|\le C_1T$，$F$ 单叶，放大面积密度 $1+O(|z|^2/k)$。有限图局部势乘 $k$ 后，消去至三阶的调和多项式。混合三次项由密度的一阶导数为零而消失，四阶 Taylor 余项给
$$
                \varphi_{y,k}(z)=\pi|z|^2/2+O(|z|^4/k).
$$
常数可随固定 $C_1$ 改变。标架可在各图光滑依赖中心而选取，直接在该图固定一个全纯标架及面积势，然后移去实调和部分和上述 Taylor 项。

在 $Y$ 的有限图中用紧支的光滑单位分解 $\{\rho_j\}$，联合抽取图号与中心，法则为 $\rho_j(y)\,d\sigma_Y(y)$。对于每个固定 $|z|\le C_1T$，随机点 $F_{j,y,m}(z)$ 的分布相对于 $\sigma_Y$ 的密度满足
$$
                         1+O(T/\sqrt m).                              \tag{XG3a}
$$
确实，固定 $z$ 后，映射 $y\mapsto F_{j,y,m}(z)$ 在分割支集的邻域内与恒等映射的 $C^1$ 差为 $O(T/\sqrt m)$。用图内截断将位移延伸为全局光滑小扰动，足够小即为微分同胚。推前每个 $\rho_j\sigma_Y$ 后密度与 $\rho_j$ 的一致差为 $O(T/\sqrt m)$，求和即得。不能直接使用不连续的图选择来断言该逐点密度界。

#### 2. 在网格上移植和校正

在 $X$ 的固定有限图中用边长约 $T/\sqrt N$ 的原坐标方块，按XG5方法铺至余区概率面积 $O(T/\sqrt N)$。记 $E$ 为全部开块并集的补集，含网格线。每一整块都落在其中心的 $F_{x,N}$ 的 $|z|\le C_1T$ 像中，取 $C_1$ 充分大即可。方块可以在原坐标内划，不要求在新的 $z$ 坐标下仍是方块。

固定 $p_0\le p\le\infty$，取 $Y$ 上 $m$ 次极小截面 $P$。由XG3、XG6，$\|P\|_\infty\le M$，其中 $M\ge1$ 与 $m,p$ 无关。$\int\log|P|\,d\sigma_Y=0$ 还给 $\int\log^-|P|\,d\sigma_Y\le\log M$。在 $X$ 上固定任意 $N$ 次有效除子丛。每块按 (XG3a) 抽取源中心，把 $P$ 的局部全纯分量放入靶标架得到块内全纯截面 $A$。对靶点的坐标 $z$，写 $a=|A|$、$t=|P(F_{j,y,m}(z))|$，则
$$
       e^{-r}t\le a\le e^r t,\qquad r=CT^4/n.
$$
可假设 $a\le2M$。设 $s=d_N(\cdot,E)$，$q=e^{-\nu s}$。先取小的固定 $\epsilon>0$，再取小的固定 $\nu>0$。取 $S_0=(1-q)A$，在 $E$ 上补零。这是全局 Lipschitz 截面，边界迹为零，弱 $\bar\partial$ 无边界测度，且 $|\bar\partial S_0|\le C M\nu q$。因 $q$ 的对数 Lipschitz 常数为 $\nu$，(XG2) 的校正 $u$ 满足 $|u|\le C M\nu q$。置 $T_0=S_0-u$，加 (XG4) 的 $b=\epsilon q$ 所给独立相位扰动 $Z$。取常数使 $|u|+|Z|\le q$，得到全纯 $S=T_0+Z$ 及
$$
       |S|\le(1-q)a+q\quad\hbox{于块内},\qquad |S|\le1\quad\hbox{于 }E.
                                                                    \tag{XG4a}
$$
这些选择都与 $p,m,N$ 无关。虽然 $b$ 在深处很小，每个有限次数仍严格正。

#### 3. 对数损失的积分

给定源样本，设 $D_*=\max(|T_0|,c'\epsilon q)$。有 $D_*\ge a-(2M+1)q$。故对块内 $a>0$，
$$
   \mathbb E_\xi\log|S|\ge\log D_*
           \ge\log a-C\min(1,q/a).                                    \tag{XG5a}
$$
当 $a>2(2M+1)q$ 时对 $\log(1-(2M+1)q/a)$ 估计即可。其余情形用 $D_*\ge c'\epsilon q$，放大常数。源值为零的点按扩展实数解释。由 (XG3a) 和对数一阶矩，
$$
 \mathbb E_{\rm src}\log a\ge-r-C T/\sqrt m,\qquad
 \mathbb E_{\rm src}\min(1,q/a)
      \le C\int_Y\min(1,q/|P(v)|)\,d\sigma_Y(v).
$$
第二式把随靶点变化的源分布控制为同一个测度，因而可以先对靶点积分。任意非负递减函数 $G$ 都有
$$
 \int_{X\setminus E}G(s)\,d\sigma_X
          \le \frac C T\int_0^\infty G(l)\,dl .
$$
在每个原坐标方块内，放大距离 $s$ 至少为到该块边界的放大欧氏距离乘固定常数，因为任何出块路径都先穿过该边界。逐条内平行边积分后求和即得。对固定 $t>0$，
$$
 \int_0^\infty\min(1,e^{-\nu l}/t)\,dl\le \nu^{-1}(1+\log^-t).
$$
所以 (XG5a) 的末项总损失为 $O(1/T)$，无需任何端点零点分离。$E$ 上 $q=1$，期望对数下界为 $\log(c'\epsilon)$。综合得到
$$
      \mathbb E\int_X\log|S|\,d\sigma_X
          \ge -C\left(T^4/n+T/\sqrt n+1/T\right).                      \tag{XG6a}
$$

#### 4. 幂费用与端点

对 $1\le p<\infty$，(XG4a) 的凸性和 (XG3a) 给
$$
 \mathbb E |S|^p
 \le(1-q)e^{pr}(1+C T/\sqrt m)\Theta^Y_{m,p}+q
 \le e^{pr}(1+C T/\sqrt m)\Theta^Y_{m,p}
$$
于块内，第二步用 $\Theta^Y_{m,p}\ge1$。最后上界在 $E$ 上也成立。对 $p_0\le p<1$，用 $|S|^p\le a^p+q^p$ 和 $\int_X q^p d\sigma_X\le C_{p_0}/T+O(T/\sqrt N)$，得相同积分上界加 $C_{p_0}(1/T+T/\sqrt N)$。对端点，(XG4a) 给 $\|S\|_\infty\le e^r\Theta^Y_{m,\infty}$。以上各式与 (XG6a) 结合，按 XG5 取期望和 Jensen，即得
$$
     h_N^X(p)\le h_m^Y(p)+C_{p_0}\left(T^4/n+T/\sqrt n+1/T\right).
$$
取 $T=n^{1/5}$，交换源、靶，再用一致有界性补足有限小 $n$，得 (XG2a)。此速度来自本节局部移植的误差平衡，未证明其最优性。常数可随两张曲面和 $p_0$ 变化，本节不声称对退化曲面族或 $p_0\downarrow0$ 一致。

### XG8　全部指数的统一速度


对两张固定且具有光滑正概率面积的紧曲面，沿用上一节的 $h_N^X,h_m^Y$ 和 $n=\min(N,m)$。有
$$
 \sup_{p\in[0,\infty]}|h_N^X(p)-h_m^Y(p)|\le C_{X,Y} n^{-1/17} .
 \tag{XC1}
$$
这里 $\infty$ 包含在上确界中。于是 $h_N^X$ 及 $\exp h_N^X$ 趋向各自的普适极限也有相同的全区间误差阶。只需证明 $0< p\le1$，大幂沿用上一节。下证不需要极小截面在 $p\downarrow0$ 时有统一振幅上界。

#### 1. 小幂极小者的平均控制

以 $P$ 表示源曲面 $Y$ 的 $m$ 次、$p$ 幂极小者，$V=\log|P|$ 按均值零归一。XG6 零端估计给
$$
 \Theta_{m,p}^Y\le e^{Cp^2},\qquad
 \int_Y(V^+)^2d\sigma_Y\le 2p^{-2}\big(\Theta_{m,p}^Y-1\big)\le C,\qquad
 \int_Y |V|\,d\sigma_Y\le C .
 \tag{XC2}
$$
第二个式子由 $e^{pv}-1-pv\ge p^2(v^+)^2/2$，最后一个用零均值。这是平均估计，允许大的个别峰值。

按 XG7的共形坐标、源图随机中心和靶整块铺法，取 $1\ll T\ll\sqrt n$，$r=CT^4/n\le1$。令 $E$ 为靶曲面 $X$ 上的未铺区及所有边界，$\sigma_X(E)\le CT/\sqrt N$。每个块内移植截面 $A$ 的模 $a$ 满足
$$
 e^{-r}|P(F_{y,m}(z))|\le a\le e^r|P(F_{y,m}(z))|.
$$
将每个块自己的 $A$ 延至块外固定放大距离的邻域，彼此不要求相容。选取坐标的常数 $C_1$ 略大即可在该邻域保持上述比较及源点密度估计。对任一固定靶点，期望取源图号及源中心，
$$
 \mathbb E_{\rm src}a^p\le e^{pr}(1+CT/\sqrt m)\Theta_{m,p}^Y\le C,\qquad
 \mathbb E_{\rm src}\log a\ge-r-CT/\sqrt m .
 \tag{XC3}
$$
后一式用 (XC2) 和密度的双侧控制。分块移植不需要全局上确界。

#### 2. 只使用边带振幅的校正

记 $s(x)=d_N(x,E)$。在每块取 $S_0=\min(1,s)A$，在 $E$ 上取零。边界迹为零，每个固定实现是全局 Lipschitz 截面。其弱 $\bar\partial$ 仅在块内宽一的边带有贡献，模至多 $Ca$。在每个块的边带取 $O(T)$ 个中心 $z_i$，用半径固定的放大盘覆盖，标记其所属块。总数至多 $CN/T$。设 $D_i$ 为对应块的延拓 $A$ 在该盘上的模上确界。由稍大盘上的局部次均值，
$$
 D_i^p\le C\int_{B_{C_2}(z_i)} |A|^p\,dA,\qquad
 \mathbb E_{\rm src}D_i^p\le C .
 \tag{XC4}
$$
常数对 $0< p\le1$ 一致，因为在固定半径盘上改用中心全纯标架，$e^{\pm p\varphi}$ 统一有界，$|f|^p$ 对任何 $p>0$ 都次调和。第二式用 (XC3) 和 Fubini。覆盖盘若跨块只用其所属块的延拓。

取固定 $0<\nu<\min(\eta,\eta'/2)$，定义
$$
 q(x)=e^{-\nu s(x)},\quad
 D(x)=\max_i D_i e^{-\nu d_N(x,z_i)},\qquad b(x)=q(x)+D(x).
$$
没有中心时令 $D=0$。$\log b$ 的 Lipschitz 常数至多 $\nu$。由边带覆盖与 (XG2)，校正 $u$ 满足 $|u|\le CD$，且块上 $|S_0-A|\le CD$。具体若 $y$ 属于第 $i$ 个边带盘，则
$e^{-\eta d_N(x,y)}a(y)\le C D_i e^{-\nu d_N(x,z_i)}$。
设 $T_0=S_0-u$，条件于源样本后用 (XG4) 对 $b$ 作独立相位扰动 $Z$，$S=T_0+Z$。则
$$
 |S|\le {\bf1}_{X\setminus E} a+Cb,\qquad
 \mathbb E_\xi\log|S|\ge\log\max(|T_0|,c b),\qquad
 |T_0|\ge a-CD\quad\text{在块内}.
 \tag{XC5}
$$
由于 $q=1$ 于 $E$，该处对数期望有固定下界。因 $b>0$，几乎每一实现均给非恒零截面。每个固定 $N,m,p$ 上各局部样本有有限上界，且 $q$ 有正下界，取对数期望、交换积分合法。

#### 3. 边带损失

每个中心 $s(z_i)\le C$。由 $s(x)\le C+d_N(x,z_i)$、(XC4)、放大球体积 $\le C l^2$ 和中心计数，
$$
 \begin{aligned}
 \mathbb E_{\rm src}\int_X(e^{\nu s/2}D)^p\,d\sigma_X
 &\le \frac C N\sum_i \mathbb E_{\rm src}D_i^p
       \int_X e^{-\nu p d_N(x,z_i)/2}\,dA(x)\\
 &\le \frac C{Tp^2}.
 \end{aligned}
$$
又由块内距离层的面积界，
$$
 \int_X(e^{\nu s/2}q)^p\,d\sigma_X
 \le C\left(\frac1{Tp}+\frac{T}{\sqrt N}\right).
$$
故由次可加性
$$
 \mathbb E_{\rm src}\int_X b^p\,d\sigma_X
 \le \mathbb E_{\rm src}\int_X(e^{\nu s/2}b)^p\,d\sigma_X
 \le C\left(\frac1{Tp^2}+\frac{T}{\sqrt N}\right)=:\mathcal E .
 \tag{XC6}
$$

由 (XC5)，当 $a>2Cb$ 时用 $\log(1-Cb/a)$，否则用 $\log(c b)$，得块内
$$
 \mathbb E_\xi\log|S|\ge\log a-C\min(1,b/a).
$$
取 $q_1=e^{-\nu s/2}$，有逐点估计
$$
 \min(1,b/a)\le\min(1,q_1/a)+(b/q_1)^p .
$$
若 $b\le q_1$，第一项即够，反之第二项至少一。第一项按源点密度及 $r\le1$ 得
$$
 \mathbb E_{\rm src}\min(1,q_1/a)
 \le C\int_Y\min(1,q_1/|P(v)|)\,d\sigma_Y(v).
$$
再对整块逐层积分，$\int_0^\infty\min(1,e^{-\nu l/2}/t)\,dl\le C(1+\log^-t)$ 及 (XC2) 给总量 $O(1/T)$。第二项已由 (XC6) 控制。结合 (XC3) 和 $E$ 上的下界，
$$
 \begin{aligned}
 \mathbb E\int_X\log|S|\,d\sigma_X
   &\ge-C(r+T/\sqrt n+\mathcal E),\\
 \mathbb E\int_X |S|^p\,d\sigma_X
   &\le e^{pr}(1+CT/\sqrt m)\Theta_{m,p}^Y+C\mathcal E .
 \end{aligned}
$$
后一式由 (XC5) 及次可加性。对每一实现用 $S$ 的除子测试 $h_N^X(p)$，再对 $\log\int |S|^p$ 用 Jensen，因 $\Theta_{m,p}^Y\ge1$ 得
$$
 h_N^X(p)\le h_m^Y(p)+C\left(\frac{T^4}{n}+
       \frac{T}{p\sqrt n}+\frac1{Tp^3}\right).
 \tag{XC7}
$$
这里 $p^{-3}$ 包括二维指数尾积分的 $p^{-2}$ 和对数范数的 $p^{-1}$。没有 $\|P\|_\infty$ 进入常数。

#### 4. 指数选择

若 $0< p< n^{-1/17}$，直接用两边 $0\le h_k(p)\le Cp$。若 $n^{-1/17}\le p\le1$，取 $T=n^{4/17}$，则 $T^4/n=n^{-1/17}$，$T/(p\sqrt n)\le n^{-7/34}$，$1/(Tp^3)\le n^{-1/17}$。坐标与延拓所需小量成立。交换两曲面再合并 $p\ge1$ 和 $p=0$，得到 (XC1)。有限小 $n$ 由 $h_k(p)\le h_k(\infty)\le C$ 统一吸收。以上不声称两个指数最优。

## HC　小幂下的共同精确常数与任意联合极限

### HC1　平稳对数场

本节格最优性部分只取 [O] 所给 (LB1)。$Q=|\Phi|^2$ 仍用面积一三角格 $\mathcal L$。写
$$
 \Phi_0=\Phi\exp(-\langle\log|\Phi|\rangle),\qquad
 D_\triangle=\langle (\log|\Phi_0|)^2\rangle
         =\frac1{4\pi^2}\sum_{\ell\in\mathcal L^*\setminus\{0\}}|\ell|^{-4}.
$$
等式由周期的 $\Delta\log|\Phi|=2\pi(\sum\delta-1)$ 逐频率给出，Fourier 相位 $-2\pi i$。若 $u$ 为平面平稳最低能级场，允许无一致振幅界，则
$$
                   \mathbb E(\log|u(0)|)^2\ge D_\triangle.             \tag{HC1}
$$
等号仅在场几乎必然是 $\Phi_0$ 的旋转、磁平移及常相位像时成立。

只须看左侧有限时。令 $V=\log|u|$，$X$ 按重数计零点，则 $\Delta V=2\pi(X-1)$，取期望给强度一，且以固定光滑大帽控制单位窗点数给点数二阶矩有限。用 J2 的构造，仅将频率变量改成每周期计，记 $V$ 的未减均值二次谱为 $\mu$，$X-1$ 的谱为 $\mathfrak S$。由方程
$$
      d\mathfrak S=4\pi^2 |\xi|^4 d\mu,\qquad
                      \mu(\mathbb R^2)=\mathbb E V(0)^2.
$$
最后一式用高斯近似恒等核及二阶平移连续性。后者由样本在有界盘的 $L^2$ 平移连续性、稍大盘的可积平方界与平稳性得到。

对 $s>0$，
$$
   \int e^{-s|\xi|^2}d\mathfrak S(\xi)
       \ \ge\ \sum_{\ell\in\mathcal L^*\setminus\{0\}} e^{-s|\ell|^2}.
$$
确实按 (J2) 取 Fourier 模平方为左边乘子的高斯试探，左边即
$(\pi/s)A_X(\pi^2/s)-1$，其中 $A_X$ 如 Z1 含对角。将 (LB1) 换回胞面积一，周期求和给 Z1 的 (G)，故该式不小于三角格值。乘 $s$ 从零积到无穷，非负积分给
$4\pi^2\mu(\mathbb R^2\setminus\{0\})\ge4\pi^2 D_\triangle$。

若 (HC1) 取等，所有高斯由连续性取等，Z1–Z2 使零点过程为三角格像的混合，且 $\mu(\{0\})=0$。扣掉对应移位的归一周期对数模，差为平稳调和场，有限二次矩。以任意大盘调和内估计，梯度的均方根至多常数除以盘半径，故为随机常数。大盘平均 $V$ 在均方下趋零，因其谱在零处无原子，周期对数模的胞平均为零。因此常数为零，两整函数因子之比为模一常数。

### HC2　平面、球面与紧曲面

有
$$
 \begin{split}
 \lim_{\beta\downarrow0}\frac{\rho_\beta(\mathbb C)}{\beta^2}
   &=\lim_{\substack{N\to\infty\\\beta\downarrow0}}
       \frac{\rho_{N,\beta}(S)}{\beta^2}=D_\triangle,\\
 \lim_{\substack{N\to\infty\\p\downarrow0}}
  \frac{\Theta_{N,p}(X)-1}{p^2}&=\frac{D_\triangle}{2}.            \tag{HC2}
 \end{split}
$$
极限不要求两个参数的速率关系。前两式不强制对数均值为零，第三式强制均值为零。达到相应首常数时，均匀中心的局部极限场都支在 HC1 的等号类中。圆盘版本取距边界至少平方根半径的中心。

先证下界。各选费用除以相应幂平方有界的序列，以 $v$ 记对数模。前两式的非负被积量是
$J_p(v)=((e^{pv}-1)/p)^2$（$p=\beta$），第三式则用
$K_p(v)=(e^{pv}-1-pv)/p^2$。
两者都有 $v_+^2$ 乘正常数的下界。故在任一固定盘，正对数平方积分的期望一致有界。按 AH2 或 XG5 取样。由全纯因子对数的次均值不等式，这给内盘上模上确界的对数正部紧性，逐盘 Montel 得局部极限场平稳。对趋于有限值的对数，费用分别趋于 $v^2$ 及 $v^2/2$。若对数趋负无穷，则两费用都趋无穷，因可先在负半轴取任何固定负值作下界。用 Fatou 及 HC1 得结论，等号也由此确定。

平面上界以 $\Phi_0$ 的周期模作试探，负对数用平方支配，正部有界，故可直接取极限，最后逐盘逼近。紧曲面上用 XG5 将同一三角态随机平移后移植。我们说明所得 $S$ 满足
$$
 \limsup_{\epsilon\downarrow0}\limsup_{T\to\infty}
       \limsup_{N\to\infty}\mathbb E\int(\log |S|)^2d\sigma
                    \le D_\triangle.                                \tag{HC3}
$$

在 XG5 的选择中，随机峰幅度为 $\epsilon$，故条件于移植样本后
$\mathbb E_\xi|\log|S(z)||^2\le C(1+|\log\epsilon|^2)$
对所有点成立。事实上对最近的单个峰先算圆积分，圆上模小于 $s$ 的角比例至多 $C\min(1,s/\epsilon)$，因为圆半径有 $c\epsilon$ 下界。积分对数尾即得。固定 $\epsilon$ 时外区和边带因此无贡献于迭代极限。内部有 $\big||S|-|\Phi_0|\big|\le C\epsilon$，三角态取该块的平移样本。$|\Phi_0|\le\sqrt\epsilon$ 的概率至多 $C\epsilon$，因每胞一个简单零点。该部分由圆积分界趋零。剩余部分对数之差至多 $C\sqrt\epsilon$，故得 (HC3)。

因此可选出模一致有界的确定截面列，对数二次矩至多 $D_\triangle+o(1)$，按固定精度选定所有充分大的 $N$ 再取慢对角即可。第二式的 $J_p$ 在负半轴至多 $v^2$，正部仅差 $O(p)$。第三式将对数减均值，方差只减不增，正部仍有统一上界，$K_p$ 在负半轴至多 $v^2/2$。这证明所有上界。[Hed] 备注 7.1.4 的零端极限本身只需平面试探上界，不需要 (LB1)。
