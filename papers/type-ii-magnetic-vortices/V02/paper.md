### 第二卷　排斥能、横向强制性与低谱

下文的“正文”“第三版”“主稿”均指第一卷。跨卷公式沿用各章编号，其中规范拼接章的纯数字编号仅限章内。变量与参数范围以所在章定义为准。本卷第一章的 PS、PU 分别对应先前单行稿的 S、U。

#### 多核排斥的尺度与固定净度下的精确首项

《二型平面磁涡旋的尖锐度数界与下临界场结晶》的补充推导。本文依赖主稿第三版第五至八节的定价与取整、(P13)、(A2) 和主稿所引 [V3, DA2]。前三节处理最短边，第四、五节推广至整树及成对作用，第六节计算固定净度下的精确首项，第七节去掉净度上限并提出相对误差估计。各处选点均指主稿 (A3) 证明里由加权运输和同分支连续排列取得的点。

固定 $s>1$。对 (P13) 场按第八节 (A3) 选取 $n\ge2$ 个点，允许其余正负度点。令 $d$ 为所选点间最小欧氏距离，$\delta=E_s-n\gamma$。首先证明
$$
             \delta\ge c_s\,e^{-d}/\sqrt{1+d}.                    \tag{PS1}
$$
常数与总度、零点数无关。树边积分单独在大距离处只给 $e^{-d}/d$ 的尺度。这里利用垂直平分线附近的能量恢复半次幂。前三节先证最短边，第四节再推广至整棵欧氏树。

##### 1　小误差的刚性

反设 $\delta=o(e^{-d}/\sqrt{1+d})$。由 (A3)，$d\to\infty$。按第七节取 $H(\tau)=L$，$\nabla L=fN$。有 $\inf\Lambda>0$。确当 $K\ne0$ 时由 $\Lambda\ge(s-1)K^2$；若 $K=0$，(C1) 中两项均严格，因为 $G_{1/2}>0$ 及 $S+j/3< m$，另一方向的 $N>-m$ 亦严格。再用 $K(0)>0$ 和无穷端 $K,\dot K\to0$ 即得。

记 $Q=\sqrt{1-K^2}(F(\tau)^2-f^2)/2$。有 $\|Q\|_{H^1}\le C_s\sqrt\delta$。以下省略单核的自变量 $\tau$，每个误差均为全平面 $L^2$ 范数 $O_s(\sqrt\delta)$，
$$
 B_V=b+\mathrm{err},\quad \nabla f=pN+\mathrm{err},\quad
 f\omega=XN^\perp+\mathrm{err},\quad
 j=f^2\omega=-\nabla^\perp b(\tau)+\mathrm{err}.
$$
由 (P11)–(P13) 和 $KX=p-g/F$ 即得。$b$ 对 $L$ 的导数为 $-X$，包括原点右极限。


在任意一列平移中，如果原点 $\tau$ 有界，则 $L$ 的一 Lipschitz 性给出局部一致子列极限，故 $\tau$ 也有连续极限 $\tau_*$。$b(\tau)$ 局部 $H^1$ 有界。磁流恒等式
$$
 \operatorname{curl} j=2\nabla f\times f\omega-f^2 B_V
$$
在零点外成立，右侧由有界局部能量可积，因场光滑与零集有限亦为全域分布等式。于是 $-\Delta b(\tau_*)=(2pX-F^2 b)(\tau_*)$。且 $\nabla b(\tau)$ 在局部强收敛。具体地，用紧支截断乘 $b(\tau)-b(\tau_*)$ 测试，$j+\nabla^\perp b(\tau)$ 的误差趋零，旋度右端在固定盘有界于 $L^1$，而差一致趋零。测试可先以光滑逼近实现。由 $|\nabla b(\tau)|=X(\tau) f$ 及 $f^2-F^2\to0$ 的局部收敛，有 $|\nabla b(\tau_*)|=F(\tau_*)X(\tau_*)$。

极限不可能恒零时钟，否则拉普拉斯方程右端为 $2p(0)^2>0$。在正时钟开集内由方程自举及反演，$\tau_*$ 光滑，$|\nabla\tau_*|=1$。由 $(FX)'=2pX-F^2 b-FX/r$ 得 $\Delta\tau_*=1/\tau_*$。在二维这给出 $\nabla^2(\tau_*^2/2)=I$。任一正分支上 $\tau_*$ 必为到一个点的距离，该分支边界只能在此点，故分支是整个去心平面。因此对任何固定 $a$，$\{\tau\le a\}$ 的每一连通子集的直径在小 $\delta$ 时一致有界。若否，平移到子集内一点，极限径向时钟在半径 $2a+2$ 的圆上严格大于 $a$，违背连通性。


##### 2　晚发源不缩短中区距离

记 $L_*$ 为到选中点集的 $f$ 距离。所有选中点零价。对各播种正点 $z_i$ 置 $a_i$ 为出发费，$d_i=L_*(z_i)$。对费用 $t>0$，在正半轴取并集
$$
 J_t=\bigcup_{a_i< t} (d_i-(t-a_i),d_i+(t-a_i))\cap[0,\infty).
$$
有 $L_*(\{L< t\})\subset J_t$。每个区间都含种点的投影，故每个不含零的区间分支至少对应一个不含选中点的实际分支，数量至多 $m(H^{-1}(t))-n$，由 (A3) 的取整论证得到。总长从零开始分段线性增长，其导数几乎处处至多 $1+2(m-n)$。若在 $T$ 有 $m=n$，则并集连通，故
$$
 L< T\ \Longrightarrow\ L_*\le T+2\int_0^T(m(H^{-1}(t))-n)\,dt.          \tag{PS2}
$$

由 [V3, DA2] 单核尾，$X\sim b\sim c_s K_0(r)\sim c_s\sqrt{\pi/2}e^{-r}/\sqrt r$，$R=p/X\to0$。因此 $g=r\int_r^\infty X^2(1-R^2)d\rho/\rho\sim X^2/2$。第七节的定价式以 $Y\sim X/2$、$h\to1$ 得 $\beta_*-g\ge c X$ 于远端；原点由 $L_{\rm rad}=(su-Rb)/X$ 的正极限，$\beta_*-g\ge c F^3$，这里不能直接用 $F$ 比较。故只在 $t\ge H(1)$ 上使用该式控制 $dt$ 积分。下段说明如何去除零端障碍。


由 (P13)，取 $T_0\in[H(1),H(2)]$ 使 $m=n$。此时每个实际分支内都有选中点，且由第一节直径一致有界，故所有已启动的 $d_i$ 一致有界。因而 $|J_{T_0}|\le C_s$。在 (PS2) 从 $T_0$ 开始积分，右侧只需多加固定常数。对每个固定 $C$，有
$$
 \int_{T_0}^{H(d/2+C+2)}(m-n)\,dt
       \le C_{s,C}\,\delta e^{d/2}\sqrt d=o(1).
$$
因此只要 $L\le H(d/2+C)$，即可在 $[\max(T_0,L)+1/4,\max(T_0,L)+1]$ 中选一个 $T$ 使 $m=n$，得到 $L_*\le L+B_s$。这里 $B_s$ 与所取固定的 $C$ 无关，只有充分大距离门槛可依赖 $C$。

现在从某个选中点向 $x$ 取费用不超过 $L_*(x)+1$ 的路径，$L(x)\le H(d/2+C)$。令 $r$ 表示沿路径的累计费用经 $H^{-1}$ 所得时间。在 $r\le1$ 的初段，$\tau\le1$，故起点到该段终点的欧氏距离一致有界。其后 $F(r)\ge F(1)$ 且 $r\ge\tau$，这个方向要求留意：实际费用沿任意回溯路径可能比最早时间大。由上面的 $L_*\le L+O_s(1)$，对取至误差一的路径，每个前缀也至多比其终点的 $L_*$ 多一。于是凡累计费用超过固定常数 $C_0$，则 $\tau\ge1$ 且 $\tau\ge r-C_1$（上节可将固定上限常数 $C$ 扩大）。初段延长到 $C_0$ 后仍在某固定 $\{\tau\le a\}$ 内，直径仍有界。


以 $a$ 表示累计费用，对前缀把适用上限增大固定的 $B_s+2$，取 $C_2=B_s+1$、$C_0=C_2+H(1)$ 使后段 $a\ge C_0$ 有 $L\ge a-C_2\ge H(1)$。沿路径
$$
 \frac{d}{d\ell} H^{-1}(a-C_2)=\frac f{F(H^{-1}(a-C_2))}
 \ge (1-C_s |Q|)_+ .
$$
设起点到 $x$ 直线距离为 $l$。对非负截断下界应用一维面积公式，投影到此线，后段贯穿长度至少 $l-O_s(1)$ 的区间，每个坐标处的损失用垂直线上 $|Q|$ 的上确界控制。一维 Sobolev 界、Fubini 和 Cauchy 不等式给出总损失至多 $C_s\sqrt{l\delta}$。$Q$ 连续，故几乎每条线上的 $H^1$ 代表正是所用的点值。由 $H(r)=r+O_s(1)$，得
$$
             l\le L(x)+O_s(1)+C_s\sqrt{l\delta}.
$$
先得 $l=O(d)$，再得最后项为 $o(1)$。反向由直线费用不超过欧氏长度，$L(x)$ 不超过最近选中点距离。故 $\tau$ 与最近选中点的欧氏距离在上述范围内相差有界。

##### 3　垂直平分线的矛盾

令最近点对在 $(\pm d/2,0)$，其他选中点到中点距离至少 $\sqrt3 d/2$。在垂直线段 $\{(0,y):|y|\le\sqrt d\}$ 上，半径 $M$ 的每个固定邻域内，$\tau=d/2+O_{s,M}(1)$。记 $\lambda=b(d/2)$。在此线段上可选择中心，使任一固定半径盘内第一节各误差及 $Q$ 的平方积分总和均为 $o(\lambda^2)$。确由平移平均，半径 $M$ 的盘对应均值至多 $C_s M\delta/\sqrt d=o(\lambda^2)$，再取缓慢发散的半径。


平移至这些中心，写 $b(\tau)/\lambda$。函数局部有界且等 Lipschitz，因为 $X/\lambda$ 在各固定盘有界。取局部一致极限 $v>0$。由 $p=o(X)$ 和第一节的恒等式，在每个固定盘上有
$$
 B_V/\lambda\to v,\quad f^2\to1,\quad
 \|\nabla f\|_2=o(\lambda),\quad \|f\omega\|_2=O(\lambda),
 \qquad j/\lambda+\nabla^\perp b(\tau)/\lambda\to0
$$
其中函数收敛均在 $L^2$。故 $\Delta v=v$，并如第一节以截断差测试得梯度局部强收敛。由 $X/b\to1$ 和 $|\nabla b(\tau)|=Xf$ 得 $|\nabla v|=v$。于是 $\log v$ 调和且梯度模为一，必为仿射函数。但在任意固定 $(x_1,x_2)$ 处 $H(\tau)$ 至多为最近端点距离，后者不超过 $d/2-|x_1|+1+o(1)$。所以 $v(x_1,x_2)\ge c_s e^{|x_1|}$。两端同时增长不可能。矛盾即证 (PS1)。


##### 4　同时控制整棵欧氏树

在 (A3) **所指定的取整**下，对任一欧氏最小生成树 $\mathcal T$ 和 $\varphi(d)=e^{-d}/\sqrt{1+d}$，有仅依赖 $s$ 的常数 $a_s>0$ 使
$$
             E_s-n\gamma\ \ge\ a_s\sum_{e\in\mathcal T}\varphi(|e|).        \tag{PS3}
$$
重合点按重数保留，零边按 $\varphi(0)=1$ 计。证明将上面两种误差分开。设 $\rho$ 是第一节四个场误差的平方再加上 $|Q|^2+|\nabla Q|^2$，$\int\rho\le C_s\delta$。把自变量换为费用 $t=H(r)$，记 $w(t)=(\beta_*(r)-g(r))/F(r)$，$t\ge H(1)$ 时 $w(t)\ge c(s)e^{-t}/\sqrt{1+t}$。记 $N(t)$ 为 $\{L< t\}$ 内不含任何选点的分支数，(A3) 的取整保证 $N(t)\le m(H^{-1}(t))-n$。因此 $\int wN\le\delta/(2\pi)$。

对长 $d$、中点为 $z$ 的树边，任一不等于它的长度至多为 $d$ 的树边，中点与 $z$ 相距至少 $(1-1/\sqrt2)d$。事实上删去长边，短边的两端在同一侧，长边在另一侧的端点到短边两端的距离均至少为 $d$。若两中点过近，按平方平均这个端点到短边一端距离至多为中点间距加 $d/\sqrt2$，矛盾。特别 $U_e=B(z,d/10)$ 逐边不交，同一二进尺度的 $V_e=B(z,2d)$ 有绝对有界重数。设 $N_e(t)$ 计 $N(t)$ 中整个分支位于 $V_e$ 的个数。

反设有一列 $\delta=o(\sum_e\varphi(d_e))$。以 $\varphi$ 为权抽取边。(A3) 使任一有界长度范围的权重占比趋零。由上述重数性质可选出一条边，沿序列有 $d\to\infty$ 且同时
$$
 \int_{U_e}\rho=o(\varphi(d)),\qquad d^3\int_{V_e}\rho=o(1),\qquad
 \int_{H(1)}^{3d/4}N_e(t)\,dt=o(1).                                     \tag{PS4}
$$
确将第一项除以 $\varphi$，另两项不动，三项对 $d\ge 4$ 的未归一化加权总和均为 $O_s(\delta)$。第二项的尺度系数 $d^3\varphi(d)$ 可按二进尺度求和。第三项用 $\varphi(d)/w(t)\le C_s e^{-d/4}$，逐层对任一分支取其中一点估算覆盖重数再求和。分支计数可由源点的连通关系及到外部的首次接触阈值求得，故可测。第一项则用不交性。

将所取边写成 $(\pm d/2,0)$。因删边割的最短性，两端半径 $d$ 的开盘的交不含任何选点。对任一 $y=(0,y_2)$，$|y_2|\le\sqrt d$，盘 $P=B(y,d/2-2)$ 位于此交内。令 $D(x)$ 为按 $f$ 到 $P$ 外部的距离，盘外取零。欲证统一估计
$$
                 D(x)\le L(x)+B_s\qquad (L(x)\le 2d/3).                 \tag{PS5}
$$
沿用 (PS2) 的投影，把 $d_i$ 换成 $D(z_i)$，再添上 $[0,t)$ 这个基区间。此时每个不含零的区间分支仍对应至少一个完整实际分支，其 $D$ 值全部严格正，故它包含于 $P$ 且不含选点。区间总长导数至多为 $1+2N_e(t)$。由 (PS4) 在 $[H(1),H(2)]$ 内取 $T_0$ 使 $N_e(T_0)=0$。任一已启动源若在 $P$ 内，其分支必出 $P$，而该源处 $\tau\le2$。第一节局部紧性证明仅需固定盘内 $\int\rho\to0$，由 (PS4) 适用于 $P$ 内任一平移中心。该分支直径一致有界，故所有这些源的 $D$ 值一致有界。在 $T_0$ 区间总长一致有界。再由 (PS4) 从 $[\max(L(x),T_0)+1/4,\max(L(x),T_0)+1]$ 取 $T$ 令 $N_e(T)=0$，积分即得 (PS5)。

若 $|x-y|\le M$，$M$ 为任意固定数，则 $L(x)\le d/2+O_M(1)$。由盘边取一条到 $x$、费用在 $D(x)+1$ 以内的路径，舍去最后进入前的部分。累计费用 $a$ 在各前缀末端至多为该点 $D+1$。因此沿全路径 $L\ge a-B_s-1$，在 $L>2d/3$ 的部分由总费用上界也成立。令 $C_2=B_s+1$，$C_0=C_2+H(1)$。初段 $a\le C_0$ 的位移一致有界。若路径起点 $L\le C_0+H(1)$，整段时钟有界，应用局部直径界。否则初段 $L\ge H(1)$，故 $f\ge F(1)(1-C_s|Q|)_+$，直接作第二节的投影估计。所用垂线可用 $V_e$ 内截断、在 $B(z,d)$ 上等于一的 $Q$，由 (PS4) 每次的损失至多 $C_s\sqrt{d\int_{V_e}\rho}=o(1)$。后段对 $H^{-1}(a-C_2)$ 作完全相同的投影。得
$$
 d/2-O_{s,M}(1)\le |x-\text{路径起点}|
                   \le D(x)+O_s(1)\le L(x)+O_s(1).
$$
故 $\tau=d/2+O_{s,M}(1)$。由 (PS4) 第一项，可在垂直线段上如第三节选平移中心，使每个固定盘的误差为 $o(\lambda^2)$。两端点给出同样的下障碍，极限同时满足 $\Delta v=v$、$|\nabla v|=v$、$v\ge c(s)e^{|x_1|}$，仍然矛盾。故 (PS3) 成立。这里未求最优系数，盘和删边几何特用于欧氏树。


更精确地，若 $\mathcal R$ 表示 (P13) 剔除 $2\pi\int g(m-b_0)$ 后的右边，以上 $\rho$ 与 $wN$ 的积分只用 $\mathcal R$ 支付。若不存在 $c,D>0$ 使
$$
                 \mathcal R\ge c\sum_{e\in\mathcal T,\ d_e>D}\varphi(d_e),
$$
则取门槛趋于无穷，仅在门槛以上加权取边，一样得到 (PS4) 和矛盾。因而 (A3) 所有项的系数均可保留。这里及上文局部直径界对 $\overline P$ 中心有效，所有用来平均的盘取 $M+\sqrt d< d/10$ 即可。

##### 5　推广到场本身定义的距离，及两两作用

令 $\mathcal T_f$ 是依 $d_f$ 构造的最小生成树，则有同一量阶的估计
$$
                \delta\ \ge\ c(s)\sum_{e\in\mathcal T_f}\varphi(d_f(e)).       \tag{PS6}
$$

先记 $k_f(t), k_E(t)$ 为以 $d_f$、欧氏距离分别取阈值 $t$，连接距离至多 $t$ 的顶点所得分支数。$n-k$ 各自等于相应树的短边数。以下常数固定，允许依赖 $s$。对 $t$ 足够大，把欧氏阈值取成 $t+2C$。称一个欧氏分支活跃，若它有点与别支的点满足 $d_f\le t$。令活跃支数为 $A(t)$，则
$$
 n-k_f(t)\le n-k_E(t+2C)+A(t).
$$
确先加上全部欧氏边再添 $d_f$ 边，仅活跃分支会被合并。

每个活跃分支选一条上述路径，费用至多 $t+1$，取第一次到本分支点集欧氏距离 $t/2+C$ 的位置 $y$。该位置到其他分支的距离亦至少 $t/2+C$。由两侧较短段和所有选点零价，$L(y)\le(t+1)/2$。有常数 $C,\epsilon>0$ 及 $T$ 使任何 $t>T$、任何具有上述空盘及上界的 $y$ 均满足
$$
 t^3\int_{B(y,2t)}\rho+
        \int_{H(1)}^{3t/4} N_{B(y,2t)}(u)\,du\ge\epsilon.                 \tag{PS7}
$$
此处 $N_V$ 仍计整个处于 $V$ 的无选点分支。若否，可取 $C_j\to\infty$，$t_j>j(1+C_j)$，左侧趋零。第四节 (PS5) 的区间论证及初段、后段投影取 $P=B(y,t_j/2+C_j)$，无须 $U_e$ 误差。因半径至多 $2t_j/3$，外盘和初段定常数可统一取定。路径总费用由 (PS5) 至多 $(t_j+1)/2+B_s+1$。得到 $t_j/2+C_j\le L(y)+O_s(1)$，矛盾。

固定 $t$，这些 $B(y,2t)$ 有绝对有界重数，因为对应分支中各有点距 $y$ 恰 $t/2+C$，这些点分属不同分支，间距大于 $t+2C$。将 (PS7) 对所选中心相加即得
$$
 A(t)\le C_s\mathcal R\big(t^3+e^{3t/4}\sqrt{1+t}\big).
$$
对 $t>T$ 乘 $-\varphi'(t)$ 积分，活跃支项可积，欧氏树项由 $\varphi((r-2C)_+)\le C'\varphi(r)$ 和 (PS3) 控制。小 $t$ 由 $d_f$ 树的 (A3) 控制。分层即得 (PS6)。

对欧氏间距下界 $b>0$ 的所选点集 $X$，还有
$$
                     \delta\ge c(s,b)\sum_{i< j}K_0(|x_i-x_j|).             \tag{PS8}
$$
令 $h_i$ 是第 $i$ 个点到其余点的最小欧氏距离。每对归给 $h_i$ 较小一端，平手按标号。归给 $i$ 的点相互及距 $i$ 至少 $h_i$。半径 $h_i+k$ 至 $h_i+k+1$ 的环内至多 $C_b(1+k)^2$ 个，故其全部环合计至多 $C_b\varphi(h_i)$。每个点在最小生成树中至少有一条长为 $h_i$ 的入射边，否则加其最近边可严格改进。因此 $\sum_i\varphi(h_i)\le 2\sum_e\varphi(d_e)$，(PS3) 即证。$b$ 趋零时不求一致常数，因为 $K_0$ 在零处发散。取无额外异号点而仅有给定互异单零点的光滑截模场，则选出的点恰是全体零点。此时下界是对所有场的比较，没有用预设的远隔约化流形假设。


##### 6　固定净度的精确第一项

对任意固定 $n\ge2$，给 (A3) 选出的点集 $X$ 记最小欧氏间距为 $d$。允许其余零点的个数随 $d$ 发散，正负均可。主张在 (P13) 的光滑场类中
$$
 E_s-n\gamma\ \ge\ A_s\sum_{\{i,j\}}K_0(d_{ij})-o_{s,n}(\varphi(d)),
 \quad d\to\infty.                                      \tag{PS9}
$$
这里 $d_{ij}=|x_i-x_j|$，$A_s=2\pi c_s^2$，$c_s=\lim_{r\to\infty} b(r)/K_0(r)$。单核常数由 [V3, DA2] 的正径向源给出。先取 $\delta\le C_{s,n}\varphi(d)$，否则上式自动成立。下面各估计可对任何这样的序列证明。令 $\epsilon=d^{-6}$，指数小于任意固定多项式精度的误差记为 $\mathfrak e$，仅用于估计，系数可依赖 $s,n$。

###### 6.1　时钟到选点距离的高精度比较

令 $R(x)=\operatorname{dist}(x,X)$。有
$$
 |\tau(x)-R(x)|\le C\epsilon
 \quad\text{若}\quad\min(\tau(x),R(x))\le 3d/5.                          \tag{PS10}
$$
先对任一长不超过 $2d$ 的线段考虑 $H^{-1}(L+\alpha^2)$。取 $\alpha=\epsilon^2$。因 $F$ 递增、$|f-F(\tau)|\le C|Q|^{1/2}$，沿线导数的绝对值至多为 $1+C\alpha^{-1}\sqrt{|Q|}$。第二节的垂线限制界使超出的积分为 $\mathfrak e$，且 $H^{-1}(L+\alpha^2)-\tau\le C\alpha$。故
$$
          |\tau(x)-\tau(y)|\le |x-y|+O(\epsilon^2),\qquad |x-y|\le2d .
$$

对于每个固定 $a$，$\{\tau\le a\epsilon\}$ 的任意连通子集直径为 $O_a(\epsilon)$。确以此集合中任一点为原点，放大 $1/\epsilon$，令 $T(y)=\tau(x+\epsilon y)/\epsilon$，上式保证可抽出局部一致收敛子列，极限为一 Lipschitz 函数 $T_*$。写 $a_0=p(0)=X(0)$，此处 $X(r)$ 为径向速度函数。缩放后的
$$
 U(y)=[b(0)-b(\tau(x+\epsilon y))]/\epsilon^2
                   \longrightarrow a_0^2 T_*^2/2 .
$$
第一节的磁流恒等式给出 $\Delta_y U_*=2a_0^2$。具体地，$j(x+\epsilon y)/\epsilon-\nabla_y^\perp U\to0$ 于局部 $L^2$，旋度右端的两因子 $\nabla_x f,f\omega$ 分别为 $pN,XN^\perp$ 加局部 $L^2$ 小量，$f^2B_V\to0$ 于局部 $L^1$。又 $f(x+\epsilon y)/\epsilon-a_0T\to0$ 于局部 $L^2$，由 $Q$ 界及原点展开即得。故用第一节的截断差测试得梯度强收敛及 $|\nabla U_*|=a_0^2T_*$。与第一节同理 $T_*$ 为到一点的距离，在半径 $2a+2$ 的圆上大于 $a$。这给出直径断言。

第二节取 $T_0\in[H(\epsilon),H(2\epsilon)]$。对费用 $t\in[H(\epsilon),H(2d/3)]$，$w(t)\ge c\min(\epsilon^2,e^{-2d/3}/\sqrt d)$。因此该段 $m-n$ 积分为 $\mathfrak e$，可令 $m=n$ 于 $T_0$。每个已启动源与一个选点相距 $O(\epsilon)$，沿此线段时钟为 $O(\epsilon)$，$f\le F(\tau)+C\sqrt{|Q|}$ 给费用 $O(\epsilon^2)$。故 $|J_{T_0}|=O(\epsilon^2)$。对每个 $L\le H(0.64d)$，在 $[\max(L,T_0)+\epsilon^2,\max(L,T_0)+2\epsilon^2]$ 内再选 $m=n$ 的时间。区间投影给
$$
                   L\le L_*\le L+C\epsilon^2 .
$$
若 $\tau(x)\le0.61d$，取从选点到 $x$ 费用在 $L_*(x)+\epsilon^2$ 内的路径，沿每个前缀有 $a-C_1\epsilon^2\le L\le a$，其中 $a$ 为累计费用。至费用 $C_1\epsilon^2+H(\epsilon)$ 的初段位移为 $O(\epsilon)$。后段如第二节投影，导数下界换成 $(1-C\epsilon^{-2}|Q|)_+$。若总位移为 $l$，得
$$
 l\le\tau(x)+O(\epsilon)+C\epsilon^{-2}\sqrt{l\delta}.
$$
这里 $H^{-1}(a-C_1\epsilon^2)$ 在终点至多为 $\tau(x)$。先得 $l=O(d)$。反向由直线段给 $\tau\le R+O(\epsilon^2)$，因此 (PS10) 成立。


###### 6.2　合并时的曲率损失

以 $\mathscr S$ 表示 (P13) 中面积平方项（含 $1/2$），$\mathcal I_G$ 表示 (P9) 中把 $g$ 换成测试函数 $G$ 的被积式。对光滑 $0\le G\le g$ 之紧支测试，因 $\mathcal I$ 关于测试线性，在 (P11)、(P12) 中只对 $g-G$ 使用 (P9) 及 $m\ge b_0$，再用 $m\ge n$ 和 $\beta_*\ge g$ 得
$$
           \delta\ge\mathscr S+2\pi n\int G-\int\mathcal I_G.              \tag{PS11}
$$
择 $G(r)=g(r)\eta(r-d/2)$，$0\le\eta\le1$ 光滑紧支，固定后令 $d\to\infty$。在相关环内 $G,G',G''=O_\eta(e^{-d}/d)$，由径向公式得到。令 $\lambda=b(d/2)$，则 $\lambda^2\sim\pi c_s^2 e^{-d}/d$。由 (PS10)，涉及的环面积 $O_{\eta,n}(d)$。有
$$
              \int\mathcal I_G=-\int G'(R)+o(\lambda^2\sqrt d).
$$
将 $G'(\tau)$ 换成 $G'(R)$ 的误差为 $O(\lambda^2 d\epsilon)$。把 $f^2/F^2$ 换成一用 $Q$ 的平方积分界。其余项由 $p$ 的指数尾和 $\|\nabla f-pN\|_2$ 控制。

在各 Voronoi 区域内积分 $\operatorname{div}(G(R)\nabla R)$。公共边 $\Sigma_{ij}$ 上两侧外向导数和为 $d_{ij}/R$，从而
$$
 2\pi n\int G+\int G'(R)
   =\sum_{i< j}\int_{\Sigma_{ij}}G(R)d_{ij}/R\,d\ell
        +2\pi n\int G-\int G(R)/R .
$$
末两项之和非负，因为每个完整圆环的积分给 $2\pi\int G$。取子列使各 $d_{ij}-d\to a_{ij}\in[0,\infty]$。仅对 $a_{ij}<\infty$ 的对求和。在各对连线中点取坐标，第一轴沿连线，第二轴坐标写作 $\sqrt d\,z$。固定有界的 $z$ 所给的中垂线段整个属于公共边，因第三点到中点至少为 $(d^2-d_{ij}^2/4)^{1/2}$。在此 $R=d_{ij}/2+z^2+o(1)$ 且 $2g(r)\sim b(r)^2$。由非负性和 Fatou，先取极限再使 $\eta$ 在越来越大的区间上为一，得
$$
 \liminf\frac{\delta-\mathscr S}{\lambda^2\sqrt d}
                 \ge \sum_{i< j}e^{-a_{ij}}\int_{\mathbb R}e^{-2z^2}\,dz .   \tag{PS12}
$$


###### 6.3　磁流平方的另一半

上述各对的固定 $(x,z)$ 矩形在原平面最终互不相交，$x$ 表示第一坐标。若两对共端点，中点相距至少 $d/2$，否则用上段第三点界再扣另一条半边即可。在矩形上由 (PS10) 和端点距离展开，
$$
 b(\tau)/\lambda\longrightarrow h(x,z)=e^{-a_{ij}/2-z^2+|x|}
$$
一致成立。各量在矩形中用 $dx\,dz$ 度量，记 $\nabla_d=(\partial_x,d^{-1/2}\partial_z)$。因 $\mathscr S=O(\lambda^2\sqrt d)$ 且第一节误差受同阶控制，有
$$
 \|D\|_2+\|\nabla_d f\|_2+\|f\omega\|_2+\|B_V\|_2=O(\lambda).
$$
此处 $D=(F^2-f^2)/2$。设
$$
 P_d=(B_V-\Psi)/\lambda,\qquad T_d=(f\omega+\nabla_d^\perp\Psi/f)/\lambda .
$$
有 $B_V/\lambda=P_d+b(\tau)/\lambda+o_{L^2}(1)$ 及
$$
 j/\lambda=fT_d-\nabla_d^\perp(b(\tau)/\lambda)+o_{L^2}(1).
$$
因为 $K,K'\to0$，$\nabla_d\tau$ 一致有界且 $\nabla_d D=O_{L^2}(\lambda)$。取弱极限 $P,T$。有 $f\to1$ 于 $L^2$，故 $fT_d$ 与 $T_d$ 分布极限相同。用磁流恒等式得 $\operatorname{curl}_d(j/\lambda)+B_V/\lambda\to0$ 于 $L^1$，即
$$
       P+\partial_x T_2=-(1-\partial_x^2)h
                    =2e^{-a_{ij}/2-z^2}\delta_{\{x=0\}} .                  \tag{PS13}
$$
可沿所有有界矩形同时取子列，极限在全平面有有限平方积分。用 $e^{-a_{ij}/2-z^2-|x|}$ 测试 (PS13)，由 $H^1$ 逼近并对 $P,T_2$ 配方得
$$
             \frac12\int (P^2+|T|^2)\,dx\,dz\ge e^{-a_{ij}}\int e^{-2z^2}\,dz .
$$
矩形不交及弱下半连续给 $\mathscr S/(\lambda^2\sqrt d)$ 的下极限至少为这些项之和。与 (PS12) 相加，两半合计为 $2\sqrt{\pi/2}\sum e^{-a_{ij}}$。因 $2\sqrt{\pi/2}\lambda^2\sqrt d\sim 2\pi c_s^2 K_0(d)$，这正是 (PS9)。


###### 6.4　给定单零点的上下界合一

取有限个给定相异点，约束零集恰为它们，局部度全为正一，取 (P13) 第二类场。此时 (A3) 的选点无选择余地。[V3, DA2] 的未修正单核乘积场具有所需零集，模为各模之积，磁势相加。其相互作用由 (DA3) 给出。为积分 (DA2) 中的点态余项，可在各点半径 $3d$ 盘并内用 $O_{s,n}(d^2e^{-(1+6\tau_0)d})$，$\tau_0>0$ 为该卷的小常数。盘并外按单核尾直接对乘积和交叉项积分，得到 $O_{s,n}(d e^{-1.96\cdot3d})$。故此约束的下确界为
$$
                 n\gamma + A_s\sum_{i< j}K_0(d_{ij})+o_{s,n}(\varphi(d)).
$$
本结论限于指定的光滑场类和零集约束。仅要求在指定点取零会容许局部零度修补，不能由此推出相同结论。

##### 7　数量不受限的远隔排斥估计

在第六节的条件下去掉 $n$ 固定的限制，有
$$
       \delta\ge A_s\sum_{i< j} K_0(d_{ij})-n\,o_s(\varphi(d)),\qquad
       d=\min_{i< j}|x_i-x_j|\to\infty .                                   \tag{PU1}
$$
同样，对光滑截模、零集恰为指定点、局部度均为正一的约束，下确界满足上述渐近等式。此处误差按点归一化。若仅有一对靠近最小间距而点数很多，该误差不一定是相对误差。保留 (PS3)、(PS6)–(PS8) 的粗常数界。只讨论主稿 (A3) 取整所得点，允许额外混号零点的下界只在此意义下使用。

###### 7.1　每个选点的误差

**局部化。** 分离装填给每点相互作用和 $O_s(\varphi(d))$，故可假设 $\delta\le C_s n\varphi(d)$。以边长 $d$ 的方格铺平面，对每个中心 $z$ 取 $D_z=B(z,8d)$。记 $\epsilon=d^{-6}$，令好格满足
$$
 \int_{D_z}\rho\le \exp(-0.8d),\qquad
 \int_{H(\epsilon)}^{0.7d} N_{D_z}(t)\,dt\le \exp(-0.1d)
$$
各扩大盘有常数重数。对 $N$ 仍在每个分支内任取一点计数。由 $w(t)\ge c_s\min(d^{-12},\exp(-0.7d)/\sqrt d)$，坏格总数至多 $C_s n\exp(-0.15d)$，对充分大 $d$ 成立。

每个好格内，只要 $\min(R,\tau)\le 3d/5$，仍有 (PS10)。事实上第六节的直线界可在 $B(z,6d)$ 内逐段使用，用在 $D_z$ 内截断、在 $B(z,7d)$ 为一的 $Q$ 的垂线限制。缩放的直径界在 $B(z,5d)$ 的中心统一成立，只看固定倍数的 $\epsilon$ 盘。把 $L_*$ 改成到所选点集与 $B(z,4d)$ 外部之并的 $d_f$ 距离 $D$。如第四节投影，增加基区间 $[0,t)$，不含零的区间分支数至多为 $N_{D_z}(t)$。$T_0\in[H(\epsilon),H(2\epsilon)]$ 可使该数为零且 $N_{D_z}(T_0)=0$，此时盘内已启动源要么同支含选点，要么分支触及盘外，故实际 $D$ 值均为 $O(\epsilon^2)$。区间长度论证完全如 (PS10)，得 $D\le L+C\epsilon^2$ 于 $L\le H(0.64d)$。


若 $x$ 在该格内、$\tau(x)\le0.61d$，从 $D$ 的目标集合到 $x$ 取误差 $\epsilon^2$ 内的路径，最后一次自外进入时丢弃此前部分。沿所得路径费用 $a$ 满足 $a\le D+C\epsilon^2\le L+C'\epsilon^2$，当 $L>H(0.64d)$ 也由总费用界成立。令 $a_0=C'\epsilon^2+H(\epsilon)$。初段 $a\le a_0$ 的位移为 $O(\epsilon)$：若起点 $L\le a_0+H(\epsilon)$，整段处在某 $\{\tau\le C\epsilon\}$，用缩放的直径界。否则沿段有 $\tau\ge\epsilon$，对 $f\ge F(\epsilon)(1-C\epsilon^{-2}|Q|)_+$ 用垂线估计，得同界。后段对 $H^{-1}(a-C'\epsilon^2)$ 同理投影，整段位移至多为 $\tau(x)+O(\epsilon)$。起点不可能是 $4d$ 盘边，因此必为选点。反向仍用直线获得。这样对好格 (PS10) 的证明不要求坏格少于某个固定个数。

**曲率项。** $G$ 照 (PS11) 选。在好格上 (PS10) 保证支集只用 $n$ 个定宽环，总面积 $O_{\eta}(nd)$，故
$$
 \left|\int_{\rm good}\big(\mathcal I_G+G'(R)\big)\right|
                =o_\eta(n\lambda^2\sqrt d).
$$
这里用径向在环上的指数小量和 Cauchy 不等式，误差至多
$C_\eta\lambda^2[nd\epsilon+\sqrt{nd\delta}+nd\sup_{\operatorname{supp} G}p]$。
坏格总面积 $O(nd^2\exp(-0.15d))$，在其上直接以 $C_\eta\lambda^2(1+|\nabla f|)$ 控制，$\int|\nabla f|^2=O_s(n)$，同样可忽略。取固定 $M,Z>1$，限于 $d_{ij}\le d+M$ 的点对，数量 $O(n)$。取 $\eta=1$ 于 $[0,M/2+Z^2+1]$，记 $q_{ij}(z)=\exp(-(d_{ij}-d)/2-z^2)$。由第六节计算，展开在上述点对及 $|z|\le Z$ 一致，得
$$
  (\delta-\mathscr S)/(\lambda^2\sqrt d)
             \ge\sum_{d_{ij}\le d+M}\int_{-Z}^Z q_{ij}^2\,dz-o_{M,Z}(n).
$$


**磁流项。** 对固定 $M$ 及紧支光滑 $\zeta(x,z)$，取足够大矩形包含支集。所有相关对的矩形在平面上彼此不交，甚至相距至少 $cd$，所以与坏格相交的只有 $o(n)$ 个。只用其余矩形。取 $w_{ij}=\exp(-(d_{ij}-d)/2)\zeta$，以 $\Sigma$ 记这些矩形的求和。对第六节同一缩放量，有
$$
 \Sigma\int (|P_d|^2+|T_d|^2)=O(n),\qquad
 \Sigma\int(D^2+|\nabla_d f|^2+f^2|\omega|^2+B_V^2)=O(n\lambda^2).
$$
由 (PS10)，$b(\tau)/\lambda=q_{ij}(z)e^{|x|}+o(1)$ 一致成立。磁流恒等式除以 $\lambda$，其右侧失配 $2\nabla_df\times f\omega/\lambda+(1-f^2)B_V/\lambda$ 的累计 $L^1$ 范数是 $O(n\lambda)$。把 $fT_d$ 换成 $T_d$ 的代价也是 $O(n\lambda)$，$KD/\lambda$ 及梯度的累计 $L^1$ 代价是 $o(n)$。在磁流测试中，涉及 $b(\tau)$ 的项对测试函数作两次分部积分，横向二阶项有因子 $1/d$，故
$$
 \Sigma\int(P_d w_{ij}-T_d\cdot\nabla_d^\perp w_{ij})
         =2\Sigma\int q_{ij}(z)w_{ij}(0,z)\,dz+o(n).
$$
配方减去 $\tfrac12\Sigma\int(w_{ij}^2+|\nabla_d w_{ij}|^2)$ 即为 $\mathscr S/(\lambda^2\sqrt d)$ 的下界。先令 $d\to\infty$，再用 $H^1$ 下的紧支光滑逼近令 $\zeta\to\exp(-z^2-|x|)$。将曲率贡献加入再令 $Z\to\infty$，即对每个固定 $M$ 得到 (PU1) 对 $d_{ij}\le d+M$ 部分的估计，误差按 $n$ 归一。较远点对按宽一环的分离装填，总贡献不超过 $C n\varphi(d)\sum_{k\ge\lfloor M\rfloor}(2+k)^2\exp(-k)$。令 $M\to\infty$ 完成下界。

上界取 [V3, DA2] 同样的未修正乘积场。$3d$ 盘并内以其全局一致余项乘面积 $O(nd^2)$。盘并外由装填界 $\sum_i\exp(-0.08r_i)\le C$，故各单核尾与交叉之和的绝对值、乘积场的密度均受 $C_s\sum_i\exp(-1.88r_i)$ 控制，积分为 $O_s(nd\exp(-5.64d))$。最后 (DA3) 的余项按环求和为 $O_s(n\exp(-1.8d))$。这给出同量级误差的上界。


###### 7.2　相对误差版本

实际可以达到更强的、无密度下界的结论。仍令 $d\to\infty$，点数和点集直径均不限。置 $P_X=\sum_{i< j} K_0(d_{ij})$。有
$$
             \delta \ge (A_s-o_s(1))P_X .                                  \tag{PU2}
$$
对上面零集恰为所给点且局部度均为正一的光滑约束，$E_s$ 的下确界是 $n\gamma+(A_s+o_s(1))P_X$。以下证明里 $o(1)$ 相对总作用量，对所有这种有限点集一致。只需考虑 $\delta\le 2 A_s P_X$。

###### 按作用距离局部化

记 $h_i=\min_{j\ne i}d_{ij}$。有 $\sum_i\varphi(h_i)\asymp P_X$，因为每点的最近项可重复至多两次，反向见 (PS8) 的分配证明。对固定 $M>1$，称 $d_{ij}\le\min(h_i,h_j)+M$ 的对为近对。舍去非近对的损失至多 $C\sum_i\varphi(h_i)\sum_{k\ge\lfloor M\rfloor}(k+2)^2\exp(-k)$，仍按最近距较小端分配。

以下以参数 $l$ 代入上面局部论证中所有的 $d$，采用边长 $l$ 的格。好格证明本身不需要点间距下界，不需要点数界，也不使用 $\delta\le C_s n\varphi(l)$。因此对任意充分大 $l$，好格内仍有误差 $O_s(l^{-6})$ 的 (PS10)，只要求 $\min(R,\tau)\le0.6l$。坏格个数至多
$$
                    C_s\delta\exp(0.85l) .                                \tag{PU3}
$$
确由 $\int\rho+\int wN\le C_s\delta$ 及两项门槛分别得到 $\delta\exp(0.8l)$ 和 $C_s\delta\sqrt l\exp(0.8l)$ 界。特别此计数不随孤立点增加。小量缩放步骤只需这些误差指数小，局部盘可随中心平移。

###### 按时间排除孤立点的曲率成本

对紧支 $0\le G$ 设
$$
      \mathcal D(G)=2\pi\int G(r)m(r)\,dr-\int\mathcal I_G .
$$
由 (P9) 和分支净度，$\mathcal D$ 为正线性泛函，而且 $\delta-\mathscr S\ge\mathcal D(g)$。取平滑非负的单位分解 $\sum_{k\in\mathbb Z}\eta(r-k)=1$，$\eta$ 支于 $(-1,1)$。仅保留 $k\ge d/2-2$，写 $l=2k,\ G=g\eta(\cdot-k)$。任取有限个此类项之和不超过 $g$，故可相加再取极限。

须保留第三版 (P11)、(P12) 的等式，单独引用已放松的 (P13) 不足以恢复曲率差。直接有
$$
\delta-\mathscr S=2\pi\int(\beta_*-g)(m-n)+\mathcal D(g).
$$
对任一有限层集，余函数 $g-\sum G_k$ 非负，按 (P9) 同样截断两端可得 $\mathcal D(g)\ge\sum\mathcal D(G_k)$。因而不同层的删盘可以不嵌套，亦无需从跨层相交区域重复扣除面积能。


对 $h_i>l+10$ 的点，若闭盘 $\overline B(x_i,k+2)$ 只接触好格，删去该盘。这些盘不交且在内部 $R$ 为到该中心的距离。盘边上 $R=k+2$，故 $\tau>k+1$ 且在某邻域一致高于 $\operatorname{supp}G$。在每个被删盘内，该盘的 $2\pi\int Gm_{\rm in}-\int_{\rm in}\mathcal I_G$ 非负。为此把第六节的卷积仅在此盘取水平积分，所有相关子水平分支均相对紧于盘内，不碰盘边。卷积一致收敛，(W4) 的命中关系和 (W5) 的平面总转角逐盘成立。例外值仍只有有限个，取极限同第六节。若按第七节先用严格正密度逼近，盘边的严格分离仍在，连通见证仍限于盘内。故可按 (P9) 仅用盘内分支数，每支有正净度。对剩余域 $O$ 有 $m_{\rm out}\ge n'$，其中 $n'$ 为未删点数。这用到 (A3) 每个分支所选数不超过其净度，所有选点在任一正水平已出现。

记 $B_l$ 为坏格数。有
$$
              n'\le \#\{i:h_i\le l+10\}+C B_l .
$$
因为仍未删的远隔中心距某坏格至多 $k+2$，这些中心相互间距超过 $l$。在 $O$ 内 $R< k+2$ 只能由未删中心提供。由好格估计，$\mathcal I_G$ 和 $G'(R)$ 在好格中非零部分均在未删中心的宽度四的环上，面积至多 $C n'l$。坏格总面积至多 $l^2 B_l$。记 $b_l^2=\exp(-l)/l$。则
$$
 \left|\int_O (\mathcal I_G+G'(R))\right|
 \le C b_l^2\left[n'l(l^{-6}+\exp(-c l))+\sqrt{n'l\delta}
                  +l^2 B_l+l\sqrt{B_l\delta}\right].                        \tag{PU4}
$$
好格上同 (PS11)，坏格上改用 $|\nabla f|\le\sup p+|\nabla f-pN|$。用 $\sqrt{n'l\delta}\le l^{-2}n'l+C l^2\delta$ 及 (PU3)，对所有 $l=2k\ge d-4$ 的右端求和为 $o(P_X)$。确实
$\sum_l\varphi(l)\#\{h_i\le l+10\}\le C\sum_i\varphi(h_i)$，
而与坏格有关的系数为指数衰减乘固定多项式。


在 $O$ 的 Voronoi 分区中求和，删盘边界 $G(R)=0$，且 $\int_O G(R)/R\le2\pi n'\int G$。被删盘内部没有公共边。故 $\mathcal D(G)$ 至少为 (PS12) 之前的公共边积分之和扣去 (PU4)。相加时在任何公共边上 $R\ge d/2$，分解恢复整个 $g$。对长 $r=d_{ij}$ 的近对，中垂线上距中点不超过 $Z\sqrt r$ 的段位于公共边，因第三点距中点至少 $\sqrt{(r-M)^2-r^2/4}$。故先取固定 $M,Z$，有
$$
 \delta-\mathscr S\ \ge\
      \sum_{\rm near} b(r/2)^2\sqrt r\int_{-Z}^Z e^{-2z^2}\,dz-o(P_X),
$$
其中 $b$ 为实际单核磁场。令 $Z,M$ 依次发散即得一半系数。

###### 不同距离的磁流测试

固定 $M$。仍以每条近对自己的 $r$ 为尺度，在 $(x,\sqrt r\,z)$ 中取固定大小矩形。任意两近对中点相距至少 $c\max(r,r')$。共端点时用该端点最近距至少较长边减 $M$，另一短边也长于较长边减 $M$，第三边长度至少较长边减 $2M$。无共同端点时用上段第三点界减去短半边。于是矩形不交。在 $l=\lfloor r\rfloor$ 的格上排除碰到坏格的矩形，按中点间距和 (PU3)，被排除项总权至多 $C\delta\sum_{l\ge d-1}\varphi(l)\exp(0.85l)=o(P_X)$。

其余矩形在物理坐标上取测试 $w=b(r/2)\zeta(x,z)$，$\zeta$ 光滑紧支。由 (PS10)，$b(\tau)/b(r/2)=e^{|x|-z^2}+o(1)$ 一致。$\sum b(r/2)^2\sqrt r=O(P_X)$，故在矩形并上 $D,\nabla f,f\omega,B_V,1-f^2$ 及 $w,\nabla w$ 的平方积分都是 $O(P_X)$，且 $\|w\|_\infty+\|\nabla w\|_\infty=o(1)$。用 $w$ 测磁流，$V=f\omega+\nabla^\perp\Psi/f$，则
$$
 \int\left[w(B_V-\Psi)-\nabla^\perp w\cdot V\right]
          =-\int b(\tau)(1-\Delta)w+o(P_X).
$$
这里把 $V$ 换成 $fV$ 的误差用梯度上确界和两项平方积分界，旋度恒等式误差用 $w$ 的上确界，$KD$ 与其梯度用 $K,K'$ 一致小及 $L^2$ 估计。更明确地，

以下局部记 $T=f\omega+\nabla^\perp\Psi/f$，$P=B_V-\Psi$，使用逆时针旋转。由 $j=fT-\nabla^\perp\Psi$ 和 $\int w\operatorname{curl}j=-\int\nabla^\perp w\cdot j$，精确得到
$$
\begin{aligned}
\int(wP-\nabla^\perp w\cdot T)
={}&-\int b(\tau)(1-\Delta)w-\int KD(1-\Delta)w\\
&+\int w\{2\nabla f\times f\omega+(1-f^2)B_V\}
+\int(f-1)\nabla^\perp w\cdot T.
\end{aligned}
$$
最后一行由文中的平方积分估计及测试上确界给 $o(P_X)$。第二项还有更短的控制法。固定光滑紧支 $\zeta$ 后，$\|(1-\Delta)w\|_2^2\le C_\zeta\sum b(r/2)^2\sqrt r=O(P_X)$，而 $\|D\|_2^2\le C_s\delta$。因此只需 $\sup_{\operatorname{supp}w}|K(\tau)|=o(1)$，无需估计 $K'$ 或 $\nabla D$。

对左边配方再减 $\int(w^2+|\nabla w|^2)/2$ 给 $\mathscr S$ 的下界。右侧按每对缩放得系数 $2\int e^{-z^2}\zeta(0,z)\,dz$，横向导数代价为 $O(1/d)$。如 (PS13) 以 $\zeta$ 逼近 $e^{-|x|-z^2}$，得到另一半，(PU2) 即证。


###### 乘积场余项

在 [V3, DA2] 展开中记 $r_i=|x-x_i|$。除已取出的二点磁流和磁场项，余项绝对值至多为
$$
 C_s\sum_{i< j}\exp(-(1+\sigma)(r_i+r_j))+
 C_s\sum_{i< j< k}\exp(-0.98(r_i+r_j+r_k)),
$$
其中 $\sigma>0$ 取小于 $8\tau_0$ 与 $0.9$。径向、角向自能的差用单核平方乘其他模平方偏差和，径向交叉项用两个快尾，势能用 $0\le u_i=1-f_i^2\le1$ 下 $0\le\sum u_i-1+\prod(1-u_i)\le\sum_{i< j}u_i u_j$ 及 $\sum u_i$ 一致有界，角向交叉用第三点偏差。中心处自项合并如该卷。首和积分以三角不等式留 $\sigma/2$ 指数作积分，得 $C_s\sum_{i< j}\exp(-(1+\sigma/2)d_{ij})=o(P_X)$。三点项指定最短边 $ij$，有 $r_i+r_j+r_k\ge 3d_{ij}/2$。留下指数 $0.18$ 作积分和对 $k$ 装填求和，给 $C_s\sum_{i< j}\exp(-1.2d_{ij})=o(P_X)$。(DA3) 每对误差同样为相对小量。这证明上界。

#### 任意总度的近极小弱场在固定盘上的强逼近

沿用第三版正文第一至五、七、八节的场类、单核和定价。固定 $s>1$。为和点组 $X$ 区分，把径向量 $FW/r$ 写成 $X_1$。记 $U_i=(P_i,A_i)$ 为平移到 $x_i$ 的光滑径向单核，$F_i=|P_i|$。令
$$
 U^0[X]=(P^0,A^0)=\left(\prod_i P_i,\sum_i A_i\right),\qquad
 \|(\xi,a)\|_{X;D}^2
  =\int_D (|\xi|^2+|D_{A^0}\xi|^2+|a|^2+|\nabla a|^2).
$$
这也是 [V3, DA2] 的未修正乘积及其相应的一阶范数。两场同时作光滑规范变换不改变场差的范数。$g_\chi V=(e^{i\chi}P,A+d\chi)$，允许使变换后场仍可容许的实 $H^1_{\rm loc}$ 规范。

**命题。** 设有限能场 $V=(P,A)$ 的度为 $n\ge0$，$\delta=E_s(V)-n\gamma$。存在只依赖 $s$ 的 $\delta_0>0$，当 $0<\delta\le\delta_0$ 时可以选一个恰有 $n$ 点的组 $X$，使
$$
 d(X)\ge \log(1/\delta)-C_s\log(2+\log(1/\delta)).
 \tag{CL0}
$$
至多一点时最短距取无穷。对每个固定 $R>0$，充分小的 $\delta$ 满足
$$
 \sup_{y\in\mathbb R^2}\ \inf_{\chi\in H^1(D_R(y);\mathbb R)}
      \|g_\chi V-U^0[X]\|_{X;D_R(y)}
   \le C_{s,R}\,\delta^{1/4}(1+\log(1/\delta))^{M_{s,R}} .
 \tag{CL1}
$$
指数 $M_{s,R}<\infty$，不求最优。只在变换后差有指定正则性的规范中取下确界。点组同时适用于所有固定盘，常数和小量门槛与 $n$、场的支撑大小及零点无关。$\delta=0$ 时按正文定理 A 取等号场。负度以 $|n|$ 计基准价并整体共轭。

对 (P13) 的场可取 (A3) 规定的任一取整。一般场取截模后等度光滑逼近的取整点组极限。结论不要求原场的标量有连续代表，也不要求这些点是原场的零点。证明把校准余项与对任意光滑场成立的磁流恒等式合用，只对径向单核调用驻点方程。

##### 一　校准给出的局部方程

先在 (P13) 的类内证明，$n\ge1$。给定 $0\le\delta\le\epsilon\ll1$，记
$$
 t=\log(1/\epsilon),\qquad S=1+t .
$$
以下 $C S^M$ 表示常数乘固定次幂，指数可逐行增大，常数与指数可依赖 $s,R$。先用 $\epsilon$ 统一控制所有超额不超过它的场，便于最后传给弱场。写 $H(r)=\int_0^r F$，$L=H(\tau)$，$\nabla L=fN$，$|N|=1$ 几乎处处。$L$ 是一 Lipschitz 函数，$0\le r-H(r)\le C_s$。所有选点 $x_i$ 满足 $L(x_i)=0$。

先列出所需径向界。由 (Rg1)，$h_b=b/X_1\in(0,1)$ 且 $1-h_b\le 1/(rF)$，又
$$
 (\log X_1)'=-F h_b-(1-Wp/X_1)/r .
$$
故在 $r\ge1$ 上 $|1+(\log X_1)'|\le 1-F+2/r$。利用正文第二、七节的指数衰减，积分得
$$
 c(1+r)^{-M}e^{-r}\le X_1(r)\le C(1+r)^M e^{-r}.
$$
在 $r\ge1$ 上 $1-F,p,X_1,b,W/r$ 及其一阶导数均满足右侧上界，用 $p< X_1$ 和径向方程即可。由 $K\to0$ 和 $g/(FX_1)< W\to0$ 有 $p/X_1\to0$。在远端将积分限制于 $[r,r+1]$，在余下的紧区间用严格正性，得到
$$
 g(r)=r\int_r^\infty(X_1^2-p^2)\frac{d\rho}{\rho}
       \ge c(1+r)^{-M} e^{-2r}\quad (r\ge1).
$$
(A3) 作用于最短边给 $\epsilon\ge c(1+d)^{-M} e^{-d}$，因为 $H^{-1}(d/2)\le d/2+C_s$。对 $d\le t$ 取对数，$d>t$ 时直接，均得 (CL0) 的 $\epsilon$ 版本。

记 $q=1-K^2$。有 $\inf q>0$ 且 $\inf\Lambda>0$。后者在 $K\ne0$ 处用正文第四节 $\Lambda\ge(s-1)K^2$。在 $K=0$ 的正有限半径，该节 (C1) 的两上界都严格，分别由 $G_{1/2}>0$ 和 $S_{\rm rad}+j_{\rm rad}/3<\sqrt s$ 得到。因此结合该节 (C2) 有 $-\dot K<\sqrt s$，反向由该节 $N_{\rm rad}>-\sqrt s$ 及 $-\dot K=(1-(p/X_1)^2)N_{\rm rad}+(2j_{\rm rad}+h_b)Y$ 得到。端点用 $K(0)>0$ 和 $K,\dot K\to0$。这里 $\dot K=K'/F$。

置 $D=(F(\tau)^2-f^2)/2$，$Q=\sqrt{q(\tau)}D$，$v=b(\tau)$，$j=\Im(\bar P D_A P)=f^2\omega$。以下省去自变量 $\tau$。由 (P13)、(A2) 得
$$
 \begin{aligned}
 &\|Q\|_{H^1}+\|D\|_2\le C\sqrt\epsilon,\\
 & B=b+e_B,\quad \nabla f=pN+e_f,\quad f\omega=X_1N^\perp+e_w,\quad
 j=-\nabla^\perp v+e_j,\qquad
 \sum\|e_\bullet\|_2\le C\sqrt\epsilon .
 \end{aligned}                                                     \tag{CL2}
$$
确实 $V_0=p-KK'D/(Fq)$，$J=X_1-Kp-K'D/F$，且 $K'/F$ 有界，$\nabla v=-X_1 fN$。特别对任一可测集 $E$ 有
$$
 \|D_A P\|_{L^2(E)}\le C(|E|^{1/2}+\sqrt\epsilon).
 \tag{CL3}
$$

在所考虑的光滑场上，分布意义有
$$
 \operatorname{curl}j=2\nabla f\times f\omega-f^2 B .
$$
这是直接微分光滑磁流的公式，右式在零集外等于 $2\Im(\overline{D_1P}D_2P)-f^2B$，零集为零面积集。将 (CL2) 代入，令 $\mathcal J(r)=2pX_1-F^2 b$，则
$$
 -\Delta v=\mathcal J(\tau)+g_2+g_1-\operatorname{curl}e_j,\quad
 \|g_2\|_2\le C\sqrt\epsilon,\qquad \|g_1\|_1\le C\epsilon .              \tag{CL4}
$$
$g_1$ 只需收 $2e_f\times e_w$，其余用有界系数和 $D$。

令
$$
 T=\tau^2/2,\qquad a(r)=r/(F X_1),\qquad \nabla T=-a(\tau)\nabla v.
$$
这一换元使单核模型对应于 Hessian 等于单位阵的函数。$a$ 在原点为光滑偶函数，$a$、$a'/F$ 在全轴受 $C(1+r)^M e^r$ 控制。$T$、$a(\tau)$ 作为 $L$ 的函数在零端也有界导数。几乎处处有
$$
 |\nabla T|\le C(1+\tau),\qquad
 |\nabla T|^2-2T=-2(\tau/F)^2 D .
 \tag{CL5}
$$
由 $-b''-b'/r=\mathcal J$、$ab'=-r$ 得 $a\mathcal J-a'b'=2$。在 (CL4) 乘 $a(\tau)$ 时用乘积法则，
$$
 \Delta T=a(-\Delta v)-a'b' f^2/F^2 .
$$
这里 $a'b'/F^2=-(a'/F)X_1$ 无零端奇性。用 $a(\tau)$ 乘紧支测试可由局部 Lipschitz 逼近实现。因此在任一 $\tau\le H_0$ 的盘上有
$$
 \begin{gathered}
 \Delta T=2+\operatorname{div}E+G_2+G_1,\\
 \|E\|_2+\|G_2\|_2\le C(1+H_0)^M e^{H_0}\sqrt\epsilon,\qquad
 \|G_1\|_1\le C(1+H_0)^M e^{H_0}\epsilon .
 \end{gathered}                                                     \tag{CL6}
$$
这里 $\nabla(a(\tau))=(a'/F) f N$ 乘 $e_j$ 的项归入 $G_2$。特别 (CL6) 没有使用待估场的 Euler 方程。

##### 二　从平方时钟复原中心，排除迟发源

固定观测盘 $D_R(y)$，可设 $R\ge1$。令 $h=\tau(y)$。先取 $h\le t/4$，置 $K_R=4R+30$，$D_* =D_{h+K_R}(y)$。在此盘内 $\tau\le2h+C_{s,R}$。以 $D_*^{-k}$ 表示半径减去 $k$ 后的同心盘。令 $W_*$ 解 $\Delta W_*=2$ 于 $D_*$，边值 $T$，置 $Z=T-W_*$。减去 $|x-y|^2/2$ 后作调和延拓可知 $\|W_*\|_\infty+\|Z\|_\infty\le C S^2$。用 $Z\in H^1_0$ 测 (CL6)，在 $G_1$ 项使用上述上界，在 $G_2$ 项用 Poincaré 不等式，得
$$
 \|\nabla Z\|_2^2\le C S^M e^{2h}
          \big(\sqrt\epsilon\|\nabla Z\|_2+\epsilon\big),\qquad
 \|Z\|_{H^1(D_*)}\le C S^M e^{2h}\sqrt\epsilon.                      \tag{CL7}
$$
测试可先将零延拓的 $Z$ 向盘内缩放再卷积，保持统一上界，取几乎处处收敛子列处理 $L^1$ 项。

还有
$$
 \|Z\|_{L^\infty(D_*^{-2})}\le C S^M e^{2h}\sqrt\epsilon .
 \tag{CL8}
$$
确由调和内估计和 (CL5)，$D_*^{-1}$ 内 $|\nabla Z|\le C S^M$。在任一所需点旁，半径 $[1/2,1]$ 中有一条圆使 $|Z|$ 的均值至多 $C\|Z\|_2$。沿射线积分至半径 $\epsilon$ 再平均，增加量至多 $C\sqrt t\|\nabla Z\|_2$，最后至圆心用 Lipschitz 界，代入 (CL7)。

由 (CL5)、(CL7) 和 Cauchy 不等式，
$$
 U=|\nabla W_*|^2-2W_*,\qquad
 \|U\|_{L^1(D_*)}\le C S^M e^{2h}\sqrt\epsilon .
$$
二维给出精确恒等式
$$
                 \Delta U=2|\nabla^2 W_*-I|^2 .
$$
用在 $D_*^{-1}$ 上为一、支于 $D_*$、二阶导数一致有界的非负截断测试，再对各调和二阶导数作内估计，得
$$
 \|\nabla^2 W_*-I\|_{L^\infty(D_*^{-2})}
            \le C S^M e^h\epsilon^{1/4}.
$$

令 $c=y-\nabla W_*(y)$、$G=W_*-|x-c|^2/2$，则 $G$ 调和，$\nabla G(y)=0$。固定足够大的常数 $C_0$、整数 $M_0\ge1$，记
$$
                    \eta=C_0 S^{M_0} e^h\epsilon^{1/4} .
$$
可使 $\|\nabla G\|_{L^\infty(D_*^{-2})}\le\eta$，且 (CL7)、(CL8) 及 $\|U\|_1$ 的右端都至多 $\eta^2$。这些选择可对 $h\le t/4$ 统一作出。以下取
$$
                  h\le t/4-(M_0+3)\log S,                            \tag{CL9}
$$
使 $\eta=o(1)$。注意 $U=2(x-c)\cdot\nabla G-2G+|\nabla G|^2$ 的前两项之和调和。在 $D_1(y)$ 平均，有 $|G(y)|\le C\eta^2$，故 $\big|h^2-|y-c|^2\big|\le C\eta^2$。因此 $\big||y-c|-h\big|\le C\eta$，$D_1(c)\subset D_*^{-2}$。在 $D_1(c)$ 平均同样得 $|G(c)|\le C\eta^2$。所以在 $D_*^{-2}$ 内
$$
 \big|T-|x-c|^2/2\big|\le C(\eta^2+\eta |x-c|),\qquad
 \big|\tau-|x-c|\big|\le C\eta .
 \tag{CL10}
$$
第二步在 $|x-c|\ge\eta$ 除以 $\tau+|x-c|$，在余下部分直接开方。

现在要证明 $c$ 靠近 (A3) 已选出的某个点。正文第七节 $2(\beta_*-g)/F^3$ 的公式及 $(su(F)-(p/X_1)b)/X_1\to(s/2-b(0))/p(0)>0$ 给出 $\beta_*-g\ge c_s r^3$ 于小正半径。取固定 $B$ 大于 (CL10) 中误差常数的两倍。由 (P13) 与 $\epsilon/\eta^4=o(1)$，在 $[B\eta,2B\eta]$ 中有一个水平 $u$ 使 $m(u)=n$，否则积分中整数 $m-n$ 至少为一。此时 $\{\tau< u\}$ 每个分支都含选点。事实上每支净度正，且按 (A3) 的取整，该支所选点数至多为其净度，两侧总和都是 $n$。由 (CL10) 这个子水平包含 $c$，不交半径 $4B\eta$ 的同心圆。因此有一个选点 $x_i$ 满足 $|x_i-c|\le4B\eta$。这一步允许正度源以任意价格迟发，也允许额外正负零点任意增多。

写 $r_i=|x-x_i|$。综上，在 $D_*^{-2}$ 有
$$
 \|\tau-r_i\|_\infty\le C\eta,\qquad
 \nabla T=(x-x_i)+E_\infty+\nabla Z,\quad
 \|E_\infty\|_\infty\le C\eta,\quad \|\nabla Z\|_2\le\eta^2 .           \tag{CL11}
$$
这里的 $i$ 可依观测盘而变，取整本身始终固定。

##### 三　从磁流与模恢复强一阶差

仍在 (CL9) 内。记复向量 $J_V=\bar P D_A P$，$J_i=\bar P_iD_{A_i}P_i$，令 $l_1(r)=pF/r$、$l_2(r)=FX_1/r$。由 (CL2)，
$$
 J_V=l_1(\tau)\nabla T+i\,l_2(\tau)\nabla^\perp T+e,\quad
 \|e\|_2\le C\sqrt\epsilon,\qquad
 J_i=l_1(r_i)(x-x_i)+i\,l_2(r_i)(x-x_i)^\perp .                        \tag{CL12}
$$
两个系数在零端光滑有界，远端连同一阶导数受 $C(1+r)^M e^{-r}$ 控制。

若 $h\le R+2$，在同心于 $x_i$ 的盘 $D'=D_{2R+5}(x_i)$ 上比较。由 (CL11)，$D_R(y)\subset D'\subset D_*^{-2}$。置 $\mathcal O=D'\setminus \overline D_\eta(x_i)$。若 $h>R+2$，取 $D'=\mathcal O=D_R(y)$，此时 $r_i\ge1$。我们证明
$$
 \|B-b_i\|_{L^2(D')}+
 \left\|\frac{J_V-J_i}{F_i}\right\|_{L^2(\mathcal O)}
 +\left\|\frac{f-F_i}{F_i}\right\|_{L^2(\mathcal O)}
 \le C S^M\epsilon^{1/4}=:\alpha .                                      \tag{CL13}
$$
$b_i=b(r_i)$。在后一种情形 $F_i$ 有固定正下界，$\tau,r_i=h+O_R(1)$。由 (CL11)、(CL12)，磁场及复向量的误差至多
$$
 C\sqrt\epsilon+C S^M e^{-h}(\eta+\eta^2).
$$
模的误差另用 $|f-F(\tau)|^2\le C|Q|$，均满足 (CL13)。

在前一种情形 $\eta\le C_R S^{M_0}\epsilon^{1/4}$。磁场误差至多 $C(\sqrt\epsilon+\eta)$。复向量误差由 (CL11)、(CL12) 分为上确界 $C_R\eta$ 和 $L^2$ 范数 $C_R(\eta^2+\sqrt\epsilon)$ 的两项。在 $\mathcal O$ 上 $F_i\ge c_R r_i$，故除后第一项只损失 $C_R\sqrt{1+|\log\eta|}$，第二项至多损失 $C_R/\eta$。模的 $F(\tau)-F_i$ 部分同理。对另一部分，沿从 $x_i$ 出发的射线积分得
$$
 \int_{\mathcal O}\frac{|Q|}{r_i^2}
       \le C_R (1+|\log\eta|)^{3/2}\|Q\|_{H^1}.
$$
确先在半径 $[2R+5,4R+10]$ 选一圈使 $|Q|$ 的角均值至多 $C_R\|Q\|_2$。向内到半径 $r$，由带权 Cauchy 不等式角均值至多增加 $C\sqrt{\log((4R+10)/r)}\|\nabla Q\|_2$。对 $dr/r$ 积分即得。用 $|f-F(\tau)|^2\le C |Q|$ 完成 (CL13)。

在 $D'$ 上令 $a_*=\nabla^\perp\Delta_{D'}^{-1}(B-b_i)$，这里用零 Dirichlet 边值。由盘上椭圆估计 $\|a_*\|_{H^1}\le C_R\alpha$。因 $A_i+a_*-A$ 无旋且盘单连通，可以作实规范使 $A'=A_i+a_*$，变换后标量记作 $P'$。在 $\mathcal O$ 写 $z=P'/P_i$，无须对 $P'$ 取相位或假定其非零。恒有
$$
 P_i\nabla z=D_{A'}P'-zD_{A_i}P_i+i a_*P'.
$$
在 $f\ge F_i/2$ 上，把前两项乘 $\overline{P'}$ 后由 $J_V-J_i$ 展开，得
$$
 |P_i\nabla z|\le 2|J_V-J_i|/F_i
          +3|D_{A_i}P_i|\,|f-F_i|/F_i+|a_*|.
$$
余集面积至多 $4\alpha^2$，其上 $|z|\le1/2$，用 (CL3)。所以
$$
 \|F_i\nabla z\|_{L^2(\mathcal O)}
       +\|\,|z|-1\,\|_{L^2(\mathcal O)}\le C_R\alpha .                       \tag{CL14}
$$

盘上直接用 Poincaré 不等式。在环上同样有
$$
       \inf_{c_0\in\mathbb C}\|z-c_0\|_2\le C_R\|r_i\nabla z\|_2
$$
且常数与内半径无关。确实减去逐圈均值 $m(r)$ 的部分由角导数控制。令 $u=m-m(2R+5)$，分部积分给
$\int_\eta^{2R+5} |u|^2r\,dr\le\int_\eta^{2R+5}|u|\,|u'|r^2\,dr$，即得径向部分。再由 (CL14) 可把常数换为单位复数 $\lambda$，误差仍至多 $C_R\alpha$，因为 $\||c_0|-1\|_2\le\|z-c_0\|_2+\||z|-1\|_2$。由
$$
 D_{A_i}(P'-\lambda P_i)=P_i\nabla z+(z-\lambda)D_{A_i}P_i
$$
得 $\mathcal O$ 上的一阶强估计。若去掉了中心小盘，在盘内 $|P'|,|P_i|\le1$，用 (CL3) 和 $\|a_*\|_2$，一阶误差至多 $C_R(\eta+\sqrt\epsilon+\alpha)$，这时 $\eta\le C_R S^{M_0}\epsilon^{1/4}$。再作常相位旋转即在整个 $D_R(y)$ 上得到相对 $U_i$ 的协变一阶强估计。

##### 四　远离各点的盘与未修正乘积

在 (CL9) 之外，$\tau(x)\ge L(x)\ge h-C_s-R$ 于 $D_R(y)$。由 (CL2) 和径向尾界，
$$
 \|D_A P\|_{L^2(D_R(y))}+\|B\|_{L^2(D_R(y))}
       +\|1-f\|_{L^2(D_R(y))}
       \le C S^M\epsilon^{1/4}.
$$
这里 $\sup_{r\ge t/4-C\log S}(1+r)^M e^{-r}\le C S^{M+C}\epsilon^{1/4}$，不需给 $h$ 设上界。用零边值流函数使联络的 $H^1$ 范数同样小，再用 $f\le1$、Poincaré 不等式及常相位旋转，即得相对真空的强估计。

(CL9) 内 $|x_i-y|\le h+C\eta$，由 (CL0) 其余选点距观测盘至少 $3t/4-C\log S$。在 (CL9) 外，每个选点到 $y$ 的距离至少 $L(y)=H(h)\ge h-C_s$，故距观测盘至少 $t/4-C\log S$。两种情形均在盘上去掉这些远点的极角相位，只须对盘外中心取实提升。每个远点只余模 $F_j$ 和联络 $-W(r_j)d\theta_j$。由最短距至少一，半径 $k$ 至 $k+1$ 的圆环中至多有 $C(1+k)^2$ 个选点。因此上述尾与一阶导数的绝对值之和在盘上至多 $C S^M\epsilon^{1/4}$，乘积的模及其导数用 $0\le F_j\le1$ 即可。于是此标架下 $U^0[X]$ 与相应单核或真空的 $C^1$ 差满足同样界，背景联络一致有界。比较后将两场同时换回原标架，得到 (CL1) 的 $\epsilon$ 版本。

##### 五　弱场、强逼近和选点的紧性

先设 $n\ge1$，$0<\delta\ll1$。令 $\psi=P/\max(1,|P|)$，$\widehat V=(\psi,A)$。它和原场同度且
$$
 n\gamma\le E_s(\widehat V)\le E_s(V).
$$
对每个固定的 $\widehat V$，有 (P13) 第一类中同度的光滑场 $V_k=(P_k,A_k)$ 满足
$$
 \begin{aligned}
 &P_k\to\psi\ \text{于 }H^1_{\rm loc},\qquad
 A_k\to A\ \text{于 }L^2_{\rm loc},\qquad
 B_k\to B\ \text{于 }L^2(\mathbb R^2),\\
 & E_s(V_k)\to E_s(\widehat V),\qquad |P_k|\le1 .
 \end{aligned}                                                      \tag{CL15}
$$
具体按正文第八节取趋于无穷的好圆，保留盘内场，宽一环带封至相位真空。环带能量趋零，故新旧磁场的全平面 $L^2$ 差趋零。只在外部真空区用实规范去掉相位的周期部分，得到光滑标准尾。每个固定封口场在包含非标准部分的大盘用正核卷积，在光滑真空带内凸组合接回。标量在 $H^1$、联络及旋度在 $L^2$ 收敛，统一模界和逐点子列收敛给协变导数强收敛。最后按正文第八节在小模区作任意小的光滑横截扰动，保持模界和外度。逐个封口使以上逼近误差小于 $1/k$ 即得 (CL15)。这个构造不要求原场有标准尾。

取 $\epsilon=2\delta$，从某项起 $V_k$ 均满足上述统一估计。选其 (A3) 点组 $X_k$。对任一所选点 $x$，在 $D_1(x)$ 上 $L_k\le1$，故由 (CL2) 和 $b$ 递减
$$
 \|B_k\|_{L^2(D_1(x))}
 \ge \sqrt{\pi}\,b(H^{-1}(1))-C_s\sqrt\epsilon
 \ge c_s>0 .                                                        \tag{CL16}
$$
由 (CL15) 的全平面磁场强收敛及 $B\in L^2$，这些点全在一个固定有界集内。这个集可依赖当前的 $\widehat V$，无需在 $n$ 上统一。固定场的 $n$ 有限，故标号后可取共同子列使 $X_k\to X$ 逐点成立。(CL0) 的 $\epsilon$ 版本保留，点数恰是 $n$。仅有局部逼近不能据此排除选点逃逸，(CL16) 正是需要全平面控制的地方。

对于这个固定点组极限和任一固定盘，$U^0[X_k]\to U^0[X]$ 在光滑径向乘积表示下局部光滑成立。取该盘上的比较规范 $\chi_k$。由场差上界、(CL15) 和背景收敛，
$$
 a_k=A_k+d\chi_k-A^0[X_k]\ \text{在 }H^1\text{ 有界},\qquad
 d\chi_k\ \text{在 }L^2\text{ 有界}.
$$
给 $\chi_k$ 加 $2\pi$ 的整数倍使平均值有界，取子列在 $H^1$ 弱收敛、几乎处处收敛到 $\chi$。则 $e^{i\chi_k}P_k\to e^{i\chi}\psi$ 强收敛于 $L^2$，且由场差上界及背景光滑收敛可知这些标量在 $H^1$ 有界。故标量差的协变导数及联络差的一阶导数均有已识别的弱极限。用平方范数的弱下半连续性即把同一强范数上界传给 $g_\chi\widehat V-U^0[X]$。点组子列已经固定，规范子列允许逐盘再取，因此所得界适用于每个盘并可取上确界，无需同时选取所有盘上的规范子列。

最后还原超过一的模。记 $w=P-\psi$，在 $|P|>1$ 上以 $r=|P|$ 写极分解，动能密度差的两倍为
$$
 |\nabla r|^2+(r^2-1)|\omega|^2\ge
 |\nabla r|^2+(r-1)^2|\omega|^2=|D_A w|^2 .
$$
该式只用几乎处处极分解。在余集 $D_Aw=0$ 几乎处处。势能差至少为 $s|w|^2/2$，所以
$$
 \|w\|_2+\|D_Aw\|_2+\|w\|_4\le C_s\sqrt\delta .
$$
最后一项用抗磁不等式及平面 $H^1$ 嵌入。对刚取的盘上规范，令 $a=A+d\chi-A^0[X]$。则
$$
 D_{A^0[X]}(e^{i\chi}w)=e^{i\chi}(D_Aw+i a w),\quad
 \|a w\|_2\le C_R\|a\|_{H^1}\|w\|_4 .
$$
乘积法则先在分布意义成立，右侧在 $L^2$，故该实规范对未截模原场也可容许。于是还原模的代价至多 $C_{s,R}\sqrt\delta$，把 $\epsilon=2\delta$ 吸收进常数即得 (CL1)。

若 $n=0$，直接在截模场上用第四节的真空规范论证，三项误差均由能量给出 $O_s(\sqrt\delta)$，再按上段还原。整个证明中只在 (CL15) 以后的内层极限固定单个场，所有进入 (CL0)、(CL1) 的估计均未限制度数。因而任意 $n$ 随序列发散、$\delta\to0$ 时，所述每个固定半径的局部规范协变 $H^1$ 差仍一致趋零。

##### 六　取整点和调制中心之间的最小可能误差

补充一个可与更强的一阶调制估计合用的结论。设在 (P13) 类内，$x$ 是任一零价源。在 $D_1(x)$ 上作实规范后，设与中心为 $z$ 的单核 $U_z$ 的一阶协变距离至多 $e$，$d=|z-x|$ 充分小。令 $\nu=e+\sqrt\delta$。则对 $0<\nu\ll1$，
$$
                   d\le C_s\nu\sqrt{1+\log(1/\nu)} .                   \tag{CL17}
$$
这给出了已有更准中心时的改进，前五节不需要此假设。

取 $0< d\ll1$。在 $D_{2d}(x)$ 上 $\tau^2\le C d$，因为 $L(x)=0$。置 $P'=e^{i\chi}P$，$A'=A+d\chi$，$w=P'-P_z$。由 $|P'|\le1$ 和背景有界，
$$
 \|w\|_{H^1(D_1(x))}+\|D_{A'}P'-D_{A_z}P_z\|_{L^2(D_1(x))}\le C e .
$$
按 (CL13) 后的径向积分，$|w|$ 在以 $x$ 为心、半径 $r<1/2$ 的圆上角均值至多 $C e\sqrt{1+\log(1/r)}$，同样的界对角均方根也成立（先取外圈均方根，再对角变量用积分三角不等式）。特别 $\|w\|_{L^2(D_{2d}(x))}\le C d e\sqrt{1+\log(1/d)}$。

置 $H_*=T-|\,\cdot-z|^2/2$。有
$$
 \|\nabla H_*\|_{L^2(D_{2d}(x))}
      \le C d\big(\nu\sqrt{1+\log(1/d)}+d^2\big).                    \tag{CL18}
$$
确在 $|P'|\le C_1d$ 处，(CL12) 实部的误差为 $f e_f$，其 $L^2$ 范数至多 $C d\sqrt\delta$，且
$$
 |J_V-J_z|\le C d|D_{A'}P'-D_{A_z}P_z|+C|w|.
$$
又 $l_1(\tau)=p(0)^2+O(d)$、$l_1(|\,\cdot-z|)=p(0)^2+O(d^2)$，代入即得该部分的界。在余集上取 $C_1$ 足够大使 $|w|\ge f/2$，用 $|\nabla T|=(\tau/F)f\le C f$ 及 $|\,\cdot-z|\le3d$ 即可。

固定小 $\theta>0$。由 $T\le C L$ 和 $L$ 沿直线从 $x$ 出发的费用上界，把 $f\le C d+|w|$ 的角均值从零积到 $\theta d$，得
$$
 \frac1{|D_{\theta d}(x)|}\int_{D_{\theta d}(x)} T
 \le C\theta d^2+C_\theta d e\sqrt{1+\log(1/d)} .
$$
在 $D_{\theta d}(z)$ 上 $T\ge0$。两盘的 $|\,\cdot-z|^2/2$ 均值恰差 $d^2/2$。两盘的 $H_*$ 均值之差由 Poincaré 不等式至多 $C_\theta\|\nabla H_*\|_{L^2(D_{2d}(x))}$。先固定 $\theta$ 使 $C\theta<1/4$，再用 (CL18) 并吸收 $O_\theta(d^3)$，得 $d\le C\nu\sqrt{1+\log(1/d)}$。分 $d\le\nu$ 和 $d>\nu$ 即得 (CL17)。若 $\nu=0$ 则 $d=0$。

(CL17) 中的对数损失对坚持从零点选中心的结论有实际作用。取原点单核 $(P_0,A_0)$，固定单位向量 $u$，令 $d\downarrow0$。取光滑径向 $0\le\chi_d\le1$ 在 $r\le 2d$ 为一、$r\ge1$ 为零，在中间满足 $|\chi_d'|\le C/(r\log(1/d))$，可取固定光滑截断作用于 $\log(r/(2d))/\log(1/(2d))$。令
$$
                  V_d=(P_0-P_0(du)\chi_d,A_0).
$$
由 $F$ 严增，唯一零点为 $du$，简单正向。固定单位盘内模界有余量，$d$ 小时仍不超过一。因 $\|\chi_d\|_{H^1}^2\le C/\log(1/d)$（梯度直接积分，函数用 Poincaré），在单核处二阶展开且首变分为零，得 $0<\delta_d\le C d^2/\log(1/d)$。相对 (A3) 唯一选点 $du$ 的单核，任何规范下单位盘的一阶差均至少为 $c_s d$，因为它控制磁场差，$b$ 平移的差商在该盘趋于非零方向导数。故在这类选点上不能期待 $o(\sqrt{\delta\log(1/\delta)})$ 的一致界。此例针对预先要求的选点，允许在零点之外重新调制时没有这一限制。

#### 有限能弱场在稀薄乘积场附近的全局规范与中心坐标

固定 $s>1$。沿用正文前两节及 [V3, DA2–4] 的单核与矩。引理只用单核的光滑性、模 $F$ 严增、$F(\infty)=1$ 和 DA2 的单核尾界。无需原场满足方程或预先截模，也不按原场的零点选心。

##### 一　结论

记 $V=(P,A)$，其中 $P\in H^1_{\rm loc}(\mathbb R^2)$、$A\in L^2_{\rm loc}$、$E_s(V)<\infty$。圆值规范 $g$ 的作用记作
$$
 gV=(gP,A+j_g),\qquad j_g=-i\bar g\,dg .
$$
只使用有 $H^1_{\rm loc}$ 实提升且变换后仍在场类内的规范。给定有限点组 $X=(x_i)_{i=1}^m$，最短距 $d$（至多一点时取 $\infty$）。在径向光滑规范下记单核为 $(p,a)$，平移下标用中心坐标，取
$$
 U_X=(P_X,A_X)=U^0[X]=\Big(\prod_i p_{x_i},\sum_i a_{x_i}\Big).
$$
空组取真空。下文 $\mathcal H_X(B)$ 为场差的一阶范数
$$
 \|(\xi,\alpha)\|_{\mathcal H_X(B)}^2
 =\int_B (|\xi|^2+|D_{A_X}\xi|^2+|\alpha|^2+|\nabla\alpha|^2).
$$
省略 $B$ 表示全平面，附下标 $\mathrm{ul}$ 表示遍取单位盘的上确界。两场同时变换规范时该距离不变。特别在单位盘上将背景取零边值流函数的 Coulomb 规范时，背景联络的 $H^1$ 范数一致有界，故普通 $H^1$ 与上式一致等价。这由 Hölder、二维 $H^1\hookrightarrow L^4$ 及 $|\nabla|\xi||\le |D_{A_X}\xi|$ 给出。

**引理。** 存在 $d_0,\varepsilon_0,C>0$，只依赖于 $s$ 与固定的矩核。设 $d\ge d_0$，且每个单位盘 $B$ 上可分别选取局部规范 $g_B$ 使
$$
 \|g_B V-U_X\|_{\mathcal H_X(B)}\le\varepsilon\le\varepsilon_0 .
 \tag{1}
$$
特别地，若两场分别取零边值流函数的 Coulomb 规范并调整常相位后，普通 $H^1$ 距离在每盘至多 $\varepsilon$，则 (1) 以 $C\varepsilon$ 成立。将背景换回时只需对两场同时施以逆变换。

1. 存在单个全平面规范 $g$，使 $w_0=gV-U_X$ 满足
$$
 \|w_0\|_{\mathcal H_{X,\mathrm{ul}}}\le C\varepsilon,\qquad
 \|w_0\|_{\mathcal H_X}^2\le C(E_s(V)+m).
 \tag{2}
$$
此时必有 $\deg V=m$。

2. 记 $K(z)=\psi(z)z$，$\psi$ 是 DA3 固定的非负非零光滑径向函数，支在 $1/2<|z|<1$。记
$$
 C_y(V)=\int K(x-y)|P(x)|^2\,dx,\quad
 C_Y=(C_{y_i})_i,\quad D_Y=C'_Y(U_Y),\quad
 G_Y(\xi,\alpha)=\Im(\overline{P_Y}\xi)-\operatorname{div}\alpha .
$$
存在 $Y=(x_i+h_i)_i$ 与全平面规范 $\tilde g$，使 $w=\tilde gV-U_Y$ 满足 $G_Yw=0$，且可任选下列一种中心条件
$$
 \text{(a)}\ C_Y(V)=0,\qquad
 \text{(b)}\ C_Y(V)=C_Y(U_Y),\qquad
 \text{(c)}\ D_Y w=0 .
 \tag{3}
$$
设 $L_i(X)=\sum_{j\ne i}e^{-0.90|x_i-x_j|}$，只在 (a) 取 $b=1$，另两种取 $b=0$。则
$$
 \begin{aligned}
 \|h\|_{\ell^\infty}+\|w\|_{\mathcal H_{Y,\mathrm{ul}}}
   &\le C(\varepsilon+b\|L(X)\|_{\ell^\infty}),\\
 \|h\|_{\ell^2}+\|w\|_{\mathcal H_Y}
   &\le C(\|w_0\|_{\mathcal H_X}+b\|L(X)\|_{\ell^2}).
 \end{aligned}
 \tag{4}
$$
每种条件的解在 $\|h\|_{\ell^\infty}+\|w\|_{\mathcal H_{Y,\mathrm{ul}}}$ 充分小的范围唯一，规范以圆值计，点保持原标号。若只求 $G_Xw=0$，中心原封不动即可，仍有 (2) 的界。

##### 二　弱规范的全平面拼接

**背景的两个界。** 对任意固定 $\lambda>0$，由分离及同心单位环带计数，
$q_\lambda(x)=\sum_i e^{-\lambda|x-x_i|}\le C_\lambda$，
$\int q_\lambda^2\le C_\lambda m$。单核尾界和乘积求导给
$$
 |P_X|\le1,\qquad 1-|P_X|^2+|D_{A_X}P_X|+|\operatorname{curl}A_X|
 \le C q_{0.90}.
 \tag{5}
$$
因此 $E_s(U_X)\le Cm$。还有
$$
 \inf_z\|P_X\|_{L^2(B_{1/4}(z))}\ge c>0.
 \tag{6}
$$
实际从该小盘中删去所有核的 $1/16$ 邻域，至多删去一个小圆盘的面积。在余下部分 $-\log F(r)\le C e^{-0.90r}$ 对所有所用半径成立，求和给正下界。(6) 在含核小盘同样成立。以上估计也适用于各中心小于一的位移，必要时先增大 $d_0$。

**把局部误差取成平方可和。** 任何单位盘上能量 $e\le1$ 的弱场，均可规范到距真空至多 $C\sqrt e$ 的普通 $H^1$ 邻域。确实，解 $\Delta u=\operatorname{curl}A$、$u|_{\partial B}=0$，令 $a_c=\nabla^\perp u$，则 $\|a_c\|_{H^1}\le C\sqrt e$，$a_c-A=d\chi$，$\chi\in H^1(B)$。由势能得 $\|P\|_4\le C$，且
$$
 \nabla(e^{i\chi}P)=e^{i\chi}D_A P+i a_c e^{i\chi}P .
$$
该乘法法则先在 $L^{4/3}$ 成立，右边在 $L^2$ 中至多 $C\sqrt e$，故新标量在 $H^1$。由 Poincaré 及 $\||P|-1\|_2\le C\sqrt e$，新标量均值的模距一至多 $C\sqrt e$，乘常相位即得断言。全程无须 $P$ 有界。

取 $\mathcal Z=\frac18\mathbb Z^2$，$B_z=B_1(z)$，$B'_z=B_{1/4}(z)$。当 $e_z=E_s(V;B_z)+E_s(U_X;B_z)\le1$ 时，两场均作上述选择，在背景 Coulomb 规范中比较后将背景换回，所得局部距离至多 $C\sqrt{e_z}$。与 (1) 中的选择取距离较小者。$e_z>1$ 时直接用 (1)。记选出的规范为 $g_z$，
$$
 (\xi_z,\alpha_z)=g_z V-U_X,\qquad t_z=\|(\xi_z,\alpha_z)\|_{\mathcal H_X(B_z)} .
$$
有限重叠给
$$
 \sup_z t_z\le\varepsilon,\qquad
 \sum_z t_z^2\le C\sum_z e_z\le C(E_s(V)+m).
 \tag{7}
$$

**相位常数与零点。** 当 $|k-z|\le 1/2$，在 $B'_z\subset B_z\cap B_k$ 上令 $R_{kz}=g_k\bar g_z$。则
$$
 dR_{kz}=iR_{kz}(\alpha_k-\alpha_z),\qquad
 (R_{kz}-1)P_X=\xi_k-R_{kz}\xi_z .
$$
第一式给 $\|\nabla R_{kz}\|_{H^1}\le C(t_z+t_k)$，因为再微分只多联络差的平方，由 $H^1\hookrightarrow L^4$ 控制。令 $R_*$ 表示该盘上 $R_{kz}$ 的平均。Poincaré 与第二式给
$$
 |R_*-1|\|P_X\|_2
 \le \|\xi_k\|_2+\|\xi_z\|_2+\|R_{kz}-R_*\|_2 .
$$
于是由 (6)
$$
 \|R_{kz}-1\|_{H^2(B'_z)}\le C(t_z+t_k).
 \tag{8}
$$
故规范之比一致接近一。证明中无需除以原场或背景标量。

取从属于 $B'_z$ 的非负光滑单位分解 $\theta_z$，各阶导数一致有界。定义
$$
 g=\frac{\sum_z\theta_z g_z}{|\sum_z\theta_z g_z|}.
$$
在 $B'_z$ 上先除以 $g_z$，由 (8) 和二维 $H^2\hookrightarrow C^0$ 知分母几乎处处大于 $1/2$。二维 $H^2$ 的乘法及光滑复合估计给
$$
 \|g\bar g_z-1\|_{H^2(B'_z)}
 \le C\sum_{|k-z|\le1/2}t_k .
 \tag{9}
$$
右边也控制 $gV-U_X$ 在 $\mathcal H_X(B'_z)$ 的范数。确令 $R=g\bar g_z$，则标量差为 $R\xi_z+(R-1)P_X$，联络差为 $\alpha_z+j_R$。乘积中的 $(dR)\xi_z$ 用 $L^4\cdot L^4$ 控制，其余用 (5)、(9)。由 (7) 取上确界和平方求和即得 (2)。

这里 $g\in H^1_{\rm loc}(\mathbb R^2;S^1)$。其 $j_g$ 分布闭，因为 $\operatorname{curl}j_g=2\Im(\overline{\partial_1g}\partial_2g)=0$，乘法恒等式由局部光滑逼近得，最后等号由两偏导切于同一圆。平面上 $j_g=d\chi$，$\chi\in H^1_{\rm loc}$，例如逐盘取原函数并校正常数。于是 $e^{-i\chi}g$ 为常相位，吸收该常数即得所需实提升。由上面的局部表示，作用后确属场类。这也排除了环绕若干核时额外的相位障碍。

**度。** 对任一有限能场 $W=(p_W,a_W)$，取 $\phi_W=p_W/\max(1,|p_W|)$，记 $j_W^c=\Im(\bar\phi_W D_{a_W}\phi_W)$。按正文的度定义，其积分密度为 $\Omega_W=\operatorname{curl}(a_W+j_W^c)\in L^1$，$j_W^c\in L^2$。这是截模后乘法公式，亦见 [V1, JT1]。由 (2)，
$$
 \Omega_{gV}-\Omega_{U_X}
  =\operatorname{curl}(\alpha_0+j_{gV}^c-j_{U_X}^c)
$$
右侧括号属于全平面 $L^2$，$\alpha_0$ 为 $w_0$ 的联络分量。用等于一于 $B_R$、支在 $B_{2R}$、梯度为 $O(1/R)$ 的截断测试，极限为零，因梯度的 $L^2$ 范数有界而括号的环带范数趋零。规范保持密度，乘积场在包住全部核的大圆上相位绕数为 $m$，由 (5) 或好圆公式得度为 $m$。

##### 三　移心后的标架和规范条件

以下用下标 $[p]$ 同时指两种估计。$p=2$ 指全平面范数，$p=\infty$ 指一致局部范数，离散量分别取 $\ell^2,\ell^\infty$。等价地取各 $B_z$ 上范数的 $\ell^p$ 范数。一致局部系数作乘子时先在各盘估计再求和。

**消除平移的长程相位。** 对 $\|h\|_\infty\le r\le1$，令 $Y=X+h$，
$$
 \Theta_h(x)=\sum_i\int_0^1 a_{x_i+t h_i}(x)\cdot h_i\,dt,\qquad
 (Q_h,B_h)=e^{i\Theta_h}U_Y .
$$
本节 $B_h$ 是联络。沿 $th$ 微分，导数为
$$
 \begin{aligned}
 \partial_t Q_{th}
 &=-e^{i\Theta_{th}}\sum_i
      (h_i\cdot D_{a_{x_i+t h_i}}p_{x_i+t h_i})
                    \prod_{j\ne i}p_{x_j+t h_j},\\
 \partial_t B_{th}
 &=-\sum_i\iota_{h_i} da_{x_i+t h_i}.
 \end{aligned}
 \tag{10}
$$
其中 $\iota_u da=da(u,\cdot)$。令 $q[u] (x)=\sum_i|u_i|e^{-0.90|x-x_i|}$。由 (10) 及单核的协变导数尾界，
$$
 |Q_h-P_X|+|D_{A_X}(Q_h-P_X)|
       +|B_h-A_X|+|\nabla(B_h-A_X)|\le C q[h].
 \tag{11}
$$
确先积分 (10) 第二式控制联络差及导数。(10) 第一式作 $D_{B_{th}}$ 微分时只需单核二阶协变导数或两个单核一阶协变导数之积，第二个因子的求和按 (5) 有界。改用 $D_{A_X}$ 只多已控联络差。

另有
$$
 |Q_h-Q_k|+|B_h-B_k|+|\nabla(B_h-B_k)|\le C q[h-k].
 \tag{12}
$$
联络由 (10) 积分后对 $h$ 求导即可。标量用到的额外相位导数为
$$
 \partial_h\Theta_h[u]-\sum_i a_{x_i+h_i}\cdot u_i
  =\sum_i\int_0^1 t\,(da_{x_i+t h_i})(h_i,u_i)\,dt .
$$
此式由积分 $\partial_t(t a_{x_i+t h_i}\cdot u_i)$ 得出，右侧与协变导数项均由 $C q[u]$ 控制。因
$\sup_{B_z}q[u]\le C\sum_i|u_i|e^{-0.90|z-x_i|}$，
该盘上界序列的 $\ell^p$ 范数至多 $C\|u\|_{\ell^p}$，矩阵行列和都一致有界。上述各界不要求直接控制 $\Theta_h$ 的大小。

固定 $gV=(S,T)$ 如 (2)。令
$$
 v_h=(S-Q_h,T-B_h)=(\eta_h,\alpha_h).
$$
记以 $B_h$ 为背景联络的场差范数为 $\mathcal H(B_h)$。由 (11) 与联络差的 $L^\infty$ 界，
$$
 \|v_h\|_{\mathcal H(B_h),[p]}
 \le C\big(\|w_0\|_{\mathcal H_X,[p]}+\|h\|_{\ell^p}\big).
 \tag{13}
$$

**全平面规范方程。** 令 $M_h=-\Delta+|Q_h|^2$。由 (6)，每个 $B'_z$ 上
$$
 \|u\|_2\le C\big(\|\nabla u\|_2+\|Q_h u\|_2\big).
$$
确对均值用 (6)，减去均值的部分用 Poincaré。平方求和给一致正隙。由弱解和 $\Delta u\in L^2$ 的估计，$M_h:H^2\to L^2$ 可逆且
$$
 \|M_h^{-1}f\|_{H^2,[p]}\le C\|f\|_{L^2,[p]}
 \quad(f\in L^2).
 \tag{14}
$$
对 $p=\infty$，取 $\omega=e^{-\sigma\sqrt{1+|x-z|^2}}$。将全局估计用于 $\omega u$，由乘积法则，
$\|M_h(\omega u)-\omega M_hu\|_2\le C\sigma\|\omega u\|_{H^2}$。
取 $\sigma$ 充分小吸收，$\|\omega f\|_2\le C_\sigma\|f\|_{L^2,\mathrm{ul}}$，在 $B_z$ 上去权即得。此证对 $u\in H^2_{\mathrm{ul}}$ 也直接给同一先验估计，因为 $\omega u\in H^2$。

所求规范参数 $\beta$ 满足
$$
 \begin{split}
 0&=-\operatorname{div}(T-B_h)-\Delta\beta
                    +\Im(\overline{Q_h}e^{i\beta}S)\\
  &=M_h\beta+f_h+N_h(\beta),\\
 f_h&=\Im(\overline{Q_h}\eta_h)-\operatorname{div}\alpha_h,\\
 N_h(\beta)&=|Q_h|^2(\sin\beta-\beta)
                 +\Im\big(\overline{Q_h}\eta_h(e^{i\beta}-1)\big).
 \end{split}
 \tag{15}
$$
若 $\beta,\beta'$ 在 $H^2_{\mathrm{ul}}$ 半径 $\rho$ 的闭球内，二维嵌入与 (13) 给
$$
 \|N_h(\beta)-N_h(\beta')\|_{L^2,[p]}
 \le C(\rho^2+\varepsilon+r)\|\beta-\beta'\|_{H^2,[p]}.
$$
先取 $\rho$ 小，再取 $r,\varepsilon$ 小。映射 $-M_h^{-1}(f_h+N_h(\cdot))$ 在上述闭球与全局 $H^2$ 的交集中保持该球，并对全局 $H^2$ 距离压缩。此交集在该距离下完备，无需全局初值小。所得 $\beta_h$ 在一致局部小球内唯一，且
$$
 \|\beta_h\|_{H^2,[p]}+
 \|(\zeta_h,T+d\beta_h-B_h)\|_{\mathcal H(B_h),[p]}
 \le C\big(\|w_0\|_{\mathcal H_X,[p]}+\|h\|_{\ell^p}\big),\qquad
 \zeta_h=e^{i\beta_h}S-Q_h .
 \tag{16}
$$
第一项由 (14) 吸收非线性项得到，第二项如 (9) 后的乘积估计。这里 $\|S\|_{L^4,\mathrm{ul}}\le C$ 已足够。

从 (15) 第一行以 $\beta_k$ 代入 $h$ 处，残量为
$\operatorname{div}(B_h-B_k)+\Im((\overline{Q_h}-\overline{Q_k})e^{i\beta_k}S)$。
由 (12)，其 $L^2,[p]$ 范数至多 $C\|h-k\|_{\ell^p}$。相减后再用 (14) 和吸收得
$$
 \|\beta_h-\beta_k\|_{H^2,[p]}
 +\|\zeta_h-\zeta_k\|_{L^2,[p]}
 \le C\|h-k\|_{\ell^p}.
 \tag{17}
$$
这一步没有对 $S$ 作平移微分。

对固定 $h$，若另一个规范也给出一致局部充分小的场差并满足同一规范条件，则如 (8) 所证，两规范之比在各小盘上距一的 $H^2$ 范数一致小。故其主幅角给出全局一致局部小的 $H^2$ 实提升。与 $\beta_h$ 相加以后仍在 (15) 的唯一性球内（此前将 $r,\varepsilon$ 再缩小），故两圆值规范相同。取 $h=0$ 已给出固定中心的断言。

##### 四　固定平移自由度

定义离散向量
$$
 A_i(h)=C_{x_i+h_i}(V),\qquad
 R_i(h)=C_{x_i+h_i}(U_{X+h}),\qquad
 J_i(h)=\int K(x-x_i-h_i)|\zeta_h(x)|^2\,dx .
$$
令 $c=1$ 仅用于 (c)，其余取 $c=0$。按 (3) 的三种取法，中心方程分别等价于
$$
 \Phi(h):=A(h)-(1-b)R(h)-cJ(h)=0 .
 \tag{18}
$$
事实上 $\tilde g=e^{i(\beta_h-\Theta_h)}g$ 给出的标量差为 $e^{-i\Theta_h}\zeta_h$，故 $A(h)-R(h)-J(h)$ 恰为 $D_Yw$。此规范自动满足 $G_Yw=0$。

令
$$
 \lambda=2\pi\int_0^\infty\psi(t)t^2F(t)F'(t)\,dt>0 .
$$
将 $|P|^2$ 换成 $F(|x-x_i|)^2$ 时，$A_i$ 在 $h_i=0$ 的值为零，导数为 $\lambda I$，由平移测试核后对径向函数积分即得。这正是正文第八节两个协变平移的矩阵。对一般弱场，导数可始终放在光滑的 $K$ 上。令 $u_i=\|S-P_X\|_{L^2(B_2(x_i))}$。由 (2)、(5)，
$$
 \||P|^2-|P_X|^2\|_{L^1(B_2(x_i))}\le C u_i,\qquad
 \||P_X|^2-F(|\,\cdot-x_i|)^2\|_{L^\infty(B_2(x_i))}\le C L_i(X).
$$
因此
$$
 |A_i(0)-R_i(0)|\le C u_i,\quad
 \|\partial_{h_i}A_i(h)-\lambda I\|\le C(r+u_i+L_i(X)).
 \tag{19}
$$
这些盘两两不交，$\|(u_i)\|_{\ell^p}\le C\|w_0\|_{\mathcal H_X,[p]}$。

对 $R_i$ 换元 $x=x_i+h_i+z$。本核变为 $F(|z|)^2$，其余模平方因子及其导数按不同中心的尾界估计，给
$$
 |R_i(h)|\le C L_i(X),\quad
 |R_i(h)-R_i(k)|
 \le C\sum_{j\ne i}e^{-0.90|x_i-x_j|}
       (|h_i-k_i|+|h_j-k_j|).
 \tag{20}
$$
由行列和界，该项的 $\ell^p$ Lipschitz 常数至多 $C\|L(X)\|_\infty$。对 $J_i$，先动测试核，再用
$||\zeta_h|^2-|\zeta_k|^2|\le(|\zeta_h|+|\zeta_k|)|\zeta_h-\zeta_k|$。
各盘 Cauchy 不等式、(16) 及 (17) 给
$$
 \begin{aligned}
 \|J(0)\|_{\ell^p}&\le C\varepsilon\|w_0\|_{\mathcal H_X,[p]},\\
 \|J(h)-J(k)\|_{\ell^p}&\le C(\varepsilon+r)\|h-k\|_{\ell^p}.
 \end{aligned}
$$
综上，
$$
 \begin{aligned}
 \|\Phi(0)\|_{\ell^p}
 &\le C\big(\|w_0\|_{\mathcal H_X,[p]}+b\|L(X)\|_{\ell^p}\big),\\
 \|\Phi(h)-\Phi(k)-\lambda(h-k)\|_{\ell^p}
 &\le C(\varepsilon+r+\|L(X)\|_\infty)\|h-k\|_{\ell^p}.
 \end{aligned}
 \tag{21}
$$
先定 $r$ 足够小，再增大 $d_0$、减小 $\varepsilon_0$，使第二式右侧系数至多 $\lambda/2$，且 $\|\Phi(0)\|_\infty\le\lambda r/2$。则 $h\mapsto h-\Phi(h)/\lambda$ 在 $\ell^\infty$ 半径 $r$ 的闭球上压缩到自身。唯一不动点在两种范数中都满足 $\|h\|_{\ell^p}\le 2\|\Phi(0)\|_{\ell^p}/\lambda$。用 (16) 并将两场同时换回 $U_Y$ 的全局标架即得 (4)，结合固定中心时规范的唯一性完成证明。

##### 五　与二次型估计的衔接

(a) 可直接与 [V3, DA3] 的约束修正场比较。若只与乘积场比较，则 (c) 直接落在去掉规范与平移的空间上，(b) 的线性矩误差为二阶小量。具体地，三种条件均给
$$
 \|D_Y w\|_{\ell^2}
 \le C b\|L(Y)\|_{\ell^2}
       + C\|w\|_{\mathcal H_{Y,\mathrm{ul}}}\|w\|_{\mathcal H_Y}.
$$
前项可对总相互作用估计。若 $d_Y$ 是 $Y$ 的最小间距，
$$
 \|L(Y)\|_2^2
 \le C e^{-0.70d_Y}\sum_{i< j}K_0(|y_i-y_j|).
$$
对每个 $i$ 以 $K_0$ 加权用 Cauchy 不等式，另一因子是
$\sum_{j\ne i}e^{-1.80r_{ij}}/K_0(r_{ij})\le C e^{-0.70 d_Y}$，由 $r_{ij}=|y_i-y_j|$、$K_0(r)\asymp e^{-r}/\sqrt r$ 与分离求和即得。

因此用正文第八节单核谱隙及 DA3 的多核分割不等式，有
$$
 E_s''(U_Y)[w,w]\ge c_s\|w\|_{\mathcal H_Y}^2-C b\|L(Y)\|_2^2
$$
只要一致局部范数充分小。相应能量 Taylor 二阶展开的余项绝对值至多
$C(\nu+\nu^2)\|w\|_{\mathcal H_Y}^2$，其中 $\nu=\|w\|_{\mathcal H_{Y,\mathrm{ul}}}$。确三次项由 $|D_{A_Y}\xi|\,|\alpha|\,|\xi|+|\alpha|^2|\xi|+|\xi|^3$ 控制，四次项由 $|\alpha|^2|\xi|^2+|\xi|^4$ 控制。在每个单位盘用 $H^1\hookrightarrow L^4$ 与抗磁不等式，取一或两份局部范数的上确界，再按有限重叠求和即可。该吸收不需要 (2) 的全局右端小。

#### 稀薄场的横向能量、近极小判据与低谱

固定 $s>1$。取《二型平面磁涡旋的尖锐度数界与下临界场结晶》第三版第一、二、八节的能量、正单核 $U=(P,A)$、单核能量 $\gamma$ 和单核带规范谱隙。取 [V3, DA1–3] 的乘积、磁尾、中心矩及其约束解，单核谱输入可完全用上述第八节。以下各式用于有限点组，常数只依赖 $s$ 和一次固定的测试函数，不依赖点数、直径或最大空盘。对负度可整体共轭。

##### 一　结论

记 $X=\{p_1,\dots,p_n\}$，$d_{ij}=|p_i-p_j|$，$d=\min_{i< j}d_{ij}$，$n\le1$ 时 $d=\infty$。置
$$
 \mathcal P_X=\sum_{i< j}K_0(d_{ij}),\qquad
 J_a(X)=\sum_{i< j}e^{-a d_{ij}},\qquad
 \tau=\min(1/20,(\sqrt s-1)/16).
$$
在光滑全局表示下写
$$
 U^0=(P^0,A^0)=\left(\prod_i P_i,\sum_i A_i\right),\qquad
 U_*=U[X]=U^0+w_* .
$$
下标 $i$ 表示单核平移。空积为真空。场差 $z=(\zeta,a)$ 的实 Hilbert 范数和一致局部范数为
$$
 \|z\|_X^2=\int (|\zeta|^2+|D_{A^0}\zeta|^2+|a|^2+|\nabla a|^2),
 \qquad |z|_{u,X}=\sup_y\|z\|_{X;B_1(y)} .
$$
记全局空间为 $\mathcal H_X$，$\|z\|_2$ 仅计两种分量的 $L^2$。比较标量时所有场同时变换规范。各固定半径盘上可按 DA2 去掉其余各核的极角，使 $A^0$ 一致有界，局部范数与该标架下的普通一阶范数一致等价。

取固定非零非负径向光滑函数 $\psi$，支于 $1/2<|x|<1$。令
$$
 k_i(x)=\psi(x-p_i)(x-p_i),\quad
 C_i(V)=\int k_i |P_V|^2,\quad G z=\Im(\overline{P^0}\zeta)-\operatorname{div}a .
$$
$U_*$ 满足
$$
 E_s'(U_*)+C'(U_*)^*\lambda=0,\qquad C(U_*)=0,\qquad Gw_*=0.
$$
记 $D_*=C'(U_*)$，定义横向空间及实对称型
$$
 T_X=\ker G\cap\ker D_*,\quad
 q_X=E_s''(U_*)+\sum_i\lambda_i\cdot C_i''+G^*G .
$$
写 $q_X[z]=q_X(z,z)$。单点组取原点，记 $T_1,q_1$，此时 $w_*=0,\lambda=0$。定义两个常数
$$
 \alpha_s=\inf_{0\ne z\in T_1}\frac{q_1[z]}{\|z\|_1^2},\qquad
 \nu_s=\inf_{0\ne z\in T_1}\frac{q_1[z]}{\|z\|_2^2}.
 \tag{N1}
$$
这里 $\|z\|_1$ 专指单点组的一阶范数，$\|z\|_2$ 始终为 $L^2$ 范数。两常数均在 $(0,1)$ 内。

**定理。** 存在 $d_s<\infty$、$\epsilon_s>0$ 和 $b,C>0$。设 $d\ge d_s$，任意场 $V=U^0+w$ 满足
$$
 w\in\mathcal H_X,\qquad \epsilon=|w|_{u,X}\le\epsilon_s,\qquad
 C(V)=0,\qquad Gw=0 .
 \tag{N2}
$$
无需驻性、逐点模界、零点正则性或全局小范数。记 $h=V-U_*=w-w_*$，则
$$
 \begin{aligned}
 \|w_*\|_X^2+\|\lambda\|_{\ell^2}^2&\le C J_{1.8}(X),\\
 |E_s(U_*)-n\gamma-A_s\mathcal P_X|&\le C J_{1+4\tau}(X),\\
 \left(\tfrac12\alpha_s-C(\epsilon+e^{-bd})\right)\|h\|_X^2
 &\le E_s(V)-E_s(U_*)\le C\|h\|_X^2 .
 \end{aligned}
 \tag{N3}
$$
$A_s$ 为 DA2 的 $2\pi c_s^2$，$c_s$ 是磁尾系数。用 $\nu_s$ 和 $\|h\|_2^2$ 可同时替代末行的下界。特别有
$$
 \begin{aligned}
 E_s(V)-n\gamma
 &\ge A_s\mathcal P_X-CJ_{1+4\tau}(X)
   +\left(\tfrac12\alpha_s-C(\epsilon+e^{-bd})\right)\|w\|_X^2,\\
 E_s(V)-n\gamma
 &\le A_s\mathcal P_X+CJ_{1+4\tau}(X)+C\|w\|_X^2 .
 \end{aligned}
 \tag{N4}
$$
因 $K_0(r)\asymp e^{-r}/\sqrt r$ 于 $r\ge1$，误差 $J_{1+4\tau}\le C e^{-3\tau d}\mathcal P_X$。故在此邻域内，允许 $n$ 随序列任意改变，
$$
 E_s(V)-n\gamma\longrightarrow0
 \quad\Longleftrightarrow\quad
 \mathcal P_X+\|w\|_X^2\longrightarrow0 .
 \tag{N5}
$$
在 $\mathcal P_X>0$ 且 $d\to\infty$ 时，超额与 $\mathcal P_X$ 之比趋于 $A_s$ 当且仅当 $\|w\|_X^2=o(\mathcal P_X)$。单点或空组去掉全部点对项，空组还可将 (N3) 的 $\alpha_s,\nu_s$ 同时改成一。以下还给出精确平方表示、固定中心的强凸性、无需预先选定规范的版本，以及阈值一以下固定闭区间中横向谱的指数逼近。第七节进一步算出修正场的首项 (N26) 和完整磁交叉首项后的精确负修正 (N27)–(N28)。

##### 二　按每一对实际距离控制乘积和修正

令 $r_i=|x-p_i|$，$F_i=|P_i|^2$，$t_i=1-F_i$，$j_i=\Im(\bar P_i D_{A_i}P_i)$。由 DA2 的单核尾及原点光滑性，
$$
 |t_i|+|\nabla F_i|\le C e^{-(1+8\tau)r_i},\qquad
 |D_{A_i}P_i|+|B_i|+|j_i|\le C e^{-0.98r_i}.
$$
对每个 $\sigma>0$ 有 $\sup_x\sum_i e^{-\sigma r_i}\le C_\sigma$，因为分离至少一时，宽一的第 $k$ 个环内至多 $C(1+k)^2$ 点。以下使用
$$
 \int e^{-a(r_i+r_j)}\le C_{a-a'}e^{-a'd_{ij}}\qquad(0< a'< a),
 \tag{N6}
$$
即留 $a-a'$ 作可积尾。以上均不经总点数估计。

写 $R=E'_s(U^0)$ 为物理 $L^2$ 梯度。协变乘法法则和单核方程给逐点恒等式
$$
 \begin{aligned}
 R_P&=\frac{s}{2}\left(\sum_i t_i-1+\prod_i F_i\right)P^0
    -2\sum_{i< j}(D_{A_i}P_i\cdot D_{A_j}P_j)\prod_{k\ne i,j}P_k ,\\
 R_A&=\sum_i j_i\left(1-\prod_{k\ne i}F_k\right).
 \end{aligned}
$$
首式的点乘是复双线性。这里没有除以单核模。由 $0\le\sum t_i-1+\prod F_i\le\sum_{i< j}t_it_j$，得
$$
 |R|\le C\sum_{i< j}e^{-0.98(r_i+r_j)},\qquad
 |R|^2\le C\sum_{i< j} e^{-1.88(r_i+r_j)}.
$$
第二式用 Cauchy 不等式取出一致有界的 $\sum_{i< j} e^{-0.08(r_i+r_j)}$。径向单核矩为零，故
$|C_i(U^0)|\le C\sum_{j\ne i}e^{-(1+8\tau)d_{ij}}$。
在每行同样取出 $0.08$ 作求和，结合 (N6) 即有
$$
 \|R\|_2^2+\|C(U^0)\|_{\ell^2}^2\le C J_{1.8}(X).
 \tag{N7}
$$

为明确能量首项的精度，展开乘积密度。单核自项的动能差含 $|D_{A_i}P_i|^2(1-\prod_{k\ne i}F_k)$。径向交叉由 $\nabla F_i\cdot\nabla F_j/4$ 乘其余 $F_k$ 给出。势能差受 $C\sum_{i< j}t_it_j$ 控制，因 $\sum_i t_i$ 一致有界。角向交叉项为 $j_i\cdot j_j\prod_{k\ne i,j}F_k$，去掉乘积后为 $\nabla B_i\cdot\nabla B_j$。磁能交叉恰为 $B_iB_j$。所以扣去自能及上述两种磁交叉后，密度余项受
$$
 C\sum_{i< j} e^{-(1+8\tau)(r_i+r_j)}
  +C\sum_{i< j< k}e^{-0.98(r_i+r_j+r_k)}
$$
控制。第一项用 (N6)。第二项给每个三元组指定其最短边 $ij$，则 $r_i+r_j+r_k\ge3d_{ij}/2$，取 $0.8$ 供此下界，剩下 $0.18$ 对 $k$ 求和再对空间积分。因 $1+4\tau\le1.2$，再按 DA2 式 (DA3) 对每个磁交叉积分，得
$$
 |E_s(U^0)-n\gamma-A_s\mathcal P_X|\le C J_{1+4\tau}(X).
 \tag{N8}
$$

**全局修正。** 一阶范数在以下估计中可很大。对有界局部标架内的一阶场差，二维 Sobolev 不等式及有界重叠的单位盘覆盖给出
$$
 \int |z|^m\le C_m |z|_{u,X}^{m-2}\|z\|_X^2\quad(2\le m<\infty),\qquad
 \int |z|^2|\nabla_0 z|\le C|z|_{u,X}\|z\|_X^2 ,
 \tag{N9}
$$
其中 $\nabla_0=(D_{A^0},\nabla)$。确每盘用稍大盘的一阶范数控制 $L^m$，保留两次幂作全局平方求和。混合项可先用 Hölder 再求和。比如 $\int |z|\,|v|\,|\nabla_0 v|\le C |z|_{u,X}\|v\|_X^2$，把导数放在 $z$ 上的项同理。因此在一致局部一阶范数有界时，能量二阶微分沿场差 $z$ 的变化按 $\mathcal H_X\to\mathcal H_X^*$ 的范数受 $C |z|_{u,X}$ 控制。这里背景 $U^0$ 的模及协变一阶导数一致有界。各 $C_i''$ 是不交的局部零阶型。

由 DA3，$\eta_*=|w_*|_{u,X}+\|\lambda\|_\infty\le Ce^{-0.94d}$，同样控制局部二阶范数。对每个有限组，DA3 末段与空组的局部比较保证 $w_*\in\mathcal H_X$。也可在下文第六节用有限能推出这一点。记 $D_0=C'(U^0)$。DA3 的线性矩阵
$$
 \mathcal A_0=\begin{pmatrix}E_s''(U^0)+G^*G&D_0^*\\D_0&0\end{pmatrix}
$$
从 $\mathcal H_X\oplus\ell^2$ 到 $\mathcal H_X^*\oplus\ell^2$ 有一致有界逆。其所需强制性也由下节直接给出。对约束解方程在零处展开，得
$$
 \|\mathcal A_0(w_*,\lambda)+(R,C(U^0))\|
 \le C\eta_*\big(\|w_*\|_X+\|\lambda\|_{\ell^2}\big).
$$
第一分量的能量余项用 (N9)，$C''[w_*,\cdot]^*\lambda$ 可直接用 $\|\lambda\|_\infty\|w_*\|_X$ 控制。第二分量是各盘 $O(\|w_*\|_{L^2(B_1(p_i))}^2)$ 的平方求和范数。吸收小项，由 (N7) 得 (N3) 首行。能量变化至多 $|\langle R,w_*\rangle|+C\|w_*\|_X^2\le C J_{1.8}$。联合 (N8) 得 (N3) 次行。

##### 三　约束校正、分割与横向型

约束 $D_*$ 有支在各核盘的右逆 $R_*$，且 $G R_*=0$。在第 $i$ 盘取 $(P^0\, k_i\cdot b,0)$，再用矩阵
$$
 2\int k_i\otimes k_i\,\Re(\overline{P_*}P^0)
$$
的逆重标 $b$，其中 $P_*$ 是 $U_*$ 的标量。每个矩阵一致趋近同一个正标量阵，故 $\|R_*\|_{\ell^2\to\mathcal H_X}\le C$。同法适用于 $D_0$。

同时校正 $G$ 可取
$$
 \mathcal R g=(i P_* \chi,d\chi),\qquad
 S\chi=g,\qquad S=-\Delta+\Re(\overline{P^0}P_*).
 \tag{N10}
$$
有 $G\mathcal R=I,\ D_*\mathcal R=0$。$S$ 满足一致正隙。先对单核用盘外模下界、内盘紧性，真空时直接成立。多核取各个半径 $M$ 内为一、半径 $2M$ 外为零的截断 $\chi_i$ 和余下的 $\chi_0$，令平方和恒一，斜率 $O(1/M)$。可在各不交过渡环取同一角函数的正余弦。固定 $M$ 足够大，令 $d\gg M$。内盘势与单核相差 $O_M(e^{-cd})$，外部与一相差 $O(e^{-cM})$，截断误差是 $O(M^{-2})$ 倍零阶范数平方，给出主张。再由 $-\Delta\chi=g-(S+\Delta)\chi$ 得 $S^{-1}:L^2\to H^2$ 一致有界，故 $\mathcal R:L^2\to\mathcal H_X$ 一致有界。用 $P^0$ 替代 $P_*$ 同样成立。于是
$$
 \Pi_X=I-R_*D_*-\mathcal R G
 \tag{N11}
$$
是到 $T_X$ 的一致有界投影。

下面也用到 (N10) 的加权形式。若 $\rho$ 及 $\rho^{-1}$ 各自有界，且 $\|\nabla\log\rho\|_\infty\le\kappa$ 充分小，则
$$
 \|\rho\,\mathcal R g\|_X\le C\|\rho g\|_2 .
 \tag{N12}
$$
常数与权的上下界无关。以 $\rho^2\chi$ 测 $S\chi=g$，得到 $\langle S(\rho\chi),\rho\chi\rangle=\int \rho^2 g\chi+\int|\nabla\rho|^2\chi^2$，由正隙控制加权一阶范数。在单位盘用内估计控制 $\nabla^2\chi$，按中心权平方求和即可升到二阶，因为双倍盘上权比一致有界。此证法也适用于 $\rho^{-1}$ 和 Lipschitz 权。

单核由第八节的谱隙及中心矩在平移核上满秩，得 $q_1[z]+|D_1 z|^2\ge c\|z\|_1^2$，其中 $D_1$ 是单核中心矩微分。空组上取真空标架，带规范型等于
$$
 q_{\rm v}[z]=\int\big(|\nabla\zeta|^2+|\nabla a|^2+
                      s|\Re\zeta|^2+|\Im\zeta|^2+|a|^2\big)
 \tag{N13}
$$
（两项混合导数分部相消）。带规范的多核型有精确的平方分割公式
$$
 \sum_j q_X[\chi_j z]=q_X[z]+\int\sum_j|\nabla\chi_j|^2 |z|^2.
 \tag{N14}
$$
事实上所有一次交叉项由 $\sum_j\chi_j\nabla\chi_j=0$ 消去，联络变分的旋度和散度所生的平方分别是叉积和点积的平方。$\|\cdot\|_X^2$ 有同一误差，$\|\cdot\|_2^2$ 没有误差。

上述 $M,2M$ 截断下，核盘内的型在单核光滑标架中与单核型相差 $O_M(e^{-cd})$ 倍一阶范数平方，矩差为核盘 $L^2$ 范数的 $O(e^{-cd})$ 倍。外域在真空标架中与 (N13) 相差 $O(e^{-cM})$ 倍一阶范数平方。各结论由 DA2 尾及 DA3 局部修正界代入二次型得到，乘子项只在核盘内。外域测试延零到整平面使用 (N13)。$D_*$ 的支集均在相应截断等于一处。故
$$
 \begin{aligned}
 q_X[z]+\|D_*z\|_{\ell^2}^2&\ge c\|z\|_X^2,\\
 q_X[z]-\beta m_X[z]&\ge c_\beta\|z\|_X^2
              -C_\beta\sum_i\|z\|_{L^2(B_{2M}(p_i))}^2
 \end{aligned}
 \tag{N15}
$$
对任一固定 $\beta<1$，$M$ 及最低分离要求可随 $\beta$ 取大。这里 $m_X[z]$ 可取 $\|z\|_X^2$ 或 $\|z\|_2^2$。第二式在核盘内只用主部系数至少 $1-\max(\beta,0)>0$，一次项以小倍梯度平方加常数倍局部 $L^2$ 控制。第一式对 $U^0,D_0$ 也成立，只要在 $q_X$ 的定义中置 $w_*,\lambda$ 为零。结合 $D_0$ 右逆，在 $\ker D_0$ 上解强制方程再读出乘子即得第二节所用逆界。

##### 四　阈值一以下的谱

对上述两种 $m_X$ 分别讨论 $T_X$ 上的弱本征问题
$$
 q_X(z,v)=\mu\,m_X(z,v)\qquad(v\in T_X).
 \tag{N16}
$$
**谱结论。** 对固定 $0<\theta<1$，若 $\theta$ 不是相应的单核本征值，则 $d$ 充分大时，$\theta$ 以下的谱恰由单核在该区间的各个本征值的簇组成。单核值 $\mu_j$ 的重数为 $m_j$ 时，相应簇恰有 $n m_j$ 个值，按重数计，均在 $|\mu-\mu_j|\le C_\theta e^{-b_\theta d}$ 内。阈值一为两种问题的本质谱下端。特别 $n\ge1$ 时横向最佳常数分别是 $\alpha_s+O(e^{-bd})$ 和 $\nu_s+O(e^{-bd})$。

**离散性和单核试函数。** 用 $q_X$ 作 $T_X$ 内积，定义有界正自伴算子 $K_X$ 使 $q_X(K_X z,v)=m_X(z,v)$。正的广义谱值为 $\sigma(K_X)$ 中正数的倒数。对每个固定有限组，(N15) 的局部 $L^2$ 项是紧型，因而 $1$ 以下闭子区间上的广义谱离散且总重数有限。具体地，对 $\theta<\beta<1$，满足 $q_X\le\theta m_X$ 的子空间由紧型控制其一阶范数，维数必有限，应用于相应谱投影即得。若固定组的分离达不到该 $\beta$ 所用的分割尺度，可用包含整个有限组的单个大盘，盘内按主部估计，盘外用趋于真空，结论相同。反向在远离全部核的任意多个不交大盘内，以实光滑紧支函数的旋转梯度作 $a$、置 $\zeta=0$。此时约束均为零。伸缩使 $\|\nabla a\|_2^2/\|a\|_2^2$ 任意小，再平移到足够远，得到任意大维数的子空间，其商均小于 $1+\varepsilon$，故本质谱下端为一。

单核时 $T_1$ 包含所有 $(0,a)$、$\operatorname{div}a=0$。在其上 $q_1=\int(|\nabla a|^2+|P|^2|a|^2)$。对 $R>2$ 取
$$
 a_R=\nabla^\perp\left(x_2\varphi\left(\frac{\log |x|}{\log R}\right)\right),
$$
其中 $\varphi$ 在 $(-\infty,0]$ 为一、$[1,\infty)$ 为零且光滑。$a_R$ 在单位盘是常向量，模为一，过渡环内 $|\nabla a_R|\le C/(|x|\log R)$。于是梯度平方积分为 $O(1/\log R)$，而 $\int(1-|P|^2)|a_R|^2$ 有严格正的固定下界。这给出 (N1) 两个商均可严格低于一。由强制性与刚证的离散性，两个正下确界都取到。

**先计重数。** 对一个避开单核谱的 $\theta<1$，设单核 $<\theta$ 的谱子空间为 $L$，维数 $m$。空组与单点组的重数结论直接成立，以下取 $n\ge2$。取半径 $d/8,d/4$ 的平方分割，内盘在单核标架中的各型、范数及 $G$ 的系数误差均为 $O(e^{-cd})$，因为其余中心距离至少 $3d/4$，$D_*$ 的误差有相同界。外域与真空有同样比较。对 $z\in T_X$，令 $z_i$ 为 $\chi_i z$ 在单核标架平移回原点后延零的场差。由
$G(\chi_i z)=\chi_i Gz-\nabla\chi_i\cdot a$、矩支集和 (N11)，
$$
 \sum_i\|z_i-\Pi_1 z_i\|_1^2
       \le C(d^{-2}+e^{-cd})\|z\|_X^2.
 \tag{N17}
$$
对每个 $i$ 加上 $\Pi_1 z_i$ 与 $L$ 按 $q_1$ 正交的条件，共至多 $nm$ 个线性约束。其上单核有 $q_1\ge(\theta+\sigma)m_1$，$\sigma>0$ 可固定使 $\theta+\sigma<1$。利用 (N17)、(N14) 和真空下界，得到
$$
 q_X[z]\ge(\theta+\sigma)m_X[z]-O(d^{-1})\|z\|_X^2 .
$$
由 (N15) 吸收，右侧给出商严格大于 $\theta$。所以低谱总重数至多 $nm$。

反向，把 $n$ 份 $L$ 用上述 $\chi_i$ 截断、平移入各盘并换回多核标架，相加得 $v$。这些截断在固定有限维 $L$ 上于一阶范数下一致趋近恒等。由不交性及系数比较，$q_X[v]$ 和 $m_X[v]$ 与输入的直和型之差均为 $o(1)$ 倍输入的一阶平方和。$Gv,D_*v$ 的平方和也受同一误差控制。按 (N11) 用 $\Pi_X v$ 校正后误差仍为 $o(1)$，与 $n$ 无关。因 $L$ 上商与 $\theta$ 有正间隔，这给出维数 $nm$ 且商严格小于 $\theta$ 的子空间。对相邻单核谱值间的切点逐一使用即有各簇的重数。空组只用 (N13)。

**指数精度。** 只需对单核本征函数证明指数衰减。设 $z\in T_1$ 解 (N16)，$\mu<1$，置 $B=q_1-\mu m_1$。用 (N11) 分解任意 $v$，得
$$
 B(z,v)=\langle p,G_1v\rangle +\ell\cdot D_1v,\qquad
 \|p\|_2+|\ell|\le C\|z\|_1 .
 \tag{N18}
$$
这里 $p\in L^2$，且 $B(z,\mathcal R_1 g)=\langle p,g\rangle$。令
$\rho=\exp(\kappa\min((|x|-2)_+,L))$。将 $g=\rho^2 p$ 代入，用 (N12) 的逆权版及二次型中两因子分别乘、除 $\rho$ 的乘法法则，得
$$
 \|\rho p\|_2^2\le C\|\rho z\|_1\,\|\rho^{-1}\mathcal R_1(\rho^2 p)\|_1
              \le C\|\rho z\|_1\,\|\rho p\|_2 .
$$
再取 $v=\rho^2 z$。中心矩仍为零，$G_1v=-2\rho\nabla\rho\cdot a$。分割公式的双线性版本为
$$
 B[\rho z]-B(z,\rho^2 z)=c_\mu\int |\nabla\rho|^2|z|^2 ,
$$
其中一阶分母时 $c_\mu=1-\mu$，零阶分母时 $c_\mu=1$。因此 $B[\rho z]\le C(\kappa+\kappa^2)\|\rho z\|_1^2$。对 $\beta=\mu$ 使用 (N15)，内盘权有一致上界。取 $\kappa$ 小再令 $L\to\infty$ 得
$$
 \|e^{\kappa |x|}z\|_1+\|e^{\kappa |x|}p\|_2\le C_\mu\|z\|_1 .
 \tag{N19}
$$

固定 $\theta$ 下的一个单核值 $\mu$，只将其本征空间的 $n$ 份按前段方法移入，输入为 $(z^{(i)})_i$，记 $N^2=\sum_i\|z^{(i)}\|_1^2$，截断移入的和为 $v$，$w=\Pi_X v$。由 (N19) 及系数比较，
$$
 \|w-v\|_X\le C e^{-bd}N,\qquad \|w\|_X\asymp N .
$$
对任意 $u\in T_X$，取其在各盘的单核表示 $\widetilde u_i$。把 $(q_X-\mu m_X)(v,u)$ 与 $\sum_i B(z^{(i)},\chi_i\widetilde u_i)$ 比较。系数误差为 $O(e^{-bd})N\|u\|_X$。把截断移到第二槽所多的项都含 $\nabla\chi_i$，由 (N19) 及盘不交同阶。由 (N18)，余下各项只涉及 $G_1(\chi_i\widetilde u_i),D_1(\chi_i\widetilde u_i)$。除 $-\nabla\chi_i\cdot\widetilde a_i$ 外均由 $Gu=D_*u=0$ 及系数误差控制，而这一项与 $p^{(i)}$ 配对时用 (N19)。对各盘用 Cauchy 不等式求和，即有
$$
 |(q_X-\mu m_X)(w,u)|\le C e^{-bd}\|w\|_X\|u\|_X .
$$
故在此维数为 $n\dim\ker((q_1-\mu m_1)|_{T_1\times T_1})$ 的像空间上，$I-\mu K_X$ 按 $q_X$ 范数至多 $C'e^{-bd}$。谱投影到 $|1-\mu K_X|\le 2C'e^{-bd}$ 的区间在像空间上必单射，否则有非零向量违反此界。因而这个指数小区间至少容纳相应的全部重数。在 $\theta$ 以下各个单核值分别使用，区间最终不交，前面的重数上界即保证没有漏掉的谱。证毕。

##### 五　横向能差与能量坐标

由 $C(V)=C(U_*)=0$ 和 $Gh=0$，精确地有
$$
 (D_*h)_i=-\int k_i |\xi|^2,\qquad
 \|R_*D_*h\|_X\le C |h|_{u,X}\|h\|_2,\qquad
 h=(\xi,a) .
 \tag{N20}
$$
故 $\Pi_Xh=h-R_*D_*h$ 到 $h$ 的距离为 $O(|h|_{u,X})\|h\|_X$。取拉格朗日泛函 $\mathscr L(V)=E_s(V)+\sum_i\lambda_i\cdot C_i(V)$。其在 $U_*$ 的一阶微分为零，且在两端点等于能量。四次多项式展开给出
$$
 \begin{aligned}
 E_s(V)-E_s(U_*)={}&\tfrac12 q_X[h]\\
 &+\int\left[\Re\big(\overline{D_{A_*}\xi-iaP_*}\cdot(-ia\xi)\big)
          +\frac{s}{2}\Re(\overline{P_*}\xi)|\xi|^2\right]\\
 &+\int\left[\frac12 |a|^2|\xi|^2+\frac{s}{8}|\xi|^4\right].
 \end{aligned}
 \tag{N21}
$$
其中 $U_*=(P_*,A_*)$。由 (N9)，末两行绝对值至多 $C(|h|_{u,X}+|h|_{u,X}^2)\|h\|_X^2$。同样，$|q_X[h]-q_X[\Pi_X h]|\le C |h|_{u,X}\|h\|_X^2$。据第四节的最佳常数得 (N3) 末行。若取 $L^2$ 分母，先以 (N15) 吸收相对 $q_X[\Pi_X h]$ 的小误差，再用 (N20) 比较零阶范数，得所说的 $\nu_s$ 版本。若只需固定正系数，可直接用 (N15) 第一式和 (N20)，无需第四节。

从 $h$ 换回 $w$，对有限 $d$ 用
$$
 \|h\|_X^2\ge (1-e^{-0.4d})\|w\|_X^2-e^{0.4d}\|w_*\|_X^2 .
$$
因 $e^{0.4d}J_{1.8}\le J_{1.4}\le J_{1+4\tau}$，得到 (N4)。上界用 $\|h\|_X^2\le 2(\|w\|_X^2+\|w_*\|_X^2)$ 即可。$d=\infty$ 时 $h=w$。缩小 $\epsilon_s$、增大 $d_s$ 使两个正系数均有正下界，(N5) 及首项饱和条件随之成立。

**精确平方和强凸性。** 在 $T_X$ 取 $|v|_{u,X}$ 充分小，在零附近解
$$
 h(v)=v+R_*c(v),\qquad C(U_*+h(v))=0 .
$$
设 $R_i$ 为 $R_*$ 第 $i$ 个块。每盘独立解
$$
 c_i=-\int k_i |v_P+(R_i c_i)_P|^2 .
$$
右边在小球内对 $c_i$ 的导数范数小于 $1/2$，故有唯一小解。若 $l_i(v)=\|v\|_{L^2(B_1(p_i))}$，直接微分有
$$
 |c_i(v)|\le C l_i(v)^2,\qquad
 |c_i'(v)z|\le C l_i(v)l_i(z),\qquad
 |c_i''(v)[z,z]|\le C l_i(z)^2 .
 \tag{N22}
$$
解及两个导数在全局空间成立，由有限各盘及 (N22) 可见其界与点数无关。$Gh(v)=0$，且 (N2) 中的任一小 $h$ 恰对应 $v=\Pi_X h$，因为 (N20) 的各盘系数都在唯一性球内。

令 $\mathcal F_X(v)=E_s(U_*+h(v))$。有
$$
 |\mathcal F_X''(v)[z,z]-q_X[z]|
 \le C |v|_{u,X}\|z\|_X^2\qquad (z\in T_X).
 \tag{N23}
$$
确将 $E_s$ 换成 $\mathscr L$ 再用链式法则。两次一阶导数作用在 $h$ 上的部分用 (N9)、(N22)，且 $Gh'(v)z=0$。剩下的部分是
$\sum_i\mathscr L'(U_*+h(v))[R_i c_i''(v)[z,z]]$。
每个块上的线性泛函 $\mathscr L'(U_*+h(v))R_i$ 范数至多 $C |v|_{u,X}$，因为 $\mathscr L'(U_*)=0$，且整个测试支在一个盘内。用 (N22) 对第二导数绝对求和即得。这一步没有乘上可能很大的 $\|v\|_X$。

特别地，$\mathcal F_X$ 在这个凸邻域有统一正的 Hessian 下界及统一上界。在 $T_X$ 的 $\mathcal H_X$ 内积下把 Hessian 表示为算子，令
$$
 M_X(v)=2\int_0^1(1-t)\mathcal F_X''(tv)\,dt .
$$
则 $c I\le M_X(v)\le C I$，有精确恒等式及梯度判据
$$
 E_s(V)-E_s(U_*)=\tfrac12\|M_X(v)^{1/2}v\|_X^2
 \asymp \|\mathcal F_X'(v)\|_{(T_X,\|\cdot\|_X)^*}^2 .
 \tag{N24}
$$
后一比较只需沿直线积分一阶导数，用 $v$ 自身测试下界。因而每个固定中心切片内，$U_*$ 是唯一小的约束临界点及严格极小点。空组取 $\zeta=0,a_R=R^{-1}(\nabla^\perp\varphi)(x/R)$，$\varphi$ 为非常数光滑紧支函数。该方向满足 $G=0$，一阶分母商为一，零阶分母商趋一。以下令 $n\ge1$ 且间距充分大，取 (N16) 的最低本征方向 $z$，沿 $v=t z$ 令 $t\to0$，能差除以对应的 $\|h(tz)\|^2$ 趋于最低本征值的一半。第四节给出 $d\to\infty$ 时的两个最优极限系数。这些常数对应本节明确指定的中心矩和规范切片。

##### 六　局部判据、弱场与切片的选择

**不依赖全局抵消的估计。** 对 (N2) 中的场差 $h=(\xi,a)$，定义相对于精确约束解的局部余项
$$
 \mathcal D_X(h)=e_s(U_*+h)-e_s(U_*)-D e_s(U_*)[h]
          +\sum_i(\lambda_i\cdot k_i)|\xi|^2 ,
$$
$e_s$ 是物理能量密度。因为约束相等且 $\mathscr L'(U_*)=0$，$\int\mathcal D_X(h)=E_s(V)-E_s(U_*)$。若 $\rho>0$ 是任意有界 Lipschitz 权且 $\|\nabla\log\rho\|_\infty\le\kappa_s$ 充分小，则
$$
 c\|\rho h\|_X^2\le\int \rho^2 \mathcal D_X(h)\le C\|\rho h\|_X^2 .
 \tag{N25}
$$
事实上，把权送进 (N21) 的二次项与 $q_X[\rho h]/2$ 比较。多出的导数项均含 $\nabla \rho$，且 $G(\rho h)=-\nabla\rho\cdot a$，故误差至多 $C\kappa_s\|\rho h\|_X^2$。在各个双倍单位盘上以中心权代替权作上界，(N9) 的证明给出三、四次项合计绝对值至多 $C |h|_{u,X}\|\rho h\|_X^2$。又由 (N20) 和核盘内 $|\rho/\rho(p_i)-1|\le C\kappa_s$，
$$
 \|D_*(\rho h)\|_{\ell^2}\le C(\kappa_s+|h|_{u,X})\|\rho h\|_2 .
$$
代入 (N15) 即得。因而可用 $\rho_y(x)=\exp(-\kappa_s\sqrt{1+|x-y|^2})$ 在任意区域独立检测横向偏差。此处扣除的是局部一阶微分，不能直接把物理密度差加权后断言正性。

**有限能替代全局差范数。** 设 $V$ 有限能，已经在统一表示中满足 $Gw=0$、$|w|_{u,X}$ 充分小。此时即使未给全局差范数和中心矩，也自动有 $\|w\|_X<\infty$。设 $w=(\zeta,a)$。定义非负型
$$
 L_0[w]=\int\big(|D_{A^0}\zeta-iaP^0|^2+|\operatorname{curl}a|^2+
               s(\Re(\overline{P^0}\zeta))^2+|Gw|^2\big).
$$
用 (N15) 第二式同一分割，外部与 (N13) 比较、内部仅用主部，得对每个紧支差 $u$
$$
 c\|u\|_X^2\le L_0[u]+C\sum_i\|u\|_{L^2(B_{2M}(p_i))}^2 .
$$
取在 $B_R(0)$ 为一、$B_{2R}(0)$ 外为零、导数至多 $C/R$ 的截断 $\eta$，$R\ge1$。由协变乘法、势能平方差和 $Gw=0$，
$$
 L_0[\eta w]\le C(E_s(V)+E_s(U^0))
                  +C\int\eta^2|w|^4+C\int|\nabla\eta|^2|w|^2 .
$$
末项为 $O(|w|_{u,X}^2)$，倒数第二项由双倍盘 Hölder 和 (N9) 的证明至多 $C |w|_{u,X}^2\|\eta w\|_X^2$。吸收后内盘和至多 $C_M n |w|_{u,X}^2$，令 $R\to\infty$ 即得主张。这也能用于第二节的 $w_*$，因为 DA1 已给出有限能。

这种差表示还给出 $\deg V=n$。确在包住全部点的足够大圆外去掉所有单核极角，此时 $P^0$ 为趋于一的正实函数，$A^0$ 有界，标量差在外域有普通 $H^1$ 范数。由环带平均，可取半径 $r\to\infty$ 且场边能量和差的切向一阶范数平方之和为 $o(1/r)$ 的好圆，圆上场边能量和差的切向一阶范数同时趋零，由一维 Sobolev 不等式标量差在圆上一致趋零。故该表示中相位度为零。恢复各核极角并用固定度好圆公式，得到原度恰为 $n$。

**只比较乘积场。** 如改用 $C(V)=C(U^0)$ 或线性条件 $D_0 w=0$，仍有 (N4)–(N5) 及相应的首项饱和判据。事实上这两种条件都有
$\|D_0 w\|_{\ell^2}\le C\epsilon\|w\|_2$，且 $\|(D_*-D_0)w\|_{\ell^2}\le C e^{-bd}\|w\|_2$。把 $w$ 用 (N11) 投到 $T_X$，得
$$
 E_s''(U^0)[w,w]\ge
       (\alpha_s-C(\epsilon+e^{-bd}))\|w\|_X^2 .
$$
这里用了 $Gw=0$ 及 $q_X$ 与乘积带规范二次型的算子范数差 $O(e^{-bd})$。在乘积处 Taylor 展开，线性项绝对值由 (N7) 控制为
$$
 |\langle R,w\rangle|\le e^{-0.4d}\|w\|_X^2+C e^{0.4d}J_{1.8}(X)
$$
（$d=\infty$ 时直接为零），其余用 (N8)–(N9) 即得。要直接使用 (N3) 的中心及 (N24) 的精确平方，取 $C(V)=0$ 的切片。

若输入只给出每个单位盘上模局部规范靠近稀薄乘积，可先用《有限能弱场在稀薄乘积场附近的全局规范与中心坐标》第一节的条件 (a) 调制到 (N2)。它给出 $Y=(p_i+b_i)$，$\|b\|_\infty=O(\epsilon_{\rm loc}+e^{-cd})$，其中 $\epsilon_{\rm loc}$ 是局部比较误差。由 $|K_0'|/K_0=K_1/K_0\le C$ 于大距离，逐对积分得
$$
 e^{-C\|b\|_\infty}\mathcal P_X\le \mathcal P_Y\le e^{C\|b\|_\infty}\mathcal P_X .
$$
故原始点组和调制点组可用于同一个趋零判据，精确能差和横向谱按调制后的中心解释。若 $\epsilon_{\rm loc}\to0$ 且 $d\to\infty$，首项饱和系数也不变。这里的进入条件是局部模规范接近。由《任意总度的近极小弱场在固定盘上的强逼近》(CL0)–(CL1)，超额充分小的内禀有限能场可以进入此邻域。

##### 七　修正场的首项及二阶作用

还能求出 (N3) 中修正本身的首项。这会给出 $A_s K_0$ 之后的第一个非零能量项，在 $s=4$ 处有不同的距离幂。以下所有相对小量均按 $d\to\infty$、固定 $s$ 理解，对任意有限点组一致。只写 $n\ge2$ 的情形。置
$$
 \begin{gathered}
 m=\sqrt s,\qquad a=c_s\sqrt{\pi/2}=\sqrt{A_s}/2,\qquad
 Q_s=\pi^{3/2} a^4=\pi^{3/2} A_s^2/16,\\
 \mathcal S_X=\sum_{i< j} e^{-2d_{ij}}/\sqrt{d_{ij}},\qquad
 Z_X=(P^0 z_X,0),\qquad z_X=2\sum_{i< j}j_i\cdot j_j .
 \end{gathered}
$$

**修正项。** 对全部 $s>1$，
$$
 \begin{aligned}
 \|w_*+Z_X/s\|_X^2+\|\lambda\|_{\ell^2}^2 &=o(\mathcal S_X),\\
 \|Z_X\|_X^2&=(4Q_s+o(1))\mathcal S_X,\\
 E_s(U_*)-E_s(U^0)&=-(2Q_s/s+o(1))\mathcal S_X .
 \end{aligned}
 \tag{N26}
$$
因此修正的主要成分是实标量方向，其首项可由两两磁流点积直接给出。

**二阶作用。** 单核记 $t=1-|P|^2$，令
$$
 H=(-\Delta+s)t=2|D_A P|^2+s t^2,\qquad
 c_t=(2\pi)^{-1}\int e^{m x_1}H(x)\,dx\quad (1< s<4).
$$
定义正函数
$$
 L_s(r)=
 \begin{cases}
 \frac{\pi}{2}c_t^2 K_0(mr), & 1< s<4,\\[2pt]
 \frac{Q_s}{4}\sqrt r\,e^{-2r}, & s=4,\\[2pt]
 Q_s\left(\frac{1}{s-4}+\frac{2}{s}\right)e^{-2r}/\sqrt r, & s>4 .
 \end{cases}
 \tag{N27}
$$
有
$$
 E_s(U_*)=n\gamma+A_s\mathcal P_X
            -(1+o(1))\sum_{i< j}L_s(d_{ij}) .
 \tag{N28}
$$
这里保留整个 $K_0$，其自身的逆距离幂展开在本式第二尺度之前。结合 (N24)，对一般 (N2) 场只需在右端加 $\|M_X(v)^{1/2}v\|_X^2/2$，同一个相对误差独立于场差。特别地，一般场达到 (N28) 精度当且仅当
$$
 \|w-w_*\|_X^2=o\left(\sum_{i< j}L_s(d_{ij})\right).
$$
$s\le4$ 时可把左侧换为 $\|w\|_X^2$，$s>4$ 时可换为 $\|w+Z_X/s\|_X^2$。这一层的中心必须按指定矩固定。

###### 7.1　尾及二点积分

记 $g(r)=e^{-r}/\sqrt{1+r}$，$g_i=g(r_i)$。DA2 的 $B=(K_0/(2\pi))*W$ 和径向 Green 公式给
$$
 B(r)\sim -B'(r)\sim B''(r)\sim a\,e^{-r}/\sqrt r .
$$
实际上 $W=O(e^{-1.97r})$，将 $I_0$ 积分延至无穷后余项及其一阶导数比首项指数小，二阶导数由方程给出。因此 $j=-\nabla^\perp B$ 满足 $|j|+|\nabla j|\le Cg$，单核角向速度在外域为 $j/|P|^2$。径向模导数按 DA2 衰减更快。故
$$
 |D_A P|\le Cg,\qquad |D_A P|^2\sim a^2 e^{-2r}/r,\qquad
 H(r)\sim 2a^2 e^{-2r}/r,\qquad 0\le H\le C g^2.
 \tag{N29}
$$

对两中心距离 $R$，用坐标 $u=r_i+r_j-R\in(0,\infty)$、$v=(r_i-r_j)/R\in(-1,1)$。两半平面合计面积元为
$$
 dx=\frac{2r_i r_j}{\sqrt{u(2R+u)}\sqrt{1-v^2}}\,du\,dv,\qquad
 r_{i,j}=\frac{R(1\pm v)+u}{2}.
 \tag{N30}
$$
不对称被积量取上下两值平均。确 $|\nabla r_i\times\nabla r_j|=\sqrt{u(2R+u)}\,R\sqrt{1-v^2}/(2r_i r_j)$，再换变量即可。若 $|F_R|\le Cg_i^2g_j^2$，则把积分乘 $\sqrt R e^{2R}$ 后，被积量受 $C e^{-2u}u^{-1/2}(1-v^2)^{-1/2}$ 控制。对固定 $u,v$，两半径均趋于无穷，两径向单位向量趋于反向。因而
$$
 \begin{aligned}
 \int g_i^2 g_j^2&\sim \pi^{3/2}e^{-2R}/\sqrt R,\\
 \int (j_i\cdot j_j)^2&\sim Q_s e^{-2R}/\sqrt R,\\
 \int |\nabla(j_i\cdot j_j)|^2&=o(e^{-2R}/\sqrt R).
 \end{aligned}
 \tag{N31}
$$
第一式的常数为 $\sqrt2\int_0^\infty e^{-2u}u^{-1/2}\,du\int_{-1}^1(1-v^2)^{-1/2}\,dv=\pi^{3/2}$。第三式中，角向单位向量的导数为 $O(1/r_i+1/r_j)$，两径向系数的对数导数都趋于 $-1$，故 $\nabla(j_i\cdot j_j)/(g_i g_j)\to0$。同一支配收敛还给出，若 $|F_R|\le C g_i^2g_j^2$，且 $F_R/(g_i^2g_j^2)$ 在两半径均趋于无穷时趋零，则其积分为末式的小量。对所有 $R\ge d$ 取尾部上确界后即可逐对求和。

###### 7.2　不同点对的乘积可忽略

以下求和号上标 $\ne$ 表示指标两两互异。对任意总点数有
$$
 \int\left[\sum_{k,i,j}^{\ne}(1+r_k)g_k^2g_i g_j+
             \sum_{i,j,k,l}^{\ne}g_i g_j g_k g_l\right]
       =o(\mathcal S_X).
 \tag{N32}
$$
证明需防止一个长点对旁有许多短距点。记 $h_p$ 为中心 $p$ 在整个点组中的最近距离。把每个待估项指定给参与的某个中心 $p$，使 $h_p$ 在参与者中最小，记 $L=h_p$。四点项总半径至少 $(2+c)L$。确把两两六个距离下界 $L$ 相加先得 $2L$，取等会要求每一对距离都为 $L$，平面中四点不可能。缩放 $L=1$，把观察点平移至原点，在总半径至多三的紧集上即有一致间隔。三点项中若 $\max(d_{ki},d_{kj})>(1+1/10)L$，则 $2r_k+r_i+r_j\ge(2+1/10)L$。两种情况均留出小固定比例的指数供积分、吸收多项式及对其余指标求和。具体地，将留出的各个 $e^{-\sigma r_j}$ 对 $j\ne p$ 独立装填求和，用 $e^{-\sigma r_p}$ 做空间积分，合计至多 $C\sum_p e^{-(2+c')h_p}$。

余下三点中两条边长均在 $[L,1.1L]$，第三边至少 $L$。从 $k$ 向 $i,j$ 的两个单位向量之和模长至多 $2-c$，由余弦公式可知。分别以这两个方向投影得
$$
 2r_k+r_i+r_j\ge d_{ki}+d_{kj}+c r_k.
$$
因 $(1+r_i)(1+r_k)\ge1+d_{ki}$，对 $j$ 同理，单项积分至多 $C e^{-2L}/(1+L)$。给定所指定的 $p$，其余两点均在 $3L$ 盘内，且各自最近距离至少 $L$，故共有常数种选择。最后
$\sum_p e^{-2h_p}/\sqrt{h_p}\le2\mathcal S_X$，即得 (N32)。尤其 $\|\sum_{i< j}g_i g_j\|_2^2=O(\mathcal S_X)$，所有非对角乘积均为小量。

###### 7.3　主导的修正方向

由 (N31)–(N32)，
$$
 \|z_X\|_2^2=(4Q_s+o(1))\mathcal S_X,\qquad
 \|\nabla z_X\|_2^2=o(\mathcal S_X),\qquad
 \left\|\left(\sum_i g_i\right) z_X\right\|_2^2=o(\mathcal S_X).
 \tag{N33}
$$
末式中非对角项用 $\sum_i g_i\le C$。对角项只需估 $\sum_{i< j}g_i^2g_j^2\sum_k g_k$。$k=i,j$ 用 (N31) 后的支配收敛，$k$ 不同则用 (N32)。同样的证明适用于用 $\sum_{i< j}g_i g_j$ 替换末式中的 $z_X$。因 $1-|P^0|^2+|D_{A^0}P^0|\le C\sum_i g_i$，得
$$
 \|Z_X\|_2^2=(4Q_s+o(1))\mathcal S_X,\qquad
 \|D_{A^0}(P^0 z_X)\|_2+\|D_0Z_X\|_{\ell^2}=o(\sqrt{\mathcal S_X}).
$$
矩估计用 $\sum_i g_i$ 在所有核盘并上有正下界。

单核有 $|D_A P-iPj|\le C e^{-(1+\sigma)r}$，其中 $\sigma>0$ 取小，因外域差只含径向模导数和 $1-|P|^2$ 乘角向项。用它代换第二节的精确残差，有
$$
 |R-Z_X|\le C\sum_{i\ne j}e^{-(1+\sigma)r_i}g_j .
$$
右侧平方积分是 $o(\mathcal S_X)$。不同无序对用 (N32)，同一对合并两个方向后用 (N31) 的支配收敛。$C_i(U^0)$ 的快尾逐行取出 $\sigma$ 供求和，得 $\|C(U^0)\|_{\ell^2}=o(\sqrt{\mathcal S_X})$。因此
$$
 (R,C(U^0))=(Z_X,0)+o(\sqrt{\mathcal S_X}),\qquad
 \mathcal A_0(Z_X,0)=(s Z_X,0)+o(\sqrt{\mathcal S_X})
 \tag{N34}
$$
均在 $\mathcal H_X^*\oplus\ell^2$。为核实第二式，$GZ_X=0$，二次型动能中含 $D_{A^0}(P^0z_X)$ 的项已估，另一混合项用 $\||D_{A^0}P^0|z_X\|_2$。势能 Hessian 在实倍数 $P^0 z_X$ 上是 $s Z_X$ 加上受 $C(1-|P^0|^2)|z_X|$ 控制的误差。以上均由 (N33) 处理。

第二节的逆界与非线性吸收先给 $\|w_*\|_X+\|\lambda\|_{\ell^2}=O(\sqrt{\mathcal S_X})$，再用 (N34) 给 (N26) 首行。由 (N9)、(N34) 和 $Gw_*=0$，
$$
 \begin{aligned}
 E_s(U_*)-E_s(U^0)
 &=\langle R,w_*\rangle+\tfrac12 E_s''(U^0)[w_*,w_*]+o(\mathcal S_X)\\
 &=-\tfrac1{2s}\|Z_X\|_2^2+o(\mathcal S_X),
 \end{aligned}
$$
即为 (N26)。

###### 7.4　标量相互作用的化简

按 $m=\sqrt s$ 分三种尾。由 (N29) 和 $(-\Delta+s)t=H$，
$$
 t(r)\sim
 \begin{cases}
 c_t K_0(mr),&1< m<2,\\
 a^2 e^{-2r},&m=2,\\
 \dfrac{2a^2}{s-4}e^{-2r}/r,&m>2.
 \end{cases}
 \tag{N35}
$$
第一行用 $t=(K_0(m|\cdot|)/(2\pi))*H$ 的径向公式，因 $H$ 比 $e^{-mr}$ 快。其余取所写首项 $T$，有 $(-\Delta+s)T\sim H$，这是由
$$
 \frac{(-\Delta+s)(e^{-2r}r^\ell)}{e^{-2r}r^\ell}
        =s-4+(4\ell+2)/r-\ell^2/r^2
$$
直接算出。对任意 $\varepsilon>0$ 在充分远外域分别用 $(1\pm\varepsilon)T\pm C K_0(mr)$ 上下比较，常数调节内边界，齐次项均为 $o(T)$。由方程内估计也有 $|\nabla t|=O(e^{-\min(m,2)r})$，因右端及邻盘内 $t$ 有此界。

令 $b=\min(m,2)$，本小节只以 $b$ 表这个衰减率。单核磁源 $W=(1-\Delta)B$ 由 DA2 的公式及 (N35) 满足 $|W|\le C e^{-(1+b)r}$。故 DA2 式 (DA3) 中磁交叉误差可加强为 $O(e^{-(b+\sigma)R})$，$\sigma>0$。确用 (N6) 先得 $W*W=O(e^{-(b+3/4)R})$，再用径向 Green 公式吸收多项式即可。这里和下文，若径向源 $Y=O(e^{-(\ell+\delta)r})$、$\ell,\delta>0$，则
$$
 \frac{K_0(\ell|\cdot|)}{2\pi}*Y
       =\frac{K_0(\ell r)}{2\pi}\int e^{\ell x_1}Y(x)\,dx
            +O(e^{-(\ell+\delta/2)r}).
$$
按 DA2 的两积分式将 $I_0$ 积分延至无穷，两个尾积分用基本解的指数界即得。具体说，$t\ge1$ 时 $I_0(\ell t)\le C e^{\ell t}/\sqrt t$、$K_0(\ell t)\le C e^{-\ell t}/\sqrt t$，故两项乘以相应的外因子后均为 $O(e^{-(\ell+\delta)r})$。对上文的磁误差直接保留这个更强指数，显示式仅列一般用途的弱界。

把乘积能量扣掉 $n\gamma$ 和完整磁交叉积分，精确保留所有仅涉及两个中心的标量项。记 $K_i=|D_{A_i}P_i|^2$。第 $ij$ 对的密度为
$$
 \frac14\nabla t_i\cdot\nabla t_j-\frac12(K_i t_j+K_j t_i)
 +\frac s8(2t_i t_j-2t_i^2t_j-2t_i t_j^2+t_i^2t_j^2).
$$
由于 $H_i=2K_i+s t_i^2$，积分分部给
$$
 \int (\nabla t_i\cdot\nabla t_j+s t_i t_j)=
 \int H_i t_j=\int t_i H_j .
$$
故这一对只留下
$$
              -\frac14\int t_i H_j+\frac s8\int t_i^2t_j^2 .
 \tag{N36}
$$
最后的四次项由 (N6) 为 $O(e^{-(b+\sigma)d_{ij}})$。

为控制所有其余项，令 $u_i=e^{-b r_i}$。除角向交叉的多点差外，其余误差绝对值受 $C\sum_{i< j< k}u_i u_j u_k$ 控制。动能自项用
$|1-\prod_{\ell\ne i}F_\ell-\sum_{\ell\ne i}t_\ell|\le\sum_{j< k,\ j,k\ne i}t_jt_k$
和 $K_i\le C u_i$，径向交叉用 $|\nabla t_i|\le C u_i$ 与另外一个 $t_k$。势能展开中全部含至少三个不同指标的项，由指定其中三个指标并对其余因子用 $\prod(1+t_i)^2\le e^{2\sum t_i}\le C$ 得同界。这些三点项按最短边积分，与 (N8) 同理，合计至多 $C J_{b+\sigma}(X)$。

角向交叉多点差由 $C\sum_{k,i,j}^{\ne}g_i g_j t_k$ 控制。$b=2$ 时 $t_k\le C(1+r_k)g_k^2$，由 (N32) 得 $o(\mathcal S_X)$。$b<2$ 时取三点中最短边长 $L$，有
$$
 r_i+r_j+b r_k=(1-b/2)(r_i+r_j)+(b/2)(r_i+r_k+r_j+r_k)
                \ge(1+b/2)L .
$$
因 $1+b/2>b$，留小指数积分和求和后仍得 $C J_{b+\sigma}(X)$，可再减小 $\sigma>0$。这说明 (N36) 的化简在 $s=4$ 处仍然有效，三点项不会进入所求系数。

###### 7.5　三种距离尺度

对 $1< m<2$，
$$
 \int t_i H_j=
   \left[\frac{K_0(m|\cdot|)}{2\pi}*H*H\right] (p_i-p_j)
       =2\pi c_t^2 K_0(m d_{ij})+O(e^{-(m+\sigma)d_{ij}}).
$$
这里用 (N29)、(N6) 得 $H*H$ 有某个大于 $m$ 的衰减率，再按上面的径向公式计算指数矩。这一项在 (N36) 有系数 $-1/4$，而 (N26) 的修正为更小阶，给出 (N27) 第一行。

对 $m>2$，用 (N29)、(N35) 和 (N30) 与 (N31) 相同的支配收敛得
$$
 \int t_i H_j\sim \frac{4Q_s}{s-4}e^{-2R}/\sqrt R,\qquad R=d_{ij}.
$$
与 (N26) 相加即给 (N27) 第三行。

最后 $m=2$，此时 $t_i\le C e^{-2r_i}$，$H_j\le C e^{-2r_j}/(1+r_j)$。用 (N30) 把积分乘 $e^{2R}/\sqrt R$，其被积量受
$C(1+u)e^{-2u}u^{-1/2}(1-v^2)^{-1/2}$ 控制，因 $r_i/R\le 1+u$。逐点极限为
$$
 2a^4\,\frac{1+v}{2}\,\frac{\sqrt2 e^{-2u}}{\sqrt u\sqrt{1-v^2}} .
$$
积分等于 $Q_s$，从而 $\int t_i H_j\sim Q_s\sqrt R e^{-2R}$。这时 (N26) 比该项低一个距离幂。三种情形的每对小量都可按 $R\ge d$ 取相对上确界，多点项已单独估计，至此证得 (N28)。

#### 高绕数驻点与下确界之间的正能隙

下文只讨论固定 $s>1$。本节的驻点指对所有紧支光滑标量及磁势变分均满足 Euler 方程的整平面有限能量场。不要求二阶稳定性。采用 (JT1) 的度和规范约定。

**命题。** 存在仅依赖 $s$ 的数 $\eta_s>0$。若驻点满足 $E_s<|n|\gamma(s)+\eta_s$，则它是真空、正单核或负单核的平移、规范像。因此对所有 $|n|\ge2$，任意驻点均满足
$$
                     E_s\ge |n|\gamma(s)+\eta_s .                        \tag{R1}
$$
不预设零点位置、形状或个数，不把 $n$ 固定在有限集合。没有排除能量远离下确界的稳定驻点。

##### 稀薄场能量的求导

用 [V3, DA1–6] 中的记号。下文 $\# X=N$，用 $p_i$ 表示中心，$r_{ij}=|p_i-p_j|$，$d$ 为最小间距。$U[X]$ 是带中心矩约束的精确修正场，$U^0[X]$ 是未修正的乘积场。由定理 A 和单核强制性替换 DA1 的单核输入及 DA3 的谱输入。对任意有限点组 $N\ge2$，当 $d$ 足够大时，记
$$
  \mathcal E(X)=E_s(U[X]),\qquad
  \mathcal G(X)=\mathcal E(X)-N\gamma(s)-A_s\sum_{i< j}K_0(r_{ij}).
$$
由 (DA1) 与 (DA9)，$\mathcal G=\sum_i G_i$。先证明有 $c,C>0$，对任意数字 $a\ge0$ 和速度向量 $V=(v_i)$ 若
$$
                     |v_i-v_j|\le a(1+r_{ij}),
$$
则
$$
 |D^m\mathcal G(X)[V^{\otimes m}]|
         \le C a^m \sum_{i< j}\exp(-(1+c)r_{ij}),\qquad m=0,1,2 .        \tag{R2}
$$
零阶不需速度。特别速度可以无统一绝对上界。

对每个 $i$ 及整数 $k\ge0$，限制到点组 $X_{ik}=\{p_j:r_{ij}\le k\}$。所有求导均固定原列标号，求导后才改变截断集合。将 $G_i(X)$ 按 $G_i(X_{ik})-G_i(X_{i,k-1})$ 求和，因单点时为零，单点部分直接消失。两点组在 $D_{k-1}(p_i)$ 相同。减去公共平移 $v_i$ 后，限制速度至多 $a(1+k)$。以 $d_{ik}$ 为 $X_{ik}$ 的最小间距，在 (DA9) 用两者共同分离下界 $d_{ik}$ 和半径 $k-1$。每个非零项和其所求导数至多
$$
 C a^m(1+k)^m\exp(-(1+c)d_{ik}-c k)
$$
其中可减小 $c>0$。此处 $k\ge d$，可要求 $d\ge22$。给该项指定一对在 $X_{ik}$ 中实现 $d_{ik}$ 的点。对固定点对和 $k$，中心 $i$ 在该对任一端的 $k$ 盘内，装填界给 $C(1+k)^2$ 种可能。对 $k$ 求和即得 (R2)。这个步骤避免以 $N\exp(-(1+c)d)$ 估计总误差，后者无法控制一对近邻伴随任意多孤立点的情形。


取 $v_i=p_i-y$，其中 $y$ 任意。由 $K_0'=-K_1$ 及其标准大参数渐近，所有充分稀薄的有限点组满足
$$
 \left.\frac{d}{dt}\right|_0\mathcal E(y+(1+t)(X-y))
          \le-\frac{A_s}{2}\sum_{i< j} r_{ij}K_1(r_{ij})<0 .              \tag{R3}
$$
因 $K_0''=K_0+K_1/r$，同方向二阶导数至少为 $A_s\sum r_{ij}^2 K_0(r_{ij})/2$。这是精确约束解的能量，不含删去多体项的近似。

若有限点组 $U[X]$ 本身是无约束驻点，则 (R3) 不可能。说明可微曲线在场空间使用的理由。每次先固定有限点组。按 DA3 拉回局部标架，核盘附近使用平移，过渡带上光滑插值，盘外用真空标架。无限远处所有点组用同一个真空标架比较，即各扣除本组的极角和。两相位之商在包含全部中心的外圆度零，可沿参数光滑提升并在紧环带内截到零，得到一族全平面可用的代表。在此代表中扣除未动场后，外域差和一阶位置导数在 $H^1$ 内。具体由 DA3 紧组局域性与空组比较，未修正场有径向尾，修正及导数由指数权截断估计给 $O_X(\exp(-c|x|))$，对小 $t$ 一致。内部有限覆盖用位置可微性。在固定物理坐标下因此是可微的有限范数变分。紧支测试经截断稠密，Euler 方程的弱式在此范数连续，故一阶导数必须为零。

###### 无驻点逼近

反设存在不属于上述三类的有限能量驻点序列，$\delta_j=E_s-|n_j|\gamma\to0$。可共轭到 $n_j\ge0$。先说明弱驻点换规范。盘内取 $A^c=A+d\chi\in H^1$，则 $\nabla(e^{i\chi}P)=e^{i\chi}D_AP+iA^c e^{i\chi}P\in L^2$。新规范光滑紧支标量测试拉回为有界紧支一阶函数，取内支卷积光滑逼近，保持共同模界和几乎处处收敛。故原 $A\in L^2_{\rm loc}$ 乘测试差在二范数趋零，弱式传递，联络测试不变。用盘内 Coulomb 方程自举，再在模平方超过一处用次调和原理。因而解可取光滑规范，$f\le1$，每个解在无穷远模趋一，模全局 Lipschitz。这里应用 [V1, JT4] 局部正则性、截模的最大值原理及有限能尾界，仅对每个场单独使用。最大值原理也可将 $\Delta f^2=2|D_AP|^2-s(1-f^2)f^2$ 在 $f^2>1$ 的部分测试，或用非负次调和函数 $(f^2-1)_+$ 全局平方可积。若 $n_j=0$ 则总能量趋零，任意平移局部模规范极限为真空。

设 $n_j>0$。各场按第八节作零点横截逼近，总能量变化为 $o(1)$，$A$ 不变，标量在无穷范数和协变 $H^1$ 差均可取为 $o(1)$，故不限制平移中心。对逼近场使用 (P13)。由 $\inf\Lambda>0$ 和 (A2)，单核记号在时钟 $\tau_j$ 处取值，则
$$
 \|F(\tau_j)^2-f_j^2\|_2+\|B_j-b(\tau_j)\|_2
  +\|\nabla f_j-p(\tau_j)N_j\|_2
  +\|f_j\omega_j-X(\tau_j)N_j^\perp\|_2=o(1) .                         \tag{R4}
$$
这里 $X(r)$ 仍表示单核径向速度。第一项的严格系数在 $K=0$ 的情形由第四节两侧的严格比较保证，见下述展开。所有径向量有界，因而任一固定盘中能量有一致上界。


细核 (R4)。$\Lambda\ge(s-1)K^2$。在 $K=0$ 的内点，第四节中 $Y=R$，$N_{\rm rad}=(D-U)/A>-m$ 的严格性给 $-\dot K>-m$。另一向的 (C1) 由 $G_{1/2}>0$ 与 $S+j/3< m$ 分别给出两项**严格**上界，再按有理数覆盖引理即有 $-\dot K< m$。这里 $m=\sqrt{s}$，与分支净度无关。原点由 $K(0)>0$，无穷端由 $K,\dot K\to0$，遂得所需统一下界。为免混淆，将第七节的 $D(\tau,f)$ 写为 $D_0$。$V_0=p-K\dot K D_0/(1-K^2)$，$J+Kp=X-\dot K D_0$。系数有界，故 (P13) 给 (R4)。

回到原驻点。平移后取盘内 Coulomb 规范，$B$ 的局部平方积分给 $A$ 的局部 $H^1$ 界。在 $f\le1$ 下，$D_A P$ 的局部平方界和磁方程 $\nabla^\perp B=-j$ 给 $P$ 与 $B$ 的局部 $H^1$ 界，联络升至局部 $H^2$，再由标量方程及磁方程交替作内估计得逐阶局部界。作对角提取可用径向规范在各同心盘相容，故得到光滑的局部极限 $V_\infty$。任一原有限能量驻点的尾性质也可如此得到，因为固定场平移至无穷时各固定盘能量趋零。横截逼近和原场的模、磁场、磁流在各固定盘的极限相同，磁流用局部 $L^1$ 即可。

若时钟费用 $L_j$ 在原点发散，由一 Lipschitz 性到处局部一致发散，故 $V_\infty$ 为真空。否则取子列使 $L_j$ 及 $\tau_j$ 局部一致收敛。设极限时钟 $u$，则 $f_\infty=F(u), B_\infty=b(u)$。在 $u>0$ 上 $F$ 光滑严格递增且斜率严格正。逼近场模在该区域的任一紧集最终有正下界，且有局部 $H^1$ 强收敛。由 (R4) 得
$$
  |\nabla u|=1,\qquad
          f_\infty\omega_\infty=X(u)\nabla^\perp u .
$$
极限不可能 $u\equiv0$，因为这时整个标量与协变梯度均为零，(R4) 最后一项却要求角速度动能的局部密度趋向 $X(0)^2=p(0)^2>0$。在正时钟区 $\operatorname{curl}((W(u)/u)\nabla^\perp u)=-b(u)$，故 $W'=-ub$ 给 $\Delta u=1/u$。因此 $\nabla^2(u^2/2)=I$，每个正分支是到一点的距离场，其边界至多是该点，遂为整个去心平面。模、磁场与相位速度固定了正单核的规范类。

根据 [V3, DA4]，序列最终为间距趋于无穷的 $U[X]$。各个场能量有限，所以 $X$ 有限，否则每核附近固定小盘上的正势能一致有下界。亦可由 DA4 零点均简单正向与有限能量尾界得到。空组给真空，单点组给单核，剩余情形与 (R3) 冲突。此即 (R1)。

#### 位置力与全场梯度的最优点数幂

本节点数 $n\ge2$，$d$ 及 $r_{ij}$ 沿用 (R2)，$\phi(r)=K_1(r)$。所有常数第一步固定 $s>1$，与 $n$ 无关。记 $P=\sum_{i< j}K_0(r_{ij})$，$F=-\nabla_X\mathcal E$ 为**含全部修正**的力。下文先在约束流形上工作，末段再回到任意场。

**定理。** 对充分大 $d$，
$$
 \|F\|_{\ell^2}\ge c_s'\,\frac{P}{n^{3/2}} .                          \tag{F1}
$$
若另有 $P\le1$，则
$$
 \|F\|_{\ell^2}\ge c_s'\,\frac{\phi(d)}{\sqrt n} .                      \tag{F2}
$$
这两个不等式的点数幂分别最优，即使只考虑趋于下确界的场也如此。固定 $n$ 时还有
$$
 \liminf_{d\to\infty}\frac{\|F\|_{\ell^2}}{\mathcal E-n\gamma}
       \ \ge\ \sqrt{\frac{12}{n(n^2-1)}} .                            \tag{F3}
$$
右边可达，比值趋于右端的序列在允许平移、转动和重标号后按最近间距缩放后必渐近为单位步长直链，作用权重也有唯一比例。

##### 两个速度场

若取绝对位置做伸缩，点组中任意大空隙会使力下界退化。对每一根直角坐标轴，将所有中心的对应坐标排序，将每个相邻差 $h$ 换成 $\min(h/d,1)$，从零开始累加，最后减去均值。以这两列为各点速度 $v_i$。各坐标差同号、新差不超过旧差除以 $d$，且至少为 $\min(|\Delta x|/d,1)$，后一条由截断函数的次可加性。对每对点取绝对差最大的原坐标。因此
$$
 \|v\|_{\ell^2}\le \sqrt2\, n^{3/2},\quad
 |v_i-v_j|\le r_{ij}/d,\quad
 (v_i-v_j)\cdot(p_i-p_j)/r_{ij}\ge1/2 .
$$
将 (R2) 用于此速度，因 $\sum_{i< j}e^{-(1+c)r_{ij}}=o(P)$，$F\cdot v\ge A_s P/3$。这给出 (F1)。同一构造还给 $\,\|F\|_{\ell^q}\ge c_s' P/n^{2-1/q}$，$1\le q\le\infty$。

为测出最强一对，令 $y$ 为该对中点，$R_i=|p_i-y|$。取 $0<\beta<\min(c/4,1/4)$，其中 $c$ 为 (R2) 求和中可保留的共同指数。取
$$
 v_i=\left(1-(1+R_i/d)^{-\beta}\right)(p_i-y)/R_i ,
$$
中心值为零。这个有界单调场的径向导数为 $\beta(1+R/d)^{-1-\beta}/d$，切向导数夹在该数与 $2/(d+R)$ 之间。沿两点的连线积分，有
$$
 H_{ab}=\frac{p_a-p_b}{r_{ab}}\cdot(v_a-v_b)
 \ge\frac{\beta r_{ab}}{d}\left(1+\max(R_a,R_b)/d\right)^{-1-\beta}.
$$
最近一对有 $H_{ab}=2(1-(3/2)^{-\beta})>0$。

证明余项可以吸收。对 (R2) 的 $X_{ik}$ 在以 $p_i$ 为心的 $k$ 盘内减去 $v_i$，余速至多 $C(1+k)^2/(d+R_i)$。当 $k\le R_i/2$ 直接用导数，反之用全局 $2/d$ 导数界。与该项绑定的最近对 $a,b$ 满足 $|R_a-R_i|,|R_b-R_i|\le k$，故可把分母换成 $d+\max(R_a,R_b)$，代价再乘 $1+k$。按 (R2) 逐项求和，得到
$$
 |D\mathcal G[v]|
 \le C\sum_{a< b}\frac{e^{-(1+c)r_{ab}}}{d+\max(R_a,R_b)} .              \tag{F4}
$$
在 $\max(R_a,R_b)\le e^{2d}$ 部分，每项与 $\phi(r_{ab})H_{ab}$ 的比值至多 $C e^{-(c-2\beta)d}$，可统一吸收。其余项总和至多 $C e^{-2d}P=o(\phi(d))$，用到了总量条件。于是 $F\cdot v\ge c_s'\phi(d)$，得到 (F2) 以及
$\|F\|_{\ell^q}\ge c_s'\phi(d)n^{-1+1/q}$。此处不能把最强对的估计简单地乘上点数。

##### 能抵达点数幂的不等距直链

仅用等距直链会把力集中在两个端点。为把力分散到每个点，取参数 $a>0$，在实轴上依次放点，第一点固定在零，第 $j$ 个间隙为 $g_j\ge D$，令
$$
 t_j=a\,j(n-j)/n^2,\quad t_0=t_n=0.
$$
在这组间隙上极小化 $\mathcal E+\sum_{j=1}^{n-1}t_j g_j$。固定 $n,a$ 时各系数正，能量非负，存在极小点。取 $D$ 足够大，再取 $a$ 充分小，都不依赖 $n$。

说明关于一个间隙求导的误差有与链长无关的界。该方向速度在左列为零，在右列等于单位轴向量。(R2) 的锚点和截断半径 $k$ 只有在两侧均有点时才有贡献，因而锚点在切口任一固定端点的 $2k$ 内。每个 $k$ 至多有 $C(1+k)$ 个这样的锚点。故
$$
 \bigg|-\partial_{g_j}\mathcal E-A_s\sum_{i\le j< l}\phi(r_{il})\bigg|
 \le Ce^{-(1+c)d}.                                                    \tag{F5}
$$
每个截面主和在 $\phi(g_j)$ 与 $C\phi(g_j)$ 之间，因为跨越额外 $m$ 个间隙的项至多有 $m+1$ 个。若 $g_j=D$，增大此间隙严格降低目标，矛盾。故所有间隙为内点，$-\partial_{g_j}\mathcal E=t_j$。取最小间隙及中部截面分别代入，得 $\phi(d)\asymp a$。再取 $n/4\le j\le3n/4$，有 $\phi(g_j)\ge c_s' a$。于是 $P\asymp n a$。反射对称性使竖直力为零，各点轴向力 $F_i=t_{i-1}-t_i$，绝对值至多 $a/n$。这证明两种幂同阶最优，包括上述整个 $q$ 范围。可让 $na$ 任意小。此构造没有将相对误差逐点粗略累积到 $n$ 倍。

##### 固定点数的尖锐系数和唯一极端形状

对任意序列 $d\to\infty$，以 $w_{ij}=\phi(r_{ij})/\sum\phi$ 取极限权重 $\bar w_{ij}$，取子列使所有方向也有极限。正权边给出的每个连通分量内，减去分量重心后除以 $d$，点位收敛到 $z_i$。正权只会落在 $r_{ij}=d+O(1)$ 上，故所有这些极限边长均为一。由 (R2) 及 $K_1/K_0\to1$，归一化力 $F/(\mathcal E-n\gamma)$ 的极限 $f$ 满足
$$
 f_i=\sum_j\bar w_{ij}(z_i-z_j),\qquad \sum_i f_i\cdot z_i=1.
$$
对任一含 $m$ 点的分量，取其单位边生成树。任意树上给定一点，到其他点的图距离由小到大排列后第 $k$ 个不超过 $k$，因为只要存在距离至少 $k$ 的点就有一条路经过前 $k$ 种距离。依次摘去叶子，故所有无序点对距离平方和不超过
$\sum_{l=1}^{m-1}\sum_{k=1}^l k^2=m^2(m^2-1)/12$。
欧氏距离不大于图距离，重心恒等式给
$$
 \sum_i |z_i|^2\le\sum_{\text{各分量}}\frac{m(m^2-1)}{12}
 \le\frac{n(n^2-1)}{12}=W_n .
$$
若等号，则只有一个分量，且最长的一对必须为相距 $n-1$ 的端点，所以整组共线并按单位步长排列。Cauchy 不等式给 (F3)。再要等号必须 $f_i=z_i/W_n$，沿链相加得 $\bar w_{j,j+1}=j(n-j)/(2W_n)$，其余为零。这也确定了各间距之差的极限，因为 $\phi(d+h)/\phi(d)\to e^{-h}$。在 (F5) 的构造中令 $a\downarrow0$，固定 $n$ 时，非相邻项及余项均为 $o(a)$。权重正好趋于该比例，故 (F3) 可达。

##### 原场上的最优阶

现在允许一般有限能量场，$\delta=E_s(V)-|n|\gamma$，先按共轭取 $n\ge0$。记 $S_{-1}(V)$ 为能量一阶变分在下列内禀范数下的对偶范数
$$
 \|(\xi,a)\|_V^2=\|\xi\|_2^2+\|D_{A_V}\xi\|_2^2+\|a\|_{H^1}^2 .
$$
弱场先取局部 Coulomb 标架，在紧支一阶变分上取上确界。等价地用 (N2) 标架和其中的稠密光滑测试取上确界。两种规范之间的相位在双方联络属于局部 $H^1$ 时属于局部 $H^2$，保持紧支一阶空间；一般能量规范用等距输运的测试。记 $S_0(V)$ 为 $L^2$ 梯度范数，若不存在则取正无穷。显然 $S_0\ge S_{-1}$。

取足够小的固定 $\delta_s>0$，$\delta\le\delta_s$。由 (CL0)–(CL1)、全局选心与规范引理、(N2)–(N4)，以中心矩 $C_i$ 选心，写 $V=U[X]+h$，则
$$
 \delta\asymp P+\|h\|_X^2,\qquad
 S_{-1}(V)\asymp\|h\|_X+\|F\|_{\ell^2}.                               \tag{F6}
$$
这里 $n\le1$ 时约定 $P=\phi(d)=\|F\|=0$，且 $\delta\asymp\|h\|_X^2$。在该规范下，$\|\cdot\|_V$ 和 $\|\cdot\|_X$ 一致等价。这由单位盘上 $\|(A_V-A^0)\xi\|_2\le\|A_V-A^0\|_4\|\xi\|_4$、两种联络下均有的抗磁不等式及有限重叠直接推出。

为证明第二个比较，将 $C=C_X$ 对显式中心求导所得矩阵记为 $B_X=\partial_X C_X(U[X])$，求导时场固定。它为块对角矩阵，逐块一致接近单核可逆矩阵。由 (R3) 后的可微性、(DA4) 及对 $C_X(U[X])=0$ 的链式法则，
$$
 \nabla\mathcal E=B_X^*\lambda,\qquad
 E_s'(U[X])=-D_*^*\lambda .
$$
各盘支集分离且 $D_*$ 有一致有界右逆 (N10)–(N11)，故后者的对偶范数以及 $L^2$ 范数均与 $\|\lambda\|_{\ell^2}\asymp\|F\|_{\ell^2}$ 相当。Taylor 估计给 $\|E_s'(V)-E_s'(U[X])\|_{\mathcal H_X^*}\le C\|h\|_X$。反向控制先用 (N22)–(N24) 在中心切片测导数，因参数化导数一致有界，得 $\|h\|_X\lesssim S_{-1}(V)$，再用上式即得 (F6)。

特别地，取 $n\ge2$，有
$$
 S_0(V)\ge S_{-1}(V)\ge
 c_s'\left(\|h\|_X+\frac{\delta}{n^{3/2}}+
                      \frac{\phi(d)}{\sqrt n}\right).                  \tag{F7}
$$
(F5) 的不等距直链取 $V=U[X]$ 给 $S_0\asymp S_{-1}\asymp a/\sqrt n$ 及 $\delta\asymp n a$，所以不但作用力，而且原场的两个斜率均达到上述幂次。这个定理也给出 (R1) 的第二条证明，甚至不要求先验的驻点正则性。

##### 原场的精确最低耗散系数

对每个固定 $n\ge2$，
$$
 \lim_{\varepsilon\downarrow0}\,
 \inf_{\deg V=n,\ 0<\delta(V)\le\varepsilon}
       \frac{S_0(V)}{\delta(V)}
       =\frac1{\sqrt{\gamma W_n}} .                                    \tag{F8}
$$
等号序列的中心形状及相对间隙具有 (F3) 的刚性。注意中心矩约束的乘子一般不会沿着协变平移模式，直接取 $U[X]$ 未必给 (F8) 的精确上界。

**下界。** 记 $Z_j=-T_j$ 为单核向第 $j$ 个坐标正向移动的协变导数，$Z=(Z_1,Z_2)$。由旋转对称，
$Z^* Z=M I_2$，$M=\tfrac12\int |D_AP|^2+\int B^2=\gamma$。末等式用单核坐标伸缩及相应联络拉回求导，得到 $\int B^2=\int s u(F)^2$，各积分可以由径向尾截断后求导。用支在半径 $d/4$ 盘、在 $d/8$ 盘为一的光滑截断，构造每核平移 $Z^{(i)}$，在对应单核标架中取值再变回。各支不交。单核中心矩显式导数 $B_1$ 与场导数 $D_1$ 满足 $D_1 Z=-B_1$。由 (DA5)、单核尾和单核平移方程，
$$
 \begin{split}
 (Z^{(i)})^* Z^{(i)}&=(\gamma+o(1))I_2,\qquad
 D_{*,i}Z^{(i)}=-B_{X,i}+o(1),\\
 \|E_s''(U[X]) Z^{(i)}\|_2&=o(1).
 \end{split}
$$
最后一式在单核盘内各系数和一阶导数误差一致趋零，截断导数项受指数尾控制。对 $S_0/\delta$ 有界的序列，(F6) 给 $\|h\|_X+\|\lambda\|=O(\delta)$，故 $\mathcal E-n\gamma=\delta+O(\delta^2)$。在上述 $2n$ 个方向测试 $E_s'(V)$，Taylor 余项在对偶一阶范数为 $O(\|h\|_X^2)$，由 (N9) 得到。于是
$$
 ((Z^{(i)})^*E_s'(V))_i=\nabla\mathcal E+o(\delta),\qquad
 S_0(V)\ge\gamma^{-1/2}\|\nabla\mathcal E\|-o(\delta).
$$
结合 (F3) 即得下界和等号必要性。

**上界。** 以 $\mathscr L_1=E_s''(U)+G_1^*G_1$ 表示单核带规范线性化。对二维列 $\ell$，令 $b_\ell=-D_1^*\ell$，$\Pi=ZZ^*/\gamma$ 为 $L^2$ 正交投影。第八节单核谱隙给唯一正交于平移的解
$$
 \mathscr L_1 v_\ell=-(I-\Pi)b_\ell,\qquad
 \|v_\ell\|_{H^2}\le C|\ell|.
$$
确先在一阶型域解，主部为负 Laplace 算子得二阶估计。由中心矩的规范不变性和 $G_1 Z=0$，右边与任意紧支规范方向正交。单核为驻点，未加规范的 Hessian 消去这些方向，故
$(-\Delta+|P|^2)G_1v_\ell=0$，测试自身得 $G_1v_\ell=0$。

取 (F5) 中趋于 (F3) 等号的点组。在各核盘将 $v_{\lambda_i}$ 按同一方式截断并移植，求和为 $z$。有限维线性依赖使所丢的 $H^2$ 尾为 $o(1)|\lambda_i|$，比较系数也只产生此量级。把 $L^2$ 向量 $\Pi b_{\lambda_i}$ 作同样移植，记为 $(\Pi b_{\lambda_i})^{(i)}$。用二维一阶到四次可积、二阶到有界的嵌入展开 Euler 表达式，二次以上余项在 $L^2$ 为 $O(\|\lambda\|^2)$，得到
$$
 E_s'(U[X]+z)=\sum_i(\Pi b_{\lambda_i})^{(i)}+o(\|\lambda\|) \quad\text{于 } L^2.
$$
此处已用 $E_s'(U[X])$ 与移植的 $b_{\lambda_i}$ 之和相差 $o(\|\lambda\|)$。因 $Z^*b_\ell=B_1^*\ell$，右边范数为 $\gamma^{-1/2}\|\nabla\mathcal E\|+o(\|\lambda\|)$。改动有紧支集，保持度，能量改变 $O(\|\lambda\|^2)$。由 (F3) 的等号构造得出 (F8)。

### 第三卷　耗散流的全时间动力学与可达形状

#### 近极小弱场的全时间负梯度流

固定 $s>1$，取平面磁 Ginzburg–Landau 能量
$$
 E_s(V)=\tfrac12\int\left(|D_A P|^2+B^2+\tfrac{s}{4}(1-|P|^2)^2\right),
 \quad V=(P,A),\quad D_A=\nabla-iA,\quad B=\operatorname{curl}A .
$$
记 $j=\Im(\bar P D_A P)$，$\nabla^\perp=(-\partial_2,\partial_1)$，实 $L^2$ 梯度和无穷小规范作用为
$$
 R(V)=\left(-D_A^2P-\tfrac{s}{2}(1-|P|^2)P,\ -\nabla^\perp B-j\right),
 \qquad \mathscr D_V\Phi=(iP\Phi,d\Phi).
$$
全程使用
$$
             \partial_t V=-R(V)+\mathscr D_V\Phi .
 \tag{H1}
$$
换规范 $(P,A)\mapsto(e^{i\chi}P,A+d\chi)$ 时 $\Phi\mapsto\Phi+\partial_t\chi$。这是 (M1) 的约定。

##### 一　解的范围与结论

给定原场类中的任意有限能弱场 $V_{\rm in}$，即 $P\in H^1_{\rm loc}$、$A\in L^2_{\rm loc}$ 并有有限能量。按共轭可设度为 $n\ge0$。取 $\delta_{\rm in}=E_s(V_{\rm in})-n\gamma$，其中 $\gamma$ 是正一度极小能量。初值按保持场类的实 $H^1_{\rm loc}$ 规范理解。下文 $H^k$ 不带下标时均为平面上普通的全局 Sobolev 空间。

**定理。** 存在仅依赖于 $s$ 的 $\delta_s>0$，当 $\delta_{\rm in}\le\delta_s$ 时有如下结论。

1. 可选初值的一个全局代表和一个固定的同度径向单核乘积 $U_0$，使负梯度流在规范 $\Phi=\operatorname{div}A$ 中存在于 $[0,\infty)$。空组取真空。对每个有限 $T$，
$$
 \begin{aligned}
  V-U_0&\in C([0,T];H^1)\cap L^2(0,T;H^2)\cap H^1(0,T;L^2),\\
  \Phi&\in C([0,T];L^2)\cap L^2(0,T;H^1).
 \end{aligned}
 \tag{H2}
$$
正时刻 $V-U_0,\Phi$ 在所有阶 $H^k$ 中光滑依赖时间，特别满足 (M1) 后所需的 $C_tH^2\cap C_t^1L^2$ 和 $H^1$ 时间规范。原初值只要求在一阶空间连续进入。各时刻的度为 $n$，且对 $0\le t_1\le t_2$，
$$
 E_s(V(t_2))+\int_{t_1}^{t_2}\|R(V(t))\|_2^2\,dt=E_s(V(t_1)).
 \tag{H3}
$$

2. 解模规范唯一。比较类允许在每个时刻的邻域换表示，邻域内以一个固定的光滑有限能参照场 $U$ 为背景，要求 $V-U\in C_t H^1$，$U$ 的标量、势及各阶导数有界。要求 (H1) 在正时间按分布成立，$\Phi\in L^1_{\rm loc}((0,\infty);L^2)$，不要求它在零时刻可积。不同邻域在重叠时须表示同一规范类。此类无需预设能量不等式或正时间二阶正则性。第五节还说明如何解释仅逐时给定 $\Phi\in H^1$ 的 (M1) 正时间强解。

3. 记 $\delta(t)=E_s(V(t))-n\gamma$。存在只依赖 $s$ 的 $c>0$ 使
$$
 \delta(t)\le
 \begin{cases}
 \delta_{\rm in}e^{-ct}, &n\le1,\\
 \displaystyle\frac{\delta_{\rm in}}{1+c t\delta_{\rm in}/n^3}, &n\ge2 .
 \end{cases}
 \qquad
 \int_0^\infty\|R(V)\|_2^2\,dt=\delta_{\rm in}.
 \tag{H4}
$$
$n=1$ 时模规范在一阶范数下指数趋近一个固定平移的单核。$n=0$ 时同理趋近真空。$n\ge2$ 时可从任一正时刻应用 (M3)–(M5) 的坐标与渐近结论。

第八节另证前两项与小超额无关。下面只用静态近极小判据、普通 Sobolev 估计和热核。全时间存在性不调用涡旋运动律。为避免对长程相位取时间导数，局部适定性采用固定参照场。重新选心只用于延拓。

##### 二　局部热方程

将平移到各点的光滑径向正单核记为 $(P_i,A_i)$，取
$$
 U_X=(P_X,A_X)=\left(\prod_i P_i,\sum_i A_i\right).
$$
各 $A_i$ 散度为零。任意固定阶的 $P_X,A_X$ 及其导数一致有界，常数允许依赖 $n,s$，不依赖各点位置。$R(U_X)$ 各阶 $H^k$ 范数亦有这种界。确由 (N7) 前的逐点乘积公式，各项含某核的 $D_{A_i}P_i,j_i$ 或 $1-|P_i|^2$，这些量及各阶导数光滑且有指数尾，其余因子一致有界。度 $n$ 固定时，$A_X$ 有界也使 (N2) 的 $\|\cdot\|_X$ 和普通 $H^1$ 一致等价，等价常数可依赖 $n$。

取 $\Phi=\operatorname{div}A$。利用 $\nabla^\perp B=\Delta A-\nabla\operatorname{div}A$，两式化为
$$
 \begin{aligned}
 \partial_t P&=\Delta P-2i A\cdot\nabla P-|A|^2P+\tfrac{s}{2}(1-|P|^2)P,\\
 \partial_t A&=\Delta A+\Im(\bar P\nabla P)-|P|^2 A .
 \end{aligned}
 \tag{H5}
$$
记右侧除 Laplace 项外为 $\mathcal N(V)$。对 $w=V-U_X$，
$$
 \partial_t w-\Delta w=f_X(w)
    =-R(U_X)+\mathcal N(U_X+w)-\mathcal N(U_X).
 \tag{H6}
$$
差式保留了背景消去，因而不需要 $\nabla P_X$ 或 $A_X$ 在全平面平方可积。变化项为光滑有界系数乘 $w,\nabla w,w^2,w\nabla w,w^3$ 的各实分量。

**一阶适定性。** 对 $T\le1$，取 $Y_T=C_t H^1\cap L^2_t H^2\cap H^1_tL^2$，用三范数之和。热方程 $\partial_t z-\Delta z=f$ 的解满足
$$
 \|z\|_{Y_T}\le C(\|z(0)\|_{H^1}+\|f\|_{L^2_tL^2}).
$$
这是热核解先以 $-\Delta z$ 测试得到梯度上确界与二阶平方积分，再由方程控制 $\partial_t z$ 和 $z$ 的零阶范数。光滑逼近即得一阶连续性。对两分量 $u,v$，
$$
 \|u\nabla v\|_{L^2_tL^2}
 \le C T^{1/4}\|u\|_{C_tH^1}\|v\|_{C_tH^1}^{1/2}
                                   \|v\|_{L^2_tH^2}^{1/2}
$$
由 $\|\nabla v\|_4^2\le C\|\nabla v\|_2\|v\|_{H^2}$ 得到。零阶二、三次项由 $H^1\subset L^4\cap L^6$ 给 $T^{1/2}$。故在 $Y_T$ 半径 $M$ 球中
$$
 \|f_X(w)-f_X(\widetilde w)\|_{L^2_tL^2}
       \le C_{s,n,M} T^{1/4}\|w-\widetilde w\|_{Y_T}.
$$
取 $M$ 充分大于热估计中初值项，$f_X(0)$ 项有 $T^{1/2}$，从而 Duhamel 映射在该球内压缩。若 $\|w(0)\|_{H^1}\le M_0$，统一存在时间可取 $T_*(s,n,M_0)>0$，不依赖中心所在位置。

在 $C_t H^1$ 中本身也有唯一性。由 $H^1\subset L^4,L^6$ 及 $L^{4/3}\subset H^{-1/2}$，$f_X:H^1\to H^{-1/2}$ 在有界集上 Lipschitz。任一该类分布解满足 Duhamel 公式，确扣除热核表达式后为零初值的齐次热方程，在空间 Fourier 变换中先对紧频段用积分因子即得零。由
$$
 \|e^{t\Delta}\|_{H^p\to H^q}\le C_{q-p}t^{-(q-p)/2}
               \quad(0< t\le1,\ q\ge p),
$$
时间核 $t^{-3/4}$ 可积，短时差估计有 $T^{1/4}$ 因子，分段即唯一。故任一 $C_t H^1$ 解在紧时段上自动有 (H2) 的加强正则性，在各个初点短时应用刚才的存在性即可。

**正时刻光滑。** 从 $f_X(w)\in C_t H^{-1/2}$ 用时间核 $t^{-7/8}$ 得 $w\in C_{\rm loc}((0,T];H^{5/4})$。若已到 $r\ge5/4$，则 $f_X(w)$ 在正时刻连续取值 $H^{r-5/4}$。确乘 $H^r$ 函数在 $H^{r-5/4}$ 上有界，由 Fourier 卷积和 $\|\langle\xi\rangle^{r-5/4}\widehat u\|_1\le C\|u\|_{H^r}$ 得到，背景系数光滑有界。再用相同的时间核由稍早的正时刻起步可到 $r+1/2$。迭代并用方程求时间导数，得到所称光滑性。

##### 三　物理能量恒等式

在 $U_X+H^1$ 上能量连续。确 $D_AP-D_{A_X}P_X$ 的乘积项用 $L^4\cdot L^4$，势能内的模平方差同理，磁场差直接取旋度。各时刻在无穷远去掉各个单核角相位后，标量是模趋一的正函数加外域普通 $H^1$ 差。在半径 $R,2R$ 环带按平均取圆，使边能量加该差的圆上一阶范数平方为 $o(1/R)$。取边能量和该差的切向一阶范数同时趋零的好圆，圆上相位度在此表示中为零。恢复角相位后按好圆公式度为 $n$。

正时刻 $R(V)\in L^2$，$\Phi=\operatorname{div}(A-A_X)\in H^1$。紧支实光滑函数 $\chi$ 的规范不变性给 $\langle R(V),\mathscr D_V\chi\rangle=0$。此时 $P$ 有界，故由稠密性可取 $\chi=\Phi$。对能量微分得
$$
 \frac{d}{dt}E_s(V)=\langle R(V),\partial_t V\rangle=-\|R(V)\|_2^2 .
$$
积分后用一阶连续性令左端点降至零，得到 (H3)。包括初时刻的弱初值没有额外能量损失。

##### 四　静态规范重启及无缝延拓

由 (CL0)–(CL1)、全局选心与规范引理的条件 (a) 及 (N4)，对任意度为 $n$、$0\le\delta=E_s-n\gamma\le\delta_s$ 的场，总有全局代表
$$
 V=U_X+w,\qquad \mathcal P_X+\|w\|_X^2\le C_s\delta .
 \tag{H7}
$$
这里 $\mathcal P_X=\sum_{i< j}K_0(|p_i-p_j|)$，空组及单点组点对和为零。若 $\delta=0$，用固定度等号分类。上述论证只需静态小超额门槛与 $n$ 无关。由普通范数等价性，$\|w\|_{H^1}\le M_0(s,n)$。取 $U_0$ 为初值的这个 $U_X$，用第二节推进时间 $T_*(s,n,M_0)$。由 (H3) 和度不变，在右端点仍可用 (H7) 及同一存在时间重启。由于每次只对同一个有限 $n$ 推进，存在时间可以依赖 $n$。

这里证明这些时段还能合为同一个 (H5) 表示。假设已在固定的 $U_0$ 表示中推进至某端点，下一段从新选的 $U_Y+\widetilde w(0)$ 开始，以局部时间 $u$ 计。存在实 $\chi_0\in H^1_{\rm loc}$ 将新段初值变为前段端点。事实上
$$
 d\chi_0\in H^1,\qquad \Delta\chi_0\in L^2 .
$$
因两段在端点的联络各减去相应背景后均在 $H^1$，而同度的 $A_0-A_Y\in H^1$。最后一点由每个有限组在足够远处 $A_X=n\,d\theta+O_X(|x|^{-2})$ 且一阶导数衰减可知。没有要求两个背景的标量差全局可积。

定义
$$
 \chi(u)=\chi_0+\int_0^u e^{v\Delta}\Delta\chi_0\,dv .
 \tag{H8}
$$
则 $\chi(u)-\chi_0\in C_u H^2$，$d\chi(u)=e^{u\Delta}d\chi_0\in C_uH^1$，$\partial_u\chi=\Delta\chi$。第一式由 Fourier 乘子 $(1-e^{-u|\xi|^2})/|\xi|^2$ 得到，后两式由微分直接核实。于是把整段用 $\chi(u)$ 变换后，仍有 $\widetilde\Phi+\partial_u\chi=\operatorname{div}(\widetilde A+d\chi)$，正时间满足 (H5)。

新段在原背景上的差属于 $C_u H^1$。联络由 (H8) 即知。标量只看相对段初值的变化，写成
$$
 e^{i\chi(u)}(\widetilde P(u)-\widetilde P(0))
 +e^{i\chi_0}(e^{i(\chi(u)-\chi_0)}-1)\widetilde P(0).
$$
$e^{i\chi(u)}$ 对 $H^1$ 是连续变化的有界乘子，因 $d\chi(u)\in C_uL^4$ 且相位增量在 $H^2$ 连续。第二项的括号在 $H^2$ 连续，$\widetilde P(0)$ 为有界光滑背景加 $H^1$。故上式在 $H^1$ 中连续且初值为零。拼接无跳跃，(H5) 在跨端点区间按分布成立。由第二节 $C_t H^1$ 唯一性和自举，端点本身也有正时刻全部正则性。重复有限次可达任意 $T$，证明 (H2) 和全时间 (H3)。若一开始已指定某个同度乘积加 $H^1$ 的代表，同样可用 (H8) 从零时刻转换到该代表。

##### 五　比较一般时间规范及唯一性

本节允许非零 $\Phi$，并且只在正时间的紧区间要求时间可积。先讨论两个解在一个时段 $[0,T]$ 中的表示。只需它们分别属于固定光滑有界背景加 $C_t H^1$，不要求两背景相同或在无穷远相位一致。每个解的标量、联络有一致局部 $H^1$ 界，$B$ 和 $D_AP$ 在全局 $L^2$ 连续，$j$ 在全局 $H^{-1/2}$ 连续。末项将标量拆成有界背景和 $H^1$ 差，分别用 $L^2$ 和 $L^{4/3}$ 即得。

**从电流恢复一个散度规范。** 对任一此类解 $W=(S,T_A)$，指定另一个初始联络 $A_{\rm in}$，它与 $T_A(0)$ 模规范相同，且也是光滑有界背景加 $H^1$。定义
$$
 \widehat A(t)=e^{t\Delta}A_{\rm in}+
                 \int_0^t e^{(t-u)\Delta}j(W(u))\,du .
 \tag{H9}
$$
热半群作用在有界光滑背景上用高斯卷积。积分项在 $C_t H^1$ 中由 $t^{-3/4}$ 可积得出，故 $\widehat A$ 局部 $H^1$ 连续、全程有一致局部一阶界。由 (H1) 联络式，
$$
 \partial_t\operatorname{curl}T_A
     =\Delta\operatorname{curl}T_A+\operatorname{curl}j(W).
$$
$\operatorname{curl}\widehat A$ 有同一方程与初值，两者属于 $C_tL^2$，故由齐次热方程的唯一性相等。

于是可在任一 $t_*\in(0,T)$ 取局部二阶的全平面实原函数
$d\chi_*=\widehat A(t_*)-T_A(t_*)$。闭的一阶形式在盘上可经卷积取原函数、减去均值后由 Poincaré 不等式取极限，再逐盘加常数接合。对 $t>0$ 置
$$
 \chi(t)=\chi_*+\int_{t_*}^t
                     \left(\operatorname{div}\widehat A(u)-\Phi(u)\right)\,du .
 \tag{H10}
$$
积分在每个紧盘、正紧时间段上是 $L^2$ 值积分。由 (H9) 与 (H1) 的联络式相减，
$$
 d\chi(t)=\widehat A(t)-T_A(t),\qquad
 \Phi+\partial_t\chi=\operatorname{div}\widehat A .
$$
因此 $\chi\in C_t H^2_{\rm loc}$ 于正时间，$\partial_t\chi$ 在紧盘上局部时间可积取值 $L^2$。从而 $\widehat W=(e^{i\chi}S,\widehat A)$ 按分布满足 (H5)。为说明弱乘法，在任一紧盘与正紧时间段，(H1) 给 $S_t\in L^1_tH^{-1}$，因为 $H^1$ 中的乘积和一阶交叉项属于 $H^{-1}$，$\Phi S\in L^1_tL^{4/3}$。将 $\chi$ 在稍大的时空片上平滑，在 $C_tH^2$ 及 $W^{1,1}_tL^2$ 收敛。乘子 $e^{i\chi}$ 作用在一阶测试上连续，$i e^{i\chi}\chi_t S$ 在 $L^1_t L^{4/3}$ 收敛。故时间乘法法则可取极限，空间协变恒等式由同一逼近成立。

**初始常相位。** 比较两个初始模规范相同的解，(H9) 均取同一个 $A_{\rm in}$，例如第一个解的初始联络。令 $\beta$ 为把某解初始场换到共同代表的实规范。则
$d\chi(t)\to d\beta$ 于每个固定盘的 $H^1$，因为 $\widehat A(t)\to A_{\rm in}$。沿共同的 $t_j\downarrow0$ 子列，$\chi(t_j)-\beta$ 在单位盘上的均值模 $2\pi$ 各自有极限。由 Poincaré 不等式，在每个固定盘上减掉同一个整数倍的 $2\pi$ 后，差在 $H^2$ 中趋于相应常数。对两解分别补一个固定常相位，可使两个 $\widehat W(t_j)$ 均局部 $H^1$ 趋于共同初值。它们在 $0< t\le T$ 有一致局部 $H^1$ 界，因 $d\chi$ 有该界，标量乘法中的 $d\chi\,S$ 用局部 $L^4\cdot L^4$。

**加权唯一性。** 以下论证免去对 $\chi$ 本身在无穷远和零时刻的额外条件。置 $\rho(x)=e^{-\sqrt{1+|x|^2}}$，$Z$ 为刚才两个 (H5) 解之差，$Y=\rho Z$。则 $Y\in C((0,T];H^1)$ 且一致有界，$Y(t_j)\to0$ 于全局 $H^1$，因为单位盘上的一致界与指数可求和尾。两解一致局部一阶界若为 $M$，有
$$
 \|\rho(\mathcal N(\widehat W_1)-\mathcal N(\widehat W_2))\|_{H^{-1/2}}
       \le C_M\|Y\|_{H^1}.
 \tag{H11}
$$
确每个单位盘将 $\rho$ 放在差因子上，有导数时用 $\rho\nabla Z=\nabla Y-Y\nabla\log\rho$。每个乘积在该盘 $L^{4/3}$ 范数至多为 $C_M$ 乘双倍盘的 $\|Y\|_{H^1}$，由 $H^1\subset L^4,L^6$ 即得。与 $H^{1/2}$ 测试配对时局部用 $L^4$，再按有界重叠平方求和。局部 $H^{1/2}$ 范数平方和由全局范数控制，直接把差商双积分分到各盘可见。

由 $\rho$ 的一二阶导数受 $C\rho$ 控制，$(\partial_t-\Delta)Y$ 还有的交换子在 $L^2$ 中受 $C\|Y\|_{H^1}$ 控制。用热核公式从 $t_j$ 起步，再令 $j\to\infty$，得到 $0< t\le\min(1,T)$ 时
$$
 \|Y(t)\|_{H^1}\le C_M\int_0^t(t-u)^{-3/4}\|Y(u)\|_{H^1}\,du .
$$
短时取上确界得 $Y=0$，再分段推进。因而两解在每个正时刻模规范一致，正时间上的转换规范也满足时间变换公式。实际上，若第一个解就是初值已选定的 (H5) 解，则可直接和它比较，(H9) 对它恢复原联络，(H10) 可取零。于是第二个解变换到 (H5) 后有全时间的共同初值。转换的圆值相位在零时刻也可取局部 $H^2$ 连续代表。确任一序列按前述均值方法均有子列极限，只差常相位，标量在已对齐的极限初值中并非恒零，故该常相位唯一。

以上证明可从任一时刻作为起点。对分段表示，在共同定义的各邻域应用相同论证，紧时间段用有限个重叠子区间连接，即得全程唯一性。对于 (M1) 后的强解，若只假定逐时 $\Phi\in H^1$，在光滑同度乘积背景下已有 $R(V)\in C_tL^2$，于是 $\mathscr D_V\Phi\in C_tL^2$。更一般的光滑有界有限能背景也足够。此时 $R(V)-R(U)\in C_tL^2$ 由 $C_t H^2$ 直接展开成立，且 $R(U)$ 在任一点由 (H1) 反读即在 $L^2$。由
$$
 \|\zeta\|_2^2\le\|P\zeta\|_2^2+
 \|1-|P|^2\|_2\|\zeta\|_4^2
 \le\|P\zeta\|_2^2+C\|1-|P|^2\|_2\|\zeta\|_2\|\nabla\zeta\|_2
$$
有 $\|\zeta\|_{H^1}\le C_E\|\mathscr D_V\zeta\|_2$，常数只依赖能量上界和 $s$。应用到 $\Phi(t)-\Phi(t_0)$，以 $\|(P(t)-P(t_0))\Phi(t_0)\|_2\to0$ 处理变系数，得 $\Phi\in C_tH^1$ 于正时刻，故已含在比较类中。

##### 六　有限时间连续依赖与光滑初值

在固定 $U_X+H^1$ 标架中，(H5) 解映射在每个存在到 $T$ 的初值附近局部 Lipschitz，取值于 $Y_T$。在第二节局部压缩不等式中保留初值差即可得到短时界。对给定解取 $M_0=1+\sup_{[0,T]}\|V-U_X\|_{H^1}$，用有限个统一短时段归纳，将初值邻域缩小使得每个端点差小于一。证明不要求轨道在此固定标架内无限时间有界。

若初值差在 $H^2$，则 (H5) 解从零时刻即属 $C_tH^2\cap C_t^1 L^2$（对 $V-U_X$），$\Phi\in C_tH^1$。事实上 $f_X:H^2\to H^1$ 在有界球上 Lipschitz，乘 $H^2$ 函数保持一阶空间。此时用 $t^{-1/2}$ 的热核界在 $C_tH^2$ 压缩，时间导数再由方程读出，和一阶解由唯一性相同。由同一有限分段论证，在有限时间上初值到上述强解空间仍为局部 Lipschitz。

特别地，每个初值为径向光滑乘积 $U_Y$，若 $\delta_{\rm in}\le\delta_s$，可取该代表直接从零起步。对 $Y=X+h$ 处于固定中心组 $X$ 的小邻域，可先用全局选心引理或 (M6) 的平行移相，记所得初值为 $U(h)$。则 $U(h)-U_X$ 在 $H^2$ 中光滑依赖 $h$。为看这一点，在包含全部中心的固定大盘内按光滑单核与光滑截断直接微分。在盘外移相后标量共同带 $X$ 的极角和。确按 (M6) 的平行移相，把每个被积的单核势换为相应极角微分，沿位移积分恰将移动后的极角换回原极角，换入所差为指数尾。联络同样只在共同的极角微分外多出指数尾。故对差的任意固定阶中心和空间混合导数可用同一可积指数尾控制。不同初始移相所给的解按第五节表示同一规范类，也可将初始移相按 (H8) 演化。因此任意满足小超额限制的紧点组族在每个有限时段上具有上述连续依赖，按初始中心的有限邻域分别使用固定标架。由 (M11)–(M12) 的局部唯一性及隐函数表示，正交中心沿带标号的初始中心连续变化。延续标号时在每条基准轨道的紧时间段取有限个近配对邻域即可。

##### 七　耗散与少核极限

对正时刻 $S_0=\|R(V)\|_2$，可在 (H7) 的规范中使用 (F6)–(F7)。此时变换前后联络都在局部一阶空间，相位有局部二阶正则性，故变分梯度的 $L^2$ 范数保持。$n\ge2$ 时 (F7) 给 $S_0\ge c\delta/n^{3/2}$。$n\le1$ 时由 (F6) 给 $S_0\ge c\sqrt\delta$。代入 $\delta'=-S_0^2$ 立即得 (H4)，包括令 $t\to\infty$ 后的总耗散。$n\ge2$ 时 $\mathcal P_X\to0$，故最小距离趋于无穷。任一 $t_0>0$ 均有 (H7) 和正时间强正则性，满足运动律的初始条件。

$n=0$ 时由 (H7) 已得模规范指数收敛。$n=1$ 时令 $p(t)$ 为 (H7) 的中心，即
$$
        \int k(x-p(t))|P(t,x)|^2\,dx=0,\qquad k(z)=\psi(z)z .
$$
在单核处矩对中心的显式导数为严格正标量阵，由分部积分等于 $\int k(z)\otimes\nabla |P_1(z)|^2\,dz$，其中 $P_1$ 为原点正单核。由 (H7)，小超额时此阵保持一致可逆，因导数只测试模平方对固定光滑函数的积分。任意两小误差表示的中心必近，确若相隔至少一个固定小长度，在一中心的更小盘内两单核的模由径向严格单调性有固定间隔，与 $L^2$ 接近矛盾。故由隐函数定理及局部唯一性，中心在正时间为 $C^1$。对矩求导，时间规范对模平方没有贡献，于是
$$
 |\dot p(t)|\le C \|P(t)\|_{L^2(B_1(p(t)))}\|R(V(t))\|_2\le C_s S_0(t).
$$
用 $S_0\ge c\sqrt\delta$ 及 $-\delta'=S_0^2$，得
$\int_t^\infty S_0(u)\,du\le C_s\sqrt{\delta(t)}$，到达零超额后由 (H3) 取零。故存在 $p_\infty$ 使 $|p(t)-p_\infty|\le C_s\sqrt{\delta(t)}$。将近中心单核按第六节的平行移相放到 $p_\infty$ 标架，结合 (H7)，得到对固定终点单核的一阶距离至多 $C_s\sqrt{\delta(t)}$，其中距离取模规范意义。证毕。

##### 八　去掉存在性和唯一性中的小超额限制

实际上，(H2)–(H3) 及第五、六节的适定性适用于**任意有限能初场**。此推广只需在远处拼规范，并用 (H5) 自身的正时刻估计。小超额在本稿中只用于 (H4)、(H7) 与稀薄动力学的入口。

**任意同度背景。** 给定固定的光滑同度径向单核乘积 $U_X$。可将任意有限能初场 $V$ 用全平面实规范换到 $U_X+H^1$。先在大盘外构造圆值规范 $g$。对边长 $1/8$ 方网格的中心 $z$ 取单位盘 $B_z$，置 $e_z=E_s(V;B_z)+E_s(U_X;B_z)$。在充分远的外部 $\sup e_z$ 任意小，且 $\sum e_z<\infty$。用全局选心与规范引理第二节的单位盘 Coulomb 估计，将每片上的两场分别变到 $H^1$ 距真空至多 $C\sqrt{e_z}$ 的表示，比较后将背景换回。于是有局部规范 $g_z$ 使
$$
  \|g_z V-U_X\|_{H^1(B_z)}\le C_X\sqrt{e_z}.
$$
这里可用普通一阶范数，因背景势有界，换回时所乘相位的梯度有一致的 $L^4$ 界。在此外区可令 $|P_X|\ge1/2$。因此上述引理 (8)–(9) 的证明逐片成立。具体对 $|k-z|\le1/2$，比值 $g_k\bar g_z$ 的一阶导数由两变换后联络差控制，再微分用 $L^4\cdot L^4$，常相位由两变换后标量之差控制，得在 $B_{1/4}(z)$ 上
$$
 \|g_k\bar g_z-1\|_{H^2}\le C_X(\sqrt{e_z}+\sqrt{e_k}).
$$
故用单位分解将 $g_z$ 求和再除以模得到圆值 $g\in H^1_{\rm loc}$，局部除以 $g_z$ 后的 $H^2$ 偏差由相邻上式之和控制。稍扩大内盘以避开网格边缘，在余下外域平方求和即得 $gV-U_X\in H^1$。

还需证明该外域规范有实提升。记 $j_g=-i\bar g\,dg$，它在外域分布闭，因为 $\operatorname{curl}j_g=2\Im(\overline{\partial_1g}\partial_2g)=0$，由局部 $H^1$ 光滑逼近及两导数同切于圆可知。故 $\oint_{\partial B_r}j_g$ 对几乎处处的大半径为同一常数 $p$，用径向测试即可。设 $J_W^c=\Im(\bar\psi D_{A_W}\psi)$、$\psi=P_W/\max(1,|P_W|)$，则 $J_W^c\in L^2$，原度的密度 $\Omega_W=\operatorname{curl}(A_W+J_W^c)\in L^1$，积分为 $2\pi\deg W$。此为截模后乘法法则。在外域，
$$
 A+J_V^c-A_X-J_{U_X}^c=Q-j_g,\qquad Q\in L^2 .
$$
左边的全平面旋度用等于一于 $B_R$、零于 $B_{2R}$ 外、梯度为 $O(1/R)$ 的径向截断测试。因同度，结果趋于零。分部后 $Q$ 的环带 $L^2$ 误差趋于零，$j_g$ 项则为 $p$ 乘截断径向导数的积分，即 $-p$。故 $p=0$。在极坐标展开的单连通条带上逐片取原函数，沿角度一周的增量为 $p=0$，即有外域实提升 $\beta_{\rm out}\in H^1_{\rm loc}$，常相位并入其中。

在覆盖上述内盘并多出一个环的圆盘上，直接解零边值的 $\Delta u=B$，取 $\nabla^\perp u$ 为新势，它与原势的差是 $d\beta_{\rm in}$。新势在 $H^1$，标量的新梯度由协变导数加上新势乘标量得到，也在 $L^2$，此步无需小能量。在重叠环内 $\beta_{\rm out}-\beta_{\rm in}$ 的梯度属于 $H^1$，因此差在紧子环属于 $H^2$。用光滑径向截断从内提升插值到外提升，过渡相位保持 $H^1$ 场类。由此得到全平面实 $H^1_{\rm loc}$ 规范，所得代表与 $U_X$ 相差全局 $H^1$。

**排除有限时爆破。** 从这一固定表示按第二节取 (H5) 的极大一阶解。假设右端 $T_{\max}<\infty$。取 $0< t_0< T_{\max}$，令 $M=\max(1,\|P(t_0)\|_\infty)$。正时间有
$$
  (\partial_t-\Delta)|P|^2=-2|D_AP|^2+s(1-|P|^2)|P|^2 .
$$
故 $\|P(t)\|_\infty\le M$ 对 $t_0\le t< T_{\max}$ 成立。确在任一紧子时段上，以 $(|P|^2-M^2)_+$ 测试，正部在 $L^2$ 由势能保证，空间梯度在 $L^2$ 由该时段的有界性和协变导数保证，时间导数由正时间强解正则性控制。因此正部的平方积分不增。

由 (H3)，$\sup_{t\ge t_0}\|j(t)\|_2\le M\sqrt{2E_s(V_{\rm in})}$，这里上确界只取极大时段。设 $a=A-A_X$，则
$$
 (\partial_t-\Delta)a=j+\Delta A_X .
$$
因 $\Delta A_X\in L^2$，第二节的热方程估计在有限个长度至多一的时段上给 $\sup_{[t_0,T_{\max})}\|a\|_{H^1}<\infty$。特别 $\Phi=\operatorname{div}a$ 在 $L^2$ 一致有界。又
$$
 \|\partial_t P\|_2\le \|R(V)\|_2+M\|\Phi\|_2 .
$$
由 (H3) 右边在有限时段可积，从而 $\xi=P-P_X$ 的 $L^2$ 范数有界。最后
$$
 \nabla\xi=D_A P-D_{A_X}P_X+i A_X\xi+i aP
$$
在 $L^2$ 一致有界。于是 $V-U_X$ 的一阶范数在整个极大时段有界，从充分接近右端的时刻应用第二节的统一存在时间即跨过右端，矛盾。全时间解、物理耗散恒等式和模规范唯一性由此对所有初始能量成立，且可以任取固定同度乘积为背景。

#### 平面磁 Ginzburg–Landau 耗散流的正交中心与渐近排斥律

##### 一　命题与时间正则性

沿用正文第一、二、八节的能量、正单核 $(P_1,A_1)$ 及谱隙，$s>1$ 固定。(M5) 的全时间结论还使用 (R1) 的驻点能隙及其上游。局部调制只用 [V3, DA2] 的单核尾界及两体积分、前述全局规范引理和乘积场的静态估计。这里的背景一律取**未修正**的乘积场。令 $X=(p_i)_{i=1}^n$，$n\ge2$，
$$
 U_X=(P_X,A_X)=\Big(\prod_i P_i,\sum_i A_i\Big),\qquad
 r_i=|x-p_i|,\quad r_{ij}=|p_i-p_j|,\quad d=\min_{i< j}r_{ij}.
$$
下标 $i$ 指以 $p_i$ 为心的径向光滑单核。记
$$
 \mathcal P(X)=\sum_{i< j}K_0(r_{ij}),\quad
 J(X)=\sum_{i< j}e^{-1.8r_{ij}},\quad
 \mathcal F_i(X)=-\nabla_{p_i}\mathcal P
 =\sum_{j\ne i}K_1(r_{ij})\frac{p_i-p_j}{r_{ij}} .
$$
置 $\tau=\min(1/20,(\sqrt s-1)/16)$。$A_s=2\pi c_s^2$，$c_s$ 为 DA2 的磁场尾系数。以实 $L^2$ 内积记物理梯度为 $R(W)=E_s'(W)$。对 $W=(S,T)$ 记
$$
 \mathscr D_W\chi=(iS\chi,d\chi),\qquad
 G_W(\xi,a)=\mathscr D_W^*(\xi,a)=\Im(\bar S\xi)-\operatorname{div}a.
$$
本文讨论
$$
                      \partial_t V=-R(V)+\mathscr D_V\Phi .
 \tag{M1}
$$
度为 $n$。假设在每个时刻附近有共同无穷远标架，即在某时间规范中减去一个固定光滑参照场后，$V$ 属于 $C_tH^2\cap C_t^1 L^2$，且 $\Phi(t)\in H^1$，(M1) 在 $L^2$ 中成立。参照场可取固定同度乘积场。亦可取势及各阶导数有界、标量及各阶导数有界、能量有限的光滑场。只需每个有界时段有此局部表示，各时段之间可换规范。以下结论在该解存在的时段上成立，不在此假定或证明一般初值的长时间存在性。

对 $w=(\xi,a)$ 记
$$
 \|w\|_X^2=\int(|\xi|^2+|D_{A_X}\xi|^2+|a|^2+|\nabla a|^2),
 \qquad |w|_{u,X}=\sup_y\|w\|_{X;B_1(y)} .
$$
对 $e\in\mathbb R^2$，定义带平行移相的移心导数
$$
 Z_{i,e}=\left(-(e\cdot D_{A_i}P_i)\prod_{j\ne i}P_j,\ -\iota_e dA_i\right),
 \qquad Z v=\sum_i Z_{i,v_i}.
 \tag{M2}
$$
这里 $\iota_e dA_i=dA_i(e,\cdot)$。用 $Z^*$ 表示实 $L^2$ 伴随。规范同时改变时，$Z$ 的标量乘相同相位，联络分量保持不变。

**定理。** 当某一时刻 $t_0$ 已有充分稀薄的乘积场表示，差 $w$ 在全局 $\|\cdot\|_X$ 中有限、在 $|\cdot|_{u,X}$ 中充分小，且 $E_s(V(t_0))-n\gamma$ 充分小时，可以在之后的存在时段上连续标号，唯一选出邻近中心及相应代表
$$
       W=U_X+w,\qquad G_{U_X}w=0,\qquad Z^*w=0 .
 \tag{M3}
$$
中心为 $C^1$。无指定标号时唯一性理解为模置换，规范以圆值计。若有闭合的小能差静态表示定理，则用它在 $t_0$ 即可。结论也可直接在满足稀薄、小局部误差的开时段上使用。记 $\nu=|w|_{u,X}$。存在仅依赖 $s$ 的 $C,\kappa>0$，使
$$
 \begin{aligned}
 \|\dot X-(A_s/\gamma)\mathcal F(X)\|_{\ell^\infty}
   &\le C\big(e^{-(1+4\tau)d}+\nu^2\big),\\
 \|\dot X\|_{\ell^2}&\le C\|R(W)\|_2,\\
 \|w(t)\|_{X(t)}^2&\le C e^{-\kappa(t-t_0)}
          \|w(t_0)\|_{X(t_0)}^2+C J(X(t)).
 \end{aligned}
 \tag{M4}
$$
这三项的常数以及稀薄、局部小量、能差的阈值均与 $n$ 无关。首式不含任何时间导数的误差，也不依赖二阶范数的大小。特别在 $\nu=O(e^{-0.8d})$ 时，余项为 $O(e^{-(1+4\tau)d})$。

若解延续到正无穷，固定 $n$，则最终
$$
 \begin{aligned}
 \|w\|_X&=O_{s,n}(e^{-0.9d}),\\
 \dot p_i&=\frac{A_s}{\gamma}\sum_{j\ne i}K_1(r_{ij})\frac{p_i-p_j}{r_{ij}}
                          +O_{s,n}(e^{-(1+4\tau)d}),\\
 \mathcal P(X(t))&\asymp_{s,n}t^{-1},\qquad
 d(t)=\log t-\tfrac12\log\log t+O_{s,n}(1).
 \end{aligned}
 \tag{M5}
$$
因而速度余项在物理时间绝对可积，在 $u=\log t$ 的方程中乘 $e^u$ 后仍为 $O_{s,n}(e^{-3\tau u})$。质心收敛。两点情形还有常数项与极限方向，见末节。

##### 二　乘积背景上的移心导数

**平行标架。** 固定某一 $X$，比较 $X+h$ 时采用全局规范引理的移相
$$
 \Theta_h(x)=\sum_i\int_0^1 A_{p_i+t h_i}(x)\cdot h_i\,dt,\qquad
 U(h)=e^{i\Theta_h}U_{X+h},\quad Z(h)=e^{i\Theta_h}_*Z(X+h).
$$
星号表示差向量的变换，联络分量不加 $d\Theta_h$。直接微分给
$$
 \partial_hU(h)[v]=Z(h)v+\mathscr D_{U(h)} b_h[v],\qquad
 b_h[v]=\sum_i\int_0^1 t\,dA_{p_i+t h_i}(h_i,v_i)\,dt .
 \tag{M6}
$$
这是将 $\partial_h\Theta_h[v]$ 减去 $\sum_i A_{p_i+h_i}\cdot v_i$ 后分部积分所得。特别 $b_0=0$，故 $Z$ 是在该瞬时标架中**精确**的移心导数。在任一时刻只需以该时刻的组为原点建立标架，不要求在所有位置上同时消去 $b_h$。

下文 $\nabla_0$ 表示标量协变、一形式普通的一阶导数。设 $q_i(x)=e^{-0.98r_i}$，$\epsilon=e^{-0.90d}$。由单核尾和乘积法则，对 $|e|\le1$，
$$
 \begin{aligned}
 |Z_{i,e}|+|\nabla_0 Z_{i,e}|&\le Cq_i,\\
 |\partial_h Z_{i,e}(h)[v]|&\le Cq_i\left(|v_i|+\sum_j q_j|v_j|\right)
                         \quad(\|h\|_\infty\le1),\\
 |b_h[v]|+|\nabla b_h[v]|&\le C\|h\|_\infty\sum_j q_j|v_j|.
 \end{aligned}
 \tag{M7}
$$
确实第二式中对每个标量因子求导，移相导数中 $\sum A_{p_j+h_j}\cdot v_j$ 将普通导数换成协变导数，余下 $b_h[v]$ 满足第三式。被移心的导数因子只用单核二阶协变导数。这样避免了大范围角相位的导数求和。

记 $G=G_{U_X}$、$L=E_s''(U_X)$，此处 $L$ 不加规范项。以下较强的点态界用于速度的误差
$$
 \begin{gathered}
 |R(U_X)|\le C\sum_{i< j}q_i q_j,\qquad
 \|R(U_X)\|_2^2\le C J(X),\\
 |G Z_{i,e}|+|L Z_{i,e}|\le C q_i\sum_{j\ne i}q_j .
 \end{gathered}
 \tag{M8}
$$
第一行由横向估计的 (N7) 得。为核对第二行，令 $F_i=|P_i|^2$，$t_i=1-F_i$，$j_i=\Im(\bar P_i D_{A_i}P_i)$。单核方程给 $\operatorname{div}(\iota_e dA_i)=e\cdot j_i$，故
$G Z_{i,e}=(e\cdot j_i)(1-\prod_{k\ne i}F_k)$。
另一方面，
$$
 \begin{aligned}
 R_P(U_X)&=\tfrac s2(\textstyle\sum t_i-1+\prod F_i)P_X
     -2\sum_{j< k}(D_{A_j}P_j\cdot D_{A_k}P_k)\prod_{\ell\ne j,k}P_\ell ,\\
 R_A(U_X)&=\sum_j j_j(1-\prod_{k\ne j}F_k).
 \end{aligned}
$$
对 $R(U(h))$ 在零点沿第 $i$ 个坐标微分，左边为 $L Z_{i,e}$。右边标量乘 $e^{i\Theta_h}$ 后用 (M6)，得到对应第 $i$ 个因子的协变导数，导数大小至多 $Cq_i$。括号 $\sum t_i-1+\prod F_i$ 的导数恰为 $(\partial t_i)(1-\prod_{k\ne i}F_k)$，括号本身至多 $\sum_{j< k}t_jt_k$。磁流导数亦有 $Cq_i$ 界。逐项均留有至少一个异核因子，得 (M8)。

**求和约定。** 取有界重叠的单位盘覆盖，中心 $z\in\frac18\mathbb Z^2$。矩阵 $\sup_{B_1(z)}q_i$ 的行列和一致有界。将 $q_i$ 换成 $q_i\sum_{j\ne i}q_j$ 时，行列和均为 $O(\epsilon)$，因为可用 $r_i+r_j\ge d$ 留出指数 $0.90$，剩下两个指数 $0.08$ 先求和或积分。下文从这类矩阵读出 $\ell^\infty$ 和 $\ell^2$ 界，后者由逐行 Cauchy 不等式及列和得到。故 (M7)–(M8) 也适用于局部范数乘子。这些估计在 $U(h)$ 标架仍成立，$|h_i|\le1$ 只改变常数。

**质量矩阵。** 由 (M2) 的指数尾，异核内积绝对值逐行求和至多 $C\epsilon$。同核的标量内积与单核之差多出 $1-\prod_{j\ne i}F_j$，故也是 $O(\epsilon)$。单核旋转对称给实标量阵，其系数为
$$
 M=\int\left(|D_1 P_1|^2+|\iota_{e_1}dA_1|^2\right)
 =\tfrac12\int|D_{A_1}P_1|^2+\int B_1^2=\gamma .
$$
最后等号可对 $(P_1(\lambda x),\lambda A_1(\lambda x))$ 的能量在一处微分，因正单核极小，此处为驻值。动能不变，磁能和势能分别乘 $\lambda^2,\lambda^{-2}$，故二者相等。于是
$$
 \|Z^*Z-\gamma I\|_{\ell^p\to\ell^p}\le C\epsilon,\quad p=2,\infty .
 \tag{M9}
$$

**乘积场力。** 将 (M6) 在零点代入能量微分得
$$
 Z^*R(U_X)=\nabla_X E_s(U_X)
   =-A_s\mathcal F(X)+O_{\ell^\infty}(e^{-(1+4\tau)d}).
 \tag{M10}
$$
此处要控制每个中心的导数。由 (DA2) 或 (N8) 的逐项展开，扣除自能与 $\nabla B_j\cdot\nabla B_k+B_jB_k$ 之后，对第 $i$ 个中心求导的密度受
$$
 C\sum_{j\ne i}e^{-(1+8\tau)(r_i+r_j)}
 +C\sum_{j< k,\ j,k\ne i}e^{-0.98(r_i+r_j+r_k)}
$$
控制。具体地，自项动能含异核模平方差，势能导数含 $(\partial t_i)$ 与至少一个异核 $t_j$，径向交叉含两个快尾 $\nabla F$。角向交叉余项是 $j_j\cdot j_k(\prod_{\ell\ne j,k}F_\ell-1)$，微分后包含被求导核及另两个核的尾。若只微分额外模因子，也可按以上三尾界求和。所有固定阶空间导数有相同尾界。第一项留出 $1+4\tau$ 乘 $d$，第二项用 $r_i+r_j+r_k\ge3d/2$ 留出 $0.8$ 倍三半径和，余下指数足以对异核求和并作空间积分。磁交叉积分导数由 (DA3) 为 $\nabla_{p_i}(A_s K_0(r_{ij}))+O(e^{-1.8r_{ij}})$。单核自能的平移导数积分为零。总和即 (M10)。另由按宽 $d$ 的环带计数，
$\|\mathcal F\|_\infty\le C e^{-d}/\sqrt d$。

##### 三　正交坐标的存在、唯一及时间微分

先说明为何可以改变全局规范引理中的局部中心矩。给定 $V_0=U_X+w_0$，$\|w_0\|_X<\infty$，$\nu_0=|w_0|_{u,X}$ 充分小。给定 $\|h\|_\infty\le r$，按全局规范引理 (13)–(17)，唯一选出小规范 $\beta_h$ 使
$$
 W_h=e^{i\beta_h} V_0,\quad w_h=W_h-U(h),\quad G_{U(h)}w_h=0 .
$$
记 $[p]$ 对 $p=2$ 为全局范数，对 $p=\infty$ 为一致局部范数，背景为 $U(h)$。该引理给
$$
 \|w_h\|_{[p]}\le C(\|w_0\|_{X,[p]}+\|h\|_{\ell^p}),\qquad
 \|\partial_h\beta_h[v]\|_{H^2,[p]}\le C\|v\|_{\ell^p}.
 \tag{M11}
$$
微分存在，因为 (15) 的规范方程从 $H^2$ 到 $L^2$ 为 $C^1$，其微分
$$
 S_h=-\Delta+\Re(\overline{P_{U(h)}}P_{W_h})
$$
是 $-\Delta+|P_{U(h)}|^2$ 的小扰动。扰动的 $H^2\to L^2$ 范数由 $\sup_z\|w_h\|_{L^2(B_1(z))}$ 控制，取局部 $H^2\hookrightarrow L^\infty$ 再按有界重叠求和即得。故可微，导数界亦由该引理的差商界给出。

令 $H(h)=Z(h)^*w_h$。下式中 $Z_h=Z(h)$：
$$
 \partial_h H(h)[v]=(\partial_h Z_h[v])^*w_h-Z_h^*Z_h v
   +(G_{W_h}Z_h)^*\partial_h\beta_h[v]-(G_{U(h)}Z_h)^* b_h[v].
$$
这是 (M6) 和对规范分部积分的直接结果。由 (M7)–(M9) 及 (M11)，
$$
 \|\partial_hH(h)+\gamma I\|_{\ell^p\to\ell^p}
      \le C(\nu_0+r+\epsilon),\qquad
 \|H(0)\|_{\ell^p}\le C\|w_0\|_{X,[p]} .
$$
例如 $G_{W_h}Z_{h,i,e}$ 比 $G_{U(h)}Z_{h,i,e}$ 多 $\Im(\overline{(w_h)_P}(Z_{h,i,e})_P)$，每盘 $L^2$ 范数至多 $C(\nu_0+r)\sup_{B_1(z)} q_i$。其余各项均用第二节行列和界。故 $h\mapsto h+H(h)/\gamma$ 在 $\ell^\infty$ 小闭球压缩到自身。取其唯一不动点，(M3) 成立，并有
$$
 \|h\|_{\ell^p}+\|w_h\|_{[p]}\le C\|w_0\|_{X,[p]} .
 \tag{M12}
$$
末了对两场同时换回 $U_{X+h}$ 标架。特别若给定的是局部矩中心，(M12) 只控制其与正交中心的**位置差**；(M4) 的速度指正交中心，无需对上述位置差直接微分。

任意两组充分稀薄、误差充分小的表示必先有唯一近配对。确设一中心到另一组距离至少某固定小 $a>0$。在该中心的 $a/4$ 盘内，第一组模至多 $F(a/4)$，第二组模至少 $F(3a/4)(1-o_d(1))$，其中 $F$ 是单核模。第二个下界由至多一个异组中心靠近该盘，余者指数尾求和得到。与两表示的局部模差小矛盾。将 $a$ 选在上述压缩球内，再用固定中心规范的唯一性即可。此论证只比较模，不假设 $V_0$ 在点上有值。

**时间坐标。** 在任一时刻取此刻的 $X$ 为原点，将此刻已选出的静态规范固定作用于附近时刻，所得路径记为 $V_0(t)$，于是此刻 $V_0(t)=W$。固定规范在局部标架间可用于时间增量，其相位微分是两个联络之差，属于 $H^1_{\rm ul}$，故在 $H^1$ 上为乘子，且在 $L^2$ 上等距。因而 $V_0(t)-U_X$ 属于 $C_t H^1\cap C_t^1 L^2$。此处 $n$ 有限，固定时 $\|A_X\|_\infty<\infty$，故普通与协变空间作为集合相同。这一步不取依赖于该比较常数的定量界。

为容许时间仅在 $L^2$ 可微，用未知数 $(\beta,h)\in H^1\oplus\mathbb R^{2n}$，数据 $V_0-U_X\in L^2$，将 $G_{U(h)}w_h,Z(h)^*w_h$ 看作 $H^{-1}\oplus\mathbb R^{2n}$ 值的函数。此函数为 $C^1$。确对 $\exp(i\beta)$ 的导数按 $i\exp(i\beta)\delta\beta$ 取，二阶余项至多 $C|\delta\beta|^2$。乘有界背景或 $L^2$ 增量再与 $H^1$ 测试配对时，由 $H^1\hookrightarrow L^p$ 对每个有限 $p\ge2$ 即得 Fréchet 估计。联络项含 $d\beta$，从 $H^1$ 到 $L^2$ 线性连续。规范块 $S_h:H^1\to H^{-1}$ 由同一正隙及 $L^4\cdot L^4$ 小扰动可逆。消去规范块后的有限维导数是刚证可逆的 $\partial_h H$，因为 $H^2$ 规范导数也解同一 $H^1$ 弱方程。由隐函数定理，$h(t),\beta(t)$ 在上述空间可微。

所得规范实为 $C_t H^2$。由第一约束可读出 $\Delta\beta\in C_t L^2$，因联络差在 $C_t H^1$，标量变化在 $C_t L^2$。后一点对背景用 $|e^{ia}-e^{ib}|\le|a-b|$，对 $H^1$ 增量用 $L^4\cdot L^4$。故代表保持在前述小邻域，重叠时唯一。又 $W_h$ 在 $L^2$ 中可微，其时间导数的规范项为 $\mathscr D_{W_h}\dot\beta$，由 $\dot\beta\in H^1$ 与同一乘法法则即可。任一时间区间可凭近配对延续标号。

##### 四　精确速度方程与时间规范

在计算导数的时刻使用第三节的瞬时标架，$h=0,\ \beta=0$。令 $v=\dot X$，$\chi=\Phi+\dot\beta$，$\dot Z[v]=\partial_h Z(0)[v]$，$G=G_{U_X}$。定义
$$
 \dot G[v]w=\Im\big(\overline{(Zv)_P}\xi\big),\qquad
 S=-\Delta+\Re\big(\overline{P_X}(P_X+\xi)\big).
$$
由 $\dot w=-R(W)+\mathscr D_W\chi-Zv$，对 (M3) 逐项微分得**精确系统**
$$
 \begin{aligned}
 S\chi &= G R(W)+GZv-\dot G[v]w,\\
 Z^*Z v &= -Z^* R(W)+(G_W Z)^*\chi+(\dot Z[v])^*w .
 \end{aligned}
 \tag{M13}
$$
此处 $\chi$ 是在该时刻随标架产生的时间规范。$b_0=0$ 确保没有遗漏远端相位项。全局能量及物理梯度的 $L^2$ 范数在变换中不变。后者也可直接由弱变分链式法则看出，测试在静态规范间保持紧支 $H^1$，由稠密性应用 Euler 弱式。

先以 $L^2$ 范数估计速度。$S:H^1\to H^{-1}$ 一致可逆，$\|GR(W)\|_{H^{-1}}\le C\|R(W)\|_2$。由 (M7)–(M9)，
$$
 \begin{aligned}
 \|\chi\|_{H^1}&\le C\big(\|R(W)\|_2+(\nu+\epsilon)\|v\|_{\ell^2}\big),\\
 \|(G_W Z)^*\chi\|_{\ell^p}&\le C(\nu+\epsilon)\|\chi\|_{L^2,[p]},\\
 \|(\dot Z[v])^*w\|_{\ell^p}&\le C\nu\|v\|_{\ell^p},\quad p=2,\infty .
 \end{aligned}
 \tag{M14}
$$
第一行中 $\dot G[v]w$ 在各盘用 $(Zv)_P$ 的上界乘 $\xi$ 的 $L^2$ 范数。再用 $\|Z^*\|_{L^2\to\ell^2}\le C$，吸收小量即得 (M4) 第二式。

**将速度误差与耗散大小分开。** 由紧支规范不变性，$G_W R(W)=0$ 在分布意义成立，因此
$$
                G R(W)=-\Im(\bar\xi R_P(W)).
 \tag{M15}
$$
尽管 $R_P(W)$ 含二阶空间导数，(M15) 在 $H^{-2}$ 中可用一阶量估计。具体对单位盘 $B$ 上的紧支标量变分 $\eta$，
$$
 |\langle R_P(W),\eta\rangle|
 \le C(\epsilon+\nu)\big(\|\eta\|_{L^2(B)}+\|D_{A_X}\eta\|_{L^2(B)}\big).
 \tag{M16}
$$
确在 $U_X$ 处用 (M8)，变化量由能量一阶弱式及局部 $H^1\hookrightarrow L^4,L^6$ 给出，势能至多三次，动能至多一个协变导数乘两个零阶因子。应用于 $\eta=i\xi u$，由
$$
 \|\xi u\|_{L^2(B)}+\|D_{A_X}(\xi u)\|_{L^2(B)}
 \le C\nu\|u\|_{H^2(B)}
$$
即得局部 $H^{-2}$ 界 $C\nu(\epsilon+\nu)$，其中 $u$ 为紧支实测试。此乘法只用 $H^2\hookrightarrow L^\infty$ 作用于 $u$，且 $\xi\,du$ 用 $L^4\cdot L^4$。

为从局部源得到局部 $\chi$，取任意 $B_1(y)$ 上支撑的 $f\in L^2$。$S:H^2\to L^2$ 及其逆一致有界，见 (M11)。对 $u=S^{-1}f$ 有
$$
                  \sum_z\|u\|_{H^2(B_1(z))}\le C\|f\|_2 .
 \tag{M17}
$$
实际取 $\rho_N=\exp(\sigma N\langle x-y\rangle/(N+\langle x-y\rangle))$，$\langle x\rangle=\sqrt{1+|x|^2}$。其对数一、二阶导数至多 $C\sigma$。在 $S(\rho_N u)$ 中交换乘法只多 $C\sigma\|\rho_N u\|_{H^2}$ 的误差，吸收给 $\|\rho_N u\|_{H^2}\le C\|f\|_2$。逐盘解权、令 $N\to\infty$ 并求和得 (M17)。用单位分解对第一行 (M13) 与 $u$ 配对，(M15)–(M17) 及 (M14) 中同样的局部界给
$$
 \|\chi\|_{L^2,\mathrm{ul}}\le C(\nu+\epsilon)
                          \big(\nu+\|v\|_{\ell^\infty}\big).
 \tag{M18}
$$
这里可以先用有限截断，再由 (M17) 绝对求和。$\langle S\chi,u\rangle=\langle\chi,f\rangle$ 由 $\chi\in H^1$ 和 $S$ 的实对称性成立。

**投影力。** 对每个 $Z_{i,e}$，由 (M7)–(M8) 及 Taylor 展开，
$$
 \|Z^*R(W)-\nabla_X E_s(U_X)\|_{\ell^\infty}
                        \le C(\epsilon\nu+\nu^2).
 \tag{M19}
$$
确一次项为 $\langle L Z_{i,e},w\rangle$，由 (M8) 逐盘求和至多 $C\epsilon\nu$。其余各项由
$C q_i(|w|^2+|w||\nabla_0 w|+|w|^3)$
的积分控制，故至多 $C(\nu^2+\nu^3)$。将 (M9)、(M10)、(M14)、(M18)、(M19) 代回第二行 (M13)，得
$$
 \|\gamma v-A_s\mathcal F\|_\infty
 \le C\left(e^{-(1+4\tau)d}+\nu^2+(\nu+\epsilon)\|v\|_\infty\right).
$$
用 $\|v\|_\infty\le \gamma^{-1}\|\gamma v-A_s\mathcal F\|_\infty+
 C e^{-d}/\sqrt d$ 吸收最后一项，其中 $\nu e^{-d}\le(\nu^2+e^{-2d})/2$。这就证明 (M4) 首式。

##### 五　法向衰减及坐标延续

**正交空间的强制性。** 在 (M3) 的约束上有
$$
                   E_s''(U_X)[w,w]\ge c\|w\|_X^2 .
 \tag{M20}
$$
核对由局部矩改为全局平移投影的细节。以 $Q=E_s''(U_X)+G^*G$ 作平方和分割，如横向估计 (N13)–(N15)。取半径 $L,2L$ 的不交核盘截断 $\chi_i$，余者为外域，斜率至多 $C/L$。分割误差至多 $CL^{-2}\|w\|_2^2$。外域是真空正型加 $O(e^{-cL})\|w\|_X^2$ 误差。各核盘换回该核光滑标架，形式与单核差至多 $O_L(e^{-cd})$ 倍局部一阶范数平方。单核由正文第八节有
$$
 Q_{\rm one}[z]\ge c\|z\|_{\rm one}^2
            -C\sum_{a=1}^2|\langle T_a,z\rangle|^2
$$
其中 $T_a$ 是该核的协变平移。在核标架中 $Z_{i,e_a}$ 的标量恰为 $-(T_a)_P\prod_{j\ne i}|P_j|$，联络为 $-(T_a)_A$。因 $Z^*w=0$，上述投影误差的总平方和至多
$$
                  C\big(e^{-cL}+C_L e^{-cd}\big)\|w\|_2^2 .
$$
确实核盘内用局部系数比较及不交性，盘外漏项用 $(1-\chi_i)q_i$ 组成矩阵的行列和均为 $O(e^{-cL})$。先取 $L$ 大后取 $d$ 大吸收，再用 $Gw=0$ 即得 (M20)。

令 $N(t)=E_s(W)-E_s(U_X)$，$D=\|R(W)\|_2$。逐盘 Taylor 展开、(M8)、(M20) 给
$$
 \begin{aligned}
 c\|w\|_X^2-CJ(X)&\le N\le C\|w\|_X^2+CJ(X),\\
 D^2&\ge c\|w\|_X^2-CJ(X).
 \end{aligned}
 \tag{M21}
$$
第一行线性项至多 $CJ^{1/2}\|w\|_X$，三次、四次项由 $C(\nu+\nu^2)\|w\|_X^2$ 控制。第二行将 $R(W)$ 与 $w$ 配对，得到同样的线性余量及二次强制项，除以 $\|w\|_X$ 后用平方估计。若 $w=0$ 则直接成立。特别由乘积能量估计 (N8)，$J(X)+\sum_{i< j} e^{-(1+4\tau)r_{ij}}=o_d(1)\mathcal P(X)$，故
$$
           E_s(V)-n\gamma\asymp \mathcal P(X)+\|w\|_X^2 .
 \tag{M22}
$$

**耗散。** 在 (M1) 的原时间规范，
$$
                  \frac{d}{dt}E_s(V)=-\|R(V)\|_2^2=-D^2 .
$$
实际规范不变性给 $\langle R(V),\mathscr D_V\Phi\rangle=0$，先取紧支测试再用 $H^1$ 稠密。对能量链式法则，时间增量 $\Delta V$ 的二阶及以上误差为 $O(\|\Delta V\|_{H^1}^2)$，而
$\|\Delta V\|_{H^1}^2\le C\|\Delta V\|_2\|\Delta V\|_{H^2}=o(|\Delta t|)$。
故时间导数存在。由 (M8)–(M10) 有
$\|\nabla_X E_s(U_X)\|_{\ell^2}\le C J(X)^{1/2}$。
结合 (M4) 第二式得
$$
 N'=-D^2-\nabla_X E_s(U_X)\cdot v\le-\tfrac12 D^2+CJ(X)
       \le-\kappa N+CJ(X)
 \tag{M23}
$$
其中最后一步用 (M21)。由 (M4) 首式，增大稀薄阈值、减小局部误差阈值可保证
$$
   |(\log J)'|\le3.6\|v\|_\infty\le\kappa/2 .
$$
故 $\int_{t_0}^t e^{-\kappa(t-u)}J(X(u))\,du\le 2J(X(t))/\kappa$，初始的 $e^{-\kappa(t-t_0)}J(X(t_0))$ 亦可吸收。用 (M23) 卷积，再用 (M21) 两端，即得 (M4) 第三式。未对 $N$ 本身假定符号。

**延续。** 起始用 (M12) 进入 (M3)。在正交坐标仍有效的时段，耗散和 (M22) 保证 $\|w\|_X$ 始终充分小，$K_0(d)$ 始终充分小，因而局部误差与分离度距退出阈值均有固定余量。若在解存在的某有限时刻首次不能延续，则在其附近取 (M1) 的固定参照表示。已选的静态规范 $g(t)$ 从该表示到 $W(t)$，有
$$
                   j_{g(t)}=A_{X(t)}+a(t)-A_{V(t)} .
$$
其 $H^1_{\rm ul}$ 范数在该有限时段有界，此处只需固定有限 $n$。于是这些 $g(t)$ 作用在标量增量上为一致有界的 $H^1$ 乘子。固定一个充分靠近退出时刻的 $t$，用同一 $g(t)$ 作用于两侧附近的场，因 $V$ 在 $H^1$ 增量上连续，皆在原中心组的小邻域内。由 (M12) 与局部唯一性、时间微分结论，标号和规范可以接过此刻，矛盾。这样得到整个存在时段上的 (M4)。

##### 六　固定点数的长时间结论

对固定 $n$ 和无限存在时段，$J(X(t))\le n^2 e^{-1.8d(t)}$。由 (M4) 首式可使 $1.8|d'|\le\kappa/2$ 几乎处处，因为 $d$ 为有限个 $C^1$ 函数的最小值且 $|d'|\le2\|v\|_\infty$。于是 (M4) 第三式的初值项最终小于 $e^{-1.8d(t)}$。这给出 (M5) 前两行，尚未用 $d(t)\to\infty$。

先独立证明 $d(t)\to\infty$，避免用依赖 $n$ 的渐近相对误差来保证初始阈值。由 (M22) 和耗散，$\int D^2<\infty$，存在 $t_j\to\infty$ 使 $D(t_j)\to0$。若 $d(t_j)$ 有有界子列，将最近对的一端平移到原点。依次取子列，所有中心要么收敛到有限点，要么趋向无穷，有限点组 $Y$ 至少含两个点。只在固定盘上去掉逃逸中心的角相位，背景光滑趋于 $U_Y$。在增大盘上这些相位相容。误差在各盘弱 $H^1$、强 $L^p$（$p<\infty$）收敛，所得 $z$ 满足
$$
 \|z\|_Y^2\le\liminf_j\|w(t_j)\|_{X(t_j)}^2,\qquad
 R(U_Y+z)=0 .
$$
弱方程用紧支场差测试即可传递，含一阶导数的乘积用强 $L^p$ 与弱 $L^2$，旋度项线性。$U_Y+z$ 因全局差有限而度为 $\#Y$，见全局规范引理第二节。且 $\mathcal P(Y)\le\liminf_j\mathcal P(X(t_j))$。由 (N7)–(N8) 及 Taylor 上界，该驻点的能量至多
$$
   \#Y\,\gamma+C\big(\mathcal P(Y)+\|z\|_Y^2\big)
         \le \#Y\,\gamma+C'(E_s(V(t_0))-n\gamma).
$$
这与前述高绕数驻点的统一正隙 (R1) 矛盾，初始能差阈值在此进一步取小，仍只依赖 $s$。故 $d(t_j)\to\infty$。由 (M5) 第一行和 (M22)，沿此子列超额趋零，耗散单调性使整个时段超额趋零，因而 $d(t)\to\infty$。

也可只求固定 $n$ 的版本而完全不用驻点结论。此时允许初始分离度阈值依赖 $n$，直接取到足以在下式中吸收误差即可。

**两侧速率。** 沿任意最近对的连线作标量投影，以其中点的垂线把点分成两侧，线上的点随意归侧。两侧各自内部的合力为零，跨侧的力在同一侧沿该轴同号。最近对贡献恰为 $K_1(d)$。故
$$
         \|\nabla\mathcal P\|_{\ell^2}\ge K_1(d)/\sqrt n,
 \qquad  \|\nabla\mathcal P\|_{\ell^2}\asymp_n\mathcal P
                         \asymp_n e^{-d}/\sqrt d .
$$
由 (M5) 第二行，当 $t$ 充分大，
$$
 \frac{d}{dt}\mathcal P
   =-\frac{A_s}{\gamma}\|\nabla\mathcal P\|_{\ell^2}^2
         +O_{s,n}(\|\nabla\mathcal P\|_{\ell^2}e^{-(1+4\tau)d})
   \asymp_{s,n} -\mathcal P^2 ,
$$
末式表示负导数与 $\mathcal P^2$ 两侧可比。积分 $1/\mathcal P$ 得 (M5) 末行。此时
$e^{-(1+4\tau)d(t)}\le C_{s,n}t^{-1-3\tau}$。
主力两两抵消，故存在 $p_\infty$ 使
$$
                 \frac1n\sum_i p_i(t)=p_\infty+O_{s,n}(t^{-3\tau}) .
$$
另由 (N8)、(M21)，$E_s(V)-n\gamma=A_s\mathcal P+O_{s,n}(e^{-(1+4\tau)d})$。因此局部矩与正交中心之差虽可能大于速度，能量首项与极限质心不受改变中心的影响，前者也可由 (M12) 和 (M5) 直接核对。

**两点。** 当 $n=2$，取 $e=(p_1-p_2)/d$。由 (M5)，
$$
 \dot d=\frac{2A_s}{\gamma}K_1(d)+O_s(e^{-(1+4\tau)d}),
 \qquad |\dot e|\le C_s e^{-(1+4\tau)d}/d .
$$
因 $K_1(d)\sim\sqrt{\pi/(2d)}e^{-d}$，
$\frac{d}{dt}(e^d\sqrt d)\to (2A_s/\gamma)\sqrt{\pi/2}$。
故有单位向量 $e_\infty$ 及
$$
 \begin{aligned}
 d(t)&=\log t-\tfrac12\log\log t+
          \log\!\left(\frac{2A_s}{\gamma}\sqrt{\frac{\pi}{2}}\right)+o(1),\\
 p_{1,2}(t)&=p_\infty\pm\tfrac12 d(t)e_\infty+O_s(t^{-3\tau}),\\
 E_s(V(t))-2\gamma&\sim\gamma/(2t).
 \end{aligned}
$$
第二行用 $\int_t^\infty|\dot e(u)|\,du\le C_s t^{-3\tau}/\log t$。第三行用 $K_0/K_1\to1$ 及刚才的距离常数。

#### 耗散流的唯一渐近射线与离散耗散系数

本节取固定 $n\ge2$ 和 $s>1$。先证明只需 (M5) 的有限维结论，再回到原方程。所有极限均为全时间极限，平面坐标轴不随时间选择。令 $k=A_s/\gamma$，以 $z$ 解标量比较方程
$$
 z'=kK_1(z),\qquad z(0)=1 .
$$
故 $z=\log t-\tfrac12\log\log t+\log(k\sqrt{\pi/2})+o(1)$ 且 $t z'\to1$。这是由 $t=\int_1^z[kK_1(u)]^{-1}du$ 及 $K_1(z)=\sqrt{\pi/(2z)}e^{-z}(1+O(z^{-1}))$ 直接得到。

**定理。** 存在唯一带标号的向量 $Y=(Y_i)\in(\mathbb R^2)^n$，使
$$
 \lim_{t\to\infty}\frac{p_i(t)}{z(t)}
   =\lim_{t\to\infty}t\dot p_i(t)=Y_i .                               \tag{S1}
$$
$Y$ 的重心为零，最小间距一，存在非负对称系数 $\lambda_{ij}$ 满足
$$
 Y_i=\sum_{j\ne i}\lambda_{ij}(Y_i-Y_j),\qquad
 \lambda_{ij}=0 \quad\text{当 }|Y_i-Y_j|>1 .                            \tag{S2}
$$
对满足 (M5) 的实际耗散流有
$$
 \lim t\,(E_s(V(t))-n\gamma)
     =\gamma\sum_i|Y_i|^2=\gamma\sum_{i< j}\lambda_{ij}.                 \tag{S3}
$$
若正时刻在局部时间规范下解光滑且能对梯度作平方范数微分，则还有
$$
 \lim t^2\|E_s'(V(t))\|_2^2=\gamma\sum_i |Y_i|^2 .                     \tag{S4}
$$
对给定点数，$\sum_i|Y_i|^2$ 只取有限多个可能值，满足
$$
             \max\{(n-1)/2,\ n(n-1)/8\}\le\sum_i|Y_i|^2\le W_n=n(n^2-1)/12 .                 \tag{S5}
$$
上界等号必须是单位直链，左边的等号条件下文细述。这里的有限性适用于数值，未假定接触平衡构型离散，亦未声称每个代数解均由实际轨道实现。

##### 辅助多项式估计

将用到如下有限维事实。为说明它在退化接触图上仍成立，给出所需证明。设 $Q$ 是实多项式，$K$ 是有界闭盒。$K$ 内的临界值有限，且对任何给定 $\ell$，存在 $C>0,\ 1/2\le\theta<1,\ \eta>0$，使
$$
 |Q(q)-\ell|^\theta\le C|\nabla Q(q)|,\qquad
       q\in K,\quad |Q(q)-\ell|<\eta .                                \tag{S6}
$$

先说明一元参数的选取工具。对有限个多项式等式、不等式的布尔组合及其有限次实变量量词，若首变量为 $u$，其可行 $u$ 集为有限个点和区间。可再有限分割为点及开区间，在分割后的每个开区间内可逐坐标选取自由变量为 $u$ 的光滑实代数函数。这里及下文均允许系数含任意实常数。

给出消元细节。按所需的变量次序，将量词变量排在自由变量之后。对最末变量，把所有多项式看作一元多项式。把系数的零性、各非零多项式之积与其导数的 Euclid 算法各步次数判定涉及的分子分母加入低一维判定表。枚举哪些多项式恒零及每步余式次数，分支有限，各分支做除法只用已判非零的首系数。常数积单独处理。对每个单项多项式也做此算法。由此在低维每个连通符号单元上，非零积的首一化无重因子部分系数为光滑有理式，次数恒定，各根均简单。实根数局部恒定且全单元恒定，实根可按大小连续排列，局部由简单根方程光滑给出。单个多项式的无重因子部分同理，故其根所占的序号局部不变。以上从对低维判定表的递归开始，一维按有限根切分。逐层沿有序实根的图及相邻开带提升，开带和图均连通，原表在每个提升单元符号恒定。因每个提升单元投满相应底单元，依次取存在或全称量词只需检查有限个子单元的真值。沿一条可行自由变量提升链，根图取其根，开带取中点，无界端取有限端再移一，全直线取零。代数扩张的传递性使各坐标均为首变量的光滑代数函数。这就证明所需选取结论。

若临界值有一段区间，按此构造对 $Q=u,\nabla Q=0,\ q\in K$ 取光滑选择，求导即 $1=0$。因此临界值有限。再分别对 $Q=\ell\pm u$，$u>0$，取 $K$ 中使梯度模最小的点 $q(u)$。这是以上允许的一组条件，只需再用全称量词比较平方范数。由紧性及选取结论，若相应一侧的值趋近 $\ell$，则在某个 $(0,\eta)$ 上有光滑代数选择。每个分量 $q_j$ 有界，其导数也是代数函数，由对最小多项式隐微分得出，缩小区间避开有限个例外。非恒零的导数在足够小区间上不消失，因为最小多项式的常数项不恒零。故各 $|q'_j|$ 可积。若非零代数函数 $h$ 满足 $\sum c_{ab}u^a h^b=0$，先合并同项。绝对值最大项与某一别项绝对值相差至多总项数倍。两项的 $b$ 不同，否则小 $u$ 时不可能。故 $|h|$ 落在有限条 $[c u^\alpha,C u^\alpha]$ 中，$\alpha$ 为有理数。合并等幂后这些带最终两两分离，连续性使 $|h|$ 只在其中一条内。因此每个非零 $|q'_j|$ 的幂次严格大于 $-1$，有 $|q'|\le C u^{-\theta}$，可取 $1/2\le\theta<1$。沿选择求导，$1\le |\nabla Q(q(u))|\,|q'(u)|$，给出 (S6)。

##### 从软排斥到单位接触

以 $z$ 为自变量，再令 $u=\log z$，$y_i=p_i/z$。此节上点记 $d/du$，令 $\rho_{ij}=|y_i-y_j|$。由 (M5) 及 $K_1$ 的渐近，有 $z\rho_{ij}\ge z-C$ 且某一对达到 $z+O(1)$。特别
$$
 a_{ij}=\frac{K_1(z\rho_{ij})}{K_1(z)}
             \le C e^{-z(\rho_{ij}-1)_+},\qquad
 \dot y=-\nabla_y H(u,y)+R(u),\qquad |R|\le C e^{-c z},
$$
其中
$$
 H(u,y)=\tfrac12|y|^2+\sum_{i< j}\frac{K_0(z\rho_{ij})}{z K_1(z)} .
$$
因为 $dp_i/dz$ 有界，所以 $y,\dot y$ 均有界。以下偏导在固定 $y$ 求导。每条边势的 $u$ 偏导为
$$
 \frac{K_0(z\rho)}{zK_1(z)}
 \left[-z\rho\frac{K_1(z\rho)}{K_0(z\rho)}
                      +z\frac{K_0(z)}{K_1(z)}\right].
$$
括号内为 $O(1+z|\rho-1|)$，所以 $|\partial_u H|\le C/z$。相似地
$|\partial_u a_{ij}|\le C a_{ij}(1+z|\rho_{ij}-1|)$，得 $|\partial_u\nabla H|\le C$。径向边势二阶导数非负，切向二阶为 $-a_{ij}/\rho_{ij}$，故 $\nabla_y^2 H\ge-C I$，并且 $\|\nabla_y^2 H\|\le Cz$。

令 $g=\nabla_y H$。选固定 $C_0$ 足够大，则
$$
 L(u)=H(u,y(u))+C_0 e^{-u},\qquad
 L'\le -|g|^2/2-e^{-u} .
$$
故 $L\to\ell$，$g\in L^2(du)$。又
$(|g|^2)'/2=g\cdot\partial_u\nabla H-g^T\nabla^2 H\,g+g^T\nabla^2 H\,R\le C$
由前述界。非负可积函数涨速有上界，故 $|g|\to0$。

为了排除沿平衡集合的无限漂移，给每条边引入一个非负变量 $b_{ij}=\sqrt{a_{ij}/\rho_{ij}}$，考虑**固定**多项式
$$
 Q(y,b)=|y|^2/2-\tfrac12\sum_{i< j}b_{ij}^2(|y_i-y_j|^2-1).
$$
在所取点上
$$
 \nabla_y Q=g,\qquad
 |\nabla_b Q|\le C/z,\qquad |L-Q|\le C/z .
$$
这是因为 $\rho\ge1-C/z$ 且 $\sqrt{a}\,|\rho-1|=O(1/z)$。所有变量均在一个固定盒内，(S6) 给
$$
 (L-\ell)^\theta\le C(|g|+e^{-u/2}).
$$
由 $L'$ 的估计得到
$-\frac{d}{du}(L-\ell)^{1-\theta}\ge c(|g|+e^{-u/2})$。
故 $y$ 的轨道长有限，必趋于单个 $Y$，且 $\dot y\to0$。因为 $dp_i/dz=y_i+\dot y_i$，(S1) 成立。甚至可得 $|y-Y|\le C(1+u)^{-\alpha}$ 对某 $\alpha>0$，因为 $L'\le-c(L-\ell)^{2\theta}$，沿上一个长度估计积分即可。

取任何边权聚点，$\rho>1$ 的极限边权均为零，$g\to0$ 给出 (S2)。重心为零，且
$$
 \sum_i|Y_i|^2=\lim\sum a_{ij}\rho_{ij}=\lim\sum a_{ij}.
$$
这里在第一步对 $y$ 与 $g$ 作内积，第二步用 $a|\rho-1|\le C/z$。这两个极限无需每条边权分别收敛。由下文生成树界，$|Y|^2$ 及权重和均至多 $W_n$，所以一切极限都可在同一盒中考虑。因而 $Q$ 的临界值有限给出数值有限性，$t k K_1(z)\to1$ 及各距离上 $K_0/K_1\to1$ 给 $t A_s\mathcal P\to\gamma|Y|^2$。由 (M4)–(M5) 及未修正乘积的能量、残差估计，$E_s(V)-n\gamma=A_s\mathcal P+o(t^{-1})$，即 (S3)。

各正权连通分量重心分别为零，故 (F3) 的单位边生成树论证给 (S5) 上界及等号刚性。第一下界直接用重心公式，等号当且仅当所有点对等距，只可能 $n=2,3$。第二下界以每点为心放置半径 $1/2$ 的互不重叠圆盘。相同面积下，圆盘并集关于原点的二次矩至少为半径 $\sqrt n/2$ 的中心圆盘的二次矩，从内外交换面积直接可见。故
$\pi |Y|^2/4+n\pi/32\ge\pi n^2/32$。$n\ge2$ 时并集不可能几乎处处等于该圆盘，故此项严格。

##### 耗散率逐时极限

以下时间重新为物理时间。用 (M3) 所取规范，令 $q=E_s'(W)$，令 $q_\parallel$ 为 $q$ 在 $Z$ 各列张成空间中的 $L^2$ 正交投影，$q_\perp=q-q_\parallel$。由 (M9)–(M10)、(M19)、(M5) 和 (S1)，
$$
 t Z^*q\longrightarrow -\gamma Y,\qquad
 t^2\|q_\parallel\|_2^2\longrightarrow \gamma |Y|^2 .
$$
证明其余部分可忽略时，无需对这些投影求导。

记 $L_V=E_s''(V)+G_V^*G_V$。令 $\epsilon(t)\downarrow0$ 表示可变小量。由 (M20) 的局部化证明，在任意一阶变分 $a$ 上，
$$
 L_{U_X}[a]\ge c\|a\|_X^2-C\|Z^*a\|^2 .
$$
由 (M7)–(M8)，$\|L_{U_X}Z\|_{\mathcal H_X^*}=o(1)$，且
$|(L_W-L_{U_X})[a]|\le\epsilon(t)\|a\|_X^2$，后一式由逐盘 Hölder 及 $\|w\|_X\to0$。因 $G_Wq=0$，分解 $q$ 并吸收交叉项即得
$$
 E_s''(W)[q,q]\ge c'\|q_\perp\|_X^2-\epsilon(t)\|q_\parallel\|_2^2 .
$$
能量梯度的范数平方是规范不变量。沿任意满足正则性条件的时间标架求导，可取 (H2) 的正时间光滑代表。纯规范部分贡献为零，因为沿 $q$ 微分规范恒等式，$E_s''(V)[q,\mathscr D_V\Phi]=-\langle q,(i q_P\Phi,0)\rangle=0$。换回静态标架后，相位梯度一致局部一阶有界，因而 $q$ 的标量分量仍可在协变一阶空间测试。故
$$
 \tfrac12\frac{d}{dt}\|q\|_2^2=-E_s''(W)[q,q].
$$
求导时可在光滑时间标架中进行，估计再逐时换回 (M3)，不需要在 (M3) 截面取高阶时间导数。于是 $J=t^2\|q\|_2^2$ 满足
$$
 J'\le-(2c'-2/t)J+(2c'+2\epsilon(t))t^2\|q_\parallel\|_2^2 .
$$
常系数比较或对任意小误差取充分大初始时刻即得 $\limsup J\le\gamma|Y|^2$。反向用正交投影即可。这也证明
$$
                  \|tq+Z Y\|_2\longrightarrow0 .                     \tag{S7}
$$
因此全部首阶耗散来自平移，和 (F8) 的静态最小斜率相容。

##### 可实现的射线与精确间距

取下述点组，以足够大的统一系数放大，初值为光滑乘积场。由未修正乘积能量估计，初始能差任意小。全时间流的模规范唯一性保持初始几何对称。对反射同时取复共轭和联络变号，保持正度。具体地，单核极角在旋转下仅加常数，在反射下变为常数减原极角，联络的角向一形式在反射下变号，故乘积场确有这些对称。由 (M3) 的局部唯一性，中心受同样的置换，沿时间连续标号时置换不变。初值取乘积本身，此时 $w=0$。

**直链。** 取同一直线上任意远隔的 $n$ 点。轴反射固定每一点，所有中心终身在直线上且次序不变。沿此轴按递增编号，令 $e$ 为正向单位向量。按 (S2)，每个正权分量重心为零。两相邻点不接触会分开左右两组，各自重心均为零不可能。因此
$$
 Y_i=(i-(n+1)/2)e,\qquad
 \lambda_{i,i+1}=i(n-i)/2,\qquad
 r_{i,i+1}=z-\log(i(n-i)/2)+o(1).
$$
权重公式由 (S2) 从左端累加。唯一性说明对应的 $a_{ij}$ 全部收敛，故最后一式由 $K_1$ 渐近得到。具体说，若 $a_{ij}\to\lambda>0$，则 $r_{ij}-z=O(1)$，取对数即得 $-\log\lambda+o(1)$。由这些间距及重心极限即可复原所有位置至 $o(1)$。此例实现 (S5) 的最大值，并沿同一条真实流达到 (F8) 的最小系数。

**正多边形。** 取正 $m$ 边形的顶点，$m\ge3$，可另加中心一点。以固定对称中心为原点，转动及反射保持中心点组为同向正多边形，加点时中心始终不动。记 $b=2\sin(\pi/m)$，不加点时 $l=b$，加点时 $l=\min(1,b)$。由最小间距归一化，极限半径为 $1/l$，故耗散系数除以 $\gamma$ 为 $m/l^2$。记 $J$ 为单位距离对数目，不加点时为 $m$，加点时除 $m=6$ 为 $2m$ 外仍为 $m$。各最短边长度相同，权重均趋于 $m/(Jl^2)$。实际外圈半径因此为
$$
                   \frac1l\left(z-\log\frac{m}{J l^2}\right)+o(1).
$$
同一个度数、同一个参数可以有不同首阶耗散系数，$n=3$ 的三角形和直链已经给出两种。

##### 接触权重的选择

当 $Y$ 的平衡权重不唯一时，给出一个次阶条件。记单位接触边集为 $E$，在其上取列 $B_e$，在两端分别为 $Y_i-Y_j,Y_j-Y_i$，其余为零。记 $\mathcal K=\{\lambda\ge0:B\lambda=Y\}$，它非空，且由权重和恒等式为紧集。若对某些平移 $c(z)$ 有
$$
 p_i=zY_i+c(z)+h_i,\qquad \max_i |h_i|=o(\sqrt z),
$$
则所有边权 $a$ 收敛于 $\mathcal K$ 上最大化 $-\sum_e\lambda_e\log\lambda_e$ 的唯一向量，约定 $0\log0=0$。这项结论允许某些接触不受力，无需事先指定正支撑。

事实上接触边上有 $\log a_e=-B_e^T h+o(1)$，由展开欧氏长度得出，误差使用了次阶条件。任取边权聚点 $\lambda^*$，对任意 $\mu\in\mathcal K$，
$$
                 (\mu-\lambda^*)\cdot\log a=o(1).
$$
若 $\mu$ 在某个 $\lambda_e^*=0$ 的位置为正，左边沿该子列趋于负无穷，矛盾。故 $\lambda^*$ 在整个可能正支撑上为正，且在那里 $(\mu-\lambda^*)\cdot\log\lambda^*=0$。权重总和固定，用严格凹性即得唯一极大。若平衡权重本已唯一，则无需次阶条件就有权重收敛。

#### 从指定接触平衡反向构造全平面耗散轨道

固定 $s>1$ 和有限 $n\ge2$，沿用 (M1)–(M5)、(S1)–(S4) 的记号。设中心化点组 $Y\in(\mathbb R^2)^n$ 的最短距为一，$E$ 为所有单位接触边的集合。对 $e=ij\in E$，列 $B_e$ 的两端分别为 $Y_i-Y_j,Y_j-Y_i$，其余为零。以 $B$ 记全部这些列，故 $B^T$ 是接触长度微分。假设
$$
                     B\lambda=Y,\qquad \lambda_e>0\quad(e\in E).
 \tag{X0}
$$
这里要求有一个对全部接触边同时为正的解，不要求权重唯一。不假设接触图连通、无自应力或刚性。记
$$
 H=\operatorname{ran} B,\quad
 T=\{m:m_i=m_j\ \text{若 }i,j\text{ 同属一个接触分量}\},\quad
 K=\ker B^T\cap T^\perp .
$$
孤立点自身算一个分量。$H,T,K$ 三者构成正交直和，$P_H,P_T,P_K$ 表示相应投影。对边权 $\mu$，记 $(L_\mu v)_i=\sum_{ij\in E}\mu_{ij}(v_i-v_j)$。令 $\dot z=kK_1(z)$，$z(0)=z_0$，$k=A_s/\gamma$，取 $z_0$ 充分大。改为射线定理中 $z(0)=1$ 的比较函数时，只差一个固定时间平移，$z$ 的差为 $O(1/t)$，不影响下文任何逆幂系数。

**反向构造定理。** 唯一定义
$$
 \begin{gathered}
 r_*\in H,\qquad B\exp(-B^Tr_*)=Y,\qquad
 \lambda_*=\exp(-B^Tr_*),\\
 L=L_{\lambda_*},\qquad C=P_K L|_K,\qquad
 k_*=-C^{-1}P_K Lr_*\in K .
 \end{gathered}
$$
若 $K=0$ 则 $k_*=0$。$\lambda_*$ 是全部平衡权中的唯一最大熵权。对**任意指定** $m_*\in T$ 和每个充分大 $z_0$，存在一个真实耗散流，其初值是未修正的光滑乘积场 $U^0[X(0)]$，其中
$$
 X(0)=z_0Y+r_*+k_*+m_*+v,\qquad
 v\in K\oplus T,\qquad |v|\le M/z_0 .
$$
初始超额可任意小。全时间的 (M3) 正交中心满足
$$
 X(t)=z(t)Y+r_*+k_*+m_*+O(1/z(t)),\qquad
 P_T X(t)=m_*+O(e^{-c z(t)}).
$$
因此极限方向、每一分量的实际极限重心、全部单位接触边的常数间距修正均由事先指定的资料确定，
$$
 |p_i-p_j|=z-\log\lambda_{*,ij}+O(1/z)\quad(ij\in E),\qquad
 \lim_{t\to\infty}t(E_s(V(t))-n\gamma)=\gamma|Y|^2 .
$$
进一步，位置有唯一的全阶逆幂渐近展开。该展开对**一切**满足 $X=zY+O(1)$ 的轨道成立，其中只需补入各分量自身的极限重心。若 $Y$ 为无穷小刚性框架，则同一射线模旋转对一个开初值集成立。

##### 一　物理流与有限参数调节

**速度逼近。** 以 $z$ 为自变量，以下撇号均为 $d/dz$。对任意两点 $i,j$，令 $N_{ij}(X)$ 在端点 $i$ 处为 $(p_i-p_j)/|p_i-p_j|$，在 $j$ 处反号，其余为零。取未修正乘积为初场。在从 $z_0$ 开始、$d(X)\ge z-C_0\log z$ 的任何时段上，一致有
$$
 X'=\sum_{i< j}\frac{K_1(|p_i-p_j|)}{K_1(z)}N_{ij}(X)+O(e^{-c z}).
 \tag{RX1}
$$
常数允许依赖固定的 $n,s,C_0$，与初值族中具体成员及离开时刻无关。确因 $w(0)=0$，(M4) 给 $\|w(t)\|_{X(t)}^2\le C J(X(t))\le C_n e^{-1.8d}$。用 (M4) 首式除以 $kK_1(z)\asymp e^{-z}/\sqrt z$ 即得，可取 $c=2\tau$。同一论证允许起始 $\|w(0)\|_{X(0)}\le C e^{-0.8z_0}$，因为 $\dot z(t)\le kK_1(z_0)$，从而 $e^{-\kappa t-1.6 z_0}\le e^{-1.6 z(t)}$。初始分离足够大时，乘积能量展开及小能差全时间流定理给出解，(M4) 从初时刻适用。这里没有使用 (M5) 中依赖个别轨道的“最终”时刻。

若初值仅在一阶拓扑取邻域，由全时间流定理，解在零时刻按 $H^1$ 增量连续，正时刻有 (M1) 的强正则性。(M3) 坐标在初值附近由隐函数给出，亦按一阶范数连续。于是 (M4) 可从任意小的正时刻开始并将起点降到零，第三式直接取极限，前两式在正时刻逐点使用即可。

**对参数连续。** 对紧参数集内连续改变的乘积初值，解在任意有限时段的中心位置关于参数及时间连续。确在每一初始组附近使用全局规范引理的平行移相 $e^{i\Theta_h}$，乘积初值在同一无穷远标架中连续，差在 $H^1$ 中趋零。由全时间流定理的有限时间连续依赖及 (M3) 的隐函数构造，所得中心局部连续。沿固定轨道的任意紧时间段取有限个邻域接续，近配对唯一性保持初始编号。特别把物理时间改为 $z$ 后，在任意有限 $z$ 上仍有此连续性。后文不要求 (RX1) 的余项仅由当前 $X$ 决定。

**收缩出口球引理。** 设一族已定义于 $z\ge z_0$ 的连续轨道以 $v\in\overline B_{R(z_0)}(0)\subset\mathbb R^m$ 为参数，位置关于参数及时间连续。有 $C^1$ 坐标 $u(z;v)$，$u(z_0;v)=v$。设 $R(z)>0$ 为 $C^1$。允许附加闭的辅助约束，假定只要尚未离开 $|u|\le R(z)$，这些约束始终严格满足，且至任意有限时刻仍可接续坐标。若 $u$ 也关于参数和时间联合连续，且在首次到达球面时（也包括初始就在球面）
$$
                   \frac{d}{dz}\big(|u|^2-R(z)^2\big)>0 ,
 \tag{RX2}
$$
则有一条轨道永不离开。实际若每条均在有限时刻到达，首次到达时间连续。下半连续性来自任意更早的紧时间段与球面的正距离，上半连续性来自越界后任意近的严格外点。初始就在球面时只需后者。把首次到达的 $u$ 除以该时刻的 $R$ 并乘 $R(z_0)$，得到闭球到本身球面的连续收缩，边界固定。$m=1$ 时违背连通性。$m\ge2$ 时将球缩放为单位球，假设有此收缩，把它按径向投影延到球外、卷积成一致相近的光滑映射、归一化回单位球面。边界限制与恒等映射由直线插值再归一化光滑同伦，故边界上拉回球面体积形式的积分等于球面面积（对同伦圆柱用 Stokes）。另一方面该映射延到球内，球面体积形式闭，由 Stokes 同一积分为零，矛盾。$m=0$ 时只用辅助约束延续。

##### 二　全正平衡的快变量与慢变量

在 $H$ 上考察
$$
 \Psi(r)=\sum_{e\in E}e^{-B_e^Tr}+Y\cdot r
       =\sum_{e\in E}\big(e^{-B_e^Tr}+\lambda_e B_e^Tr\big).
$$
由 (X0) 各一元函数在两端均趋正无穷，且 $B^T|_H$ 单射，故 $\Psi$ 强制。其 Hessian 在 $H$ 正定。唯一极小点即 $r_*$。对任意平衡权 $\mu$，由 $B^TY=\mathbf1$ 有 $\sum\mu_e=|Y|^2$，且 $(\mu-\lambda_*)\cdot\log\lambda_*=0$。熵的严格凹性给出前述唯一性。再由 $\langle Lh,h\rangle=\sum_{ij\in E}\lambda_{*,ij}|h_i-h_j|^2$，$L$ 的核恰为 $T$，故 $C$ 在 $K$ 正定。

写
$$
 q=X-zY=r+a+m,\qquad r=P_Hq,\quad a=P_Kq,\quad m=P_Tq .
$$
以下先在任一固定的 $|q|\le C_1$ 内工作。此时 $d\ge z-O(1)$。非接触边与一有固定距离间隙，在 (RX1) 中只贡献 $O(e^{-c z})$，必要时减小 $c>0$。对 $ij=e\in E$，令 $u_e=Y_i-Y_j$、$q_{ij}=q_i-q_j$。因为 $u_e\cdot q_{ij}=B_e^Tr$，
$$
 \begin{aligned}
 |zu_e+q_{ij}|&=z+B_e^Tr+O(z^{-1}),\\
 \frac{K_1(|zu_e+q_{ij}|)}{K_1(z)}
       &=e^{-B_e^Tr}(1+O(z^{-1})),\\
 \frac{zu_e+q_{ij}}{|zu_e+q_{ij}|}
       &=u_e+z^{-1}(q_{ij}-u_e B_e^Tr)+O(z^{-2}).
 \end{aligned}
$$
将 (RX1) 分别投影于三个空间。$P_K B=0$，因此边权的一阶误差与方向上平行于 $u_e$ 的修正均被消去。令 $\lambda(r)=\exp(-B^Tr)$，得到
$$
 \begin{aligned}
 r'&=-\nabla_H\Psi(r)+O(z^{-1}),\\
 a'&=z^{-1}P_K L_{\lambda(r)}(r+a)+O(z^{-2}),\\
 m'&=O(e^{-cz}).
 \end{aligned}
 \tag{RX3}
$$
最后一行因为接触力在每个分量内逐对抵消。第二行不含 $m$ 也是因为每条接触边的端点在同一分量。

##### 三　选择真实的初始乘积场

给定 $m_*$，取 $u=(a-k_*)+(m-m_*)\in K\oplus T$。在 $|r-r_*|,|u|\le1$ 内，$\nabla_H^2\Psi\ge bI$ 对某个 $b>0$ 成立，常数与 $z_0$ 无关。初始取 $r=r_*$。由 (RX3) 第一行，直至离开上述区域，
$$
   |r-r_*|\le D_1\int_{z_0}^z e^{-b(z-s)}s^{-1}\,ds\le D_2/z .
 \tag{RX4}
$$
这里可在 $r=r_*$ 处用范数的右上导数。第二个不等式将积分分在 $z/2$ 两侧。增大 $z_0$ 后，$r$ 不能先离开。代入另两行得
$$
        u'=z^{-1}(C\oplus0)u+O(z^{-2}),\qquad
        |u'-z^{-1}(C\oplus0)u|\le D z^{-2}.
$$
先取 $M>D+1$，再取 $z_0$ 大到 $M/z_0<1$。初始 $u=v$ 遍取半径 $M/z_0$ 的球，并以对应 $X(0)$ 的实际乘积场为初值。在 $|u|=M/z$ 处有
$$
       \tfrac12\big(|u|^2-M^2/z^2\big)'
                \ge (M^2-DM)/z^3>0 .
$$
由 (RX2) 存在永不离开的真实轨道。即使 $T$ 的线性化完全为零，缩小的球面也给出严格出口。于是 $q=r_*+k_*+m_*+O(z^{-1})$。由 $m'$ 的可积指数界反向积分得 $m=m_*+O(e^{-cz})$。这证明主张，不需要求解耗散偏微分方程的终值问题。

更一般地，若任一轨道已有 $X=zY+O(1)$，则由 (M5) 也有 (RX1)。在整个有界区内使用 $\Psi$ 的强凸性得到 (RX4)，只多指数遗忘的初值项。$m$ 有极限 $m_*$。对 $a-k_*$ 用
$$
 a-k_*=-\int_z^\infty (z/s)^C
            \big(a'(s)-C(a(s)-k_*)/s\big)\,ds=O(z^{-1}).
$$
这是因为 $C$ 正定，$(z/s)^C(a(s)-k_*)$ 对固定 $z$ 在无穷远趋零。由此证明所有有界偏移轨道的常数项均已穷尽。

##### 四　位置的唯一全阶展开

设 (X0) 成立且 $X=zY+O(1)$。写 $h=1/z$，$q_0=r_*+k_*+m_*$。对每个整数 $N\ge0$，
$$
 \begin{aligned}
 X&=zY+q_0+\sum_{j=1}^N z^{-j}q_j+O_N(z^{-N-1}),\\
 X'&=Y-\sum_{j=1}^N j z^{-j-1}q_j+O_N(z^{-N-2}).
 \end{aligned}
 \tag{RX5}
$$
其中 $q_j\in H\oplus K$（$j\ge1$）只依赖于 $Y$。当时间通过 $z$ 计量时，这些位置系数不依赖 $s$。不主张该级数收敛。

为看清接触力对 $h$ 的正则性，令
$$
 D(h)=\int_0^\infty e^{-v}\frac{1+hv}{\sqrt{v(2+hv)}}\,dv .
$$
由 $K_1(x)=\int_0^\infty e^{-x\cosh t}\cosh t\,dt$ 换元 $v=x(\cosh t-1)$，得 $K_1(x)=e^{-x}x^{-1/2}D(1/x)$。积分表示也可直接核实，去掉 $\cosh t$ 因子时由分部积分满足零阶修正 Bessel 方程，且由同一换元给出标准衰减归一化，求负导数即得。$D(0)=\sqrt{\pi/2}$，$h\ge0$ 在零端有任意阶连续右导数。对任意固定阶，积分的导数由 $e^{-v}v^{-1/2}$ 乘某多项式控制，故可逐次求导。对接触边置 $\ell=|u_e+h q_{ij}|$，相应权重恰为
$$
      \exp\big(-(\ell-1)/h\big)\ell^{-1/2}\frac{D(h/\ell)}{D(h)} .
$$
当 $q$ 在固定紧集内，$(\ell-1)/h$ 光滑延至零端，方向亦光滑。故接触力之和减去 $Y$ 在 $h=0$ 有任意阶的一致展开，其 $K$ 分量在 $h=0$ 恒为零，$T$ 分量对所有 $h$ 恒为零。由 (RX1) 存在光滑函数 $F,D_K$（零端取单侧光滑），使
$$
 \begin{aligned}
 r' &= F(h,r,a)+O(e^{-cz}),&
 F(0,r,a)&=-\nabla_H\Psi(r),\\
 a' &= hD_K(h,r,a)+O(e^{-cz}),&
 D_K(0,r,a)&=P_K L_{\lambda(r)}(r+a).
 \end{aligned}
 \tag{RX6}
$$
两函数都与 $m$ 无关。以下不对指数小余项微分。

令 $A=\nabla_H^2\Psi(r_*)>0$，$D_r=\partial_r D_K(0,r_*,k_*)$。代入
$r^{[N]}=r_*+\sum_{j=1}^N h^jr_j$、$a^{[N]}=k_*+\sum_{j=1}^N h^j a_j$，并用 $d/dz=-h^2 d/dh$。从低到高确定系数。对第 $j\ge1$ 阶，将 $r$ 方程的 $h^j$ 项相等、$a$ 方程的 $h^{j+1}$ 项相等，分别得到
$$
             A r_j=f_j,\qquad (jI+C)a_j=-D_r r_j-g_j .
$$
这里 $f_j$ 为 $F(h,r^{[j-1]},a^{[j-1]})-(r^{[j-1]})'$ 的 $h^j$ 系数，$g_j$ 为 $D_K(h,r^{[j-1]},a^{[j-1]})$ 的 $h^j$ 系数。第一个方程没有 $a_j$，因为 $F(0,r,a)$ 与 $a$ 无关。两个矩阵均可逆，故唯一确定 $q_j=r_j+a_j$。这一截断的两个方程余差分别为 $O(h^{N+1})$ 和 $O(h^{N+2})$。

为证逐阶正确，零阶已由第三节得到。假设第 $N-1$ 阶有界如 (RX5) 第一行，$N\ge1$。记 $e_r=r-r^{[N]},e_a=a-a^{[N]}$，均为 $O(h^N)$。由 (RX6) 和光滑性，
$$
 e_r'=-A e_r+O(h^{N+1}).
$$
这里线性化系数与 $(-A,0)$ 之差为 $O(h)$。向前卷积得 $e_r=O(h^{N+1})$。这时代入另一行有 $e_a'=C e_a/z+O(h^{N+2})$。如第三节向后积分，$\|(z/s)^C\|\le1$ 对 $s\ge z$，故 $e_a=O(h^{N+1})$。$m-m_*$ 指数小，归纳完成。将已证明到 $N+1$ 阶的位置式代入 (RX6) 即得 (RX5) 第二行。

**指数精度的比较。** 事实上对应相同 $Y$ 和 $m_*$ 的两条有界偏移轨道，在同一 $z$ 下的位置差为 $O(e^{-b z})$，其中 $b>0$ 允许依赖于轨道。确两条轨道满足 (RX6)，作差得
$$
 \begin{aligned}
 \delta r'&=-A\delta r+O(z^{-1})(|\delta r|+|\delta a|)+O(e^{-cz}),\\
 \delta a'&=C\delta a/z+O(z^{-1})|\delta r|+O(z^{-2})|\delta a|+O(e^{-cz}).
 \end{aligned}
$$
这里各 $O$ 乘变量的项可写成沿两解间线段积分的相应有界线性系数。固定充分大的 $Z$，用 $\delta r(Z)$ 作前向初值，以 $\delta a(\infty)=0$ 反向积分。两行的积分核分别受 $e^{-\alpha(z-s)}$（$Z\le s\le z$）和 $1$（$s\ge z$）控制，其中 $\alpha>0$ 为 $A$ 的最小特征值。对范数
$\sup_{z\ge Z}e^{b(z-Z)}(|\delta r|+|\delta a|)$，
$0< b<\min(\alpha,c)$，这对积分方程的线性部分范数至多 $C_b/Z$，故有指数衰减解。为确认它就是原差，在 $\sup_{z\ge Z}(z/Z)^j(|\delta r|+|\delta a|)$ 中取固定大整数 $j$。向前核乘权比至多 $e^{-(\alpha-j/Z)(z-s)}$。向后核作用于 $s^{-1}$ 项的范数至多 $\int_z^\infty(z/s)^j\,ds/s=1/j$。先选 $j$ 大，再增大 $Z$，同样得到压缩唯一性。原差因全阶展开属于该空间，故等于指数衰减解。该比较只关于中心，未断言对应的初场唯一。

##### 五　刚性时有固定相对宽度的开吸引域

称接触框架无穷小刚性，若
$$
 \ker B^T=\{\text{全组共同平移}\}\oplus\mathbb R J_0Y,
$$
$J_0$ 为逐点逆时针直角旋转。此时图连通，$T$ 是共同平移，$K=\mathbb R J_0Y$。因 $LY=Y$，$L J_0Y=J_0Y$，故 $k_*=0$。记 $\mathcal O=\{Q_\theta Y:\theta\in\mathbb R\}$，$Q_\theta$ 为整体旋转。下文以 $X^c=X-P_T X$ 记去重心坐标。

**开吸引域定理。** 若 (X0) 成立且框架无穷小刚性，则有 $\eta,\delta>0$ 和 $\ell_0<\infty$，使得对每个 $\ell\ge\ell_0$，所有在 (M3) 坐标下满足
$$
        \operatorname{dist}(X^c(0)/\ell,\mathcal O)<\eta,\qquad
                    \|w(0)\|_{X(0)}<\delta
 \tag{RX7}
$$
的流，均有固定旋转 $Q_\infty$ 使 $X=zQ_\infty Y+O(1)$，因而以 $Q_\infty Y$ 为射线满足 (RX5)。这里 $\eta,\delta$ 都不用随尺度缩小。这是非空开条件，因为乘积初值在内，(M3) 的坐标及范数在固定无穷远标架的 $H^1$ 增量拓扑连续。也可在全时间流定理允许的更强初值拓扑内取开集。

**硬约束下的严格性。** 设中心化组 $y$ 的点距均至少一，且距 $\mathcal O$ 充分近。转回到最近的旋转后记 $y=Y+v$，则 $v\perp J_0Y$，故 $v\in H$。由 $B^T|_H$ 单射，$\max_e|B_e^T v|\ge b|v|$。由硬约束，每个接触都有
$$
                  B_e^T v\ge-\tfrac12|v_i-v_j|^2 .
$$
若 $v\ne0$ 足够小，最大绝对值必在正侧。由 (X0) 因而有
$$
            \langle Y,v\rangle\ge b_1|v|,\qquad
      \tfrac12|y|^2\ge\tfrac12|Y|^2+b_1\,\operatorname{dist}(y,\mathcal O).
 \tag{RX8}
$$
此邻域内满足 (S2) 的组只能属于 $\mathcal O$。确 $y$ 的单位边均来自 $E$。若 $y$ 对权重 $\mu$ 平衡，将其平衡式与 $v$ 配对。每个仍为单位的接触贡献 $\mu_e|v_i-v_j|^2/2$，因为此边在上一个硬约束不等式取等。故 $\langle y,v\rangle\le |y|^2|v|^2$，用了 $\sum\mu_e=|y|^2$。与 (RX8) 矛盾，除非 $v=0$。

**先消去初始法向误差。** 取固定小 $\eta<1/20$，令 $z(0)=(1-4\eta)\ell$。初始 $d\ge(1-2\eta)\ell$。取 $\delta$ 小、$\ell_0$ 大，(N8) 及 Taylor 上界保证全时间小超额。固定充分大 $D$，令 $t_1=D\ell$。由 (M4)，只要 $d\ge\ell/2$，
$$
              |\dot X|\le C_{s,n}(e^{-\ell/2}+\delta^2 e^{-\kappa t}).
$$
故至 $t_1$ 位置至多改变 $O_{s,n}(\delta^2)+o(1)$，不能先退出 $d\ge\ell/2$。此时 $z_1=z(t_1)=z(0)+o(1)$，$d(t_1)\ge z_1+\eta\ell$。由 (M4) 第三式取 $\kappa D>2$ 即得 $\|w(t_1)\|_{X(t_1)}\le C e^{-0.8 z_1}$。

**归一化能量阻止离开。** 置 $y=X^c/z$，$u=\log z$，$\rho_{ij}=|y_i-y_j|$，取
$$
 \mathcal H(u,y)=\tfrac12|y|^2+\sum_{i< j}
                       \frac{K_0(z\rho_{ij})}{z K_1(z)},\qquad
             g=\nabla_y\mathcal H .
$$
先选 $\rho_0>0$ 充分小，使闭邻域 $\operatorname{dist}(y,\mathcal O)\le\rho_0$ 满足 (RX8) 的邻近要求、$\rho_{ij}\ge 1-2\rho_0>1/2$ 且 $(1+4\tau)(1-2\rho_0)>1$。在此区域，从 $t_1$ 起 (M4) 照 (RX1) 的证明给
$$
                 \frac{dy}{du}=-g+O(e^{-c z}).
$$
此处 $d\ge(1-2\rho_0)z$ 即足，常数可依赖 $\rho_0$，只需指数余量为正。去重心投影不改任一对作用。需特别允许 $z(\rho_{ij}-1)$ 暂时很负。记 $a_{ij}=K_1(z\rho_{ij})/K_1(z)$，则
$$
 \sum_{i< j} a_{ij}\le 2\sum_{i< j}a_{ij}\rho_{ij}
        =2(|y|^2-\langle y,g\rangle)\le C(1+|g|).
$$
固定 $y$ 求 $u$ 偏导，如射线定理中所算，单边绝对值至多
$C z^{-1}a_{ij}(1+z|\rho_{ij}-1|)$。
由于本邻域内 $\rho_{ij}$ 一致有正上下界，$a_{ij}\asymp e^{-z(\rho_{ij}-1)}$，故该值至多 $C z^{-1}(1+a_{ij}^2)$。于是
$$
 \frac d{du}\mathcal H(u,y(u))
 \le -|g|^2+C e^{-cz}|g|+C z^{-1}(1+|g|^2)
 \le-\tfrac12|g|^2+C'/z .
$$
这一步不预设 $d\ge z-O(1)$。

在 $\operatorname{dist}(y,\mathcal O)=\rho_0$ 的中心化组上，当 $z$ 充分大时
$\mathcal H\ge |Y|^2/2+b_1\rho_0/2$。
否则取违反序列，紧性给极限，任一点距严格小于一将使该边势趋无穷。极限因此满足硬约束，与 (RX8) 矛盾。另一方面，$t_1$ 时 $y$ 距 $\mathcal O$ 至多 $C_Y\eta+o(1)$，$\mathcal H\le |Y|^2/2+C_Y'\eta+o(1)$，因为各边已有 $\eta\ell$ 的距离余量。选定 $\rho_0$ 后取 $\eta$ 足够小，再取 $\ell_0$ 大。上式导数允许的总上升至多 $C'/z_1$，故轨道不能离开。由 (S1)–(S2) 和 (RX8) 后的孤立性，$y\to Q_\infty Y$。这里调用射线定理只用其已独立证明的正向结论。

**从相对误差到有界偏移。** 取最近旋转并写
$$
      X^c=Q_\theta(zY+r),\qquad r\in H,\qquad |r|=o(z).
$$
充分大 $z$ 后 $\theta$ 可连续微分，因最小距离条件为 $\langle Q_{-\theta}X^c,J_0Y\rangle=0$，对角度的导数绝对值为 $z|Y|^2+o(z)$。由 (M5) 有 $d\ge z-D_0$。令 $b_e=B_e^Tr$，$\Delta_e=|z u_e+r_i-r_j|-z$。单位边上
$$
 \Delta_e=b_e+O(|r|^2/z),\qquad
 \langle r,N_{ij}(zY+r)\rangle=\Delta_e+O(|r|^2/z).
$$
故 $b_e\ge-D_0-O(|r|^2/z)$。再用 $B^T|_H$ 单射和 (X0)，
$$
              \langle Y,r\rangle\ge b_2|r|-C_2-O(|r|^2/z).
$$
确取最大绝对值的分量，若其为负则 $|r|$ 本身受 $C(1+|r|^2/z)$ 控制，若为正则由最小正权即得。另一方面 $\Delta_e\ge-D_0$ 给 $a_e(1+|\Delta_e|)\le C_3$，非接触力指数小。由 (M5) 与旋转协变性，
$$
              \tfrac12(|r|^2)'\le C_4-b_2|r|+O(|r|^2/z).
$$
角速度项恰为零，因为 $\langle r,J_0(zY+r)\rangle=0$。由 $|r|=o(z)$，大时间有界球外的导数严格为负，故 $r=O(1)$。现在用 (RX3) 之前的力展开，$\langle Q_{-\theta}(X^c)',J_0Y\rangle=O(1/z)$。左边等于 $\theta'(z|Y|^2+\langle r,Y\rangle)$，故 $|\theta'|=O(1/z^2)$，$\theta-\theta_\infty=O(1/z)$。结合质心收敛得 $X=zQ_\infty Y+O(1)$，从而可调用 (RX5)。

##### 六　显式实现族

**任意阶实心三角网。** 令 $v_1,v_2,v_3$ 为中心化的边长一正三角形三个顶点。取任意整数 $N\ge1$，令
$$
 Y_m=\sum_{i=1}^3 m_i v_i,\qquad
 m_i\in\mathbb Z_{\ge0},\quad\sum_i m_i=N,\qquad
 n=(N+1)(N+2)/2 .
$$
对于两个标号之差 $u$，有 $|\sum_i u_i v_i|^2=\tfrac12\sum_i u_i^2$，故接触边恰为 $m\to m'=m-e_i+e_j$，其中 $i\ne j,\ m_i>0$。置
$$
 \lambda_{mm'}=\frac{m_i(m_j+1)}{3},\qquad
 r_m=(\log3)Y_m-2\sum_{i=1}^3\log(m_i!)v_i .
 \tag{RX8a}
$$
反向转移给同一权重。合并每对坐标的两个转移，点 $m$ 处总力为
$$
 \tfrac13\sum_{i< j}(m_i-m_j)(v_i-v_j)=Y_m.
$$
因此所有单位边均可同时受严格正力。网格由边长一的正三角形逐边相接，连通的三角剖分给无穷小刚性。具体地，在一片三角形上保持三边一阶长度的速度必为刚体速度。减去它，任一共边三角形的第三点已被两个不平行方向锁死，由相邻性传播到全网。$r$ 在所有顶点置换所诱导的平面刚体对称下协变，故总和平移分量为零，且反射使 $\langle r,J_0Y\rangle$ 变号，因而为零。故 $r\in H$。每条边
$$
 (v_i-v_j)\cdot(r_m-r_{m'})
   =\log3-\log m_i-\log(m_j+1)=-\log\lambda_{mm'}.
$$
于是 (RX8a) 给出的就是 $\lambda_*,r_*$，且 $k_*=0$。特别即使权重不唯一，耗散流也有显式权重选择。由 (RX7) 这类射线模旋转吸引开集。其首阶超额系数为
$$
                 \gamma|Y|^2=\gamma\,\frac{nN(N+3)}{12}.
$$
确每个标号 $|Y_m|^2=\tfrac12\sum_i(m_i-N/3)^2$。对给定的第一坐标 $a$ 有 $N-a+1$ 个点，求和得到该坐标方差 $N(N+3)/18$，代入即得。

**任意长宽的矩形网。** 取整数 $N,M\ge1$，令
$$
 Y_{ab}=(a-N/2,b-M/2),\qquad
        0\le a\le N,\quad0\le b\le M .
$$
接触力仅沿水平和竖直边。点 $(a,b)$ 到 $(a-1,b)$ 的权重为 $a(N-a+1)/2$，竖直边对应为 $b(M-b+1)/2$。端点外的权取零，相邻权之差直接给出平衡式。定义
$$
 f_N(a)=(a-N/2)\log2-\log\frac{a!}{(N-a)!},
 \qquad r_{ab}=(f_N(a), f_M(b)).
$$
$f_N$ 对中心反对称，相邻差为相应权的负对数。这里 $H$ 恰为每行第一坐标之和为零、每列第二坐标之和为零的全体向量，因为各水平边、竖直边分别张成逐行、逐列的零和空间。因此 $r\in H$ 且 $L_{\lambda_*}r\in H$，得 $r_*=r,\ k_*=0$。虽然该网允许整行、整列的无穷小错移，反向构造仍给精确射线与全部常数项。耗散系数为
$$
 \gamma\,\frac{(N+1)(M+1)}{12}
                 \big(N(N+2)+M(M+2)\big).
$$
这里不要求真实初始格子刚好是矩形，所需调节已由第三节控制。

**任意多层组。** 可取至少两层且 $\gcd(m_1,\ldots,m_l)=1$ 来排除非平凡共同旋转对称。 取有限多个整数 $m_j\ge3$，令 $\rho_j=1/(2\sin(\pi/m_j))$。在各半径 $\rho_j$ 的同心圆上取边长一的正 $m_j$ 边形，任意独立选择各层相位。假设半径两两相差大于一，若最小半径也大于一还可加中心一点。此时不同层互不接触，唯一可能的中心点孤立。每层边权 $\rho_j^2$，因为相邻两条单位边的向量和等于 $Y_i/\rho_j^2$。该层取 $r_i=-(\log\rho_j^2)Y_i$，中心点取零。逐层 $Y$ 均在接触列空间内，故 $\lambda=\lambda_*$、$r=r_*$ 且 $k_*=0$。得到
$$
 p_i(t)=(z-\log\rho_j^2)Y_i+m_{*,j}+O(1/z)
$$
于第 $j$ 层，其中所有 $m_{*,j}\in\mathbb R^2$ 可同时任意指定。中心点若存在也可指定其实际极限位置。允许的层数无上限，因 $\rho_j$ 随 $m_j$ 趋于无穷。各层角相位无需任何群作用相容条件。

**柔性星形与连续角参数。** 另取原点及若干单位向量 $u_i$ 作外点，假设 $\sum_i u_i=0$ 且两两距离严格大于一。接触仅为辐条，全部权一即满足 (X0)。例如可取 $\pm u,\pm v$，两方向夹角在 $(\pi/3,2\pi/3)$ 内。也可取五个角 $0,\pm\alpha,\pm\beta$，在 $(\alpha,\beta)=(2\pi/5,4\pi/5)$ 附近沿 $1+2\cos\alpha+2\cos\beta=0$ 变化。此时 $r_*=k_*=0$，且实际有 $X=zY+m_*+O(e^{-cz})$。确 $zY+m_*$ 恰好解 (RX1) 中仅保留接触边后的方程，余下非接触力指数小，故第四节的指数比较直接适用。这些连续角参数属于预先指定的极限形状，不由全局旋转生成。

#### 极限接触的可达性与失效条件

沿用 (S1)–(S2)。单位距离边称接触边，分成两组。在某个平衡权重中为正的边组成 $P$，在每个平衡权重中都为零的边组成 $D$。取有限个权重的平均，存在同时在 $P$ 上为正的平衡权重 $\lambda$。置 $\rho_e(y)=|y_i-y_j|$，$B_e=\nabla\rho_e(Y)$。

##### 局部极大使零权接触不可达

**定理。** 假设 $D\ne\varnothing$。在重心零空间中，假设 $Y$ 邻域内存在光滑子流形 $M$，使
$$
 Y\in M,\qquad \rho_e|_M=1\ (e\in P),\qquad T_Y M=\ker B_P^* .
$$
若 $f(y)=|y|^2/2$ 在 $M$ 上于 $Y$ 取局部极大，允许非严格极大及平坦方向，则 $Y$ 不能是任何 (M5) 轨道的极限。

若 $B_P$ 列无关，隐函数定理自动给相应流形，若存在冗余约束则只需上述实际流形。一个检验极大性的充分条件是，模转动后对每个非零切向量 $v$ 均有
$$
              \sum_{e\in P}\lambda_e |v_i-v_j|^2>|v|^2 .               \tag{Z1}
$$
确沿 $M$ 中曲线将各单位距离的平方求导两次，用 $Y=B_P\lambda$ 消去加速度项，得受限二阶导数为右边减左边。完整局部等距流形因维数和切空间条件在邻域内与任意一组极大独立约束给出的流形相同，从而容许转动。若受限函数局部常值也适用定理。

**证明。** 反设有此轨道，使用 (S1) 证明中的 $y,u=\log z,a_e,g$，始终在重心零空间投影。此举不影响距离和梯度方程的形式。所有 $D$ 边权趋零，因为任一子列极限是平衡权重。不接触边权按 $O(e^{-cz})$ 计。记 $q$ 为 $y$ 在 $M$ 上的局部正交投影，$w=y-q$。先证
$$
                              |w|=O(1/z).                              \tag{Z2}
$$
对 $e\in P$，$B_e\cdot w=\rho_e(y)-1+o(|w|)$，因 $\rho_e(q)=1$。有限维下 $w$ 正交于 $T_q M$，故 $\max_{e\in P}|B_e\cdot w|\ge c|w|$。又 $\rho_e(y)\ge1-C/z$，所有 $\lambda_e>0$，故
$$
 Y\cdot w\ge c'|w|-C/z-o(|w|).
$$
另一方面，$g=y-\sum a_e\nabla\rho_e(y)\to0$，与 $w$ 相乘，利用 $a_e|\rho_e(y)-1|\le C/z$ 以及 $D$ 边权趋零，得到 $Y\cdot w\le C/z+o(|w|)$。这就给出 (Z2)，并未预设实际轨道在全部 $P$ 边上都有正下界。

由局部极大性和 (Z2)，$f(y)-f(Y)\le C/z$。故 (S1) 证明中的 $0\le L-\ell\le C e^{-u}$。将 $|g|^2$ 在 $[u+j,u+j+1]$ 的积分估计开方求和，得到
$$
            \int_u^\infty|\dot y(v)|\,dv\le C e^{-u/2},\qquad
                 |y-Y|+|q-Y|\le C e^{-u/2}.                            \tag{Z3}
$$
其中时间方程的指数小项已计入。投影微分在 $q$ 处为切空间正交投影，消去全部 $P$ 边法向。由 (Z2) 得
$$
         \dot q=-\nabla_M f(q)+\sum_{e\in D}a_e\nabla_M\rho_e(q)+O(1/z).
$$
取流形局部坐标 $x\in T_YM$，在零点参数化的导数为恒等。记 $A=-\operatorname{Hess}_M f(Y)\ge0$。对每条 $D$ 边，$\rho_e(y)-1\ge z^{-1}(\log(1/a_e)-C)$，由 $K_1$ 渐近且 $\rho_e\to1$ 得出。于是
$$
 \tfrac12\frac{d}{du}|x|^2
 =x^T A x+O(|x|^3+|x|/z)
      +\sum_{e\in D}a_e\big(\rho_e(y)-1+O(|x|^2+1/z)\big).
$$
由 (Z3)，每个括号最终非负。于是 $(|x|)'\ge-C/z$ 几乎处处，零点也由绝对连续性成立。向无穷积分给 $|x|\le C/z$，故 $|y-Y|\le C/z$。此时每条接触边的 $a_e$ 均有正下界，与 $D$ 非空矛盾。

##### 零权边的分量平移与对数次阶轨道

仍设 $D\ne\varnothing$。对 $P$ 的正支撑图，定义 $T$ 为每个连通分量作独立平移的空间，孤立点也视为分量。记 $H=\operatorname{ran} B_P$，$K=\ker B_P^*\cap T^\perp$，$\Pi_H,\Pi_K,\Pi_T$ 为相应正交投影。对 $e\in D$，置 $d_e=\Pi_T B_e$、$b_e=\Pi_K B_e$。假设线性不等式
$$
                       d_e\cdot v\ge1\quad(e\in D),\qquad v\in T
$$
可行。取其中唯一的最小范数向量 $v$，置 $A=\{e:d_e\cdot v=1\}$。假设严格互补，即 $v=\sum_{e\in A}\mu_e d_e$ 有一组全正系数。仅有一条零权边且连接不同正支撑分量时，两项条件自动满足。

**定理。** 对每个此类构型，可取任意小初始能量超额的光滑乘积数据，使真实耗散流的中心满足
$$
             X=zY+v\log z+r_*+k_*+m_*+O(z^{-\sigma})                  \tag{Z4}
$$
其中 $\sigma>0$，$r_*,k_*,m_*$ 分别属于 $H,K,T$。采用 (RX1) 中可取大初值的 $z$，换成初值一的比较解只引起指数小误差。特别，所有 $D$ 边的实际距离相对于 $z$ 额外发散，但仍在 (S2) 中接触。首个额外尺度为 $\log\log t$，它不能并入固定常数。

**常数的确定。** 在 $H$ 上唯一解 $B_P\exp(-B_P^*r_*)=Y$。这是因为 $s\mapsto e^{-s}+\lambda_e s$ 在两端都趋无穷，且 $B_P^*$ 在 $H$ 单射。以这组指数权定义图 Laplace 矩阵 $L$，每边对二次型贡献 $\exp(-B_e\cdot r_*)|x_i-x_j|^2$。于是 $C=\Pi_K L|_K>0$，$q=\Pi_K L r_*$。允许 $K$ 零维。令 $D_A,U_A$ 的列分别为 $d_e,b_e$，$e\in A$。

需要求解
$$
 C k_*+q+U_A\alpha=0,\qquad D_A\alpha=v,\qquad
 \alpha_e=\exp(-B_e\cdot r_*-b_e\cdot k_*-d_e\cdot m_*) .              \tag{Z5}
$$
在 $\alpha\ge0,D_A\alpha=v$ 上极小化
$$
 \sum_{e\in A}\alpha_e(\log\alpha_e-1+B_e\cdot r_*)
              -\tfrac12 (q+U_A\alpha)^T C^{-1}(q+U_A\alpha).
$$
可行集合紧，因为与 $v$ 内积得 $\sum\alpha_e=|v|^2$。极小点在每个坐标严格正，否则向严格可行点移动，零坐标的右导数贡献为负无穷。令 $k_*=-C^{-1}(q+U_A\alpha)$。沿 $\ker D_A$ 的一阶导数为零，给出乘子 $m_*\in T$，即 (Z5)。不需要这个极小点唯一，也不要求其约束 Hessian 正定。

**精确轨道。** 写 $X=zY+v\log z+r+k+m$，取 $r,k,m$ 在所求常数的固定小邻域。最短距此时为 $z+O(1)$，(RX1) 对各乘积初值到首次离开这个邻域成立。以撇表示 $d/dz$。将各项在此邻域内展开。对 $P$ 边，$v,m$ 都不影响边长或方向，
$$
 |X_i-X_j|=z+B_e\cdot r+O(z^{-1}),\qquad
 \frac{K_1(|X_i-X_j|)}{K_1(z)}=e^{-B_e\cdot r}+O(z^{-1}).
$$
方向列的一阶变化是端差 $(r_i+k_i)-(r_j+k_j)$ 在垂直于 $Y_i-Y_j$ 上的投影，除以 $z$，按两端正负嵌回，余项 $O(z^{-2})$。在 $\Pi_K$ 下，平行部分自动消失。沿 $T$ 的分量恒零。

对 $D$ 边，
$$
 |X_i-X_j|=z+(d_e\cdot v)\log z+B_e\cdot r+b_e\cdot k+d_e\cdot m
                  +O(z^{-1}\log^2 z).
$$
其力权为 $z^{-d_e\cdot v}$ 乘以常数项的负指数及相对因子 $1+O(z^{-1}\log^2 z)$，方向列误差 $O(z^{-1}\log z)$。其余点对只贡献指数小量。取 $0<\eta<1$，并要求在 $D\setminus A$ 上 $\eta< d_e\cdot v-1$。得到
$$
 \begin{aligned}
 r' &=B_P e^{-B_P^*r}-Y+O(1/z),\\
 z(k',m')&=\mathcal V(k,m)+O(|r-r_*|+z^{-\eta}),\\
 \mathcal V(k,m)&=(Ck+q,-v)
    +\sum_{e\in A}(b_e,d_e)\exp(-B_e\cdot r_*-b_e\cdot k-d_e\cdot m).
 \end{aligned}
$$
第一行在 $r_*$ 的线性化严格负定，$r(z_0)=r_*$ 时 $|r-r_*|\le M/z$ 有向内边界，取 $M$ 足够大再取 $z_0$ 大即可。后两行由 (Z5) 在 $(k_*,m_*)$ 有零点，线性化为实对称阵
$$
 J=(C\oplus0)-\sum_{e\in A}\alpha_e(b_e,d_e)(b_e,d_e)^* .
$$
取 $\sigma<\eta$ 正且小于所有负特征值绝对值的一半。以 $u=\log z$ 为时间，令 $\xi=(k-k_*,m-m_*)$。在其负谱空间和非负谱空间分别限制 $|\xi_-|,|\xi_+|\le e^{-\sigma u}$。边界上
$$
 \frac{d\xi}{du}=J\xi+O(e^{-2\sigma u}+e^{-\eta u}).
$$
故负谱边界严格向内，非负谱边界严格向外，零特征值也因边界收缩而有严格向外性。

取 $r(z_0)=r_*,\xi_-(z_0)=0$，在整个非负谱闭球选择 $\xi_+(z_0)$ 并用相应中心的乘积场作初值。若非负谱空间为空则已完成。否则若全部初值有限时离开，首次到达非负谱边界的时刻连续依赖初值，因为初值到任何有限时段的场与中心连续依赖，边界严格横截，内向边界不能先触及。用出点的 $\xi_+$ 归一化，得到闭球到其边界的连续收缩，在原边界为恒等，矛盾。因此有一真实初值得到 (Z4)。这是调节有限个初值，并未人为改变原方程的误差项。

#### 接触平衡的可达形状、耗散极值和近最小形状

沿用 (S1)–(S5)，取 $n\ge2$。记 $I(Y)=\sum_i |Y_i|^2$。在 (S2) 中至少有一种平衡赋予正权的单位接触组成 $P$，余下的单位接触组成 $D$。以下用三条已述的动力学判据。

* 全部单位接触可同时取正权时，存在以此形状为极限的真实耗散轨道。
* 若 $D\ne\varnothing$，而在重心零空间内的 $P$ 边等距流形光滑、切空间恰为各边长一阶变化同为零的空间，且 $I$ 在此流形上于 $Y$ 取局部极大，则该形状不可达。允许平坦方向。
* 若 $P$ 的各连通分量可以分别整体平移而使全部 $D$ 边严格伸长，且把一阶伸长要求为至少一的最小范数平移问题满足严格互补，则可用带 $\log z$ 次阶平移的真实轨道实现。这里 $z=\log t-\tfrac12\log\log t+O(1)$ 是 (S1) 的比较尺度。

下文的不可达包括具有 (M5) 所容许误差的轨道。可达只断言存在轨道。特别，不把接触平衡代数条件视作充分条件。

##### 一　任意 $n\ge4$ 都有不可达平衡

**偶数点及一般矩形指标网。** 取 $m,l\ge2$，点为
$$
 Y_{ij}=(i-(m-1)/2)u+(j-(l-1)/2)v,
 \qquad 0\le i< m,\quad 0\le j< l ,
$$
其中 $u,v$ 是夹角 $60^\circ$ 的单位向量。取 $m=2$ 即有所有偶数 $n=ml\ge4$ 的例子。由整数二次型 $a^2+ab+b^2$，单位边恰是两族行列边及每个小菱形的短对角线。只在行列边施加正权。一条长为 $q$ 点的链从端点起第 $k$ 条边取 $k(q-k)/2$。沿各行及列的合力分别给出 $Y_{ij}$ 的两项。将 $u,v$ 夹角微增，行列边长度及 $I$ 不变，所有短对角线都严格伸长。把任一平衡与这个变化方向作内积，左边是 $I/2$ 的导数，右边是权重乘各边长导数之和。因此所有短对角线必零权。

固定行列单位长度时，附近每一小格都是平行四边形，所有点可写成 $a_i+b_j$，其中两条折线分别取重心零，相邻步长一。这个表示由各水平步向量及各竖直步向量唯一决定，给出光滑流形。在线性化中，每个小格对边的变化之差同时垂直于 $u,v$，故仍为零，切空间正是所需的核。此时
$$
 I=l\sum_i|a_i|^2+m\sum_j|b_j|^2 .
$$
由 $\sum |a_i|^2=m^{-1}\sum_{i< i'}|a_i-a_{i'}|^2$ 和折线距离上界，直线时最大，另一族同理。由局部极大判据排除。$m=l=2$ 即四点 $60^\circ$ 菱形，此时沿整个正边等距流形 $I$ 恒为二。角度在 $(60^\circ,120^\circ)$ 的单位菱形全部可达，因为只有四边接触，各取权 $1/2$。所以可达形状集合即使模去平面刚体运动和标号，也未必闭。

**奇数点。** 以原点为共同起点，沿角度 $0^\circ,60^\circ,180^\circ,240^\circ$ 四条射线各放单位步长直链，对向两臂分别长 $p,p$ 和 $q,q$，$p,q\ge1$。共 $n=1+2p+2q$ 点。异臂两点距离平方为 $(i-j)^2+2ij(1-\cos\theta)$，$i,j$ 是离起点的正整数距离。故除臂边外只有两对夹角 $60^\circ$ 的首点接触。长 $L$ 的臂第 $k$ 条边取 $\sum_{j=k}^L j$，给出各点的平衡，原点由对称性平衡。把第二对对向臂一同旋转使两处 $60^\circ$ 夹角增大，$I$ 和臂边长度不变，故另两接触必零权。

正边为树，固定长度后各单位步方向独立，最后减去重心，切空间条件立即成立。在未减重心的表示中原点固定，每臂第 $k$ 点距原点至多 $k$，减去重心又不增二次矩。原构型同时取等，故不可达。把两臂的夹角从 $60^\circ$ 略增，同时保持对向，所得形状的所有接触都严格受力。偶数点网也可这样微增生成向量夹角。因此每个 $n\ge4$ 均有不可达的接触平衡可以用可达形状逼近。

##### 二　至多四点的完整分类

下表忽略刚体运动和标号，列出全部可达形状。直链及多边形边长均按相邻间距一归一。

| 点数 | 可达形状 | $I$ |
|---|---|---|
| 2 | 线段 | $1/2$ |
| 3 | 等边三角形，直链 | $1,\ 2$ |
| 4 | 内角严格介于 $60^\circ$ 与 $120^\circ$ 的菱形 | $2$ |
| 4 | 等边三角形在一顶点沿内角平分线向外反向加一点，新增边长一 | $2+\sqrt3/2$ |
| 4 | 中心加三条互成 $120^\circ$ 的单位臂 | $3$ |
| 4 | 直链 | $5$ |

这里三角形增点的射线指沿该顶点的内角平分线向三角形外反向延长。只有四点 $60^\circ$ 菱形满足平衡而未入表。

**证明。** 任取平衡权重，每个正权分量各自重心为零。两点时只有线段。三点时孤立点和两点分量会有距离小于一，故连通。若正边为路径，沿路径排列的各标量坐标均为正权路径 Laplace 矩阵的特征值一的特征向量。首坐标决定全列，因为每一步可以从方程解出下一点。于是构型共线，单位步不可能折回，必为直链。若为三角形则等边。

四点时两个居中单位线段的端点之间必有小于一的距离。一个孤立点和上段某个三点分量同样不可能。故正权图连通。三条正边时，路径已处理。星形的每个叶子由自身平衡知与星心、原点共线，除非星心即原点。同一直线从星心出发只有两个单位位置，故星心必须在原点，三叶之和为零给出 $120^\circ$。

四条正边时，有四圈必为菱形，因对角两端的公共单位邻点是两单位圆的两个交点。最小距条件限制内角在 $[60^\circ,120^\circ]$，端点已排除。余下的图为三角形带悬边。把共用顶点暂取为原点，两邻点取 $(\sqrt3/2,\pm1/2)$。第四点 $w$ 是单位向量。由悬点平衡，未居中时的重心 $((\sqrt3,0)+w)/4$ 平行于 $w$，最短距限制只许 $w=(-1,0)$。令 $g=(\sqrt3-1)/4$。悬边取权 $1+g$，三角形两腰各取 $1-2g/\sqrt3$，底边取 $g/\sqrt3$，逐点即得平衡。其二次矩 $3-4g^2=2+\sqrt3/2$。五条单位边必为共边的两个等边三角形，即前述短对角线必零的菱形，六条单位边在平面不可能。表内每项在全部单位边上都有严格正权，故均可达。

##### 三　严格极大、冗余约束和非唯一权重同时出现的不可达例

取三角格坐标 $(a,b)\mapsto(a+b/2,\sqrt3 b/2)$。按下列顺序将点编号为 $0$ 至 $10$，然后从平面坐标减去重心 $(9/11,0)$。
$$
 (0,0),(1,0),(0,1),(-1,1),(1,-1),(1,1),
 (2,-2),(2,-1),(2,0),(2,1),(-1,0).
$$
用 $a^2+ab+b^2=1$ 列出单位边。以下每行第二列给出相同顺序的 $11\lambda$。

| 单位边 | $11\lambda$ |
|---|---|
| $(0,1),(0,2),(0,3),(0,4),(0,10)$ | $20,9,11,20,20$ |
| $(1,2),(1,4),(1,5),(1,7),(1,8)$ | $2,4,10,8,12$ |
| $(2,3),(2,5),(3,10),(4,6),(4,7)$ | $9,16,0,13,5$ |
| $(5,8),(5,9),(6,7),(7,8),(8,9)$ | $1,13,9,12,11$ |

将各行代入 (S2) 即核实平衡。点 $10$ 的纵向方程强制 $(3,10)$ 为零权。点 $0$ 至 $9$ 的正边骨架局部刚性且无非刚体的无穷小运动。确从 $(0,1,2)$ 三角形开始，依次以两邻点
$$
 (0,2),\ (0,1),\ (1,2),\ (1,4),\ (4,7),\ (1,5),\ (5,8)
$$
定位 $3,4,5,7,6,8,9$，每次两根单位杆互不平行。全图十九条正边中的十八条在前十点上，秩为 $17$，所以正权可沿非零自应力作双向小变动。

模去整体转动后正边流形只允许点 $10$ 在以 $0$ 为心的单位圆上转动，线性切空间也只有这一方向。前十点未居中时的和为 $(10,0)$，最后一个点记为 $w$。居中二次矩等于常数减去 $(101+20 w_1)/11$。在 $w=(-1,0)$ 沿圆的二阶导数严格负，故满足严格谱条件 (Z1)，整个形状不可达。

##### 四　必零接触可由无界次阶平移实现

外圈取单位正十一边形，外接圆半径 $R=1/(2\sin(\pi/11))$，顶点之一为 $(R,0)$。内圈取四点
$$
 (\pm a,0),\quad (0,\pm b),\qquad a=R-1,\quad b=\sqrt{1-a^2}.
$$
两圈都以原点为心。有 $1+1/\sqrt2< R<1+\sqrt3/2$，下界用 $\sin x< x$ 和 $\pi<22/7$，上界用 $\sin(\pi/11)>\sin(3/11)>3/11-(3/11)^3/6$。故 $1/2< b< a$，内圈只有菱形四边接触。跨圈距离至少 $R-a=1$，等号须同时在同一射线上且内点模为 $a$。因外圈边数为奇，只有 $(R,0)$、$(a,0)$ 这一个跨圈接触。

外圈各边取权 $R^2$，内圈各边取权 $1/2$，即得平衡。对任一平衡把外圈方程求和，左边为零，右边只剩唯一跨圈边的力，所以它必零权。分别给两圈平移速度 $v_o,v_i$，最小化 $(11|v_o|^2+4|v_i|^2)/2$，条件为 $(v_o-v_i)\cdot(1,0)\ge1$。唯一解和乘子为
$$
 v_o=(4/15,0),\qquad v_i=(-11/15,0),\qquad \mu=44/15 .
$$
严格互补成立，因而可达，次阶为这两组速度乘 $\log z$。由 (Z4)–(Z5) 在该轨道上唯一跨圈接触的实际长度为 $z+\log z-\log(44/15)+o(1)$。反之，任何实现此极限的轨道都不可能在去掉 $zY$ 后仅有模平移有界的余项。否则该接触的边权 $K_1(r)/K_1(z)$ 有正下界，违背每个边权聚点都要平衡。在任意 $n\ge33$ 时再加一个以原点为心的单位正 $(n-15)$ 边形即可。其半径至少 $9/\pi>2.8>R+1$，其中 $R<1.8$ 用 $\pi>3.1$ 和 $\sin(3.1/11)>3.1/11-(3.1/11)^3/6$ 即得。新圈平移速度取零，全部判断不变。

##### 五　耗散系数的下端及最小形状的空间分布

令 $\mathcal I_n$ 为全部可达形状的 $I$ 值集合。由 (S1)–(S5) 和直链例，这个集合非空且有限，最大值 $n(n^2-1)/12$ 只在单位直链实现。下端满足
$$
 \boxed{\quad
 \frac{\sqrt3}{4\pi}n^2-\frac n4
       \ \le\ \min\mathcal I_n
       \ \le\ \frac{\sqrt3}{4\pi}n^2+C n .
 \quad}                                                              \tag{SH1}
$$
左界对一切最小距至少一的点集都成立。右界使用全接触严格正权的实际可达形状，对每个 $n$ 成立。两端同样控制只要求 (S2) 所得的最小值。乘上 $\gamma$ 即给 (S3) 的耗散首项系数。

###### 截断 Voronoi 区域的面积和一阶矩

记 $a_0=\sqrt3/2$，$h=1/\sqrt3$。在一个有限的最小距至少一的点集中，取每点 $p$ 的 Voronoi 区与闭圆盘 $\overline B_h(p)$ 的交 $C_p$，这些区域内部不交。它由整盘去掉若干圆缺得到。相距 $d<2h$ 的另一点 $q$ 切去半角
$$
 \alpha=\arccos(d/(2h))\le \pi/6
$$
的圆缺。不同邻点切去的圆缺内部不交。否则有一点到三个中心的距离都小于 $h$，这与三个两两距离至少为一的点到任一点的距离平方和至少为一矛盾，后者由重心公式即得。于是各半角之和至多 $\pi$。单个圆缺面积为 $h^2(\alpha-\sin\alpha\cos\alpha)$，除以 $\alpha$ 后随 $\alpha$ 严增。故
$$
 |C_p|\ge \pi h^2-6h^2(\pi/6-\sqrt3/4)=a_0 .                          \tag{SH2}
$$
等号时且仅当有六个单位邻点在正六边形的六个顶点。

以下控制从区域积分换到点值的损失。记 $U=\bigcup_p C_p$。有
$$
       \int_U |x|^2\,dx-\sum_p |C_p||p|^2\le \frac{a_0}4\#\{p\}.          \tag{SH3}
$$
以 $p$ 为原点，$q-p$ 为正横轴。一个圆缺的横向一阶矩 $m$ 及关于 $p$ 的二次矩 $J$ 为
$$
 m=\frac23 h^3\sin^3\alpha,\qquad
 J=\frac{h^4}2\left[\alpha-\cos^4\alpha
                         \left(\tan\alpha+\frac13\tan^3\alpha\right)\right].
$$
前式沿横坐标积分，后式在 $-\alpha\le\theta\le\alpha$ 上从 $h\cos\alpha/\cos\theta$ 积至 $h$。展开 $|x|^2-|p|^2$，各整盘的一阶矩为零。同一对点互切的两个圆缺沿中心连线的一阶矩反向，扣去这两个圆缺时，交叉项合计给 $2dm$。因此 (SH3) 左端恰等于各点下式的和
$$
 \frac{\pi h^4}2+\sum_{q:\,0<|q-p|<2h}(dm-J),
 \qquad
 \frac{dm-J}{h^4}
   =\frac{\sin\alpha\cos\alpha(1+2\sin^2\alpha)-\alpha}{2}
   =:\varphi(\alpha).
$$
$\varphi(0)=0$，$\varphi'=2\sin^2\alpha(1-2\sin^2\alpha)$ 在 $[0,\pi/6]$ 非减。因此每点的上式至多
$h^4(\pi/2+6\varphi(\pi/6))=\sqrt3/8=a_0/4$，得到 (SH3)。逐对求和保留了 $O(n)$ 误差，逐点以原点距离乘区域直径估计会损失一个 $\sqrt n$ 因子。

###### 带余项的矩下界

置 $R_n=\sqrt{a_0 n/\pi}$，简记 $R=R_n$。只对 $|p|\le R$ 的点构造上述区域，暂时忽略外点，仍记这些区域的并为 $U$。由 (SH2)、(SH3)，
$$
 \begin{aligned}
 &a_0\left(I-\frac{a_0}{2\pi}n^2+\frac n4\right)\\
 &\quad\ge a_0\sum_{|p|>R}(|p|^2-R^2)
      +\sum_{|p|\le R}(R^2-|p|^2)(|C_p|-a_0)
      +\int_{U\triangle B_R(0)}\big|R^2-|x|^2\big|\,dx .
 \end{aligned}                                                        \tag{SH4}
$$
确将 $a_0(nR^2-I)$ 写成盘内正部减外部损失，正部先换成以 $|C_p|$ 为权再减去面积余量。区域上的 $(R^2-|x|^2)$ 积分与加权点值之差由 (SH3) 控制，再用整盘积分 $\pi R^4/2$ 即得。这证明 (SH1) 左界。

###### 达到 $O(n)$ 精度的可达上界

取由两个夹角 $60^\circ$ 的单位向量生成的三角格 $\Lambda$。按到原点距离从小到大排列格点，同一半径内按正六边形对称群的完整轨道逐个加入，每个轨道至多十二点。按完整轨道截止的任一非空前缀点集都取重心零，在每一条平行于单位格向的格线上，所得点构成连续单位链。确实只可能在最后一圈有取舍，链两端受过原点且垂直于该格向的反射配对，该反射属于所用群。故链的中点是原点在该直线上的垂足。

在三个单位格向 $u_1,u_2,u_3$ 上分别施加直链权重的 $2/3$ 倍。每个方向给点 $p$ 的合力是 $(2/3)(u_j\cdot p)u_j$，孤点所在行也满足这个等式。由 $\sum_j u_j u_j^T=3I_2/2$，这给出所有单位接触上的严格正权平衡。

前缀若有 $m$ 点，其最外半径为 $r_*$，则
$$
 r_*=\sqrt{a_0m/\pi}+O(1),\qquad
         I_{\mathrm{in}}=\frac{a_0}{2\pi}m^2+O(m).                      \tag{SH5}
$$
为证之，取以各点为心的同一半开基本平行四边形，面积 $a_0$，半径小于一。并集包含半径 $(r_*-1)_+$ 的开盘，包含于半径 $r_*+1$ 的盘中。比较面积给出首式。与等面积圆盘的对称差在定宽环带上，比较二次矩前可先从 $|x|^2$ 减去 $a_0m/\pi$，环带面积及被积式的上确界都是 $O(1+\sqrt m)$。由每个平行四边形关于自身中心一阶矩为零，区域矩与 $a_0 I_{\mathrm{in}}$ 之差也是 $O(m)$。

任意充分大 $n$，令 $k_0=\lceil2\pi(R_n+4)\rceil$，选最大的不超过 $n-k_0$ 的前缀点数 $m$。则 $k=n-m$ 满足 $k_0\le k\le k_0+11$。再加以原点为心、边长一的正 $k$ 边形。其半径
$$
      r_{\mathrm{out}}=\frac1{2\sin(\pi/k)}
         =\frac{k}{2\pi}+O(k^{-1})=R_n+O(1),\qquad
      r_{\mathrm{out}}\ge R_n+4 .
$$
由基本平行四边形覆盖，$r_*\le R_m+1\le R_n+1$。故内外没有跨层接触。新圈取权 $r_{\mathrm{out}}^2$，全体单位接触仍严格正权。这些点组因而可达。

此处外圈本身的二次矩确为 $O(n^{3/2})$，但它补回了内层少取 $k$ 点的同阶损失。具体地，由 $R_n^2=a_0n/\pi$ 和 $k=O(\sqrt n)$，
$$
 \begin{aligned}
 I&=\frac{a_0}{2\pi}(n-k)^2+k R_n^2+O(n+k R_n)\\
  &=\frac{a_0}{2\pi}n^2+O(n).
 \end{aligned}
$$
扩大常数涵盖有限多个较小 $n$，得到 (SH1) 右界。

##### 六　近下端的圆盘分布与局部三角格

记 $Y^{(n)}$ 为任意最短距至少一的 $n$ 点组，$n\to\infty$，且
$$
                  I(Y^{(n)})=\frac{a_0}{2\pi}n^2+o(n^2).
$$
则 $n^{-1}\sum_p\delta_{p/R_n}$ 弱收敛到单位盘上均匀概率测度。此外，对每个固定 $L>0,\epsilon>0$，除 $o(n)$ 个点 $p$ 外，存在一个转动 $O_p$ 使
$$
 \max\left\{
 \sup_{v\in(Y^{(n)}-p)\cap B_L}\operatorname{dist}(v,O_p\Lambda),\
 \sup_{v\in O_p\Lambda\cap B_L}\operatorname{dist}(v,Y^{(n)}-p)
 \right\}<\epsilon .                                                 \tag{SH6}
$$
若矩误差是 $O(n)$，特别对每一 $n$ 取可达形状中耗散系数最小者，则 (SH6) 的例外点数为 $O_{L,\epsilon}(\sqrt n)$，概率测度在上确界及 Lipschitz 常数都不超过一的测试函数上的误差为 $O(n^{-1/2})$。这里允许不同区域具有不同取向。

**证明。** 用 (SH4)，在半径 $R=R_n$ 的圆两侧宽 $\sigma R$ 以外，每个权 $|R^2-r^2|$ 至少为 $\sigma R^2$，$0<\sigma<1/2$。带内面积为 $O(\sigma n)$，点数为 $O(\sigma n+\sqrt n)$，后者用半径 $1/2$ 的不交圆盘。故先令 $n\to\infty$ 再令 $\sigma\downarrow0$ 得
$$
 \#\{p:|p|>R\}
 +\sum_{|p|\le R}(|C_p|-a_0)
 +|U\triangle B_R(0)|=o(n).
 \tag{SH7}
$$
若矩误差是 $O(n)$，取带宽一即可得右侧 $O(\sqrt n)$。对给定测试函数 $\phi$，在 $C_p$ 内把 $\phi(p/R)$ 换成 $\phi(x/R)$ 每项的积分代价为 $O(1/R)$。由 (SH7) 可先将权 $a_0$ 换成区域面积，再把 $U$ 换成整盘，除以 $n a_0=\pi R^2$ 即得概率测度结论。

对于 (SH6)，先把 (SH7) 的盘外点和 $|C_p|-a_0\ge b$ 的盘内点列为例外，再删去这些点的 $4(L+3)$ 邻域内所有点。由分离装填，对固定 $b>0$ 例外点数仍满足同一量阶。证明 $b$ 取决于 $L,\epsilon$ 并足够小时，剩余点都满足 (SH6)。若否，取 $b\downarrow0$ 的反例，把所考察的点平移到原点。在固定半径 $4(L+3)+3$ 内点数有界，逐点取子列，在稍小的开盘内得到分离的极限点组。每个距原点小于 $4(L+3)$ 的极限点都有六个正六边形位置的单位邻点，这是 (SH2) 的等号判别。确圆缺面积随邻点位置连续，距 $2h$ 处贡献连续变为零，该区域的所有邻点都在所取大盘内。

由原点的六个邻点定出一个三角格取向，任一相邻点的六个方向因共享一条边也都固定。逐边传递得到半径 $L+2$ 内所有格点。具体每个这样的格点可沿两个生成向量及其反向在不超过 $3(L+2)$ 步内到达，途中均在传播区域内。三角格上每点到最近格点不超过 $1/\sqrt3$，所以在半径 $L+1$ 内不可能多出其他点。逐点收敛便与 (SH6) 失败矛盾。这个论证只给出固定盘的局部几何结论，不对全部近邻是否精确接触作要求。

##### 七　充分大点数时高于 $W_{n-1}$ 的全部耗散系数

上端还可确定所有高于 $W_{n-1}$ 的数值及全部实现形状。记 $W_n=n(n^2-1)/12$，$T_m=m(m+1)/2$，$h_0=\sqrt3/2$。对一切充分大的 $n$，有
$$
 \max(\mathcal I_n\setminus\{W_n\})=
 \begin{cases}
 W_{n-1}+1,& n=2m+2,\\
 W_{n-1}+h_0^2+2h_0g+ng^2+
       4T_m(\sqrt{1/4+g^2}-1/2),& n=2m+3,
 \end{cases}                                                        \tag{SH8}
$$
其中奇数情形的 $g$ 是
$$
                  ng+2T_m g/\sqrt{1/4+g^2}+h_0=0                       \tag{SH9}
$$
的唯一根。奇数情形第二值为 $W_{n-1}+3/4-O(n^{-2})$。每一种情形模刚体运动和标号只有一个实现形状。奇数时只有最大值及第二值超过 $W_{n-1}$，偶数时还有一个第三值，等于 $W_{n-1}+1-1/(4n)+O(n^{-3})$，也由唯一形状实现。下文给出其精确定义。这里“充分大”不附有效门槛。此结论对全部满足 (S2) 的形状也成立。

###### 两个实现形状

偶数时，原点引出三条单位步直臂，长度分别为 $m,m,1$，方向为
$$
 (\pm\sqrt{1-b^2},-b),\quad (0,1),\qquad b=1/(2T_m).
$$
重心为零，各臂间夹角大于 $60^\circ$。按第一节给直臂正权即得全接触严格正平衡。直接相加得二次矩 $W_{n-1}+1$。

奇数时，(SH9) 左端严格递增，根满足 $-h_0/n< g<0$，再代入得 $g=O(n^{-2})$。令
$$
 A=(-1/2,g),\quad B=(1/2,g),\quad p=(0,g+h_0),\quad r=|A|=|B|.
$$
取点 $p$ 及 $A_j=(1+j/r)A,\ B_j=(1+j/r)B$，$0\le j\le m$。重心由 (SH9) 为零。接触只有等边三角形 $A,B,p$ 和从 $A,B$ 背向原点延长的两条直臂的相邻边。确两臂的横向距离从一开始严格增大，$j\ge1$ 时各点横坐标绝对值至少 $1/2+1/(2r)>1$。臂边 $j-1,j$ 取权 $\sum_{k=j}^m(r+k)$。两条通向 $p$ 的边各取 $\beta=(g+h_0)/(2h_0)$，边 $AB$ 取 $(m+1+T_m/r-\beta)/2$。均严格正，(SH9) 给出 $A,B$ 的纵向平衡，其他方程直接成立。累加二次矩得 (SH8)。二者都可由真实轨道实现。

###### 接近直链上界时的删点

以下排除更大的非直链值，并处理等号。沿任意 $n\to\infty$ 的序列，设 $Y$ 满足 (S2)，不是直链，且 $I(Y)>W_{n-1}$。取任一平衡权重，只保留正权边，记图为 $G$。此图连通，否则各分量各自重心零，按分量点数 $n_i$ 有 $I\le\sum_i W_{n_i}\le W_{n-1}$，最后一步由 $W_j-W_{j-1}=j(j-1)/4$ 递增。下文 $I_{\rm c}(H)$ 指图 $H$ 的顶点按自身重心居中后的二次矩。

先给任一连通单位边图 $H$ 的几何事实。设 $N=\#H$，则 $I_{\rm c}(H)\le W_N$。确取任一生成树，树距至少 $k$ 的无序对数至多为 $(N-k)(N-k+1)/2$，$1\le k\le N$。在删叶归纳中，从被删叶子出发若存在距离至少 $k$ 的点，则至少还有 $k-1$ 个距离小于 $k$ 的点，故增加至多 $N-k$ 对。每个阈值的右侧恰为路径上的计数。利用
$$
 N I_{\rm c}(H)=\sum_{i< j}|Y_i-Y_j|^2
$$
和欧氏距离不超过树距即得上界。进一步，若 $I_{\rm c}(H)/W_N\to1$，则欧氏直径为 $N-o(N)$。否则若直径至多 $(1-c)N$，可把树距上界与该值取较小者。仅计路径上距离至少 $(1-c/2)N$ 的点对，这一截断就会使二次矩上界减少至少 $c' N^3$。

连接欧氏直径端点的一条图最短路记为 $v_1,\ldots,v_J$，从首端到末端的单位方向为 $u$。则 $J=N-o(N)$，且
$$
               v_j=\bar v_H+(j-(J+1)/2)u+o(N)                         \tag{SH10}
$$
一致成立。这里兼以顶点代表平面位置，$\bar v_H$ 是全图 $H$ 的重心。确路径各单位步与 $u$ 的差的平方和为 $2(J-1-\operatorname{diam}H)=o(N)$，其中直径取欧氏意义。逐段相加用 Cauchy 不等式，再用路外只有 $o(N)$ 个点且全图直径至多 $N$。

再记一条平衡特有的直线性。若 $G$ 中一个连通点群 $C$ 只有一条边 $iv$ 通向外界，且 $C$ 和 $v$ 在过原点的同一开半平面内，则 $C\cup\{v\}$ 共线。取该半平面的正投影坐标 $a_j>0$。记 $L_C$ 为 $C$ 内的带权图 Laplace 矩阵，$e_i$ 是第 $i$ 个坐标向量。则
$$
 M=L_C+\lambda_{iv} e_i e_i^T-I,\qquad M a=\lambda_{iv} a_v e_i .
$$
对任意实向量 $w$，展开平方有
$$
 w^T M w=\sum_{jk\subset C}\lambda_{jk}a_j a_k
                 (w_j/a_j-w_k/a_k)^2+\lambda_{iv}a_v w_i^2/a_i .
$$
右端正定。取垂直于 $v$ 位置向量的坐标，所得向量被 $M$ 消去，故在 $C$ 上全零。连通的单位边共线图只能是一路径。

将上述事实用于两种图 $H$，即 $G$ 本身，或从 $G$ 删去一个模为 $o(n)$ 的点后仍连通的图。均只在 $I_{\rm c}(H)/W_N\to1$ 时使用。若 $H$ 的每个非割点距原点至少 $\eta n$，其中 $0<\eta<1/4$ 固定，则 $H$ 必是一条路径。证明如下。

在 (SH10) 的最短路上没有弦，且 $\bar v_H=o(n)$。路外每个连通分量的点数至多 $N-J=o(n)$。每个这样的分量都含一个 $H$ 的非割点，因为可将该分量的一棵生成树只用一条边接到主路上，对其余各分量同样操作，此树在该分量内有叶子。分量中各点及它在主路上所接的顶点彼此距离均为 $o(n)$。所以在 $|j-(J+1)/2|\le\eta n/2$ 的中央段没有路外接点，也没有路外分量连接中央段两侧。若删过一点，该点在原图中的邻点全都在中央段离中间指标 $o(n)$ 的位置。取离中间指标约 $\eta n/4$ 的左右各一个路上顶点。分别看该顶点外侧的全部点及相应路外分量。在原图 $G$ 中，它们各只通过一条边接到所取顶点，又由 (SH10) 及路外分量大小，沿 $u$ 的投影同号且严格离零。由上段直线性，两侧各是直链。与中央段接合后，$H$ 便是一路径。

取 $H=G$。因正权路径平衡必为直链，上述结论说明 $G$ 的非割点中模最小者 $p$ 满足 $|p|=o(n)$，否则可取违背结论的子列。删掉它，置 $H=G\setminus\{p\}$，则
$$
 I_{\rm c}(H)=I(Y)-\frac n{n-1}|p|^2\ge W_{n-1}-o(n^2).
$$
$H$ 不可能有模为 $o(n)$ 的非割点子列。否则再删该点，居中二次矩仍至少为 $W_{n-1}-o(n^2)$，超过 $W_{n-2}$。故某个固定 $\eta>0$ 满足上一段的条件，$H$ 是一路径。

###### 删点只能是中间的悬点或三角形顶点

写路径 $H$ 为 $v_1,\ldots,v_N$，单位步 $u_j=v_{j+1}-v_j$，$N=n-1$。有
$$
 W_N-I_{\rm c}(H)=\frac1N\sum_{1\le a< b\le N-1} a(N-b)|u_a-u_b|^2
             =o(n^2).                                                 \tag{SH11}
$$
这是对每个子路径将步数平方减去位移平方，再按步对求和。中央一半的步之间两两差的平方和因此为 $o(n)$，即它们与均值的偏差平方和为 $o(1)$。故这些步方向一致趋近同一个单位方向。又由 (SH10) 或对整条路径作同样的首尾估计，$p$ 的所有邻点均在中央一半。在此段内隔三步以上的两个点，沿共同方向投影差大于二，不可能都是 $p$ 的邻点。隔两步的两个点相距 $2-o(1)$，若都接 $p$，则 $p$ 和中间那个点都距二者中点 $o(1)$，与最短距一矛盾。因此 $p$ 在正边图中只有一个邻点或恰有相邻的两个邻点。

若 $p$ 为悬点，公共顶点 $v$ 上引出三条臂。由每条臂末端向内用 (S2) 递推，整条臂和 $v$ 都在经过原点的同一条直线上。若 $v\ne0$，三条臂都共线，与三个不同单位邻点矛盾。故 $v=0$。设两条长臂的长度为 $a,b$。由重心零得 $|T_a-T_b|\le1$，两臂长度都趋于无穷，只能 $a=b$。这给出偶数情形唯一的三臂形状。

若 $p$ 接相邻点 $A,B$，取横轴沿 $B-A$，纵向指向 $p$，仍以重心为原点。写
$$
 A=(c-1/2,g),\quad B=(c+1/2,g),\quad p=(c,g+h_0).
$$
从 $A$ 向左、从 $B$ 向右的路径尾长分别为 $a,b$，$a+b+3=n$。从末端向内递推，左尾为 $A-j u$，右尾为 $B+j v$，其中 $u,v$ 是单位向量且 $A$ 平行于 $u$、$B$ 平行于 $v$，允许根点为零。由 (SH11)，$u,v$ 均趋于横轴正向。$p$ 的正权平衡给
$$
          |c|\le (g+h_0)/(2h_0).
$$
又 $g=o(1)|c-1/2|$，故 $|c|\le1/2+o(1)$ 且 $g=o(1)$。由重心公式
$$
                    (nc+(b-a)/2,\,ng+h_0)=T_a u-T_b v .
$$
因 $A,B$ 的指标在中间指标加 $o(n)$ 内，$a-b=o(n)$。投影到 $(u+v)/|u+v|$，两单位向量在该方向有相同投影 $1-o(1)$，得 $c+o(1)=(a-b)(n-2)(1-o(1))/(2n)$。所以最终 $|a-b|\le1$。若 $a=b$ 则 $c=o(1)$，若 $a=b+1$ 则 $c=1/2+o(1)$，另一种差一情形可反射。

还要排除臂沿向心方向走出的可能。写 $A=-s u,\ B=t v$，此处 $s,t$ 为有符号实数。$a=b$ 时已经有 $s,t>0$。设 $a=b+1$，此时 $t\to1$，$s\to0$。若 $s=0$，由重心零有
$$
             T_a=|T_{b+1}(1,0)+(1/2,h_0)|,
$$
右端严格在相邻两整数之间，不可能。若 $s\ne0$，记 $D=n+T_a/s+T_b/t$。重心方程给
$$
                Dg=-h_0,\qquad 2Dc=a-b+T_a/s-T_b/t .
$$
再由 $p$ 的平衡，$\lambda_{pB}=(1+g/h_0)/2-c=(n-2+2T_b/t)/(2D)>0$，故 $D>0$。若 $s<0$，因 $s\to0$ 而 $a,b$ 同阶，必有 $D<0$，矛盾。故最终两臂都背向原点。

给定 $a,b$，现在重心方程恰是下列严格凸函数在 $(c,g)$ 的驻点条件
$$
 \mathscr F(c,g)=n(c^2+g^2)+(b-a)c+2h_0g
             +2T_a\sqrt{(c-1/2)^2+g^2}
             +2T_b\sqrt{(c+1/2)^2+g^2}.
$$
该函数加上只与 $a,b$ 有关的常数就是二次矩，按两尾的各半径为 $|A|+j,|B|+j$ 展开即可。若 $a=b=m$，对称性和唯一性给 $c=0$ 及 (SH9)，即所列的奇数形状。若 $a=b+1$，严格最小值小于在 $(1/2,0)$ 的值，因实际构型的 $A\ne0$。在该比较点，除 $p$ 外的半径平方和恰为两列 $1^2,\ldots,a^2$ 加一个零，$|p|^2=1$。因此这类形状的二次矩严格小于 $W_{n-1}+1$。偶数时只有三臂取第二值。

###### 偶数时的第三值

设 $n=2m+2,\ a=m,\ b=m-1$。取刚才的严格凸函数 $\mathscr F$ 的唯一极小点 $(c,g)$。第三值的精确式为
$$
                W_{n-1}+1+\mathscr F(c,g)-\mathscr F(1/2,0).
 \tag{SH12}
$$
要证它确实可达，令 $q=1/2-c$，在 $0< q<1$ 中记
$r_A=\sqrt{q^2+g^2}$，$r_B=\sqrt{(1-q)^2+g^2}$。驻点方程为
$$
 \begin{aligned}
 0&=n(1/2-q)-1/2-T_m q/r_A+T_{m-1}(1-q)/r_B,\\
 0&=(n+T_m/r_A+T_{m-1}/r_B)g+h_0.
 \end{aligned}
$$
置 $q=x/n,\ g=y/n^3$。当 $(x,y)$ 在 $(1/2,-4h_0)$ 的小邻域，两式右端关于 $1/n,x,y$ 光滑延至 $1/n=0$，分别为
$$
                    1/2-x+O(n^{-2}),\qquad h_0+y/(8x)+O(n^{-1}).
$$
确有 $T_m-T_{m-1}=m$，且两个水平比值分别为 $1+O(n^{-4}),1+O(n^{-6})$。由隐函数定理得到驻点，$x=1/2+O(n^{-2})$，$y=-4h_0+O(1/n)$，所以这就是所取极小点。代入
$$
 \mathscr F(c,g)-\mathscr F(1/2,0)
 =-q+nq^2+2h_0g+ng^2
       +2T_m(r_A-q)+2T_{m-1}(r_B-1+q)
$$
即得 $-1/(4n)+O(n^{-3})$。

按 $A,B,p$ 及背向原点的两尾构造点组。驻点方程恰好给出重心零。两尾的向外单位步横分量绝对值都趋于一，所以除三角形及尾部相邻点外无其他单位接触，其他距离均大于一。尾边分别按 $r_A+j$、$r_B+j$ 从末端累加取权，通向 $p$ 的两边取
$$
 \lambda_{pA}=(1+g/h_0)/2+c,\qquad \lambda_{pB}=(1+g/h_0)/2-c.
$$
二者为正。再取
$$
 \lambda_{AB}=(m+1+T_m/r_A)q-\lambda_{pA}/2>0 .
$$
于是 $p$ 的方程及 $A$ 的横向方程成立。由驻点方程，
$g(m+1+T_m/r_A)=-h_0\lambda_{pA}$，正是 $A$ 的纵向平衡。总和为零给出 $B$ 的方程。全部接触严格受力，故可达。

以上论证对任意趋于无穷的点数序列成立。若 (SH8)、(SH12) 或高于 $W_{n-1}$ 的形状分类有任意大反例，取其序列，逐项适用前述删点与驻点论证即矛盾。

###### 与其余数值的渐近间隙

还能给出其余形状的最优二阶上界。对全体可达形状，或全体接触平衡形状，均有
$$
              \max\{I(Y): I(Y)\le W_{n-1}\}= W_{n-2}+o(n^2).          \tag{SH13}
$$
所以剔除奇数时的前两值、偶数时的前三值，下一值与所剔除的最小值之间的间距渐近于 $n^2/4$。相比之下，偶数时第二值与第三值之差渐近于 $1/(4n)$。

**上界。** 固定 $\epsilon>0$，反设沿一列点数趋于无穷有
$$
                  W_{n-2}+\epsilon n^2\le I(Y)\le W_{n-1}.
$$
正权图若不连通，则分量点数只能是 $n-1$ 和一，否则分量上界之和至多 $W_{n-2}+W_2$。$n-1$ 点的分量由已证第二值上界只能是直链，孤点在原点会与单位直链有小于一的距离。故正权图 $G$ 连通。仍有 $I/W_n\to1$，且不可能是直链。

上面的删点论证给出非割点 $p$，$|p|=o(n)$。对任何这样的点，删去后图 $H$ 不再有模为 $o(n)$ 的非割点子列。否则再删一点，居中二次矩仍至少 $W_{n-2}+\epsilon n^2-o(n^2)$，与连通图上界矛盾。因此 $H$ 仍是一条路径，而且对任意一次这样的删除都成立。这里没有用 (SH11) 的小量。

路径 $v_1,\ldots,v_{n-1}$ 从一端排列，$p$ 的所有邻点的指标均为 $n/2+o(n)$。事实上 (SH10) 的直径端点最短路在此路径中占去 $n-o(n)$ 个顶点，余下两端位移至多 $o(n)$。记 $p$ 最先、最后接入的下标为 $j,k$。若 $k\ge j+2$，则删 $v_{j+1}$ 后仍连通，因为 $p$ 联通两侧，且 $|v_{j+1}|=o(n)$。故所得图也必须是路径。若 $k\ge j+3$，顶点 $v_k$ 仍至少三度，不可能。

若 $k=j+2$，则 $p,w=v_{j+1}$ 是 $A=v_j$ 和 $B=v_k$ 共同的两个单位邻点。在以 $AB$ 为横轴方向的坐标中，$p,w$ 相对 $AB$ 中点的纵坐标为 $\pm b$，$b\ge1/2$。二者除 $A,B$ 外至多互为邻点。将它们的平衡方程相减后取纵向投影，得
$$
          2b=b(\lambda_{pA}+\lambda_{pB}+\lambda_{wA}+\lambda_{wB})
                     +4b\lambda_{pw}.
$$
因此通向这两点的权均有界。另一方面将左侧整条尾臂连同 $A$ 的方程求和。左端为 $(a+1)A-T_a u$，这里 $a=j-1\sim n/2$，$u$ 为末端向内的单位步，仍由逐点递推知整条左臂共线。由于 $|A|=o(n)$，此和的模与 $n^2/8$ 渐近相等。右端只有 $Ap,Aw$ 两边，矛盾。

于是只余悬点或三角形。悬点论证原样成立。三角形时也能得到 $u,v$ 趋于横轴正向。确有 $\lambda_{pA}+\lambda_{pB}=(g+h_0)/h_0=o(n)$。将两侧直臂分别连同根点求和，得
$$
 \begin{aligned}
 (a+1)A-T_a u&=-\lambda_{AB}(1,0)+\lambda_{pA}(-1/2,-h_0),\\
 (b+1)B+T_b v&= \lambda_{AB}(1,0)+\lambda_{pB}(1/2,-h_0).
 \end{aligned}
$$
两根点模为 $o(n)$，且 $T_a,T_b\sim n^2/8$，故由 $\lambda_{AB}>0$ 得所需方向。现在从 $|c|\le(g+h_0)/(2h_0)$ 以后的全部证明都适用，三角形的值也只能是已经列出的高于 $W_{n-1}$ 的数值，矛盾。

**下界。** 奇数 $n=2m+3$，取原点沿两对垂直坐标轴的四条直臂，长度 $m,m,1,1$，对向臂等长。只有直臂接触，均可赋正权，矩为 $W_{n-2}+2$。偶数 $n=2m+4$，取横轴上的居中 $n-2$ 点单位直链，另加 $(0,\pm h_0)$。两新增点各连到 $(\pm1/2,0)$，四条斜边各取权 $1/2$。原直链的中央边权减去 $1/2$，其余权不变。全部接触仍取正权，逐点平衡，矩为 $W_{n-2}+3/2$。这两类均可达，完成 (SH13)。

