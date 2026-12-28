# B2　涡旋总数、转变场与障碍区域

先读 MO、MN、MH 的假设，再读 NA、NT、NZ 的相邻整数支，最后看 NC 按真实总数选择的障碍。

MB 至 ME 的局部工具在 B1。磁场的度数变分见 V02。这里的极限参数是样品与外场尺度，与 V03 固定材料参数的整平面极限不同。

## MO　全体零点、无涡旋边层与障碍区域

### MO1　有限参数的障碍

取任意固定 $\eta>0$，将 MZ 的场强范围扩成
$$
       (1/2+\eta)L\le h,\qquad h/K^2\to0 .
$$
仍用磁长度坐标、$Q,\ell,O$。令 $a=1-\ell/(2h)$，$a$ 有固定正下界。令 $H$ 是边值为 $h$、约束 $H\ge ah$ 下
$$
                \int_O (|\nabla H|^2+H^2/h)
$$
的唯一极小者，$\Sigma=\{H=ah\}$。把 $H$ 除以 $h$ 并还原坐标，就是 [SS] (1.27) 所涉常障碍问题取参数 $h/\ell$。若用该文的 $|\log(\epsilon\sqrt h)|$，障碍高度相差常数，本章以这里写出的高度为准。

有仅依赖样品及 $\eta$ 的常数 $c,C>0$，对所有充分远参数成立下列结论。

1. **全样品**中每个真实零点都是简单正向零点，相互至少相距 $c$，且距物理边界至少 $c\sqrt\ell$（仍以磁长度量度）。整个闭样品在距零点至少 $a_0/Q$ 处有 $f\ge1/2$。
2. 用 MZ5 的小半径核平滑磁场，在可卷积且距边界至少二的区域
$$
              |B*\omega-H|\le C\log\ell .
                                                                    \tag{MO1}
$$
   每个零点满足 $0\le H(p)-ah\le C\log\ell$。这里不把势的次水平集误写为到接触集的距离界。

3. 对 $\Sigma$ 中距其补集至少 $C\sqrt{\log\ell}$ 的位置，到零点距离至多 $C$。在此区域加上固定深度余量后，(MZ1) 及其分片光滑窗版本成立，且以 $a$ 替代通量密度只再花 $C |D|(\log\ell)/h$ 加周长阶。MX、ME 在这一区域的任意指定中心与窗口有相应推广，见 MO6。若接触集为空，则涉及其内部的断言不使用。

由 (MT9)，$0< c\le B/h\le C$，$|B-h|\le\ell/2+2\log\ell+C$。本章只需这个有对数余项的逐点估计。

### MO2　半平面与最近的一个零点

MZ2 至 MZ3 的局部证明在正深度照用，式 (MZ2) 中背景 $B/h$ 只需有界。MZ4 的极限可将背景换成弱星子列极限，仍有固定正下界，故任何深度趋无穷的零点都是正向的。

先把 MZ2 的标量尺度紧性用于**接触物理边界**的序列。经 $Q$ 放大后，若中心到边界距离有界，则边界趋于直线，可在物理边界附近用法向规范，即法向联络为零，切向分量在边界取零，由积分曲率恢复。按 MP2，此联络在每个固定片上连同一阶导数趋零，边界曲率随放大趋零。标量满足齐次法向条件，由边界内估计在闭片上有 $C^1$ 子列极限。允许触边的任意紧支标量变化，给出半平面自由极小者。

偶反射是全平面局部极小者，因为任一紧支试探剖成两半后分别可比。反射对称排除单个度一或负一涡旋，故必为模一常数。由此所有零点到边界的距离乘 $Q$ 一致趋无穷。MZ2 的模下界、简单性及标量尺度分离也在整个闭样品有效。

若有零点，取最近边界的一个 $p$，距边界 $d$，度为 $\sigma$。要排除 $d=o(\sqrt\ell)$。先处理 $d$ 有界的子列。用 $d$ 为单位放大，原点取最近边界点，$p$ 在 $(0,1)$，边界趋于直线。以新坐标 $z$ 记
$$
       U(z)=\sigma(B(y)-B(p))+\log(Qd)+C_0 .
$$
由 (MQ2)，在原点半径四的有界片内可保证 $U\ge0$。在物理边界上 $U$ 为常数 $w$，且
$$
                     w\ge\tfrac12\log(Qd)-C\to\infty,
$$
因为 MT2 镜像插入给 $|B(p)-h|\le\tfrac12\log(Qd)+C$。该插入只需 $Qd>2$ 且物理距离 $d/\sqrt h$ 充分小。

在新坐标中，$p$ 到其余零点的距离有固定正下界。否则在 $d$ 单位的内盘重作 MZ3，标量参数为 $Qd\to\infty$，背景为 $d^2 B/h$ 有界，(MQ3) 的内盘证明仍适用，分离失败时再次放大所得背景趋零。故 (MZ5) 在新坐标 $p$ 旁固定小环上给 $U$ 平均有界。

特别该环中有一小块，完全落在边界距离介于零和一之间的开带，$\int U$ 一致有界。

这与无零点带中的方程矛盾。详细说，在切向宽度为一、法向深度小于一的带中，每一到上侧留有固定余量的闭子带最终都有 $f\ge1/2$。故
$$
                {\rm div}(f^{-2}\nabla U)=\sigma d^2 B/h .
$$
由内 Harnack 不等式沿有限链传递，$U$ 在带内每一紧集有共同上界。为看到边界不相容，令 $g=(1-U/w)_+$。它在边界迹零，介于零和一之间。在宽度、深度均内缩但包含物理边界的片上，$\|\nabla g\|_2\le C$，用上式测试截断平方乘 $g$ 再除以 $w$ 即得。展平边界，弱 $H^1$ 极限仍为零迹，但在内部每一紧集 $g\to1$，矛盾。故最近距离 $d$ 趋无穷，MZ4 遂排除了全域负度点，分离也在全域成立。

### MO3　从发散距离到平方根下界

再设 $d\to\infty$ 且 $d=o(\sqrt\ell)$。仍以 $d$ 为单位，取 $\sigma=1$。有 $w\ge\ell/2-O(1)$，而方程右侧为 $o(w)$。在 $p$ 旁半径 $1/2$ 内，$U$ 平均为 $o(w)$。确实从 $1/Q$ 到 $d/2$（原磁长度单位）作 (MZ5) 的积分，其他零点全为正向，只能压低圆周均值。

背景项最多 $Cd^2$。误差 $\int |Tv|/|y-p|$ 在 $1/Q$ 到一之间用 (MZ4)，在一至 $d/2$ 用单位块覆盖和 (MZ3) 至多 $C d^2\ell^2/Q$。主对数加 $\log(Qd)$ 后，在缩放盘上的平均有界，最内小盘由 MP2。这样在上述无零点开带内有固定小块上 $\int U=o(w)$。对 $U/w$ 重复内 Harnack 链和零迹矛盾即得 $d\ge c\sqrt\ell$。

### MO4　一个保边值的平滑场

为将 (MZ6) 用到整个域，需要在无零点边带内补齐边值。仍取小半径径向概率核 $\omega$，设
$$
      c_h=\int\omega(z)e^{z_1/\sqrt h}\,dz=1+O(1/h).
$$
凡满足 $\Delta F=F/h$ 的函数，在有余量处有 $F*\omega=c_h F$。圆均值满足同一径向方程，以中心值和零径向导数定解，与指数函数的一致。定义 $\mathcal L=-\Delta+1/h$。我们构造 $V_*$，边界取值 $h$，在深度至少二之处等于 $(B*\omega)/c_h$，且全域
$$
      \left|\mathcal L V_*-(2\pi/c_h) Z*\omega\right|\le E,\qquad
                        E=C(1+\ell)^3/\sqrt Q .                     \tag{MO2}
$$
内域按 (MZ6) 直接成立。

在深度小于七的边带中 $f\to1$ 一致，由半平面和全平面分类及 MO3。以下局部范数均取深度小于五的单位块，可分成有限个半径固定的小片。

在这些片上有
$$
             \|\nabla B\|_4\le C(1+\ell),\qquad
             Q\|T\|_2\le C(1+\ell),\qquad
             \|Tv\|_2\le C(1+\ell)^{3/2}/\sqrt Q .
$$
对 $\operatorname{div}(f^{-2}\nabla B)=B/h$，先测试截断平方乘 $B-h$，用 (MT9) 得局部梯度 $L^2$ 界 $C(1+\ell)$。对截断后的 $B-h$ 用 Dirichlet Laplace 的 $W^{-1,4}$ 到 $W^{1,4}_0$ 估计，吸收 $o(1)$ 的系数扰动即给第一式。具体可在固定光滑小域或展平边界的小半片作此估计，其余截断项为 $L^2$ 源与有界向量场的散度，范数为 $O(1+\ell)$，$L^2$ 在二维嵌入 $W^{-1,4}$。第二式由 MX2 的 $k$ 方程及零法向导数，用加宽片的梯度 $L^2$ 界。第三式由 $|T|\le1$、$|v|\le4|\nabla B|$ 和 Hölder 不等式。

在整条 $0< t<4$ 的法向带上解 $\mathcal L F=0$，两边给 $B$ 的迹。设 $u=B-F$，则 $\mathcal L u=-{\rm curl}(Tv)$ 且为零迹。在任一上述单位片上 $\|u\|_2\le C E$，常数不依赖边界总长。确实以 $\zeta^2u$ 测试，其中 $\zeta(y)=\exp(-\tau|y-y_0|)$，$y_0$ 为片心，$\tau$ 为充分小固定常数。

法线上的一维 Poincaré 估计给 $\|\zeta u\|_2\le C\|\zeta\nabla u\|_2$，因法线长度有界且带坐标 Jacobian 一致可比。吸收权的梯度项，右侧按单位块求和即得。在 $1\le t\le2$，$(B*\omega)/c_h-F=(u*\omega)/c_h$ 连同二阶以内导数均为 $O(E)$。在此带用光滑截断连接靠边的 $F$ 和内侧的归一化卷积，便得 (MO2)。

### MO5　最大原理比较

障碍的标准变分不等式给 $ah\le H\le h$，$\mathcal L H\ge0$，在 $H>ah$ 处 $\mathcal L H=0$。以下只需连续代表和弱比较。也可由以 $n(ah-H)_+$ 为右端的罚问题取极限，常数 $ah-O(1/n)$ 是下解，故罚项有界，内估计给连续性。接触点离边界至少 $c_1\sqrt\ell$。确在 $t\le d_0=c_2\sqrt\ell$ 的光滑法向带，用
$$
                     ah+(\ell/2)(1-t/d_0)^2
$$
作下解。因 $|\Delta t|\le C/\sqrt h$，选 $c_2$ 充分小使 Laplace 主项 $1/c_2^2$ 支配曲率项和零阶项；两边的迹合适。

(MT9) 给接触集上 $V_*\ge ah-C\log\ell$。每个零点旁覆盖 $\omega$ 支撑的小盘上则 $V_*\le ah+C\log\ell$，因为 $B(p)\le h+\ell/2+O(\log\ell)$，(MZ5) 和 MZ5 零点旁 Harnack 界仍成立。

比较函数取为
$$
              H\pm\{C\log\ell+E(h-H)\}.
$$
上函数的 $\mathcal L$ 不小于 $E$，故在去掉核支撑后压住 $V_*$，核支撑上已知。下函数在非接触区的 $\mathcal L$ 不大于 $-E$，故在该区低于 $V_*$，接触集上已知。物理边界值恰给所需的顺序。以差的正部测试即可，不需自由边界正则。由于 $E\ell=o(1)$，这就证明 (MO1) 和零点的次水平集结论。

### MO6　接触集内部

在 $\Sigma$ 上 $V=B*\omega$ 的振幅至多 $C_2\log\ell$。由 (MZ6)，避开核支撑后 $\Delta V\ge c_3>0$，且处处 $|\Delta V|\le C$。在 $\Sigma$ 内距其补集超过 $C_4\sqrt{\log\ell}$ 处重做 MZ5 的证明即可得到覆盖和 $|\nabla V|\le C$。具体把该证明里的深度基准 $\sqrt\ell$ 换成 $\sqrt{\log\ell}$，振幅上界换成 $C_2\log\ell$，圆平均增长系数改成 $c_3/4$，先取足够大的初始搜寻半径倍数，再取可执行倍增的深度倍数。(MZ7)–(MZ8) 由零点旁估计及 (MQ2) 原样保留，故从粗覆盖到一致覆盖的步骤不变。MZ6 给通量误差。卷积通量密度由 (MO1) 与 $a$ 相差 $O((\log\ell)/h)$，去掉卷积只损失边带。

将深度倍数再放大一倍，则相对于以上估计所需区域有趋无穷的余量。取其中任意中心或整窗，沿子列设 $a\to a_\infty>0$。此时 MX 的磁长度极限背景为 $a_\infty$，单位密度坐标为 $y\sqrt{a_\infty/(2\pi)}$，MX1 的三条结论照用。说明和原证明的差别。

此时不能声称 $B/h$ 在芯内一致趋于 $a_\infty$。由 $V=ah+O(\log\ell)$、(MQ2) 从附近零点给 $B-V$ 固定盘上的一致下界以及卷积定义，$B-V$ 有局部一致 $L^1$ 界（用稍大一圈积分）。故 $B/h-a$ 在每一固定盘上强 $L^p$ 趋零，$1\le p<\infty$，因为它一致有界。取局部联络为 $a_\infty y^\perp/2$ 加上以 $B/h-a_\infty$ 为 Laplace 源的零边值解的旋转梯度，后一项由 $p>2$ 的估计一致趋零。扣除 $V(0)$ 后，MX2 的 Harnack、内估计和核环界不变。极限方程为 $-\Delta H_{\rm loc}=2\pi Z_0-a_\infty$，有限替换与缩放在等点数时没有额外常数。故 MX3 以后在单位密度坐标完全相同。

对 ME，(ME1) 两个极限依次换成 $a_\infty/2$、$a_\infty$，其中**第一式只取 $e_Q$**。对于 $G$ 第一极限为 $a_\infty/2+(1-a_\infty)/4$。

(ME2) 两式左边不变，右边分别换成
$$
 w(a_\infty)=\frac{a_\infty w_0}{2\pi}
              +\frac{a_\infty}{2}\log\sqrt{2\pi/a_\infty},
       \qquad w(a_\infty)+\frac{a_\infty\gamma_*}{2\pi}.
$$
确在各单核仍可取有界曲率的径向规范，ME2 的上界拼接只用其 $O(r)$ 界和速度极限。改变单位密度坐标只改变穿孔半径补偿及单位面积点数。由 (MO1)、覆盖和 (MX1)，每个单位块 $\int(B-ah)^2\le C(1+\log^2\ell)$，所以 (ME2) 的最后余项仍趋零；把未移心的磁能除以 $\ell$ 则得 $(1-a_\infty)/4$。这是接近第一临界场时不可忽略的差别。上述极限均可直接以随参数变化的 $a$ 代入右边后写为差趋零，因每个子列有 $a$ 收敛的进一步子列。

### MO7　第一排的深度

