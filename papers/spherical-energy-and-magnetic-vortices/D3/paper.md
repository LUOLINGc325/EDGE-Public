# D3　小角晶界的条带构造与锐系数

从 RU1 的参数和量词开始。RC 将点组变成局部弹性下界，RL 处理合并，RD 处理陡反幂，RS 给出首项。

几何插值回查 D2 的 DC1，通用分支使用 D1 的平面输入。量子化条件改变后的结果见 D4。

## 小角条带的显式上界与单个位错的环域常数

### RU1　所得结论与适用范围

按 [OK] 定义 2.2 和式 (2.3) 计**有序对**，格距为一，$b=\sqrt3/2$。设 $A$ 是下侧晶格的转动，上侧为 $R_\theta A$，法向 $n$ 指向上侧，$0<\theta\ll1$。设
$$
 h_A(v)=\inf\Big\{\sum_{d}a_d:\ \sum_d a_d d=v,\ a_d\ge0,\
                  d\in A\Lambda,\ |d|=1\Big\}.
$$
它的单位球是六个最短格向量的凸包。若 $\varphi\in[0,\pi/6]$ 是 $n$ 到最近最短向量的夹角，则
$$
 h_A(n)=\frac{\cos(\pi/6-\varphi)}{\cos(\pi/6)}.
$$

**固定剖面。** 对 [OK] (2.1) 中每个 $p>3$ 的非零剖面 $f$，有
$$
 G_f(A,R_\theta A,n)\ \le\
 D_f h_A(n)\,\theta\log(1/\theta)+O_f(\theta),                          \tag{RU1}
$$
其中常数关于 $A,n$ 一致。令各和取遍 $v\in\Lambda\setminus\{0\}$，$r=|v|$，
$$
 \begin{gathered}
 a=\sum r f'(r),\qquad c=\sum r^2 f''(r),\\
 \mu_f=\frac{c+3a}{8b},\qquad K_f=\frac{c-a}{4b},\qquad
 D_f=\frac{\mu_f K_f}{2\pi(\mu_f+K_f)}.
 \end{gathered}                                                        \tag{RU2}
$$
此上界只用条带的定义及具体试探网。$3< p\le4$ 的长尾也直接估计，见 RU5。若 $\theta<0$，交换两侧并反向法向，取 $|\theta|$ 得同一上界，替换 $h$ 的误差吸收进余项。

**D2 卷的实际密度。** 采用D2 卷 ST 所列前提，对每个固定 $-2< s<\infty$，
$$
 \limsup_{\theta\downarrow0}\ \sup_{A,n}
 \left\{\frac{\gamma_s(A,R_\theta A,n)}{\theta\log(1/\theta)}
            -D_s h_A(n)\right\}\le0,                                  \tag{RU3}
$$
其中 $Z_\Lambda$ 按距离的幂取参数，
$$
 D_s=
 \begin{cases}
 \displaystyle\frac{s(s^2-4)Z_\Lambda(s)}{8\pi b(3s+2)},&s>2,\\[4pt]
 1/(4b^2),&s=2,\\[2pt]
 \displaystyle\frac{\operatorname{sgn}(s)s(s-2)Z_\Lambda(s)}{16\pi b},
                                      &-2< s<2,\ s\ne0,\\[4pt]
 1/(8\pi b),&s=0.
 \end{cases}                                                           \tag{RU4}
$$
特别地，库仑的上界系数为 $-Z_\Lambda(1)h_A(n)/(16\pi b)$。对 [OK] 的裸幂条带 $s>3$，(RU1) 直接给 (RU4) 第一支与 $O_s(\theta)$ 余项。对实际密度只用相对比较时，余项为上界意义的 $o_s(\theta\log(1/\theta))$。

(RU2) 对单一环域的线性化问题是精确首系数。下文还给出实际离散试探网的双向费用计算。匹配的下界另见 RC、RL、RS。单凭上界不能推出极限存在。

### RU2　有序行能的二阶响应

固定剖面后，任意固定 $q>0$ 上有 $|f^{(j)}(r)|\le C_{j,q}(1+r)^{-p-j}$，$r\ge q$。由高斯混合求导，将多项式因子吸收到一半指数，余下用 (2.1)。在仿射格 $B\Lambda$ 上，带压行和恰为
$$
 W_f(B)=\sum_{v\ne0}(f(|Bv|)-f(|v|))-\tfrac a2(\det B-1)
