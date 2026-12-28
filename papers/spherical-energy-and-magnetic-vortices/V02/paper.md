# 第二卷　磁场与增量极小者

## MR　二型有限能极小者的零点与磁场比较

记号沿用 JT、JZ，$s>1$，$n>0$，$P$ 为标量，$F=|P|$，$u=(1-F^2)/2$，$B$ 为磁场，$D_\pm=D_1\pm iD_2$。以下结论不需假设 $n$ 有界。以下只对全类极小者使用这些结论。

### MR1　极小者的零点离散

[Mu1] 引理 9.2 在度一问题中已用零弧构成闭圈、在内侧反号的比较。这里转用该比较，并给出适用于本节各度数的局部分支论证。闭曲面上圈可能不分离，见后文沿圈切开并张量平坦线丛的构造。

由 JT4，局部可取场对均解析的 Coulomb 规范，$F\to1$，$0\le F<1$。若 $z$ 为零点，取局部坐标 $w=x_1+i x_2$ 以 $z$ 为中心。由方程的主部，最低阶非零齐次项调和，故
$$
             P=a w^m+b\bar w^m+O(|w|^{m+1}),\qquad m\ge1 .
$$
这里 $m$ 是消失阶数，不预设等于局部度的绝对值。乘适当常相位后，实部 $U$ 的最低阶项非零，其零集在穿孔小盘中是 $2m$ 条半弧。事实上 $r^{-m} U(re^{i\theta})$ 至 $r=0$ 实解析且在零半径只有单角根，故每个角根延拓为 $\theta=\theta_j(r)$，并可取到负半径。虚部沿每条半弧或者恒零，或者在足够小的穿孔邻域不为零。恒零的半弧必成对，从负半径解析延续即可看出。

因此紧的零集局部是孤立点或有限偶数价的星形图，非二价顶点及孤立点只有有限个，有限覆盖亦给出有限条边（无顶点环另加一标记点）。若含弧，则有一条简单闭环。沿环将内部标量乘 $-1$，联络不动。因边界上标量为零，新场仍为局部 $H^1$，协变导数在环内外只改符号，能量及度不变。环分段解析，角点不同半弧的切射线互异，故可直接用迹粘合。新场仍为极小者，在同一局部 Coulomb 规范中也解析。它与原场在外部一致，解析延拓与内部变号矛盾。故零集 $Z$ 有限，$\sum_{z\in Z} d_z=n$，其中 $d_z$ 为局部度。

### MR2　退化零点的分支检验

若 $|a|\ne |b|$，则 $d_z=m\operatorname{sgn}(|a|-|b|)$，并由 $j=\Im(\bar P DP)=-\nabla^\perp B$ 得
$$
      B=B(z)-\tfrac12(|a|^2-|b|^2)r^{2m}+O(r^{2m+1}).                 \tag{MR1}
$$
若 $|a|=|b|$，取常相位使首项为实，记 $P=U+iV$。在第 MR1 节的第 $j$ 条半弧上，$V=c_j r^{k_j}+O(r^{k_j+1})$，其中 $c_j\ne0$，$k_j>m$。令
$$
 \delta_j=-\operatorname{sgn}(V\partial_\theta U)\in\{1,-1\}
$$
取在该半弧上。沿一条小圆，$P/|P|$ 穿过 $\{i,-i\}$ 的有向计数给 $2d_z=\sum_j\delta_j$。

在这些弧上，$\partial_r B=V\partial_\theta U/r+V^2 A_\theta$，这里 $A_\theta=A\cdot e_\theta$。沿弧求导另加 $\theta'_j(r)\partial_\theta B$。由 $\partial_\theta B=r j_r$ 及 $\partial_r U=-\theta'_j\partial_\theta U$，此项是 $O(r^{k_j+m+1})$。故
$$
       B(re^{i\theta_j(r)})-B(z)
          =-\delta_j C_j r^{k_j+m}+o(r^{k_j+m}),\qquad C_j>0.        \tag{MR2}
$$
它支配同一弧上的 $F^2=O(r^{2k_j})$。于是对任意实常数 $c$，若 $B-cu$ 在这个退化零点取局部极小，则 $d_z=-m$，若取局部极大则 $d_z=m$。特别是局部度为零的孤立零点不能作上述极值点。

### MR3　最低磁场零点的二分

写 $b_0=\min_{z\in Z} B(z)$。有如下结论。

* 若 $b_0\le1/2$，每一个达到此值的零点都满足 $d_z=-m$。
* 若 $b_0>1/2$，则 $B>u$ 在整平面严格成立。$B/u$ 的最小值 $t$ 满足 $1< t<\sqrt s$。若有零点在此比值取最小且局部度非负，它必有 $d_z=m$，并满足
$$
               |b|/|a|\le(t-1)/(t+1)<(\sqrt s-1)/(\sqrt s+1).       \tag{MR3}
$$
  若最小值在非零点达到，该点则满足
$$
             (t^2-1)|\nabla u|^2\ge(s-1)F^4u,\qquad
             |D_+P|/|D_-P|=(t-1)/(t+1).
$$

特别地，若无负度零点，必有 $B>u$。对混号度分布，这里没有证明第一种情形不可能，也没有证明第二种情形下各零点均为正度。

证明如下。令 $R_c=B-cu$。在 $F>0$ 且 $\nabla R_c=0$ 的点，由
$$
  \Delta B=F^2 B-2\nabla u\cdot\nabla B/F^2,\qquad
  \Delta u=suF^2-(|\nabla u|^2+|\nabla B|^2)/F^2
$$
得到
$$
           \Delta R_c= F^2(B-scu)+(c^3-c)|\nabla u|^2/F^2 .          \tag{MR4}
$$
若 $0< c\le1$，$R_c$ 的非正极小不可能落在零集之外。又 $R_c\to0$ 于无穷远。故 $b_0\le1/2$ 时，每个最低磁场零点均是 $R_1$ 的全局极小点。退化情形已由 (MR2) 处理。若 $|a|>|b|>0$，则由 (MR1)，$R_1-R_1(z)$ 的 $2m$ 阶项是 $r^{2m}(|b|^2+\Re(a\bar b e^{2im\theta}))$，可取负。若 $|a|>0=b$，则该项消失，极小性使 $2m+1$ 次项也消失。因此 $\nabla R_1=O(r^{2m+1})$，由
$$
      \Delta R_1=F^2(B-su)+|\nabla R_1|^2/F^2
$$
知其在穿孔小盘中严格为负，因 $B(z)\le1/2< s/2$，矛盾。第一项得证。

若 $b_0>1/2$，用 $c=1$ 作同样的比较，得 $B-u$ 在整平面严格为正。在远处 $u/B\to0$，确实取 $1<\alpha<\mu<\min(\sqrt s,1.8)$，由 JU2 的指数尾和 $(-\Delta+s)u=2su^2+|DP|^2$ 的正核表示得 $u=O(e^{-\mu r})$。对 $B$ 用方程 $(-\Delta+2\nabla\log F\cdot\nabla+F^2)B=0$，外部由 $c_* e^{-\alpha r}$ 作下屏障，常数 $c_*>0$ 由一条固定大圆决定。因此 $t=\min B/u$ 确实取到，由 $\int B^2=s\int u^2$ 得 $1< t<\sqrt s$。若取到点是零点且 $d_z\ge0$，(MR2) 排除了退化，故 $|a|>|b|$。用 (MR1) 取 $B-tu$ 的首项角最小值得
$$
          t(|a|-|b|)^2\ge |a|^2-|b|^2,
$$
即 (MR3)。若取到点不是零点，则由 (MR4) 及 $\nabla B=t\nabla u$ 即得对应断言，所用的一阶恒等式见下节。此处 (MR4) 的梯度项在 $c>1$ 时为正，故不能断言最小比值一定在零点取得。

### MR4　梯度指标及峰值

记 $S=B+u$，$R=B-u$，用 $\partial_\pm=\partial_1\pm i\partial_2$。逐项展开有
$$
           \partial_-S=-\bar P D_-P,\qquad
           \partial_+R=\bar P D_+P .
$$
因此在任一零点，若 $a\ne0$，则 $\nabla S$ 在该点为孤立零，局部指标为 $1+d_z-m$。若 $b\ne0$，则 $\nabla R$ 在该点为孤立零，局部指标为 $1-d_z-m$。这是因为 $D_-P$、$D_+P$ 对应的首项为 $2ma w^{m-1}$、$2mb\bar w^{m-1}$。退化时两个指标都可用。若 $|a|\ne |b|$，$\nabla B$ 在该点的指标由 (MR1) 恒为一，不区分正负度。

由于 $\int B=2\pi n>0$，磁场的正最大值由某个零点达到，且任一正最大值点均为零点。这由 $\Delta B=F^2 B$ 在 $F>0$ 的临界点成立及 $B\to0$ 得出。由 (MR1)、(MR2)，这些点均有 $d_z=m$。负最小值则反向。若另知 $B>0$，则 $S$ 在 $F>0$ 的任一临界点满足 $\Delta S=F^2(B+su)>0$，从而其局部峰值只能在零点。用 (MR1)、(MR2) 可知 $|a|=|b|$ 或 $a\ne0$ 时的峰值必有 $d_z=m$。余下的 $a=0$ 时，若为峰值，$S-S(z)$ 的 $2m$ 次项及 $2m+1$ 次项消失，$\Delta S=F^2(B+su)-|\nabla S|^2/F^2>0$ 在穿孔小盘成立，矛盾。故全部局部峰值均有完全正的局部度。

以上指标并不直接给出驻点或极小者的唯一性。特别是仅有 $B>0$ 时，磁场在负度零点的局部谷值与方程相容。

### MR5　不依赖零点定向的磁场上界

对任意 $s>1$，有全局严格上界
$$
                     |B|<\tfrac{s}{2}(1-F^2)^{1/s}.                  \tag{MR5}
$$
令 $\phi(u)=s(2u)^{1/s}/2$，$p=\phi'=(2u)^{1/s-1}\ge1$，$h=B-\phi(u)$。由 $s\,u\,p=\phi$及第 MR3 节的方程，在零集以外
$$
 \Delta h-\frac{2(p^2-1)}{F^2}\nabla u\cdot\nabla h-F^2 h
     =\frac{p}{F^2}|\nabla h|^2+
             \left(\frac{p^3-p}{F^2}-\phi''\right)|\nabla u|^2\ge0.
$$
由 JU2 的同一方程，
$$
 (-\Delta+F^2)\big((s-1)/2-B+u\big)
             =(s-1)F^4/2+|D_+P|^2 .
$$
故强极值原理给 $B< s/2$，特别 $h<0$ 在零集成立。又 $h\to0$ 于无穷远，最大原理及强最大原理依次给 $h\le0$、$h<0$。取共轭反转即得 (MR5)。幂函数的切线比较给 $s(1-F^2)^{1/s}< s-F^2$ 于 $F>0$，故 (MR5) 在真空外域也比 JU2 的常差界强。

若 $0< b_0\le1/2$，第 MR3 节 (MR4) 取 $c=2b_0$ 给 $B\ge 2b_0 u$，仅在最低磁场零点取等。这对 (MR5) 的反向控制需要零点处磁场正的假设。

### MR6　磁场符号对退化局部度的限制

在任一退化零点 $|a|=|b|$，若 $B(z)>0$，则 $d_z\le1$。若 $B(z)<0$，则 $d_z\ge-1$。特别，正磁场区任何 $d_z\ge2$ 的零点必有 $m=d_z$、$|a|>|b|$，并由 (MR1) 是严格磁场峰。此说法只需局部驻点方程。

只证第一种符号。取中心径向规范 $A=B(z)r e_\theta/2+O(r^2)$，局部解析，转动坐标及乘常相位使 $U=C r^m\cos m\theta+O(r^{m+1})$，$C>0$，$V=O(r^{m+1})$。第 MR2 节的半弧起始角为 $\theta_j=(2j+1)\pi/(2m)$，$0\le j<2m$。虚部方程为
$$
       \Delta V=2A\cdot\nabla U+(\operatorname{div}A)U+
                   (|A|^2-su)V.
$$
若 $V$ 的 $m+1$ 次项非零，则是齐次调和多项式。将其在单位圆上的值乘 $\sin m\theta_j$，所得为某个非零一次角谐波在 $\theta_j$ 的取值。非零处的符号就是 $\delta_j$。这些角成对相反，相反角取值相消，至多两个零值由更高项决定，故 $|d_z|\le1$。

否则 $V$ 的 $m+2$ 次项为
$$
 r^{m+2}\left(A_1\cos((m+2)\theta)+A_2\sin((m+2)\theta)
              -\frac{Cm B(z)}{4(m+1)}\sin m\theta\right),
$$
因为 $\Delta V$ 的 $m$ 次项恰为 $B(z)\partial_\theta(Cr^m\cos m\theta)$。在起始角仍乘 $\sin m\theta_j$，得到某个二次角谐波减去严格正数。故 $\delta_j=+1$ 要求该二次角谐波严格为正，即使首项恰为零也一样。倍角 $2\theta_j$ 在圆周上等距取 $m$ 个值，各重复两次。一个开半圆最多容纳 $\lceil m/2\rceil$ 个不同值，故
$$
               d_z=\#\{j:\delta_j=+1\}-m
                         \le2\lceil m/2\rceil-m\le1.
$$
共轭反转即得另一种符号。

**正磁峰不退化。** 实际上，只要 $B$ 在 $z$ 有正的局部最大值，便必有 $|a|>|b|$，也包括 $d_z=1$ 的情形。否则按第 MR4 节只剩退化情形。由 (MR1) 的同一展开，$B-B(z)$ 的 $2m$ 次项为零，局部最大值迫使 $2m+1$ 次项也为零。于是 $j_r=O(r^{2m+1})$。而径向规范给 $j_r=U\partial_r V-V\partial_r U$，其 $2m$ 次项是 $C\cos m\theta$ 乘 $V$ 的 $m+1$ 次项的角因子，故后者恒零。用上面的 $m+2$ 次项和 $A_\theta=B(z)r/2+O(r^2)$，在小圆上取角平均得
$$
 \begin{split}
 \langle\partial_r B\rangle
   &=\left\langle (V\partial_\theta U-U\partial_\theta V)/r
                       + A_\theta F^2\right\rangle\\
   &=\frac{C^2B(z)}4\left(1+\frac{m^2}{m+1}\right)r^{2m+1}
                                +O(r^{2m+2})>0 .
 \end{split}
$$
这与局部最大矛盾。负磁谷同理。这也说明全平面正磁峰必有一处是首谐波严格正向的零点，且 $\nabla B$ 的局部指标为一。

## MS　接触场的负度零点与磁场正性

以下用 JT1 的归一化。设正度 $n$ 的全类极小者满足
$$
                            I_{n+1}\ge I_n.                           \tag{MS0}
$$
这是以能量为截点并在同一首次参数处取最低能量反例时的必要条件。若 $I_{n+1}< I_n=nI_1$，则由 JA 的有限取到分拆，某个绝对度至少二的取到者费用严格小于 $I_n$。此处用 MR1 的光滑代表及有限零集。由 JZ5，首次接触和 (JZ3) 的极值点都满足 (MS0)。记 $f=|P|$，$Z=\{z_i\}$，$d_i$ 为各零点局部度。