若 $L\ll h\ll K^2$，则在磁长度单位中记 $r_*=\sqrt\ell$，
$$
 \min_{p\in Z}\operatorname{dist}(p,\partial O)
     =r_*+O\big(\ell/\sqrt h+\sqrt{\log\ell}\big).                    \tag{MO3}
$$
更精确地，所有点的深度都达到右端的下界，而对每个指定的边界点 $z$，其向内法线从 $z$ 起走 $r_*+C(\ell/\sqrt h+\sqrt{\log\ell})$ 的位置，固定距离内必有真实零点。

确实令 $d_\pm=r_*(1\pm C r_*/\sqrt h)$，$t$ 为法向深度。比较
$$
              H_\pm=ah+\tfrac12\ell(1-t/d_\pm)_+^2 .
$$
在各自非平坦带内 $\Delta H_\pm=\ell/d_\pm^2+O(r_*/\sqrt h)$，$H_\pm/h=1+O(\ell/h)$。选 $C$ 充分大，则 $H_+$ 在全域为上解，$H_-$ 在超过障碍处为下解，拼接处一阶导连续。故 $H_-\le H\le H_+$。由 MO1 的零点次水平集界，深度不小于 $d_--C'\sqrt{\log\ell}$。深度超过 $d_+$ 后全为接触区，故 MO6 给另一方向。两项误差均为 $o(r_*)$。

## MI　全场区最优的第二项

### MI1　目标与大盘内的标量能

对 MP1 模型、任意固定 $C_0>0$ 及 $0< h\le C_0K^2$，令 $\ell_0=\max(2,\log(K/\sqrt h))$，则
$$
        \|B-h\|_\infty\le\tfrac12\ell_0+\tfrac14\log\ell_0+C.          \tag{MI1}
$$
在这一全范围，两个系数均不能减小，正峰和负谷分别有饱和的例子。

若不然，取减去前两项后无界增长的序列。由 (MT9)，$\ell=\ell_0\to\infty$，由 (MP1) 及 $L=\ell+(\log h)/2$，必有 $h/\ell\to\infty$。因此 MO 全部适用。用磁长度坐标，在半径 $t\ge c_0\sqrt\ell$ 的内盘，假设两倍盘并固定宽度邻域仍为内盘，则
$$
                        \int_{D_t}e_Q\le C_{c_0}\ell t^2 .            \tag{MI2}
$$
为此，在 $D_{3t/2}$ 取 $\chi$ 为一，截断于两倍盘，$|\nabla\chi|\le C/t$。由 $j=-\nabla^\perp B$、$\operatorname{curl} v=2\pi Z-B/h$ 直接得到
$$
 \int\chi^2 f^2|v|^2=
    \int\chi^2(B-h)(2\pi Z-B/h)
      +\int (B-h)\nabla^\perp(\chi^2)\cdot v .
$$

第一项由分离及 (MT9) 至多 $C\ell t^2$。第二项在半径 $a_0/Q$ 的核外用 $f\ge1/2$，以左侧的一半和 $C\ell^2$ 控制。核内由 $|v|\le C/r$ 每核至多给 $C\ell/(Qt)$。于是角能估计成立。再在留足截断余量的内区测试 $1-f$ 的方程。乘以截断平方乘 $1-f$，右端核外由角能控制，核内 $f|v|^2\le C Q/r$，每核只贡献常数。可先挖去更小圆盘再恢复，因固定参数时 $\nabla f$ 有界。左端吸收截断交叉后给模梯度平方和核外势能，核内势能直接由面积估计。(MI2) 得证。

### MI2　不扭曲插入点附近的拉回

回到物理坐标。将 MT2–5 的半径改为
$$
                        d=\sqrt{\ell/h}.
$$
距边界不超过 $8d$ 时用 MT2 的镜像比较直接给 (MI1)。否则使用 MT3 的 $p,\xi,J,W$。在 $D_{d/2}(z)$ 中 $\operatorname{div}W=0$，因 $\xi$ 可选在固定远盘（若 $z$ 距边界有固定下界，也可在其旁选一不含 $z$ 的小盘）。在此取流函数，令其在 $z$ 为零，乘截断一于 $D_{d/4}$、零于 $D_{d/2}$ 外，将其旋转梯度从 $W$ 中减去。保持 (MT4)，但 $W$ 现在于 $D_{d/4}$ **恒为零**。局部流函数模至多 $C/h$，余下导数界由 (MT4)。

现 $\eta(x)\le1/\ell$，所以 (MT5) 的流估计仍成立，$F$ 在 $D_{d/4}$ 内恒等。在 (MT7) 第一式的半径 $u\ge d$ 的段中，以半径 $c'd$ 的小盘覆盖 $S$，取 $c'$ 足够小以满足 (MI2) 内域条件。至多 $C(u/d)^2$ 个盘，每盘能量至多 $C\ell h d^2$，故
$$
              \int_S\eta^2 e\le C\ell/(h d^2)\le C.
$$
第二式仍为 $O(1)$，因为 $\log(Kd)=\ell+\tfrac12\log\ell$。在 $R_m$ 的估计直接用 (MT9) 的 $O(\ell)$，从而
$$
                \int R_m^2\le C(1+\ell^2/(h^2d^2))=O(1).
$$
故 (MT8) 保持。MT5 里两种电流变换的交叉误差只需在 $d/4\le r\le d$ 计算，该处 $\int |v|^2\le C$，这里 $v$ 表示 MT5 的新增速度。由 Cauchy 和改进后的 (MT7)，总误差 $O(1)$。照 MT5 分部积分得
$$
                   |B(z)-h|\le\tfrac12\log(Kd)+C,
$$
与违例假设矛盾。

## SI　首个涡旋附近的对数余项

### 1. 结论与适用范围

在 MP 的齐次自由边界模型中，若只要求 $h\ge(1/2+\eta)\log K$、$h/K^2\to0$，则一般不能把 MT 的余项降为 $O(1)$。即便只在实际零点取值，所提双边界也有反例。以下在一个固定圆盘上推导，使用 MP2、MQ2–3、MT2 的试探及 MZ2–4 的局部论证，不需事先假定首个涡旋的进入场或位置。

取 $\Omega=D_R$，用物理坐标，设
$$
 L=\log K,\qquad b(x)=I_0(|x|)/I_0(R),\qquad
 \beta=1-b(0),\qquad c_*=(2\beta)^{-1}.
$$
这里 $\Delta b=b$，$b|_{\partial\Omega}=1$，$b(x)-b(0)\ge c_R|x|^2$，由 $I_0$ 的幂级数即见。固定 $R$ 时 $c_*>1/2$。给定任意 $\eta>0$ 也可先固定足够小的 $R$ 使 $c_*>1/2+\eta$。

存在固定 $A_0$，对每个固定 $A>A_0$，令 $h_\pm=c_* L\pm A$，分别以 $h=h_\pm$ 定义 $Q=K/\sqrt h,\ \ell=\log Q$。充分大的 $K$ 下，每个全局极小者有以下性质。

* 在 $h_+$，有且仅有一个实际零点 $p$，正向简单，$|p|=O_A(h^{-1/2})$，并且
$$
 B(p)-h=\frac L2+O_A(1)
       =\frac\ell2+\frac14\log\ell+O_A(1).                     \tag{SI1}
$$
* 在 $h_-$，无零点，并且
$$
 \min_\Omega(B-h)=-\frac L2+O_A(1)
         =-\frac\ell2-\frac14\log\ell+O_A(1).                   \tag{SI2}
$$

因此两列都有 $\|B-h\|_\infty=\ell/2+(\log\ell)/4+O_A(1)$。这给任何覆盖所述全区间的上界中 $\log\ell$ 系数至少 $1/4$ 的必要条件。两列均满足 $h/L\to c_*<\infty$，并不决定另加 $L/h\to0$ 后的最优余项。

### 2. 磁长度平均保留了从宏观到磁长度的自项

以下估计一致于 $|h-c_* L|\le \sqrt L$，所以常数可以在选择 $A$ 之前确定。设实际零点组为 $Z$。使用 MO 和 MZ 的下列输入。

1. 各点正向简单，间距至少 $c/\sqrt h$，最小磁深度 $\sqrt h\,\operatorname{dist}(Z,\partial\Omega)$ 趋无穷。空组的最小深度按无穷计。
2. 写 $f=|P|$，在各半径 $a_0/K$ 核外 $f\ge1/2$，核内 $f(x)\ge c K|x-p|$。
3. 取固定非负径向光滑概率核 $\omega$，支于充分小的磁长度盘，记 $\omega_{h,x}(y)=h\,\omega(\sqrt h(y-x))$，$V(x)=\int B(y)\omega_{h,x}(y)\,dy$。在实际零点
$$
 B(p)=V(p)+\ell+O(1).                                          \tag{SI3}
$$

由 MP2 的常截面零联络比较，
$$
 \|D_AP\|_2+K\|1-f^2\|_2+\|\nabla B\|_2\le C h,\qquad
 \|D_AP\|_\infty+\|\nabla B\|_\infty\le CK .