$$
（此处 $\det B>0$）。左乘旋转不改变其值，即 $W_f(RB)=W_f(B)$。对称矩阵 $E$ 处令 $B=I+E$，以 $u=v/r$ 记方向，二阶项为
$$
 \tfrac12\sum\left\{rf'(r)|Eu|^2+
       (r^2 f''(r)-rf'(r))(u\cdot Eu)^2\right\}-\tfrac a2\det E.
$$
一次项因压力消失。按六重旋转平均，两项中的角因子分别为 $|E|^2/2$ 和 $((\operatorname{tr} E)^2+2|E|^2)/8$。用极分解及三阶导数可求和，得
$$
 W_f(I+M)= b Q_f(M)+O_f(|M|^3),\qquad
 Q_f(M)=\mu_f|\operatorname{dev}\operatorname{sym}M|^2+
                   \tfrac{K_f}{2}(\operatorname{tr}M)^2,                \tag{RU5}
$$
其中 $\operatorname{dev} E=E-(\operatorname{tr} E)I/2$。任意转过的参考格有相同二阶式。$Q_f$ 是每单位面积的费用。

**归一复算。** [OK] §2.1、式 (2.3)、定义 2.2 依次给 $P_f=-a/(2b)$、每根遍历全部其他点、条带行和除以长度。故每条无向边出现两次。代 $B=(1+h)I$ 直接得 $W_f(B)=(c-a)h^2/2+O(h^3)=2bK_f h^2+O(h^3)$。代 $B=\operatorname{diag}(e^h,e^{-h})$，有 $|Bu|^2=1+2h\cos 2\phi+2h^2+O(h^3)$，六重平均后得 $W_f(B)=(c+3a)h^2/4+O(h^3)=2b\mu_f h^2+O(h^3)$。从行和换到面积积分只除以 $b$。若另用无序对，$Q_f$ 及 $D_f$ 均须减半。

两模量严格为正可直接验证。记 $\Theta(v)=\sum_{z\in\Lambda}e^{-v|z|^2}$。对单高斯 $e^{-vr^2}$，
$$
 \mu(v)=\frac{v^2\Theta''(v)+2v\Theta'(v)}{2b},\qquad
 K(v)=\frac{v^2\Theta''(v)}{b}.
$$
$v\ge2$ 时第一式分子逐项非负且有正项。$v<2$ 时用三角格 Poisson 公式
$\Theta(v)=\pi\Theta(u)/(bv)$，$u=\pi^2/(b^2v)>2$，该分子等于
$\pi(u^2\Theta''(u)+2u\Theta'(u))/(bv)>0$。第二式逐项为正。积分交换由上述衰减界及高斯导数的绝对主控保证。

### RU3　单环域的最优对数系数

暂记 $\mu=\mu_f$，$K=K_f$，$\tau=K/(K+\mu)$，$J$ 为正向四分之一转。对单位向量 $d$，在以 $d,Jd$ 为轴的极坐标 $(r,\phi)$，令
$$
 U_d(r,\phi)=\frac1{2\pi}\left[
       d\left(\phi+\tfrac\tau2\sin2\phi\right)
       +Jd\left((\tau-1)\log(r/\ell)-\tfrac\tau2\cos2\phi\right)\right]. \tag{RU6}
$$
$\ell>0$ 只改变平移常数。绕一圈增加 $d$。在极坐标正交标架中，$\operatorname{sym}DU_d$ 的两对角元均为 $(\tau-1)\sin\phi/(2\pi r)$，非对角元为 $\tau\cos\phi/(2\pi r)$。于是
$$
 \int_{r_0< r< R} Q_f(DU_d)\,dx
 =\frac{\mu\tau^2+K(1-\tau)^2}{2\pi}\log(R/r_0)
 =D_f\log(R/r_0).
$$
$|D^jU_d|\le C_j r^{-j}$，$j\ge1$。半径比增长时位移本身无须有界。

**环域下界。** 在任意同心圆环 $\mathcal A=\{r_0<|x|< R\}$ 上只要求 $\beta\in L^2(\mathcal A;\mathbb R^{2\times2})$，$\operatorname{Curl}\beta=0$ 逐行按分布成立，Burgers 环量为 $d$。这里以正向切向 $e_\phi$ 计
$$
 B(\rho)=\int_0^{2\pi}\beta(\rho,\phi)e_\phi\,\rho\,d\phi=d
 \quad\text{对几乎处处的 }\rho.
$$
环量可只通过径向平滑平均给定。确实 $B$ 局部可积，对任意紧支光滑径向试验 $\xi(\rho)$，逐行闭性给 $\int \xi'(\rho)B(\rho)\,d\rho=0$，故它几乎处处为常向量。无需假设内外边界迹、割线上的位移或应力平衡。此时
$$
 \int Q_f(\beta)\,dx\ \ge\ D_f\log(R/r_0)-C_f .                         \tag{RU7}
$$
事实上，$y=x\cdot Jd$，令 $\psi=-(\mu\tau/\pi)y\log(r/r_0)$，则
$$
 J^T D^2\psi J=DQ_f(DU_d).
$$
两边在极标架的对角元为 $-(\mu\tau/\pi)\sin\phi/r$，非对角元为 $(\mu\tau/\pi)\cos\phi/r$。把 $\log(r/r_0)$ 换为其光滑函数，令之在两端对数宽度一的邻域内逐渐变平，端点附近恒定，中间保持原值，一、二阶对数导数有共同界。短环可直接增大 $C_f$。所得应力 $\sigma=J^TD^2\psi_{\rm cut}J$ 对称、无散度、近边界为零，满足 $|\sigma|\le C_f/r$，因为常数乘 $y$ 的 Hessian 为零。

为直接检验 $L^2$ 配对，写 $q=J^T\nabla\psi_{\rm cut}$，则 $\sigma=Dq\,J$。$q$ 在两边界附近分别为常向量，两个常向量可不同。取光滑径向向量 $q_0(r)$ 使其在两端分别等于这两个常数。令 $\gamma=\beta-DU_d$。用 $q-q_0$ 作紧支分布试验得 $\int D(q-q_0)J:\gamma=0$。又 $Dq_0 J=-q_0'(r)\otimes e_\phi$，与 $\gamma$ 配对的积分因其环量为零而消失。因此 $\int\sigma:\beta=\int\sigma:DU_d$。用
$$
 Q_f(\beta)\ge \sigma:\beta-
 \frac{|\operatorname{dev}\sigma|^2}{4\mu}
 -\frac{(\operatorname{tr}\sigma)^2}{8K}
$$
并在中间取等式值，两端共损失 $O_f(1)$，即得 (RU7)。一般环量 $B\ne0$ 用 $|B|U_{B/|B|}$，主项及误差均乘 $|B|^2$。该下界只涉及二次型。

### RU4　给定两侧的实际离散试探网

令横向单位向量为 $e$，$Je=n$，坐标 $X=xe+yn$。取中间格 $\mathcal L=R_{\theta/2}A\Lambda$，写 $h=h_{R_{\theta/2}A}$，$\delta=2\sin(\theta/2)$。上下侧标号映射分别为 $F_+(X)=R_{-\theta/2}X$、$F_-(X)=R_{\theta/2}X$，点取标号落入 $\mathcal L$ 的全部原像。故 $F_- - F_+=\delta JX$。所有标号都允许模 $\mathcal L$ 读。

**选取单位跳跃。** 将 $n=\lambda_1d_1+\lambda_2d_2$ 写成相邻两个最短格向量的非负组合，则 $\lambda_1+\lambda_2=h(n)$。置
$$
 \ell=\frac1{\delta h(n)},\qquad
 k_j=\lfloor j\lambda_1/h(n)\rfloor,\qquad
 p_j=k_jd_1+(j-k_j)d_2,\qquad j\in\mathbb Z .
$$
$p_j-j\ell\delta n$ 一致有界，每个 $b_j=p_j-p_{j-1}$ 为单位格向量。即使 $n$ 不在格的有理方向也无需取公周期。对任意格向量 $B$ 有 $h(B)\le |B|^2$，因为最短向量取等，其余非零向量长度至少 $\sqrt3$ 且 $h(B)\le2|B|/\sqrt3$。故在按 $|B|^2$ 逐个计费并给定总通量的模型中，该搭配最省。

**初始接合。** 参考 [OK] R.3 的标号接合，令 $p(x)=p_j$ 于 $[j\ell,(j+1)\ell)$，在 $y>0$ 取
$P(x,y)=\int p(x-yu)\zeta(u)\,du$，其中 $\zeta$ 为支在 $(-1,1)$ 的光滑单位质量非负函数。取光滑 $\chi$ 在 $[0,1/16]$ 为一、$[1/8,\infty)$ 为零，置
$$
 F^{\rm out}(X)=
 \begin{cases}
 F_-(X),&y\le0,\\
 F_+(X)+\chi(y/\ell)(\delta JX-P(x,y)),&y>0 .
 \end{cases}
$$
除 $X_j=j\ell e$ 外，其模格标号光滑。在 $0< y<\ell/8$，修正括号有界。平滑阶跃只在 $|x-j\ell|\le y$ 变化，那里到端点的距离与 $y$ 可比。

**换入最优环场。** 固定足够小的 $\eta>0$，如 $1/100$。在 $r=|X-X_j|<2\eta\ell$ 的割开盘上，外标号可提升为
$$
 F_-(X)-p_j+V_j(\phi),
$$
其中 $\phi$ 从 $e$ 轴正向取一圈，$V_j$ 在右侧上岸等于零，在左侧及下半圈等于 $b_j$，在其间由上式的单个平滑阶跃给出。它及固定阶角导数有界。因而外标号的正向周期正是 $b_j$。内标号取
$$
 F^{\rm in}(X)=F_-(X_j)-p_j+(X-X_j)+U_{b_j}(X-X_j).
$$
(RU6) 中角度相对 $b_j$，在同一割线上选角，取值区间有界。两提升的差为单值函数，在 $\eta\ell\le r\le2\eta\ell$ 上为 $O(1)$，各 $k$ 阶导数为 $O_k(\ell^{-k})$，$k\ge1$。用 $r/\ell$ 的光滑截断插值，内盘沿用内标号，外部不变，得 $F$。

**格原像与填芯。** 在各固定大半径 $r_c$ 的芯盘外取全部 $F(X)=0\bmod\mathcal L$ 的点。记 $r(X)=\min_j|X-X_j|$。对于 $r(X)\ge2r_c$，在半径 $c_*r(X)$ 的盘上可取提升，满足
$$
 |DF-I|\le C/r(X),\qquad |D^kF|\le C_k/r(X)^k\quad(k=2,3)
                                                                        \tag{RU8}
$$
当 $|y|\le\ell$。若 $|y|>\ell$，取 $c_*$ 充分小，盘内是纯转动。以上界在芯盘周围也可用原公式延至 $r\ge r_c/2$，$r_c$ 固定充分大。导数与恒等的差小于 $1/4$，局部提升双 Lipschitz，像包含同心意义下缩小固定倍的标号盘，可用压缩映射求逆。故格原像一致分离，离芯边界固定距离外覆盖一致。芯内以固定小分离极大补点，边界窄环的覆盖可从稍外侧取得。全网具有与角度及标架无关的分离覆盖界。每芯及其固定加厚仅 $O(1)$ 行，各行有界。标号的对数平移不改变这些论断。

### RU5　离散行能到弹性积分的误差

这里只估计 RU4 构造的网。若直接对 [OK] (R5) 的 $O(r^{-2})$ 二阶导数误差求和，会产生与所求主项同阶的未知系数。以下用相反格向量的抵消消去此项。

**邻域与面积。** 以网点 $X$ 为根，写 $r=r(X)\ge2r_c$，$B=(DF(X))^{-1}$。在半径固定小倍 $r$ 的标号盘取逆映射。由 (RU8)，在物理空间中对应格向量 $v\in\mathcal L$ 的相对位置为
$$
 Y_v=Bv+\tfrac12 T[v,v]+O(r^{-3}|v|^3),\qquad |T|\le C r^{-2}.          \tag{RU9}
$$
两方向的窗包含由双 Lipschitz 性给出，半径可统一缩小。纯转动时 $T=0$。Voronoi 面积满足
$$
 |V_X|=b\det B+O(r^{-3}).                                               \tag{RU10}
$$
确实，在近转动格上六个最近向量给出稳定的六条有效平分线，其余向量离胞有正余量，远点由覆盖界排除。面积是这六个邻点的光滑函数，且在置换反演 $Y_v\mapsto-Y_{-v}$ 下不变。在基点 $Bv$ 处，二次扰动 $T[v,v]$ 在此作用下反号，其一阶面积变化为零。余项及扰动平方给 (RU10)。

**尾部比单纯打包多一阶。** 任意中心 $z$ 及 $R\ge1$ 满足
$$
 \sum_{X\in B_R(z)}\big||V_X|-b\big|\le C R.                            \tag{RU11}
$$
胞面积误差支在 $|y|\le C\ell$，由 (RU8)、(RU10) 和芯部有界性，它至多 $C/(1+r(X))$。$R\le\ell$ 时，横向只遇有界多个最近端点分区，在各分区对距端点至多 $2R$ 的点作环层求和，较远者用 $C/R$。$R>\ell$ 时，每个宽 $\ell$ 的分区共 $O(\ell)$，共遇 $O(1+R/\ell)$ 个分区。

用光滑径向截断将 $f$ 分为近部和远部，远部在距离小于 $c_1r$ 处为零，大于 $2c_1r$ 处等于原核，$c_1$ 充分小。对真网远部求和，改为 $b^{-1}$ 倍面积积分。每个尺度 $R\gtrsim r$ 的环层，胞内取值误差由梯度界至多 $C_f R^2 R^{-p-1}$，胞面积误差由 (RU11) 至多 $C_f R R^{-p}$。对仿射格 $B\mathcal L$ 可先按 $(b\det B)^{-1}$ 积分，再改为 $b^{-1}$，额外总误差至多 $C_f r^{-1}r^{2-p}$。于是两网远部之差为 $O_f(r^{1-p})$。这里使用同一物理长度截断，避免硬环边界的计数误差。

**近部。** 近部核及至二阶导数仍有同样幂次衰减。用 (RU9) 在 $Bv$ 展开，梯度与 $T[v,v]$ 相乘的一阶项按 $v,-v$ 恰好消失。三阶位置余量及二次 Taylor 误差之和至多
$$
 C_f(r^{-3}+r^{-4})
 \sum_{0<|v|\le C r}(1+|v|)^{2-p}.
$$
取 $c_1$ 足够小可在成对的标号窗内完成求和，窗外两种近部均为零。结合 (RU10)，得到
$$
 w_X=W_f(B)+O_f\left(r^{1-p}
       +r^{-3}\left[1+\sum_{0<|v|\le C r}(1+|v|)^{2-p}\right]\right).
                                                                        \tag{RU12}
$$
右侧误差在每个最近端点分区内的绝对和为 $O_f(1)$。确实二进环层有 $O(r^2)$ 点，括号为 $O(1+r^{4-p})$，$p=4$ 时取 $O(1+\log r)$。总和收敛恰可用 $p>3$。

**取主项。** 在 $2r_c\le r\le\eta\ell$，有 $B=(I+DU_{b_j})^{-1}$，(RU5) 给
$$
 W_f(B)=b Q_f(DU_{b_j})+O_f(r^{-3}).
$$
把这一主项求和换成面积积分，因胞面积为 $b+O(r^{-1})$、$Q_f=O_f(r^{-2})$、其空间梯度为 $O_f(r^{-3})$，误差每核有界。两圆周的胞截断误差也有界。过渡区 $r\ge\eta\ell$ 且 $|y|\le\ell$ 的每行仿射项为 $O_f(\ell^{-2})$，每分区有 $O(\ell^2)$ 行。更远的仿射项恰为零。故每个宽 $\ell$ 的完整分区按全高求和为
$$
                  D_f\log\ell+O_f(1),                                  \tag{RU13}
$$
且绝对值和至多 $C_f(1+\log\ell)$。这包括各芯和过渡的全部离散费用。

固定 $\theta$ 后取 $W$ 充分大，使 $|y|\ge W/2$ 已为规定纯格。上下截断的误差随 $W\to\infty$ 每分区一致趋零，由 (RU12) 的可求和尾部即得。取 $L\to\infty$、$W/L\to0$，两端残缺分区的归一贡献趋零。[OK] 定义允许这种无公周期的构造。因此条带费用至多 $(D_f\log\ell+O_f(1))/\ell$。由
$\ell^{-1}=\delta h(n)=\theta h_A(n)+O(\theta^2)$ 一致得到 (RU1)。

### RU6　去屏蔽及首系数的计算

对 $s>0$ 取D2 卷 LC1 的 $G_\kappa$。对 $s\le0$ 先取 NG1 的 $g_\kappa+t h$，这里 $h(r)=e^{-r^2}/r^2$。每个固定正截断和正辅助参数满足 RU1 的假设。ST1–3 给出的逐点比较为
$$
 \gamma_s\le(1+e_s(\kappa))\gamma_{s,\kappa},\qquad e_s(\kappa)\to0,
 \qquad \gamma_{s,\kappa}\le\gamma_{s,\kappa,t}\quad(s\le0).
$$
故先固定参数，除以 $\theta\log(1/\theta)$ 后令 $\theta\downarrow0$，再在需要时令 $t\downarrow0$，最后令 $\kappa\downarrow0$。$O_f(\theta)$ 的常数不需关于截断一致。模量对混合测度线性，固定 $\kappa$ 时辅助项的贡献随 $t$ 消失。这一步避免把未屏蔽长程核直接放入无限条带。

令 $z=s/2$，高斯混合密度为 $c_s v^{z-1}$，其中 $s\ne0$ 时 $c_s=\operatorname{sgn}(s)/\Gamma(z)$，$c_0=1/2$。剪切模量用下式计算
$$
 \int_0^\infty (v^2\Theta''+2v\Theta')v^{z-1}\,dv
       = z(z-1)\Gamma(z) Z_\Lambda(2z).
$$
先在 $\Re z>1$ 逐项积分。左端在零附近因 Poisson 公式的 $1/v$ 项抵消而指数小，无穷端亦然，故可解析延拓。$z=1$ 时右端极限为 $\pi/b$，$z=0$ 时为一，分别用 $Z_\Lambda(s)$ 在二的留数 $2\pi/b$ 及 $Z_\Lambda(0)=-1$。因此
$$
 \mu_s=
 \begin{cases}
 \operatorname{sgn}(s)s(s-2)Z_\Lambda(s)/(8b),&s\ne0,2,\\
 \pi/(2b^2),&s=2,\\
 1/(4b),&s=0.
 \end{cases}
$$
体积模量由 $v^2\Theta''(v)\sim2\pi/(bv)$ 得 $K_s=+\infty$ 当 $s\le2$。若 $s>2$，逐项积分给 $K_s=s(s+2)Z_\Lambda(s)/(4b)$。在 (RU2) 中取极限，$K_s=\infty$ 时得到 $D_s=\mu_s/(2\pi)$，一般情形即 (RU4)。$h_A(n)$ 一致有界，故比较可对所有标架及法向一致完成。

### RU7　从试探构造到任意条带的障碍

(RU7) 的下界针对具有单值格标号梯度、给定环量的连续二次能。若要将其用在任意近优离散条带上，仍须从原能量中以首系数精度局部释放二次型，控制缺陷簇的平移与旋转整体作用，证明对数尺度上保留下来的净格通量至少给出 $h_A(n)$。已有的常数倍应变下界在第一步会损失系数。仅用 (RU13) 或单环最优性不能排除其他条带构型降低主阶费用。

### RU8　附加加强，$s>2$ 的实际密度可保留 $O_s(\theta)$

可在 RU5 中进一步消去一阶密度误差。这里仍按 ST 的定义对每个固定 $\kappa>0$ 使用 $f=G_\kappa$，然后令 $\kappa$ 下降。对每个固定 $s>2$，所得结论为
$$
 \gamma_s(A,R_\theta A,n)\le D_s h_A(n)\theta\log(1/\theta)+O_s(\theta).
                                                                        \tag{RU14}
$$
这覆盖 $2< s\le3$，并未改用无截断的条带定义。

在统一分离下界及格距以下把核截成零。固定光滑分解 $f=\sum_R f_R$，$R=1,2,4,\ldots$，每项支于 $cR\le r\le CR$，满足
$|f_R^{(j)}|\le C_{s,j} R^{-s-j}$，这些界对 $\kappa$ 一致，由高斯积分直接得。每个固定 $\kappa$ 还有任意高次衰减，但常数可依赖 $\kappa$。

对每层令 $a_X=|V_X|-b$，
$$
 A_X=\sum_Y f_R(|Y-X|),\qquad T_X=\sum_Y |V_Y| f_R(|Y-X|),
 \qquad Z_R=\sum_{v\in\Lambda}f_R(|v|),\quad
 P_R=-\frac1{2b}\sum_{v\in\Lambda}|v|f_R'(|v|).
$$
自项为零。将该层带压行改写为
$$
 \widetilde w_X=w_X+\frac1b\sum_Y f_R(|Y-X|)(a_Y-a_X)
              =T_X/b-Z_R+a_X(P_R-A_X/b).                               \tag{RU15}
$$
该修正在对称求和中抵消。在定义 2.2 的矩形中只有跨界对留下。对固定 $\kappa,\theta$ 先合层，竖边用快速衰减及分离付 $O_\kappa(W+1)$。跨水平边且差值非零时至少一点在 $|y|\le C\ell$，故距离至少 $W-C\ell$，由快降可计 $o_{\kappa,\theta}(L)$。归一极限不变。

**近芯部分 $r(X)\le C_* R$。** 记 $I_R=\int_{\mathbb R^2} f_R(|x|)\,dx$。对任意有同一覆盖界的网，
$$
 T_X=I_R+O_s(R^{-s}).
$$
确实写 $\pi(z)$ 为最近网点，则 $\pi(z)-z=-\nabla(\operatorname{dist}(z,\text{网})^2/2)$ 几乎处处成立。把 $T_X$ 写成 $f_R(|\pi(z)-X|)$ 的积分，在 $z$ 处 Taylor 展开。一次项分部积分落到核的 Laplacian，平方距离有界，二次余项也由 $CR^2\|D^2 f_R\|_\infty$ 控制。对三角格分别用此式于 $f_R$ 和 $r f'_R$，再作径向分部积分，得
$$
 Z_R=I_R/b+O_s(R^{-s}),\qquad P_R=I_R/b^2+O_s(R^{-s}).
$$
又由 (RU11)，$A_X=I_R/b+O_s(R^{1-s})$。故每个最近端点分区内距该端点至多 $C_*R$ 的全部修正行，其绝对和由 (RU15)、(RU11) 控制为 $O_s(R^{2-s})$。在这些点上也可扣去 $W_{f_R}(B)$，仅在 $r(X)\ge2r_c$ 时扣。其额外绝对和至多
$C_s R^{2-s}(1+\log R)$，因为仿射行的零阶及一阶项消失，二阶导数界为 $C_sR^{2-s}$，再用 (RU8)。

**远芯部分 $r=r(X)>C_*R$。** 取 $C_*$ 足够大，覆盖该层的整邻域能用 (RU9) 标号。记 $G(v)$ 为以根为原点的逆标号提升，$G(0)=0$，$B=DG(0)$。以 $A_B,T_B,a_B$ 记仿射格 $B\mathcal L$ 上的对应量。由 (RU9) 的成对抵消及 (RU10)，
$$
 |A_X-A_B|\le C_s R^{4-s}r^{-3},\qquad
 |a_X-a_B|\le C r^{-3},\qquad |a_X|\le C/r.
$$
加权部分有更好的界
$$
                 |T_X-T_B|\le C_s R^{2-s} r^{-3}.                       \tag{RU16}
$$
先用 (RU10) 在所有相关邻点把胞面积换成 $b\det DG(v)$，代价已在所需界内。余下是下列函数对 $\mathcal L$ 求和再乘 $b$
$$
 q(v)=f_R(|G(v)|)\det DG(v)-f_R(|Bv|)\det B .
$$
在逆图内用核的支撑留下固定倍空边再以零延拓。两项积分相同，由变量替换得到。令 $v=Rz$，$g(z)=G(Rz)/R$，则在固定窗上
$$
 g(z)=Bz+\tfrac R2 D^2G(0)[z,z]+O_{C^3}(R^2 r^{-3}),
 \qquad \left\|\tfrac R2 D^2G(0)[z,z]\right\|_{C^3}=O(Rr^{-2}).
$$
这只用到 (RU8) 的三阶导数界。将 $q(Rz)$ 对 $g-Bz$ 展开，二次向量场扰动的一次项为奇函数，因为 $f_R$ 径向，$Bz$ 奇而二次向量场偶。此项积分和格和都为零。余下函数的 $C^2_z$ 范数至多
$C_s R^{-s}(R^2r^{-3}+R^2r^{-4})$，由缩放核的至四阶导数界即可。回到 $v$ 坐标，二阶导数界再乘 $R^{-2}$。用各格点中心对称的面积 $b$ 基本胞作二阶求积，乘 $O(R^2)$ 个胞，得 (RU16)。

由于在仿射格上修正项为零，故
$$
 \begin{aligned}
 \widetilde w_X-W_{f_R}(B)
 &= (T_X-T_B)/b +(a_X-a_B)(P_R-A_B/b)-a_X(A_X-A_B)/b,\\
 |\widetilde w_X-W_{f_R}(B)|
 &\le C_s\left(R^{2-s}r^{-3}+R^{4-s}r^{-4}\right).
 \end{aligned}
$$
在一个最近端点分区的 $r>C_*R$ 部分求绝对和，至多 $C_s R^{2-s}$。

**合层。** 每分区的总误差至多 $C_s\sum_{R=2^j,\ j\ge0}R^{2-s}(1+\log R)<\infty$，与 $\kappa,\ell$ 无关。被扣去的仿射行正好合为 $W_{G_\kappa}(B)$，其至三阶导数对 $\kappa$ 一致有界。按 RU5 最后两段求积分得到
$$
 \gamma_{s,\kappa}(A,R_\theta A,n)
 \le D_{G_\kappa}h_A(n)\theta\log(1/\theta)+C_s\theta .
$$
边界抵消只在固定 $\kappa$ 取条带极限，未用任何关于 $\kappa$ 一致的矩形误差。用 ST2 的逐点极限与 RU6 的模量极限得到 (RU14)。这里的求和在 $s=2$ 失去可和性，所以不把 (RU14) 自动延至临界和长程区间。

### RU9　库仑及临界的加强，$0< s\le2$ 也有 $O_s(\theta)$ 上界余项

进一步改变 RU4 的标号和芯部点数，可对每个固定 $0< s\le2$ 得到同一式 (RU14)。本节独立于 RU8 的分层估计。条带极限始终先于 $\kappa\downarrow0$。以下 $\delta=2\sin(\theta/2)$、$\ell=1/(\delta h(n))$、$\mathcal L,p_j,b_j,e,n$ 仍按 RU4。为免混淆，低频平滑核记为 $P$，压力加下标记为 $P_f$。

#### 一、把面积误差降到二阶

令 $c=\cos(\theta/2)$，$u_j=p_j\cdot n$，将芯中心改为
$$
 X_j=x_j e,\qquad x_j=\frac{u_{j-1}+u_j}{2\delta}.
$$
因 $b_j\cdot n\in[1/2,1]$，相邻间距在 $[1/(2\delta),1/\delta]$ 内。因 $u_j=j\ell\delta+O(1)$，$x_j=j\ell+O(\ell)$，故单位长度芯数仍趋于 $\ell^{-1}$。取标号
$$
 F(X)=cX+J\nabla H(X),\qquad H_\pm(X)=\mp \delta |X|^2/4 .
$$
纯区取 $H_\pm$ 即为所需标号。势允许加仿射函数，只要标号改变一个格向量。对 $x_j< x< x_{j+1}$，定义
$$
 T_j(X)=\tfrac\delta2 |X|^2+(Jp_j)\cdot X+\frac{u_j^2}{2\delta}.
$$
选择新中心的作用在于
$$
 T_j(xe)=\tfrac\delta2(x-u_j/\delta)^2,\qquad
 T_j(X)-T_{j-1}(X)=Jb_j\cdot(X-X_j).
$$
因 $p_j\cdot e=O(1)$，在相应区间及其固定小倍 $\ell$ 加厚、$|y|\le\ell/8$ 上，有 $|T_j|\le C\ell$、$|\nabla T_j|\le C$。取 RU4 的 $\chi,\zeta$，在 $y>0$ 令
$$
 \begin{aligned}
 w_j(x,y)&=\int {\bf1}_{(x_j,x_{j+1})}(x-yv)\zeta(v)\,dv,\\
 H^{\rm out}&=H_++\chi(y/\ell)\sum_j w_j(x,y)T_j(X).
 \end{aligned}
$$
在 $y\le0$ 取 $H_-$。在接合线的第 $j$ 个开区间附近，右侧修正给出的势为 $H_-+(Jp_j)\cdot X+u_j^2/(2\delta)$，故模格标号光滑。这里用权重平滑各多项式，评估多项式时取原坐标 $X$。

在 $Z=X-X_j$、$0<|Z|<2\eta\ell$ 的割开盘内，沿用 RU4 的小 $\eta$。外势可提升为 $H_-+(Jp_j)\cdot X+u_j^2/(2\delta)$ 加上一个关于 $Z$ 一次齐次的角函数，后一项由零平滑过渡到 $-Jb_j\cdot Z$，正向一圈增加 $-Jb_j\cdot Z$。在 (RU6) 中取 $\tau=1$，记所得场为 $U$，方向为 $b_j$。它为零次齐次，$\operatorname{div} U=0$，故 $-JDU$ 对称且 $DU\, Z=0$。从而
$$
 L(Z)=(-JU(Z))\cdot Z,\qquad \nabla L=-JU .
$$
其一圈增量也为 $-Jb_j\cdot Z$。内势取
$$
 H^{\rm in}=H_-(X_j)+\nabla H_-(X_j)\cdot Z+
                 (Jp_j)\cdot X+u_j^2/(2\delta)+L(Z).
$$
在 $\eta\ell\le |Z|\le2\eta\ell$，两势之差单值，各 $k$ 阶导数为 $O_k(\ell^{1-k})$，含 $k=0$。用径向截断插值两势。于是 (RU8) 及局部逆图仍成立，在纯区仍按纯转动处理。在内环 $DF=cI+DU$，$\operatorname{tr} DU=0$、$\det DU=0$。在其余过渡区 $|D^2H|\le C/\ell$，由 $T_j$ 估计、相邻差在端点为零及权重的尺度直接得到。因此在所有芯外
$$
 |\det DF-1|=|c^2+\det D^2H-1|\le C\ell^{-2}.                          \tag{RU17}
$$
按 RU4 先填固定大芯盘得到预备网 $X^0$。以下将再在各芯的固定加厚内增删有界多个点。

#### 二、每个芯的低频误差有界

按指数 $-2\pi i x\cdot\xi$ 取实径向 Schwartz 核 $P$，$\widehat P$ 在零邻域等于一，支于半径充分小的圆盘，如 $1/4$。写计数测度仍为 $X^0$，令
$\rho^0=P*(X^0-dx/b)$。以 $r$ 为到最近新芯中心的距离。在 $|y|\le C\ell$，
$$
 |\rho^0(X)|\le C(\ell^{-2}+(1+r)^{-3}),                               \tag{RU18}
$$
而在 $|y|>C\ell$ 有任意阶 $C_M(1+|y|)^{-M}$ 界。后者由纯格平滑恒为 $1/b$ 及远尾直接得到。

证明 (RU18) 时允许 $X$ 为任意观测点。芯附近用分离。其余处将 (RU9) 用在平移格 $v\in\mathcal L-F(X)$ 上，近窗外的误差由快降和分离任取高次。对 $P$ 展开，主项是 $\sum P(Bv)$，一次修正是 $\tfrac12\sum\nabla P(Bv)\cdot T[v,v]$，余项 $O(r^{-3})$。两项的 Fourier 支撑均避开非零对偶格向量，因为 $B$ 接近旋转，乘多项式和求导不扩大支撑。由 Poisson 公式，主项恰为 $1/(b\det B)$，一次修正积分为奇函数积分，故为零。用 (RU17) 即得 (RU18)。这一步无需观测点在格原像上。

以 $C_j$ 表示到 $X_j$ 最近的竖直分区。由 (RU18)，$\|\rho^0\|_{L^1(C_j)}\le C$。记 $m_j=\int_{C_j}\rho^0$。可取有界整数 $k_j$ 和 $r_j\in[0,1)$，使 $m_j+k_j=r_j-r_{j-1}$，只须用双向部分和的小数部分作 $r_j$。在每芯附近增加 $k_j$ 点，负数时删去 $-k_j$ 点。因所需数目先有统一界，取充分大的固定修改半径即可由原覆盖找到足够可删点。增加时用充分小的固定分离逐点贪心，原分离控制需避让的点数。不同修改盘互离，覆盖仍有固定界。记新网为 $X^*$，$\rho=P*(X^*-dx/b)$。

令 $P_z=P(\cdot-z)$，并将第 $j$ 盘新增或删除的点以正负号统计为 $\sum_{z\text{ 改于 }j}\pm P_z$。写
$$
 \rho=\sum_j\rho_j,\qquad
 \rho_j={\bf1}_{C_j}\rho^0+\sum_{z\text{ 改于 }j}\pm P_z
                    -r_j P_{X_{j+1}}+r_{j-1}P_{X_j}.
$$
每个 $\rho_j$ 有零积分，$L^1$ 范数有界，关于 $X_j$ 的绝对一阶矩为 $O(\ell)$。距 $X_j$ 超过足够大固定倍的 $\ell$ 时，其尾质量按距离任意次快降。这些结论由前述竖直尾界和 $P$ 的快降得到。特别地 $\int_{C_j}|\rho|\le C$。

#### 三、把低频条带费用写成中性二次型

固定 $0<\kappa<1$，分解
$$
 g(r)=\Gamma(s/2)^{-1}\int_{\kappa^2}^{1}e^{-vr^2}v^{s/2-1}\,dv,\quad
 \Omega=P*P*g,\qquad F_{\rm hi}=G_\kappa-\Omega ,
$$
其中卷积在平面取。令 $I=\int g$。在仿射格 $B\mathcal L$ 上，$\sum_{v\in\mathcal L}\Omega(Bv)=I/(b\det B)$ 当 $B$ 足够接近旋转。故
$$
 Z_\Omega=I/b-\Omega(0),\qquad P_\Omega=I/b^2,\qquad
 W_\Omega(B)=\tfrac I b\big((\det B)^{-1}+\det B-2\big).
$$
这特别给出 $\mu_\Omega=0$。在新网上，$\Omega$ 的带压行为
$$
 w_z^\Omega=(P*u)(z)+I(|V_z|-b)/b^2,\qquad u=g*\rho .
$$

下面核查边界，因为 $I$ 可随 $\kappa\downarrow0$ 发散。记 $D=[0,L)\times[-W,W)$。**固定 $\kappa,\theta$**，$W,L\to\infty$、$W/L\to0$ 时
$$
 \sum_{z\in D} w_z^\Omega=\int_D \rho u+o_{\kappa,\theta}(L).           \tag{RU19}
$$
先把横向上下边界的硬截断换成 $\chi_W(y)$，它在 $|y|\le W/2$ 为一，$|y|\ge W$ 为零，$k=1,2$ 阶导数为 $O(W^{-k})$。因 $\rho$ 及 $u$ 在竖直远端快降、远端胞面积为 $b$，改变为 $o_{\kappa,\theta}(L)$。写 $a(X)={\bf1}_{[0,L)}(x)\chi_W(y)$。将卷积 $P$ 从 $u$ 移到点测度，得到
$$
 \sum_z a(z)(P*u)(z)=\int a(\rho+1/b)u+o_{\kappa,\theta}(L).
$$
竖边的交换误差由分离及 $P$ 的绝对一阶矩和快降给 $O_{\kappa,\theta}(W+1)$。其余误差由 $|\chi_W(y)-\chi_W(y')|\le C|y-y'|/W$ 及 $u$ 每竖线有界的绝对积分给 $O_{\kappa,\theta}(L/W)$。同样将 $g$ 移到截断上得 $\int a u=I\int a \rho+o_{\kappa,\theta}(L)$。最后
$$
 b\int a\rho+\sum_z a(z)(|V_z|-b)
 =\sum_z\int (a(X)-a(z))
           \big(bP(X-z)-{\bf1}_{V_z}(X)\big)\,dX=o_\theta(L).
$$
仍将竖边误差计为 $O_\theta(W+1)$。竖直方向 Taylor 展开的一阶项在 $\chi'_W$ 的支撑处消失，因纯格胞中心对称且 $P$ 偶。二阶项计 $O_\theta(L/W)$，可对 $|y_z|\le2W$ 直接求和，其他点用快降尾。故压力恰好消去背景项，证得 (RU19)。

#### 四、关于 $\kappa$ 一致的结算

低频卷积满足
$$
 |g(r)|\le C_s(1+r)^{-s},\qquad |g'(r)|\le C_s(1+r)^{-s-1}.
$$
因此 $\|u\|_\infty\le C_s$ 一致成立。对距观测点 $O(\ell)$ 的有界多个芯用 $L^1$ 界。对距离 $d$ 更远的芯，利用 $\rho_j$ 的零质量减去核在 $X_j$ 的值，内半盘部分至多 $C_s\ell d^{-s-1}$，其余由快降尾任取高次。沿芯列求和时用 $s>0$。故
$$
 \left|\int_D \rho u\right|\le C_s(1+L/\ell),
$$
从而低频每单位长度至多付 $C_s/\ell$。这里只在 (RU19) 之后使用一致估计。

在统一分离距离以下截掉 $F_{\rm hi}$ 的奇点，所得核在所有 Schwartz 半范数下一致有界。高斯参数 $v\ge1$ 的部分用截平后的快降。$v\le1$ 的部分在 Fourier 端乘 $1-\widehat P^2$，零附近消失，故有任意固定半范数的 $O(e^{-c/v})$ 界。截平不改变所用离散行或模量。于是 RU5 对该高频核的全部行误差一致，正性在该处不需要。其剪切模量为 $\mu_{G_\kappa}$，体积模量一致有界。

内环中 $DF=cI+DU$，逆矩阵的一阶项为 $-DU$，误差为 $O(r^{-2}+\ell^{-2})$。因 $\operatorname{tr}DU=0$，(RU5) 给出主项 $b\mu_{G_\kappa}|\operatorname{sym}DU|^2$，余项每芯可积且一致有界。由 RU3 在 $\tau=1$ 时的直接积分，每芯高频行和为
$$
 \frac{\mu_{G_\kappa}}{2\pi}\log\ell+O_s(1).
$$
改动过的固定芯邻域仍只代价 $O_s(1)$，过渡区的 $O(\ell^2)$ 行各有 $O_s(\ell^{-2})$ 的仿射项。上下尾及端点处理如 RU5。由此
$$
 \gamma_{s,\kappa}(A,R_\theta A,n)
 \le\frac{\mu_{G_\kappa}}{2\pi}h_A(n)\theta\log(1/\theta)+C_s\theta.
$$
此处对固定截断只用了一个显式的线性化无迹的试探主项，未把它当作有限体积模量下的最优值。取 ST2 的逐点极限，$\mu_{G_\kappa}\to\mu_s$，而 $0< s\le2$ 有 $D_s=\mu_s/(2\pi)$，得到 (RU14)。这一论证不能直接取 $s=0$，因为沿无限芯列的绝对求和及单芯的核值界均用到了 $s>0$。

## 由任意无标号粒子到精确的弹性下界

### RC1　条带量词、共同能量账与净平移

仍取 RU1 的格距、法向与有序对规范。本节先固定 [OK] (2.1) 中在原点发散、$p>3$ 的剖面 $f(r)=\int e^{-vr^2}d\tau(v)$，包括下文所需一切固定屏蔽及带芯屏蔽。使用 [O] 的高斯紧接触下界及 [OK] 同一剖面下的条带辅助定理。允许 $A,n$ 随正角 $\theta\to0$ 任意变化，转动坐标使 $n=e_2$。记
$$
 T=\log(1/\theta),\qquad M=\theta TL .
$$
沿任何这样的序列，由 [OK] 定义 2.2、引理 B.6 取同一分离覆盖类 $q,Q$ 内的近极小条带 $X$，使压强补偿总和 $\Sigma_f(X)=L G_f+o(M)$。由 (RU1) 或 [OK] 命题 2.3 它是 $O(M)$。**先固定角度再取条带极限**，可要求 $W,W^{-1}L$ 均大于 $e^{T^2}$，并使 $M\to\infty$。这只是定义中每个尾集仍能取近极小列。外侧 $|y|\ge W/2$ 是上下两无限三角格的相应部分。

采用 [OK] B.4 的两侧周期化，以下明确修正端点的分配。取同一 $Y$，依次为原条带、第一间隙、半转像、第二间隙，纵区间为
$$
 [-W,W),\qquad [W,2W],\qquad(2W,4W],\qquad (4W,5W).
$$
第三段恰是原段在 $y\mapsto3W-y$ 下的像。在领圈内用共同晶格，包括接合水平线。若同时照取该附录所印的 $[W,2W)$ 与 $(2W,4W]$，则 $y=2W$ 未归入任何一段，水平格行可能漏掉 $O(L)$ 个点。不能以边界零面积为由忽略。竖缝仍以固定宽度重新补点。修正后逐行估计见 RD1 的 (RD1)，对固定高斯及 $p>3$ 剖面完全相同，尾和用相应衰减指数，胞面积与仿射行用 RU2、RU5 的局部估计。对 $g_v(r)=e^{-vr^2}$，写 $\mathcal W_v$ 为每周期的有序对压强能，含同一粒子非零周期像。则
$$
 \mathcal W_v(Y)\ge0,\qquad
 \mathcal W_v(Y)=2\Sigma_{g_v}(X)+o_v(M),\qquad
 \int\mathcal W_v(Y)d\tau(v)=2\Sigma_f(X)+o_f(M).                   \tag{RC1}
$$
首式由下文的分解，次式由 B.4 的逐行估计（固定高斯也满足其中所有远尾和局部光滑界），末式只对 $f$ 用 B.4 一次，有限各项分开积分。B.5 的大 $v$ 区间有正质量，故 $S(Y)\le C M$，相应条带 $S\le CM$。这里 $S$ 是所有接触 $0< x< L$ 的三角网边长误差平方和，可计入两侧固定厚度的领圈。Delaunay 网的边、面直径、局部计数及形状比由 $q,Q$ 控制，改动周期接缝只涉及 $O(W)$ 个非平凡边，远离接缝的共圆选择取一致，远出上下带的边长精确为一。这说明从 $Y$ 回推的方向也成立。

#### 单值标架的构造

取正方形 $(0,L)\times(-L/2,L/2)$，其内度亏 $l_i=6-d_i\ne0$ 的顶点有 $N_d\le CS$ 个。事实上若相邻三角形边长均充分接近一，平面角和强制度数六。将边界缩成一点作整数输运，给边界补足相反总荷。对任一边界零、1-Lipschitz 对偶数据用 DC1 第一条插值。DC6 的平面版给
$$
 \left|\sum l_i F_i\right|\le C(S+\sqrt{N_d S}) .
$$
为明确尺度，在这里角和无曲率余项，网距为一，$|z_p+z_q-z_i-z_j|\le C\Delta_e$，每边仿射余项至多 $C\|D^2F\|_{L^2(B_e)}$。DC6 的求和仅用支集固定邻域，零延拓处亦然。故没有从面积产生的常数。有限运输对偶和整数性给出配对线段及通边界线段，总长 $O(M)$。所有端点均在 $|y|\le W/2+C$，通上下边的线段费用至少 $L/3$，而 $M=o(L)$，故只能通左右边。

去掉线段、非六度点、长度误差超过小固定阈值的边的固定宽邻域，以及两个侧壁 $|y|\le 3W/4$ 的固定宽领圈。可以先以单位格方块外覆，再添一层相交网面，使外部紧子集只见近正三角形。所费单位块数 $O(M)$，边界每单位盘内总长度有界。只在两侧壁之间工作，允许 $y$ 无界。剩余每个连通分支内，将每个有向网面仿射送到正向标准单位三角面，沿公共边延拓，记导数为 $F$（下文与插值函数无关）。其旋转部分单值。确实，闭路转角模 $2\pi$ 等于所绕度亏乘 $\pm\pi/3$ 的绕数和，由逐顶点环路相乘即得。闭路对配对两端的绕数相等，对通边界点为零。平移部分只差 $\Lambda$ 中的向量，因为所有局部顶点均取格点值。故 $F$ 按行无旋，闭路环量在 $\Lambda$，可任取各分支的初始六次根。良区内 $|F|$ 有界，$\int\operatorname{dist}^2(F,SO(2))\le CS$，后者逐面成立。

坏区延拓 $F=0$。在开竖带内定义正测度 $\mathfrak m$，计入坏块的单位质量（可取整块面积）、坏区边界长度、$|\operatorname{Curl}F|$ 及每面三边误差平方和按面积均摊。其总质量 $O(M)$，单位盘质量 $O(1)$，支集在 $|y|\le W+C$。可把坏块都用固定半径的闭盘盖在内部，起始半径和及个数 $O(M)$。边界外的球只作阻隔，计费环在内侧。为免球倾出，可将左右墙和碰墙的球按增长引理作处置。所有内部球在无坏区的外圈读到的荷就是 $\operatorname{Curl}F$ 的积分，故为同一参考格中的整数向量。

设末球半径和 $o(L)$，覆盖全部坏区，选 $x_-\in(0,o(L)),x_+\in(L-o(L),L)$ 两条竖线避开其投影，容许再留固定宽度。以远于所有球和带的水平线封闭矩形。只读两线之间的球，外端 $F$ 分别是 $U_- A^{-1}$、$U_+ A^{-1}R_{-\theta}$，其中 $U_\pm$ 是六重旋转。两竖线在纯晶格部分相互抵消，余项 $O(W)$。故以 $h=h_I$ 表示参考格六角范数，
$$
 h\left(\sum B_j\right)
 =h\left((x_+-x_-)(U_- A^{-1}-U_+ A^{-1}R_{-\theta})e_1+O(W)\right)
 \ \ge\ \theta L(h_A(n)-o(1)).                                      \tag{RC2}
$$
若两根相同这是转角的一阶展开，若不同则左端至少 $cL$。无须预定远场标号，也无须假设中间任一晶畴的转角接近远场。

### RC2　给全部收费环共同使用的非负空间能

固定一个 $v>0$，只在这一节与紧随的单环极限使用。记 (LB1) 的辅助函数为 $u$，$H=\widehat u$，余项 $j=g_v-u$。二者 $H,j$ 非负且在各自非零格点有二阶接触（函数值与梯度均为零）。Poisson 求和及按统一伸缩求导得
$$
 Z_v=H(0)/b-u(0),\qquad P_v=H(0)/b^2 .
$$
例如 $\sum_w u(\lambda w)=(b\lambda^2)^{-1}\sum_\xi H(\xi/\lambda)$ 在 $\lambda=1$ 的导数为 $-2H(0)/b$。$P_v>0$ 由高斯一阶导数可知。取有限个互不相交的窄径向频带，分别围绕零与若干最短的非零对偶壳，每带仅含该壳。取实径向光滑紧支乘子 $a_m$，
$$
 \sum |a_m|^2\le H,\quad a_0(0)=\sqrt{H(0)},\quad
 a_m(\lambda_m)=0,\quad a_m'(\lambda_m)=\sqrt{H''(\lambda_m)/2}\quad(m>0) .
$$
这里 $\lambda_m$ 是壳半径。原点附近取平方根，非零二阶导处先除以 $(t-\lambda_m)^2$，再取正平方根乘回 $t-\lambda_m$，以光滑函数截断。二阶导为零的带直接略去。写 $k_m=\mathcal F^{-1}a_m$，以 $\rho_X=\sum_{x_i\in X}\delta_{x_i}-dx/b$ 定义正测度
$$
 d\mathcal E_v(X)
 =\sum_i\sum_{l\ne i} j(x_i-x_l)\,d\delta_{x_i}
    +\sum_m |k_m*\rho_X|^2\,dx .                                    \tag{RC3}
$$
在无限纯晶格上两项均为零，由 Poisson 求和知卷积逐点为零。对周期组 $Y$，将 $g_v$ 拆成 $j+u$，扣自项后 $u$ 的压强能正好是 $\langle\rho_Y,u*\rho_Y\rangle$（每胞），按周期 Parseval 得
$\mathcal W_v(Y)\ge \mathcal E_v(Y;\text{一胞})$，包括零频。这一论证无需胞面积等于粒子数乘 $b$。

对任意两两不交开集 $\Omega_i\subset(0,L)\times\mathbb R$，均有
$$
 \sum_i\mathcal E_v(X;\Omega_i)\le \tfrac12\mathcal W_v(Y)+o_v(M).      \tag{RC4}
$$
事实上在 $[0,L)\times[-W,W)$ 中，将 $X$ 换作周期组 $Y$，距接缝为 $d$ 的点上，任一卷积和任一点的 $j$ 行改变至多 $C_{v,k,N}(1+d)^{-N}$，因输入在到接缝距离减固定常数的盘内相同，核均为 Schwartz，单位盘计数有界。卷积本身一致有界。积分及求和误差至多 $C_{v,k}(W+L)$，其中水平缝更可用宽度 $cW$ 的纯格领圈，误差改善到 $C_{v,k}(W+LW^{-2})$。具体地，在 $|y|<3W/4$ 直接用竖缝距离与 $W/4$ 之小者，在 $3W/4\le |y|\le W$ 比较共同纯格，仍用竖缝距离与 $W/4$ 之小者。半转像同估，$Y$ 余部能非负，$X$ 在 $|y|>W$ 的尾由同一纯格比较可积且为 $O_{v,k}(LW^{-2})$。两半转区域的 $X$ 能相同，边界上半开胞按半转配对（竖缝计数误差 $O(W)$）。于是得 (RC4)，误差只付一次。这里及下文有限频带可随固定 $v$ 任取，绝不对辅助函数作参数可测性的假定。


### RC3　有限能单环的相位与直接格点对

固定 $\lambda>10$，$D=\{1<|z|<\lambda\}$。考虑内半径 $r\to\infty$ 的任意平移 $c+rD$，假定如下。

* 其中面应变平方和、坏区面积与 $\operatorname{Curl}F$ 总变差有统一界。
* 除有界个相对直径 $o(1)$ 的小盘外，环域是 RC1 的良网。每个小盘都代表净荷为零的整团，允许跨内外边界。对不碰小盘的同心圆，环量均为同一个有界非零 $B\in\Lambda$。

写 $F_r(z)=F(c+rz)$。这里采用 [CGR] 定理 1.1 的二维估计，原证见 [MSZ] 第 8–10 页定理 3.3。具体地，令
$$
 A_D(G)=\|\operatorname{dist}(G,SO(2))\|_{L^2(D)}
       +|\operatorname{Curl}G|(D).
$$
有限右端保证有界域上的 $G\in L^2$。对圆盘、方块、单连通 Lipschitz 扇环，[MSZ] (3.7) 给 $\|G-P\|_2\le C_D A_D(G)$。对固定圆环用两个张角 $3\pi/2$、中心方向相反的开扇环覆盖，相应常旋转在交集 $E$ 上满足
$|E|^{1/2}|P_1-P_2|\le(C_1+C_2)A_D(G)$。
因此可在全环使用同一旋转，常数只依赖固定形状。坏区已纳入标架和旋度估计，不从环域挖掉。取 $G=F_r$，两项在缩放后均乘 $r^{-1}$，再取最小二乘转动 $P_r$，则
$$
 \|\beta_r\|_{L^2(D)}\le C,\qquad \beta_r=r(F_r-P_r).
$$
因为右边所需两项分别是原环的距旋转群 $L^2$ 范数与旋度总变差（二维缩放正好抵消）。取子列 $P_r\to P$，$B$ 固定，$\beta_r\rightharpoonup\beta$。小盘收缩为有限点集 $E$，极限在其外无旋，并在全环无旋。后者用点的二维 $H^1$ 零容量，在测试函数上施加对数截断，误差由 $L^2$ 配对趋零。对避开 $E$ 半径的一段圆周用径向平滑平均，得 $\beta$ 环量 $B$。

在任一闭包不交 $E$ 且位于 $D$ 内的开圆盘上，取稍大的同类圆盘，令 $Y$ 为其物理原像上的标号原函数，顶点标号在 $\Lambda$ 内。记
$$
 z_i=(x_i-c)/r,\qquad U_r(z)=Y(c+rz)-P_r rz,\qquad DU_r=\beta_r.
$$
选减一个格常数使均值有界，故经子列 $U_r\to U$ 强 $L^2$，$DU=\beta$。不用在整环固定原函数。下列试验函数 $\phi$ 均光滑紧支于较小圆盘。

**顶点积分。** 每面标号面积 $b/2$，每内点有六邻面。逐三角面做仿射精确求积，得
$$
 r^{-2}\sum_i\phi(z_i)= b^{-1}\int\phi\,\det F_r\,dz+O_\phi(r^{-2}).
                                                                    \tag{RC5}
$$
从而 $r$ 倍的一阶偏差趋于 $b^{-1}\int\phi\operatorname{tr}(\beta P^t)$，因 $r^{-1}\det\beta_r\to0$ 于 $L^1$。对每个 $\xi\in\Lambda^*$ 置 $q_r=P_r^t\xi$。有
$$
 r^{-2}\sum_i\phi(z_i)e^{-2\pi i r q_r\cdot z_i}
 \ \longrightarrow\ b^{-1}\int\phi\,e^{2\pi i\xi\cdot U}\,dz.           \tag{RC6}
$$
确实顶点上相位恰等于 $e^{2\pi i\xi\cdot U_r}$。逐面改为积分只花 $O_{\phi,\xi}(r^{-1})$，因为面内振幅变化至多 $C r^{-1}(1+|\beta_r|)$，标号雅可比有界且趋于一。这些等式不假定顶点到某个刚体格的最大偏移趋零。

**倒格频率。** 设 $V_{m,r}(z)=r(k_m*\rho_X)(c+rz)$。取相应能量下极限有限的子列，则这些量在 $D$ 内 $L^2$ 有界。对零带和每个选入的非零壳，分别有弱极限
$$
 \begin{split}
 V_{0,r}&\rightharpoonup b^{-1}a_0(0)\operatorname{tr}(\beta P^t),\\
 V_{m,r} e^{-2\pi i r q_r\cdot z}
 &\rightharpoonup b^{-1}e^{2\pi i\xi\cdot U}\,
       \xi^t\beta\nabla a_m(P^t\xi),\qquad |\xi|=\lambda_m .
 \end{split}                                                        \tag{RC7}
$$
验证第二式时 $a_m(0)=0$，背景无贡献。卷积移到试验上，每粒子给
$$
 r^{-1}e^{-2\pi i r q_r\cdot z_i}
  \int k_m(t)e^{-2\pi i q_r\cdot t}\phi(z_i+t/r)\,dt .
$$
零阶项因 $a_m(q_r)=0$ 消失，一阶矩为 $-(2\pi i)^{-1}\nabla a_m(q_r)$。余项总计 $O(r^{-1})$，可先限 $z_i$ 于试验支集固定邻域，余者用快速衰减和局部计数。由 (RC6) 再对极限相位按弱导数分部积分得到所示正号。第一式同理用零带一阶矩为零、扣除背景再用 (RC5)。同带不同 $\xi$ 的调制频率差趋于无穷，因此能量下极限至少为这些弱极限的模方积分之和。严格地用有限个调制回去的测试函数之和作 $L^2$ 对偶，交叉积分由 Riemann–Lebesgue 趋零。所有模方均与圆盘内的平移常数无关。

**原格格点对。** 对任意有限个 $w\in\Lambda\setminus\{0\}$，各固定一条标准单位步路到 $w$。从任一内部顶点按同一标号依次跟随这些步，止于 $l=l_w(i)$。每步由完整六星唯一决定，逆路给逆映射，标号差保证不同 $w$ 在同一起点取不同终点。只在离试验支集固定步数内使用，对充分大 $r$ 均在较大圆盘内。令
$$
 e_i=x_l-x_i-P_r^t w=-P_r^t(U_r(z_l)-U_r(z_i)).
$$
则 $\sum_i |e_i|^2\le C_w$，因为每步误差由相邻面 $|F-P_r|$ 控制，每面仅被有界次经过。顶点 $U_r$ 的离散平方和为 $O(r^2)$，由逐面仿射函数的范数等价即得。于是
$$
 r^{-1}\sum_i\phi(z_i)e_i
 \ \longrightarrow\ -b^{-1}\int\phi\, P^t\beta P^t w\,dz.             \tag{RC8}
$$
将取差移到 $\phi$ 上，逆路给位移 $-P_r^t w$ 加有界平方和的误差。Taylor 后误差由 Cauchy 不等式为 $O(r^{-1})$，主项按 (RC5) 的逐面方法对 $U_r$ 取极限，再分部积分。对 $|e_i|>\epsilon$ 的项，(RC8) 左端贡献至多 $C_w/(r\epsilon)$。其余项在接触点作二阶展开，有
$$
 j(P_r^t w+e_i)\ge
 \tfrac12 e_i^t P_r^t D^2j(w) P_r e_i-o_\epsilon(1)|e_i|^2 .
$$
用 (RC5)、(RC8) 在变化的顶点测度上取二次型下极限（以光滑试验做平方配对），再令 $\epsilon\downarrow0$。故每个 $w$ 至少给出
$$
 \frac{1}{2b}\int (\beta P^t w)^t D^2j(w)(\beta P^t w)\,dz .
$$
非负可截取任何有限组。以上局部证明可用于能量测度的任一局部弱极限，在每个小圆盘给出对非负光滑权的下界，再用分割统一，略去有限点不损失右边的 Lebesgue 积分。特别地无需将相邻环之间的相互作用逐对截断。

### RC4　核验没有丢失的弹性系数

对近恒等的仿射伸缩 $C$，令 $d=b\det C$。在格 $C\Lambda$ 上按面积归一，Poisson 恒等式给出
$$
 \frac{\sum_{w\ne0}g_v(Cw)-Z_v+P_v(d-b)}{d}
  =\frac{\sum_{w\ne0}j(Cw)}d
   +H(0)(d^{-1}-b^{-1})^2+
      \frac1{d^2}\sum_{\xi\ne0} H(C^{-t}\xi).                         \tag{RC9}
$$
取 $C=I-tG$。左端的二阶系数正是 (RU5) 的 $Q_v(G)$。右端原格项取 $G=\beta P^t$，二阶系数正好等于 (RC8) 后各项之和。中项给 (RC7) 第一行的模方。末项第 $\xi$ 项的系数为
$$
 b^{-2}\tfrac12 H''(|\xi|)(\xi^t G\xi/|\xi|)^2,
$$
即 (RC7) 第二行的模方。Schwartz 衰减允许二阶逐项求导。由此，对任意固定前 $m$ 个非零倒格壳的有限频带选择，
$$
 \liminf\mathcal E_{v,m}(X;c+rD)\ \ge\
      \int_D Q_{v,m}(P^t\beta),\qquad Q_{v,m}\uparrow Q_v .             \tag{RC10}
$$
这里在 (RC9) 的二阶系数中只截断**末项**，原格正项由任意有限子和穷尽。$Q_{v,m}$ 是非负二次型，与将 $G=\beta P^t$ 换成 $P^t\beta$ 相容。事实上每个壳都关于六重旋转不变，任意二次型沿转动共轭只有频率 $0,\pm2,\pm4$，故逐壳关于任意转动不变。(RC10) 亦适用于固定内环的限制，并可用任何满足相同有界性的旋转序列。于是以 RL6 的 $P_r=S_B$ 记法，可同时处理全部高斯且保留共同的极限应变。不能把 $\int D_v\,d\tau$ 当作 $D_f$。

## 小角晶界的逐尺度尖锐下界

### RL1　平面输入及结论

固定剖面，沿用 RU 的 $b,\Lambda,D_f,h_A$。下侧晶格取向为 $A$，界面单位法向 $n$，另一侧取向为 $R_\theta A$。令
$$
 T=\log(1/\theta),\qquad U=\theta L,\qquad V=UT.
$$
取 $\theta\downarrow0$，每个角度下先把条带长 $L$ 取得任意大。以下常数允许依赖固定剖面、共同的间距界及输入中的常数。这个引理只负责把单环域下界升到整条晶界。

**单值展开与几何量。** 在 $\mathcal D=(0,L)\times\mathbb R$ 上有从物理平面到参考平面的单值有界矩阵微分
$$
 F=p\,dz+q\,d\bar z,\quad \nu=dF,\qquad
 \int_{\mathcal D}\operatorname{dist}^2(F,SO(2))+|\nu|(\mathcal D)
    +\#\mathcal C\le CV.                                               \tag{RL1}
$$
$\mathcal C$ 是半径介于两个正常数之间的有限开盘族，盖住切口、$\nu$ 的支撑及不规整网的固定宽邻域。凡圆盘 $B\Subset\mathcal D$ 的边界不遇坏部，就有 $b_B=\nu(B)\in\Lambda$。所有初盘和非远场均在 $|y|\le W$，$W=o(U)$。下侧、上侧远场的微分依次恒为
$$
 F_-=S_-A^{-1},\qquad F_+=S_+ A^{-1}R_{-\theta},\qquad
 S_\pm\in\{R_{j\pi/3}:0\le j<6\}.
$$
允许起始时先内缩两条竖边，$L$ 改为 $(1-o(1))L$。

**单环域能量。** 有非负能量测度 $\mathcal E$，其总量不超过未除 $L$ 的条带代价 $\Sigma_f$加 $o(V)$。固定 $J>10$。在 $r\to\infty$ 的环 $r<|z-x|< Jr$ 上，若应变平方积分有界，坏部仅来自有界多个半径 $o(r)$ 的中性小孔，各孔所含原始切口质量与初盘数有界，且未遇孔的同心圆环流为同一个 $b_*\in\Lambda$，所需局部下界为
$$
 \liminf\mathcal E(\{r<|z-x|< Jr\})
    \ge d_f(J)|b_*|^2,\qquad \liminf_{J\to\infty} d_f(J)/\log J\ge D_f . \tag{RL2}
$$
积分可只用 $2r<|z-x|< Jr/2$ 内的紧子域，允许 $d_f(J)=D_f(\log J-C)$。几何应变也可另以总量 $\le CV$ 的非负测度控制，下文一并计入。单值展开、正能量分配及单环域估计均另证。

**逐尺度引理。** 在这两个输入下，关于 $A,n$ 一致有
$$
                   \mathcal E(\mathcal D)\ge(D_f h_A(n)-o(1))V.      \tag{RL3}
$$
下界允许任意位错合并和中性孔，不给出 $O(\theta)$ 余项。

### RL2　预备增长及冻结中性盘

用平面 Beurling 等距乘子 $\bar\partial\mathcal B=\partial$，把 $q$ 零延拓，取
$$
 P=p-\mathcal B q,\qquad d(P\,dz)=\nu\quad\text{于 }\mathcal D,
 \quad E(G)=\int_G (|P|-1)^2,\quad E(\mathcal D)\le CV .
$$
两个球的闭包相碰时用半径等于两半径之和、含两个原开球的开球代替，至全体闭包不交。初球先这样合并。增长在全平面进行，能量和环流估计只对闭包位于 $\mathcal D$ 的树使用。

回忆 [OK] O.6 的一次增长。固定小绝对数 $\zeta>0$，对当前球 $B_i=B(x_i,r_i)$ 定义
$$
 s_i=\sup\{l>0:\ \sum_{|x_j-x_i|\le8l}r_j\ge\zeta l/2\}.
$$
若 $l>s_i$，触及 $B(x_i,3l)$ 的球半径和至多 $\zeta l$。依 $s_i$ 递减选闭包不交的 $8s_i$ 球，改成 $256s_i$ 球再合并。每个父球含其各子球中心的 $200s_i$ 邻域，父球总半径至多 $C_0\sum_i r_i$，$C_0>1$ 固定。若还要求含 $Jr_i$ 邻域，可在合并前加上全部 $B(x_i,Jr_i)$，总半径至多 $(J+C_0)\sum r_i$。两个要求对应的圆盘有相同的子球中心，必归入同一父球。

给定 $0<\delta<1/10$，从初球做 $k_0=\lfloor\delta T/\log C_0\rfloor$ 次原增长，末球半径和至多 $Ce^{\delta T}V$。对其中完全位于 $\mathcal D$ 的末球和它们的各代子树，令 $Q_j=\sum |b_B|$ 为第 $j$ 代的权和。则
$$
                         Q_{k_0}\le C_\delta U.                      \tag{RL4}
$$
确实 [OK] (O8)–(O10) 的平面版本给
$$
 Q_{j+1}\le q_0 Q_j+C\sum E(G_B)+C\sum_B(m_B-1),\qquad q_0<1,
$$
$B$ 是父球，$m_B$ 是子球数，$G_B$ 为父球减去子闭球。也可用下节 (RL7) 无小孔时证明，根号项用 Young 不等式，再用非零格矢模至少一吸收单子球的常数小项。各 $G_B$ 跨代不交，$\sum(m_B-1)\le CV$，$Q_0\le CV$，$Q_j$ 随代数不增，求和即得 (RL4)。

所有闭包不在 $\mathcal D$ 的末球可收进至多两个以竖边中点为心的墙球，半径总和 $O(W+e^{\delta T}V)$。初盘只留与 $\mathcal D$ 相交者，故每个这样的末球含某初盘，又与竖边相交，坐标偏移由直径和 $W$ 控制。碰墙球者一律并入墙球，不再用该树作内区估计。余下末球中，保留所有带荷球及半径大于 $a=e^{2\delta T}$ 的中性球，连同墙球称为活动球。因 (RL4) 和半径和界，活动球总数为 $O_\delta(U)$。其余球冻结于原处，记作 $D_j$。它们的荷均为零，半径至多 $a$，且
$$
 M_j=|\nu|(D_j)+\#\{\text{初盘归入 }D_j\},\qquad
 M_j\ge1,\qquad \sum_j M_j\le CV.                                    \tag{RL5}
$$
一旦活动球触及冻结球便用同一合并规则将它整个纳入，该冻结球不再出现。冻结球之间不合并。活动球半径先同乘 $R=e^{3\delta T}$ 并合并，所得活动球半径都至少 $cR$，这一代作为第零代。然后只对活动球施加含 $Jr_i$ 条件的增长，随后合并触及的冻结球。每个活动父球有至少一个活动子球。以父球取得的新冻结球质量之和为 $M_B$，有
$$
 \sum_{B}M_B\le CV,\qquad \sum_{B}(m_B-1)\le C_\delta U .
$$
从此 $m_B$ **只数活动子球**。已纳入某代的冻结球在后代属于整个活动子球内部，不再付费。

取后面增长的代数
$$
 k=\left\lfloor\frac{(1-5\delta)T}{\log(J+C_0)}\right\rfloor .
$$
含尚未纳入者在内，最终半径和至多 $C(J+C_0)^k e^{4\delta T} V=o(L)$。这是把冻结球也计入每代总半径后的直接界。故可在左右两端各 $o(L)$ 宽的区域选一条竖线，均避开所有最终闭球及冻结球。取两线之间的全部活动末球及其下方各代树。以下一概只在这些树上结算。两竖线处的过渡段贡献 $O(W)$，取上下边远到所有圆盘以外，用 Stokes 及未纳入的冻结球净荷为零，得各代相同的总矢量
$$
 B_{\rm tot}=\sum_B b_B=
         \pm (L-o(L))(F_--F_+)\tau+O(W),                             \tag{RL6}
$$
$\tau$ 为沿条带的单位切向，竖线取几乎处处有迹的选择即可。记 $h=h_{\operatorname{Id}}$。若 $S_-=S_+$，则按旋转的一阶展开和 $h$ 的六重对称，$h(B_{\rm tot})=(h_A(n)+o(1))U$。若两代表相异，主矢量模至少 $(1-o(1))L$，与 (RL4) 矛盾。全过程用展开所在的**同一参考格**计算矢量。局部贴近的物理晶格方向可以随球改变。

### RL3　只按活动子球计数的压缩估计

令 $G_B=B\setminus\bigcup_{i\to B}\overline{B_i}$，其中只去掉活动子球，保留新纳入的冻结球。存在绝对常数 $\gamma>0$ 使
$$
 |b_B|\le (1-\gamma)\sum_{i\to B}|b_{B_i}|+
             C\sqrt{m_B E(G_B)}+C(a/R)^{1/2}M_B.                     \tag{RL7}
$$
最后一项的相对小量不可替换成常数阶。无冻结球时本式无须球半径下界。

**几何选择。** 如 DC4 或 [OK] O.6，设 $d_i$ 为子球中心到父球边界的距离，$l_i=d_i/20\ge10s_i$。可选若干中心使 $B(x_i,3l_i)$ 两两不交，而 $B(x_i,l_i)$ 捕获至少 $\gamma$ 比例的子球中心总权 $|b_{B_j}|$。理由是把 $d_i$ 按二进层保留层号模四的一类，再在同一层 $D< d_i\le2D$ 用边长 $D/100$ 的方格保留指标模 $100$ 的一类，每个所选方格取一个中心。取 $r\in[l_i,3l_i/2)$ 使 $\partial B(x_i,2r)$ 避开所有活动子闭球。接触 $B(x_i,3l_i)$ 的活动子球半径和至多 $\zeta l_i$，故可如此选择。

以下将 $x_i$ 移到原点。令 $W_0$ 为 $r<|z|<2r$ 去掉活动子闭球所得的开集，$d(z)$ 为到其边界的距离。取 DC1 (DC2) 的截断 $\chi$，内侧为一，外侧为零，在各活动子球邻域常值。设活动环中完整包含的活动子球数为 $m'$。由该插值构造，
$$
 |\nabla\chi|\le C/r,\quad
 \int_{W_0} r^2|\nabla\chi|^2/d^2\le C(1+m'),\quad
 d\ge cR\ \text{于梯度活跃处}.                                        \tag{RL8}
$$
末式用各子球半径至少 $cR$，插值在每个所去活动球的两倍球中保持常值（取 $\zeta$ 足够小），梯度又远离内外两圆。触及内圆的球连同其两倍球都在常数一区。外圆无球相交。此处不要求 $\chi$ 在冻结球附近常值。

**局部消去中性荷。** 取非负径向光滑单位质量核 $\eta$，支于单位盘，记 $P^\sharp(z)$ 为 $P$ 在 $z$ 处以 $d(z)/8$ 为尺度的 $\eta$ 平均。令
$$
 e(z)=\left(\fint_{B(z,d/2)}(|P|-1)^2\right)^{1/2},\qquad
 M(z)=\sum_{D_j\cap B(z,d/2)\ne\varnothing} M_j,
$$
只数此次纳入的冻结球。对 $d(z)\ge cR$，所有相交的冻结球都在 $B(z,3d/4)\subset W_0$ 内。将每个这样的 $\nu\!\restriction D_j$ 取 Cauchy 势 $u_j$，常数归一成 $d(u_j\,dz)=\nu\!\restriction D_j$。则 $H_z=P-\sum_j u_j$ 在 $B(z,d/2)$ 内全纯。若 $D_j$ 半径为 $a_j\le a$，则
$$
 \int_{B(z,d/2)} |u_j|
 \le C M_j a_j(1+\log(d/a_j))\le C M_j\sqrt{a d}.
$$
两倍小球内积分 $1/|x|$ 即可，外部扣掉中心核，因净荷为零只剩 $C M_j a_j/|x-x_j|^2$。于是
$$
 \fint_{B(z,d/2)} |P-H_z|\le C\epsilon M(z)/d,\qquad
 \epsilon=(a/R)^{1/2}.
$$
全纯函数在中心的导数由模误差的平均控制，
$$
 |\nabla H_z(z)|\le C d^{-1}\fint_{B(z,d/2)} \big||H_z|-1\big|.
$$
平均误差大时用全纯内估计，误差小时由全纯紧性知缩小一半后模在 $[1/2,2]$ 中，再估计调和函数 $\log |H_z|$ 的导数。局部固定这一 $H_z$，对 $z$ 的邻点作变半径平均时它仍保持不变。$d$ 为 1-Lipschitz，故几乎处处
$$
 |\nabla P^\sharp(z)|\le C e(z)/d+C\epsilon M(z)/d^2,\qquad
 \fint_{B(z,d/8)} |P-P^\sharp|\le C\epsilon M(z)/d .                  \tag{RL9}
$$
第二式中 $P^\sharp$ 在积分变量处取值。邻点的磨光核仍支于 $B(z,d/2)$，尺度可比，故该式直接由上面的平均差得到。

在梯度活跃处有
$$
 \int e^2\le C E(W_0),\quad
 \int M(z)/d^2\le C\sum_{D_j\subset W_0}M_j,\quad
 \int |P-P^\sharp|/d\le C\epsilon\sum_{D_j\subset W_0}M_j.             \tag{RL10}
$$
首两式用 Fubini，若 $|y-z|\le3d(z)/4$ 则 $d(y)\asymp d(z)$。末式可用 $B(z,d(z)/8)$ 的有界重叠 Whitney 覆盖，对每球用 (RL9)。相应的 $B(z,3d(z)/4)$ 仍有有界重叠，理由同样是距离可比。所有求和仍只数此次纳入者。

用分布分部有 $\int\chi\,d\nu=-\int d\chi\wedge P\,dz$。换成 $P^\sharp$ 的误差由 (RL10) 控制。用
$P^\sharp dz=d(zP^\sharp)-z\,dP^\sharp$
消去全微分，得到
$$
 \left|\int\chi\,d\nu\right|
 \le C r\int |\nabla\chi|\,|\nabla P^\sharp|+
     C\epsilon\sum_{D_j\subset W_0}M_j
 \le C\sqrt{(1+m')E(W_0)}+C\epsilon\sum_{D_j\subset W_0}M_j .
$$
第一步可以在梯度支撑外先截断 $zP^\sharp$，后一估计用 (RL8)–(RL10)。无小孔时 $P$ 在 $W_0$ 全纯，直接令 $P^\sharp=P$，所有含 $\epsilon$ 的项消失。

**回到矢量和。** 每个活动子球上的 $\chi$ 是常数。每个新冻结球对 $\int\chi\,d\nu$ 的贡献可扣中心值，绝对值至多 $Ca M_j/r$，由 (RL8) 与 $a/R\to0$ 可吸收。这里可把 $M_j$ 只计在 $\chi$ 不恒定的球上，这些球全在 $W_0$ 内，因梯度活跃区到边界的距离至少 $cR$。所以所选外圆内全部活动子荷之和的模，至多上式右端再加完整包含在环中的活动子球各自模之和。内盘捕获的子球中心不再计入后一和。所选圆互不交，外部的子荷照原权计入。由 Cauchy–Schwarz 及环数加各 $m'$ 之和至多 $2m_B$，得 (RL7)。

### RL4　删去的权严格低阶

记 $w_B=|b_B|$，$W_B=\sum_{i\to B}w_{B_i}$。冻结球净荷为零，故 $w_B\le W_B$，而且
$$
 \sum_{B}(W_B-w_B)\le C_\delta U ,
$$
由 (RL4) 及逐层消去内部节点即得。若 $m_B=1$，两权相等。所有 $m_B\ge2$ 的父球共满足 $\sum m_B\le2\sum(m_B-1)\le C_\delta U$。对这些父球用 (RL7) 后跨全部代求和，得到
$$
 \gamma\sum_{m_B\ge2} W_B\le
 C_\delta U + C_\delta \sqrt{UV}+C\epsilon V=o(V).                   \tag{RL11}
$$
这里 $G_B$ 两两不交，(RL5) 的每个 $M_j$ 至多算一次。故即使合并过程产生很大的净荷，多子球这一步的总损失也低阶。

对仅有一个活动子球的父球，(RL7) 给 $\gamma w_B\le C\sqrt{E(G_B)}+C\epsilon M_B$。任给固定 $K>1$，在 $w_B>K$ 者中，若第二项不足左端一半则 $w_B\le C E(G_B)/K$，否则 $w_B\le C\epsilon M_B$。故
$$
 \sum_{\{m_B=1,\ w_B>K\}}w_B\le C(K^{-1}+\epsilon)V.                  \tag{RL12}
$$
在 $1\le w_B\le K$ 的单子父球中，再删掉 $M_B$ 或 $G_B$ 上几何应变平方积分超过 $K^2$ 者，所删权至多 $CV/K$。这里的几何量是 (RL1) 及 (RL2) 需要的非负量，均可直接求和。以下只看剩下的非零父球 $\mathcal P$。由 (RL6)、$h(v)\le2|v|/\sqrt3$ 及逐代三角不等式，
$$
 \sum_{B\in\mathcal P} h(b_B)\ge
           kU(h_A(n)-o(1))-C V/K-o_{\delta,J}(V).                    \tag{RL13}
$$

### RL5　无损累加

每个 $B\in\mathcal P$ 的唯一活动子球中心记作 $x$，半径 $r\ge cR$。则整个开环
$$
                   \mathcal A_B=\{r<|z-x|< Jr\}\subset G_B .
$$
其中只会遇到本步收入的至多 $K^2$ 个冻结球，半径比至多 $Ca/R\to0$，其原始质量有界。除去半径投影，只要同心圆落在该环内，其环流就是 $b_B$。缩放后可避开有限个极限点选一段固定领圈。用 $2r$ 与 $Jr/2$ 留出内外缓冲。若 (RL2) 要求缩放后全环上的 $L^2$ 线性化界，将 $3r/2<|z-x|<3Jr/4$ 分成有限个彼此交叠且交叠图连通的单连通 Lipschitz 扇环，每个扇环用二维不相容刚性定理，在交叠部分比较各常旋转。此环内 $\int\operatorname{dist}^2(F,SO(2))\le K^2$ 且 $|\nu|\le K^2$，故对某个旋转 $S$，
$$
 \|r(F(x+r\,\cdot)-S)\|_{L^2(3/2<|\cdot|<3J/4)}\le C_J(K+K^2).
$$
各扇环角度及相邻重叠角度都可以取定常数，因而缩放后的比较常数只依赖 $J$。弱极限旋度在去点域为零，有限点以对数截断消去，环流可由上述领圈上的光滑径向权测试，不须逐圈收敛。

固定 $J,\delta,K$ 下，(RL2) 的误差可在所用环上一致取 $o(1)$，否则取一列坏环，取子列固定有限集内的 $b_B$，再取小孔数和中心收敛，即与单环域估计矛盾。对三角格的非零矢量 $v$ 总有 $|v|^2\ge h(v)$，因为单位矢量取等号，其余长度至少 $\sqrt3$。取 $J$ 使 $d_f(J)>0$。各开环跨代不交，故由 (RL13) 得
$$
 \frac{\mathcal E(\mathcal D)}{V}
 \ge(d_f(J)-o(1))\left[
    \frac{1-5\delta}{\log(J+C_0)}h_A(n)-C/K-o_{\delta,J}(1)\right] .
$$
按 $T\to\infty$、$K\to\infty$、$\delta\downarrow0$、$J\to\infty$ 的顺序取极限，得 (RL3)。

### RL6　先累加各环，再积分高斯参数

在使用 RC 的有限频带估计时，可直接以本段替代对混合剖面正测度及 (RL2) 的假设。这样无须按参数可测地选择高斯辅助函数。固定 $\delta,J,K$。对每一保留环在同一归一内环 $D=\{2<|z|< J/2\}$ 取
$$
 \beta_B(z)=r S_B^{-1}\big(F(x+rz)-S_B\big),\qquad c_B=S_B^{-1}b_B
$$
及前段的旋转 $S_B$。令
$$
 \lambda_T=V^{-1}\sum_{B\in\mathcal P}\delta_{(c_B,\beta_B)}.
$$
这是紧度量空间上的有界测度列。确实 $\|\beta_B\|_2\le C_{J,K}$，采用 $L^2$ 弱拓扑，且每代 $\sum w_B\le C_\delta U$，非零权至少一。抽子列取弱极限 $\lambda$。对任何收敛的环序列，极限 $\beta$ 在 $D$ 上无旋且环流为 $c$。无旋性也可直接从 $\nu$ 在直径趋零的中性球中总变差有界得到，环流用避开有限极限点的固定领圈测试。这些结论因而对 $\lambda$ 的支撑成立。

固定 $v$ 和频带数 $m$。若 RC 的局部估计对每个收敛环序列给
$$
 \liminf\mathcal E_{v,m}(X;\mathcal A_B)\ge
       H_{v,m}(\beta)=\int_D Q_{v,m}(\beta),
$$
其中 $Q_{v,m}\uparrow Q_v$ 是非负二次型，则对每个连续 $g(c,\beta)\le H_{v,m}(\beta)$ 在全部保留环上有一致 $\mathcal E_{v,m}(X;\mathcal A_B)\ge g(c_B,\beta_B)-o(1)$。否则取反例子列并用紧性即可。由 (RC4) 对全部保留环求和，先取极限，再用弱下半连续性把连续下逼近放到 $H_{v,m}$，最后令 $m\uparrow\infty$，得
$$
 \liminf \frac{\mathcal W_v(Y)}{2V}\ \ge\
       \int\!\left(\int_D Q_v(\beta)\right)d\lambda(c,\beta).
$$
左端非负且可测，右端只含高斯晶格二阶响应，联合可测。取实现混合能下极限的列再抽上述子列，由 (RC1)、Fatou 和 Tonelli 得
$$
 \liminf \frac{\Sigma_f(X)}{V}\ \ge\
     \int\!\left(\int_D Q_f(\beta)\right)d\lambda
 \ \ge\ D_f(\log J-C)\int |c|^2\,d\lambda .
$$
末项用 RU 的线性环域下界。因 $\int |c|^2\,d\lambda=\lim V^{-1}\sum|b_B|^2$，回到 (RL13) 即可。这里保留了所有 $v$ 的同一极限应变，分参数先把环域能最小化一般会降低混合剖面的常数。至此只需 RC 的各固定高斯、各有限频带下界，无需分配混合剖面的逐点能量。

## 陡反幂的直接证明，不需二维最优性输入

### RD1　命题与准备

存在有限绝对常数 $s_0$，使 $s\ge s_0$ 时对**真正的裸反幂条带** $f=r^{-s}$，
$$
 \lim_{\theta\downarrow0}\frac{G_f(A,R_\theta A,n)}{\theta\log(1/\theta)}
     =D_f h_A(n)
$$
关于方位一致。此节不用 [O] 或 [OK] 的定理作前提。技术来源包括 [OK] B.4–B.6、L.5、O.6 的周期化、最近邻圆盘交叠、远壳展开与球增长。下文证明所需版本，关键改动是**保留每个局部二阶余项**，直到它们合成完整的弹性张量。RU1–5 和 RL 的平面推导、DC1 的插值证明、RC1 的几何部分与 RC3 的 (RC5)、(RC8) 均不以高斯最优性为前提。此无条件断言只针对平面条带，未由此移除球面变分极限的全部前件。

先说明 $s\ge 8$ 时可以统一安排分离覆盖类。记 $Z=\sum_{w\ne0}|w|^{-s}$，$P=sZ/(2b)$，$m_*=Z+bP$。有限改动时全部行的压强能变化是有序对变化减去 $m_*$ 乘点数变化，因 Voronoi 面积总变化为零。取固定 $q_0<1/4$，使 $2q_0^{-s}>m_*$ 对所有 $s\ge8$ 成立。取 $Q_0>4$ 充分大，在 $q_0$ 分离网中距网大于 $Q_0$ 的点的两倍行和小于 $m_*/2$，由 $s=8$ 的尾比较即可。

对任意固定类的条带，在 $[0,L)$ 内保留极大 $q_0$ 分离子集，优先保留上下纯格，其余逐点删除，每步都降能。再在离两竖边 $D_0$ 以上的列内贪心添距列内点大于 $Q_0$ 的点。$D_0$ 取到原类列外点对新增点的两倍行和小于 $m_*/4$，故仍降能。改动都在 $|y|\le W/2+C$ 内，添加次数有限。原网与中间网的覆盖半径有依原类的固定上界，因为删除者距保留点至多 $q_0$。一个改动点在距近竖边 $t$ 处对窗外行的影响绝对值至多 $C[(1+t)^{2-s}+W^{2-s}]$，用分离求和并计入固定邻域外为零的胞面积变化。每单位横距有 $O(W)$ 个改动，故总误差 $O(W+LW^{3-s})$。保留两端各去掉 $D_0+2Q_0$ 后的列，外部接入上下纯格，中间以固定宽水平空隙分隔。接合时在两竖缝固定宽带先删后作极大分离补点，只需作用于 $|y|\le W/2+C'$，上下保留相同远场。由同一行和估计，在观测窗内费用改变 $O(W)$。将 $W$ 加倍，增加的纯格行总费用 $O(LW^{3-s})$。所得类可取固定 $q,Q$，故每个固定类的下确界可由统一类以不增的极限费用实现。反向包含显然。这一论证对原下确界可能为负无穷也适用。

取前述条带的两份，按 RC1 的半转构造周期组，周期为 $(L,0),(0,6W)$。原片在 $[-W,W)$，半转片在 $(2W,4W]$。两间隙取 $[W,2W]$ 和 $(4W,5W)$，各以同向纯格填入，把两端晶格的平移差模格取为有界向量，在中间半段按 $y/W$ 平滑插值。沿 $x\in L\mathbb Z$ 的固定宽带删除并极大分离补点。这给出周期组 $Y$，分离覆盖常数仍与 $s$ 无关，并有
$$
 \mathcal W_f(Y)=2\Sigma_f(X)+O_s(W+L/W+LW^{3-s}).                  \tag{RD1}
$$
原片内竖缝与水平接合端的误差按上段求和，注意水平端有 $W/4$ 纯格延续。间隙除竖缝外，去掉横距 $t$ 与 $W/4$ 中较小者以外的尾部花 $O_s((1+\min(t,W/4))^{2-s})$。剩余部分同局部仿射格比较，位移余项 $O(|w|^2/W^2)$，一阶导数加权求和为 $O_s(W^{-2})$，胞面积误差同阶（近正格仅六个活动邻点，其垂直平分线交点光滑），仿射行因 (RU5) 也为 $O_s(W^{-2})$。相加即得 (RD1)。

### RD2　最近邻的非负分配

以下常数在 RD1 的固定分离覆盖类内一致。在周期平面上剖分 Delaunay 三角网，取周期胞大到所有网面都嵌入。记点数 $m$，面积 $\mathcal A$，边数与面数分别为 $3m,2m$。长为 $l$ 的两中心距的半径 $1/\sqrt3$ 圆盘交面积记作 $h_0(l)$，故
$$
 3h_0(1)=\pi/3-b,\qquad h_0'(1)=-1/\sqrt3 .
$$
对任意点 $x$，含它的各盘中心在 Delaunay 图中诱导连通子图（空集除外）。事实上从任一非最近点沿 Voronoi 胞违反的一个面约束转移，严格减距，全部最近点在同一 Delaunay 多边形中连通。故 $1-$含盘数$+$两端都含它的边数逐点非负。积分得非负量
$$
 H=\mathcal A-m\pi/3+\sum_e h_0(l_e).
$$
在邻域充分规整的三角面 $T$ 内它的积分恰为
$$
 L_T=|T|-\pi/6+\tfrac12\sum_{e\subset T}h_0(l_e).
$$
因只有三个顶点的盘能伸入面内，各圆盘占一扇形，三个圆心角和 $\pi$，每条边的透镜恰取一半。单位正格中盘半径严格小于高，最近的非顶点中心到面距离大于盘半径，故在固定足够大邻域内边长一致近一时仍成立（见 RD3 的发展图）。

令 $P_1=3s/b$，$\Delta_e=l_e-1$，
$$
 J_s(l)=l^{-s}-1-\tfrac{P_1}2(h_0(l)-h_0(1)).
$$
则全部有向网边能量减 $6m$ 加 $P_1(\mathcal A-bm)$ 恰为 $2\sum_e J_s(l_e)+P_1H$。在本固定长度范围内，充分大的 $s$ 有
$$
                       J_s(l)\ge c s(l-1)^2.                         \tag{RD2}
$$
确实 $J_s(1)=J_s'(1)=0$。对任意固定大 $C$，在 $[1-\epsilon,1+C/s]$ 二阶导数至少 $c_C s^2$。当 $l\ge1+C/s$，利用 $h_0(1)-h_0(l)\ge c\min(l-1,1)$，选大 $C$ 得结论。余下左段由指数增长。选小固定 $\eta>0$，凡 $|\Delta_e|>\eta$ 称为异常边。$H$ 暂只保留离异常边固定距离以上的面内 $L_T$，其余均可放弃。

### RD3　保留远邻的切线余量

将每面看作单位三角形的正仿射像，线性部分 $D_T$，记 $C_T=D_T^tD_T-I$。旋转标号不影响迹与行列式。$\|D_T\|$ 和面形状比有统一界。

**良区发展。** 若 $B(x,10R+4Q)$ 内没有异常边（所有触及 $B(x,10R)$ 的闭面的三条边均正常，$Q$ 为周期组覆盖界），$R\ge1$，则对小固定 $\eta$，在内盘可取单位网标号 $Y$，其梯度到 $SO(2)$ 的距离 $\le C\eta$，可在 $B(x,3R)$ 内取双 Lipschitz 界 $1+o_{\eta\to0}(1)$。前一断言由度六和圆盘单连通性。后一断言可对内盘任意两点，以其间距为单位取含二者的稍大盘，在其上用 [CGR] 无旋情形得 $L^2$ 近某个常旋转。函数本身减该刚体后由 Poincaré 及一致 Lipschitz 在缩放盘内部一致趋零，故两点距离比趋一。选盘以中点为心，半径取两点间距，正好落在外盘内。像包含距像心 $2R$ 的盘，由单射、开性及边界距离。标号下各三角形拼成标准三角网，故足够深的内层包含全部应有格点与面。这个论证也给 RD2 需要的固定邻域判据。

对每个格壳半径 $D>1$，重数为 $m_D$，写
$$
 u_D=D^{-s},\qquad a_D=su_D/2,\qquad P_D=m_D a_D/b .
$$
先取 $D\le c W$ 保证下述发展窗嵌入。以距异常边大于 $K D$ 的每个点为根，$K$ 为充分大固定常数。在它的标号盘内取该壳全部向量 $w$，令 $u$ 为实际端点差。不同 $w$ 给不同粒子，$D>1$ 的选择与最近邻边不重，且各壳相容，因为标号在重合的同心盘上仅差格等距。写 $e=w/D$，$\lambda_T$ 为标号线段在面的长度分数，沿公共边各取一半。由分段仿射及平方凸性，
$$
 |u|^2/D^2\le 1+\sum_T\lambda_T e^t C_T e .
$$
定义非负余项
$$
 R_D(u)=|u|^{-s}-u_D+a_D(|u|^2/D^2-1)\ge0
$$
（对平方半径取切线）。于是这对费用至少为 $u_D-a_D\sum\lambda_T e^t C_T e+R_D(u)$。

距异常边超过 $(K+C)D$ 的面收到的张量 $\sum\lambda_T e\otimes e$ 在本面标号下为 $m_D I/4$。确实全部应经过它的段都在同一发展图中，三重对称给标量，两个方向的面由半转交换，一胞两面、一根，取迹即得。其余面与漏根都不超过 $C D^2 N_{\rm bad}$ 个，其中 $N_{\rm bad}$ 为异常边数，每面张量模至多 $CD^2 m_D$。仅需在距面 $C D$ 内数根。于是此壳取到的有序对能，扣 $m m_D u_D$ 并加 $P_D(\mathcal A-bm)$ 后至少为
$$
 \sum_{\rm taken} R_D(u)-
 \frac{m_D a_D}4\sum_T (|D_T|^2-2\det D_T)
 - C m_D a_D D^4 N_{\rm bad}.                                       \tag{RD3}
$$
这里矩阵取 Frobenius 范数。第二项来自
$-\operatorname{tr} C_T+2(\det D_T-1)=-|D_T|^2+2\det D_T$，因而为负的主伸长差平方。此处必须留下这项的**精确**系数。

### RD4　正能量和无损的二阶极限

置 $B_s=\frac14\sum_{D>1}m_D a_D$，
$E_s=C\sum_{D>1}m_D a_D D^4$，取 (RD3) 所需常数。两者均为 $o(s)$，因 $D\ge\sqrt3$。比 $cW$ 更远的壳只扣掉格能与可能为负的压强项，代价 $O_s(LW^{3-s})$，对 (RD3) 中的负项仍可延伸至无穷。给每面分配费用
$$
 J_T^*=\sum_{e\subset T}\left(J_s(l_e)-\tfrac12 E_s
                       \mathbf1_{\{|\Delta_e|>\eta\}}\right)
  +P_1 L_T\mathbf1_{\{T\ {\rm 邻域规整}\}}
  - B_s (|D_T|^2-2\det D_T) .                                        \tag{RD4}
$$
规整判据即 RD2、RD3 的固定距离判据。最后括号至多 $C\sum_{e\subset T}\Delta_e^2$，由奇异值或三边控制 Gram 矩阵即得。固定 $\eta$ 后，充分大的 $s$ 下 (RD2) 保证 $J_T^*\ge c' s\sum_{e\subset T}\Delta_e^2$。所以即使扣掉全部漏段误差，仍只改动了异常边本身的费用。于是
$$
 \mathcal W_f(Y)+O_s(LW^{3-s})
     \ge\sum_T J_T^*+\sum_{1< D\le cW}\sum_{\rm taken} R_D(u)
     \ge c_s S(Y).                                                    \tag{RD5}
$$
这也证明条带极限下界非负，RC1 的近极小列与应变界可用。

回到无限条带 $X$，只取 $1< D\le d$ 的余项，$d$ 任意固定。按 (RD4) 在重心放面质量，按 RD3 在根放有向对余项，得到非负测度 $\mathcal E_d$。其定义只依赖固定半径邻域。对两份原片取同样的三角网，周期接缝附近的差异只影响 $O_d(W)$ 个非平凡邻域，水平缝两侧都在纯格领圈。故
$$
 \mathcal E_d(X;(0,L)\times\mathbb R)\le
     \tfrac12\mathcal W_f(Y)+O_{s,d}(W+LW^{3-s}).
$$
共圆选择可在两片分别复制，若共圆区域跨缝，只需更换被缝接触的有界直径多边形。$\mathcal E_d$ 在纯格上为零，单位盘内总量有界。

在 RC3 的单环紧子盘内，若距有限极限点为正，则所有固定邻域都规整（RC1 的异常阈值取不大于 $\eta$）。面上 $F_r$ 为标号导数，$D_T$ 可取其逆。把每面质量按面积均摊，取连续紧支权时与重心法等价，因缩放后直径趋零且该处 $J_T^*\le C_s\sum_{e\subset T}\Delta_e^2$。后式由 (RD4) 光滑性及非负零极小值给出，也可用单位面处 $L_T$ 的一阶导数直接为零。若总费用无界可先取有限下极限子列。

对缩放密度 $r^2J_T^*/|T|$ 取下极限。用 $G_r=\beta_r P_r^t$，有 $P_r D_T=(I+G_r/r)^{-1}$。取 $|G_r|\le\epsilon r$ 的区域做 Taylor，误差积分至多 $C_s\epsilon\int |G_r|^2$，其余区域的场乘指标弱趋零（面积趋零而 $L^2$ 有界）。由非负二次型弱下半连续性，得到把 (RD4) 的规整面密度在 $I-t\beta P^t$ 处取二阶系数的下界。此处仿射图用原格方向的三个无向单位边，所有单位面相同，左乘旋转不改费用。对有限壳的 $R_D$ 用 (RC8) 及其后的同一非负接触论证，每对给 $b^{-1}$ 乘 $R_D((I-t\beta P^t)w)$ 的二阶系数。

最后在任意近单位仿射格 $C\Lambda$ 检验系数。每胞两面，(RD2) 前的交叠等式完全取等，(RD3) 的段平方凸性在仿射格也取等，张量恰是 $m_D I/4$，无漏项。故对**全部**壳求和时，规整面加余项的密度恒等于
$$
 \frac{\sum_{w\ne0}(|Cw|^{-s}-|w|^{-s})+Pb(\det C-1)}
      {b\det C}.
$$
各阶导数在单位邻域可求和。截取有限壳只去掉非负余项，二次型逐壳上升到 (RU5) 的 $Q_f$。各有限和均有六重对称，所以如 RC4 可换到 $P^t\beta$。对 RL6 的同一极限经验测度，先对每个 $d$ 用连续下逼近，再令 $d\to\infty$ 即得全模量的下界。这里无高斯参数积分。由 RL4–6 与 RU1 得 RD1 的结论。

## 小角晶界的首项与位错方向

### RS1　条带极限与实际密度

**定理。** 在固定剖面 RU、RC 的假设下，
$$
 \lim_{\theta\downarrow0}
 \sup_{A,n}\left|
 \frac{G_f(A,R_\theta A,n)}{\theta\log(1/\theta)}
                    -D_f h_A(n)\right|=0 .                            \tag{RS1}
$$
特别地 [OK] 定义 2.2、§11 问题 1 的裸反幂 $s>3$ 有此极限，$D_f$ 由 (RU4) 第一行给出。当 $s$ 充分大，RD 给出独立于 [O]、[OK] 预印本正确性的证明。其余这里按 RC 所列外部输入。进一步在 ST 的各自前提下，对每个固定 $-2< s<\infty$，
$$
 \boxed{\displaystyle
 \gamma_s(A,R_\theta A,n)=
 D_s\, h_A(n)\,|\theta|\log(1/|\theta|)+o_s(|\theta|\log(1/|\theta|))}
                                                                    \tag{RS2}
$$
关于两标架与单位法向一致，$D_s$ 见 (RU4)。此处用决定曲面能量的真实密度。尤其 $s\le 2$ 时并未向发散的条带原式代入裸势。

证明 (RS1) 时取 RC1 的列，以 RL 的 $V=M$ 记未除 $L$ 的归一量，$U=\theta L$。所有坏块位于 $|y|\le W/2+C$（竖墙可只取到 $3W/4$），或在 RL 中把几何带宽另取 $2W$。取 RL4 保留的开环，在内环 $2<|z|< J/2$ 用 RC3、RC4。对应的稍大内环仍在 $G_B$ 内，故以面积分配的几何量也能控制接触内环的整面。由 (RC10) 满足 RL6 的输入，(RU7) 对应 $\log(J/4)$，故 (RL13) 的极限给出 (RS1) 的下界。上界为 (RU1)。这证明的是对任意近极小列的下界，未对它们指定参考格、位错数、位错方向或连接方式。

对 $s>0$，ST2 给 $\gamma_{s,\kappa}\le\gamma_s\le(1+e_s(\kappa))\gamma_{s,\kappa}$。对 $s\le0$，由 ST3 对每个固定小 $\kappa$ 还有
$$
 (1+Ct)^{-1}\gamma_{s,\kappa,t}\le\gamma_{s,\kappa}
                        \le\gamma_{s,\kappa,t}.
$$
据此先在固定的正截断与正辅助参数下用 (RS1)，再依次放开辅助项及截断，由 RU6 的模量极限得 (RS2)。负角由交换与 $h_{R_\theta A}=h_A+O(|\theta|)$ 得出。这里未把屏蔽极限和小角极限直接交换。

六角范数在单位圆上的最小与最大值为 $1$ 和 $2/\sqrt3$，所以上式也求出了小角时最贵与最便宜方位的能量比。归一极限的六个角点对应最近格方向。这并不判定任何一个固定非零误取向处的尖点或可微性，更未算出一般的次项。

### RS2　近极小粒子自发选出的平移量子

下面把经典小角位错图像中的两类方向和密度从近极小性推出。结论是**合并后的净 Burgers 矢量**在全部内部对数尺度的分布。允许任意的中性团，不将一个带荷团认定为一对特定配位缺陷。

固定 (RS1) 的剖面及几何 $A,n$。取任意满足统一分离覆盖、RC1 的长宽选择和
$\Sigma_f/(L\theta T)\to D_f h_A(n)$ 的条带。陡幂的直接版本若初列采用别的固定分离覆盖常数，下面对 RD1 规整后的列使用，或在 RD 证明中按指定常数取足够大的阈值。转动坐标同 RC1，取下侧根 $F_-=A^{-1}$，以正向圆周读荷。用相邻两个最短格矢 $d_1,d_2\in\Lambda$ 唯一地写
$$
 A^{-1}n=\lambda_1 d_1+\lambda_2 d_2,\qquad \lambda_i\ge0,\qquad
 \lambda_1+\lambda_2=h_A(n).
$$
端点取任一相邻扇形，另一个系数为零。存在 RL 的嵌套圆盘族，每层总半径 $o(L)$，所选两竖线之间各层均读出全部净荷。记 $k$ 为正式增长次数，$j=1,\ldots,k$ 为层，$B$ 为该层两线间的活动球，横心 $x_B$，半径 $r_B$。对每个 $0<\rho<1/2$，下式关于 $\rho\le j/k\le1-\rho$ **一致弱收敛**，
$$
 \frac1{\theta L}\sum_{B:\, b_B\ne0} |b_B|\,
 \delta_{(x_B/L,\ b_B,\ T^{-1}\log r_B-j/k)}
 \ \rightharpoonup\
 dx\!\restriction[0,1]\otimes
 (\lambda_1\delta_{d_1}+\lambda_2\delta_{d_2})\otimes\delta_0 .          \tag{RS3}
$$
$k\to\infty$，标称时间 $j/k$ 的步长 $1/k\to0$，实际对数半径仅按 (RS3) 的加权分布理解，个别合并支仍可跃升。尤其在任意固定内部幂尺度 $\theta^{-\alpha+o(1)}$ 可选出代表层。结论对上述构造的网团成立，未声称任意固定网格的截取都有同样结果。


**证明。** 设 $H_j=\sum h(b_B)$，$N_j=\sum_{|b_B|>1} h(b_B)$。合并只会使 $H_j$ 减小，且 $H_j\ge U(h_A(n)-o(1))$。由 RL4 所删各项的估计、RL6 在取下极限子列上的结论（RD 则用 RD4），可取充分慢的对角线 $\delta\downarrow0,J\to\infty,K\to\infty$，使
$$
 \begin{aligned}
 & k\log J/T\to1,\qquad \log J=o(T),\\
 &\sum_{\rm deleted}h(b_B)=o(kU),\qquad
 \sum_{B\in\mathcal P}|b_B|^2\le kU(h_A(n)+o(1)).
 \end{aligned}                                                       \tag{RS4}
$$
具体地固定 $\delta,J$ 后先取 $K$ 使 $C\log(J+C_0)/K$ 足够小。再取 $T$ 使 (RL11)–(RL12) 的余项除以 $kU$ 足够小。对保留部分，
$$
 \limsup_{T\to\infty}\frac1{kU}\sum_{\mathcal P}|b_B|^2
 \ \le\ \frac{D_f h_A(n)\log(J+C_0)}
              {(1-5\delta) D_f(\log J-C_f')}
$$
由取实现左边上极限的子列再用 RL6 得到。故有 (RS4)，并可令 $U\to\infty$、全部竖端误差相对 $U$ 消失。对非单位的非零格矢 $|v|^2\ge(3/2)h(v)$，因此
$$
 \sum_{j=1}^k (H_j-h(B_{\rm tot})+N_j)=o(kU).
$$
单调性给 $j/k\ge\rho$ 时 $H_j=h(B_{\rm tot})+o(U)$ 一致成立。任意 $l>j$ 有
$$
                     N_j\le N_l+2(H_j-H_l).
$$
逐个后代大球检查，若其荷仍非单位，只需一次损失。若它的荷为零或单位，且包含一颗第 $j$ 层的非单位带荷球，子荷六角范数和至少二（六角范数在格上为整数），故损失至少为其和的一半。这给出所示不等式。对 $j/k\le1-\rho$ 选后面的低 $N_l$ 层，推出内部层 $N_j=o(U)$ 一致成立。

令 $\ell$ 为六角单位球连接 $d_1,d_2$ 的支撑线性泛函，$\ell(d_i)=1$。其余四个最短向量的支撑亏量有正下界。$H_j-\ell(B_{\rm tot})=o(U)$，故除这两方向外的全部权重为 $o(U)$。在任意固定横向比例 $t$ 处，挪动 $o(L)$ 可选避开末球及冻结球的竖线，连同左线再用 (RL6) 得部分矢量和 $U(t A^{-1}n+o(1))$。两向量线性无关，故两份归一数目各为 $t\lambda_i+o(1)$。以 $t\pm\epsilon$ 夹逼去掉挪动，再取有限网即得横向弱收敛。

最后各活动球 $r_B\ge cJ^j$，总半径 $\le C e^{4\delta T}(J+C_0)^j V$。于是下侧的对数尺度误差一致消失，上侧误差超过任意定值的球数为 $o(U)$，非单位荷已另控。这就证明 (RS3)。