**结论。** 若有负局部度零点，其中至少一处的磁场严格正。特别，若至多有一处负局部度零点，则 $B>0$ 于全平面。更强的加权结论见 (MS4)。不预设零点简单，不要求局部度的绝对值等于零点阶数。这里尚未排除多个负度点。后文 MC 排除了磁场变号。MS3 对特定的极值选择再给出定量正性。

### MS1　固定模的矩阵

取实 Hilbert 空间 $X$ 为在每个零点邻域常值的光滑紧支函数关于
$$
             \langle u,v\rangle_X=\frac1{2\pi}\int(uv+f^{-2}\nabla u\cdot\nabla v)
$$
的完备化，视为 $H^1$ 的子空间。各点取值连续。事实上在每个零点的极坐标 $f\le Cr$，故沿射线积分再取角平均得到
$$
       |u(z_i)-\mathop{\mathrm{avg}}_{\partial D_r(z_i)}u|\le Cr\|u\|_X.
$$
再平均半径即可。此迹映射满射。空间对固定实数零的 Lipschitz 截断封闭，先对光滑稠密类用光滑截断逼近，再用弱紧性即可，同时给出点迹与截断交换。取最小范数延拓 $V_i$，使点迹为第 $i$ 个坐标向量。令 $L_{ij}=\langle V_i,V_j\rangle_X$，则 $L$ 对称正定。给定迹 $a$ 的最小平方范数为 $a^T L a$。

截断给 $0\le V_i\le1$，且在穿孔平面解 $-\operatorname{div}(f^{-2}\nabla V_i)+V_i=0$。内正则性和强极值原理给穿孔平面处处 $V_i>0$。对 $i\ne j$，取 $V_i,V_j$ 的最大和最小，平方范数之和不变，而最大者迹为两向量和，最小者范数严格正。故 $L_{ij}<0$。把迹 $\mathbf1+t e_i$ 的最优延拓截断到一，令 $t\downarrow0$ 得行和 $g_i=(L\mathbf1)_i\ge0$。事实上每个 $g_i$ 均严格正。取从 $D_R$ 到 $D_{2R}$ 外径向单调截断 $\chi_R$，使其随 $R$ 单调趋一。由最小延拓与零迹空间正交，$g_i=\langle V_i,\chi_R\rangle_X$ 对大 $R$ 成立。梯度项由 $f\to1$、$\|\nabla\chi_R\|_2=O(1)$ 及尾能量趋于零，故单调收敛给 $g_i=(2\pi)^{-1}\int V_i>0$。以上性质也适用于仅保留非零度点的迹，其余零点仍在 $X$ 的定义中，只是不约束取值。

写 $G=L^{-1}$，对任意整数源 $m$ 取 $U=\sum (Gm)_iV_i$。则
$$
                  \langle U,w\rangle_X=\sum m_i w(z_i),\qquad w\in X.       \tag{MS1}
$$
先对所有零点取迹。由极值方程 $\Im(\bar P D_AP)=-\nabla^\perp B$ 得 $B\in X$。确实能量给有限加权范数，而为逼近 $B$，可先在大球外截去，再将实值函数在各 $B(z_i)$ 的小邻域压平。具体在彼此不交的有限个值区间取光滑变换，中心一半常值，区间外为恒等，导数一致有界。若零也在这些值内则固定零。由光滑函数在水平集上梯度几乎处处为零得加权梯度收敛。由相位在穿孔平面上的速度 $v=-f^{-2}\nabla^\perp B$ 及分部积分，$B$ 满足 (MS1) 且 $m=d$。这里测试函数先取稠密类，绕小圆的速度环量加盘内磁通为 $2\pi d_i$。

反过来给任意整数 $m$，取 (MS1) 的解及 $v=-f^{-2}\nabla^\perp U$。在平面上解 $\mathrm{curl}\,A'=U$，可取局部 $H^1$ 且在穿孔平面光滑。例如将 $U$ 分成紧支部分与在大球外的光滑部分，前者用对数基本解再取旋转梯度，后者用径向规范。则 $A'+v$ 在穿孔平面闭，每个零点小圈上的环量由 (MS1) 用局部常值截断测试为 $2\pi m_i$。故可积分成单位圆值函数的角微分。以 $f$ 乘此圆值函数得到标量，协变导数平方为 $|\nabla f|^2+f^2|v|^2$。标量有界、普通梯度局部平方可积，有限点可去，故属 $H^1_{\rm loc}$。由 JT1 好圆其度为 $\sum m_i$。其中角能与磁能之和为 $\pi m^TGm$，原场也是此式。

现起只保留非零度点重新定义 $L,G$。这等价于其余点的 $m_i$ 固定为零，由 (MS1) 和唯一性可见。于是 $x_i=B(z_i)$ 在保留的点上满足
$$
     x=Gd,\qquad d^TGd\le m^TGm\quad
     (m\in\mathbb Z^r,\ \mathbf1^Tm=n\text{ 或 }n+1),\qquad r=\#\{i:d_i\ne0\}.       \tag{MS2}
$$
矩阵 $G$ 各项严格为正，由离散最小值原理得出。若 $x\ge0$，则 $B\ge0$，因其为给定这些点迹的最小范数延拓，可截到非负，穿孔平面严格正。

### MS2　负度点上的加权正性

记 $P_+=\{p:d_p>0\}$，$N=\{i:d_i<0\}$，若 $N$ 空则结论已得。否则 $P_+,N$ 依次作两个指标块。令 $\alpha=(I_{n+1}-I_n)/\pi\ge0$。试 $d+e_i$ 及 $d-e_p+e_i$，有
$$
                2x_i+G_{ii}\ge\alpha,\qquad
       2(x_p-x_i)\le G_{pp}+G_{ii}-2G_{pi}.                          \tag{MS3}
$$
若另有 $I_j\ge\gamma F(|j|)$，在 $j=n$ 取等，则 $\alpha\ge\gamma(F(n+1)-F(n))/\pi$，而试 $d-e_p$ 给 $2x_p-G_{pp}\le\gamma(F(n)-F(n-1))/\pi$。

写 $C=-L_{P_+,N}$，各项严格正。用 $\operatorname{diag}$ 表示向量给出的对角矩阵。引入
$$
    A=L_{P_+,P_+}-\operatorname{diag}(C\mathbf1),\quad
    D=L_{N,N}-\operatorname{diag}(C^T\mathbf1),\quad
    H=L_{P_+,P_+}^{-1},\quad h=HC,\quad K=G_{N,N}.
$$
这里 $A,D$ 各为块内非负加权图 Laplace 矩阵加对角行和项 $\operatorname{diag}(g_+),\operatorname{diag}(g_-)$，其中 $g_\pm$ 表示 $g=L\mathbf1$ 的两块。$H$ 各项非负，对角严格正，故 $h$ 各项严格正。令 $k=-d_N$，$x_-=x_N$。则
$$
  g_+^Th x_- \ \ge\
   \sum_{i\in N}(k_i-1)+\operatorname{tr}\big(K(D+h^TAh)\big)+g_-^Tx_-
    \ >\ 0 .                                                        \tag{MS4}
$$
第二个严格不等式先由 (MS3) 给
$$
 \operatorname{tr}(KD)+g_-^T x_- \ge
             \tfrac12\sum_{i\in N} g_i(K_{ii}+\alpha)\ge0 .
$$
若 $g_-$ 全零，则 $g_+$ 至少有一正项，$\operatorname{tr}(K h^TAh)>0$，因 $h$ 逐项正、$K$ 正定。故 (MS4) 蕴含 $x_-$ 至少有一正项。

为证第一式，记 $y=Hd_{P_+},\ t=h^Td_{P_+}$，$S=K^{-1}$。块消去给
$$
  x_{P_+}=y+h x_-,\qquad S x_-=t-k,\qquad
  S=D+\operatorname{diag}(C^T\mathbf1)-C^T h .
$$
同样 $G_{P_+,N}=hK$，$G_{P_+,P_+}=H+hKh^T$。记 $h_p$ 为 $h$ 第 $p$ 行的转置。由 $y_p\ge H_{pp}$ 及 (MS3)，
$$
 y_p\le 2y_p-H_{pp}
     \le (e_i-h_p)^TK(e_i-h_p)+2(e_i-h_p)^Tx_- .
$$
乘 $C_{pi}$ 对所有 $p,i$ 求和。左边是 $\mathbf1^Tt$。右边第一项用
$$
 \sum_{p,i}C_{pi}(e_i-h_p)(e_i-h_p)^T
          =S-D-h^TAh,
$$
直接展开并用 $L_{P_+,P_+}h=C$ 可得。因此贡献 $|N|-\operatorname{tr}(K(D+h^TAh))$。第二项用
$$
 \sum_{p,i} C_{pi}(e_i-h_p)=h^Tg_+,\qquad S\mathbf1=g_-+h^Tg_+.
$$
于是
$$
    \mathbf1^Tk+g_-^T x_-+g_+^Th x_-=\mathbf1^Tt
         \le |N|-\operatorname{tr}(K(D+h^TAh))+2g_+^Th x_- .
$$
这就是 (MS4)。论证中只对同度及升一度的整数源取比较，未在最优整数分配中假设非负性，并不排除固定模最优分配中出现负度。

若至多一处负度，则每个负度点的 $x_i$ 由 (MS4) 严格正。将零度点也放回，取所有零点处的磁场值向量 $x^{\rm all}$。若有非正最小值，在相应指标 $i$ 处 $d_i\ge0$。然而 $L^{\rm all}x^{\rm all}=d$，由正行和和严格负非对角元，该分量必为负，除非全向量恒为零，后者与正总度矛盾。用最小延拓及强极值原理即得全平面 $B>0$。


### MS3　直接排除非正磁场的一个耦合区间

**定量结论。** 在 JZ5 的幂次选取中，若 $1< p\le1+1/2000$，$1< s=s_p\le34/5$，则每个零点的 $B>10^{-4}$，因而全平面 $B>0$。若这些参数趋于一个极限且按 JZ6 抽取非真空的光滑极限，至少有 $B\ge0$。这里不据此断定整个耦合区间不存在例外，因为 JZ5 是选择特殊参数和度数的论证。以下直接对极小者证明，不需先行识别零点阶数。

#### 两个 Bochner 界

写 $\sigma=|P|^2,\ T=1-\sigma,\ u=T/2,\ K_0=|D_A P|^2$，$J=2\Im(\overline{D_1P}D_2P)$，$j=\Im(\bar P DP)$。有
$$
       K_0\le\tfrac{3s}2 T,\qquad
       K_0\le \tfrac{s+1+\sigma}2 T+2B^2\quad (s\ge3/2).            \tag{MS5}
$$
确由 JA 的协变交换公式，
$$
 \begin{aligned}
  \Delta K_0/2 &= |D^2P|^2-su K_0+s|\nabla u|^2+|j|^2-2BJ,\\
  \Delta B^2/2 &= |j|^2+\sigma B^2-BJ,\qquad
  \Delta \sigma/2=K_0-su\sigma .
 \end{aligned}
$$
由 JU2 的 $|B|\le s/2$、$|J|\le K_0$ 得
$\Delta (K_0-3sT/2)/2\ge(s\sigma/2)(K_0-3sT/2)$，故由无穷远极限零和最大原理得第一界。
对于
$$
            W=K_0-2B^2-\tfrac12(s+1+\sigma)T,
$$
用 $|D^2P|^2\ge (s^2u^2+B^2)\sigma/2$（对角和取迹，非对角取差）和 $|j|^2\le\sigma K_0$ 得
$$
     \Delta W/2\ge
        \tfrac{s\sigma}{2} W+\tfrac{s(s+2)}8 \sigma T^2
         +(s-\tfrac32)\sigma B^2+(s+2)|\nabla u|^2 .
$$
同理得第二界。以上无穷远极限亦由 JT4 的局部紧性和有限能直接得出。

#### 升一度的下界

取 $s\ge3/2$。在全平面积分 $B+\mathrm{curl}((2-\sigma)j)=BT^2+2TJ$，用 $B T^2\le B^2 T/4+T^3$ 及 (MS5) 第二式，得
$$
  2\pi n\le\int \big((s+2)T^2+\tfrac{17}4 T B^2\big)
            \le (2+33s/16)\int T^2 .
$$
末步由尺度恒等式。再由自对偶配方及
$\int(B-T/2)^2\ge(\sqrt s-1)^2\int T^2/4$ 得
$$
  E_s/(\pi n)\ge L(s):=1+\frac{s-\sqrt s}{2(2+33s/16)}
             \quad(s\ge3/2).                                        \tag{MS6}
$$
其余 $1< s<3/2$ 取 $L(s)=1$。$L$ 非减。这条界对任意度的有限能极小者都成立，故亦由 JA 分拆给出该参数所有正度下确界的同一单位度下界。

在 (JZ3) 取 $s=s_p,\ n=n_p,\ X=F_p(n)$。由凹性 $F_p(n+1)\le (1+1/n)X$，故
$$
 \begin{aligned}
   F_p(n+1)-F_p(n)
     &\ge \frac1{1+p(1+1/n)^{p-1}(n/X-1)}
       \ \ge\ \frac{X}{p2^{p-1}n},\\
   \alpha=\frac{I_{n+1}-I_n}{\pi}
     &\ge \frac{\gamma(s) X}{\pi n\, p2^{p-1}}
       \ \ge\ \frac{L(s)}{p2^{p-1}} .
 \end{aligned} \tag{MS7}
$$
这直接来自逆函数求导，不需 $n_p\to\infty$。所取 $p$ 范围有 $p2^{p-1}<1.001$。

#### 最低磁场零点的圆平均

令 $\varepsilon=10^{-4}$。设某零点处 $B\le\varepsilon$，在全部零点中选最低者，平移至零，记 $b=B(0)$。若 $b\le0$，则全平面 $B\ge b$，因为负最小只能在零点达到（穿孔平面临界点处 $\Delta B=\sigma B$）。用 (MS5) 第一式得
$$
           |\nabla B|^2=|j|^2\le3s\sigma T/2\le3s/8 .
$$
因此 $b\le0$ 时 $B^2\le b^2+3sr^2/8$，其余 $0< b\le\varepsilon$ 时 $B^2\le(1+1/\varepsilon)b^2+(1+\varepsilon)3sr^2/8$。合并得
$$
           B^2\le b^2+\varepsilon+(1+\varepsilon)3sr^2/8 .
$$

记 $\bar\sigma$ 为以此零点为心的圆平均。若 $s<3/2$，直接由 $\Delta\sigma\le 3s$ 得 $\bar\sigma\le 9 r^2/8$。若 $s\ge3/2$，用 (MS5) 第二式得
$$
        (\Delta+s)\sigma\le s+1-\sigma^2+4B^2
                    \le4c+\tfrac32(1+\varepsilon)sr^2,
 \qquad c=\tfrac{s+1}4+b^2+\varepsilon .