$$
令 $T=1-f^2,\ v=j/f^2$。核外 $|v|\le2|D_AP|$，核内 $|v|\le C/|y-p|$，分离给 $\#Z=O(h)$。故
$$
 \int_\Omega |Tv|\le C(h^2+\#Z)/K\le Ch^2/K.                   \tag{SI4}
$$
物理坐标中的 (MZ2) 和边值给
$$
 (1-\Delta)(B-hb)=2\pi\sum_{q\in Z}\delta_q-\operatorname{curl}(Tv),
 \qquad B-hb\in H^1_0(\Omega).
$$
对离边界大于核半径的 $x$，令 $\phi_x$ 为 $(1-\Delta)\phi_x=\omega_{h,x}$ 的零 Dirichlet 解。它非负，且由固定圆盘上的 $W^{2,4}$ 估计
$$
 \|\nabla\phi_x\|_\infty\le C\|\omega_{h,x}\|_4\le Ch^{3/4}.
$$
因此
$$
 V(x)=h b(x)+2\pi\sum_{q\in Z}\phi_x(q)+O(1).                   \tag{SI5}
$$
确实 $Tv$ 的项至多 $Ch^{11/4}/K=o(1)$。测试可先在边界薄层内截掉 $\phi_x$，再令厚度趋零。因其边值为零，截断梯度有统一界，左边取 $H^1_0$ 极限，右边用可积性。背景平均从 $h\int b\omega_{h,x}$ 换成 $h b(x)$ 只花 $O(1)$，因为一阶矩为零，$b$ 的二阶导数有界。

若已知所有零点均距物理边界固定正距离，但第 2 项只在内域可用，仍可用同一式。将 $\phi_x$ 截到距边界 $L^{-4}$ 以上，过渡宽 $L^{-4}$。MZ2 的标量尺度证明在此区域统一有效，因为 $K L^{-4}\to\infty$，故 (SI4) 在截断支集可用。所去掉的测试函数 $H^1$ 范数至多 $Ch^{3/4}L^{-2}$，与 $\|B-hb\|_{H^1}\le Ch$ 配对的误差为 $O(L^{-1/4})$。没有删去任一实际零点。

记 $G_D$ 为 $1-\Delta$ 的零 Dirichlet Green 核，按单位点质量归一化，$d_p=\operatorname{dist}(p,\partial\Omega)$。由正性和区域单调性，
$$
 2\pi G_D(p,y)\ge \log\frac{d_p}{|y-p|}-C_R,\qquad |y-p|< d_p.
$$
可直接在 $D_{d_p}(p)$ 验证。$g(y)=(2\pi)^{-1}\log(d_p/|y-p|)$ 为 Laplace Green 函数，减去 $(1-\Delta)^{-1}_{D_{d_p}}g$ 即所需圆盘核，后项由 $(-\Delta)^{-1}_{D_{d_p}}g$ 控制，缩放后上界 $C d_p^2$。于是
$$
 2\pi\phi_p(p)\ge\log(\sqrt h\,d_p)-C .
$$
由 (SI3)、(SI5) 得到保留全部其余点正贡献的下界
$$
 B(p)\ \ge\ h b(p)+\ell+\log(\sqrt h\,d_p)
                  +2\pi\sum_{q\ne p}\phi_p(q)-C.              \tag{SI6}
$$
右端的自项恰为 $L+\log d_p$。若只把自项算至磁长度，就会漏掉从该尺度至固定内域的 $\tfrac12\log h+O(1)$。

### 3. 首个涡旋的两侧

由 (MP1)，$|B-h|\le L/2+C$。先只在 (SI6) 用 $\sqrt h\,d_p\ge1$，得到
$$
 h(1-b(p))\ge \ell-L/2-C=L/2-O(\log L).
$$
所以 $1-b(p)\ge\beta-o(1)$，所有零点一致趋向圆心。特别 $d_p\ge R/2$，把 (SI6) 中的自项补全后，得到
$$
 h(b(p)-b(0))+2\pi\sum_{q\ne p}\phi_p(q)
       \le \beta(h-c_*L)+C .                                   \tag{SI7}
$$
两项都非负。

若 $Z$ 为空，(SI5) 在圆心给 $V(0)=hb(0)+O(1)$。另一方面 (MP1) 的下侧给 $V(0)\ge h-L/2-C$。故
$$
                 \beta(h-c_* L)\le C \quad (Z=\varnothing).     \tag{SI8}
$$
这一步也可直接在圆心附近平均 MP2 的正插入比较。取 $A_0$ 大于 (SI7)、(SI8) 两常数除以 $\beta$。对 $h_-$，有点与 (SI7) 冲突。由 $V(0)=h b(0)+O(1)$ 和 $\min B\le V(0)$，再用 (MP1) 反向，即得 (SI2)。

对 $h_+$，(SI8) 排除空组，(SI7) 给每一点 $|p|\le C_A/\sqrt h$。若另有 $q\ne p$，对 $\omega_{h,p}$ 的全支集，$|q-y|\le C_A'/\sqrt h$，而 $d_q\ge R/2$。上节的 Green 下界给 $2\pi\phi_p(q)\ge(\log h)/2-C_A''$，与 (SI7) 冲突。故恰有一个点。再由 (SI6)
$$
 B(p)-h\ge L-h\beta-C=L/2-\beta A-C .
$$
同 (MP1) 合并得 (SI1)。这里 $\log h=\log\ell+O(1)$。

这也说明局部增删和面积输运的局限。在这一列上，全局极小性已经强制出现 (SI1)。若存在负插入的普适比较
$$
 0\le\pi\ell-2\pi(B(p)-h)+O(1),
$$
右侧将趋负无穷。任何把这一线性项保持不变的上界，额外代价至少需 $\frac\pi2\log h-O_A(1)$。这是一项对全部此类比较的必要限制，不依赖 MT 具体试探的误差估计。

同一必要系数在任一固定光滑样品也成立。取 $\beta=1-\min b$，$c_*=(2\beta)^{-1}$，以任一井点取代圆心。由 MO3 零点有固定物理边距，(SI4)–(SI8) 的 Green 下界和测试直接成立，固定 $A$ 充分大时低支无点、高支有点且每一点均给 (SI1)。两点若相距趋零则 (SI7) 的 Green 交叉项趋无穷，故固定 $A$ 下物理间距有正下界。若井唯一则高支恰有一点，井非退化时距井 $O_A(h^{-1/2})$。

## MN　涡旋总数的取整

### MN1　按原文的连续目标计数

采用 MO 的光滑有界样品。令 $L=\log K$，$\epsilon=\sqrt2/K$。严格按 [SS] (1.35)–(1.38) 记
$$
 \ell' = |\log(\epsilon\sqrt h)|=\ell-\tfrac12\log 2,\qquad
 H_0\ge h-\ell'/2,\qquad
                 N_0=(2\pi)^{-1}\int_O\mathcal L H_0 ,
$$
其中 $H_0$ 是 MO1 的障碍解改用这里的高度，边值仍为 $h$。$N_0$ 是实数。记 $N$ 为**实际所有零点**数，按 MO 也等于总度，所有边界分量均按区域诱导定向求和。设物理坐标中 $\Delta b=b$，边界取一，$\beta=1-\min b$，$\lambda_\Omega=1/(2\beta)$。在首临界的断言中，假定 $b$ 有唯一非退化极小点 $x_*$，这就是 [SS] (1.31) 涉及的井条件。固定 $\eta>0$ 使 $1/2+\eta<\lambda_\Omega$。

**取整。** 在 $(1/2+\eta)L\le h\le C_0 L$ 中存在常数 $\kappa_*>0$，只要 $N_0\le\kappa_*\sqrt h$，就有
$$
               |N-N_0|<1,\qquad
          N\in\{\lfloor N_0\rfloor,\lceil N_0\rceil\}.               \tag{MN1}
$$
特别地，存在 $c_*>0$，在下列整个区间内成立
$$
       (1/2+\eta)L\le h\le\lambda_\Omega L+c_*\sqrt L\log L .
                                                                    \tag{MN2}
$$

若 $\log(2+N_0)=o(\log h)$ 且 $h$ 在上述对数级范围，还有 $|N-N_0|\le1/2+o(1)$。

**一般场的计数。** 在整个 $(1/2+\eta)L\le h\ll K^2$ 范围，不要求井条件，有
$$
         |N-N_0|\le C(1+\sqrt{h/\ell}\log\ell).                       \tag{MN3}
$$
所以有井条件时，凡 $N_0\to\infty$，一律有 $|N-N_0|=o(\sqrt{N_0})$。这包括 [SS] (1.48) 的场强范围。此处只讨论全局极小者。

[SS] 第 20 页明确预期，小场特别是 $h\le H_{c1}+O(\sqrt{|\log\epsilon|})$ 时，总度在 $N_0$ 的上下整数之间，大场希望误差优于平方根量级。第 91 页 Remark 6.7 再次给出小场预期。该文定理 5 取凸域，(1.50) 的平方根阶负范数界还要求 $h\le\epsilon^{-\beta_1}$ 且指数充分小。该负范数界本身不能直接以常数一作测试。首临界场及有界涡旋数也有更早的定位与分支研究。这里的取整在同一个 $N_0$ 上判定，**没有**声称仅由 $N_0$ 的小数部分即可逐一选择两个整数中的哪一个。

### MN2　保留四分之一的场比较

用 MO4 的 $V_*$，在 MO5 的比较中把 $H$ 换成 $H_0$。特别要保留常数。由 (MI1) 在接触集上
$$
          V_*\ge h-\ell'/2-\tfrac14\log\ell-C.
$$
在每个零点及其卷积核支撑上，由 (MZ5)、MZ5 的零点旁振幅界和 (MI1)，有
$$
          V_*\le h-\ell'/2+\tfrac14\log\ell+C .
$$

其余比较只花 $E\ell=o(1)$。因此
$$
             \|V_*-H_0\|_\infty\le \tfrac14\log\ell+C,\qquad
        H_0(p)\le h-\ell'/2+\tfrac12\log\ell+C\quad(p\in Z).         \tag{MN4}
$$
在 $h\asymp L$ 时证明这两式只用 (MP1)，因为 $L/2=\ell/2+(\log\ell)/4+O(1)$。证明 (MN3) 则用 (MT9) 的粗系数也足够。

### MN3　把两种源放入同一小盘

设 $h\asymp L$，$N_0\le\sqrt h$。此节记 $y_*=\sqrt h\,x_*$，$m=h-\ell'/2$。写
$$
                  H_0(y)=h b(y/\sqrt h)+P_0(y).
$$
则 $\mathcal L P_0=\mathcal L H_0$ 为非负密度，至多一，支于接触集，总质量 $2\pi N_0$。此处用障碍解局部 $W^{2,p}$ 正则性，接触集上几乎处处二阶导为零，故密度在那里几乎处处恰为 $m/h$。有
$$
            \|\nabla P_0\|_\infty\le C\sqrt{N_0}.                     \tag{MN5}
$$
只需用 Dirichlet Green 梯度界 $C/|y-z|$，先在半径 $\sqrt{N_0}$ 内用密度界，再在其外用总质量。无源时显然。此 Green 界也可仅在固定物理内域使用，因为两种源均离物理边界固定距离，靠边部分由内外边界估计。

具体在物理坐标写成整平面基本解减去正则部，源点离边界固定正距离使正则部的一阶导一致有界。基本解在零处为 $-(2\pi)^{-1}\log r+O(1)$，径向导数为 $O(1/r)$，也可由热核积分直接估计。缩回即得。对 $H_0$ 的源此论证适用，因为 $h\asymp L$ 时 MO5 的障碍屏障给出固定物理边距。

取 $R_y=|y-y_*|$。沿从 $y_*$ 出发的线段使用 (MN5)，若线段不在域内，可将零边值的 $P_0$ 延零，仍有同一 Lipschitz 界。井条件和 $H_0(y_*)\ge m$ 因此给
$$
              H_0(y)\ge m+c R_y^2-C\sqrt{N_0}R_y .
$$
所以 $\mathcal L H_0$ 和 $Z*\omega$ 的支撑均包含在以 $y_*$ 为心、半径
$$
                         R=C_1\sqrt{1+N_0+\log h}
$$
的盘内，后一种使用 (MN4)。由分离，$N\le C(1+N_0+\log h)$。

### MN4　容量与整数间隔

设 $v$ 是上述内盘的相对容量势，即在 $H^1_0(O)$ 中约束内盘上至少为一，极小化 $\int_O|\nabla v|^2+v^2/h$。则 $0\le v\le1$，内盘上为一，$\mathcal L v$ 是支于闭内盘的非负测度，总质量等于容量。这由外域 Dirichlet 解、圆上的连续性及对 $v$ 自身测试得到，也可用光滑逼近。

取固定小 $\rho>0$，使同心半径 $\rho\sqrt h$ 盘在样品内。以固定内盘上一、外盘外零、中间按对数插值的试探比较。写 $D=\log(\rho\sqrt h/R)$，则
$$
   \int_O\mathcal L v\le\frac{2\pi}{D}+\frac{C}{D^2}\le\frac{2\pi}{D-C_2}.
$$
梯度项给第一项，质量项由 $\int_0^1 s\log^2 s\,ds<\infty$ 及 $R^2/h=\rho^2 e^{-2D}$ 控制。

把 (MO2) 与 $\mathcal L H_0$ 相减，对 $v$ 测试，再以 $V_*-H_0$ 的零边值交换算子。由 (MN4) 和容量界得
$$
       |N/c_h-N_0|
         \le\frac{(\log h)/4+C_3}{\tfrac12\log[h/(1+N_0+\log h)]-C_4}
                  +C E h .                                           \tag{MN6}
$$
分母趋无穷。换掉 $c_h$ 只损失 $O(N/h)=O(h^{-1/2})$，$E h$ 比任意负幂还小。取 $\kappa_*\le1$ 充分小，$N_0\le\kappa_*\sqrt h$ 时分母至少为 $(\log h)/4+C_3+1$。所余严格间隙为至少 $c/\log h$，足以吸收两个误差。这证明 (MN1)，且在 $\log(2+N_0)=o(\log h)$ 时直接得所述半整数误差界。

为核验 (MN2)，若接触集非空，令
$$
                    d=h\beta-\ell'/2\ge0 .
$$
由 $H_0\ge h b$ 和井条件，接触集先已在以 $y_*$ 为心的半径 $C\sqrt d$ 内。在 (MN2) 中，$d\le \beta c_*\sqrt L\log L+C\log L$。对接触集内一点 $y$，有 $P_0(y)\le d$，而把 Green 核作用在 $\mathcal L H_0$ 上，得
$$
           d\ge P_0(y)\ge N_0\{\log(\sqrt h/(1+\sqrt d))-C\}.
$$
此式用物理内域的同一基本解加有界正则部。括号至少 $(\log h)/5$，所以减小 $c_*$ 即有 $N_0\le\kappa_*\sqrt h$。接触集为空时 $N_0=0$。反向若 $d\gg\log h$ 且 $h\asymp L$，则 $N_0\to\infty$，因为 $P_0(y_*)\ge d$ 且有界密度的有界质量至多给 $O(1+\log h)$。这也核实了首临界上方 [SS] (1.48) 中的发散。

### MN5　总量误差只在无点边带支付

现在 $h$ 可远大于 $L$，不假定井条件。需要避免用 $E|O|$ 控制 (MO2) 的误差。取 $d_1=c_1\sqrt\ell$，$c_1$ 充分小，由 MO3、MO5 可令深度小于 $4d_1$ 的法向带光滑且避开两种源。

取深度在 $d_1$ 以下为零，超过 $2d_1$ 时为一的光滑截断 $\chi$，一、二阶导分别为 $O(d_1^{-1}),O(d_1^{-2})$。边带面积为 $O(d_1\sqrt h)$。将 (MZ2) 与障碍方程相减，直接对 $\chi*\omega$ 测试。两源支撑上测试均恰为一，故
$$
  2\pi (N-N_0)
    =\int_O \big((B-H_0)*\omega\big)\mathcal L\chi
              +O(\sqrt h\,(1+\ell)^2/Q).                            \tag{MN7}
$$
误差由 (MZ3) 在导数支撑的单位块逐一使用。因 $\Delta H_0$ 一致有界，圆均值公式给 $H_0*\omega-H_0=O(1)$，$c_h-1=O(1/h)$，故在 $\mathcal L\chi$ 的支撑上被积的第一个因子为 $O(1+\log\ell)$。第二个因子的 $L^1$ 至多 $C(1+\sqrt h/d_1)$。得 (MN3)。

最后若 $h/\ell\to\infty$，$N_0\ge c h$。取非负光滑非零内域测试随样品一同放大，把 $\mathcal L$ 移到测试上，用 $H_0=h+O(\ell)$ 得主项为测试的积分，误差 $O(\ell)$。故 (MN3) 为 $o(\sqrt{N_0})$。若 $h/\ell$ 有界，$N_0\le\kappa_*\sqrt h$ 时用有井条件的 (MN1)，其余由 $O(\log\ell)=o(h^{1/4})$ 即得。按子列合并完成证明。

### MN6　低于前述入口的场

(MN1) 的取整还可一直延伸到 $0< h\le(1/2+\eta)L$，此时 $N=N_0=0$。这里要排除真实零点，包括总度为零的组合。

令 $g=(1/2+\min(\eta,1/8))L$。先设 $h\le g$。以 $\sqrt g$ 代替 $\sqrt h$ 放大，只改**长度单位**，实际边值还是 $h$，背景为 $B/g$，取 $Q_g=K/\sqrt g$，$\ell_g=\log Q_g$。由 MB3、MP1，有 $0< B/g\le C$、$|B-h|\le L/2+C=O(\ell_g)$。MO2 排除有界深度最近点的证明并未用背景正下界，故全部零点的深度趋无穷。按 MZ3 都分离，MZ2 的模界在整个闭样品成立。

此时不预设定向。MO4 拼接只需七个单位的无核带，所以可用 $g,Q_g,\ell_g$ 重做，得到边值 $h$ 的 $V_*$，满足
$$
 \left|(-\Delta+1/g)V_*-\frac{2\pi}{c_g}
                 \sum_{p\in Z} d_p\omega(\cdot-p)\right|\le E_g,
 \qquad g E_g=o(1).
$$
正度点支撑上 $V_*\le h+L/2-\ell_g+C< h$，负度点支撑上 $V_*\ge\ell_g-C$。由 (MZ5) 在中心成立，零点旁的 Harnack 振幅界对两种符号都成立，只需把 (MQ2) 用在 $d_p B$，标准化因子 $c_g$ 仅花常数。

在正源支撑的补域内与常数 $h+gE_g$ 比较，得 $V_*\le h+gE_g$，排除负度点。剩下只有正源，故 $V_*(y)\ge h b(y/\sqrt g)-gE_g$。若有点，则 $h\beta\ge\ell_g-L/2-C$，与 $g\beta< L/2$ 且两边相差固定比例矛盾。在 $g\le h\le (1/2+\eta)L$ 时，用 MO 的实际尺度正向性与同一下界比较即可，仍有固定比例的矛盾。又 $h b$ 本身高于连续障碍，得 $N_0=0$。

首个出现零点的场至多 $\lambda_\Omega L+O(1)$，可由 MI 的饱和例的无点判据对一般域应用得到。直接证明如下。在 $h=\lambda_\Omega L+A$ 上若无点，由 (MO2) 与最大原理，$V_*=hb+o(1)$（按放大坐标复合）。在 $x_*$ 对应点，由 (MP1) 得 $V_*\ge h-L/2-C$，故 $\beta A\le C$。取固定充分大 $A$ 即矛盾。于是若把第一临界场按存在有涡旋全局极小者的场强集合之下确界定义，(MN2) 加本节确实覆盖 [SS] 所列的小场预期范围。

## MH　远高于首临界场时的常数余项

### MH1　范围与结论

采用 MP 的齐次自由边界模型，取固定光滑有界连通平面样品和任一全局极小者。令 $K\to\infty$，设
$$
 L=\log K,\qquad L/h\to0,\qquad h/K^2\to0,\qquad
 Q=K/\sqrt h,\qquad\ell=\log Q,\qquad a=1-\ell/(2h).
$$
本节全部使用磁长度坐标 $y=\sqrt h\,x$，$O=\sqrt h\,\Omega$，$B$ 仍为物理磁场，$\operatorname{curl}A=B/h$，$Z$ 为全体零点。$H,\Sigma,V_*$ 取 MO 的障碍解、接触集和保边值平滑场，$V=B*\omega$。在上述范围有
$$
 \begin{split}
  \|B-h\|_\infty&\le\ell/2+C,\\
  \sup_{p\in Z}|B(p)-h-\ell/2|&\le C,\qquad
  \|V_*-H\|_\infty\le C,\\
  \operatorname{dist}_{\rm Haus}(Z,\Sigma)&\le C .
 \end{split}                                                     \tag{MH1}
$$
所有距离用磁长度。由最后一项，两个集合在充分大参数下都非空。样品内正峰和负谷分别为 $h\pm\ell/2+O(1)$。

证明使用 MO2–5 的全域分离、正向、距边界下界及 (MO2) 的平滑误差，另用 (MT9) 的粗余项。不需要先给零点到接触集的距离界。首临界附近 $h\asymp L$ 没有本节使用的平坦障碍极限，不能由此删去整个场强区间的对数余项。

### MH2　以待证余量控制离核能量

设
$$
                M=\max(1,\|B-h\|_\infty-\ell/2).
$$
若第一式失败，取一列 $M\to\infty$。由 (MT9) 有 $M\le C\log\ell$。先记录对这列一致的估计。记 $d_\partial$ 为样品边距。在 $d_\partial\ge2$，
$$
       V(y)\le B(y)+C,\qquad
       |V(y)-B(y)|\le C_b\quad\text{若 }\operatorname{dist}(y,Z)\ge b>0 .
                                                                    \tag{MH2}
$$
确实对以任意 $y$ 为心的半径 $s$ 圆周均值，由 (MZ2) 得
$$
 \overline B_y'(s)=(2\pi s)^{-1}\int_{D_s(y)}B/h
       -s^{-1}\#(Z\cap D_s(y))
       +(2\pi s)^{-1}\int_{\partial D_s(y)}Tv\cdot\tau ,
$$
其中 $T=1-f^2,\ f=|P|,\ v=j/f^2$。$s\le1/Q$ 时直接用 MP2，$1/Q$ 至核支集半径用 (MZ3) 在任意中心二进求和，给 $\int |Tv|/|x-y|\le C$。点计数项非正，若点距至少 $b$ 则绝对值的径向积分也有界。对 $\omega$ 平均得到 (MH2)。

在实际零点有 $V(p)=B(p)-\ell+O(1)$，且 $V$ 在核支撑邻域的振幅有共同界，由 MZ5 的零点旁论证或 MO5。由 $B\ge ah-M$，$V_*\ge ah-CM$ 于 $\Sigma$。在各点核支撑上则 $V_*\le ah+CM$。这里 $V_*=V/c_h$，$c_h=1+O(1/h)$。重用 MO5 的上下比较函数
$$
                   H\pm\{C M+ E(h-H)\},
$$
其中 $E$ 为 (MO2) 的误差，$E\ell=o(1)$，得
$$
        \|V_*-H\|_\infty\le C M,\qquad
        |V-H|\le C M\quad(d_\partial\ge2).                         \tag{MH3}
$$
具体令 $\mathcal L=-\Delta+1/h$。上函数的 $\mathcal L$ 至少为 $E$，在点核外压住 $V_*$，在核上顺序已知。下函数的 $\mathcal L$ 在非接触区至多为 $-E$，接触集上顺序已知。两者在物理边界满足相应不等式。

取 $z$ 使 $|B(z)-h|=\ell/2+M$。若取上峰，$z$ 必为零点，因为无点处 $\operatorname{div}(f^{-2}\nabla B)=B/h>0$，边界值为 $h$。此时由 MO 和 (MH3) 得
$$
            d_\partial(z)\ge c_0\sqrt\ell,\qquad
            0\le H(z)-ah\le C M.                                  \tag{MH4}
$$
若取下谷，距边界不超过二则 MT2 的镜像比较直接给 $|B-h|\le\ell/2+C$，违背 $M\to\infty$。故可用 (MH2) 第一式及 (MH3)，得 $H(z)-ah\le C M$。MO5 的法向二次下障碍即给相同深度下界，或用下一节的两条障碍。

对任一满足 $H-ah\le CM$ 且深度超过二的区域，(MH2)–(MH3) 给
$$
 |B-ah|\le C_b M \quad\text{于 }\operatorname{dist}(\cdot,Z)\ge b .
                                                                    \tag{MH5}
$$
在该区域内保留固定内余量，对任一单位方块 $U$ 有
$$
     \int_{U\cap\{\operatorname{dist}(\cdot,Z)\ge b\}}e_Q
                 \le C_b M^2,\qquad
 e_Q=\tfrac12|D_A P|^2+\tfrac{Q^2}8(1-f^2)^2 .                      \tag{MH6}
$$
确取半径为 $b$ 的充分小固定倍数的盘覆盖所计部分，使加宽盘仍离点至少 $b/2$。$f\ge1/2$，用截断平方乘 $B-ah$ 测试磁场方程，给每个盘 $\int|\nabla B|^2\le C_b M^2$，也控制 $\int|v|^2$。再用截断平方乘 $1-f$ 测试 MX2 的模方程，给 $\int(|\nabla f|^2+Q^2 T^2)\le C_b M^2$。覆盖个数只依赖 $b$。这里没有把含整核的能量当作有界量。

### MH3　沿固定内锥障碍不升高

在 $Y=y/\sqrt\ell$ 的坐标令 $\varepsilon=\ell/h\to0$，$t=d_\partial(y)/\sqrt\ell$，$U(Y)=(H(y)-ah)/\ell$。则 $U\ge0$，边值 $1/2$，
$$
 (\Delta_Y-\varepsilon)U\le a,\qquad
 (\Delta_Y-\varepsilon)U=a\quad\text{在 }\{U>0\}.
$$
罚问题 $\mathcal L H_n=n(ah-H_n)_+$ 有常数下解 $ah-a/(n+1/h)$，故右端介于零和 $a$。取极限后 $0\le\mathcal L H\le a$，得 $\Delta_Y U$ 有一致界，故 $U$ 局部 $C^{1,\alpha}$，接触点梯度为零。

在 $t\le3$ 中 $|\Delta_Y t|\le C\sqrt\varepsilon$，有
$$
 \tfrac12(1-t/\tau_-)_{+}^2\le U\le
 \tfrac12(1-t/\tau_+)_{+}^2,\qquad \tau_\pm=1\pm C_1\sqrt\varepsilon .
                                                                    \tag{MH7}
$$
右侧两个剖面在各自支撑外都取零。确实在正集上 $\Delta_Y$ 主项为 $1/\tau_\pm^2$，曲率项至多 $C\sqrt\varepsilon$，零阶项 $O(\varepsilon)$。取 $C_1$ 足够大得所需方向，拼到零时一阶导连续。比较下剖面只在它高于 $U$ 的区域，比较上剖面只在 $U$ 高于它的区域即可。特别 $t\ge2$ 已经处处接触。在 $c_0/2\le t\le3$ 的固定内带，由 (MH7) 与有界 Laplace 源的内估计，
$$
    U-\tfrac12(1-t)_+^2=o(1),\qquad
    \nabla_Y U+(1-t)_+\nabla_Y t=o(1)                              \tag{MH8}
$$
一致成立。梯度式也可用前式的均匀小量与两函数的一致内 $C^{1,\alpha}$ 界插值。可减小 $c_0$ 使其小于 $1/4$。

取任一 $c_0\le t(Y_0)\le2$ 的点和常向量 $e$，$|e|=1$，$e\cdot\nabla_Yt(Y_0)\le-3/4$。在 $Y_0$ 的固定半径 $\rho< c_0/4$ 盘内，法向变化为 $O(\sqrt\varepsilon)$。由 (MH8)
$$
             w=2\partial_e U-U\ge-o(1).
$$
在 $\{U>0\}$ 内 $(\Delta_Y-\varepsilon)w=-a$，接触点上 $w=0$。若 $w(Y_0)<0$，则 $w+c|Y-Y_0|^2$ 在此盘与正集之交的边界上非负，在中心为负，且其 $(\Delta_Y-\varepsilon)$ 严格为负，这与最小原理矛盾。这里 $c>0$ 为固定且 $4c< a$，圆周正量 $c\rho^2$ 吸收 $o(1)$。故在中心 $\partial_e U\ge0$。这一步将近似平坦变成精确的方向单调性，不需自由边界的图表示。

回到磁长度坐标。存在仅依赖样品及 $c_0$ 的常数 $\kappa>0$ 和依赖 $z$ 的单位向量 $n$，令 $R=\kappa\sqrt h$。则
$$
  H(z+s e)\le H(z),\qquad d_\partial(z+s e)\ge c_0\sqrt\ell
  \quad (0\le s\le 2R,\ |e|=1,\ e\cdot n\ge 9/10).                \tag{MH9}
$$
若 $z$ 在光滑法向管的内半宽范围，取 $n$ 为内法向。把 $\kappa$ 选得比物理管宽充分小，沿线段法向变化小于 $1/10$，深度递增。在 $t\le2$ 的部分应用刚证方向性质于 $-e$，其余部分恒为接触。若 $z$ 超出内半宽，取任意 $n$，整个小锥仍距边界固定物理距离，均在接触区。由 (MH4)，整锥 $H-ah\le CM$。

### MH4　支在内锥的流及逐核平移

设 $D=M^2$，则 $D\to\infty$ 且 $D/R\to0$。取两非负光滑概率密度 $p,\xi$，支于
$$
                   D_{D/16}(z+D n),\qquad D_{R/16}(z+R n)
$$
内，由固定剖面缩放。两个支集的凸包连同任意固定加宽最终都在 (MH9) 的锥内，且离 $z$ 至少 $D/2$。给定 $m=\pm1$，令 $\lambda=2\pi m/a$。如 MT3，写
$$
 W_0(x)=-\lambda\int_0^1\iint (b-c)p(c)\xi(b)
                  \delta_{(1-s)c+s b}(x)\,dc\,db\,ds .
$$
它支于该凸包，$\operatorname{div} W_0=\lambda(\xi-p)$。以 $k(x)=D+|x-z|$ 记权，则
$$
           |\nabla^j W_0|\le C_j k^{-1-j}\quad(0\le j\le2).
$$
对 $s\le D/R$ 消去 $c$，积分密度导数界是 $C_j R D^{-2-j}$，只在 $|x-z|\le CD$ 有贡献。对 $s>D/R$ 消去 $b$，相应界为 $C_j R(sR)^{-2-j}$，且 $|x-z|\le CsR$，积分给所述界。

固定 $\delta>0$ 充分小，使各零点半径 $10\delta$ 盘互不交。在每个点 $q$ 的 $4\delta$ 盘中取截断 $\chi_q$，在 $3\delta$ 盘为一，支于 $4\delta$ 盘。对标量 $g$ 置
$$
 \mathcal R_q g(x)=(x-q)\int_0^1 s g(q+s(x-q))\,ds,\qquad
        \operatorname{div}\mathcal R_q g=g.
$$
因此可取 $\psi_q(q)=0$ 使
$$
 W_0-W_0(q)-\mathcal R_q(\operatorname{div}W_0)
                                  =\nabla^\perp\psi_q
$$
于该盘。定义
$$
 \begin{split}
   W&=W_0-\sum_q\{\chi_q\mathcal R_q(\operatorname{div}W_0)
                            +\nabla^\perp(\chi_q\psi_q)\},\\
   g_*&=g-\sum_q\operatorname{div}(\chi_q\mathcal R_q g),
                                     \qquad g=p,\xi .
 \end{split}
$$
则
$$
 \begin{split}
 u:=\operatorname{div} W&=\lambda(\xi_*-p_*),\\
 |W|&\le C k^{-1},\qquad |DW|+|D^2 W|\le C k^{-2},\\
 \int p_*=\int\xi_*&=1,\qquad
 \|p_*\|_\infty\le C D^{-2},\qquad \|\xi_*\|_\infty\le C R^{-2}.
 \end{split}                                                      \tag{MH10}
$$
各支集最多加宽 $8\delta$，$p_*,\xi_*$ 可以带符号，总变差仍为 $O(1)$。在 $3\delta$ 盘上它们为零，$W$ 恰为 $W_0(q)$。导数界来自 $W_0-W_0(q)=O_\delta(k^{-2})$，两密度在各盘中的固定阶导数为 $O_j(k^{-2})$，以及流函数的归一化。这里二阶导只保留 $k^{-2}$，后面相应按三次幂余差估计。

取 $G$ 为从恒等开始的速度场
$$
                   -W/\rho_s,\qquad \rho_s=1-(1-s)u
$$
在时间一的流映射，并记 $F=G^{-1}$。由 $\partial_s\rho_s-\operatorname{div}W=0$，
$$
 J_G=\det DG=1-u,\qquad
 DG(y)=I-DW(y)+O(k(y)^{-3}),\qquad
 DF(Gy)=I+DW(y)+O(k(y)^{-3}).                                   \tag{MH11}
$$
确实 $\rho_s\ge1/2$，沿轨道 $k$ 可比，位移 $O(k^{-1})$。速度导数偏离 $-DW$ 至多 $C k^{-3}$，沿轨道换点亦然，由 (MH10) 的二阶导数界。积分导数方程得展开。在每个 $2\delta$ 盘中，整条轨道保持在 $3\delta$ 盘内，故 $G$ 恰为平移，(MH11) 无误差。映射在输运锥外和 $D_{D/2}(z)$ 内恒等。


### MH5　逆映射的应力消去

记 $J_F=\det DF$，$P_F=P\circ F$，$A_F=F^*A$，$\widetilde B=B\circ F$。定义一形式
$$
          \alpha(x)=m\int p_*(y)d\arg(x-G(y))\,dy .
$$
这是光滑紧支密度的推送与局部可积的角形式的卷积，因此光滑，其旋度 $C_m$ 满足
$$
       C_m(Gy)=\frac{2\pi m p_*(y)}{J_G(y)},\qquad
                         \int_O C_m=2\pi m .
$$
一形式自身不要求紧支。物理磁场的精确变换为
$$
 B'=J_F\widetilde B+h C_m=\widetilde B+R_m,\qquad
 R_m(Gy)=\frac{\lambda\,\xi_*(y)B(y)+
                    \lambda\,p_*(y)(ah-B(y))}{J_G(y)}.             \tag{MH12}
$$
这里必须把 $p_*$ 随 $G$ 推送，并且 $\lambda a=2\pi m$。在 $p_*$ 支集上离点至少 $3\delta$，可用 (MH5)。在 $\xi_*$ 支集只用 $|B|\le2h$。于是
$$
      h^{-1}\int |R_m|^2
       \le C\left(h/R^2+M^2/(hD^2)\right)\le C.                    \tag{MH13}
$$

记 $\mathcal T_{ij}=\Re(\overline{D_iP}D_jP)$，
$\mathcal M=(B^2-h^2)/(2h)$。以磁长度坐标写 MT4 的紧支应力恒等式，
$$
      \int \mathcal T:DW+(\mathcal M-e_Q)\operatorname{div} W=0 .
                                                                    \tag{MH14}
$$
因能量为 $\int e_Q+(B-h)^2/(2h)$，拉回标量和联络作内变分直接给此式。先合并 $(P_F,A_F)$ 的物质能改变量和 $A_F+\alpha$ 的磁能改变量。物质能的精确差为
$$
 \int(J_G-1)e_Q+\tfrac12\int J_G\mathcal T:
       \big(DF(G)DF(G)^T-I\big).
$$
由 (MH11) 后项为 $\int\mathcal T:DW+O(1)$。的确只需在 $W$ 的支集去掉各 $2\delta$ 盘后估计余差，按 (MH6) 分单位块累加，
$$
 \int_{\operatorname{supp} W\setminus\bigcup_q D_{2\delta}(q)}
                      k^{-3}e_Q
     \le C M^2\sum_{j\ge0}(2^jD)^{-3}(2^jD)^2
     \le C M^2/D=C .                                               \tag{MH15}
$$
使用 (MH6) 时仅取相交单位块，凸包连同固定加宽都在锥内。被删盘上导数为恒等，$DW=0$，无任何核能损失。

由 (MH12) 展开磁能，差恰为
$$
 \int(1-J_G)\mathcal M
      +\int(\widetilde B-h)C_m+\tfrac1{2h}\int R_m^2 .
$$
第一项由体积元差与 $(\widetilde B-h)(J_F-1)\widetilde B/h$ 合并而得。因规定的是**逆映射 $G$ 的 Jacobian**，$1-J_G=u=\operatorname{div} W$ 精确成立。用 (MH14)，两类能量改变量合计为
$$
                  \int(\widetilde B-h)C_m+O(1).                   \tag{MH16}
$$
此处没有估计 $\mathcal M$ 的振幅，也没有在核心对 $O(k^{-3})$ 的矩阵差乘以发散的角能。

### MH6　推送后的角场和自洽不等式

取
$$
    g(x)=\min(1,Q|x-z|),\qquad
    v_m=m\,d\arg(x-z)-\alpha(x)
$$
及最终试场 $(P_F\,g\,e^{im\arg(x-z)}, A_F+\alpha)$。自由边界允许这组变动。$C_m/(2\pi m)$ 质量为一，支在距 $z$ 介于 $D/2$ 与 $2D$ 的环中，绝对积分有界，密度至多 $CD^{-2}$。积分 $1/|x-y|$ 给 $|\alpha|\le C/D$，并且远处由总质量相消有 $|v_m(x)|\le C D/|x-z|^2$ 于 $|x-z|\ge4D$。于是
$$
 \int_{|x-z|>D/2}|v_m|^2\le C,\qquad
             \tfrac12\int_O g^2|v_m|^2\le\pi\log(QD)+C .            \tag{MH17}
$$
第二式在内盘只需积分主角项和 $O(1/(D|x-z|)+D^{-2})$。由 $F$ 在此恒等，核内模梯度与势能改动按 MP2 至多 $C$，原拉回动能乘 $g^2\le1$。因此 (MH16) 以外还需处理的交叉项只有 $\int g^2 j_F\cdot v_m$，其中 $j_F=(DF)^T(j\circ F)$。

一形式与散度保持的推送相差
$$
       L_F=j_F-J_F (DF(x))^{-1}(j\circ F),\qquad
                 J_F (DF(x))^{-1}(j\circ F)=-\nabla^\perp\widetilde B .
$$
在 $x=G(y)$ 处，若 $y$ 在任一 $2\delta$ 盘或 $\operatorname{supp}W$ 外，则 $L_F(x)=0$。其余处 $|L_F(Gy)|\le C k(y)^{-2}|j(y)|$。由 (MH15) 的同一求和，
$$
               \int |L_F|^2\le C M^2/D^2 .
$$
由于差场支集避开 $D_{D/2}(z)$，用 (MH17) 第一式作 Cauchy，只需付 $O(1)$。特别不把这一误差与含 $\log Q$ 的内核角能相乘。

把角交叉与 (MH16) 相加，利用 $\widetilde B-h$ 零边值分部，得到
$$
  \int(\widetilde B-h)
                \{C_m+\operatorname{curl}(g^2v_m)\}+O(1)
                       =2\pi m (B(z)-h)+O(1).                      \tag{MH18}
$$
确实花括号内量支于 $1/Q$ 盘，主项 $2mQ^2{\bf1}_{D_{1/Q}(z)}$，其余来自 $-\nabla^\perp(g^2)\cdot\alpha$，绝对积分 $O(1/(QD))$。余项积分恰为零，因为 $\alpha$ 在整盘内闭。$F$ 恒等，$|\nabla B|\le CQ$，故把 $B$ 冻结到 $z$ 只付常数。即使 $z$ 是原来的零点，插入乘子在中心仍属允许的能量类。

取两符号中使 $m(B(z)-h)<0$ 的一个。极小性与 (MH17)–(MH18) 给
$$
 0\le \pi\log(QD)-2\pi|B(z)-h|+C,\qquad
                  M\le\tfrac12\log D+C=\log M+C .
$$
这与选列 $M\to\infty$ 矛盾，证得 (MH1) 的第一式。重新用 (MH3) 得 $\|V_*-H\|_\infty\le C$。各零点上 $V(p)\ge ah-C$，结合 (MZ5) 与第一式即得零点双边界。

### MH7　零点与接触集的双向距离

由 $V(p)=B(p)-\ell+O(1)$，每个零点有 $H(p)-ah\le C$，且 MO 给 $d_\partial(p)\ge c_0\sqrt\ell$。接触集本身满足同一深度下界，缩小 $c_0$ 即可。故以任一 $x\in Z\cup\Sigma$ 为顶点，(MH9) 给出固定开角、长度趋于无穷的锥，锥中
$$
                       0\le H-ah\le C,\qquad |V-ah|\le C .
$$
对一个先固定的大数 $s$，可在锥中放入半径 $s$ 的闭盘，盘心离顶点不超过 $C' s$。若整盘没有接触点，$\Delta H=H/h\ge a$，圆周均值相对中心至少增加 $a s^2/4$，矛盾。若整盘没有零点，则去掉一个固定宽的边带后由 (MZ6) 和 $B/h\ge c>0$ 得 $\Delta V\ge c/2$，同样矛盾。取 $s$ 固定充分大便有两向距离界。由 (MH7) 接触集含远离边界的内域，故非空，因而也有零点。任取其一，$B(p)$ 给正峰下界，$V(p)$ 给负谷上界，完成 MH1。

以上论证也给存在某个样品常数 $C_\Omega$，在 $K\ge C_\Omega,\ h\ge C_\Omega L,\ Q\ge C_\Omega$ 时第一式有统一常数。否则对每个整数 $n$ 挑 $K\ge n,\ h\ge nL,\ Q\ge n$ 且余项大于 $n$ 的反例就回到所排除的序列。这一存在性结论未给出接近首临界场时的最佳比例阈值。

### MH8　全样品逐点剖面

记 $d_Z(y)=\operatorname{dist}(y,Z)$，$\log_+r=\max(0,\log r)$。在全部闭样品上有
$$
        B(y)=H(y)+\log_+\frac{1}{\max(Q^{-1},d_Z(y))}+O(1).      \tag{MH19}
$$
在 $d_\partial(y)\ge2$，于 (MH2) 的证明中保留点计数项。取 $\omega$ 支集半径 $b_0<1$，小于分离下界的四分之一，$\omega$ 径向密度沿半径记为 $\omega(s)$。得到
$$
 B(y)-V(y)=\sum_{q\in Z}\int_0^{b_0}2\pi s\omega(s)
       \log_+\frac{s}{\max(Q^{-1},|y-q|)}\,ds+O(1).
$$
这里半径小于 $1/Q$ 的部分直接用 MP2，计数积分从 $1/Q$ 开始。至多一个点贡献。对任一 $r>0$，$\log_+(s/r)$ 与 $\log_+(1/r)$ 之差的绝对值至多 $|\log s|$，其径向加权积分有界。结合 $V=c_h V_*$ 和 (MH1) 即得 (MH19) 的内域部分。

在 $d_\partial(y)\le2$ 无点核，使用 MO4 定义于 $0< d_\partial<4$ 的齐次解和余项，暂记为 $F_0,u_0=B-F_0$。它们与上面的映射无关。MO4 在固定大小的边界片和内片给
$$
 \|u_0\|_2\le C E,\qquad
 \|Tv\|_2\le C(1+\ell)^{3/2}/\sqrt Q,\qquad
 \|Tv\|_4\le C(1+\ell).
$$
第三式由 $f\ge1/2$ 及 $\|\nabla B\|_4$ 得到。故
$\|Tv\|_3\le C(1+\ell)^{7/6}Q^{-1/6}=o(1)$。对 $\mathcal L u_0=-\operatorname{curl}(Tv)$，$u_0$ 在物理边界迹零，内缩固定大小的小片后，局部 $W^{1,3}$ 范数为 $o(1)$。具体先用截断平方乘 $u_0$ 测试得局部 $H^1$ 小量，再对截断的 $u_0$ 用 Dirichlet Laplace 的 $W^{-1,3}$ 到 $W^{1,3}_0$ 估计。截断产生的 $L^2$ 项在二维嵌入 $W^{-1,3}$，曲边展平的常数统一。$d_\partial\le2$ 的片可避开另一条人工边界。由二维嵌入 $\|u_0\|_\infty=o(1)$，而 MO4 的连接给 $V_*=F_0+O(E)$。用 (MH1) 和 $d_Z(y)\ge1$ 即得剩余部分。

同一计算在 MO 的较宽范围也给 $B(y)=V_*(y)+\log_+(1/\max(Q^{-1},d_Z(y)))+O(1)$，空点组时对数项取零。若只从 (MO1) 得到障碍比较，此时把 $V_*$ 换成 $H$ 的代价仍可为 $O(\log\ell)$。

## MW　指定窗口可以触及接触集的边缘

沿用 MH 的假设和磁长度坐标。此时可在以下意义上去掉 MO6 的附加深度。若约定窗口是任意放大的固定有界 Lipschitz 域 $D$（可经刚体运动），只要求
$$
                 \overline D\subset\Sigma,\qquad |D|\to\infty ,
$$
则 MX1 的窗口结论及 (ME1)–(ME2) 均成立，包括对每个事先指定的窗口。计数有更精确的
$$
              \big|2\pi\#(Z\cap D)-a|D|\big|\le C(\sqrt{|D|}+|D|/h),          \tag{MW1}
$$
这里左侧取差的绝对值。单个指定中心到 $\Sigma^c$ 的距离只要趋无穷，MX1 的第一项就成立。最后 (MN3) 的上界在本范围改进到 $C\sqrt{h/\ell}$。对于 $\epsilon$ 与 $K$ 的换算仍用 MN1。

先看距离 $\Sigma$ 有界的任意固定大小的邻域。因 $\Delta H$ 一致有界且 $H-ah$ 非负并在接触点为零，用内 Harnack 得 $H-ah=O(1)$，常数可依赖邻域宽度。这里 MO5 保证物理边界够远。由 (MH1) 及 $c_h=1+O(1/h)$，有 $V=ah+O(1)$，故 $|\nabla V|\le C$，于是 MZ6 给 (MW1)。在到补集的距离趋无穷的根处，MO6 的局部极限论证现在逐字适用，背景趋一，整个固定盘最终都在接触集内。

在贴边的固定宽度带也有 (ME5) 左侧局部对偶范数的一致界。给出理由。每个指定点旁的固定大小盘用磁长度放大后的原坐标，保留 $B-ah$，无须减去其他常数。(MH19) 及上述 Harnack 界给出离点有界性与 (MX1) 的点旁对数剖面。在 $f\ge1/2$ 的二进环上仍可先扣掉常数再用 Caccioppoli，得 (MX1) 的第二式。因此 MX2 的紧性、极限方程、避点强收敛和 ME2 的单核比较不变。极限只需在稍大的固定盘内定义，扣去单个奇性后的梯度界由对数剖面和内估计给出。得所述局部对偶界和每单位块的 $O(\ell)$ 能量上界。并且每块 $\int(B-ah)^2\le C$。

现在按 ME3 的固定方块测试重做。铺块时可先删去宽度为 $|D|^{1/4}$ 的边带，它只占 $o(1)$ 的面积比例。保留的块均有到补集的发散距离，故固定块极限的比较常数完全相同。剩余测试取 $\chi$ 减去保留方块的卷积测试之和，再用光滑单位分解和上述对偶界估计，仍得 (ME2)，硬窗主项亦同。平稳取根时同一边带概率趋零，所以 MX1 的窗口结论成立。最后在 (MN7) 中，由 (MH1) 与两种连续障碍高度只差常数，$\|(B-H_0)*\omega\|_\infty$ 在测试支撑上为 $O(1)$，给出总数误差的改进。

由 (MH1)，(MO3) 与其法向版本的误差也可改成 $O(\ell/\sqrt h+1)$。各零点 $H(p)-ah=O(1)$ 给下界 $d_--O(1)$，每条内法线在 $d_+$ 处已接触，Hausdorff 界即给上界。

## NA　所有稀疏涡旋数的半整数界

### NA1　范围

沿用 MN 的唯一非退化井、$K\to\infty$、$h\ll K^2$ 及 $N_0$ 的原文定义。对任一总数为次线性规模的场序列，即 $N_0/h\to0$（$h>0$），令 $N$ 为任一全局极小者的真实零点数，则
$$
                      |N-N_0|\le \tfrac12+o(1).                      \tag{NA1}
$$
特别是只要 $h\le\lambda_\Omega L+o(L)$，总有上、下取整结论。甚至存在只依赖区域的 $\delta>0$，使全部 $0< h\le(\lambda_\Omega+\delta)L$ 在充分大的 $K$ 下均有 $|N-N_0|\le 3/4$。这里小数部分渐近接近半整数时不强制决定选哪一支。

先说明范围。若 $h/L\to\infty$，MN5 给 $N_0\ge ch$，与假设矛盾。若 $h\le(1/2+\eta)L$，MN6 给零数目。所以下面沿子列只需 $(1/2+\eta)L\le h\le C_0 L$。若 $h\le\lambda_\Omega L+o(L)$，则接触集上的 $b(y/\sqrt h)\le1-\ell'/(2h)$ 右端至多 $\min b+o(1)$，由井条件 $N_0=o(h)$。这也适用于 $h$ 没有趋无穷的序列，其足够低的场用 MN6。最后的固定比例窗口由反例对角化即可。


### NA2　初生涡区的凸性

在上述 $h\asymp L$ 范围，记 $m=h-\ell'/2$，$a_0=m/h$，$H_0$ 为 MN 的连续障碍场。记 $y_*=\sqrt h\,x_*$。MN3 的 (MN5) 及其证明不需 $N_0\le\sqrt h$，仅用 $h\asymp L$、接触集有固定物理边距、源密度不超过一及总质量 $2\pi N_0$。因此
$$
 H_0(y)-m\ge c|y-y_*|^2-C\sqrt{N_0}|y-y_*|.
$$
接触点均满足 $|y-y_*|\le C\sqrt{N_0}$（无压力时可仅有单点），$Z*\omega$ 的支撑仍在半径 $C\sqrt{1+N_0+\log h}$ 的同心盘，由 (MN4)。以下只需考虑
$$
                    N_0\ge (\log h)^{10},\qquad N_0/h\to0 ,
$$
其余由 (MN6) 已得。记 $S=\sqrt{N_0}$。

选固定小 $\rho>0$，在 $D_{3\rho\sqrt h}(y_*)$ 内 $\nabla^2 (h b(y/\sqrt h))\ge c I$。对 $\rho\sqrt h/2\le|y-y_*|\le 2\rho\sqrt h$，有 $|\nabla^2 P_0|\le C_\rho N_0/h=o(1)$，由物理坐标 Green 核离源内估计。故 $H_0$ 在该环上 Hessian 正定。

取 $|v|<\rho\sqrt h/4$。在 $D_{\rho\sqrt h}(y_*)$，差
$$
           H_0(y+v)+H_0(y-v)-2H_0(y)
$$
在圆周和全部接触点上非负，非接触处作用 $\mathcal L$ 亦非负。弱最小原理给该差非负，故在这整个盘上 $H_0$ 凸。于是接触集凸、直径至多 $CS$、面积 $2\pi N_0/a_0\ge cS^2$，所以含半径 $c'S$ 的盘。确取直径两端，按面积另取距直径直线至少 $c''S$ 的点，三角形内切圆即合适。

### NA3　将附加角能分到样品和涡区两个尺度

记 $M=\max(1,\|B-h\|_\infty-\ell/2)$，由 MI 至多 $C\log h$。我们将证
$$
                   M\le\tfrac12\log(\sqrt h/S)+\log M+C .           \tag{NA2}
$$
有界 $M$ 情形直接，以下可假定 $M\to\infty$。在 MH2 中把 $ah,H,\Sigma$ 换为 $m,H_0,\{H_0=m\}$，并计入 $m-(h-\ell/2)=O(1)$。由同一最大原理比较，此次保留系数一，有
$$
              \|V_*-H_0\|_\infty\le M+C .                           \tag{NA3}
$$
确在接触处 $V_*\ge m-M-C$，在点核上 $V_*\le m+M+C$，误差仍为 $E\ell=o(1)$。

取极值点 $z$，$|B(z)-h|=\ell/2+M$。MH2 的两种情形仍给 $H_0(z)-m\le CM$。低谷距边界不超过二时 MT2 的镜像给矛盾，另一情形由实际零点的正度和 (MZ5) 得出。故 $|z-y_*|\le CS$。由凸性，从 $z$ 到 NA2 内切盘的整个凸包上，$H_0-m\le CM$。在内切盘中偏置选一半径 $c_1 S$ 的盘，使其心与 $z$ 距离介于 $4c_1 S$ 与 $C S$。取向其盘心的轴，凸包内遂有以 $z$ 为顶点、固定开角、长 $2R$ 的内锥，$R=c_2 S$，$c_2$ 固定充分小。深度为固定物理距离量级。故 MH2 的离核能量界 (MH6) 在此锥保留内余量后成立。

令 $D=M^2$，则 $D\to\infty$ 且 $D/R\to0$。沿上述轴在距 $z$ 为 $D,R$ 处分别取密度 $p,\xi$，支撑半径分别为其距离的同一固定充分小倍数。以 $\sigma=\pm1$ 表示插入符号，$\lambda=2\pi\sigma/a_0$，按 MH4 作完全相同的核旁平移、密度修正 $p_*,\xi_*$ 和逆映射 $G$，使 $J_G=1-\lambda(\xi_*-p_*)$。仅需令形变支集及固定加宽均在锥内且避开 $D_{D/2}(z)$，上述开角保证这一点。

重要的变化是新增联络使用**零净通量**的形式
$$
       \alpha(x)=\sigma\int(p_*-\xi_*)(y)d\arg(x-G(y))\,dy.
$$
写 $C_\sigma=\operatorname{curl}\alpha$。因 $C_\sigma(Gy)=2\pi\sigma (p_*-\xi_*)(y)/J_G(y)$，(MH12) 的磁场余项现在恰为
$$
           R_\sigma(Gy)=\lambda(\xi_*-p_*)(y)(B(y)-m)/J_G(y).
$$
在两种支撑上 $|B-m|\le CM$，故 $h^{-1}\int R_\sigma^2\le C M^2/(hD^2)$。这避免了 $h/R^2$ 的损失。应力消去及离核估计 (MH14)–(MH16) 不涉及 $\alpha$ 的远场形状，故仍给
$$
        \int(\widetilde B-h)\,C_\sigma +O(1).
$$

令 $g,v_\sigma$ 如 MH6，现 $v_\sigma=\sigma d\arg(x-z)-\alpha$。将其分成 $v_{\rm near}$（仅含点源和 $p_*$）与 $v_{\rm far}$（$\xi_*$ 项）。前者满足 (MH17)，后者在全域为 $O(1/R)$，在 $|x-z|\ge4R$ 处等于 $\sigma d\arg(x-z)+O(R/|x-z|^2)$，由总质量及有界总变差直接得出。于是
$$
       \tfrac12\int_O g^2 |v_\sigma|^2
        \le\pi\log(QD)+\pi\log(\sqrt h/R)+C.                          \tag{NA4}
$$

确实外角场在 $4R$ 内的能量为常数阶，其外积分到样品直径给第二项。交叉在 $D/2$ 内由 $|v_{\rm near}|\le1/|x-z|+C/D$ 至多 $CD/R$，中段用 Cauchy，其余用 $|v_{\rm near}|\le CD/|x-z|^2$。电流变换差只支在 $D/2\le|x-z|\le 3R$ 内，故用 (MH17) 和外角场在此段有界的平方积分，误差仍为 $O(1)$。分部没有边缘项，因为 $B-h$ 为零迹，$C_\sigma+\operatorname{curl}(g^2v_\sigma)$ 在插入盘内积分仍为 $2\pi\sigma$。从而取有利符号，按 (MH18)，
$$
     2\pi(\ell/2+M)
       \le\pi\log(QD)+\pi\log(\sqrt h/R)+C .
$$
由 $D=M^2,\ R=c_2 S$ 得 (NA2)。

### NA4　回代容量

令 $T=\log(\sqrt h/S)\to\infty$。先由 (NA2) 得 $M=O(1+T)$，回代得
$$
                       M\le T/2+\log(1+T)+C .
$$
在 MN4 的容量证明中，包含两类源的盘半径可取 $CS$，由分离 $N=O(N_0)$。用 (NA3)，
$$
 |N-N_0|\le\frac{T/2+\log(1+T)+C}{T-C'}
                     +O(N_0/h+E h)=\tfrac12+o(1)
$$
（最后表示上界），得 (NA1)。

## NT　由真实总场区分相邻的整数支

### NT1　临界场序列

仍要求光滑样品及 MN 的唯一非退化井条件，所有场均指无边界相位或总通量约束的齐次自由样品。保持 $K$ 固定改变 $h$。则存在 $\delta,c>0$，对所有充分大的 $K$，在
$$
                     0< h\le(\lambda_\Omega+\delta)L
$$
中有以下结论。

* 真实零点数只会随外场递增而不减。任取 $h_1< h_2$ 的两个全局极小者，它们的数目满足 $N_1\le N_2$。同一场强有多个极小者时，数目至多相差一。
* 称同一场上有两种数目共存的外场为转变场，包括可能落在右端点的情形。此区间的内点中至少有 $\lfloor cL\rfloor$ 个严格递增的转变场。按升序记为 $h_n$，第一次从零升到一。除转变场外所有全局极小者有相同数目。每个 $h_n$ 恰有 $n-1$ 和 $n$ 两种数目共存，开区间 $(h_n,h_{n+1})$ 上恒为 $n$。这不要求固定数目下构型唯一。
* 任取 $1\le n=n(K)=o(L)$，有
$$
              N_0(h_n)=n-\tfrac12+o(1),\qquad
          h_{n+1}-h_n\sim \lambda_\Omega\log(L/n).                   \tag{NT1}
$$
[SSi] 定理 1 中在有界单连通平面域及单一非退化井假设下给出的固定个数的临界场和相邻开区间内的计数不作本文贡献。这里要处理的是可随 $K$ 无界增长的每一级，并控制每个场上**所有**极小者。

### NT2　共存时磁通之差的符号

先沿 $h/L\to\lambda_\Omega$ 的任一序列工作。此时 $N_0=o(h)$。用 $b_*=b(x_*)$，$\beta=1-b_*$。若两组全局极小者同时取到，按其总度记作 $N_i$，则在物理坐标
$$
     \int_\Omega (B_2-B_1)\,dx
                 =2\pi\beta(N_2-N_1)+o(1) .                         \tag{NT2}
$$
误差一致，关键是即便 $N_0^2/h$ 很大，也不能将每个点的偏差直接相加。

令 $S^2=1+N_0+\log h$。按 NA2 前段，两种点组的核都在 $D_{C S}(y_*)$。由 (NA3)、(NA2) 和 MI，在磁长度坐标中
$$
        \|V_{*,i}-H_0\|_\infty
                      \le C\big(1+\log(\sqrt h/S)\big) .
$$
当 $N_0\le(\log h)^{10}$ 用 MI 即可。令 $\chi$ 为覆盖上盘的光滑截断，支于双倍盘，$k$ 阶导数界 $C_k S^{-k}$。取
$$
                      \phi=\chi(b(y/\sqrt h)-b_*).
$$
井条件给 $\|\phi\|_\infty\le C S^2/h$，$\|\mathcal L\phi\|_1\le C S^2/h$。把两组 (MO2) 相减，对 $\phi$ 测试，得
$$
  \left|\int\phi\,(Z_2-Z_1)*\omega\right|
    \le C (1+\log(\sqrt h/S))S^2/h+C E h=o(1).
$$

径向卷积使 $\phi$ 在每个点处改变 $O(1/h)$，由分离 $N_i\le C S^2=o(h)$。故上式对点源之差本身也成立。

在物理坐标中，$w=1-b$ 解 $(-\Delta+1)w=1$ 且为零边值。对 (SI5) 之前的分布方程以 $w$ 测试，利用 (SI4) 给
$$
    \int_\Omega(B_i-h b)\,dx=
                      2\pi\sum_{p\in Z_i}(1-b(p/\sqrt h))+o(1),
$$
其中点仍以磁长度列出。相减即得 (NT2)。

若 $h/L$ 的极限严格小于 $\lambda_\Omega$，则 $N_0=0$，MN1 或 MN6 给 $N=0$。因此结合 (NA1)、(NT2) 并用反例对角化，可取同一固定 $\delta>0$，使 NT1 区间内 $|N-N_0|\le3/4$，且任何共存的相邻两支，较大数目的总磁通至少多 $\pi\beta$。后一条是**同场强**的比较。

### NT3　严格排序

对固定大 $K$，参数沿紧区间趋于 $h$ 时，极小者模规范有闭样品一致收敛子列，极限仍为对应极小者，且总磁通收敛、数目最终相同。具体地先取散度零、零法向的规范。域有孔时把调和一形式部分模整数周期格放入固定基本平行体，用允许的圆值规范即可。剩余部分可取零 Dirichlet 流函数的旋转梯度。由 MB3、MP2 得 $B$ 的一致 Lipschitz 界（常数此处可依赖 $K$），联络的 $C^{1,\alpha}$ 界及标量的边界 $C^1$ 紧性。用固定场比较取极限得到极小性。MO 或 MN6 给无边界零点，故边界总度稳定，等于数目。这些事实也给每个场上极小者总磁通的最大和最小值。

若 $h_1< h_2$，两次使用各自极小性并相加，$\int B_1\le\int B_2$。若在 $h$ 有两种数目 $k,k+1$，则其极小总磁通只在 $k$ 支取得，最大总磁通只在 $k+1$ 支取得，由 NT2 的严格次序。故任何从左到 $h$ 的极小者序列，只能有 $k$ 支的极限；否则其极限磁通严格大于 $h$ 处最小磁通。右侧同理只能有 $k+1$ 支的极限。用紧性，有一整个左邻域都是 $k$，右邻域都是 $k+1$。只有一个数目时也由紧性在邻域内不变。端点取单侧邻域。因此每个内转变场孤立且严格上跳一，且紧区间无聚点。低场无点给出起始值。

在 $h=(\lambda_\Omega+\delta/2)L$，$m/h-\min b$ 有固定正下界。故 $P_0(y_*)\ge ch$，而若 $N_0/h\to0$，由 (MN5) 及 $P_0$ 的零边值得 $P_0(y_*)\le C\sqrt{h N_0}=o(h)$，矛盾。这给至少 $c L$ 个转变。同理 $n=o(L)$ 时 $h_n/L\to\lambda_\Omega$，因为共存时 $N_0=n+O(1)$，更低的固定比例无点，更高的固定比例有 $N_0\ge c' L$。在共存两支分别用 (NA1)，得 (NT1) 第一式。 

### NT4　由两层接触集的容量读出间距

在物理域中写 $\alpha=1-\ell'/(2h)$，$u_\alpha=H_0/h$（坐标还原），$\Sigma_\alpha=\{u_\alpha=\alpha\}$，$q(\alpha)=2\pi N_0/h$ 是其 $(-\Delta+1)$ 源总量。对 $\alpha_1<\alpha_2$，由比较原理 $u_1\le u_2\le u_1+\alpha_2-\alpha_1$，故接触集嵌套。令
$$
                v=(u_2-u_1)/(\alpha_2-\alpha_1).
$$
则 $0\le v\le1$，边值零，在较小接触集上为一，且 $(-\Delta+1)v$ 为非负测度、支于大接触集。这来自压力密度 $\alpha_i{\bf1}_{\Sigma_i}$。取较小接触集内的闭盘 $D_-$、包含较大接触集的闭盘 $D_+\Subset\Omega$。以各自相对容量势测试，交换算子，得到
$$
  {\rm cap}(D_-)\le
       \frac{q(\alpha_2)-q(\alpha_1)}{\alpha_2-\alpha_1}
                     \le {\rm cap}(D_+).                              \tag{NT3}
$$
左边因内盘上 $v=1$ 且其容量势不超过一，右边因外盘容量势在全部源上一而 $v\le1$。

在 $h_n,h_{n+1}$ 这两个参数下，$(NT1)$ 第一式保证 $N_0\asymp n$，包括固定 $n$。NA2 的**接触集**部分（不涉及 $Z*\omega$）只需 $0< N_0=o(h)$，故两盘半径均可取为 $\asymp\sqrt{n/L}$，中心在固定物理内域。半径 $r$ 的此类盘容量为 $2\pi/(\log(1/r)+O(1))$。上界是 MN4 的对数截断，下界则先删去质量项，再把外域扩大到以盘心为心、固定大半径的圆盘，使用显式谐和函数。于是 (NT3) 两侧均等价于 $4\pi/\log(L/n)$。

最后在两参数之间 $h\alpha'(h)=(\ell'+1/2)/(2h)=\beta+o(1)$。由 $N_0=h q/(2\pi)$，两端 $N_0$ 的增量除以场强增量为
$$
       O(n/L)+\frac{2\beta+o(1)}{\log(L/n)}
                   \sim \frac{2\beta}{\log(L/n)} .
$$
分子也等于 $1+o(1)$，这里分子指 $N_0(h_{n+1})-N_0(h_n)$。由 $1/(2\beta)=\lambda_\Omega$ 得所求场强间距。

## NZ　初生涡区的有界误差与场强间距

### NZ1　结论

沿用 NA、NT 的单一非退化井条件，$h/L\to\lambda_\Omega$，$N\ge1$。记 $S=\sqrt N$，$T=\log(\sqrt h/S)$，有 $N=o(h)$ 及 $T\to\infty$。在磁长度坐标令 $q$ 为 $B$ 的一个最小点，$m'=B(q)$，$\widehat H$ 为边值 $h$、常障碍 $m'$ 的解，$\widehat\Sigma$ 为其接触集。则有
$$
 \begin{aligned}
     \operatorname{osc} B&=\ell+O(1),\qquad
         B(p)=m'+\ell+O(1)\quad(p\in Z),\\
     \|V_*-\widehat H\|_\infty&\le C,\qquad
       {\rm dist}_{\rm Haus}(Z,\widehat\Sigma)\le C,\\
     \|B-h\|_\infty&\le \ell/2+T/2+C,\qquad
     |N-N_0|\le\tfrac12+C/T .
 \end{aligned}                                                       \tag{NZ1}
$$
后一行中的 $N_0$ 始终取 [SS] (1.38) 的原连续目标，非新障碍的质量。对 NT 的每一列 $1\le n=o(L)$，
$$
               h_{n+1}-h_n=\lambda_\Omega\log(L/n)+O(1).             \tag{NZ2}
$$


### NZ2　以最低磁场为障碍

由 (MN4) 和 MO、MH8，$m'=h-\ell/2+O(\log h)$。确下界由 (MP1)，上界在任一零点上用 (MZ5) 和 (MP1) 即得。$q$ 与全体零点均距物理边界固定正距离。对 $q$，这也可先由 MO5 与 MH8 末段的平滑场版本 推出，因 $B\ge H_0-O(\log h)$ 全域成立，$H_0\ge hb$ 且 $m'/h\to\min b$。

先证全体零点和 $q$ 在 $D_{CS}(y_*)$。在固定井邻域内由 (SI5) 的有界背景误差和 (SI4)，
$$
       V(y)=h b(y/\sqrt h)+W_Z(y)+O(1),\qquad
                        |\nabla W_Z|\le C S ,
$$
其中 $W_Z$ 为每个单位点源乘 $2\pi$ 后的物理 Dirichlet Green 势在磁长度坐标卷上 $\omega$。所有点先已在该邻域，由 (MN4)、$H_0\ge hb$ 及 $h/L\to\lambda_\Omega$。梯度界用 (MN5) 的离源界、卷积后源密度有界及总质量 $2\pi N$（直接卷梯度核也一样）。对零点 $p$，由 (MZ7) 有 $V(p)\le V(y_*)+C+\log(2+|p-y_*|)$，对 $q$ 则由 (MH2) 给 $V(q)\le B(q)+C\le V(y_*)+C$。与井的二次下界合并即得定位。

于是
$$
                      m'-h b_*=NT+O(N).
$$

的确 $m'=V(q)+O(1)$，对每个源 Green 主项为 $T+\log(S/|y-p|)$ 再卷核。第二项向下有常数界，正部用单位块点数界分层积分至半径 $S$，总共 $O(S^2)$，在半径一内卷核去奇性。故最终新障碍有正压力。记其总量除以 $2\pi$ 为 $\widehat N$，则 $\widehat N/h\to0$，因为接触集缩到井点。由 NA2 的同一梯度证明，接触集凸且半径至多 $C\sqrt{\widehat N}$。对接触点用 Green 表示，源密度有界且质量 $2\pi\widehat N$，同理有
$$
              m'-h b_*=\tfrac12\widehat N\log(h/\widehat N)
                                     +O(\widehat N).
$$
此处即使 $\widehat N<1$，也直接按面积积分正部，背景变化至多 $C\widehat N$。两式给 $\widehat N/N\to1$。确 $u\log(h/u)$ 在 $u=o(h)$ 段递增，固定倍数缩放的函数值比趋于该倍数。故 $\widehat\Sigma$ 含半径 $cS$ 的盘且位于 $D_{CS}(y_*)$。

### NZ3　两个插入点同时输运

令 $p$ 为全域磁场最大点。由 $B(p)\ge\ell+m'-C>h$ 和最大原理，$p$ 为实际零点。置
$$
                J=\max(1,B(p)-B(q)-\ell).
$$
由 (MQ2) 及定位 $J\le C+\log(2+S)$。由 MO5 比较，
$$
       m'-C\le V_*,\qquad \|V_*-\widehat H\|_\infty\le J+C.
$$

前一式在深部由 $B\ge m'$ 及 $c_h$ 归一化成立，边带由 MO4 的齐次解或 MH8 末段的平滑场版本 给出。比较时在接触集上只需下界，在实际核支撑上则 $V_*\le m'+J+C$。故两极值点均有 $\widehat H-m'\le C(J+1)$。

若 $J\to\infty$，则 $S\to\infty$。记 $D=J^2$，有 $D=o(S)$。由 (MQ2) 两点间距 $d=|p-q|\gg D$。在接触集内切盘中再取半径 $c_1 S$ 的盘，离过 $p,q$ 的直线至少 $c_1 S$，以盘内固定剖面作共同远源 $\xi$。由 NA2 的凸性，从两个插入点到该盘的两个凸包上 $\widehat H-m'\le C J$。故 (MH5)–(MH6) 的离核估计以 $m',J$ 代替 $ah,M$ 成立。

从 $p,q$ 各向远盘中心取轴，在距各顶点 $D$ 处取支于半径 $c_2D$ 盘的概率密度 $\rho_p,\rho_q$。可先将远源盘缩半并将 $c_2$ 取充分小。于是各近源到远源支撑的凸包连同固定加宽均留在各自的大凸包内，又同时避开 $D_{D/2}(p),D_{D/2}(q)$。确实，近源盘心是由顶点到远盘的横截面中心，截面半径至少 $cD$，故可给两端和它们的凸包都留足余量。记 $e$ 为从直线 $pq$ 指向远盘一侧的单位法向。两端在 $p$ 侧均满足 $(x-p)\cdot e\ge c|x-p|$，故整个输运凸包也满足。轴向投影给 $|x-p|\ge 3D/4$。当 $|x-p|\le d/2$，有 $|x-q|\ge d/2$，否则 $|x-q|\ge(x-p)\cdot e\ge cd/2\gg D$。交换两点同理。

给两点符号 $\sigma_p=-1,\sigma_q=1$。用 MH4 的线段场 $W_{0,i}$，取近、远源分别为 $\rho_i,\xi$，$\lambda_i=2\pi\sigma_i h/m'$。令 $W_0=W_{0,p}+W_{0,q}$ 再作同一逐核修正。远源在散度中完全消去，修正线性，故
$$
            u=\operatorname{div}W=-\sum_i\lambda_i\rho_{i,*}.
$$
以 $k(x)=D+\min(|x-p|,|x-q|)$ 作权，用两套环带相加，(MH10)–(MH11) 的导数及逆映射结论均成立。新增联络取
$$
           \alpha(x)=\sum_i\sigma_i\int\rho_{i,*}(y)
                                       d\arg(x-G(y))\,dy.
$$
于是磁余项为 $\sum_i\lambda_i\rho_{i,*}(m'-B)/J_G$（在 $Gy$ 取值），除 $h$ 的平方积分至多 $C J^2/(hD^2)$。应力消去误差按两套环带相加至多 $C J^2/D$，逐核平移处仍无损失。

插入两枚异号因子，分别用 $g_i=\min(1,Q|x-i|)$，同时给新增总速度
$$
                  v=\sum_i\sigma_i d\arg(x-i)-\alpha(x).
$$
令 $g=g_p g_q$。每支速度在离自己至少 $4D$ 处至多 $CD/|x-i|^2$，在另一点的 $D/2$ 盘内至多 $CD/d^2$。故
$$
       \tfrac12\int g^2|v|^2\le 2\pi\log(QD)+C,\qquad
       \int_{\operatorname{supp} W}|v|^2\le C .
$$

在各近盘中另一支与主角项的交叉至多 $C D^2/d^2$，盘外分别用 (MH17)。电流变换差支于两个近盘外，平方积分至多 $C J^2/D^2$。按 (MH18) 在两个互斥核中分别分部，另一支在其内光滑闭，截断余项积分为零，遂有
$$
          0\le2\pi\log(QD)+2\pi(B(q)-B(p))+C .
$$
推得 $J\le2\log J+C$，矛盾。由此证得有界振幅余项和 (NZ1) 的平滑场界。每个点的绝对峰值式由 (MZ5) 得出。对任一实际点或接触点，以之为顶点连到内切盘，便可像 MH7 一样在锥内以固定大盘同时寻找两种源。若 $S$ 有界则用两种源同在 $D_{CS}(y_*)$ 且均非空。双向距离得证。

### NZ4　定量间距

当 $N$ 无界增长，在 NA3 的单点双尺度插入中使用刚证的凸包与 $\widehat H$。取满足 $|B(z)-h|=\|B-h\|_\infty$ 的点，仍为两极值点之一。现在沿锥离核能量界为常数，故 $D$ 可取充分大的**固定**常数，$R=c_2 S$。取 $\lambda=2\pi\sigma h/m'$，由 (NA4) 和应力消去直接得
$$
                  |B(z)-h|\le\ell/2+T/2+C .
$$
有界 $N$ 时由 (MP1) 得相同结论。

由 (NA1)，$N\ge1$ 时 $N_0\asymp N$。按 (NA3) 与刚证界，$\|V_*-H_0\|_\infty\le T/2+C$。两种源均位于半径 $CS$ 的井点盘。再用 MN4 容量比较得
$$
           |N-N_0|\le (T/2+C)/(T-C')+O(N/h+Eh)
                                  \le\tfrac12+C''/T .
$$

对任一 $n=o(L)$，在共存场 $h_n$ 处若 $n\ge2$，两支均有相同的上述误差阶，故 $N_0(h_n)=n-1/2+O(1/\log(L/n))$。$n=1$ 时零支用 (MN6) 的容量不等式（MN4 中式号），其 $R$ 改为固定常数即可，因 $N_0\asymp1$、真实点组为空，连续接触集由 (MN5) 的梯度比较已在固定磁长度盘内。分子用 $(\log h)/4+C$，同样成立。

在 $h=h_n,h_{n+1}$ 有
$$
             |h\beta-\ell'/2|\le Cn(1+\log(L/n)),
$$
由在接触点用 Green 势和 NA2 的定位得到。故两场之间 $h\alpha'(h)=\beta+O((n/L)(1+\log(L/n)))$。中间的 $d(h)=h\beta-\ell'/2$ 由单调性受两端控制。写 $P=\log(L/n)$。差商中 $h_{n+1}\alpha'(\bar h)$ 尚含因子 $h_{n+1}/\bar h=1+O(P/L)$，由 (NT1) 即得，其中 $\bar h$ 介于两个转变场之间。把 NT4 末段两盘容量保留为 $4\pi/(P+O(1))$，得到
$$
       \frac{1+O(1/P)}{h_{n+1}-h_n}=\frac{2\beta}P+O(P^{-2}),
$$
这就证明 (NZ2)。

## NC　按真实涡旋数确定障碍和等面积分配

### NC1　全域结论

取光滑有界凸平面样品，采用 MN 的齐次自由边界模型。令 $K\to\infty$、$0< h\ll K^2$。任取全局极小者。若 $N\ge1$，在磁长度域 $O=\sqrt h\,\Omega$ 上存在唯一 $b_*< a_N<1$，使边值为 $h$、下障碍为 $m_N=h a_N$ 的解 $H_N$ 满足
$$
 \Sigma_N=\{H_N=m_N\},\qquad
           \mathcal L H_N=a_N{\bf1}_{\Sigma_N},\qquad
                 a_N|\Sigma_N|=2\pi N .
$$
这里 $b_*=\min b$，$b$ 如 MN1。此即 [SS] 引理 5.1、(1.42) 与 (A.2) 的指定质量障碍，按该文符号 $a_N=m_{\epsilon,N}$、$\Sigma_N=\sqrt h\,\omega_{\epsilon,N}$，这里整数取自每个极小者的全部真实零点。以下各结论的常数只依赖于样品和固定平滑核，取充分大的参数。

* 全域剖面与贴近性成立，且 $V_*$ 沿用 MO4 的保边值平滑，
$$
 \begin{split}
 \|V_*-H_N\|_\infty+{\rm dist}_{\rm Haus}(Z,\Sigma_N)&\le C ,\\
 B(y)&=H_N(y)+\log_+\frac1{\max(Q^{-1},d_Z(y))}+O(1),\\
 \min B&=m_N+O(1),\qquad
 B(p)=m_N+\ell+O(1)\quad(p\in Z).
 \end{split}                                                       \tag{NC1}
$$
* $\Sigma_N$ 可分成 $N$ 个可测块 $E_p$，分别对应至每个真实零点，满足
$$
           |E_p|=2\pi/a_N,\qquad E_p\subset D_C(p).                 \tag{NC2}
$$
  因此不论边界形状，对任意可测区 $D$，有
$$
 \left|2\pi\#(Z\cap D)-a_N|D\cap\Sigma_N|\right|
       \le a_N|\Sigma_N\cap\{d(y,\partial D)\le C\}| .               \tag{NC3}
$$
  包含穿越涡区边缘的区域。同一 $\Omega,K,h$ 下两组计数相同的极小者也可一一匹配，最大位移不超过 $2C$。
* MW 的贴边窗结论推广到这里的 $\Sigma_N$，密度、穿孔能及归一化坐标按 MO6 使用 $a_N$。具体地，任意指定的固定有界 Lipschitz 窗放大，在闭窗包含于 $\Sigma_N$、放大倍数趋于无穷时，窗内均匀取根满足 MX1 的窗口结论，真实能量满足 (ME1)–(ME2) 的 MO6 版本。任一距 $\Sigma_N^c$ 趋于无穷的预指定根满足 MX1 的第一项。三角格识别仍只在 MX1 的条件下对窗口极限律主张。

所有距离都以磁长度计。没有给 $E_p$ 规定形状。点可能在接触集外。这里没有为高场主张总数为连续目标的最近整数。

### NC2　凸样品的低值集

给出自足的凸性论证，方便使用比接触集更宽的层。接触集凸性在 [SS] 引理 7.3 前已明确使用，凸域的井性质见该文 (1.31) 前。取物理域，$u$ 为边值一、下障碍 $\alpha\in[0,1)$ 的解。它有 $b\le u<1$ 于内部，且
$$
        \Delta u=u{\bf1}_{u>\alpha},\qquad
        (\!-\Delta+1)u=\alpha{\bf1}_{u=\alpha}.
$$
用 MO1 的变分式和 MH3 的罚极限即得，取 $\alpha=0$ 给 $u=b$。上界严格也可由非恒定次调和性得到。令 $w=-\sqrt{1-u}$，则 $-1< w<0$，局部为 $C^1$，且
$$
 \Delta w\le f(w,\nabla w),\qquad
 f(w,p)=\frac{1+2|p|^2-w^2}{-2w},
$$
在非接触开集内取等号。对固定 $p$，$1/f$ 是 $w$ 的严格递减凸函数。

任取 $0< t<1$，考察
$$
 w(tx+(1-t)y)-t w(x)-(1-t)w(y)
$$
在闭域两点上的最大值。若正，则中点 $z=tx+(1-t)y$ 在内部且不接触。两端也在内部，否则沿内法向移入距离 $r$ 时端点 $w$ 至少下降 $c\sqrt r$（在边带对 $1-u$ 用 Hopf 引理），而中点项改变 $O(r)$。三点梯度均相同，记为 $p$。将两端分别沿同方向移 $r d_1,r d_2$，其中 $d_i>0$，再对方向平均。用圆均值公式，在两端只用 Laplace 上界，在中点用等式，除以 $r^2/4$ 并令 $r\downarrow0$，得
$$
 (td_1+(1-t)d_2)^2 f_z\le t d_1^2 f_x+(1-t)d_2^2 f_y,\qquad
                  f_x=f(w(x),p)
$$
及同类记法。取 $d_1=1/f_x,d_2=1/f_y$，得 $1/f_z\ge t/f_x+(1-t)/f_y$，与严格递减及凸性矛盾。因此 $w$ 凸，$u$ 的每一低值集都凸。

对 $u=b$ 还可直接得到非退化。令 $r\le s$ 是 $\nabla^2 w$ 的两个特征值，$r\ge0$，$r+s=f>0$。若某点 $r=0$，在其邻域两特征值分离且光滑。在各点取正交标架使 Hessian 对角化，微分用该点选定的常向量。由单特征值二阶公式，
$$
 \Delta r = \partial_{11} f(w,\nabla w)-
             2(w_{112}^2+w_{122}^2)/(s-r),
 \qquad w_{122}= f_w w_1+ f_{p_1}r-r_1 .
$$
将复合导数展开，其中 $\nabla w_{11}=\nabla r$，$\nabla w_1=(r,0)$。因 $s-r\le f$，局部有
$$
 \Delta r\le (f_{ww}-2f_w^2/f)w_1^2+C(r+|\nabla r|)
             \le C(r+|\nabla r|),
$$
末步仍由 $1/f$ 的凸性。强最小原理（把梯度项写为有界漂移）给该邻域 $r=0$，于是零集既开又闭。但 $w-\varepsilon|x|^2$ 在充分小正 $\varepsilon$ 时有内极小点，那里 $r\ge2\varepsilon$，矛盾。故 $w$ 严格凸且内域 Hessian 正定。其唯一极小点也是 $b$ 的唯一极小点，在此 $\nabla^2 b=-2w\nabla^2 w>0$。这核实了 MN、NA 的井条件。

### NC3　跨过首临界与强场之间的区间

以下用 $m$ 表示物理磁场的下障碍值。写 $H[m]$、$\Sigma[m]$ 为磁长度域中对应的解和接触集，$F(m)=(2\pi)^{-1}\int_O\mathcal L H[m]$。对 $b_*h< m< h$，接触集有正面积，否则解为 $hb$。记 $\alpha=m/h$。由 NT4 的比较，$H[m]$ 随 $m$ 非减且对它是一致范数下的 1-Lipschitz 函数。$F$ 连续，因 $\alpha$ 在 $(b_*,1)$ 的紧子区间时所有源支在同一物理紧内域中，可用固定截断测试。由 (NT3) 的下界它严格递增，内盘可取任一较小接触集所含的盘。对 $m_2>m_1$ 及较小接触集内任一光滑闭子域 $A$，同一证明给
$$
 F(m_2)-F(m_1)\ \ge\ (m_2-m_1){\rm cap}_{\Omega}(A)/(2\pi),         \tag{NC4}
$$
这里 $A$ 还原到物理坐标，容量对应 $-\Delta+1$。由 $F=h q/(2\pi)$，分母无额外的 $h$。

用子列讨论 $h/L$ 的极限。严格小于 $\lambda_\Omega$ 时由 MN、NA 无点。等于 $\lambda_\Omega$ 时用 NZ，趋于无穷时用 MH。先补上
$$
                 h/L\longrightarrow\lambda\in(\lambda_\Omega,\infty).
$$
此时取 $m=h-\ell'/2$，$\alpha\to1-1/(2\lambda)\in(b_*,1)$。故 $\Sigma[m]$ 有面积 $\ge ch$，由 $H[m]\ge hb$ 有固定物理边距。凸性给该集含半径 $c\sqrt h$ 的盘。

声称
$$
       \|B-h\|_\infty\le \ell/2+C,\qquad
       \|V_*-H[m]\|_\infty\le C,\qquad
       |N-F(m)|\le C .                                               \tag{NC5}
$$
若 $M=\|B-h\|_\infty-\ell/2\to\infty$，则 $M\le C\log\ell$。MH2 的最大原理比较与极值点论证仅使用 (MT9)、MO、(MH2)、零点峰值和 MT2，故有
$$
 \|V_*-H[m]\|_\infty\le CM,\qquad H[m](z)-m\le C M
$$
于取绝对最大偏差的 $z$。这里 $m$ 与 MH2 所用高度差常数。该低值集也距物理边界固定正距离。由 NC2，从 $z$ 到内切盘的整个凸包都在此低值集内。照 NA3 选偏置子盘得从 $z$ 出发、长 $2R$、有固定正开角的内锥，$R=c_2\sqrt h$。在这个锥内只需 $H[m]-m\le CM$，因而 MH2 的 (MH5)–(MH6) 在留出固定余量后成立。

取 $D=M^2$，按 NA3 以 $a_0=m/h$ 作单点插入。此处 $D/R\to0$，两端固定加宽后仍在锥内，零净通量联络的磁余项仍为 $O(M^2/(hD^2))$，(NA4) 中 $\log(\sqrt h/R)=O(1)$。故 $M\le\log M+C$，矛盾。得到首式，重用 MH2 比较得第二式。在 (MN7) 中 $\|(B-H[m])*\omega\|_\infty\le C$ 于测试支撑，$\sqrt h/\sqrt\ell$ 有界，给出第三式。

### NC4　高度校正只需有界代价

现在证明 $F(m_N)=N$ 可解，且下列各段都有
$$
       |m_N-m|\le C,\qquad
       \|V_*-H[m]\|_\infty\le C ,                                    \tag{NC6}
$$
其中 $m$ 依场强段选择。比较 $F(m\pm C_1)$ 即可，$C_1$ 是先取充分大的固定数。

**初生段。** 取 $h/L\to\lambda_\Omega$，$m=\min B$，$S=\sqrt N$，$T=\log(\sqrt h/S)$。第二式由 NZ1。按 NZ2，$m-hb_*=NT+O(N)\to\infty$，$F(m)\sim N$，实际及障碍两源均在 $CS$ 盘内。以同盘容量势测试如 MN4，用第二式得
$$
 |N-F(m)|\le C/T+C(N/h+Eh)\le C'/T .
$$
对任何固定 $C_1$，仍有 $F(m-C_1)\sim N$，确由 $m-C_1>hb_*$、$F(m-C_1)=o(h)$ 与 NZ2 的连续压力公式得到。其接触集有半径 $c S$ 的内盘，其中 $c$ 与固定的 $C_1$ 无关（所需参数阈值可依赖它）。由 NT4 该盘的相对容量至少 $c'/T$。故 (NC4) 给所需夹逼。

**固定超额比例。** 在 NC3 的范围取原高度 $m=h-\ell'/2$。由 (NC5) 质量误差有界，第二式成立。较低高度 $m-C_1$ 的接触集仍有固定物理半径的内盘。故 (NC4) 同样适用。

**强场段。** 取 $L/h\to0$，仍令 $m=h-\ell'/2$。MH1 与高度差有界给第二式，MW 给 $|N-F(m)|\le C\sqrt{h/\ell}$。对高度 $m-C_1$，在 (MH7) 中将 $\ell$ 换为 $\ell'+2C_1$，故其接触集包含物理域内深度至少 $3\sqrt{\ell/h}$ 的闭内域。其相对容量至少 $c\sqrt{h/\ell}$。确任一可行函数沿几乎每条内法线从零升至至少一，Cauchy 不等式给法向导数能量下界，法坐标 Jacobian 一致有正下界。由 (NC4) 得证。此时不能直接用固定内盘给出的常数容量。

以上三段第二式和高度校正给 $\|V_*-H_N\|_\infty\le C$。这些估计对全部参数序列统一。否则挑余项无界的序列，对 $h/L$ 取收敛到扩展实数的子列，即与对应一段矛盾。各段都有 $m_N=h-\ell/2+O(1+\log\ell)$，并有 $h\gtrsim L$。因而 $a_N$ 一致有正下界，接触集按 MO5 的法向下解距物理边缘至少 $c\sqrt\ell$（以磁长度计）。由 MH8 末段及 (MZ5)，对数剖面成立，并且
$$
              H_N(p)\le m_N+C,\qquad p\in Z .
$$
此处初生段直接用 (NZ1)，固定比例段及强场段用 $B(p)\le h+\ell/2+C$ 与 $m_N=h-\ell/2+O(1)$。在接触点处由 $V_*$ 的卷积定义及 $c_h=1+O(1/h)$ 给 $\min B\le m_N+C$，下界由剖面，故 (NC1) 中的极值式也成立。

与指定质量问题的对应也可直接验证。物理域上写 $H=H_N(\sqrt h\,\cdot)$，$\mu_v=(-\Delta+1)v$。对 $v-h\in H^1_0$、$|\mu_v|(\Omega)\le 2\pi N$，因 $m_N-h\le H-h\le0$ 且 $\mu_H$ 全在最低层，故 $\langle H-h,\mu_v-\mu_H\rangle\ge0$。展开 $H^1$ 范数平方即得 $H$ 对该约束唯一极小化 $\|v-h\|_{H^1}^2$。这里算子符号取 [SS] (1.42) 及附录的约定。

### NC5　从低值集到计数

由上述各段，令 $R=\sqrt N$，则
$$
          {\rm diam}(\Sigma_N)\le C R,\qquad
          {\rm inrad}(\Sigma_N)\ge c R .
$$
初生段由 NA2，另两段由 $N\asymp h$ 和凸性得出。全部零点也在任一此类内切盘盘心的 $C R$ 距离内，初生段用 NZ2。若 $R$ 有界，则两非空集合在有界距离内。若 $R\to\infty$，由 NC2，从任一 $x\in Z\cup\Sigma_N$ 连接内盘，可在 $H_N-m_N\le C$ 的区域内取固定开角、长 $cR$ 的锥，角度由上述两个半径比保证。锥内 $|V-m_N|\le C$。照 MH7，在离顶点固定距离内放足够大的固定盘，则盘中必既有接触点又有零点。否则 $\Delta H_N$ 或 $\Delta V$ 在略缩小的盘内有正下界，与有界振幅矛盾。这完成 (NC1)。

给出一个横跨边缘的计数估计。令 $U$ 是包含在 $\Sigma_N$ 中的任意可测集，允许不连通，边界可用 $J$ 个单位盘覆盖。则
$$
    \left|2\pi\#(Z\cap U)-a_N |U|\right|\le C(J+1).                 \tag{NC7}
$$
先将指示函数用半径一的光滑核卷成 $\chi$，其 $L^1$ 梯度至多 $C J$。在边带及支撑还有 $|V-m_N|\le C$，确 $H_N-m_N$ 非负且 Laplace 绝对值至多一，在任意接触点为零，由 Harnack 给固定邻域上界。由 (MZ6)，$|\Delta V|\le C$，因而这里 $|\nabla V|\le C$。

对 (MZ6) 以 $\chi$ 测试，如 MZ6 保留旋度散度型余项，代价至多 $CJ$。平滑背景 $V/h$ 与 $a_N$ 相差 $O(1/h)$，故总误差 $O(1)$。去掉两处平滑只花 $O(J)$，因为单位盘点数有界。边上点如何归属也只花该误差。若把每个点移至闭凸集 $\Sigma_N$ 中的最近点，再按移动后的点计数并保留重数，(NC7) 仍成立，因位移由 (NC1) 有界。

### NC6　等质量分配

取边长 $R$ 的正方形到 $\Sigma_N$ 的一致双 Lipschitz 参数化。具体将两个集合都定心在内盘的中心，缩小 $R$ 倍后，它们均包含固定盘并包含于某固定大盘。其闵可夫斯基泛函为次可加函数，上界为 $C|x|$，故一致 Lipschitz。各径向长度函数为相应泛函在单位圆上的倒数，故上下有界且一致 Lipschitz。按两长度之比作齐次径向变换及逆变换即可。

用方形网将正方形分成 $k\times k$ 个边长 $l\in[l_0,2l_0]$ 的格，$l_0$ 为足够大固定常数。若 $R<2l_0$，则直接任意等分，直径和点距都在固定上界内。将网格映到 $\Sigma_N$，按任意一致规则分派公边及角点。记每格映像的质量为其面积乘 $a_N/(2\pi)$，介于 $c l^2$ 与 $Cl^2$。将 NC5 中移动后的点记入对应格。对任一非空真子格族 $I$，用 $P$ 表示它与其补之间共用的整边数。

$I$ 与其补之中至少一方的外边数至多 $4P$。若 $P\ge k$ 则显然。否则可取一条未被界面切开的整行和一条这样的整列，两者同色。另一色每一条横向外边所在列都必须有一次相邻换色，每一竖向外边同理，每列或行至多贡献两条。故可对这一方用 (NC7)，取 $J\le C lP$，因为每条参数边的映像长度至多 $Cl$。由总量相同，若 $n(I),v(I)$ 是点数和连续质量，就有
$$
                         |n(I)-v(I)|\le C_0 l P .
$$
$I$ 以外与 $I$ 共边的格至少有 $P/4$ 个，质量至少 $c l^2 P/4$。先使 $l_0>4C_0/c$，便有 $n(I)\le v(I^+)$，其中 $I^+$ 包括原格族及全部共边邻格。空集和全集直接成立。

按有限网络的最大流最小割定理，每个点可以在本格及共边邻格中领取总量一，恰好用尽每一格的连续质量。确实源到各点容量一，点到可领格容量取大于 $N$，格到汇的容量为格质量。任一点子集以其占用格为 $I$ 即满足全部割条件。用面积的无原子性在各格内实现该分配，零测集可随同分给在格中有份额的一点。位置移动和相邻格直径之和有固定上界，得 (NC2)。每份只有在距 $\partial D$ 有界的部分才可能与本点归属不同，故得 (NC3)。两组分配取重叠质量矩阵，它为双随机矩阵。正项支集有完美匹配，即得两组的位移结论。

### NC7　窗口

在距 $\Sigma_N$ 任意有界距离的盘上有 $H_N-m_N=O(1)$。因此 (NC1) 给 MW 证明中所需的带核对数剖面及 $\int_{\rm block}(B-m_N)^2\le C$。由于 $m_N=h-\ell/2+O(1+\log\ell)$，将平方中的 $m_N$ 换回 $h-\ell/2$ 后再除以 $h$，仍给单位块一致小量。取 $a_N\to a_\infty$ 的子列，$B/h\to a_\infty$ 在这些盘上局部强 $L^p$ 收敛（任意有限 $p$），由对数剖面即可。按 MO6，把单位密度坐标取为 $y\sqrt{a_\infty/(2\pi)}$，固定盘内的联络选择、有限改动、能量下界与单核上界均适用。这里的深部根只要求距接触集补集趋无穷，因 (NC1) 已在整个接触集给出有界振幅的平滑场及有界覆盖半径。

距接触集补集有界的窗内单位块仍由 MW 的单核论证给 (ME5) 左侧局部对偶范数界和每块 $O(\ell)$ 能量上界。按 MW 的删带和固定块论证，(ME1)、(ME2) 的 MO6 版本及 MX1 的窗口结论成立。其中用真实 $G$ 的主项为 $a_N/2+(1-a_N)/4+o(1)$。在不除对数的次项中依然保留原 (ME2) 的电流修正和常数项。