$$
置 $a=s(\tfrac32(1+\varepsilon)-c)_+/16$，则 $w=cr^2+ar^4$ 的 $(\Delta+s)w$ 至少为同一右端。在 $0\le r\le1/\sqrt c$ 上有 $\bar\sigma\le w$。确实 $J_0(\sqrt s r)>0$，由 $\sqrt s r\le2$ 及交错级数即得。将 $w-\bar\sigma$ 除以此解，用 Wronskian 求导知比值非减，在零起始值为零。更远处用 $\bar\sigma\le1$，故
$$
      \bar\sigma(r)\le\min(1,C_b r^2),\qquad
      C_b=c+a/c\quad(s\ge3/2).
$$
置 $c_0=(s+1)/4$。记
$$
     D(s)= c_0+\frac{s(3/2-c_0)_+}{16 c_0}\quad(s\ge3/2),
                 \qquad D(s)=9/8\quad(1< s<3/2).
$$
因 $s/c_0<4$，两段皆有 $\bar\sigma\le\min(1,(D(s)+b^2+2\varepsilon)r^2)$，且 $D$ 在 $s\ge3/2$ 上递增。

#### 单整数流插入

取 $R=9/5$，$A_0=a_0(r)\,d\theta$，$a_0=r^2/(r^2+R)$。试场为 $(P e^{i\theta},A+A_0)$，单位角奇性由 $P(0)=0$ 可去，度升一。交叉项为
$$
       \int j\cdot (d\theta-A_0)+B\,\mathrm{curl}\,A_0=2\pi b ,
$$
因 $j=-\nabla^\perp B$ 后径向积分是 $-[(1-a_0)B]_0^\infty$。于是
$$
 \alpha\le 2b+\int_0^\infty
                  \big\{a_0'^2+\bar\sigma(r)(1-a_0)^2\big\}\frac{dr}r
       \le 2b+Q(D(s)+b^2+2\varepsilon),\quad
 Q(t)=\frac{2}{3R}+\tfrac12\log(1+Rt).
$$
最后一式对 $\min(1,t r^2)$ 在 $r=t^{-1/2}$ 两侧直接积分。对实数 $b$，右端导数为 $2+b/(R^{-1}+D(s)+b^2+2\varepsilon)>0$。由 $b\le\varepsilon$ 及 $Q'\le 9/10$ 得 $\alpha< Q(D(s))+0.0004$。

列出数值界以便复核，区间端点取任一适用行。
$$
\begin{array}{c|cccc}
 s &(1,4]&[4,5]&[5,13/2]&[13/2,34/5]\\\hline
 Q(D(s))\text{ 上界}&0.974&1.025&1.109&1.124\\
 L(s)/1.001\text{ 下界}&0.999&1.096&1.111&1.127
\end{array}
$$
上行取右端、下行取左端，第一列用 $9/8< D(4)$ 和 $L\ge1$。上行的每个小数 $z$ 可用 $\sum_{k=0}^{10}(2z-4/(3R))^k/k!>1+R D(s)$ 验证。下行直接平方。均与 (MS7) 矛盾。故各零点 $B>\varepsilon$。由无穷远极限、负最小性质及穿孔平面强极值原理得全平面严格正。

#### JZ6 的局部极限

若 JZ6 所取极大点沿 $p\downarrow1$ 有 $s_p\le34/5$，则其中不取到分支的极限同样有 $B>0$，且每一零点有 $B>\varepsilon$。先由局部收敛得 $B\ge0$ 及 (MS5)，在 $s=3/2$ 若只从下方逼近，则在下面只用第一界和 $L=1$ 的估计。令 $h$ 为 (JZ5) 的常数。由 $X_p/n_p\to\rho$ 及 (MS6) 有 $h/\pi\ge L(s)$，仍在 $s=3/2$ 取 $L=1$。

若某一零点有 $0\le b\le\varepsilon$，该点的圆平均推导原样适用，因为 $B\ge0$ 且 $|\nabla B|\le\sqrt{3s/8}$。在 $s=3/2$ 可用 $\bar\sigma\le9r^2/8$。将上述 $a_0$ 改为 $1-\chi(r/M)(1-a_0)$，其中 $\chi$ 在 $[0,1]$ 等于一、在 $[2,\infty)$ 为零且光滑。在 $2M$ 外即为正一度规范。交叉项恰为 $2\pi b$，不需无穷远衰减。其余积分在 $M\to\infty$ 时收敛，因 $1-a_0=O(r^{-2})$、$a_0'=O(r^{-3})$。由 (JZ5)，用 $h/\pi$ 代替 $\alpha$ 仍得矛盾。

若在非零点处 $B=0$，穿孔区的强最小值原理及 $B$ 的局部解析性给 $B\equiv0$。由刚证的零点处下界，$f>0$。再由 $j=0$ 得 $\Delta f=-suf\le0$。平面上正超调和函数为常数（若某盘内拉普拉斯积分为负，远处圆均值至少按对数下降），与 $T(0)=\eta\in(0,1)$ 矛盾。

## MC　任意度的磁场符号与能量增量

在 (JT1) 任意耦合 $s>0$、任意正整数度 $n$ 下，有以下结论。

* 每个平面全类极小者都满足 $B>0$ 于整平面。固定 $s$ 的紧子区间时，全部这些解在零点处有共同的严格正下界。任意平移后的局部光滑极限若非真空，仍有 $B>0$。因而 (JZ5) 的半平面尾极限在全部中间区间均有严格正磁场。
* 无论是否取到，均有
$$
  \pi\,\frac{\sqrt{s^2+5s}-s}{10}\ \le\ I_n(s)-I_{n-1}(s)
                 \le\ I_1(s).                                        \tag{MC1}
$$
  若取到，左端还可替换为 $\pi\max B$，这里可用任何一个取到者。特别地，任意非零整数分拆若在次可加性取等，只能用正度。
* 在任意连通闭定向实解析 Riemann 曲面（度量亦实解析）上，允许全部酉联络，正度全局极小者也有 $B>0$，最小能量随正整数度严格增加。此处不要求连接的平坦分量固定。曲面上的定量结论见 MC4。

证明的输入是全类极小性。上面的符号结论不要求所有局部度非负，也不预设 $I_{n+1}\ge I_n$。它没有断定一般驻点的磁场符号。

### MC1　整数变分中最大自能的位置

使用 MS1 的固定模矩阵 $L,G$，只保留**局部度非零**的指标，总度 $n>0$。该构造及 MR1 在任意 $s>0$ 完全相同，只用局部解析性、有限能和极小性。令 $x_i=B(z_i),\ x=Gd,\ g=L\mathbf1>0$，$C_{ij}=-L_{ij}>0$（$i\ne j$）。只试同度源 $d-e_j+e_i$，得
$$
             2(x_j-x_i)\le G_{ii}+G_{jj}-2G_{ij}.                    \tag{MC2}
$$
置
$$
 M=\max_i G_{ii},\qquad w_j=2x_j-G_{jj},\qquad W=\max_j w_j.
$$
则
$$
 W\ge M,\qquad 2x_i\ge W-G_{ii}+2G_{ij_*}>0\quad(w_{j_*}=W),           \tag{MC3}
$$
且 $n\ge2$ 时 $W>M$。

先取任一 $G_{ii}=M$ 的指标。由 (MC2) 得 $x_j-x_i\le M-G_{ij}$ 对每个 $j$ 成立。必有 $x_i>-M$，否则所有 $x_j\le-G_{ij}<0$ 与 $g^T x=n$ 矛盾。于是
$$
 -d_i=\sum_{j\ne i} C_{ij}(x_j-x_i)-g_i x_i
       \le \sum_{j\ne i} C_{ij}(M-G_{ij})-g_i x_i
       =1-g_i(M+x_i)<1,
$$
最后等式用 $LG=1_{\rm mat}$，即恒等矩阵。因此 $d_i$ 为正整数。

按 $P=\{p:d_p>0\}$ 与 $N=\{j:d_j<0\}$ 分块，令
$$
   H=L_{PP}^{-1},\quad h=-H L_{PN},\quad y=Hd_P.
$$
由离散最小值原理 $H$ 的所有元素严格正，$h\ge0$ 且 $h\mathbf1=\mathbf1-Hg_P<\mathbf1$。空块之和取零。对任一 $p\in P$，
$$
   x_p=y_p+\sum_{j\in N} h_{pj} x_j,\qquad
   G_{pp}=H_{pp}+\sum_{j\in N} h_{pj}G_{jp},
        \qquad y_p\ge H_{pp}.
$$
末式在 $\sum_{p\in P}d_p\ge2$ 时严格。由 (MC2)，$2(G_{jp}-x_j)\le G_{jj}-w_p$。因此
$$
 \begin{split}
  G_{pp}
     &= w_p-2(y_p-H_{pp})+2\sum_{j\in N}h_{pj}(G_{jp}-x_j)\\
     &\le (1-\sum_{j\in N}h_{pj})w_p+\sum_{j\in N}h_{pj}G_{jj}
                                           -2(y_p-H_{pp}).
 \end{split}
$$
令 $p=i$ 为最大对角元指标，得 $w_i\ge M$，当 $n\ge2$ 时严格大于。这证明第一式，第二式直接用 (MC2)。由 MS1 的最小延拓（包括未规定取值的零度点），磁场处处正，且
$$
            0< B\le b:=\max_i x_i\le(W+M)/2\le W .                   \tag{MC4}
$$
确实对应于保留指标的最小延拓 $V_i$ 非负，在穿孔平面严格正，截断给上界；未保留点在全迹矩阵满足 $(L^{\rm all}x^{\rm all})_i=0$，由严格负非对角元和正行和，也有严格正值。这里不声称零度点的自能也不超过 $W$。

### MC2　增量和不混号分拆

用固定模整数源 $d-e_{j_*}$ 减一度，标量梯度中由模给出的部分和势能不变，角能与磁能之和减少 $\pi W$。若 $I_n$ 在此取到，故有
$$
          I_n-I_{n-1}\ge\pi W\ge\pi b .
$$
此处同一极小者的每个非零度零点还满足 $G_{ii}\le W\le I_1/\pi$，因次可加性始终给 (MC1) 右端。

给出适用于任意 $s>0$ 的 $b$ 下界。取 $T=1-|P|^2$，$\sigma=1-T$，$K_0=|D_A P|^2$，$J=2\Im(\overline{D_1P}D_2P)$。由 MS3 的 Bochner 等式、$|J|\le K_0$，令 $c=s/2+2b$，有
$$
 \frac12\Delta(K_0-cT)
 \ge (-sT/2-2b+c)K_0-csT\sigma/2
 =\frac{s\sigma}{2}(K_0-cT).
$$
有限能与局部正则性给无穷远处的零极限，故 $K_0\le cT$。用 MS3 的拓扑密度、(JA2) 及磁场正性，
$$
 2\pi n=\int (BT^2+2TJ)\le(s+5b)\int T^2
        =\frac{4(s+5b)}s\int B^2
        \le\frac{4(s+5b)}s\,b\cdot2\pi n .
$$
这里 $\int B=2\pi n$ 只需取越来越大的好圆并用 $B>0$ 与单调收敛。由所得二次不等式即得 (MC1) 左端。

对未取到情形，用 JT6 及次可加性反复分拆如 JA1。$s<1$ 时每个非零度分支能量下界改取 $\pi s$，由与 $s=1$ 直接比较即可，故仍为有限分拆。必有至少一个正度取到支，在这一支减一度，其余不动，再用次可加性即得 (MC1)。若某个取等分拆含负度，正度子和 $m>n$，正度项费用之和至少为 $I_m>I_n$，矛盾。故极小化序列在构成能量与度均相加的非零度极小者分解时不可能有混号分支。这没有排除一个取到者内部仍有负局部度。

### MC3　整平面极限的严格正性

设 $s_a$ 在 $(0,\infty)$ 的固定紧子区间，正度平面极小者的度任意变化。由 (MC4)、次可加性及单个固定度一试场，$b$ 一致有界。由 $|P|\le1$、上述 $K_0$ 界及局部规范椭圆估计，任意平移后可在局部光滑收敛意义下抽取极限。用下标 $a$ 表示近似解，无下标表示某个非真空极限；极限局部仍解析，满足同一方程，并对紧支扰动极小。这最后一点只需把同一局部规范下固定盘内的光滑紧支增量用在近似解上，再取极限。

先有 $B\ge0$，且 $B$ 不可能恒为零。若恒零，在平面上可取 $A=0$。由 $j=0$，标量若不恒为零，可乘常相位使其在一个盘上为实，再由解析性得处处为实。若恒为零也属于实值情形。对紧支实函数 $\chi$ 用 $P+i t\chi$ 作二次变分，得
$$
                  \int |\nabla\chi|^2\ge \frac s2\int T\chi^2 .
$$
令 $\chi$ 在固定盘内为一，在至半径 $R$ 间按对数线性地降为零，右端的盘内项不变，左端趋零（该测试可由光滑逼近得到）。因此 $T=0$，只能是真空。

若非零标量点上有 $B=0$，由穿孔区方程的强极小原理和解析延拓也得 $B\equiv0$。若某零点处 $B=0$，则这个标量零点是孤立的。确实按 MR1 的局部分析，非孤立必有解析零弧，沿弧有 $\nabla B=0$，故 $B=0$。在光滑弧段上取弧长、法向距离坐标 $(y,t)$。缩短弧段使 $|P|^2=t^{2k}a(y,t)$ 且 $a>0$ 解析，$k\ge1$，再写 $B=t^l q(y,t)$，$q(y,0)\ne0$，$l$ 为正偶数。这样的子弧由解析性及两函数不恒零得到。将其代入
$$
      \Delta B-\nabla\log |P|^2\cdot\nabla B=|P|^2 B ,
$$
取 $t^{l-2}$ 系数得 $l(l-1-2k)q(y,0)=0$，不可能。故可设原点是孤立零点且 $B(0)=0$。沿 MR1–2 的首谐波及退化零点分析，局部度 $d_*<0$。这里只用磁场局部极小和零点孤立。

取小固定盘，以原点为唯一极限零点，且外圈一固定环带也无极限零点。对近似解，仍只保留非零度点。盘内指标集 $S_a$ 非空，$\sum_{i\in S_a}d_i=d_*$，各点一致趋于原点，$x_i=o(1)$ 在该集一致成立。以下矩阵随 $a$ 变化，略去下标。令 $i_0\in S_a$。由 (MC3)–(MC4) 及 $W\le I_1(s_a)/\pi$，
$$
   c_0\le M\le C_0,\qquad  G_{ii}=M+o(1)\quad (i\in S_a),              \tag{MC5}
$$
其中只需对充分大的 $a$ 成立。事实上 $W-G_{ii}\le 2x_i$，且 $W\ge b$ 在 MC2 已给出共同正下界。

接下来三条控制均与盘内点数无关。


1. $\sum_{i\in S_a}g_i+\sum_{i\in S_a,j\notin S_a} C_{ij}\le C$。左端为 $V_S=\sum_{i\in S_a}V_i$ 的 $X$ 范数平方。用在盘内为一、在外围无零环带中变为零的固定截断试探即得，因为该环带的 $|P_a|$ 有共同正下界。
2. $\sum_{i\in S_a}g_i\ge c>0$。由 $|P_a|\le C r$（$r$ 从任一零点起算）及 MS1 的径向论证，在每个零点 $z$ 有
$$
  \operatorname{avg}_{D_r(z)} |v-v(z)|\le C r\|v\|_X .
$$
此式先沿射线取绝对值，用带权 Cauchy 再取角平均和半径平均，最后由稠密性延拓。对 $V_S$ 在 $z_{i_0}$ 使用，取小固定半径得盘平均至少 $1/2$。由 $V_S\ge0$ 及 $2\pi\sum_{i\in S_a}g_i=\int V_S$ 得证。
3. $G_{i i_0}=M+o(1)$ 在 $i\in S_a$ 一致成立。对 (MS1) 中源为 $e_{i_0}$ 的解 $v$ 用同一平均界，其范数为 $\sqrt{G_{i_0i_0}}$。两中心距离为 $\delta>0$ 时取半径 $2\delta$，在两盘公共部分平均，得点值差为 $O(\delta)$，再用 (MC5)。

由 $G$ 正定，$G_{j i_0}\le M$。在跨界对 $i\in S_a,\ j\notin S_a$ 上，(MC2) 取 $i_0$ 与 $j$ 得
$$
      x_j-x_i\le M-G_{j i_0}+o(1)
                  \le G_{i i_0}-G_{j i_0}+o(1)
$$
且误差一致。因此对 $Lx=d$ 在盘内求和，盘内边相消，利用 $x_i\ge0$、第一条及 $L G e_{i_0}=e_{i_0}$ 得
$$
 1\le-d_*\le\sum_{i\in S_a,j\notin S_a} C_{ij}
                  (G_{i i_0}-G_{j i_0})+o(1)
      =1-\sum_{i\in S_a}g_i G_{i i_0}+o(1)<1
$$
于充分大的 $a$，末步由第二、三条及 (MC5)。矛盾证明极限处处 $B>0$。若一列极小者有任意标量零点处的磁场趋零，把该零点移至原点抽取极限，即得非真空极限中 $B(0)=0$ 的矛盾。因此零点磁场有一致正下界。更一般地，固定任意 $\eta>0$，在 $\{T\ge\eta\}$ 上有这样的下界。对 $s>1$ 再用 MR3 与 MR5 末段，还得到整平面上对所有度数共同的 $B\ge cT$。

### MC4　闭曲面和可变平坦部分

设 $(\Sigma,g_\Sigma)$ 为上述连通闭曲面，固定度 $n>0$ 的 Hermitian 线丛，能量按 JS1 取全截面与全酉联络。记下确界 $I_n^\Sigma$。存在光滑极小者。具体地，先截模，取参考光滑联络，将联络差的一形式作 Hodge 分解，用实值规范除去恰当部分，再用圆值规范使调和部分落在周期格的有界基本域（周期为 $2\pi\mathbb Z$ 的闭一形式可直接取积分的指数）。余恰当部分由曲率的 $L^2$ 界控制其 $H^1$ 范数。截模给截面的 $H^1$ 界，弱紧性及各有限 $L^p$ 强收敛给极小者。局部解析性和模的控制同 JS1。

若为正常态 $P\equiv0$，磁场为常数 $2\pi n/|\Sigma|$，以度 $n-1$ 的常曲率正常态试探给
$$
   I_n^\Sigma-I_{n-1}^\Sigma\ge \frac{2\pi^2(2n-1)}{|\Sigma|}.
$$
这样的联络由参考联络加一个一形式得到，因为目标曲率与原曲率的差积分为零。

非正常态至少有一个标量零点。由 MR1，若有零弧，则紧零图的每个顶点是偶度，必有一条简单闭圈，可为分段解析，不要求其分离曲面。沿此圈切开，把原线丛的两岸粘贴乘以常数 $-1$，截面在割开部分不变。等价地，张量一个平坦线丛。具体可在各小盘给割线两侧指定相反的常号；避开割线的盘只取正号。重叠处常号之比穿过割线不变，故延拓为局部常值的 $\{\pm1\}$ 转移函数，给出该平坦线丛及其扁平联络。角点只要小盘中选定闭圈是一条简单弧即可。新截面在各盘上等于原截面乘所选常号，因割线处迹为零仍属 $H^1$，联络局部形式不变，度数和能量不变。同度线丛酉同构，因此这仍是极小者。但在一处光滑边，原截面与新截面在相同局部 Coulomb 规范下解析，一侧相同而另一侧相反，不可能。由此零集有限。

此时 MS1 原样适用，改用面积元和度量梯度，$g_i=(2\pi)^{-1}\int_\Sigma V_i>0$ 直接用常数测试。补充整数源构造中的周期细节。令 $m$ 为新整源，$U$ 为 (MS1) 的解，$v=-f^{-2}*dU$，在穿孔曲面有 $dv=-U\,d{\rm vol}$，且 $\int_\Sigma U=2\pi\sum_i m_i$。先取度 $\sum m_i$ 线丛上曲率为 $U\,d{\rm vol}$ 的联络 $A'$，由 Hodge 分解可取局部 $H^1$ 且离开零点光滑。穿孔曲面上的联络 $A'+v$ 平坦，每个小圈用光滑局部标架，由 (MS1) 及 Stokes 公式得环量为 $2\pi m_i$（未保留点取零）。故剩余的圆值完整平行移动由闭曲面 $H_1(\Sigma;\mathbb Z)$ 上的特征给出。该群为自由阿贝尔群，在其一组基上选相角的实值提升，取相反周期的光滑闭一形式加到 $A'$，即可消去所有剩余平行移动。于是有单位平行截面，乘 $f$ 后得到所需试场。点可去性及角能、磁能计算同 MS1。对于原联络，其磁场由场方程仍是原源 $d$ 的解。所有使用的星号取 $*dx=dy$ 的正向约定。

MC1 的整数论证因而成立，特别地 $B>0$，且同一极小者给
$$
    I_n^\Sigma-I_{n-1}^\Sigma \ge \pi\max B
                     \ge \frac{2\pi^2 n}{|\Sigma|}.
$$
正常态亦满足此界。因此闭曲面的全部正度都有该严格增量，证明没有用到平面上的尺度恒等式。

## MG　二型全局极小者的磁场超水平集连通

设闭集 $K\Subset(1,\infty)$。取平面 (JT1) 任一 $s\in K$、正度 $n$ 的全类极小者。存在只依赖 $K$ 的 $t_*>0$，使
$$
                   \{x:B(x)>t\}\quad\text{在 }0< t\le t_*
                   \text{ 时非空且连通}.                              \tag{MG1}
$$
度数、连通性尺度内的涡旋个数和形状均不受限制。关键是对非线性尾场作两份精确比较，直接将全部切割损失估为正磁交互的任意小比例。这样不需要为每个核的尾误差求和。除 JT1、JA1、MR1 及局部光滑紧性外，以下使用 MC 的严格正性、其极限版本、(JU2) 和 (WC1) 的局部方程。作为推论，二型紧耦合区间上的极小者在有界度时模平移强紧，在度数趋无穷时所有平移极限或为真空或有至少线性发散的能量。

### MG1　统一小磁场估计

记 $f=|P|,\ k=1-f,\ T=1-f^2$，取 JU2 的 $S=\{T\ge\eta\}$，$d(x)=\operatorname{dist}(x,S)$。由 MC3 或同样的局部紧性反证，对每个固定 $R>0$，在 $d\le R$ 有共同的 $B\ge c_R>0$。由 (JU2) 和 (WC1)，选定
$$
          1<\lambda<\mu<\min(\sqrt{\min K},2\kappa),\qquad
                          \kappa=9/10 ,
$$
有 $T\le C e^{-\mu d}$。确 $(-\Delta+s)T$ 为 $O(e^{-2\kappa d})$，与正核卷积，使用 $d(y)\ge d(x)-|x-y|$ 即得。另一方面 $B\ge c_\lambda K_0(\lambda d)$ 在充分远离 $S$ 时成立。固定 $z\in S$，以小常数乘 $K_0(\lambda|x-z|)$ 在 $d\ge R_\lambda$ 上作 $\Delta-2\nabla\log f\cdot\nabla-f^2$ 的下障碍，因为 $\lambda>1$，漂移系数由 (JU2) 一致趋零，且在 $d=R_\lambda$ 有共同正下界。与 $B$ 比较后取最近 $z$ 即可。此处 $K_0$ 表示修正 Bessel 函数。

故存在 $\delta>0,t_0>0$，在 $0< B\le t_0$ 上有一致估计
$$
  k\le C B^{1+\delta},\qquad k\le 1/20,\qquad |\nabla B|\le C B,
                        \qquad \Delta B\ge B/2 .                      \tag{MG2}
$$
第一式由 $\lambda(1+\delta)<\mu$，第三式由正解的 Harnack 和内估计，末式由上述无源区方程，缩小 $t_0$ 后成立。并取 $t_0<\inf_S B$，由本节开头的一致下界可行。

### MG2　磁场的线性分拆

若 (MG1) 失败，取任意充分小的失效水平 $t$，需处理的只有不连通，因为 $S$ 非空且其上有统一正下界。取 $B$ 的正则值 $\tau\in(4t,5t)$，令
$$
 D=\{B>\tau\}, \qquad \Omega=\{B<\tau\},\qquad \Gamma=\{B=\tau\}.
$$
取 $5t< t_0$。每一 $\{B>t\}$ 分支都包含 $D$ 的点，因为 $B$ 在该分支有内部最大值，(MG2) 禁止它不超过 $t_0$。将 $\{B>t\}$ 的各分支染作两色，使两色都出现，$D_i,\Gamma_i$ 为 $D,\Gamma$ 的相应部分，$i=1,2$。$\Gamma$ 是紧光滑一维流形，只有有限多条圈。每个 $\Gamma$ 上的点有唯一的颜色，且 $D,\Omega$ 各有有限多个分支。

写 $a=f^{-2}$ 于 $\overline\Omega$，$\nu$ 为 $\Omega$ 的外法向，$g=a\partial_\nu B>0$ 于 $\Gamma$。在整个 $\Omega$ 上取
$$
 \mathcal L=-\operatorname{div}(a\nabla)+1,\qquad
 \mathcal L B_i=0,\qquad a\partial_\nu B_i=g_i=\mathbf1_{\Gamma_i}g.
$$
由带质量的 $H^1$ 变分问题，存在唯一解，光滑至边界。负部测试及唯一性给 $B_i\ge0,\ B_1+B_2=B$。定义
$$
 C_*=\int_{\Gamma_1} g B_2
       =\int_{\Gamma_2} g B_1
       =\int_\Omega(B_1 B_2+a\nabla B_1\cdot\nabla B_2)>0 .           \tag{MG3}
$$
等式由弱形式。至少有一个 $\Omega$ 分支的边界同时接触两色，否则按边界颜色将其余区域同染，得到平面非平凡的开闭分割。两解在这个分支上由强极小原理及边界点引理严格正，故积分严格正。此处不要求 $\Omega$ 本身连通。

令 $\chi=B_1/B$，则 $0\le\chi\le1$ 且
$$
                    \int_\Omega a B^2|\nabla\chi|^2\le C_* .         \tag{MG4}
$$
确实 $\operatorname{div}(a B^2\nabla\chi)=0$，边界通量为 $Bg_1-B_1 g$。乘 $\chi$ 积分得边界贡献 $\int_{\Gamma_1}\chi gB_2-\int_{\Gamma_2}\chi gB_1\le C_*$。在无穷远可先截断，因 $B\nabla\chi=\nabla B_1-\chi\nabla B$ 平方可积，误差趋零。

还需两个加权估计。对每个固定 $p>1$，$i\ne j$，令 $U_i$ 是 $\Omega$ 内满足 $B>\tau/2$ 且颜色为 $i$ 的部分，则
$$
 \int_\Omega B_i^p B_j\le C_p\tau^{p-1} C_*,
 \qquad
 \int_{U_i} B^p B_j\le C_p\tau^{p-1} C_* .                            \tag{MG5}
$$
对第一式，用 $F=B_i^p$，有 $\mathcal L F\le -(p-1) B_i^p$。乘 $B_j$ 积分，由 $a\partial_\nu F\le p\tau^{p-1}g_i$、$Fg_j\ge0$ 得证。此不等式也可直接用消去交叉梯度的弱测试，或先用凸函数 $(B_i+\epsilon)^p-\epsilon^p$，令 $\epsilon\downarrow0$。第二式取 $F=(B-\tau/4)_+^p$，只在颜色 $i$ 的区域保留，其余置零。因 $t<\tau/4$，置零处不会产生额外边界项。仍有 $a\partial_\nu F\le p\tau^{p-1}g_i$，且
$$
 -\mathcal L F\ge (p-1)B(B-\tau/4)_+^{p-1}
$$
于所保留部分，在 $U_i$ 支配常数倍的 $B^p$。同法得证。此处正部幂可用导数非负的光滑凸逼近，截点处一阶导数连续。两式都不需以两群间距或切口总长度控制误差。


### MG3　将标量损失控制在同一个交互量之内

取 $0\le\theta\le1$ 光滑，在 $B\le\tau/2$ 为零，$B\ge3\tau/4$ 为一，$|\theta'(B)|\le C/\tau$。置
$$
 \psi=(1-\theta(B))\chi+\theta(B)\mathbf1_{\text{颜色为一}},
 \qquad \rho_1=\frac{\psi^2}{\psi^2+(1-\psi)^2},\qquad
 \rho_2=1-\rho_1,\qquad k_i=\rho_i k,\qquad f_i=1-k_i.
$$
颜色指示函数只在 $\theta>0$ 使用，故 $\psi$ 光滑。其在 $\Gamma_1$ 附近恰为一，在 $\Gamma_2$ 附近恰为零。记 $\chi_i=B_i/B$。由 (MG2) 得
$$
  |\nabla\psi|^2\le C\left(|\nabla\chi|^2+
               \mathbf1_{U_1}\chi_2^2+\mathbf1_{U_2}\chi_1^2\right),
 \qquad
  \int_\Omega k^2|\nabla\psi|^2\le C\tau^{2\delta} C_* .              \tag{MG6}
$$
末式在第一项用 (MG4)，其余用 $B^{2+2\delta}\chi_j^2\le B^{1+2\delta} B_j$ 及 (MG5)。

对标量梯度有
$$
       \sum_i|\nabla k_i|^2-|\nabla k|^2\le C k^2|\nabla\psi|^2.
$$
展开左端，含 $|\nabla k|^2$ 项系数为 $-2\rho_1\rho_2$，混合项为 $2k(\rho_1-\rho_2)\nabla k\cdot\nabla\rho_1$。用 $|\nabla\rho_1|^2\le C\rho_1\rho_2|\nabla\psi|^2$ 即得，包括 $\rho_i=0$ 的端点。势能因 $(2k-k^2)^2$ 在此小区间凸且在零消失，故两份之和不超过原值。

对角向速度置 $v_i=-a\nabla^\perp B_i$。比较原模 $f$ 与 $f_i$ 时有
$$
   \sum_i\int_\Omega (f_i^2-f^2)|v_i|^2
                            \le C\tau^{1+\delta} C_* .                \tag{MG7}
$$
事实上 $0\le f_i^2-f^2\le 2k(1-\rho_i)$，且
$$
   |\nabla B_i|^2\le C(B^2|\nabla\chi|^2+B_i^2).
$$
第一项用 (MG4)。对第二项，在 $U_j$ 上 $j\ne i$，直接用 $k B_i^2\le C B^{2+\delta}B_i$ 及 (MG5)。在其余部分，$\psi$ 只可能向颜色 $i$ 的端点偏移，故 $1-\rho_i\le C\chi_j^2$。于是
$$
 k(1-\rho_i) B_i^2\le C B^{1+\delta} B_i B_j
               \le C'(B_i^{2+\delta} B_j+B_j^{2+\delta}B_i).
$$
再用 (MG5) 得证。

### MG4　两份全平面试场

在 $\Omega$ 内用模 $f_i$、速度 $v_i$，磁场为 $-\operatorname{curl}v_i=B_i$。各份在自己的 $D_i$ 保留原场，在另一色的 $D_j$ 用真空。以下说明这三块可以实际实现。由于所有零点都在 $D$，记
$$
              \zeta_i(x)=\prod_{z\in D_i,\ P(z)=0}
                         \left(\frac{x-z}{|x-z|}\right)^{d_z}.
$$
可先用一个全平面光滑规范使 $P/f=\zeta_1\zeta_2$ 在 $\overline\Omega$ 及切口邻域成立。确实去除全部零点后，原相位与此积之比沿每个小圈度为零，可取全局实提升，在各零点小盘内截断提升即可。

在 $D_i$ 用 $\bar\zeta_j$ 对原场作规范变换。在 $\Omega$ 取 $(f_i\zeta_i,\xi_i-v_i)$，其中 $\xi_i=\Im(\bar\zeta_i\,d\zeta_i)$，在 $D_j$ 取 $(\zeta_i,\xi_i)$。模与相位迹一致。记 $\tau_\Gamma=\nu^\perp$，则 $-v_i\cdot\tau_\Gamma=g_i$，在自己的边界与原速度的相应分量相同，在另一色的边界为零。故联络切向迹也匹配，旋度无界面测度，试场属于 JT1 弱类。两场总度相加为 $n$，各自的度不需预先知道符号。

在原模下，
$$
 \frac12\int_\Omega (B^2+f^2|v|^2)
  -\frac12\sum_i\int_\Omega (B_i^2+f^2|v_i|^2)= C_* ,
$$
因为 $v=-a\nabla^\perp B$。合并 (MG6)–(MG7) 及标量估计，原能量减两场总能量至少为
$$
                (1-C\tau^{2\delta}-C\tau^{1+\delta}) C_* >0
$$
于充分小的 $t$。这与次可加性和全类极小性矛盾，证明 (MG1)。

### MG5　核链、紧性和无限能极限

取固定小的 $t\le t_*$，由 MC3、(JU2) 及 (MG1)，有某一固定 $R$ 使
$$
          S\subset\{B>t\}\subset\{x:\operatorname{dist}(x,S)< R\}.
$$
任意两个 $S$ 中点可由 $\{B>t\}$ 内路径相连，沿路径细分并取距路径小于 $R$ 的 $S$ 点，得到步长至多 $2R+1$ 的有限链。对每个 $z\in S$ 及每个 $L\ge1$，只要 $S$ 有点距 $z$ 至少 $L$，即有
$$
                   E_s(U;D_L(z))\ge c_K L .                          \tag{MG8}
$$
确由一致导数界，$S$ 中每点的小固定盘内势能有共同正下界。沿链每跨过宽 $4R+4$ 的距离带保留其中偏内的第一个点，所得小盘两两不交，忽略最后一带；有界小 $L$ 直接用起点。

反向，由 (JU2)、一致局部能量界及拓扑下界 $\pi n$，若 $S\subset D_L(z)$ 则 $n\le C_K(1+L)^2$。故当度数有界时，(MG8) 和次可加上界给 $S$ 直径有界，平移任一零点到原点，由 (JU2) 和局部紧性即得能量无逃逸、度不变的强局部光滑子列，极限为同度极小者。若 $n\to\infty$，则直径趋无穷。任一非真空平移极限的原点到相应 $S$ 的距离必有界，否则由 (JU2) 得真空。因此可取 $z_a\in S$ 在平移后有有限极限 $z$。对每个固定 $L\ge1$ 用 (MG8) 再取局部极限，得极限解同样有 $E_s(U;D_L(z))\ge c_K L$。这证明所述强紧与无限能二分。

## DE　大耦合下整平面精确增量极小者的分类

采用 (JT1) 记号，$s>1$，$\gamma(s)=I_1(s)$，$E_s(U;D)$ 为局部能量。设光滑整平面场 $U=(P,A)$ 有下述性质。任意有界区域内可作改动，区域外允许任意度 $k\in\mathbb Z$ 的圆值规范，改动后能量之差满足
$$
                    \Delta E_s\ge k\gamma(s).                         \tag{DE1}
$$
差值只在包含改动的一个大盘内计算。则存在绝对 $s_*$，当 $s>s_*$ 时这样的场只有真空和正单核，均按平移及规范理解。无需预设总能量有限、场在无穷远衰减或磁场同号，甚至可去掉标量有界的假设。反向由 JH 的 $I_m=|m|\gamma(s)$ 直接得 (DE1)。

下文以已对全体度数证明的 JL 和 JH 为输入，尤其需要 JH 的同一尾区间。先固定 $s$ 作大窗极限，然后才沿反例列令 $s\to\infty$。

### 1　自动局部界

由 $k=0$ 得 Euler 方程。令 $T=1-|P|^2,\ j=\Im\bar P D_AP,\ B=\operatorname{curl}A$，则
$$
   -\Delta_A P=sTP/2,\quad j=-\nabla^\perp B,\quad
   (-\Delta+s)T=sT^2+2|D_AP|^2 .
$$
即使先不假设 $|P|\le1$，在 $u=|P|^2-1>0$ 处有 $\Delta u\ge su^2$。在任意半径 $R$ 的盘内与 $24R^2/[s(R^2-r^2)^2]$ 比较，此函数爆破于边界且满足反向不等式，令 $R\to\infty$ 得 $|P|\le1$。

在任一定半径盘内用截断乘 $P$ 测试第一式得 $\int |D_AP|^2\le C_s$。因 $|\nabla B|\le|D_AP|$，在以任一点为中心的 $D_3$ 内，写 $b=\operatorname{avg}_{D_3} B$，则 $\|B-b\|_{H^1(D_3)}\le C_s$。用局部规范使
$$
          A=b x^\perp/2+A_0,\qquad \|A_0\|_{H^1(D_3)}\le C_s ,
$$
例如用 $B-b$ 的零 Dirichlet 势恢复 $A_0$。取 $1< r<2$ 使圈上 $\int (|A_0|^2+|D_AP|^2)\,ds\le C_s$，取整数 $|k+br^2/2|\le1/2$。在圈外施以 $e^{ik\theta}$ 后，圈上联络切迹的 $L^2$ 范数及标量的 $H^1$ 范数均至多 $C_s$。将该标量迹和联络切迹沿射线乘光滑径向截断至 $r/2$ 以内为零，联络用角向一形式且径向分量取零。旋度只需角向系数的径向导数，故填盘耗能至多 $C_s$。标量迹、联络切迹相接，可用此比较。由此
$$
       c b^2-C_s\le E_s(U;D_r)\le C_s+|k|\gamma(s)
                                           \le C_s(1+|b|).
$$
故均值有界，局部 Coulomb 规范下对标量及联络方程作内估计，得 $B$ 和一切协变导数一致有界，常数可依赖 $s$。上述切迹拼接及后文的分片场若只允许光滑改动，可在固定紧环带内将标量按 $H^1$、联络按 $L^2$ 及旋度 $L^2$ 逼近。对整个分片场用卷积后以固定截断粘回环带两侧原光滑场即得，切向迹相等保证旋度无界面项，标量一致有界保证乘积收敛。局部规范若需返回原规范，可先在计算盘上取实提升并延至更大盘截断。

还可取如下相对界，记 $e_s$ 为能量密度。在任意单位盘有
$$
 \sum_{j=0}^l\sup_{D_1}
   (|\nabla^j T|+|\nabla^j B|+|D_A^{j+1}P|)
       \le C_{s,l}\left(\int_{D_4} e_s\right)^{1/2}.                 \tag{DE2}
$$
确在局部 Coulomb 规范由 $B$ 恢复联络，$\|A\|_{H^1}\le C\|B\|_2$，减去均值后 $P$ 的 $H^1$ 范数也受右端控制。用 $-\Delta A=j$ 和标量方程作内估计，每项乘积中保留 $A,\nabla P,T$ 中至少一个受右端控制的因子，其他因子用前述统一光滑界。对 $T$ 亦可直接用其方程。逐阶内估计和嵌入给 (DE2)。

### 2　任意圆上的双向封口

对 $R>20$，令 $H_R=\int_{||x|-R|<10} e_s$。存在圈上圆值函数 $\psi$，记其度为 $m$。它同时给出以下两个封口。

* 保留 $D_R$ 内的场，在外侧单位宽内接至相位 $\psi$ 的真空，得光滑有限能场 $U_R$，度 $m$。
* 在 $D_R$ 外施以该相位的逆规范，内侧单位宽接至常真空，得原场的一次 $k=-m$ 改动。

两次封口在各自的单位宽内耗能至多 $C_s H_R$。并且第一种封口中 (DE2) 左端各量在封口环带内的平方积分至多 $C_{s,l} H_R$。这里相位在径向可有光滑延拓。

具体令 $y$ 为原圈弧长，$t=r-R$，取长度介于一与二的等分弧。若一弧上有 $|P|\le1/2$ 的点，标为坏弧。由一致导数界，每一坏弧旁有固定小盘贡献至少 $c_s$ 的能量，重叠有界，坏弧总数至多 $C_s H_R$。将坏弧各连通段两端沿相邻好弧各加宽 $1/4$。在这些段之外取 $\psi=P/|P|$。在每个加宽段内规定实相位导数为 $A_y+\beta$，其中 $\beta$ 在两端接原 $j_y/|P|^2$，并在所加宽度内光滑截至零。在段内原坏弧上加一个积分为一的固定光滑鼓包乘以绝对值至多 $\pi$ 的常数，使两端相位相接模 $2\pi$。若全圈坏，仅需用一个鼓包将积分调为 $2\pi$ 的整数倍。若全圈好，直接用原相位。

沿径向作 $A$ 的平行延拓 $\psi$。在此规范写
$$
         p=\bar\psi P,\qquad \alpha=A-\Im(\bar\psi\,d\psi),
 \qquad \alpha_t=0,\qquad \partial_t\alpha_y=(1+t/R)B .
$$
在 $t=0$ 的未加宽好段 $p=|P|$，$\alpha_y=-j_y/|P|^2$，故 $p-1,\alpha_y$ 及任意固定阶切向导数有 (DE2) 型界。在加宽段上同样各量有 $C_{s,l}$ 界，因为 $\alpha_y=-\beta$，而 $p$ 的导数由协变导数及 $\alpha_y$ 控制。积分径向方程及 $\partial_t p=\bar\psi D_rP$，在 $|t|\le1$ 内 $p-1,\alpha_y$ 及固定阶导数的平方积分至多 $C_{s,l}H_R$，用单位弧邻域的有界重叠。取一个在接缝旁为一、至单位宽末端已为零的光滑截断 $\chi$，令
$$
               (p,\alpha)\longmapsto (1+\chi(p-1),\chi\alpha).
$$
在第一种封口恢复 $\psi$，第二种直接用此规范。平行延拓可在整个外部继续。模不超过一，所称费用及导数估计成立。由 (DE1) 与第一种场的度得到
$$
     I_m(s)\le E_s(U_R)\le E_s(U;D_R)+C_sH_R
                                \le m\gamma(s)+C_s H_R .             \tag{DE3}
$$
费用中没有独立于边带能量的周长项。

若总能量有限，$H_R\to0$，(DE2) 给 $T\to0$，故所有大圈均好，$m$ 为同一整数。由 JH 和 (DE3)，原场能量等于 $m\gamma(s)$，且 $m\ge0$。零度得真空，正度由 JH 必为一，再用 [Mu1] 即得。余下只考虑无限能。


### 3　厚边带大窗与两种导数

固定 $s$ 于 JH 尾区间内。记 $N(L)=E_s(U;D_L)$，有 $N(L)\to\infty$，$N(L)\le C_s L^2$。取任意大的 $L$ 使 $N(4L)\le32N(L)$，否则迭代矛盾。设
$$
                N=N(L),\qquad W=L N^{-1/4}\ge c_s\sqrt L .
$$
由平均有 $R\in[L,2L]$ 使
$$
         \int_{||x|-R|<4W} e_s\le C N^{3/4}.                       \tag{DE4}
$$
用上节封口。由 (DE3) 得 $m>0$ 且 $n:=m\asymp_s N$。故
$$
  E_s(U_R)=n\gamma(s)+o_s(n),\qquad
                      N\le E_s(U_R)\le 32N+o_s(N) .                 \tag{DE5}
$$
这里 $o_s$ 指先固定 $s$ 令 $L\to\infty$。下文 $\epsilon=s^{-1/2}$，用上标 $x,y$ 区分物理坐标和 $x=\epsilon y$ 拉回的一形式及场。

第一种变化来自耦合。固定 $0<\delta<1/2$，令 $t=(1\pm\delta)s$，取 $s$ 足够大。由 JH，$U_R$ 在 $t$ 的能量不低于 $n\gamma(t)$，且关于 $t$ 仿射。设 $e=E_s(U_R)/n-\gamma(s)\ge0$。用两侧割线得
$$
 \frac{\gamma((1+\delta)s)-\gamma(s)-e}{\delta}\le \frac{s}{8n}\int T_R^2\,dx\le\frac{\gamma(s)-\gamma((1-\delta)s)+e}{\delta} .
$$
先用 (DE5) 令 $L\to\infty$，再用 (JL1) 令 $s\to\infty$，两端分别趋于 $\frac{\pi}{2\delta}\log(1+\delta)$ 与 $-\frac{\pi}{2\delta}\log(1-\delta)$。令 $\delta\downarrow0$ 时均趋于 $\pi/2$。

第二种变化来自变尺度。令 $a=\tfrac12\int (B_R^x)^2 dx,\ b=\tfrac s8\int T_R^2 dx$。把整张 $U_R$ 在平面伸缩，动能不变，另外两项可以从 $a+b$ 降至 $2\sqrt{ab}$。由 (DE5) 得 $(\sqrt a-\sqrt b)^2=o_s(n)$。因此对任意趋于无穷的反例参数列，逐项把 $L$ 取得足够大可同时满足
$$
 \begin{split}
 &E_s(U_R)/n=\gamma(s)+o(1),\qquad n\to\infty,\quad W\to\infty,\\
 &\frac1n\int T_R^2\,dy\to4\pi,\qquad
       \frac1n\int\epsilon^{-2}(B_R^y)^2\,dy\to\pi .
 \end{split} \tag{DE6}
$$
可按一列趋零的固定割线步长依次提高参数阈值，再逐个参数取窗。以下一切只依赖固定 $s$ 的局部常数乘 $N^{3/4}/n$，及 $C_s(1+L)^j e^{-cW}$ 对固定 $c>0$、固定 $j$，均可预先取成 $o(1)$。例如在第 $i$ 项将本文所用有限多个局部常数以及 $1+s,\gamma(s)$ 的第 $i$ 次幂一并乘进去，再要求这些误差小于 $1/i$。不依赖稍后抽取的好格、最近邻距和中心位置。

### 4　截断场适用 JL 的理由

本节除说明外，全部量取 $U_R$ 在 $y$ 坐标下的值，略去下标和上标。只需把 JL 的结论用到 (JH1)。有限窗内封口使场不再处处驻定，以下逐项说明替换。

**一致积分界。** 在原场上使用 JA2 的截断计算，截断在 $D_{R-1}$ 为一、$D_R$ 外为零，仍用物理坐标计算。记 $X,Y,Z$ 如 JA2。由 (DE6) 有 $\|\chi\Delta_A P\|_2\le C\sqrt{sn}$，$\|\chi B\|_2\le C\sqrt n$，而 $Z^2=o(n)$ 由 (DE4)。于是 $X+Y\le C\sqrt{sn}$，其中只需用 $2\int\chi^2|B||DP|^2\le2\|\chi B\|_2 Y$，无需在原无限能场调用 (JA2)。以 $\chi^2T$ 测试 $T$ 的方程得 $\int\chi^2|\nabla T|^2\le C n$。余下内侧一层和封口层用 (DE2) 及封口估计。缩回 $y$ 即有
$$
 \int(\epsilon^{-2} B^2+T^2+|D_AP|^4+|D_A^2P|^2+
                  |\nabla T|^2+T|D_AP|^2)\,dy\le C n .             \tag{DE7}
$$
于是 JL2 的 $\omega=B+\operatorname{curl}J,\ F=j-J$ 的范数界，$\int\omega=2\pi n$，以及 (JL3)–(JL4) 原样成立。取 JL5 的光滑改流。上述步骤只需 Stokes、(JA8)、(DE6)–(DE7) 及 $|P|\le1$。总涡量也可由外部真空直接得到。

**一阶可积误差。** 令
$$
        \rho=j+\epsilon^{-2}\nabla^\perp B,\quad
        H=-\nabla^\perp(-\Delta+\epsilon^2)^{-1}\omega .
$$
$\rho$ 只在封口层非零，$\|\rho\|_2^2=o(n)$，因 $\rho^y=\epsilon\rho^x$。写 $K=(-\Delta+\epsilon^2)^{-1}$，则
$$
  \Omega=B+\operatorname{curl}j
       =\epsilon^{-2}(-\Delta+\epsilon^2)B+\operatorname{curl}\rho,
 \qquad H-j=-\rho-\nabla^\perp K\operatorname{curl}(\rho-F).
$$
故 $\|H-j\|_2^2\le Cn$，同时 $\|\nabla H\|_2^2\le Cn$。$j$ 在 $|\xi|<4\epsilon$ 的平方积分至多 $Cn$，直接用 $\rho$ 及磁项。JL3 的中频二进分解只用 (JL4) 和这些界，故仍有 $\int |j|^3\le Cn$，再用 (JL4) 与 (DE7) 得 $\int|D_AP|^3\le Cn$。

为控制 $F$，避免把封口层的 $L^2$ 余项当作 $L^{3/2}$。在原场的全平面 $y$ 坐标下有
$$
            T=(-\Delta+1)^{-1}(T^2+2|D_AP|^2),
$$
因为原场各量有界，有界齐次解为零。把源分为物理 $D_R$ 内外。内源的 $L^{3/2}$ 积分由刚证的三次界与 (DE7) 至多为 $Cn$。在物理 $D_{R-W}$ 内外源贡献至多 $C_s e^{-cW}$ 逐点，因核指数衰减，积分其 $3/2$ 次幂即为 $o(n)$。故该内盘 $\int T^{3/2}\,dy\le Cn$。用 $|F|\le C T|D_AP|$ 和 Hölder，外面一层连同封口改用 Cauchy、(DE4) 及封口界，得
$$
                        \int|F|\,dy\le Cn .                          \tag{DE8}
$$
这是 (JL5) 后续所需的全部改流控制。如还需要全窗的 $T^{3/2}$ 积分，原场部分将上述正核分界改至物理 $D_{R+W}$，多出的源用 (DE2) 和 (DE4)。封口层由 $1-|1+\chi(p-1)|^2=\chi T+\chi(1-\chi)|p-1|^2$ 及第 2 节界即得。

**圆盘能的方向。** (JL6) 由 (DE8) 成立。对任何 $B,j$ 的 Fourier 变换有
$$
 \frac{|\widehat\Omega|^2}{|\xi|^2+\epsilon^2}
                         \le |\widehat j|^2+\epsilon^{-2}|\widehat B|^2 .
$$
所以用 JL4 的正圆盘核恒等式可得
$$
      E_s(U_R)\ \ge\ \int a+\int_0^\infty \|q_r\|_2^2 w_\epsilon(r)\,dr,
          \qquad a=(|D_AP|^2-|j|^2)/2+T^2/8.                       \tag{DE9}
$$
此处只需不等号，未要求封口场满足 Maxwell 方程。

**观察点与极限。** 用 JL5 的 $\mu_\epsilon=n^{-1}\int\delta_{\tau_y Z}\,dy$ 及 $V=\sum_{k\ge1}2^{-k}\sup_{D_k} T^4$。其一致质量界及 $k$ 尾界直接来自 (DE7)。对每个固定的 $k$，将 $\sup_{D_k}T^4$ 的积分限制在物理 $|x|\ge R-W$ 的观察点，按 JL5 的局部嵌入估计，除以 $n$ 后为 $o(1)$。确实只需物理 $|x|\ge R-2W$ 内 $T^2,|D_AP|^4$ 的相应积分，由 (DE2)、(DE4) 及封口估计得之。先截去 $k$ 尾再令其回去，故 $V\mu_\epsilon$ 在这些观察点上的质量趋零。其余中心的每个固定 $y$ 盘最终都处于原驻点区。由 JL5 的逐盘 Markov 界及 Coulomb 内估计得局部紧性和相同的极限方程。若需在全序列上构造紧集，对固定的第 $k$ 个盘仅前有限项可能碰封口，每项 $Z$ 光滑且在真空外层为常值，所有平移局部预紧，可一并收入。平移不变性仍用全部 $\mu_\epsilon$，没有给删去边带后的测度假定不变性。

由此 (JL8)–(JL11) 的传极限、无限团净度为零和有限势能度一形状的质量一结论均可用。特别 $\int\omega=2\pi n$ 没有截断误差。由 (DE9) 得到 (JL12) 的同向下界，而
$$
            E_s(U_R)/n-L_\epsilon\longrightarrow c_*
$$
由 (DE6) 及 JL8 对度一的结论成立。因此 (JL12) 下界取等，其他形状上不留势能，$a$ 及 $T^2$ 的观察积分无损失。JH1 用到的半径处正余项也可在 (DE9) 内保留。对任意固定 $0< u< v$，现在回到物理坐标，即有
$$
           \int_u^v\int(q_r^2-q_r)_+\,dx\,dr=o(n).                 \tag{DE10}
$$
确在核坐标半径 $[u/\epsilon,v/\epsilon]$ 上保留正余项，尾部负项由 (JL6) 控制，按 (JL12) 先固定下截断半径再让它趋于无穷即可。到此所用仅为适用于有限窗的积分估计与原场内区的精确方程。


### 5　从窗内中心选出原场中的可切单核

用 JH1 固定的足够小的 $\eta$。对 $U_R$，由上节的势能观察律、(DE7)–(DE8)、(DE10) 可作 JH1 的随机格提取。具体在核尺度用边长缓增、物理直径 $\delta\to0$ 的格，格内边带 $T<\eta$ 且净度一为好格。由观察律及随机相对位置，坏格势能为 $o(n)$，且可用 JH1 的阈值选择保证后来删去任何 $o(n)$ 个好格所失势能仍为 $o(n)$。坏格内遇到 $S=\{T\ge\eta\}$ 的核尺度单位格数由 (DE7) 的插值估计为 $o(n)$，其 $|\omega|$ 质量亦然。好格有 $n+o(n)$ 个。由 (DE8) 得
$$
       \|q_r-Q_r\|_1\le Cnr\epsilon
$$
在物理坐标成立。将每个好格的 $\omega$ 换为格心处 $2\pi$ 点质量，对盘量另增 $L^1$ 误差至多 $Cnr\delta+o(n)r^2$。于是 (DE10) 给出固定物理盘半径区间内多重覆盖的超额积分 $o(n)$。按 JH1 删除 $o(n)$ 个中心后，余下 $n+o(n)$ 个好中心 $x_i$ 两两间距趋于无穷。用 $Y$ 记覆盖其余 $S$ 的物理单位盘心，$\#Y=o(n)$。写 $\omega_R=\sum\omega_i+\omega_{\rm bad}$，每份 $\omega_i$ 质量 $2\pi$ 支于对应好格，$\int|\omega_{\rm bad}|=o(n)$。所有这些数据暂属封口场。

令 $d_i$ 为 $x_i$ 到其余好中心的最短距离。先在全体保留好中心上定义距离，下面只删**候选序号**，不改变这些距离和 $\omega_i$ 分解。可要求
$$
                  |x_i|\le R-2W,\qquad d_i< W/2 .                    \tag{DE11}
$$
确实 $|x_i|> R-2W$ 的好格全在物理 $|x|>R-3W$。每个好格贡献至少 $2\pi$ 的 $|\omega_R|$，而
$$
  |\omega_R|\le C(T_R |B_R|+|D_{A_R}P_R|^2)\le C e_s(U_R)
$$
由改流支集及 $s>1$ 成立。故此类格数至多 $C_s N^{3/4}=o(n)$。又 $d_i\ge W/2$ 的中心间距至少 $W/2$，全在 $D_{R+2}$，打包得数目至多 $C(1+L^2/W^2)\le C(1+\sqrt N)=o(n)$。这一步允许 $N$ 与 $L$ 之比趋零。

按 JH2 令 $p_i(x)=\min(|x-x_i|,d_i-|x-x_i|)$，$w_i=e^{\min(0,p_i)/4}$。有 $\sup_x\sum_iw_i(x)\le C$，只依赖间距至少一及最近邻定义。在剩余候选中取一序号满足
$$
\begin{split}
 &\sum_{y\in Y}w_i(y)+\int w_i(|\omega_{\rm bad}|+|F_R|)=o(1),\\
 &\int w_i(B_R^2+|\omega_R|+s T_R^2)+
              \sum_{k\ne i}w_i(x_k)(1+\|\omega_k\|_1)\le C .
\end{split}                                                         \tag{DE12}
$$
这是对 $n+o(n)$ 个候选平均再取交集，使用 $\|F_R\|_1\le C n\epsilon$、(DE6) 及 $\int|\omega_R|\le Cn$。最后的和亦可将对所选 $i$ 的求和放到内层后用上述一致界。

现在将该 $x_i$ 移为原点，置 $r=|x-x_i|,\ d=d_i,\ p=p_i$。从此切割与方程全用原场。记旧窗口为 $D_R^{\rm old}$。(DE11) 保证 $r<2W$ 内两场相同，最近邻和整层真空环域均在其内。在 $\delta< r< d-\delta$ 有 $T<\eta$，因为 $Y$ 到中心的距离超过 $d$ 加趋于无穷的量，且其他好格都在 $r\ge d-\delta$。保留原分解中的全部好格记号，对原场改写为
$$
         \omega=\sum\omega_k+\omega_{\rm rem},\qquad
          \omega_{\rm rem}=\omega_{\rm bad}+(\omega-\omega_R).
$$
最后一项可以有符号及无限总变差，但只支于 $r\ge2W$。原场和封口场的一切所需量有 $C_s$ 逐点界，故
$$
 \int_{r\ge2W}w_i(|\omega|+|\omega_R|+|F|+|F_R|
                         +B^2+B_R^2+sT^2+sT_R^2)
       \le C_s(1+W)e^{-(2W-d)/4}=o(1).
$$
因此 (DE12) 对原场及 $\omega_{\rm rem}$ 完全保留。在 $r<2W$ 处余项仍只来自坏部。这样转移只用到了精确权重，未以一个绝对的 $o(1)$ 直接代替切口处指数小的磁场。

### 6　切口、有限支及局部删一

由 (DE12) 及原场的精确方程，在 $1< r< d-1$ 应用 JH3。该段截断测试均支在有界真空环域，处理外部 $p\le0$ 时只需 $e^p\le w_i$。故 (JH4)–(JH7) 保持，包括
$$
                        \int_{\mathbb R^2}e^p|F|=o(1).
$$
原场上的表示
$$
           B=G*\omega+G*\operatorname{curl}F,\qquad G=K_0/(2\pi)
$$
仍精确成立。两源有界，$G,\nabla G\in L^1$，相减后为有界齐次解，故为零。求导的局部奇核按 JH4 减中心值。远处全部估计使用 (DE12)。尤其 $r\ge2W$ 的新增余项位于 $r>d+1$，对外圈 $b=2d/3$ 的绝对弧长贡献用 (JH9) 至多
$$
      C e^{-d/3}\int_{r\ge2W}e^{d-r}(|\omega-\omega_R|+|F|)=o(e^{-d/3}) .
$$
内圈 $a=d/3$ 的逐点贡献同理为 $o(K_1(a))$。中央好格和最近好格都在未更换区。JH4 的正号主项为最近格给出的 $2\pi b I_1(b)K_0(d)\ge c e^{-a}$，没有使用外部场的有限总度。故以环域外法向定 $g,h$，得到
$$
     \|g-K_1(a)\|_\infty=o(K_1(a)),\qquad
           \int |h|\le C e^{-a},\qquad \int h\ge c e^{-a}.
$$
由 JH5 和 JH6 的环域原场能下界，记 $A_{a,b}=D_b\setminus\overline D_a$，
$$
  E_s(U;A_{a,b})\ \ge\
       M_e(g)+M_i(h)+c e^{-d}/\sqrt d-Cd^2e^{-4\kappa a},
                 \qquad \kappa=9/10.                                \tag{DE13}
$$
$M_e,M_i$ 分别为外域和内盘的线性磁能。

作两份场。第一份 $U_1$ 保留原场在 $D_a$ 的部分，在外域用 $M_e(g)$ 实现，原圈相位沿射线延伸，模在宽 $\epsilon$ 内接至一。第二份 $U_2$ 在 $D_b$ 外施以该外圈原相位的逆沿射线延拓的规范，内盘以正实相位用 $M_i(h)$ 实现，同样在宽 $\epsilon$ 内接模。两圈的原相位度均为一，因为圈上 $T<\eta$，所包的 $\omega$ 总量均为 $2\pi$。标量迹与联络切迹的匹配如 JH6。第二份的外部规范度正好为 $-1$。记两填补费用为 $C_e,C_i$，则由 JH6 的迹估计
$$
     C_e+C_i\le M_e(g)+M_i(h)+C d e^{-4\kappa a}.
$$
此处只对第一份用全平面度一能量下界，第二份只用 (DE1)，得到
$$
 \begin{split}
       E_s(U;D_a)+C_e&\ge\gamma(s),\\
       C_i-E_s(U;D_b)&\ge-\gamma(s).
 \end{split}
$$
直接相加即 $E_s(U;A_{a,b})\le C_e+C_i$。由于 $4\kappa>3$ 且 $3a=d\to\infty$，与 (DE13) 矛盾。全程未相减两个无穷总能量。于是无限能反例的参数不可能趋于无穷，结合第 2 节即得所述分类。

## DI　固定近临界耦合下无限能量增量极小者的核链

取 $1< s<1+\delta_0$，其中 $\delta_0\le1/2$ 且 JU 已对这一区间给出 $I_m(s)=|m|\gamma(s)$，$\gamma(s)=I_1(s)$。设 $U=(P,A)$ 为光滑整平面场，总能量无限，满足 (DE1)。即对任意有界区域内改动，外部允许度 $k$ 的圆值规范，都有
$$
                         \Delta E_s\ge k\gamma(s).
$$
取 JU2 中的 $S=\{T\ge\eta\}$，$T=1-|P|^2$。则有只依赖 $s,\eta$ 的 $t_s,R_s>0$，使
$$
          S\subset\{B>t_s\}\subset\{x:\operatorname{dist}(x,S)< R_s\},
 \qquad \{B>t_s\}\ \text{没有有界连通分支}.                       \tag{DI1}
$$
于是任一 JU2 的中心（包括移至真实零点后的正则中心），到最近其余中心的距离有统一上界 $C_s$。常数可在区间的紧子区间上统一。这里不要求 $s\downarrow1$ 时仍有相同上界，也不主张所有无界分支相连。

### 1　整平面磁场及零点

沿用 DE 第 1 节的自动局部界。该界在 $s$ 的紧区间一致，$|P|\le1$，任意平移列在局部规范下有光滑收敛子列。固定改动在稍外的固定环带用对应外规范和光滑截断传回近似场，故所有极限仍满足同参数的 (DE1)，参数收敛时用 $\gamma$ 连续性。下列局部结论同样适用于这些极限。

先排除正常态。若 $P\equiv0$，由方程 $B=b$ 为常数。在径向规范中于 $D_{R-1}$ 内改为真空，$D_R$ 外乘度 $k$ 的角规范，取 $|k+bR^2/2|\le1/2$。中间单位环带径向插值，因 $br/2+k/r$ 及其导数一致有界，费用 $O_s(R)$。由 (DE1) 令 $R\to\infty$ 得
$$
                    s/8+b^2/2\le b\gamma(s)/(2\pi).
$$
不可能。确左侧至少 $|b|\sqrt s/2$，而 $\gamma(s)<\pi\sqrt s$，后者由把自对偶单核优化尺度得到，因其动能严格正且伸缩不变。$b=0$ 也直接矛盾。

设 $\sigma=|P|^2,\ u=T/2,\ K=|D_AP|^2,\ J=2\Im(\overline{D_1P}D_2P)$。由 JU2 的等式
$$
      \Delta(\pm B-u)=\sigma(\pm B-su)+K\mp J
$$
可知 $(\pm B-u-(s-1)/2)_+$ 为有界次调和函数，故为常数。若为正常数，右侧迫使 $\sigma=0$ 处处，违反上段。因此 $|B|\le s/2$。再由 MS3 的 Bochner 式
$$
      \tfrac12\Delta(K-3sT/2)\ge (s\sigma/2)(K-3sT/2)
$$
对正部同理得 $K\le3sT/2$。这两步均不使用无穷远的场值。

在任一零点 $z$，由 $\Delta\sigma\le3s$ 得以该点为心的圆均值 $\bar\sigma(r)\le\min(1,9r^2/8)$。按 MS3 的单整数流插入，取 $R_0=9/5$，
$$
 a_0(r)=r^2/(r^2+R_0),\qquad a_M=1-\chi(r/M)(1-a_0),
$$
其中 $\chi$ 在 $[0,1]$ 为一，在 $[2,\infty)$ 为零。试 $(e^{i\theta}P,A+a_M d\theta)$。原点处 $P=O(r)$ 保证可用，外部度为 $+1$，含原场的交叉项由 $j=-\nabla^\perp B$ 恰为 $2\pi B(z)$。故令 $M\to\infty$ 得
$$
 1\le \gamma(s)/\pi
   \le 2 B(z)+2/(3R_0)+\tfrac12\log(1+9R_0/8).
$$
两项常数之和小于 $0.93$，所以每个零点都有 $B(z)>0.035$。这里用了 JT1 的拓扑下界，没有选取最低磁场零点。

若 $\inf B<0$，按近下确界点平移取极限，原点为负最小，刚证的零点界排除该处 $P=0$。在 $f=|P|>0$ 区域有
$$
              \Delta B=f^2B+2\nabla\log f\cdot\nabla B ,
$$
与内点负最小矛盾。故 $B\ge0$。若在某点等于零，该点 $f>0$，强最小值原理及局部解析延拓给 $B\equiv0$。于是全平面 $f>0$ 且 $j=0$，$\Delta f=-suf\le0$，平面上正超调和函数为常数，故是真空。综上每个非真空极限都满足 $B>0$。

### 2　小磁场区域及有界分支

由局部紧性及上述正性，对固定 $s>1$ 和每个固定 $R$，只要 $d(x)=\operatorname{dist}(x,S)\le R$ 就有共同的 $B(x)\ge c_{s,R}>0$。否则平移该点到原点得到非真空极限在那里磁场为零。JU2 的真空估计只需在无核大盘内测试，因而也给 (JU2) 的同一指数 $\kappa=9/10$。若 $S$ 为空则让测试盘半径趋无穷，得到真空。若 $S$ 有界则有有限总能量。因此本题的 $S$ 必无界。

固定 $1<\lambda<\mu<\min(\sqrt s,2\kappa)$。由 $(-\Delta+s)T=sT^2+2K$ 的正核表示及 (JU2) 得
$$
                  T+|\nabla T|\le C_s e^{-\mu d}.
$$
导数用同一基本解的一阶导数，其局部奇性可积。反向固定 $z\in S$，在 $d\ge R_\lambda$ 以 $c_\lambda K_0(\lambda|x-z|)$ 为 $B$ 的下障碍。此处 $K_0$ 为第二类修正 Bessel 函数。确由上式及小漂移，$\Delta-2\nabla\log f\cdot\nabla-f^2$ 作用其上非负，在 $d=R_\lambda$ 有所需比较。对固定 $z$，障碍趋零，$B\ge0$，故在无界域同样可比较。取最近 $z$，再用正解 Harnack 及内估计，如 MG1 得到对某些 $\delta>0,t_0>0$ 有
$$
 \begin{gathered}
 t_0<\inf_S B,\qquad k=1-f\le1/20,\qquad k+|\nabla k|\le C_s B^{1+\delta},
 \\
              |\nabla B|\le C_s B,\qquad \Delta B\ge B/2
                       \qquad(0< B\le t_0).                          \tag{DI2}
 \end{gathered}
$$
取 $\lambda(1+\delta)<\mu$。此处 $k$ 表示模的缺损，外部规范的度以下另记。

若 $0< t< t_0/5$ 时 $\{B>t\}$ 有一个有界分支 $C$，其内最大值必大于 $t_0$。取 $B$ 的全平面正则值 $\tau\in(4t,5t)$，令
$$
 D=\{B>\tau\},\quad \Gamma=\{B=\tau\},\quad
 \Omega=\{B<\tau\},\qquad D_1=D\cap C,\quad D_2=D\setminus D_1 .
$$
$\Gamma_1=\Gamma\cap C$ 紧且非空，$\Gamma_2=\Gamma\setminus\Gamma_1$ 也非空，因为无界的 $S$ 还给出第二色。$\Gamma$ 局部为光滑曲线，紧集只交有限个分支，$\Gamma_1$ 为有限多条光滑闭曲线。无需对 $\Gamma_2$ 的长度或全体分支数作任何估计。把 $C$ 内称作第一色，其余区域称作第二色，只有在 $B>t$ 处用到颜色。


### 3　外色可有无限能量的磁分解

在 $\Omega$ 上令 $a=f^{-2}$，$\mathcal L=-\operatorname{div}(a\nabla)+1$，$\nu$ 为外法向。由无源方程 $\mathcal L B=0$，边界通量 $g=a\partial_\nu B=a|\nabla B|>0$，记 $g_i=\mathbf1_{\Gamma_i}g$。只对第一色求全域 $H^1$ 解
$$
          \int_\Omega (B_1\varphi+a\nabla B_1\cdot\nabla\varphi)
                      =\int_{\Gamma_1}g\varphi,\qquad
                        \varphi\in H^1(\Omega).
$$
由紧边界片上的迹定理和强制性，有唯一解，局部光滑至边界。负部测试给 $B_1\ge0$。取 $B_2=B-B_1$，则 $B_2$ 满足相应第二色的局部弱方程。对 $\zeta_R^2(B_1-B)_+$ 测试差方程，其中 $\zeta_R$ 在半径 $R$ 内为一，在 $2R$ 外为零，$|\nabla\zeta_R|\le C/R$。边界项非正，故
$$
 \int_\Omega\zeta_R^2(B_1-B)_+^2
   \le C\int_\Omega|\nabla\zeta_R|^2(B_1-B)_+^2
   \le C R^{-2}\|B_1\|_2^2 .
$$
因此 $0\le B_i\le B$。又有某个 $\beta>0$ 使
$$
             \int_\Omega e^{2\beta |x|}(B_1^2+|\nabla B_1|^2)<\infty .
                                                                        \tag{DI3}
$$
取 $w=\exp(\beta\min(\operatorname{dist}(x,\Gamma_1),M))$，用 $w^2B_1$ 测试，得
$$
        \int_\Omega (a|\nabla(wB_1)|^2+w^2 B_1^2)
            =\int_{\Gamma_1}gB_1+\int_\Omega a|\nabla w|^2 B_1^2 .
$$
因 $a$ 一致有界，可取 $\beta$ 小吸收，再令 $M\to\infty$。得到 (DI3) 只需 $\Gamma_1$ 有界，右端数值不必统一。

以 $\zeta_R B_2$ 测试第一弱式，$\zeta_R B_1$ 测试第二弱式，令 $R\to\infty$。由 (DI3) 与 $B,\nabla B$ 有界，交叉体积分绝对收敛且截断误差趋零。边界第二项可取单调收敛，得到
$$
 C_*:=\int_{\Gamma_1}gB_2
    =\int_{\Gamma_2}gB_1
    =\int_\Omega(B_1B_2+a\nabla B_1\cdot\nabla B_2)<\infty.          \tag{DI4}
$$
有一个 $\Omega$ 分支的边界同时接触两色。否则每个分支必有非空边界且仅接触一种颜色，按其着色，再对 $\Gamma,D$ 以原色着色。每个正则界面附近颜色恒定，这与平面连通矛盾。该混合分支上两解因各有正的边界通量而非恒零，由强极小原理及边界点引理在内部和边界均严格正，故 $C_*>0$。

以下核对 MG 的全部相对误差在此仍以 $C_*$ 控制。置 $\chi_i=B_i/B,\ \chi=\chi_1$。由 (DI2)
$$
               B|\nabla\chi|\le|\nabla B_1|+C_s B_1 .
$$
用 $\zeta_R\chi$ 测试 $\operatorname{div}(aB^2\nabla\chi)=0$，截断项由 (DI3) 消失，通量为 $Bg_1-B_1g$。由 (DI4) 得
$$
                      \int_\Omega aB^2|\nabla\chi|^2\le C_* .         \tag{DI5}
$$

对 $p>1,\ i\ne j$，以 $U_i$ 表示 $\Omega$ 内 $B>\tau/2$ 的第 $i$ 色部分。有
$$
       \int_\Omega B_i^p B_j+\int_{U_i}B^p B_j
                            \le C_p\tau^{p-1} C_* .                 \tag{DI6}
$$
为说明无界域积分，先令 $X=B_i,\ Y=B_j,\ F(X)=X^p$。用 $\zeta_R Y F'(X)$ 测试 $X$，再减去以 $\zeta_R F(X)$ 测试 $Y$ 的恒等式。舍去凸性给出的非负二阶项，得
$$
 \begin{split}
    \int_\Omega \zeta_R Y (XF'(X)-F(X))
     &\le \int_\Gamma\zeta_R(YF'(X)g_i-F(X)g_j)\\
     &\quad+\int_\Omega a\nabla\zeta_R\cdot(F(X)\nabla Y-YF'(X)\nabla X).
 \end{split}
$$
对 $p<2$ 可先在固定紧集取凸光滑逼近，再以一阶一致收敛取极限。第一项至多 $p\tau^{p-1}C_*$。末项趋零，因为 $i=1$ 时 $F(X)\le C B_1$ 且 $\nabla X=\nabla B_1$，$j=1$ 时 $Y=B_1$，而 $\nabla B_2=\nabla B-\nabla B_1$，用 (DI3) 即可。第二个积分改用 $X=B$、$Y=B_j$，$F=(B-\tau/4)_+^p$ 只在第 $i$ 色保留，其余为零。由于 $\tau/4>t$，所用测试在换色界面附近恒零，边界正项仍只在 $\Gamma_i$。若 $i=1$，测试紧支，若 $j=1$，同前可去截断。在 $U_i$，$BF'-F\ge(p-1)B(B-\tau/4)^{p-1}\ge c_p B^p$。故 (DI6) 成立。

### 4　模分摊及可积改动

按 MG3 取光滑 $0\le\theta\le1$，在 $B\le\tau/2$ 取零，在 $B\ge3\tau/4$ 取一，$|\theta'|\le C/\tau$。令
$$
 \psi=(1-\theta(B))\chi+\theta(B)\mathbf1_C,\qquad
 \rho_1=\frac{\psi^2}{\psi^2+(1-\psi)^2},\quad \rho_2=1-\rho_1,
 \quad k_i=\rho_i k,\quad f_i=1-k_i,\quad v_i=-a\nabla^\perp B_i .
$$
则 $v_1+v_2=v=j/f^2,\ -\operatorname{curl}v_i=B_i$。由 (DI2)、(DI5)–(DI6)，
$$
 \begin{split}
 |\nabla\psi|^2&\le C_s(|\nabla\chi|^2+
                   \mathbf1_{U_1}\chi_2^2+\mathbf1_{U_2}\chi_1^2),\\
 \int_\Omega k^2|\nabla\psi|^2&\le C_s\tau^{2\delta}C_* .
 \end{split}                                                         \tag{DI7}
$$
末两项用 $B^{2+2\delta}\chi_j^2\le B^{1+2\delta}B_j$。故
$$
  \sum_i|\nabla k_i|^2-|\nabla k|^2\le C k^2|\nabla\psi|^2,
 \qquad \sum_i(1-f_i^2)^2\le (1-f^2)^2 .
$$
第一式按 MG3 用负项 $-2\rho_1\rho_2|\nabla k|^2$ 吸收混合项，第二式用 $(2k-k^2)^2$ 在所用小区间的凸性。另有
$$
          \sum_i\int_\Omega(f_i^2-f^2)|v_i|^2
                                  \le C_s \tau^{1+\delta} C_* .      \tag{DI8}
$$
确实 $f_i^2-f^2\le2k(1-\rho_i)$，$|\nabla B_i|^2\le C_s(B^2|\nabla\chi|^2+B_i^2)$。前项用 (DI5)。后项在 $U_j$ 上用 $k B_i^2\le C_s B^{2+\delta}B_i$，在其余部分 $1-\rho_i\le C\chi_j^2$，故 $k(1-\rho_i)B_i^2\le C_s(B_i^{2+\delta}B_j+B_j^{2+\delta}B_i)$。由 (DI6) 即得。

另需验证上面相减的能量有意义。离原点足够远时 $C$ 不出现，$\psi=(1-\theta)\chi$，故
$$
  |k_1|+|\nabla k_1|+|v_1|+
               |\operatorname{curl}v_1|\le C_s(B_1+|\nabla B_1|)
                                 \quad\text{于远处的 }\Omega .      \tag{DI9}
$$
确 $\rho_1\le C\chi$，$|\nabla\psi|\le|\nabla\chi|+C_s\chi$，再用 (DI2)。因此第一份的各能量分量都可积。第二份与原场的变化量有指数加权 $L^2$ 界，进而在 $L^1\cap L^2$ 中。原场的 $B,\nabla k,v$ 在 $\Omega$ 有界，故第二份与原场的能量密度差绝对可积。所有比较均可先合并被积式后再积分。


### 5　封口的相位及有限改动

只在有界的 $D_1$ 内处理零点。取光滑复函数 $\widetilde P$ 在 $\overline D_1$ 的边界邻域等于 $P$，内部与零横截。具体可在包含 $\{P=0\}\cap\overline D_1$ 的紧邻域上减去一个充分小的正则值，向外光滑截为原函数，过渡处不生零点。故仅有有限个内部零点 $q$，局部度 $d_q$。写
$$
     \zeta_1=\prod_q\left(\frac{x-q}{|x-q|}\right)^{d_q},
           \qquad m=\sum_q d_q,\qquad
     \zeta_2=(P/f)\bar\zeta_1\quad\text{在 }\overline\Omega\text{ 及界面附近}.
$$
可将 $\zeta_2$ 光滑延到整个 $D_1$。在 $D_1$ 内先用 $(\widetilde P/|\widetilde P|)\bar\zeta_1$，各 $q$ 周围小环上的度为零，故在小环内以实提升截成常数即可。此法不要求 $D_1$ 单连通或原零集离散，也无需在无限的 $D_2$ 内选择零点相位。记 $\xi_i=\Im(\bar\zeta_i\,d\zeta_i)$，$\xi_1+\xi_2=A+v$ 在 $\Omega$ 成立。用 $\zeta\cdot U$ 表示规范作用。定义两份场
$$
\begin{array}{c|ccc}
 &D_1&\Omega&D_2\\ \hline
 U_1 &\bar\zeta_2\cdot U&(f_1\zeta_1,\xi_1-v_1)&(\zeta_1,\xi_1)\\
 U_2 &(\zeta_2,\xi_2)&(f_2\zeta_2,\xi_2-v_2)&\bar\zeta_1\cdot U .
\end{array}
$$
模在各界面邻域已分配到相应一份。切向取 $\nu^\perp$ 时 $-v_i\cdot\nu^\perp=g_i$，故标量迹及联络切向迹相配，旋度没有界面测度，两场均属局部弱类。由 (DI9) 第一份为有限能量场，在充分远处模至少 $19/20$、相位为 $\zeta_1$，度为 $m$。于是
$$
                      E_s(U_1)\ge I_m(s)\ge m\gamma(s).             \tag{DI10}
$$
只在此步使用 JU 的有限能量结论，允许 $m$ 为任意整数。

远离 $D_1$，设 $U^-=(P^-,A^-)=\bar\zeta_1\cdot U$。在 $\Omega$ 上第二份与此场之差为
$$
             U_2-U^-=(k_1\zeta_2,v_1),\qquad
       D_{A^-}(k_1\zeta_2)=\zeta_2(\nabla k_1+i k_1 v),
$$
在 $D_2$ 上差为零。将差在 $D_2$ 上延零时标量无迹跳跃，联络切迹为零。取半径 $R$ 内原样保留 $U_2$，从半径 $R$ 到 $2R$ 在 $U^-$ 上将该差乘 $\zeta_R$，使 $2R$ 外正好是 $U^-$。由 (DI3)、(DI9)，各差及上述协变导数和联络旋度均在 $L^1\cap L^2$，截断在梯度与旋度中只引入 $O(1/R)$ 乘各差的项。原场协变导数与磁场有界，标量有界，故相对能量收敛到未截断值。若 (DE1) 只对光滑替换给出，仍可在固定盘内按 DE 第 1 节的局部卷积法逼近。外部规范 $\bar\zeta_1$ 的度为 $-m$，得到
$$
                \int_{\mathbb R^2}(e_s(U_2)-e_s(U))\ge-m\gamma(s).
                                                                        \tag{DI11}
$$
这里 $\zeta_R$ 为实值截断，与相位 $\zeta_i$ 无关。

另一方面，在 $D_1,D_2$ 上两份能量密度之和等于原值。在 $\Omega$ 中按原模 $f$ 计算角能与磁能，分拆前减分拆后的交叉项就是 (DI4) 的 $C_*$。由 (DI7)–(DI8)，
$$
 E_s(U_1)+\int_{\mathbb R^2}(e_s(U_2)-e_s(U))
          \le -(1-C_s\tau^{2\delta}-C_s\tau^{1+\delta})C_*<0
$$
当 $t$ 足够小。常数只取自 (DI2)、系数的椭圆性及固定幂次，(DI3) 中可依赖分支的积分仅用于去截断。由 (DI10)–(DI11) 矛盾。于是充分小的每个正水平都无有界分支。再用 (JU2) 即得 (DI1)。

### 6　最近邻上界

若一组中心 $\{z_i\}$ 属于 $S$ 且 $S$ 被其半径 $L'$ 的邻域覆盖，取包含 $z_i$ 的 $\{B>t_s\}$ 分支。它为无界连通开集，故有一点 $x$ 满足 $|x-z_i|=R_s+L'+1$。由 (DI1)，$x$ 距某一中心 $z_j$ 小于 $R_s+L'$，因而 $j\ne i$ 且
$$
                    d_i\le 2R_s+2L'+1 .                             \tag{DI12}
$$
JU2 的初始网可用 $L'=L$，正则中心移至真零点后仍属 $S$ 且可用 $L'=2L$。对任意固定 $s$，(DI12) 同时适用于样本内全部中心，亦不依赖所选无限能量样本。

## DU　临界右邻域的整平面分类

### DU1　厚边带中的带权斜率

现在证明 (DE1) 的整平面分类在另一区间 $1< s<1+\delta_*$ 也成立，$\delta_*>0$ 固定。下文使用 JU 已证的有限能量定理和前节对无限场的间距上界。先把 $\delta_*$ 取得使 JU 对此区间适用。由 DE 的有限能处理及 JU，有限能样本只可能是真空和正单核。若不存在所需统一右邻域，则有 $s\downarrow1$ 的一列无限能样本。

取 JU2 中固定的小 $\eta$ 及固定的大网距 $L_0$，作整个平面上的移心网，$z_i,d_i,b_i,w_i$ 定义照 JU2、JU3、JU6。网无限，否则 (JU2) 的衰减给有限能量。这里先核实衰减和局部估计的适用性。

* DE 第 1 节自动内界在 $s$ 近一时一致。令 $u=T/2$，则 $\pm B-u\le(s-1)/2$。确超出部分的正部是有界次调和函数，故为常数。若为正常数，JU2 的方程迫使 $P\equiv0$。正常态不满足 (DE1)，可如前节以插入排除，或在大盘内消掉常磁通，费用比较给 $s/8+B^2/2\le B\gamma(s)/(2\pi)$，与 $\gamma(s)<\pi\sqrt s$ 矛盾。后一严格界由临界单核先优化空间尺度得到，因动能正且不变。
* (JU2) 用到核心集合距离球，(JU3) 用截断及整平面有界解的带质量逆，两者无需有限总能量，尾和仅靠网分离。(JU5) 的证明只用孤立盘与稍宽外环上的方程、上述尾界以及孤立盘半径趋于无穷时的度一临界极限。该极限仍为有限能量，因孤立盘内有一致指数尾，任一足够大固定半径圈的度都为一。故 (JU5) 的固定盘和外环结论不变。(JU7) 第一式只闭合单个盘，第二式只用全域有界场的正核表示，最近邻小盘可选在全平面内。故两个局部下界均成立。

对**每个固定** $s$，前节给 $d_i\le C_s$，不对 $C_s$ 趋近退化点作任何限制。用 DE 第 2、3 节同样的 $N,R,W,n$ 及大窗 $D_R$，以 JU 代替 JH。记
$$
          W_R^*=\sum_{z_i\in D_R} w_i .
$$
有 $W_R^*\ge c_s n$。确按 (JU2) 指数衰减、内导数界及覆盖性，
$$
 \int_{D_L} e_s\le C \#\{z_i\in D_{L+W}\}+ C L^2 e^{-cW},
$$
其中 $L$ 为 DE 中的倍增半径。此式可按最近中心积分。按 (DE4)，距 $R$ 不超过 $3W$ 的中心数至多 $C_s N^{3/4}$，因 $T(z_i)\ge\eta$ 且网分离。故 $D_R$ 中有至少 $c_s n$ 个中心，权重也有固定 $s$ 下的正下界。

对每个 $s$ 先用 (DE5) 及相邻参数的割线。故在 $s\downarrow1$ 的反例列上能逐项选 $L$ 大到 $W\to\infty$、$W>100(1+C_s)$，使厚带的能量与中心数均为 $o(W_R^*)$，并且
$$
 \int_{D_R}e_s=n\gamma(s)+o(W_R^*),\qquad
 \int_{D_R} T^2=8n\gamma'(s)+o(W_R^*).                               \tag{DU1}
$$
这里积分已去掉封口层。(DE3) 的度数及 $\omega$ 的支撑给 $\int_{D_R}\omega=2\pi n+o(W_R^*)$，确封口层的改流旋度加磁场在 $|P|>1/2$ 处为零，其余部分面积和导数积分由封口估计控制。另有
$$
              \int_{D_R}\Omega=2\pi n+o(W_R^*),
$$
$\Omega=B+\operatorname{curl}j$ 是 JU6 中的量。因 $\Omega=BT+2\Im(\overline{D_1P}D_2P)$，封口层只耗其能量常数倍。这里避免以周长控制边界误差，后者未必能与权重和比较。

### DU2　窗口内的抽取

在 $D_R$ 内使用 JU6 的定义，只对距外边界至少 $W$ 的中心挖去正则孤立盘 $D_i$，把其余边带中心计入余集。设 $G_D$ 为所挖指标，$N_D$ 为余下中心数，$U_D$ 为盘内余域。则 (JU8)、(JU8a) 成立到 $o(W_R^*)$ 误差，$W_*$ 以 $W_R^*$ 代替。确内区拥挤指定的邻点仍在 $D_R$，未挖的边带中心总数可忽略。

各内盘的 $\omega$ 积分仍为 $2\pi$，所以 $|n-\#G_D|\le C N_D+o(W_R^*)$。这里未挖中心的固定邻域覆盖剩余支撑，越界的邻域由厚带处理。各挖盘的 $\int(\Omega-\omega)$ 是边界 $-Tv$ 的环量，绝对值至多 $C b_i^2 e^{-d_i}$，故其总误差用 (JU8) 吸收。由 (DU1) 首式及 (JU7) 首式得到
$$
 \int_{U_D}\big(|(D_1+iD_2)P|^2+(B-T/2)^2\big)
       \le C(s-1)N_D+C a(D) W_R^*+o(W_R^*).
$$
因 $N_D=O_D(W_R^*)$，用任意更大固定 $D'$ 后令其趋于无穷，左端为 $o(W_R^*)$。余下中心中距圈小于 $W$ 者个数为 $o(W_R^*)$，其固定半径 $H$ 盘内平方积分之和由内界亦为小量。其余中心的这些盘在 $D'>\max(D,2H)$ 时都包含于 $U_{D'}$，重数有固定上界。故 JU7 关于任意固定半径邻域的局部自对偶极限和余项正性仍适用。为明确 (JU10) 的边缘误差，离外圈不超过 $2W$ 的部分有
$$
      \int |R_{\rm loc}|=o(W_R^*),\qquad
                     \int_{\partial D_R}|X_{\rm loc}|=o(W_R^*) .
$$
这里 $R_{\rm loc}$ 与 $X_{\rm loc}$ 是 JU4 的 $R,X$。在 $|P|\ge1/2$ 用 $X=Q(h)\nabla h$、$Q(h)=O(h)$ 及 $\Delta h$ 的方程，得 $|R_{\rm loc}|+|X_{\rm loc}|\le C e_s$（在 $h$ 近零时，其他点利用内界和 $T$ 下界）。其余处 $T$ 有正下界且两量有界。圈上的能量由 (DE2) 逐弧估计。

对剩余区域作 JU7 的 Voronoi 分割。位于 $D_R$ 外的最近中心只会在距离中心超过 $2W$ 时起作用，故这些部分由 $C R^2 e^{-cW}$ 控制，选窗时让该量也为 $o(W_R^*)$。其余中心按原证明使用，常数一致。因此 (JU10)、(JU11) 的右边只再多 $o_D(W_R^*)$。再由 (DU1) 第二式，
$$
 c(D_0)N_{D_0}+c_1\sum_{i\in G_D}w_i e^{-(\sqrt{s}-1)d_i}
     \le C a(D)W_R^*+o_D(W_R^*).
$$
这正是 (JU12) 的形式。对固定 $D$ 先沿序列取极限再令 $D\to\infty$，由 JU8 的带权抽取得一个远离窗边的正则中心，其 $d=d_i$ 满足 $(s-1)d\to\infty$，半径 $2d$ 内所有中心均为正则且最近邻距至少 $d/10$。

### DU3　排除所取中心

JU9 的作用只在这一个中心处。(WC1)–(WC3) 及其后的 Voronoi 卷积表示 对无限网也成立，因源有界、核可积、齐次有界解为零。所有远部求和估计只用每层 $O(k+1)$ 个中心和指数尾。$2d$ 内网点数一致有界，定性单核收敛由 DU1 所述联合极限保证。因此两圈数据和 (WC10) 的严格正差完全不变。

末步中，保留内圈以内的场并在外部接真空尾的一支为正一度，能量至少 $\gamma(s)$。另一支保留外圈以外的场（外施度负一的规范），内部补成无核场，由 (DE1) 相对能量至少 $-\gamma(s)$。第二份相对能量为 $E_{\rm fill,i}-E_s(U;D_b)$，与第一份相加为 $E_{\rm fill,e}+E_{\rm fill,i}-E_s(U;D_b\setminus D_a)$，所有项均有限。相加所得环带比较与 (WC10) 严格正差矛盾。这里外圈相位度恰一，因为中间无零点，外圈上的相位逆可沿射线延续，无需定义无穷远总度。推得固定右邻域内 (DE1) 同样只容许真空和正单核。反向由 JU 和截断如 DE。
