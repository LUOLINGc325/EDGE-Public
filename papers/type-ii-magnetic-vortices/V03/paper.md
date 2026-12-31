### 第四卷　临界耦合、低场三角相与过渡时标

#### 联合低场中整平面极小场的稀薄性

这里回到三角结晶问题。令 $s=1+\epsilon$，外场 $h_{\rm ext}=(\gamma(s)+\mu)/(2\pi)$。考虑 $s\downarrow1,\ \mu>0,\ \mu/\epsilon\to0$，不预设这两个小量的进一步比例。使用 [V3, DA11]，即对外部以整数度 $k$ 的相位接回的改动
$$
                     \Delta E_s\ge(\gamma(s)+\mu)k .                   \tag{B1}
$$
不要求有限总能或给定磁通。先按 (DA11) 取局部光滑规范。对仅有局部有限能的弱场，可在盘内以旋度的零边值流函数改取一阶 Coulomb 联络。改动相位的梯度乘原标量局部平方可积，因原联络乘标量为普通与协变导数之差，新联络与标量局部四次可积。故截断实相位合法。由度零局部变分得弱 Euler 方程，按首研第九节的盘内自举取光滑代表。记
$$
 F=|P|^2,\quad u=(1-F)/2,\quad Q=B-u,\quad
 \chi=(D_1+iD_2)P=D_+P,\quad\partial_+=\partial_1+i\partial_2 .
$$
**定理。** 满足 (B1) 的任意场列经任意平移，在局部规范下每个光滑子极限为真空或自对偶正单核。因而适用统一的约束场重构，中心最小间距趋于无穷。没有对场列作密度下界、晶格或平稳假设。

**局部界与价差。** [V2, DE 第 1 节、DI 第 1 节] 的局部估计与接回论证适用于有界参数的 (B1)，给出局部光滑规范下一致各阶内界，$F\le1$。$Q\le\epsilon/2$ 也从 $\Delta Q=F(Q-\epsilon u)+|\chi|^2$ 对超过此值的正部用有界次调和原理得到。若该正部为正常数，则 $P\equiv0$。正常态 $P\equiv0,B=b_0$ 由 [V2, DI] 的大圆改真空比较必须满足
$$
             s/8+b_0^2/2\le b_0(\gamma+\mu)/(2\pi).                   \tag{B2}
$$
由单核的光滑延拓 [V1, JR] 或变分夹逼，
$$
 \gamma(1+\epsilon)=\pi+\epsilon c_*+o(\epsilon),\qquad
 c_*=\tfrac18\int_{\mathbb R^2}(1-|P_1|^2)^2<\pi/2.                  \tag{B3}
$$
这里 $P_1$ 表示自对偶单核，严格性用 $\int(1-|P_1|^2)=4\pi$。因此在考虑的序列中最终 $\gamma+\mu<\pi\sqrt{s}$，(B2) 不可能。对每组这样的固定参数，任何给定 (B1) 场的 $F$ 在各单位盘的积分有正下界，否则平移抽取的极限在开盘上标量恒零，局部解析性给正常态。亦可不用唯一延拓，只要求某个固定半径的盘积分一致正，若不存在，则半径趋无穷的盘列给正常态。后者已够用，半径及正数暂可依赖参数。

对一切合法改动，自对偶配方给
$$
 \Delta E_s-\pi k
    =\tfrac12\int\Delta_{\rm ch}(|\chi|^2+Q^2)
                           +\tfrac{\epsilon}{8}\int\Delta_{\rm ch}(1-F)^2. \tag{B4}
$$
$\Delta_{\rm ch}$ 表示新量减旧量。若改动在外部指定规范扣除后连同各阶导数指数衰减，则在大圆截到外部规范，误差由有界内估计和指数尾趋零，(B4) 仍适用。可在移动的局部规范中作估计，故不需要全局势有界。

##### 一　临界点的屏蔽插入

极限场对固定紧改动仍满足 (B1) 的 $s=1,\gamma=\pi,\mu=0$ 版本，因可在较大固定盘内作光滑接回，再取局部极限。正常态由 (B2) 必为 $b_0=1/2$。对其他极限已经有 $Q\le0$。下面证明没有非自对偶的这种极限。

任取原点及 $0<\kappa<1$，解
$$
            -\Delta a+(F+\kappa)(1-e^{-a})=4\pi\delta_0 .
$$
令 $H=-\log|P_1|^2$ 为原点正自对偶单核的径向函数。以 $H(\sqrt{1+\kappa}\,r)$ 和 $H(\sqrt\kappa\,r)$ 为下、上解，用 $-\Delta+1+\kappa$ 的正逆从下解迭代。解有奇项 $-2\log r$，余项光滑，因 $e^{-a}=r^2$ 乘光滑因子可由椭圆估计自举。无穷远各阶导数指数衰减。作度 $+1$ 改动
$$
 \widetilde P=e^{i\theta-a/2}P,\qquad
 \widetilde A=A+d\theta+\nabla^\perp a/2 .
$$
原点奇项相消，新标量和联络均光滑。直接计算得
$\widetilde\chi=e^{i\theta-a/2}\chi$，$\widetilde Q=Q+\kappa(1-e^{-a})/2$。由 (B4) 和 $Q\le0$，
$$
 \int(1-e^{-a})|\chi|^2\le \kappa^2\int(1-e^{-a})^2/4\le\pi\kappa.
$$
末步用上解换元和 $\int(1-e^{-H})=4\pi$。由下解，任一固定盘上的因子有一致正下界，故 $\chi=0$。由 Euler 方程 $D_-\chi=QP$ 得 $Q=0$，用 $\chi=0$ 下非恒零标量的孤立零点性质即可。这一步不以局部磁通量有上限为前提。

因此原序列上 $\|Q\|_\infty=o(1)$，否则在违反点平移取极限。现在使用
$$
 \partial_+Q=\bar P\chi,\quad D_-\chi=(Q-\epsilon u)P,\quad
 (-D_A^2+B+F+Q-\epsilon u)\chi=\epsilon P\partial_+ u .                \tag{B5}
$$
第一式来自 $j=-\nabla^\perp B$，末式由第二式再作用 $D_+$。质量项 $B+F+Q-\epsilon u=u+F+2Q-\epsilon u$ 最终至少 $1/3$。由有界解的最大值比较及一致内估计，
$$
 \|\chi\|_\infty\le C\epsilon,\qquad
        |\chi|^2\le C\epsilon^2(-\Delta+1/3)^{-1} F .                  \tag{B6}
$$
第二式直接展开 $-\Delta|\chi|^2$，吸收一次 $|\chi|$ 并舍去非正项。比较可在平面上加任意小的向无穷发散的正上屏障如 $C+|x|^2$ 再取极限。

##### 二　把极限场的自对偶改动传回原场

这个步骤需特别小心。仅在固定大盘把极限场接回，接缝误差不一定小于 $\epsilon$。也不能先验使用 $-\Delta+F$ 在整列上一致可逆，可能出现正常态极限。

**传回引理。** 设原序列经平移在局部规范内趋于自对偶场 $V_\infty$，其中允许正常态。给定另一自对偶场 $W_\infty$，满足下列条件。

* 其标量非恒零，模不超过一，扣除无穷远相对度 $k$ 的角规范后，与 $V_\infty$ 之差及各固定阶导数指数衰减。导数在一致有界的局部标架中取。
* 两者在全平面均取光滑规范，在外域 $W_\infty$ 的代表已选到与 $e^{ik\theta}V_\infty$ 指数接近。

则
$$
 \frac18\int\big[(1-|P_{W_\infty}|^2)^2-(1-|P_{V_\infty}|^2)^2\big]
                              \ \ge\ c_* k .                           \tag{B7}
$$

**第一步，校正一阶标量方程。** 沿对角列取 $R\to\infty$ 足够慢，使半径 $2R$ 盘内原场与其极限的误差（取至五阶）小于 $e^{-10 R}$，且 $\epsilon\le e^{-10R}$。可在径向规范后再取局部有界标架，亦可在任一固定盘上先按极限场选定标架后作对角化。以 $W_\infty$ 置换半径 $R$ 内场，在宽一环带接到 $e^{ik\theta}V$，得到 $(P_0,A_0)$。令 $g$ 为 $e^{ik\theta}$ 在原点附近光滑截为零的复函数，$|g|\le1$，半径二以外不截断。由 (B5)、极限一阶方程及接缝估计，有某固定 $\beta>0$ 使
$$
 \|D_{A_0,+}P_0-g\chi\|_{2,\beta}
             +\|Q_0-Q\|_{2,\beta}=o(1),\qquad
 B_0+|P_0|^2\ge1/3 .
$$
这里 $\|\cdot\|_{m,\beta}$ 是乘以 $e^{\beta\sqrt{1+|x|^2}}$ 后的 $H^m$ 范数，带电量按 $A_0$ 计。两场在局部标架中有一致的有界系数和导数，圆周长度的多项式因子被指数衰减吸收。盘内 $Q,\chi$ 及各所需导数的小量也直接来自对角收敛。

记 $D_{A_0,+}$ 为 $D$。令
$$
   P_2=P_0+D^*\zeta,\qquad A_2=A_0+a,\qquad
   a_1+i a_2=i\overline{P_0}\zeta .
$$
这里 $a_j$ 指实一形式的分量。使 $D_{A_2,+} P_2=g\chi$ 的方程在零点的线性化为
$$
                 D D^*+|P_0|^2=-D_{A_0}^2+B_0+|P_0|^2 .
$$
其逆由正质量和协变一阶型在 $L^2$ 下有一致界。逐盘内估计求和给从 $H^2$ 到 $H^4$ 的一致界。以所取权重共轭，只增加系数及相应导数为 $O(\beta)$ 的一阶项，故 $\beta$ 足够小仍可逆。非线性为 $-i(a_1+i a_2)D^*\zeta$，逐盘乘积估计给小球收缩。因此可取 $\|\zeta\|_{4,\beta}=o(1)$。令 $V_2=|P_2|^2$，$f=2(Q-Q_2)$，则
$$
 |f(x)|\le o(1)e^{-\beta |x|},\qquad
 \|V_2-F\|_1\le C,\qquad
 V_2-F\longrightarrow |P_{W_\infty}|^2-|P_{V_\infty}|^2
                      \quad\text{于 }L^1 .                            \tag{B8}
$$
最后两项由初始接回、指数尾和所作加权校正得出。

**第二步，校正磁方程。** 作变换
$$
       P_3=e^{a/2}P_2,\qquad A_3=A_2-\nabla^\perp a/2 ,
$$
此处重用字母 $a$ 表示实函数。要求
$$
           -\Delta a+V_2(e^a-1)=f .                                   \tag{B9}
$$
则 $Q_3=Q$，$\chi_3=e^{a/2}g\chi$。在某个固定小盘中 $V_2\ge c>0$，因为 $W_\infty$ 非正常。对原序列中每个固定场，$-\Delta+V_2/2$ 还有可能依赖该场的正谱隙。确 $F$ 在某固定半径盘的积分一致正，$V_2$ 在无穷远对该固定场指数接近 $F$，加大盘半径可使每盘积分一致正。用盘内均值、Poincaré 不等式和有限重叠即得。

令 $w=(-\Delta+V_2/2)^{-1}|f|$。它非负，对每个固定场以某正速率指数衰减，由谱隙和小权重共轭即得。关键是
$$
              \|w\|_\infty+\int V_2 w+\|\Delta w\|_1=o(1).              \tag{B10}
$$
以 $V_2\ge c$ 的固定盘为中心，盘外取有界径向函数，径向导数为 $r^{-1}\int_r^\infty t e^{-\beta t}\,dt$，其负 Laplace 算子为 $e^{-\beta r}$。向盘内光滑延拓并加足够大常数，使函数正，且经 $-\Delta+V_2/2$ 作用在盘内也至少为一。乘 $o(1)$ 可控制 $|f|$，比较给一致小的上确界。积分线性方程给另两项。由 $e^v-1\ge v/2$ 和 $1-e^{-v}\ge v/2$ 对小 $v\ge0$ 成立，$\pm w$ 为 (B9) 上下解。可在大圆上取零边值单调迭代后取极限。解满足 $|a|\le w$，其导数也对固定场指数衰减，由局部椭圆估计。这一步没有用到整列统一的谱隙。

**第三步，代价。** (B8)–(B10) 给 $\||P_3|^2-V_2\|_1=o(1)$。故 (B4) 中势项的差积分趋于 (B7) 对应积分。为估计 $\chi$ 项，令 $G=(-\Delta+1/3)^{-1}$。由自伴性和 $Gw=3(w+G\Delta w)$，
$$
 \int w\,G F
   \le 3\int w F+9\|F\|_\infty\|\Delta w\|_1=o(1).
$$
用 (B8)–(B10) 控制 $\int wF$，无穷区域的积分可先对固定场截断或由正核交换次序。由 (B6) 及 $|g|\le1$，于是
$$
    \int(|\chi_3|^2-|\chi|^2)\le C\int w|\chi|^2=o(\epsilon^2).
$$
校正后的相对度仍为 $k$，(B1)、(B3)、(B4) 给 (B7)。证明完毕。

##### 三　排除正常态极限

若极限为正常态，取其径向规范 $P=0,A=r^2d\theta/4$。构造一个自对偶改动。给定 $h(0)=h_0>0$，求径向光滑解
$$
        h''+h'/r=1-e^{-h},\qquad h'(0)=0,\qquad
        P'=e^{-h/2},\quad A'=(rh'/2)d\theta .
$$
积分形式直接给局部存在及
$h_0+(1-e^{-h_0})r^2/4\le h\le h_0+r^2/4$，从而全局存在。$\int e^{-h}$ 随 $h_0>0$ 连续，$h_0\to\infty$ 时趋零，$h_0\downarrow0$ 时由局部收敛到零解而趋无穷。取其为 $4\pi$。由方程积分，$rh'/2=r^2/4-1$ 加高斯衰减尾，故满足传回引理且 $k=-1$。但
$$
 \tfrac18\int\big[(1-e^{-h})^2-1\big]<-\tfrac18\int e^{-h}=-\pi/2<-c_* .
$$
与 (B7) 矛盾。

这给出进一步的一致性。对原列各充分靠后场和其一切极限，任意单位盘上 $F$ 的积分有共同正下界，否则抽取极限在开盘上为正常态，自对偶一阶方程迫使处处正常。因此 $-\Delta+F$ 有一致的正谱隙。以后的自对偶极限只涉及这种场。

##### 四　自对偶场的逐点删除定理

令 $\Phi\in C^2[0,1]$ 凸，先减掉常数 $\Phi(0)$，再减线性项使 $\Phi(0)=\Phi'(0)=0$。记 $b(h)=1-e^{-h}$。设平面自对偶解满足 $F\le1$，每个单位盘上 $F$ 的积分有正下界。允许无限多个零点。取任一零点 $p$，重数至少一。

**逐点结论。** 存在只把 $p$ 的重数减一的自对偶场，记其模平方为 $F_0$。这是一项相对度 $-1$ 的指数局部改动，且
$$
 \int\big\{\Phi(1-F)-\Phi(1-F_0)\big\}
                 \ge\int\Phi(1-|P_1|^2).                              \tag{B11}
$$
若 $\Phi$ 严格凸且仍有零点，严格大于。差在积分内作，即使两项的各自积分无穷也适用。加回线性项时两边同加相同磁通代价。若用未归一化函数，右边被积函数写为 $\Phi(1-|P_1|^2)-\Phi(0)$。相比 [V1, JM1 式 (JM2)，证明见 JM3] 对固定总数的下界，这里比较的是在既有背景上再增加一个零点的代价。

###### 连续改变一个点源的质量

平移 $p=0$，置 $h=-\log F$。由一阶方程，$-\Delta h+b(h)$ 为每个零点按重数计的 $4\pi$ 点源。对 $0\le t\le1$ 解
$$
 -\Delta a_t+F(e^{a_t}-1)=4\pi(1-t)\delta_0,\qquad
                         h_t=h-a_t,\quad F_t=e^{-h_t}.
$$
这是把原点的一份单位质量改为 $t$，其余不动。取 $G_F=4\pi(-\Delta+F)^{-1}\delta_0$。它在原点为 $-2\log r+O(1)$，在无穷远指数衰减，用截断的对数奇项扣去点源，再用谱隙和小权重共轭即可构造；正性由比较原理。零和 $(1-t)G_F$ 为下、上解，因 $F=O(r^2)$，上解乘入 $F e^{(1-t)G_F}$ 后有界。在大盘上迭代（线性部分加足够大正常数以保持单调），再取极限，得唯一衰减解，奇项扣除后有局部 $W^{2,p}$ 界，对所有有限 $p$ 成立。唯一性用差方程比较。$h_t\ge0$ 由非负点源及无穷远 $\liminf h_t\ge0$，故 $F\le F_t\le1$。

在 $t=0$，$P_0=e^{-i\theta+a_0/2}P$，$A_0=A-d\theta-\nabla^\perp a_0/2$。标量的局部表达含因子 $x_1+i x_2$，联络奇项也相消。由 $F/r^2$ 光滑和方程，改动后场光滑且自对偶。指数尾满足 (B7) 的全部要求。若从原点单核出发，同一构造给单源的径向解 $H_t$，$H_0=0$，$H_1$ 为原单核对数模平方之负。对 $t>0$，$H_t>0$ 且严格径向递减，这是由 $(r H_t')'=r b(H_t)>0$ 和无穷远衰减得到。

对 $t'< t$，$h_t-h_{t'}$ 解带系数的线性点源方程，系数为 $F_\theta$ 的区间型平均（即在 $h_{t'},h_t$ 线段上平均 $e^{-x}$），介于 $F$ 和一之间。因此
$$
 0\le h_t-h_{t'}\le(t-t')G_F,\qquad
             \partial_t h_t=4\pi(-\Delta+F_t)^{-1}\delta_0
                         \quad(0< t<1).
$$
差商极限由该界、局部椭圆紧性和衰减解唯一性给出，点源系数在分布意义由共同可积上界传递。定义有界解
$$
              L_t A_t=F_t\Phi'(b(h_t)),\qquad L_t=-\Delta+F_t .
$$
有 $0\le A_t\le\Phi'(1)$，可用大盘零边值解取极限。唯一性由谱隙：对有界齐次解乘以衰减慢的指数权，小权共轭后的方程仍可逆。于是
$$
 \frac{d}{dt}\int\big[\Phi(b(h_t))-\Phi(b(h_0))\big]=4\pi A_t(0).         \tag{B12}
$$
确微分有可积上界 $C G_F$，可和积分交换，再用 Green 对称性，可从截断点源与大盘极限得到。单源的对应伴随解记为 $\mathcal A_t$。需证 $A_t(0)\ge\mathcal A_t(0)$。

###### 分数源下的梯度估计

固定 $0< t<1$，记 $H=H_t$，$v=-H'$，$k=b(H)/v$，$g(a)=v(H^{-1}(a))$。有
$$
               |\nabla h_t|\le g(h_t)                                 \tag{B13}
$$
于各无源点。以下核对分数质量及无穷远两个变化。

与 [V1, JM2] 相同，
$H''/H'=-1/r-k$，$k'=k^2+k/r-e^{-H}$。$k\sim r/(2t)$ 于零，$k'\to1/(2t)$，$k\to1$ 于无穷远。末者由 $v/H$ 的 Riccati 方程 $(v/H)'=(v/H)^2-(v/H)/r-b(H)/H$ 得到，在充分大处越过 $1+\delta$ 会向上爆破，低于 $1-\delta$ 会变负。因此 $g(a)\sim a$ 于小 $a$。任一 $k'=0$ 处有 $k''=-k/r^2-e^{-H}v<0$，且 $k\ge1$ 时 $k'>0$，故 $k'>0$ 处处。

比较原理给 $h_t\ge H$，因为相减后源非负，外圆上差至少为 $-H(R)$，令 $R\to\infty$。写 $\rho=H^{-1}(h_t)$。在质量为 $m\ge t$ 的源附近，
$\rho=C r^{m/t}(1+O(r))$，一阶导数由对数奇项加 $C^1$ 正则部和 $v(r)=2t/r+O(r)$ 给出。故梯度模上极限不超过一，$m=t$ 时用 $h_t\ge H$ 得 $C\le1$，若还有别源则常数严格小于一。后一严格性由差方程的正 Green 核或强最大值原理在该消去奇点后成立。

对逃向无穷的位置，$a_t$ 和一阶导数指数小，$h_t$ 来自原解的标量模乘 $e^{a_t/2}$。若 $h_t\to\infty$，则 $H^{-1}(h_t)$ 是 $F_t^{1/(2t)}$ 乘渐近正常数，导数由 $v(\rho)\sim 2t/\rho$ 及 $|\nabla\sqrt{F_t}|$ 一致有界得 $|\nabla\rho|\to0$。若 $h_t\to0$，原解的平移子极限在中心模一，由强最大值原理是真空，故各固定盘最终无源。将 $h_t$ 除以中心值，用 $\Delta h_t=(b(h_t)/h_t)h_t$ 的 Harnack 和内估计取正极限 $w$，$\Delta w=w,\ w(0)=1$。由 [V1, JM2] 的圆均值论证，$|\nabla w(0)|\le1$，因而 $\limsup|\nabla\rho|\le1$。

若 $w_0=|\nabla\rho|^2-1$ 上确界为正，则取趋近上确界的点，排除以上两端后在局部无源的光滑极限中成为正最大值。在最大点一个 Hessian 特征值为零，因 $\Delta\rho=1/\rho-(H''/H')w_0$，Bochner 展开给出
$$
 0\ge\tfrac12\Delta w_0=(2k/\rho+k')w_0+(2k/\rho+k^2+k')w_0^2>0.
$$
这证得 (B13)。若尚有其他源，在原点的穿孔小邻域内梯度比较严格。

###### 伴随解的凹性与单点比较

若 $\Phi$ 非零，记 $\mathcal A=\mathcal A_t$，则 $\mathcal A$ 是正的、严格径向递减的函数，在无穷远趋于零。趋零由单源指数尾及外域正质量比较，正性由正核。置 $G(a)=\Phi'(b(a))$。$G$ 非减，径向方程为
$$
        (r\mathcal A')'=r e^{-H}\big[\mathcal A-G(H)\big].
$$
若 $\mathcal A'$ 在某开区间为正，其左端（包括零）有 $\mathcal A\ge G(H)$，则 $\mathcal A$ 上升而 $G(H)$ 非增，导数不能回落到零，与尾界矛盾。因此 $\mathcal A'\le0$。实际上在 $r_0>0$ 取零时必有 $\mathcal A(r_0)=G(H(r_0))$。在 $r\ge r_0$，从该值和零斜率起解上式，对 $\mathcal A-\mathcal A(r_0)$ 的非齐次项 $G(H(r_0))-G(H(r))\ge0$，积分式迭代给 $\mathcal A\ge\mathcal A(r_0)$，也矛盾。

定义 $p(a)=\mathcal A(H^{-1}(a))$。有 $p'>0$，且
$$
       -g(a)^2 p''(a)=N(a):=b(a)p'(a)+e^{-a}(G(a)-p(a)).
$$
我们断言 $N(a)>0$。在 $G\ge p$ 时显然成立。在 $G< p$ 区间内，
$$
             N'+(b/g^2)N=e^{-a}(p-G+G')>0 .
$$
左端点若正则从正值出发。若左端点为零，$N\ge-e^{-a}p\to0$ 意指下极限非负，由积分因子从任意小正数起积分，因 $b/g^2\ge0$，仍给严格正性。故 $p''<0$。

把单源函数代入多源场。由 $\Delta h_t=b(h_t)$ 在无源区及 (B13)，
$$
 L_t p(h_t)=-p''(h_t)|\nabla h_t|^2-b(h_t)p'(h_t)+F_t p(h_t)
                \le F_t G(h_t).
$$
源点不另生质量。确 $p'$ 在无穷端趋零，因为 $p$ 有界递增且严格凹。更直接地，$\mathcal A'=O(r^{1+2t})$ 于零，$p'(H(r))=O(r^{2+2t})$。故 $p(h_t)$ 延拓为局部一阶函数，通量消失。与有界解 $A_t$ 比较（用正部和小指数权，或大盘正 Green 核），得到 $A_t\ge p(h_t)$。具体地，对有界次解的正部以衰减权平方乘自身测试，得带权函数的型值不超过权的对数斜率平方乘其平方积分，谱隙使正部为零。若尚有他源，不等式在穿孔小邻域严格，强最大值原理得
$$
                         A_t(0)>p(+\infty)=\mathcal A_t(0).
$$
将 (B12) 在 $0< t<1$ 积分即得 (B11) 和严格性。单位源质量从零到一所用的单源背景从真空到 $P_1$。线性项的变化由 $\int(F_0-F)=4\pi$ 给出，直接积分 $a_0$ 方程即可。

##### 五　回到联合极限

若非正常极限有两个或更多零点（重数计），用 (B11) 取 $\Phi(v)=v^2$ 删除其中一枚，代价严格小于 $-c_*$，违反 (B7)。若无零点，$h=-\log F$ 是非负次调和函数，且 $\Delta h\le1$。任意单位盘中某点 $F\ge c$，用稍大盘的非齐次 Harnack 估计得 $h$ 全局有界，故常数且为零。若仅一零点，删除后无源，删除提高 $F$ 并保留单位盘下界，故删后为真空。此时原解是单源解，由 [V1, JM5] 的唯一性，或在两个单源解之差的线性方程中用正谱隙即得。由自对偶方程，磁场及相位速度随模确定，剩下的是规范自由度。这就证明了本节的稀薄性定理。

#### 临界耦合与大间距联合极限中的精确降维

##### 一　命题

用 [V1, JR2] 的正单核支 $(p_s,a_s)$，其能量为 $\gamma(s)$。由 [V1, JR7] 的一度结论及正文定理 A，在以下右邻域上这就是正文的正单核。单核的模、磁场、磁流与模亏分别记为 $f,B,j,t=1-f^2$，其中 $j=\Im(\bar p_sD_{a_s}p_s)=-\nabla^\perp B$。令
$$
 \begin{gathered}
 \delta=s-1,\qquad m=\sqrt s,\qquad
 H_s=(-\Delta+s)t=2|D_{a_s}p_s|^2+s t^2,\qquad
 M_s=(-\Delta+1)B,\\
 c_s=\frac1{2\pi}\int e^{x_1}M_s(x)\,dx,\qquad
 c_t(s)=\frac1{2\pi}\int e^{m x_1}H_s(x)\,dx,\\
 A_s=2\pi c_s^2,\qquad D_s=\frac{\pi}{2}c_t(s)^2,\qquad
 W_s(r)=A_s K_0(r)-D_s K_0(mr).
 \end{gathered}
 \tag{J1}
$$
这里 $M_s$ 为 [V3, DA2] 的磁源，$c_t$ 与 (N27) 一致。$\delta$ 在本节仅指耦合偏差。令 $X$ 为平面任意局部有限点组，写 $\ell_{ij}=|i-j|$，$d$ 为点距下界，至多一点时可取 $d=\infty$。位置导数 $D_X^k$ 作用在 $k$ 个独立的逐点有界速度上，速度的 $\ell^\infty$ 范数各至多一。下文对 $0\le k\le2$ 一致成立。

**定理。** 有固定 $\delta_0>0,d_0,C,c>0$，当 $1\le s\le1+\delta_0,\ d\ge d_0$ 时，(DA4) 的局部唯一解给出 $U_s[X]=U_s^0[X]+w_s[X]$，具备 DA1 的对称性、磁周期性、每核一个简单正零点及 DA4 的反向刻画。所有邻域和界可对该闭区间统一选取。有限点组满足
$$
 E_s(U_s[X])=\gamma(s)\#X+\sum_{i< j}W_s(\ell_{ij})
                         +\sum_{i\in X}G_{i,s}(X).
 \tag{J2}
$$
$G_{i,s}$ 对任意上述点组定义，刚体及重标号不变，单点组上为零。若 $X,X'$ 在 $D_R(i)$ 内重合，且各速度在此处相同，则
$$
 \begin{aligned}
 |D_X^k G_{i,s}(X)|&\le C\delta\,e^{-1.20d},\\
 |D_X^k G_{i,s}(X)-D_{X'}^k G_{i,s}(X')|
        &\le C\delta\,e^{-1.20d-cR}.
 \end{aligned}
 \tag{J3}
$$
第二式取共同分离下界。除以 $\delta$ 后在 $s=1$ 处连续延拓，延拓的一阶 $s$ 导数也满足去掉 $\delta$ 的同一界。没有对 $\delta d$ 的任何要求。

记
$$
          I_{i,s}(X)=\tfrac12\sum_{j\ne i}W_s(\ell_{ij})+G_{i,s}(X) .
$$
在边长 $L\ge1$ 的任意平移方窗 $Q_L$，
$$
 \begin{aligned}
 E_s(U_s[X];Q_L)
     &=\sum_{i\in X\cap Q_L}(\gamma(s)+I_{i,s}(X))+O(L+1),\\
 \int_{Q_L} B[U_s[X]]
     &=2\pi\#(X\cap Q_L)+O(L+1).
 \end{aligned}
 \tag{J4}
$$
更精确地，令 $j[U]$ 为物理磁流，定义
$$
 \mathcal D_s[U]=e_s(U)-\frac{\gamma(s)}{2\pi}B[U]
                                  -\tfrac12\operatorname{curl}j[U].
$$
有
$$
            \int_{Q_L}\mathcal D_s[U_s[X]]
               =\sum_{i\in X\cap Q_L}I_{i,s}(X)+O(\delta(L+1)).
 \tag{J5}
$$
周期平均或平移不变律的单位面积期望上均可去掉边界项。若两组只在有界区内相差有限个点，移动也按先删后添计，$k$ 为净增数，则
$$
 \int_{\mathbb R^2}(e_s(U_s[X'])-e_s(U_s[X]))
   =k\gamma(s)+\sum_{i\in X'} I_{i,s}(X')-\sum_{i\in X} I_{i,s}(X).
 \tag{J6}
$$
右端对共同点逐项作差后绝对收敛。磁通差为 $2\pi k$，能差可由允许的有界改动任意精度逼近。(J3) 还给出 (DG2) 形式的光滑有限范围展开，见第七节。

##### 二　临界端一致的单核尾

以后 $\partial_s^j$ 均允许 $0\le j\le2$，并可与所需有限阶空间导数及两次位置导数混合。缩小 $\delta_0$ 保证 $m\le1.05$。[V1, JR2] 的加权隐函数法在临界端给出光滑单核支，所有这些 $s$ 导数在某个固定小指数权下有界。外域径向方程将指数提高到
$$
 |\partial_s^j\partial_x^\alpha(1-f)|+
 |\partial_s^j\partial_x^\alpha((1-a_{\rm rad})d\theta)|
                      \le C_\alpha e^{-0.98|x|}\quad(|x|\ge1),
 \tag{J7}
$$
其中 $a_s=a_{\rm rad}d\theta$。给出提高导数尾的理由。置 $k_0=1-f,\ q=(1-a_{\rm rad})/r$，则
$$
 (-\Delta_r+s)k_0=fq^2+s(3-k_0)k_0^2/2,\qquad
 (-\Delta_r+1+r^{-2})q=(1-f^2)q .
$$
零阶尾由 (JR5) 为 $O(e^{-r}/\sqrt{1+r})$。微分一次时右端含最高导数的项还有一个零阶尾，最高导数已有小指数衰减。左端微分移到右侧仅多 $-k_0$。故源至多 $Ce^{-r}$，外域用 $C'e^{-0.99r}$ 比较正负两侧。二次微分时同理，右侧至多 $Ce^{-0.99r}$，再以 $C'e^{-0.98r}$ 比较。固定外圆的边值由隐函数法控制，各导数在无穷远趋零。单位区间内估计及方程微分给出 (J7)。原点附近直接用光滑标架，所得紧盘界一致。

因此 $t,B,j,D_{a_s}p_s$ 在外域的真空标架中有同一指数界，$M_s,H_s$ 有 $Ce^{-1.96r}$ 界，包括上述各阶导数。磁源用
$M_s=tB+2ff'(1-a_{\rm rad})/r$。
于是 (J1) 的系数均为 $C^2$。在 $s=1$，自对偶方程给
$$
            t=2B,\quad H_1=2M_1,\quad c_t(1)=2c_1,\quad
                       A_1=D_1>0,\quad W_1\equiv0.
 \tag{J8}
$$

下面两种径向交叉积分用同一个公式。若 $Y_s=M_s*M_s$ 或 $H_s*H_s$，取 $\ell=1$ 或 $m$，则
$$
 \frac{K_0(\ell|\cdot|)}{2\pi}*Y_s
    =\frac{K_0(\ell r)}{2\pi}\int e^{\ell x_1}Y_s(x)\,dx+\mathcal E_s(r),
 \qquad |\partial_s^j\partial_r^k\mathcal E_s(r)|\le C e^{-1.75 r}
 \quad(r\ge1,\ k\le2).
 \tag{J9}
$$
确 $Y_s$ 含上述导数均为 $O(e^{-1.92r})$，由卷积留出指数 $0.04$ 积分即得。径向 Green 公式将余项写为
$$
 -K_0(\ell r)\int_r^\infty I_0(\ell u)Y_s(u)u\,du
   + I_0(\ell r)\int_r^\infty K_0(\ell u)Y_s(u)u\,du .
$$
利用 $I_0,K_0$ 及固定阶导数在 $r\ge1$ 的标准指数界，$\ell\le1.05$ 保证积分余量一致。对 $s,r$ 微分仅损失固定次数多项式，故有 (J9)。指数矩的卷积公式给磁首系数 $2\pi c_s^2$、标量首系数 $2\pi c_t(s)^2$，标量项下文还乘 $-1/4$。

##### 三　对参数一致的约束解

**局部标架与残差。** 在离所有核至少二的外域取 $U_s^0=(\prod f_i,-\sum v_i)$，其中 $v_i=(1-a_{{\rm rad},i})d\theta_i$。半径四的核盘取本核光滑标架，过渡为对应极角，故不随 $s$ 变化。所有无穷乘积和局部光滑收敛，因对每个 $\beta>0$ 有
$\sup_x\sum_i e^{-\beta r_i}\le C_\beta$，$r_i=|x-i|$。对位置微分按 DA3，用在半径五盘内平移、半径七外不动、其间平滑插值的微分同胚将移动后的标架拉回。在重叠环上过渡相位完全相同。抽象表示不需在无限组上对无穷角相位求和。

写 $F_i=f_i^2,\ t_i=1-F_i,\ K_i=|D_{a_i}p_i|^2$。乘积 Euler 残差 $R_s=E'_s(U_s^0)$ 在光滑乘积标架的公式为
$$
 \begin{split}
 (R_s)_P&=\tfrac{s}{2}(\textstyle\sum t_i-1+\prod F_i)P^0
       -2\sum_{i< j}(D_{a_i}p_i\cdot D_{a_j}p_j)\prod_{k\ne i,j}p_k,\\
 (R_s)_A&=\sum_i j_i(1-\prod_{k\ne i} F_k).
 \end{split}
$$
复向量点乘为双线性。无穷组逐局部标架用同式。每项有两个不同的尾，$\sum t_i-1+\prod F_i$ 从二次起。对各类导数仍可按两个不同尾估计，未求导因子用 $\prod (1+C e^{-0.98r_i})\le C$，导数落在额外因子上时，其可和性给同一常数。光滑核盘上本核因子用有界性即可。因为 $r_i+r_j\ge d$，留 $0.08$ 用于求和，即得每个固定阶局部范数 $O(e^{-0.90d})$。矩条件仍为
$$
 C_i(V)=\int \psi(x-i)(x-i)|P_V(x)|^2\,dx,\qquad
 G w=\Im(\overline{P^0}\xi)-\operatorname{div}\alpha ,
$$
其中 $\psi$ 如 DA3。$C_i(U_s^0)$ 在移心后的盘上扣掉本核即有同样的残差界。上述界均含 $\partial_s^j D_X^k$。在移动坐标中先拉回整个 Euler 残差再求导，避免对已经消掉的单核方程另计一阶项。

**一致可逆与平滑性。** 记 $D=C'(U_s^0)$。单核临界端的 $Q=E_s''+G^*G$ 在两协变平移正交补上有 (JR3) 的正隙，矩在平移上的微分为
$2\pi\int\psi(r)r^2 f f'\,dr$ 倍单位阵，在 $s=1$ 严格正。分解平移与其正交补，得到 $Q+|D|^2\ge c\|\cdot\|_{H^1}^2$。由 (JR4) 及局部乘法估计，该界在右邻域一致。多核按 DA3 或 (N13)–(N15) 取固定大半径 $L,2L$ 盘与外域的平方和分割。核盘系数误差 $O_L(e^{-c d})$，外域与质量至少一的真空型之差 $O(e^{-c L})$ 倍一阶范数平方，截断代价 $O(L^{-2})$ 倍零阶范数平方。先取 $L$ 大再取 $d_0$ 大，得到
$$
 \langle (E_s''(U_s^0)+G^*G)w,w\rangle+\|Dw\|_2^2
                 \ge c\|w\|_{\mathcal H}^2 .
$$
$\mathcal H$ 用背景协变标量导数和联络差普通导数。在各自核盘用 $(P^0\psi(x-i)(x-i)\cdot b_i,0)$ 构造 $D$ 的右逆，因所得二阶矩阵一致正定。故 (DA4) 在 $(0,0)$ 的微分
$$
 \mathcal A_s=
 \begin{pmatrix}E_s''(U_s^0)+G^*G&D^*\\D&0\end{pmatrix}
$$
从 $\mathcal H\oplus\ell^2$ 到 $\mathcal H^*\oplus\ell^2$ 一致可逆。确先减右逆像，在 $\ker D$ 上解强制方程，再读出乘子。标量规范算子 $-\Delta+|P^0|^2$ 也有一致正隙。可在每个固定小盘用 $\|P^0\|_2\ge c>0$ 控制均值，其余用 Poincaré。该盘下界由删去至多一个更小核盘和 (J7) 的乘积下界得到。

为明示局部常数，取 $\rho=\exp(-\sigma\langle x-y\rangle)$，$\langle x\rangle=\sqrt{1+|x|^2}$，同时以 $\rho(i)$ 乘离散坐标。弱式中对两梯度展开，共轭差的算子范数至多 $C\sigma$，矩只用支集上权比 $1+O(\sigma)$。故 $\sigma>0$ 固定足够小时，共轭后仍有一致逆。紧支数据先得到 $\|\rho w\|_{\mathcal H}+\|\rho\lambda\|_2$ 的加权界，再截断任意一致局部数据并用加权 Cauchy 收敛，得一致局部逆。反之任何一致局部齐次解乘权属于全局空间，故为零。局部椭圆估计逐盘升阶，给 $H^{a+2}_{\rm ul}\oplus\ell^\infty$ 到 $H^a_{\rm ul}\oplus\ell^\infty$ 的一致逆界，任意所需整数 $a\ge0$ 均可。此法同样用于标量规范算子。

在 $H^{a+2}_{\rm ul}\oplus\ell^\infty$（先取 $a\ge2$）的小球上，(DA4) 的非线性及参数导数一致有界。乘法估计逐盘成立，位置按上述拉回，变系数主部也为光滑映射。故有一致小球中唯一的解 $(w_s,\lambda_s)$，并且
$$
 \|\partial_s^j D_X^k w_s\|_{H^{a+2}_{\rm ul}}+
 \|\partial_s^j D_X^k\lambda_s\|_{\ell^\infty}
          \le C_a e^{-0.90d}\qquad(0\le j,k\le2).
 \tag{J10}
$$
确令方程为 $\mathcal A_s v+F_s+N_s(v)$，$N_s$ 从二次起，$F_s$ 为零点残差，先作一致压缩，再对参数逐阶微分。线性化是 $\mathcal A_s$ 的小扰动，纯参数项由 $F_s$ 的残差界控制，其余项含 $v$ 或其低阶导数。提高空间阶后可回到固定物理坐标求导。沿 $U_s^0+w_s$ 的紧支规范方向测试得
$(-\Delta+\Re(\overline{P^0}(P^0+\xi)))Gw_s=0$，
由同一逆界知 $Gw_s=0$。于是物理梯度恰为 $-C'(U_s[X])^*\lambda_s$。

若两组及速度在 $D_R(y)$ 重合，局部标架在较小盘内相同，各背景及其混合导数在 $D_{3R/4}(y)$ 差为 $O(e^{-cR})$。两解相减，用平均微分，截于 $D_{R/2}(y)$，并以相同截断乘离散量。平均微分是第一组线性化的小扰动，在外部接回第一组算子。误差由内盘指数小的系数差及截断环加宽固定量上的一致有界项组成。取上述中心为 $y$ 的权，得 $D_1(y)$ 内差为 $O(e^{-c'R})$。对混合导数归纳，把内盘缩半，内盘用低阶差的结论，外部用权，有限次后仍有固定正指数。有限小 $R$ 用一致界即可。这也说明对空组比较可得 $w_s$ 及导数离核的指数衰减。

**反向表示。** 由局部唯一性得刚体、重标号及磁周期对称。单核在零点的雅可比一致可逆，核外模有下界，(J10) 给出每核一个简单正零点。若 $s_j$ 在该闭邻域内收敛且真实整平面解的任意平移均有模规范局部光滑收敛子列，各极限为相应参数的真空或正单核，则仍有 DA4 的结论。确零点必须简单正向、间距发散，否则移向坏点或最近点对矛盾。到所有零点距离发散时极限只能是真空。由矩的统一非退化性，在各零点附近唯一取 $o(1)$ 位移使中心矩消失。核盘取光滑单核近似标架，外域以实际标量单位相位取真空标架。在 $2< r<4$ 的公共环带，两标架过渡除以规定角相位后光滑趋一，取小实提升后用径向截断在两侧分摊，得到与背景相同的过渡。一致局部误差趋零，再用 $-\Delta+|P^0|^2$ 的一致局部逆及隐函数法取 $G=0$。于是以零乘子满足 (DA4)，由唯一性得所求。无核情形同理。

##### 四　临界端的约束解恰为自对偶场

先固定有限 $X$，所有构造的局部界与点数无关。此节取 $s=1$。对任意稀薄零点组 $Y$ 记临界乘积为 $(P_Y,A_Y)$，$F_Y=|P_Y|^2$。它已满足 $(D_1+iD_2)P_Y=0$。另一方程的两倍残差为
$$
            b_Y=\sum_{i\in Y}t_i-1+F_Y=O(e^{-0.90d_Y}).
$$
解实方程
$$
                      -\Delta u+F_Y(1-e^{-u})=b_Y .
 \tag{J11}
$$
$-\Delta+F_Y$ 的一致逆及残差小量给唯一小解，任意固定阶 $H^a_{\rm ul}$ 范数和位置前两阶导数均为 $O(e^{-0.90d_Y})$。确 $F_Y$ 是处处光滑的实乘积，位置微分无需移动标架，$b_Y$ 的各导数仍有两个不同的尾。用第三节同样压缩及微分即可。令
$$
       \widehat P_Y=e^{-u/2}P_Y,\qquad
       \widehat A_Y=A_Y+\tfrac12\nabla^\perp u .
$$
第一自对偶方程仍成立，第二个方程
$2\operatorname{curl}\widehat A_Y=1-|\widehat P_Y|^2$
恰是 (J11)。

现在让 $Y=X+h$，以原定 $X$ 的中心矩测试 $\widehat U_Y$。映射
$$
 h\longmapsto \left(\int \psi(x-i)(x-i) F_{X+h}(x)e^{-u_{X+h}(x)}\,dx\right)_{i\in X}
$$
在零处为 $O(e^{-0.90d})$，在固定小球内对 $h$ 的微分为
$-\ell_0 I+O(\|h\|_\infty+e^{-0.90d})$，
$\ell_0=2\pi\int\psi(r)r^2 f_1(r)f'_1(r)\,dr>0$。这是核盘内保留本核，其余乘积因子及 $u$ 用上段导数估计所得，误差按 $\ell^\infty$ 算子范数计。故有 $\|h\|_\infty\le C e^{-0.90d}$ 使全部矩消失。

比较时空间点保持不动。为消除各角相位的长尾，对 $Y$ 的场使用全局实规范
$$
       \Theta_h(x)=\sum_{i\in X}\int_0^1 a_{i+\theta h_i}(x)\cdot h_i\,d\theta .
$$
沿 $\theta h$ 求导，移相后乘积标量的导数为移相乘
$-\sum_i(h_i\cdot D_{a_{i+\theta h_i}}p_{i+\theta h_i})\prod_{j\ne i}p_{j+\theta h_j}$，
联络导数为 $-\sum_i\iota_{h_i}da_{i+\theta h_i}$。由 (J7) 及分离求和，连同所需局部协变空间导数，均为 $O(\|h\|_\infty)$。高阶时先以移动后联络作协变导数，再用已控联络差换回固定联络。故移相后 $\widehat U_Y$ 在 $X$ 的标架中距临界乘积一致局部 $O(e^{-0.90d})$。再取一个小实规范使 $G=0$，不改矩条件。自对偶场满足 Euler 方程，于是以零乘子满足 (DA4)。局部唯一性给
$$
        U_1[X]\ \text{自对偶},\qquad \lambda_1[X]=0 .
 \tag{J12}
$$
对无限 $X$ 用有限截断和第三节的局部比较传递 (J12)。这同时适用于周期组，无须在环面上重解零点方程。特别对所有点组有点态恒等式
$$
         e_1(U_1[X])=\tfrac12(B[U_1[X]]+\operatorname{curl}j[U_1[X]]) .
 \tag{J13}
$$
此处使用 [V1, JT1] 的未截模平方配方，$\gamma(1)=\pi$。

##### 五　精确分离两个传播尺度

定义单核两两交叉密度
$$
 \begin{split}
 \mathcal K_{ij,s}={}&\nabla B_i\cdot\nabla B_j+B_i B_j\\
  &+\tfrac14(\nabla t_i\cdot\nabla t_j+s t_it_j)
                          -\tfrac14(H_i t_j+t_i H_j) .
 \end{split}
 \tag{J14}
$$
等式中 $H_i$ 是 (J1) 的标量源平移。由分部积分及 (J9)，
$$
 \begin{split}
 \int\mathcal K_{ij,s}
 &=\int M_i B_j-\tfrac14\int t_i H_j\\
 &=W_s(\ell_{ij})+E_{2,s}(\ell_{ij}),\qquad
 |\partial_s^j\partial_r^k E_{2,s}(r)|\le C e^{-1.75 r}
 \quad(0\le j,k\le2,\ r\ge1).
 \end{split}
 \tag{J15}
$$
确相应的两积分是 $K_0/(2\pi)$ 对 $M_s*M_s$、$K_0(m|\cdot|)/(2\pi)$ 对 $H_s*H_s$ 的卷积。临界时 $E_{2,1}=0$。实际上代入 $t=2B$ 可见 $\mathcal K_{ij,1}=\tfrac14\Delta(t_i t_j)$，故临界交叉积分为零。

定义
$$
 \mathcal R^0_{s,X}=e_s(U_s^0[X])-\sum_i e_s(U_{s,i})
                                  -\sum_{i< j}\mathcal K_{ij,s}.
$$
核对所有两点项。动能的自项为 $\frac12 K_i\prod_{k\ne i}F_k$，交叉项为
$(\frac14\nabla t_i\cdot\nabla t_j+j_i\cdot j_j)\prod_{k\ne i,j}F_k$。
$j_i\cdot j_j=\nabla B_i\cdot\nabla B_j$。势能为 $s(1-\prod F_i)^2/8$。故扣除两个磁交叉后，只含两指标的其余项为
$$
 \tfrac14\nabla t_i\cdot\nabla t_j-\tfrac12(K_i t_j+K_j t_i)
 +\tfrac{s}{8}(2t_i t_j-2t_i^2t_j-2t_it_j^2+t_i^2 t_j^2).
$$
用 $H_i=2K_i+s t_i^2$，恰为 (J14) 的标量部分加 $s t_i^2t_j^2/8$。因此 (N36) 的分离在临界端无需任何依赖 $m-1$ 的指数损失。

以 $q_i=e^{-0.98r_i}$，余下各项均由
$$
       C\left(\sum_{i< j} q_i^2 q_j^2+
                \sum_{i< j< k}q_iq_jq_k\right)
       \le C'e^{-1.35d}
 \tag{J16}
$$
控制，包括 $\partial_s^j D_X^k$。确势能展开中每一余项至少含三个不同指标，任选三个后，其余绝对求和由 $\prod(1+Cq_i)^2\le C'$ 控制。微分时指定被求导的额外指标，总和至多多出固定次幂的 $1+\sum q_i$。动能项用相同做法。各量均在原点光滑，未除以单核模。最后用 $r_i+r_j+r_k\ge3d/2$，留 $0.08$ 指数供绝对求和。

记 $U^0=U_s^0[X],\ w_s=(\xi_s,\alpha_s)$，定义
$$
 \mathcal R_{s,X}=\mathcal R^0_{s,X}+\langle R_s,w_s\rangle
           +e_s(U^0+w_s)-e_s(U^0)-D e_s(U^0)[w_s].
 \tag{J17}
$$
点态配对用实内积。由 (J10)，右侧新增项连同混合导数均为 $O(e^{-1.80d})$。若两组在 $D_R(x)$ 内重合，所有参与量的差及指定混合导数的差均为 $O(e^{-cR})$，由第三节的局部比较和 (J7) 得出。与空组比较，再与 (J16) 的界作几何插值，得到某固定 $\sigma>0$ 使
$$
 \begin{aligned}
 |\partial_s^j D_X^k\mathcal R_{s,X}(x)|
   &\le C e^{-1.28d-\sigma\operatorname{dist}(x,X)},\\
 |\partial_s^j D_X^k\mathcal R_{s,X}(x)
       -\partial_s^j D_{X'}^k\mathcal R_{s,X'}(x)|
   &\le C e^{-1.28d-\sigma R}
       \quad(X=X'\text{ 于 }D_R(x)).
 \end{aligned}
 \tag{J18}
$$
第二行仍要求重合处的速度相同。空组的密度直接置零。

##### 六　逐点扣除临界项与全平面恒等式

令 $\varphi_i(x)=e^{-\langle x-i\rangle}$，$\omega_i=\varphi_i/\sum_{j\in X}\varphi_j$。先定义未经临界扣除的余项
$$
 \widetilde G_{i,s}(X)
      =\tfrac12\sum_{j\ne i}E_{2,s}(\ell_{ij})
                            +\int\omega_i\mathcal R_{s,X}.
 \tag{J19}
$$
$\partial_s^j D_X^k\widetilde G_{i,s}$ 满足 (J3) 中去掉 $\delta$ 后的界。两体余项由 (J15) 直接得到，对重合组外部的点对用 $\ell_{ij}\ge\max(d,R)$ 即有余量。对积分项，位置导数作用在权重上至多给 $C\omega_i$，因为各 $\varphi_i$ 的两阶导数分别由 $C\varphi_i$ 控制。写 $l=|x-i|$。当 $\operatorname{dist}(x,X)\ge l/2$，用 (J18) 第一行。其余情形 $\omega_i\le C e^{-l/2}$。故被积函数及导数受 $Ce^{-1.28d-c l}$ 控制。两组在 $D_R(i)$ 内重合时，$l\ge R/4$ 的积分直接用此界。在 $l< R/4$ 处，分母下界为 $e^{-1-R/4}$，所有外部权重连同两次导数的和至多 $C e^{-R/2}$，由距 $x$ 至少 $3R/4$ 即得。故两分母的相对差及导数由 $Ce^{-R/4}$ 控制，分式求导同样成立。再在 (J18) 第二行取 $R/2$，面积因子可由稍小的指数吸收。单点时修正与乘积余项均为零。

现在取
$$
              G_{i,s}(X)=\widetilde G_{i,s}(X)-\widetilde G_{i,1}(X).
 \tag{J20}
$$
由上述参数导数估计，(J3) 立即成立。实际上
$G_{i,s}/\delta=\int_0^1\partial_s\widetilde G_{i,1+\theta\delta}\,d\theta$
（被积符号指在给定参数处的偏导），故归一化后的可微性及其局部性也已证明。这里并未假定 $\widetilde G_{i,1}$ 逐点消失。下面用分布恒等式同时证明有限点组、无限平均和有限改动时该扣除恰当。

记 $\mathfrak q(a)=(a_2,-a_1)$，故 $\operatorname{div}\mathfrak q(a)=\operatorname{curl}a$。定义归属于 $i$ 的密度及全局向量场
$$
 \begin{split}
 D_{i,s}(x)={}&e_s(U_{s,i})-\frac{\gamma(s)}{2\pi}B_i
          +\tfrac12\sum_{j\ne i}\mathcal K_{ij,s}
          +\omega_i\mathcal R_{s,X},\\
 \mathcal V_{s,X}={}&
 \Re\big(\overline{D_{A^0}P^0}\,\xi_s\big)
 +\Big(B^0-\frac{\gamma(s)}{2\pi}\Big)\mathfrak q(\alpha_s)
                         -\tfrac12\mathfrak q(j[U_s[X]]) .
 \end{split}
 \tag{J21}
$$
全部量都与局部标架无关。一阶能量变分分部公式给
$$
 D e_s(U^0)[w_s]=\langle R_s,w_s\rangle+
 \operatorname{div}\big(\Re(\overline{D_{A^0}P^0}\,\xi_s)
                               +B^0\mathfrak q(\alpha_s)\big).
$$
又 $B[U_s[X]]=\sum B_i+\operatorname{curl}\alpha_s$。由 (J17)、(J21)，有
$\mathcal D_s[U_s[X]]=\sum_i D_{i,s}+\operatorname{div}\mathcal V_{s,X}$。
在临界端该密度由 (J13) 恒为零，故恰有
$$
 \begin{split}
 \mathcal D_s[U_s[X]]
    &=\sum_i(D_{i,s}-D_{i,1})+
                       \operatorname{div}(\mathcal V_{s,X}-\mathcal V_{1,X}),\\
 \int_{\mathbb R^2}(D_{i,s}-D_{i,1})&=I_{i,s}(X).
 \end{split}
 \tag{J22}
$$
第二行用 (J8)、(J15)、(J19)–(J20) 及单核总磁通 $2\pi$。这一步保留了临界密度中磁流的边界项，因而对无限组也能在除以 $s-1$ 后比较。

由 (J7)、(J10)、(J18)–(J21)，有
$$
 |D_{i,s}(x)-D_{i,1}(x)|\le C\delta e^{-c|x-i|},\qquad
 |\mathcal V_{s,X}-\mathcal V_{1,X}|\le C\delta.
 \tag{J23}
$$
后者还有离点组的指数尾，由与空组比较得到。对方窗积分 (J22)，用 (J23) 将在窗内的中心的积分延到全平面，窗外中心则直接估计进入窗内的尾。两种误差用离边界距离的指数求和均为 $O(\delta(L+1))$。例如距方窗边界在 $[a,a+1)$ 的内外层中心数至多 $C(L+a+1)$，由分离即得。分部项也由 (J23) 给相同界，得 (J5)。对 $\sum B_i+\operatorname{curl}\alpha_s$ 同样处理，再加回磁流通量即得 (J4)。有限组令窗增至全平面时，上述点密度与边界向量的指数尾给精确 (J2)。磁周期组或平移不变律取期望，因被积量有界且局部连续可测，除以面积令 $L\to\infty$ 得精确平均式。可测性也可由有限组截断的局部一致逼近给出。

**有限改动。** 设 $K$ 是含全部改动的有界闭盘。对每个共同中心 $i$，(J21) 中 $D_{i,s}-D_{i,1}$ 在新旧组上的差满足
$$
 \left|(D'_{i,s}-D'_{i,1})-(D_{i,s}-D_{i,1})\right|
 \le C\delta e^{-c(|x-i|+\operatorname{dist}(i,K))}.
 \tag{J24}
$$
确先对 $\partial_s D_{i,s}$ 证明。写 $R=\operatorname{dist}(i,K)$，当 $|x-i|\ge R/4$ 用 (J23) 之前的单中心尾界，余下情形沿用 (J19) 的分母比较及 (J18)。两体项仅改动外点，$\partial_s\mathcal K_{ij,s}$ 受 $Ce^{-0.98(r_i+r_j)}$ 控制，求和有相同界。减小 $c$ 后积分参数即得 (J24)。向量场之差及参数导数由局部性受 $Ce^{-c\operatorname{dist}(x,K)}$ 控制，同样适用于磁流及修正联络。故对两组的 (J22) 相减后积分可以交换求和，分部通量在无穷远消失。磁通差按上述分解正好是 $2\pi k$，得 (J6)。

在远离 $K$ 的共同真空标架及共同核标架内，新旧场之差连同固定阶导数指数小。过渡只涉及共同核，故两线丛在外域有此一致的同构。取大圆外宽一环带，在新丛内将新场截断接到经此同构拉回的旧场，外域只作圆值规范。额外能差 $O(L e^{-cL})$（固定改动后令环半径 $L$ 增大）。通量差为外域规范度的 $2\pi$ 倍且趋于 $2\pi k$，故最终次数恰为 $k$。对每个给定 $\delta>0$，环可取到使误差小于任意指定的 $\delta$ 倍正数。无需改动场的真实零点作相位除法。

##### 七　有限范围展开与两体势的联合尺度

**光滑有限范围。** 取大尺度 $r$，要求 $d\ge(1-1/30)r$。对每个根 $i$，令 $T_l$ 为保留 $i$、对其余点独立地以概率 $\chi(\ell_{ij}/(lr))$ 保留时 $G_{i,s}$ 的期望，$l\ge1$。光滑截断 $\chi$ 取值于 $[0,1]$，在 $[0,1]$ 恒为一，在 $[2,\infty)$ 恒为零。定义 $T_0=0$。因 (J3)，$T_l\to G_{i,s}$。令 $G_{i,s,l}=T_l-T_{l-1}$，则每项只依赖 $2lr$ 以内的相对组，对各坐标的绝对导数分量和有
$$
 |G_{i,s,l}|+\sum_a|\partial_aG_{i,s,l}|+
       \sum_{a,b}|\partial_a\partial_b G_{i,s,l}|
     \le C\delta(1+r+l)^C e^{-1.12r-c'lr}.
 \tag{J25}
$$
其中 $c'>0$ 可取足够小。确 $l\ge2$ 时，两种保留均包含半径 $(l-1)r$ 内的所有点，求期望前先共同减去仅在该内组上计算的值。微分时内组按当前标签固定，可取严格小于边界的点，因等号处所有截断导数也为零。用 (J3) 得差值及导数至多 $C\delta e^{-1.20d-c(l-1)r}$。有限乘积概率的绝对导数和在至多二阶时只损失多项式。具体地，每指定一或两个求导因子后，其余概率和仍为一，被求导因子对保留与否两值的绝对和有界，候选数由分离至多 $C(1+l)^2$。再求坐标总和仍只多固定次幂。$l=1$ 直接用 (J3) 第一行。因 $1.20(1-1/30)=1.16$，可统一得 (J25)。穿过外半径时系数与导数均光滑接合。除以 $\delta$ 后乃至再取一次参数导数，(J25) 均成立而右侧去掉 $\delta$。这即给出 [V3, DG1] 所需 (DG2) 输入。

**保留整个临界差。** 令 $h=m-1=\delta/(m+1)$。对每一固定非负整数 $q$ 及 $r\to\infty$，有
$$
 (-1)^q W_s^{(q)}(r)
   =A_s K_0(r)\big(1-e^{-hr}\big)\big(1+O_q(r^{-1})\big)
                     \quad(1< s\le1+\delta_0).
 \tag{J26}
$$
该相对误差在 $hr\to0$ 时仍然一致。证明令 $L_q(r)=(-1)^q K_0^{(q)}(r)$，由积分表示或微分方程知
$L_q(r)=\sqrt{\pi/(2r)}e^{-r}(1+O_q(1/r))$。于是
$$
 \begin{aligned}
 L_q(r)-m^q L_q(mr)
   &=\int_1^m \big(r u^q L_{q+1}(ur)-q u^{q-1}L_q(ur)\big)\,du\\
   &=K_0(r)\int_1^m r e^{-(u-1)r}
                        u^{q-1/2}(1+O_q(1/r))\,du .
 \end{aligned}
$$
$u^{q-1/2}=1+O_q(u-1)$，在此截断指数分布下 $u-1$ 的均值至多 $1/r$。再用 $A_s-D_s=O(\delta)$、$A_s$ 有一致正下界，剩余系数项至多 $C_q\delta K_0(r)e^{-hr}$，而
$\delta e^{-hr}/(1-e^{-hr})\le(m+1)/r$。
得 (J26)。特别大距离上 $W_s>0,\ W_s'<0,\ W_s''>0$。归一化势 $\widehat W_s=W_s/\delta$ 连续延拓为
$$
 \widehat W_1(r)=(A_1'-D_1')K_0(r)+\tfrac12 A_1\, rK_1(r),
 \qquad
 (-1)^q \widehat W_s^{(q)}(r)
  \asymp_q K_0(r)\min\{r,\delta^{-1}\},
 \tag{J27}
$$
其中 $A_1',D_1'$ 是在 $s=1$ 的参数导数，$\delta=0$ 时取右端最小值为 $r$。$q$ 固定后所需最小半径可依赖于 $q$。特别只将两个 $K_0$ 各自替成首阶渐近再相减，不足以保证 (J26) 在全联合极限成立，上述积分给出了保留抵消的估计。

**总误差的逐距离版本。** 若 $X$ 有限，令 $\mathcal G_s(X)=\sum_i G_{i,s}(X)$。沿满足 $|v_i-v_j|\le a(1+\ell_{ij})$ 的速度 $v$，有
$$
 |D_X^k \mathcal G_s(X)[v^{\otimes k}]|
          \le C\delta\, a^k\sum_{i< j} e^{-1.20\ell_{ij}}
                      \qquad(0\le k\le2).
 \tag{J28}
$$
零阶把 $a^0$ 取一。确按 (R2) 的整半径望远镜分组，逐根限制到半径 $l$，减半径 $l-1$ 的组。若大组至少两点，记其最小距离为 $d_l$。由 (J3) 用共同下界 $d_l$ 得该差的导数为 $O(\delta a^k(1+l)^k e^{-1.20d_l-cl})$，其中把根的速度从限制组内所有速度减掉，用了平移不变性。对给定 $l$ 和一对实现 $d_l$ 的点，根在端点 $l$ 邻域内，至多 $C(1+l)^2$ 种。对 $l$ 求和即得。这一结论对归一化余项也延拓至临界端。由 (J27)，(J28) 零阶误差相对总两体势为 $O(e^{-c d})$，不要求最近点对占非消失的比例。

##### 八　临界自对偶势能本身的精确分解

以上还给出临界端的独立离散化结论。令 $V(Q)=\tfrac18(1-|P_Q|^2)^2$ 为势能对参数的偏导密度，$\widehat I_{i,1}=\left.\partial_s I_{i,s}\right|_{s=1}$。有限点组有
$$
 \int V(U_1[X])=\gamma'(1)\#X+\sum_{i\in X}\widehat I_{i,1}(X),
 \qquad
 \widehat I_{i,1}=\tfrac12\sum_{j\ne i}\widehat W_1(\ell_{ij})
                          +\left.\partial_s\widetilde G_{i,s}\right|_{s=1}.
 \tag{J29}
$$
无限点组上有 (J4)、(J6) 的对应公式，用 $V(U_1[X]),\gamma'(1),\widehat I_{i,1}$ 代替 $e_s(U_s[X]),\gamma(s),I_{i,s}$，边界误差 $O(L+1)$。确在固定点组的标架中，过渡与 $s$ 无关，对 (J22) 微分。由 (J12) 物理 Euler 梯度为零，故
$$
       \left.\partial_s e_s(U_s[X])\right|_{s=1}
                      =V(U_1[X])+\operatorname{div} Z_X
$$
其中 $Z_X$ 是一阶变分分部的通量，用 (J21) 中第一变分的表达式，将背景换成 $U_1[X]$、变分换成 $\partial_s U_s[X]|_1$ 即可。$\partial_s B$ 和 $\partial_s\operatorname{curl}j$ 也均为散度。所有这些通量一致有界，对有限改动的差远离改动区指数小，有限组上在无穷远指数衰减。由 (J23)–(J24) 的参数导数证明逐项求积即得。单核 $\gamma'(1)=\int V(U_1)$ 亦由此直接得到。

最后给出改动任意固定有限个自对偶零点时的中心约定。$X$ 是按局部矩确定的组，与真实零点组在临界端至多差 $Ce^{-0.90d}$ 的逐点位移。应用真实零点坐标时先把 $d_Y$ 的最低门槛提高一，必要时再统一提高，使所求位移小于 $1/10$。这样 $X(Y)$、内盘替换的插值及求导的小邻域都在构造范围内。反向若给定稀薄真实零点组 $Y$，(J11) 直接产生自对偶场。对它在各零点附近解中心矩方程，微分矩阵在小邻域内一致接近 $\ell_0 I$。得某 $X$ 满足上述位移界，按第四节的标架与规范校正即为 $U_1[X]$。这里等式是模规范意义下成立，(J29) 使用的是该 $X$。对零点本身的局部改动不直接假定所得矩中心只在有界区改变。

##### 九　两项直接推论

**逐中心作用力。** 对无限点组亦可定义 $\nabla_i\mathcal E_s$，只移动第 $i$ 个中心，用 (J6) 的相对能量求导。则
$$
 \begin{split}
 \nabla_i\mathcal E_s
   &=\sum_{j\ne i} W_s'(\ell_{ij})\frac{i-j}{\ell_{ij}}
                                 +O(\delta e^{-1.20d}),\\
 \nabla_i\mathcal E_s&=\mathcal M_i^T\lambda_{i,s},\qquad
 \mathcal M_i=\left.\partial_y C_y(U_s[X])\right|_{y=i}.
 \end{split}
 \tag{J30}
$$
第一行的误差仍允许一次独立的 $\ell^\infty$ 有界位置导数。确从 (J3) 对根 $j\ne i$ 比较同一点组、在 $i$ 的位移分别为单位向量和零的两套速度，取重合半径 $\ell_{ij}/2$，即得额外指数 $e^{-c\ell_{ij}/2}$，求和一致收敛。第二行先在有限组上证明。取仅在无穷远匹配到同一角相位的代表，局部沿位置光滑，场差的一阶位置导数在全平面有有限一阶范数，因 (J7)、(J10) 及与空组比较。对移动后的矩等于零求导，得 $C_j'(U_s[X])\dot U=-\mathbf1_{j=i}\mathcal M_i v_i$。和 (DA4) 的物理梯度配对即得。无限组由有限截断的局部比较及第一行证明中的可和界取极限。矩阵 $\mathcal M_i$ 一致趋近 $2\pi\int\psi r^2 f_s f_s'\,dr$ 倍单位阵，故一致可逆。由 (J26)、分离及宽 $d$ 的环带计数，
$$
 \sup_i|\lambda_{i,s}|\le C W_s(d)
             \le C\min\{1,\delta d\}\,e^{-d}/\sqrt d
 \qquad(1< s\le1+\delta_0,\ d<\infty).
$$
在端点则 (J12) 已给乘子为零。故即使点组无限，全体中心平衡与原场无约束驻性仍等价。

**以临界真实零点标号。** (J29) 还可严格改写为对真实零点的局部作用，特别可处理只在有界区内变动零点的情况。给定稀薄 $Y$，用 (J11) 构造 $\widehat U_Y$。此构造对无限组用同一标量方程及真空标架成立。写 $X(Y)=\{x_i=i+h_i(Y):i\in Y\}$ 为上节末选出的矩中心。则对 $k\le2$，
$$
 |D_Y^k h_i(Y)|\le Ce^{-0.90d_Y},\qquad
 |D_Y^k h_i(Y)-D_{Y'}^k h_i(Y')|
                   \le C e^{-0.80d-cR}
 \tag{J31}
$$
在重合盘条件下成立。确把矩自 $i$ 平移回原点，以 $h_i$ 为自变量。减去单核的矩函数后，剩余函数在小球内连同各固定阶 $h_i$ 导数、两次组位移导数均为 $O(e^{-0.90d_Y})$，由 (J11) 及其一致逆。注意需把随 $i$ 移动的核盘一起平移，单核项才与点组位置无关。比较两个重合组，标量方程如第三节作权截断，得该剩余函数诸导数的差为 $O(e^{-cR})$。隐函数求导及两界几何插值给 (J31)。对无限组，有限截断的构造局部收敛，且 $U_1[X(Y)]$ 与 $\widehat U_Y$ 在局部模规范一致。确在固定盘上，矩中心由 (J31) 收敛，远处点任意选取的影响由第三节局部比较控制，内盘点位的小变化用 (J10)。相同论证用于 (J11)。特别两场势能密度完全相同。

记 $\widehat G_{i,1}=\left.\partial_s\widetilde G_{i,s}\right|_{s=1}$，取
$$
 \mathfrak G_i(Y)=\widehat G_{x_i,1}(X(Y))+
     \tfrac12\sum_{j\ne i}
       \big(\widehat W_1(|x_i-x_j|)-\widehat W_1(|i-j|)\big).
$$
则 (J29) 的点对势保持为 $\widehat W_1$，根余项换成 $\mathfrak G_i(Y)$，在零点坐标满足
$$
 |D_Y^k\mathfrak G_i(Y)|\le C e^{-1.12d_Y},\qquad
 |D_Y^k\mathfrak G_i(Y)-D_{Y'}^k\mathfrak G_i(Y')|
                 \le C e^{-1.12d-cR}.
 \tag{J32}
$$
第一界甚至可取 $1.20$。对第一项用 (J3) 归一化及链式法则，第二项用 (J27)、(J31) 及均值公式，是 $O(e^{-1.75d_Y})$，包括两次导数。为证局部差，先求不带 $d$ 的 $O(e^{-cR})$。对两组共同的半径 $R/2$ 内零点，其矩中心连同速度及二阶速度相差 $O(e^{-cR})$。用这些中心替换其中一组在此盘内的对应中心，插值期间保持足够的分离，再对外部用 (J3) 和指数尾。替换带来的变化对二阶导数也为 $O(e^{-cR})$，这里需要余项的三阶位置导数界。它由第三至六节原证明再微分一次得到，具体是 (DA4) 继续使用同一小扰动逆，位置导数打在局部乘积上仍留两个不同尾，(J16) 仍留三尾或两个平方尾，(J19) 的权重三阶导数仍至多为 $C\omega_i$。为避免替换盘边界的标签问题，可只替换按原零点标签属 $D_{R/2}(i)$ 的中心，所得两组至少在 $D_{R/3}(x_i)$ 重合，$R$ 小时用第一界。对余下的距离差和直接按 $R/2$ 切开即可。将不带 $d$ 的差界与 $1.20$ 的第一界插值得 (J32)。

窗平均时 $Y$ 与 $X(Y)$ 标号对应，越界者只在固定宽边带，故平均结论不变。对有限零点改动，将新旧组在包含改动区的同心大盘内截断。有限组用 (J29) 及上式直接相减。左端差密度在远离改动区处一致指数小，由 (J11) 的局部比较得到。右端逐根作差后由 (J32) 及 (J27) 有可和上界。两侧均可取极限，即得以真实零点为坐标的 (J6) 临界势能版本。此论证允许矩中心在所有远处共同零点旁发生指数小的位移。

#### 临界耦合右侧线性宽度内的精确低场三角相

采用第三版正文的能量及 [V3, DH] 的热力学约定，外场写作 $h$，不加场常数 $h^2/2$。置
$$
 \epsilon=s-1,\quad m=\sqrt s,\quad \alpha=m-1,\quad
 \mu=2\pi h-\gamma(s),\quad \nu=\mu/\epsilon,\quad r=\log(1/\nu),
 \quad b=\sqrt3/2 .
$$
记 $\Lambda=\mathbb Z(1,0)+\mathbb Z(1/2,b)$。使用联合降维 (J1)–(J6)、(J25)–(J27) 和 (B1) 的稀薄性结论。特别
$$
 W_s(u)=A_s K_0(u)-D_s K_0(mu),\quad A_1=D_1>0,\qquad
 I_{i,s}(X)=\tfrac12\sum_{j\ne i} W_s(|i-j|)+G_{i,s}(X).
$$
对全部充分大的 $a$ 定义
$$
 \Phi_s(a)=I_{0,s}(a\Lambda),\qquad
 P_s(a)=-\frac{a\Phi_s'(a)}{2b},\qquad
 \mu_s(a)=\Phi_s(a)+bP_s(a).
 \tag{L1}
$$
撇号只微分物理格距。$P_s(a)$ 是以格距为长度单位的压强，物理压强为 $P_s(a)/a^2$。

**定理。** 存在固定的 $\epsilon_0,\nu_0>0$，使
$$
               0< s-1<\epsilon_0,\qquad 0<2\pi h-\gamma(s)<\nu_0(s-1) \tag{L2}
$$
时，方程 $\mu_s(a)=\mu$ 有唯一大解。自由大方窗的极小 Gibbs 密度极限为
$$
 g_s(h)=-\frac{P_s(a)}{a^2}
       =\frac{\Phi_s(a)-\mu}{ba^2}
       =\frac{\Phi_s'(a)}{2ba}<0,\qquad
                  \overline B=\frac{2\pi}{ba^2}.                      \tag{L3}
$$
这里 $\overline B$ 是最优平均磁感应。所有磁周期场和所有平稳律同时满足此下界。允许任意平坦环面、任意整数胞通量、非格点组、无预设强度和非遍历混合。等号磁周期场恰为 $U_s[a\Lambda]$ 的平移、旋转和规范像，一个原胞一个简单正零点，磁通 $2\pi$。取较大周期胞时必须相容。平稳等号律恰为各取向的混合，每个取向模格均匀平移。

另有固定 $\overline B_0>0$，对这些 $s$ 和 $0<\overline B<\overline B_0$，在同样两类场上固定平均磁感应，最低能量密度为
$$
 \frac{\gamma(s)+\Phi_s(a)}{ba^2},\qquad a=\sqrt{\frac{2\pi}{b\overline B}},
 \tag{L4}
$$
等号同上。两种问题都可对任意给定的正整数胞通量数取等，只要允许选择周期格。

以下所有关于 $r\to\infty$ 的余项均对 $0<\epsilon<\epsilon_0$ 一致，不要求 $\epsilon r$ 趋向指定端点。特别给出覆盖半径、两种衰减尺度之间的间距过渡、压强及其导数，并对每个 (B1) 整平面极小场给出大窗中的定量缺陷估计。第七节处理 $s=1$ 自对偶解上的一阶选择问题，包括全体平稳等号律。第八节给出临界极限中近等号律的局部强紧性。

##### 一　两个指数尾相减后的统一尺度

为保留两个尺度的抵消，记
$$
 H_s(u)=\frac{1-e^{-\alpha u}}{\epsilon}
       =\frac{u}{1+m}\,\psi(\alpha u),\qquad
 \psi(x)=\frac{1-e^{-x}}x,\qquad \Theta(x)=\frac{x}{e^x-1},
$$
两个商在零处取一。于是
$$
 H_s(u)\asymp \min(u,\epsilon^{-1}),\qquad
          (\log H_s)'=\Theta(\alpha u)/u,\qquad
 |(\log H_s)''|\le C/u^2.
 \tag{L5}
$$
由 (J26)–(J27)，$u$ 充分大时 $W_s>0,W_s'<0,W_s''>0$，并有
$$
 (-1)^j W_s^{(j)}(u)/\epsilon
 =A_s\sqrt{\pi/2}\,u^{-1/2}e^{-u}H_s(u)(1+O(u^{-1})),\qquad 0\le j\le2 .
 \tag{L6}
$$
特别其相对一阶、二阶导数的大小都与一一致可比，极限均为一。

下面为了求下一项，把 (L6) 中最后一个括号提高为
$$
 1+\frac{j/2-1/8-(\xi+j-1/2)\Theta(\alpha u)}u+O(u^{-2}),\qquad
       \xi=\left.\frac{d}{dm}\log\frac{D_{m^2}}{A_{m^2}}\right|_{m=1}.
 \tag{L7}
$$
确令 $L_j(u)=(-1)^jK_0^{(j)}(u)$，对 $0\le j\le3$ 有
$$
 L_j(u)=\int_0^\infty(\cosh x)^j e^{-u\cosh x}\,dx
 =\sqrt{\frac{\pi}{2u}}e^{-u}
                  \left(1+\frac{j/2-1/8}u+O(u^{-2})\right).
$$
作 $x=v/\sqrt u$ 代换，在 $v\le u^{1/8}$ 提出 $e^{-u-v^2/2}$ 后，一次项为 $(jv^2/2-v^4/24)/u$，余项至多 $C(1+v^{12})/u^2$。其外用 $\cosh x\ge1+x^2/2$ 和 $(\cosh x)^j\le e^{jx}$ 即得。由此对 $j\le2$，$(\log L_j)'=-1-1/(2u)+O(u^{-2})$。在 $[u,mu]$ 积分而后展开系数，得到
$$
 \frac{D_s m^j L_j(mu)}{A_s L_j(u)}
 =e^{-\alpha u}\left(1+(\xi+j-1/2)\alpha
                                  +O(\alpha^2+\alpha/u)\right).
$$
双尾相减后，将括号中的余项乘 $e^{-\alpha u}/(1-e^{-\alpha u})$，所得至多为 $C/u^2$，因为 $(x^2+x)/(e^x-1)$ 有界。于是 (L7) 成立，包括 $\alpha u$ 任意小的情形。

##### 二　任意变度极小场的最短距和覆盖半径

这里 (B1) 即对有界区内改动及外部度 $k$ 的圆值规范接回，有
$\Delta E_s\ge(\gamma(s)+\mu)k$。由 (B1) 的稀薄性定理和联合降维，这些场都是 $U_s[X]$，且最短距可预先要求超过任意固定的大常数。精确量词为先确定所需门槛，再缩小 $\epsilon_0,\nu_0$。若两个常数同时任意小仍有反例，就有 $\epsilon\to0,\nu\to0$ 的反例列，与稀薄性矛盾。本段以后只需固定一次门槛。

令 $\ell$ 是 $W_s(\ell)=\mu$ 的唯一大解。由 (L5)–(L6)
$$
 \ell=r-\tfrac12\log r+\log\big(A_s\sqrt{\pi/2}\,H_s(r)\big)
                     +O((\log r)/r).
 \tag{L8}
$$
事实上在 $u=r\pm2\log r$ 两端 (L6) 给出的比值 $W_s(u)/\mu$ 分别跨过一，再用对数导数界把 $\log H_s(u)$ 换为 $\log H_s(r)$。我们证明
$$
 \inf_{i\ne j}|i-j|\ \ge\ \ell-Ce^{-c r},
 \qquad
 \sup_{y}\operatorname{dist}(y,X)\ \le\ \ell+\log 6+O(1/r).           \tag{L9}
$$

由 (J6)，任意有限改动 $X\to X'$，只要两组分离仍在降维范围内，就有
$$
 \sum_{i\in X'}(I_{i,s}(X')-\mu)
             -\sum_{i\in X}(I_{i,s}(X)-\mu)\ge0 .                      \tag{L10}
$$
共同点先作差。这里固定场与参数后可把接回误差取到任意小，故没有额外与 $\epsilon$ 无关的正误差。两组都分离至少 $d$ 时，删一点或加一点所致的全部 $G_{i,s}$ 变化之和的绝对值至多 $C\epsilon e^{-1.20d}$。这由 (J3) 在改动点用首式，在其余点用距改动点距离一半的重合盘，再按单位环带装填求和。

先取 $d$ 为原组最短距下确界。若有两点以上，取一对趋近此距，对其中一点用删除比较。因全部二体项为正，得
$$
              W_s(d)\le\mu+C\epsilon e^{-1.20d}.
$$
由 (L6) 和 $H_s(d)\ge c$，末项相对 $W_s(d)$ 为 $O(e^{-c d})$。先得 $d\ge\ell-O(1)$，再用 $-W_s'/W_s\ge1/2$ 得 (L9) 首式。空组插一正单核已经违反 (L10)。

若 $R=\operatorname{dist}(y,X)\ge\ell$，加点 $y$ 得
$$
         \mu\le \sum_{i\in X}W_s(|i-y|)+O(\mu e^{-c r}).
$$
距 $y$ 在 $[R+j,R+j+1)$ 内的点数至多 $C(1+(R+j)/\ell)^2$，因为 $d\ge\ell-o(1)$。又 $W_s(R+j)/\mu\le e^{-(R+j-\ell)/2}$。故先得 $R\le\ell+C$，即使原先 $R/\ell$ 没有上界也成立。半径 $[R,R+\sqrt r]$ 内至多六点，否则有两条射线夹角不超过 $2\pi/7$，两点距离至多 $(2\sin(\pi/7)+o(1))\ell< d$。更远的总贡献为 $O(\mu e^{-c\sqrt r})$。故 $\mu\le6W_s(R)+O(\mu e^{-c\sqrt r})$，再用 $-W_s'/W_s=1+O(1/r)$ 积分即得 (L9)。特别有限组全部排除。

##### 三　三角格的伸缩方程和联合标度

对任意充分大 $a$，有
$$
        \Phi_s^{(j)}(a)=3W_s^{(j)}(a)+O(\epsilon e^{-(1+c)a}),
                             \qquad 0\le j\le2.                       \tag{L11}
$$
确取 (J25) 中截断尺度为当前 $a$，在对格距微分时固定截断尺度。第 $l$ 个局部函数的格点速度、两次求导的代价至多为 $C(1+l)^2$，在当前格距的固定小相对邻域内 (J25) 一致可和。格的第一壳含六点，其外半径至少为 $\sqrt3$，由 (L6) 及 $H_s(u)\le u$ 逐环求和，包括微分的 $|p|^j$ 因子，均有固定指数余量。由 (L1)、(L6)、(L7)，写
$$
 C_s^*=\frac32 A_s\sqrt{\pi/2},\qquad
 B_*(x)=\frac{19}{8}-(\xi+1/2)\Theta(x),
 \qquad b_s(u)=\tfrac12\log u+\log(C_s^* H_s(u)).
$$
有
$$
 \begin{aligned}
 \frac{\mu_s(a)}{\epsilon}
      &=C_s^*\sqrt a\,e^{-a}H_s(a)
           \left(1+\frac{B_*(\alpha a)}a+O(a^{-2})\right),\\
 \frac{\mu_s'(a)}{\mu_s(a)}
      &=-1+\frac{1/2+\Theta(\alpha a)}a+O(a^{-2}).
 \end{aligned}                                                       \tag{L12}
$$
第二行直接用 $\mu_s'=(\Phi_s'-a\Phi_s'')/2$，未微分大 $O$ 项。故 $\mu_s(a)$ 严格递减至零，且在一个固定大格距处 $\mu_s(a)/\epsilon$ 有一致正下界。这保证 (L2) 中大根存在唯一。

由 (L12) 在 $r,r+2\log r$ 两端比较，可知解位于这一区间。利用 $b_s'=(1/2+\Theta(\alpha u))/u$ 和 $b_s''=O(u^{-2})$，有
$$
 \begin{aligned}
 a={}&r+b_s(r)\\
 &+\frac{(1/2+\Theta(\alpha r))b_s(r)+B_*(\alpha r)}r
              +O((\log r)^2/r^2),\\
 b_s(r)={}&\tfrac32\log r+\log\!\left(
               \frac{C_s^*}{1+m}\psi(\alpha r)\right).
 \end{aligned}                                                        \tag{L13}
$$
这是先对第一行 (L12) 取对数得 $a=r+b_s(a)+B_*(\alpha a)/a+O(a^{-2})$，再在 $r$ 处展开两次，使用 $x\Theta'(x)$ 有界。特别，
$$
               a-\ell=\log r+\log(3/2)+O((\log r)/r).
$$
在 $\epsilon\to0,\nu\to0$ 下，若 $\alpha r\to\lambda\in[0,\infty)$，则
$$
 a=r+\tfrac32\log r+\log(C_1^*\psi(\lambda)/2)+o(1).
$$
若 $\alpha r\to\infty$，则 $H_s(r)=\epsilon^{-1}(1+o(1))$ 且 $\log(1/\epsilon)=O(\log r)$，所以
$$
 a=\log(1/\mu)+\tfrac12\log\log(1/\mu)+\log C_s^*+o(1).
$$
这两种式子在过渡带的统一版本是 (L13)。

又 $-\Phi_s'/\Phi_s=1+(1/2-\Theta(\alpha a))/a+O(a^{-2})$，故物理压强有展开
$$
 \frac{P_s(a)}{a^2}
   =\frac{\mu}{b a^2}\left(1-\frac2a+
               \frac{5-2\Theta(\alpha a)}{a^2}+O(a^{-3})\right)
   \sim\frac{\mu}{b r^2}.                                           \tag{L14}
$$
此处用 $bP_s(a)=\mu-\Phi_s(a)$。在 $\epsilon r\to0$ 时，以 $|\log\mu|$ 简单替代 $r$ 可能连首阶标度也不保留。

##### 四　与格距同阶分离的任意点组

比较任意点组 $X$，令 $\widetilde X=X/a$。本节只要求其最短距在物理单位下至少 $r-C_0\log r$，$C_0$ 固定充分大，不要求覆盖半径、格点结构或预先相同的平均强度。由 (L9)、(L13)，这包括所有 (B1) 场的点组和试格。记 $Q_L$ 为 $\widetilde X$ 单位下面积 $L^2$ 的任意平移方窗。在 [V3, DG2] 的定义中取足够小的固定 $\eta>0$。好点在半径 $5/4$ 内恰有六个邻点，六个邻距 $t_j$ 和相邻射线夹角 $\beta_j$ 分别与 $1,\pi/3$ 相差小于 $\eta$。置
$$
 \begin{aligned}
 D_i&=\sum_{j=1}^6\big((t_j-1)^2+(\beta_j-\pi/3)^2\big),\\
 D_i^+&=\sum_{j=1}^6\big(\min(a(t_j-1)^2,|t_j-1|)
                                  +(\beta_j-\pi/3)^2\big)
 \end{aligned}
$$
于好点，坏点均置一。则 $D_i\le D_i^+$，并有
$$
 \begin{aligned}
 &\sum_{i/a\in Q_L}(I_{i,s}(X)-\mu)+P_s(a)|Q_L|\\
 &\qquad\ge cP_s(a)\left(\sum_{i/a\in Q_L}D_i^+
       +|\{x\in Q_L:\operatorname{dist}(x,\widetilde X)>2\}|\right)
       -CP_s(a)(L+1),\qquad L\ge1 .
 \end{aligned}                                                        \tag{L15}
$$
常数在 (L2) 上统一。下面逐项说明 [V3, DG2–5] 的适配。需要重做的是径向势的单胞估计和其余项与压强的比例。

**单胞。** 令 $A_i$ 为缩放组的 Voronoi 胞截在以该点为心的半径二盘中的面积。用 [V3, DG2] 的非负截断 $\chi$，在 $1+2\eta$ 以内为一，$1+3\eta$ 以外为零。置
$$
 v(t)=W_s(at),\quad w=-v'(1)>0,\quad P_0=3w/(2b),\qquad
 E_i^0=\tfrac12\sum_{j\ne i}\chi(t_{ij})v(t_{ij}),\quad t_{ij}=|i-j|/a .
$$
由 (L6)，$v(1)/w=(1+O(1/a))/a$。分离下界在缩放后趋一，[V3, DG2] 的圆缺面积与局部紧性论证给坏点 $A_i\ge b+c_\eta$。因 $E_i^0\ge0$，坏点已有
$$
 E_i^0-3v(1)+P_0(A_i-b)\ge cP_0 D_i^+ .                               \tag{L16}
$$
好点的六条平分线给出 [V3, DG2] 的面积展开
$$
 \begin{aligned}
 A_i-b&\ge\frac1{2\sqrt3}\sum_j(t_j-1)
      +c_1\sum_j(\beta_j-\pi/3)^2-C_1\sum_j(t_j-1)^2,\\
 A_i-b&=\frac1{2\sqrt3}\sum_j(t_j-1)+O(D_i).
 \end{aligned}
$$
系数只来自正六边形邻域的支持数及角度微分，均与势无关。一次项由 $P_0/(2\sqrt3)=w/2$ 精确消去。对 $t\in[1-\eta,1+\eta]$，由 (L6)
$$
               v''(t)\ge(a/2)(-v'(t)),\qquad -v'(1+4/a)\ge c w .
$$
因此对 $t\le1+4/a$ 有 $v(t)-v(1)+w(t-1)\ge c a w(t-1)^2$。对 $4/a\le t-1\le\eta$，由非负性和 $v(1)\le 2w/a$ 得同一余量至少为 $w(t-1)/2$。先取 $\eta$ 足够小，再取 $a$ 大，保留各余量的一半即足吸收面积估计的负二次项。这给好点的 (L16)，其中径向损失保留为 $D_i^+$。

**一阶项消去。** 把 $I_{i,s}-E_i^0$ 分成缩放范围 $M_l=C(1+l)$ 内的局部函数 $g_{i,l}$。多体部分取 (J25) 的尺度 $r$；远二体部分对 $(1-\chi)v$ 取单位宽光滑分片。设各片的值及相对缩放坐标一、二阶导数分量绝对值和都不超过 $e_l$。对任意固定整数 $k\ge0$ 有
$$
                   \sum_l M_l^k e_l=o(P_0).                            \tag{L17}
$$
确 (J25) 换坐标只多 $O(a^2)$。在远二体分片上距离至少 $1+2\eta$，远片还至少为 $l-2$。用 (L6) 和 $H_s(u)\le u$，连同导数及装填的多项式损失，求和所得至多 $C\epsilon(1+a)^{C_k}e^{-(1+2\eta)a}$。两种界均相对 $P_0\asymp\epsilon\sqrt a H_s(a)e^{-a}$ 趋零，因为 $a=r+O(\log r)$。这里所有项都保留 $\epsilon$ 因子。

对每片写 $f_l(t)=g_{0,l}(t\Lambda)$、$P_l=-f_l'(1)/(2b)$，则 $|P_l|\le C M_l e_l$。应用 [V3, DG4–5] 的 (DG7) 得
$$
 \left|\sum_{i/a\in Q_L}
        \big[g_{i,l}-f_l(1)+P_l(A_i-b)\big]\right|
       \le C M_l^{12} e_l\left(\sum_{i/a\in Q_L}D_i+L+1\right).
$$
核实其输入。各根使用同一个旋转和平移不变、无标号的有限范围规则。规整根的有限三角格片及与正格的线性插值在物理单位下分离至少 $(1-1/30)r$，只需把 [V3, DG4] 的规整阈值常数选得足够小，再用 $a/r\to1$。故 (J25) 在 Taylor 展开全程有效，远二体分片也满足同一要求。用边长作局部坐标时，上述根的线性项在六方向平均后总系数为零，因为沿整体伸缩的导数是 $f_l'(1)+2bP_l=0$。在完整模板内部逐边求和即消去这些项，余下边带和非规整根正由 (DG7) 的右端控制。此处保留原来的 $D_i$ 就足够，无须给每片的一阶导数另加径向假设。

由 (L17)，$P_s(a)=P_0+\sum_lP_l=P_0(1+o(1))$，因为所有截断在求伸缩导数时固定。合并各片和 (L16)，$D_i$ 项被 $D_i^+$ 吸收。截断胞内部互不相交，越出方窗的面积至多 $C(L+1)$，距点组超过二处没有覆盖。加入压强项并用 (L1) 得 (L15)。

##### 五　任意整平面变度极小场的大窗定量结论

设 $U_s[X]$ 满足 (B1)。以后 $Q_L$ 仍为缩放坐标中的任意平移方窗，取半开约定，$L\ge1$，记 $N_L=\#(X\cap aQ_L)$。我们有
$$
 \begin{aligned}
 \left|\sum_{i/a\in Q_L}(I_{i,s}(X)-\mu)+P_s(a)L^2\right|
    +P_s(a)\sum_{i/a\in Q_L}D_i^+
      &\le C P_s(a)(L+1),\\
 \left|N_L-L^2/b\right|
      &\le C\left(L+1+L^{3/2}/\sqrt a\right).
 \end{aligned}                                                       \tag{L18}
$$
常数同样一致。于是坏点总数至多为边长阶，且不用任何平稳性就可确定平均点数、磁感应和 Gibbs 密度。

先证第一行的上界。由 (L9) 和 $a-\ell=\log r+O(1)$，对最短距至少 $\ell-1$ 的任意组有 $|I_{i,s}|\le C\mu$，若两组在半径 $Ta$ 的盘内相同，则盘心共同根的值相差
$$
                  |I_{i,s}(X)-I_{i,s}(X')|\le C\mu e^{-cT}.
$$
确用 $-W_s'/W_s\ge1/2$ 从 $\ell$ 向外积分，再按缩放后单位环带装填，前三个环带用 $W_s(\ell-1)\le C\mu$。多体部分直接用 (J3) 即可。

当 $L>5$ 时用 (L10) 把 $aQ_L$ 中的点全部换成 $a\Lambda$ 在同心 $aQ_{L-4}$ 中的部分。新组的内外两部分相距至少 $2a$。对外部不变根，按到 $Q_L$ 的距离分带，以上局部性说明换组总影响至多 $C\mu(L+1)$，因第 $j$ 带有至多 $C(L+j+1)$ 点。内部新根与完整试格相较，按到 $Q_{L-4}$ 边界的距离作同样求和。试格加入点数为 $L^2/b+O(L+1)$，且 $\mu\asymp P_s(a)$，故
$$
 \sum_{i/a\in Q_L}(I_{i,s}(X)-\mu)
   \le (L^2/b+O(L+1))(\Phi_s(a)-\mu)+O(\mu(L+1))
   =-P_s(a)L^2+O(P_s(a)(L+1)).
$$
$L\le5$ 由装填和单根界直接得到。结合 (L15) 得 (L18) 第一行。

由 (L9) 覆盖半径小于 $2a$，所以 $A_i$ 已是整个胞的缩放面积，$\sum_{i/a\in Q_L} A_i=L^2+O(L+1)$。坏点及好点面积展开的二阶余项之和为 $O(L+1)$。一次项按 $|t_j-1|$ 是否超过 $1/a$ 分开。较大部分的绝对值和由 $\sum D_i^+$ 直接控制，较小部分由 Cauchy 不等式至多为 $CL\sqrt{(L+1)/a}$，其中用 $N_L\le CL^2$。这证明第二行。

由 (J4) 可知对 (L2) 中每组固定参数，任意满足 (B1) 的场在一切扩张方窗的 Gibbs 密度和平均磁感应均收敛到 (L3)。在参数也变化时，(L18) 对点组的估计仍然适用。对场本身，用 (J4)–(J5) 还给出
$$
 \left|\int_{aQ_L}\big(e_s-h B-\tfrac12\operatorname{curl}j\big)
                    +P_s(a)L^2\right|
 \le C\big\{\mu(L+1)+\epsilon(aL+1)\big\}.                             \tag{L19}
$$
故不能仅凭去掉边界项后的热力学公式，忽略小压强与有限窗边带的相对尺度。

##### 六　回到全体竞争场

**从自由边界到平稳等号律。** 每组参数固定后才令物理窗长趋于无穷。沿用 [V3, DH2–3] 的自由边界和取根论证。这两节只用有界参数上的局部估计与变度接回，对 $s,\mu$ 的相对大小无要求。具体地，自由最小值 $m_h(T)$ 存在，方窗铺砌及 $e_s-hB\ge-h^2/2$ 给
$$
                \lim_{T\to\infty}m_h(T)/T^2=\sup_{u>0}m_h(u)/u^2=g_s(h).
$$
故对所有确定性整平面场的任意扩张方窗有该下极限下界，对所有单位面积能量有限的平稳律取期望亦然。磁周期场在任一周期胞内均匀平移即给这样的律。

在自由极小者的同心边长 $T-2\sqrt T$ 方窗内均匀取根。由内域光滑规范估计和对角紧性有子列给平稳极限律。每个局部光滑极限仍满足 (B1)，因为有界改动可向外作圆值规范直到原方窗边界，严格降能可在固定大盘内接回传递。对非负量 $e_s-hB+h^2/2$ 在任意固定单位质量的紧支非负核上平均，极限期望至多 $g_s(h)+h^2/2$，故此律取等。

反向，任何平稳等号律的样本几乎必满足 (B1)。固定盘的下降量上确界（含零）可测，因在 Coulomb 标架内以角度数 $k$ 接回，扣掉一个固定截断延拓后，只需求所有紧支 $H^1$ 扰动的可数稠密子集，再遍历 $k\in\mathbb Z$。用不交盘按正密度重复改变，下降量相加，因在其他盘上每次改变只作规范变换。故该下降量期望为零。遍历原点整数半径即得结论。这一论证不要求样本事先取到固定磁通，也不要求每个平稳分量等强度。

**等号的几何。** (L18)、(J4) 的误差对所有样本一致。对上面所得等号律取期望、令 $L\to\infty$ 即得 (L3)。反之完整三角格用 (J4) 也直接取到该值。对任一等号律，由联合重构，样本的点组平移协变且可测。这里仍用 [V3, DH4] 的简单零点定位和非退化矩方程局部跟踪。因 $\sum D_i^+$ 为平稳非负点测度，(L18) 迫使其强度为零，故几乎必所有点都是六邻边长一、夹角 $\pi/3$ 的好点。由 (L9) 至少有一点。从此点出发，邻点的六方向由共同边决定，逐边传递即含一个完整缩放单位三角格。格的覆盖半径是 $1/\sqrt3$，而最短距严格大于此数，故无额外点。

由 (J2) 前的唯一性，场由该组唯一确定到规范。绕任一中心旋转 $\pi/3$，邻近的唯一零点必须不动，即为该中心。原胞磁通由 (J4) 作周期平均得 $2\pi$。周期群必须保持零点格，故任何给定周期格取等都须为真实格的子格，反之也充分。任一正整数 $n$ 可取指数 $n$ 的子格实现。平稳律按取向分解后，在平移参数环面上只能取 Haar 概率。确可先对可数稠密的平移群作条件化，再由连续性得全部平移不变性。于是等号分类成立。确定性构型只假设密度取等时，零密度的缺陷仍可能存在，本结论未作这类构型的逐点分类。

**定平均磁感应和响应。** 由 (L12) 有 $\mu_s(a)/\epsilon\le C a^{3/2}e^{-a}$，充分大格距统一落在 (L2)。给定 $\overline B$ 确定 (L4) 的 $a$ 后，取 $h=(\gamma(s)+\mu_s(a))/(2\pi)$，在 Gibbs 下界两侧同时加 $h\overline B$ 即证 (L4) 和等号分类。固定场的平均感应只需在扩张方窗中趋于所给值，也有相应的下极限下界。自由方窗若要求积分恰等于 $\overline B T^2$，照 [V3, DH4] 用三角场试探，$O(T)$ 通量误差在一条边的中段用宽一的光滑切向一形式补偿，系数由 Stokes 公式确定，有界且一阶导有界，能量只变 $O(T)$。因此取热力学极限也取到同一数值。

由 (L1)–(L3) 和 (L12)，
$$
 g_s'(h)=-\frac{2\pi}{ba^2},\qquad
 g_s''(h)=\frac{8\pi^2}{b a^3\mu_s'(a)}
    =-\frac{8\pi^2}{b\mu a^3}
      \left(1+\frac{1/2+\Theta(\alpha a)}{a}+O(a^{-2})\right)
    \sim-\frac{8\pi^2}{b\mu r^3}.                                     \tag{L20}
$$
(L4) 对 $\overline B$ 的一、二阶导分别为 $h$ 及 $-b a^3\mu_s'(a)/(8\pi^2)>0$。由真空试场和有限凹函数 $g_s$ 的连续性，$0\le h\le\gamma(s)/(2\pi)$ 的 $g_s$ 恒为零，其中在零外场直接用非负性，在右端取 (L3) 的右极限，再用凹性填中间。更高外场下用 (L2) 内取等的正通量试场得严格负值。$g_s'$ 在此阈值连续。

##### 七　临界自对偶类中的精确选择

在 $s=1$ 时，全能量在给定正磁通的自对偶解之间不作区分。本节证明对耦合的一阶变分本身也有完整的平稳等号分类。为避免误解，这里的竞争场均满足
$$
              D_+ P=0,\qquad B=(1-|P|^2)/2 .
$$
允许平稳律或任意磁周期场，仍只要求有限单位面积能量。写 $c_*=\gamma'(1)$、
$$
 V(U)=\tfrac18(1-|P|^2)^2=B^2/2,\qquad
 \widehat\Phi(a)=\lim_{s\downarrow1}\Phi_s(a)/\epsilon,\qquad
 \widehat\mu(a)=\widehat\Phi(a)-a\widehat\Phi'(a)/2 .
$$
由 (J3)、(J25)、(J27) 及 (L11)，极限在大格距的紧子区间上连同两阶导数存在，收敛误差 $O(\epsilon)$。二体部分可先对参数作微分，距离的固定次幂损失不影响求和。$U_1[X]$ 的自对偶性和变分密度公式见 (J12)、(J29)。

**临界定理。** 可再缩小 $\nu_0,\overline B_0$，使对 $0<\nu<\nu_0$ 有
$$
 \inf\left\langle V(U)-\frac{c_*+\nu}{2\pi}B\right\rangle
    =\widehat g(\nu)
    :=\frac{\widehat\Phi(a)-\nu}{ba^2}
     =\frac{\widehat\Phi'(a)}{2ba},\qquad \widehat\mu(a)=\nu .          \tag{L21}
$$
尖括号为单位面积期望或周期平均。等号仍恰为 (L3) 的分类，场改成 $U_1[a\Lambda]$。固定 $0<\overline B<\overline B_0$ 时，
$$
         \inf\langle B^2/2\rangle
         =\frac{c_*+\widehat\Phi(a)}{ba^2},\qquad
           a=\sqrt{2\pi/(b\overline B)},                              \tag{L22}
$$
等号不变。特别允许任意大的胞通量、重零点、无预设最短距的竞争者。间距由 (L13) 把 $m$ 取一、$\alpha$ 取零给出。

**下界与近等号。** 对固定 $\nu$，令 $h_s=(\gamma(s)+\epsilon\nu)/(2\pi)$。由 (L12) 及上述参数正则性，$\widehat\mu$ 在全部大格距上严格递减至零且导数严格负，$\mu_s(a_s)=\epsilon\nu$ 的解满足 $a_s=a+O_\nu(\epsilon)$。故
$$
                    g_s(h_s)=\epsilon\widehat g(\nu)+O_\nu(\epsilon^2).
                                                                    \tag{L23}
$$
局部弱自对偶解在局部规范下光滑，因配方使之为 $E_1$ 的紧支极小者，适用 [V3, DH3] 的内正则性。设 $F=|P|^2$。由 $\Delta F=2|D_AP|^2+(F-1)F$ 得 $\Delta(F-1)_+\ge(F-1)_+^2$，可用正部的光滑凸逼近。对平稳律取分布期望，左侧为零，故几乎必 $F\le1$。因而有一致局部光滑界，磁流可积。由自对偶配方和平均旋度为零，
$$
          \langle e_s-h_s B\rangle
  =\epsilon\left\langle V-\frac{c_*+\nu}{2\pi}B\right\rangle
                          +O(\epsilon^2).
$$
用 (L23) 得 (L21) 的下界，(J29) 给格的等号。这里取极限本身还不能排除新的等号律。

现在固定 (L21) 的任一平稳等号律。令 $R_N=2^N,\ \epsilon_N=R_N^{-4},\ s_N=1+\epsilon_N$。由 [V3, DH3] 的不交盘论证，对以原点为心、半径 $4R_N$ 的盘，场在 $s_N,h_{s_N}$ 下的Gibbs 下降量上确界（含零） $Y_N$ 满足
$$
 0\le\mathbb E Y_N\le C R_N^2
           \left(\langle e_{s_N}-h_{s_N} B\rangle-g_{s_N}(h_{s_N})\right)
       \le C_\nu R_N^2\epsilon_N^2 .
$$
此处试改动不必自对偶。因 $\sum \mathbb E Y_N/\epsilon_N<\infty$，几乎每个样本均有
$$
                         Y_N=o(\epsilon_N).                           \tag{L24}
$$
取这样一个样本，在任一固定平移后，以新原点为心、半径 $2R_N$ 的盘中任何改动均受同一界控制，对所有充分大 $N$ 成立。特别对任意度 $k$、在外域扣度后与原样本指数接近的自对偶改动 $U\to W$，在半径 $3R_N/2$ 处截断接回，用 (B4) 除以 $\epsilon_N$ 得
$$
                   \int (V(W)-V(U))\ge (c_*+\nu)k .                   \tag{L25}
$$
该论证逐样本对所有改动同时成立。正常态样本已被排除，因为 (B7) 后排除正常态的径向改动给 $k=-1$，左侧严格小于 $-\pi/2$，取 $\nu_0<\pi/2-c_*$ 即矛盾。

###### 处理可能缺少谱隙的背景

为应用 (B11)，必须排除在样本的任意平移极限中出现正常态。仅从 (L25) 出发，尚未证明磁方程校正会指数衰减。下面给出不预设谱隙的接回方法。

几乎每个上述样本有一个 $c_0>0$，使对任意足够小的正有理数 $\rho$，有无穷多个 $N$ 满足如下条件。在 $\lceil N/2\rceil\le k< N$ 中至少 $N/3$ 个尺度满足
$$
 \int_{B_{\rho 2^k}(x)}F\ \ge\ c_0(\rho 2^k)^2
             \quad\text{对所有 }\ 2^{k-1}\le|x|\le3\cdot2^k .          \tag{L26}
$$
同一结论可对样本作任一固定平移，只须将检验中心范围改成 $2^k\le|x|\le2^{k+1}$。

证明如下。对 $F(0)$ 在概率空间的 $L^2$ 中作到平移不变子空间的正交投影，得 $Z$。在任一固定圆盘（允许偏心）的 $2^k$ 倍缩放上取平均，所得随机变量在 $L^2$ 中趋于 $Z$。确对平移不变量显然，对一个函数与其固定平移之差只剩相对面积趋零的边带，且这类差的线性张成稠密于不变子空间的正交补。因而 $Z\ge0$，在不变事件 $Z=0$ 上 $\mathbb E[{\bf1}_{Z=0}F(0)]=0$，平移和连续性给 $F$ 恒零，已被排除。用有限个半径 $\rho/2$ 的盘覆盖 $1/2\le|x|\le3$，中心取到使每个待测半径 $\rho$ 的盘含其中之一。于是对每个有理 $c_0>0$，(L26) 失败且 $Z>8c_0/\pi$ 的概率趋零。取所述区间内失败次数除以 $N$，在该事件 $Z>8c_0/\pi$ 上期望趋零，故沿某个子列几乎必趋零。遍历可数的 $\rho,c_0$，即得断言。$c_0$ 和子列均不需在样本间一致。

考虑满足 (L26) 的一个背景。设 $V_2\ge0$ 光滑有界，在某固定盘上有正下界，在无穷远与 $F$ 指数接近。对 $|f|\le\eta e^{-\beta|x|}$，取 (B9) 的校正
$$
                   -\Delta q+V_2(e^q-1)=f .
$$
当 $\eta$ 足够小，可使
$$
 |q|\le w,\qquad -\Delta w+V_2w/2=|f|,\qquad
        w\ge0,\quad \|w\|_\infty+\int V_2 w\le C\eta .                 \tag{L27}
$$
常数只需固定正下界盘的位置、半径、下界及 $\beta$。确在大圆盘零边值下先解 $w$，用 (B10) 的有界径向上屏障，积分方程时向外法导数非正，故有 (L27) 的两界。取极限，再用 $\pm w$ 作非线性上下解即可。

我们证明沿 (L26) 的子列有
$$
                        M(R_N):=\sup_{|x|\ge R_N} w(x)
                                    =O(R_N^{-12}).                  \tag{L28}
$$
以下常数和起始尺度允许依赖当前场。对足够远的 $r$，有
$$
               M(r)\le\max_{|x|=r} w(x)+C e^{-c r}.
$$
这是由 $-\Delta w\le |f|$，减去在 $r$ 处为零、径向导数为 $t^{-1}\int_t^\infty u\eta e^{-\beta u}\,du$ 的函数，再用任意小正倍数的 $\log(t/r)$ 在无穷端作上屏障得到。

取一个好尺度 $k$，记 $T=2^k,\ l=\rho T$。对 $T+2l\le r\le2T$，$|x|=r$，设 $M=M(r-2l)$。当 $k$ 充分大时由 (L26) 有 $\int_{B_l(x)}V_2\ge c_0 l^2/2$。在 $B_{2l}(x)$ 中取内盘为一、二阶导数 $O(l^{-2})$ 的光滑截断测试 (L27)，得
$$
               \int_{B_l(x)} V_2 w\le CM+Ce^{-cT}.
$$
由次调和平均不等式加 $|f|$ 的误差，再用上述两界，
$$
 \begin{aligned}
 w(x)&\le \frac1{\pi l^2}\int_{B_l(x)} w+Ce^{-cT}\\
 &\le M-\frac{1}{\pi l^2\|V_2\|_\infty}
                         \int_{B_l(x)}V_2(M-w)+Ce^{-cT}\\
 &\le (1-c_1)M+Ce^{-cT},
 \end{aligned}
$$
其中 $c_1>0$ 可与 $\rho$ 无关，已吸收 $O(l^{-2})M$。因此从 $T$ 到 $2T$ 每前进 $2l$ 可使 $M$ 乘 $1-c_1$ 加指数小误差。先选有理 $\rho$ 足够小，使整层乘数不超过 $2^{-40}$，于是
$$
                M(2T)\le2^{-40}M(T)+C_\rho e^{-cT}.
$$
其余层用单调性。由 $N/3$ 个好尺度，且所有加性误差之和至多为 $C_\rho N e^{-c2^{N/2}}$，得 (L28)。

###### 临界等号样本的稀薄性和刚性

取任意 $\nu_j\downarrow0$，任意相应等号律的上述满测度样本，再作任意平移得 $U_j$，取局部光滑极限 $U_\infty$。我们证明其满足 (B7)。给定 (B7) 的改动 $W_\infty$，按该处第一步得到 $P_2,A_2$。因背景恰自对偶，新的第一条自对偶方程已精确成立。$V_2=|P_2|^2$ 在一固定盘有一致正下界，$f=-2Q_2$ 满足 (L27) 中 $\eta=o_j(1)$ 的要求，对每个 $j$ 有 $V_2-F_j$ 及扣度后的场差在无穷远指数衰减。用 (L27) 代替 (B10)，置
$$
                  P_3=e^{q/2}P_2,\qquad A_3=A_2-\nabla^\perp q/2 .
$$
得到精确自对偶场，且 $\int||P_3|^2-V_2|\le C\eta$。因此由 (B8)，新旧势能密度之差可积，其积分在 $j\to\infty$ 时趋于 (B7) 的左侧。

先固定 $j$ 再沿该样本在 (L28) 中的子列令 $N\to\infty$。外环带 $3R_N/2\le|x|\le3R_N/2+1$ 上 $q$ 及一阶导数为 $O_j(R_N^{-12})$，由 (L28) 及方程内估计即得，$\Delta q$ 有同一界。于是可在该宽一环带将新场接到扣度后的旧场，误差足够小。具体地，环带中场差、协变一阶标量导数差、磁场差均为 $O_j(R_N^{-12})$，截断后也是如此。由 (B4)，一阶方程残差的平方积分至多 $O_j(R_N^{-23})=o(\epsilon_N)$，势能的环带误差则趋零。因而 (L24) 给出
$$
          \int(V(P_3,A_3)-V(U_j))\ \ge\ (c_*+\nu_j)k .
$$
这里 $N$ 可以依赖于 $j$，没有要求任何统一的接回半径。再令 $j\to\infty$ 即得 (B7)。

先由 (B7) 排除正常态。每个这样的极限还满足单位盘上模平方积分有正下界。否则取中心 $y_l$ 使该积分趋零，再在原收敛列中取 $j_l$ 严格递增，使 $F_{j_l}$ 与 $F_\infty$ 在 $B_1(y_l)$ 上的误差小于 $1/l$。将原列相应各项再平移 $y_l$，取极限得到标量在单位盘恒零的自对偶场，故是正常态。这仍是上面允许的任意平移列，满足 (B7)，矛盾。现在可用 (B11) 的严格删除和无源分类，所有这类局部极限都是真空或正单核。于是 (L2) 的量词论证同样适用，统一缩小 $\nu_0$ 后，几乎必可重构成 $U_1[X]$，$X$ 的分离可要求超过任意预先指定的大常数。对任意分离仍合格的有限换组，(J29) 给出的新旧自对偶场在外域扣度后指数接近，故 (L25) 直接给
$$
         \sum_{i\in X'}(\widehat I_{i,1}(X')-\nu)
           -\sum_{i\in X}(\widehat I_{i,1}(X)-\nu)\ge0 .
$$
此即临界版 (L10)。由 (J25)、(J27) 归一化后的界以及 (L5)–(L7) 的延拓，第二至五节全部适用，其中 $\epsilon$ 的公共因子已经除去，$H_s(u)$ 换成 $u/2$，$\Theta$ 换成一。因此 (L18) 给平稳样本的缺陷强度为零。第六节的几何判定完成 (L21) 的等号分类。加回 $(c_*+\nu)\overline B/(2\pi)$ 得 (L22)，照旧可对任一指定的正整数胞通量数取等。

##### 八　近等号律的强极限

上面等号的临界选择也刻画了不预设场形状的近等号序列。令 $\epsilon_j\downarrow0,\ s_j=1+\epsilon_j,\ \mu_j/\epsilon_j\to\nu\in[0,\nu_0)$，且 $\mu_j\ge0$。若平稳弱场律 $\mathbb P_j$ 满足
$$
          \langle e_{s_j}-h_j B\rangle_j=g_{s_j}(h_j)+o(\epsilon_j),
                                                                    \tag{L29}
$$
则这些律在模规范局部强一阶拓扑下相对紧。若 $\nu>0$，所有极限都是 (L21) 的三角形等号律，若 $\nu=0$，极限只有真空律。另有
$$
        \left\langle |D_+P|^2+\big|B-(1-|P|^2)/2\big|^2\right\rangle_j
                        =o(\epsilon_j) .                             \tag{L30}
$$
平均磁感应、平均 $e_1$ 和平均 $V$ 也分别趋于相应极限值。对固定正平均感应 $\overline B<\overline B_0$，甚至允许它趋于这个值，若相对 (L4) 当前感应值的能差为 $o(\epsilon_j)$，则同样成立。此时用当前感应值选取对应 $h_j$ 即归到 (L29)，极限 $\nu=\widehat\mu(\sqrt{2\pi/(b\overline B)})$。在 $\nu=0$ 时此节只论固定物理盘上的极限。

**证明。** 记 $\chi=D_+P,\ Q=B-(1-|P|^2)/2$。由配方和平均旋度为零，
$$
 \frac{\langle e_{s_j}-h_j B\rangle_j}{\epsilon_j}
   =\frac{\langle|\chi|^2+Q^2\rangle_j}{2\epsilon_j}
       +\langle V-d_j B\rangle_j,\qquad
 d_j=\frac{\gamma(s_j)-\pi+\mu_j}{2\pi\epsilon_j}
            \longrightarrow\frac{c_*+\nu}{2\pi}.                      \tag{L31}
$$
配方为局部分布恒等式，在局部 Coulomb 标架用 $H^1$ 光滑逼近即可。单位窗内磁流的一阶绝对矩由 Cauchy 不等式及有限单位面积能量给出。由 (L12)–(L14)、(L23)，(L31) 左端趋于 $\widehat g(\nu)$，取 $\widehat g(0)=0$。而 $e_s-hB\ge e_1/2-h^2$，故 $\langle e_1\rangle_j$ 一致有界，$\langle|\chi|^2+Q^2\rangle_j=O(\epsilon_j)$。

给出所用拓扑及紧性细节。在每个原点整数半径盘中以零边值流函数给出 Coulomb 联络，比较联络与标量的强 $H^1$ 距离，标量模常相位，逐盘将距离截在一后加权 $2^{-k}$ 求和。所得度量在局部规范类上分离点，因全平面单连通，盘上的等价可通过调节常相位相容接续。大盘上两联络若在 $H^1$ 趋近，换到较小盘或任一包含于其中的平移盘的 Coulomb 标架，实相位梯度差在 $H^1$ 趋零。固定常数后由 $H^2$ 嵌入及乘积法则，标量的强收敛也传递。因此这些限制和平移连续。

所有整平面自对偶场模规范构成此度量中的紧集 $\mathcal K$。确任意整平面解都满足 $F\le1$。在任一半径 $R$ 的盘内，给 $\Delta(F-1)_+\ge(F-1)_+^2$ 用上屏障 $v=C R^2/(R^2-|x|^2)^2$，直接求导有 $\Delta v\le v^2$（取 $C\ge24$），且边界发散，故 $(F-1)_+$ 在盘心至多为 $C/R^2$。再令 $R\to\infty$。有界的模、磁场及一阶方程给局部光滑界和紧性。

对任意 $M\ge1$，除去概率至多 $C/M$ 的事件，每个正整数 $k$ 同时有
$$
 \int_{B_k} e_1\le Mk^4,\qquad
 \int_{B_k}(|\chi|^2+Q^2)\le M\epsilon_j k^4 .
$$
这是用平稳性、上面的平均界与 $\sum k^{-2}<\infty$。任何满足这些界的样本序列都局部强预紧，极限在 $\mathcal K$。确在单个稍大盘中，联络由流函数估计在 $H^1$ 有界，标量 $L^4$ 及协变梯度 $L^2$ 有界，故标量在 $H^1$ 有界并可取 $L^4$ 强极限。$Q\to0$ 给磁场在 $L^2$ 强收敛，再给联络在 $H^1$ 强收敛。由 $\chi\to0$ 知 $(\partial_1+i\partial_2)P$ 在 $L^2$ 强收敛，以内盘截断并用紧支函数该导数的 $L^2$ 范数等于梯度范数，得标量在内盘 $H^1$ 强收敛。逐盘对角取极限即可。局部极限的相容规范能给整平面代表，例如为使新盘代表在前一较小盘与已有代表一致，可在两者交叠的大一圈上取实相位并截断延拓。

所以样本到 $\mathcal K$ 的距离依概率趋零。以 $\mathcal K$ 的可数稠密序列中首个达到最短距加 $1/j$ 以内的点作可测近似，再在紧度量空间 $\mathcal K$ 上取概率弱收敛子列，得到原律的子极限。这里对于任一有界连续函数，它在该紧集附近与足够接近的紧集上点的函数值之差一致小，故换用近似不影响极限。由平移连续性得极限平稳。

对任一子极限，单位窗磁通的期望收敛，因为二阶矩一致有界。势能平均值则由截断和非负性弱下半连续。因此 (L31) 右边第二项的下极限至少是极限律的 (L21) 目标值。$\nu>0$ 时由第七节该值至少为 $\widehat g(\nu)$。$\nu=0$ 时将 (L21) 对任意正小参数 $\nu'$ 用于极限律再令 $\nu'\downarrow0$，也得到下界零。此时若取等，则
$$
             0\le\langle B\rangle/(2\pi)
                         \le-\widehat g(\nu')/\nu'\longrightarrow0 ,
$$
其中用 (L14) 的临界归一化版。自对偶性及 $F\le1$ 迫使极限为真空。综上，(L31) 右边首项必须趋零，第二项取等，证明 (L30) 和分类，也说明 $\langle V\rangle_j$ 收敛。最后由配方 $\langle e_1\rangle_j=\langle B+|\chi|^2+Q^2\rangle_j/2$ 得能量收敛。各极限平均量与取向无关，故不再需要抽列。

同一紧集也给 (L21) 的确定性版本。对任一整平面自对偶解在扩张平移方窗上均匀取根，极限律在 $\mathcal K$ 上平稳，物理量局部一致有界。于是任意此类方窗的 (L21) 目标密度下极限有相同下界，若平均感应趋于所给值，(L22) 也给相应下极限。此结论和第六节一样不排除零密度缺陷。

#### 临界右侧的统一低能管和最优宽度

把 (B1)–(B13) 从精确的变度极小场推进到任意有限能量弱场。记
$$
 s=1+\epsilon,\qquad
 n=|\deg V|,\qquad
 \delta=E_s(V)-n\gamma(s),\qquad
 P_s(X)=\sum_{i< j}W_s(r_{ij})
$$
且 $\epsilon\downarrow0$。$W_s$ 取 (J1)，以下只在足够大间距处使用。允许 $n$ 任意变化。

**定理。** 若 $\delta=o(\epsilon)$，则经共轭及规范变换后存在恰有 $n$ 个中心的 $X$，$d\to\infty$，在 (N2) 的中心矩和规范下
$$
 V=U_s[X]+h,\qquad
 \delta=(1+o(1))P_s(X)+\Theta(\|h\|_X^2),\qquad
 P_s(X)\asymp\sum_{i< j}K_0(r_{ij})\min(1,\epsilon r_{ij}).              \tag{T1}
$$
$\Theta$ 表示有与 $n,s$ 无关的正上下系数，$n\le1$ 时两点和为零。两份代价之和为 $o(\epsilon)$ 也是充分条件。任何固定的充分大最低间距要求和充分小邻域要求，都可在 $0<\epsilon\le\epsilon_0,\ \delta\le c\epsilon$ 上一致保证，常数可依赖于要求。特别，对任意 $n\ge2$ 的有限能量驻点
$$
                    E_s(V)\ge n\gamma(s)+c\epsilon.                    \tag{T2}
$$
线性阶不能提高。对非驻近极小场也有统一的斜率下界，见末段。这里不能仅由逐个固定 $s$ 的 (F6)–(F7) 断言各常数可选到临界点。

##### 一　从弱场得到残差可控的光滑比较场

按共轭取正度。截模损失至多 $\delta$，未截部分按 (CL1) 末段的证明其 $L^2$ 和协变梯度代价至多 $C\sqrt\delta$，此处常数可一致取。先研究截模场 $V_0$。由全时间热流第八节对任意有限能初值的构造、(H3) 及定理 A，在 $0< t<1$ 取一时刻得光滑场 $V_1=(P,A)$，
$$
 E_s(V_1)\le n\gamma+\delta,\qquad |P|\le1,\qquad
 \|R(V_1)\|_2\le 2\sqrt\delta,\qquad \|V_0-V_1\|_2\le\sqrt\delta .        \tag{T3}
$$
最后比较在时间规范 $\Phi=0$ 中作，由 (H2) 对时间规范积分给实相位，物理速度为 $-R$。端点的标量有界保证该弱规范合法，正时刻可将两端同时变换使 $V_1$ 光滑。保模上界由正时刻模平方抛物方程对 $(|P|^2-1)_+$ 测试并回到初时刻，初时连续性来自相对 $H^1$。零超额情形直接用定理 A。

在固定半径盘内，$V_1$ 在局部 Coulomb 标架中有一致 $H^2$ 界。具体地，按 [V2, DE 第 1 节] 以截断的标量测试第一方程，额外的 $L^2$ 残差有界，得到一致的局部动能界。由磁方程得 $\nabla B$ 的局部 $L^2$ 界。令 $b$ 为半径三盘内 $B$ 的均值。把联络分为 $b x^\perp/2$ 和局部一阶有界部分；在半径一至二选后者和动能的圆迹平方积分有界的圆，外侧选 $|k+br^2/2|\le1/2$ 的整数规范，DE 同一填盘法给圈内比较能量有界。确每个紧改动满足
$$
                           \Delta E_s\ge k\gamma-\delta                 \tag{T4}
$$
由定理 A 和 $|n+k|\ge n+k$ 即知。因此 $c b^2-C\le C+|k|\gamma+\delta$，给均值界。现在 Coulomb 联络局部 $H^2$ 有界，故标量方程各项给同样的 $H^2$ 界。

为使用 (B7) 中的加权改动，先把残差提高到二阶范数。所有协变范数在局部有界 Coulomb 标架内计算，向量势差的分量不用联络。取足够大的固定 $M>0$，解
$$
        R(V_1+\xi)+G_{V_1}^*G_{V_1}\xi+M\xi=0 .                        \tag{T5}
$$
线性化加 $M$ 的二阶型有一致的一阶强制下界。由单核谱段的显式二次型公式，主部为协变梯度平方与一形式的旋度、散度平方之和。其余系数在单位盘有一致界或一致 $L^4$ 界。逐盘 Hölder 和一阶到 $L^4$ 的插值，将交叉项代价控制为任意小倍主部加固定倍 $L^2$，再用有界重叠即可。故由型解和逐盘椭圆内估计求和，线性逆从 $L^2$ 到全局二阶空间一致有界。局部标架可用每个稍大盘上的 Coulomb 标架，系数满足二阶界，协变及普通二阶范数在内盘等价。非线性余项为含至多一阶导数的二、三次项，在全局二阶小球至 $L^2$ 的 Lipschitz 常数为小量。故 (T5) 有解且 $\|\xi\|_{H^2_{A}}\le C\sqrt\delta$。

以 $V_2=V_1+\xi$ 的紧支规范方向测试 (T5)，因 $\langle\xi,\mathscr D_{V_2}\varphi\rangle=\langle G_{V_1}\xi,\varphi\rangle$，得
$$
       (-\Delta+\Re(\overline{P_{V_1}}P_{V_2})+M)G_{V_1}\xi=0 .
$$
由正性知 $G_{V_1}\xi=0$，故 $R(V_2)=-M\xi$。联络改变量二阶小，$R(V_2)$ 的协变二阶范数仍为 $O(\sqrt\delta)$。取 $V_2$ 自己的盘内 Coulomb 标架，由其一阶场界、二阶原标架界和残差方程，自举得局部一致四阶界。更具体地，初始换标架由解散度方程取局部三阶相位，保留二阶范数。磁方程与标量方程的非线性先在一阶有界，升至三阶后各项在二阶有界，再升至四阶。若需要逐个光滑场，由 $V_1$ 的光滑性和 (T5) 局部自举即可。沿 $V_1+\theta\xi$ 能量连续且度不变，因 $\xi$ 全局二阶小，度可由在无穷远取好圆或拓扑积分连续性核实。Taylor 展开用 (T3) 的残差及一阶型上界，故
$$
 E_s(V_2)\le n\gamma+C\delta,\quad
 \|R(V_2)\|_{H^2_{A_2}}\le C\sqrt\delta,\quad
                      \|V_2-V_0\|_2\le C\sqrt\delta .                  \tag{T6}
$$

##### 二　传回引理对残差的容许范围

在平移观察下，$V_2$ 可在局部规范中取强 $H^3$ 子极限。由方程和二阶小残差及内估计，在稍小盘上也为强 $H^4$。极限场满足临界 (B1)，因为 (T4) 对 $V_2$ 用 $C\delta$ 替代 $\delta$ 成立。故极限自对偶。特别 $\|Q\|_\infty=o(1)$，尽管 $V_2$ 的模未必逐点小于等于一。

(B5) 的末式对 $V_2$ 多一源项 $S$，由标量残差的一阶协变导数和磁残差乘标量的线性组合给出，$\|S\|_2\le C\sqrt\delta$。以仍有正质量的左端求逆，将 $\chi=\chi_0+\chi_1$ 分开，$\|\chi_1\|_2\le C\sqrt\delta$，$\chi_0$ 满足 (B6)。确 $F$ 有界，$\partial_+u$ 的一致上界由局部四阶估计得到。

现在重复 (B7)。所用对角收敛只需四阶，因为需在 $H^2$ 控制一阶残差，$H^4$ 的校正势已足够。(B9) 的标量算子对逐个固定场有正谱隙，因为有限势能使 $F$ 在足够远的每个单位盘有正的积分下界，允许常数和起始半径依赖场。由 (B10)，
$$
 \int w|\chi|^2
 \le 2\int w|\chi_0|^2+2\|w\|_\infty\|\chi_1\|_2^2
       =o(\epsilon^2)+o(\delta)=o(\epsilon).
$$
(T4) 额外的 $C\delta$ 同样为 $o(\epsilon)$，所以得到原样的 (B7)。不改变正常态排除和逐点删除两段，所有极限均为真空或正单核。

##### 三　返回原场与一致斜率

这给出一组最短距趋于无穷的中心，使 $V_2$ 在各固定盘模规范接近 $U_s^0[X]$，误差一致趋零。这里不用驻点反向重构。确取 $V_2$ 的全部零点，任意平移的局部 $C^1$ 极限在有零点时为正单核，故所有零点最终简单正向且最小间距发散；单核原点的可逆导数及固定小圆的度同时保证极限零点由实有零点趋近。每枚都有固定大小盘上的正能量下界，故有限。有限能及统一内界给每个场在无穷远模趋一。故按度或由选心引理得到零点数为 $n$。若某些盘逼近失败，沿这些盘取极限，有限距离内有中心时两者趋于同一单核，距所有中心发散时都趋于真空，矛盾。乘积场的盘内逼近用统一尾和装填即可。

为避免弱初值在小尺度浓集，记 $(\zeta,a)=V_0-V_2$。用 (T6) 的同一表示，标量有界，故协变导数差和 $\operatorname{curl}a$ 均全局平方可积。精确展开动能的差，
$$
 D_{A_2+a}(P_2+\zeta)-D_{A_2}P_2
                =D_{A_2}\zeta-i a P_2-i a\zeta .
$$
扣去一阶变分，留下该差的平方乘一半及 $D_{A_2}P_2$ 与 $-ia\zeta$ 的内积。后者由局部一致四阶界和 (T6) 的全局二范数差控制为 $O(\delta)$，势能余项同阶。一阶变分用 $R(V_2)$ 及全局二范数差控制，分部积分用截断和稠密性，联络差只需自身及旋度平方可积。因此
$$
            \|D_{A_2}\zeta\|_2+\|\operatorname{curl}a\|_2
                         \le C\sqrt\delta .                            \tag{T7}
$$
此处上界用了 $E_s(V_0)-E_s(V_2)\le\delta$。在固定盘解零 Dirichlet 流函数取 $a$ 的局部 Coulomb 代表，得到 $H^1$ 范数 $O_R(\sqrt\delta)$，规范提升减常数后有相同的一阶界。标量乘此相位后仍与 $P_2$ 在局部一阶范数相差 $O_R(\sqrt\delta)$，用 $|P_0|\le1$、$|D_{A_2}P_2|$ 有界即可。按 (CL1) 的还原步骤去掉截模。因此原场在每个单位盘模规范接近同一分离乘积场。

全局规范与中心引理和 (N2) 的常数在闭右邻域一致。理由是配分片、模的局部积分下界、中心微分的可逆性、单核的带规范谱隙和位置尾界分别由 [V1, JR] 及联合降维部分统一保证。特别，在 (N23)–(N24) 的中心切片中，强凸和上界一致，故
$$
     E_s(V)-E_s(U_s[X])\asymp\|h\|_X^2 .
$$
这里直接使用强凸下界，无需单核谱在阈值一下的精细分簇结论。

由 (J1) 的系数和 $K_0'=-K_1,\ (rK_1)'=-rK_0$，
$$
 \begin{split}
 W_s(r)&=A_s\int_1^{\sqrt{s}}rK_1(a r)\,da+O(\epsilon K_0(\sqrt{s} r)),\\
 -W_s'(r)&=A_s\int_1^{\sqrt{s}}a r K_0(a r)\,da+O(\epsilon K_1(\sqrt{s} r)).
 \end{split}
$$
两者在 $r$ 充分大时均与 $K_0(r)\min(1,\epsilon r)$ 一致可比。其比在联合极限趋一，因两种积分的被积函数之比一致趋一，误差比主项小 $O(1/r)$。对 (J3) 重复 (R2) 的逐锚点求和，得总余项及速度上界 $|v_i-v_j|\le1+r_{ij}$ 下的一、二阶方向导数绝对值至多 $C\epsilon\sum e^{-(1+c)r_{ij}}=o(P_s)$。得 (T1)。反向只需能量 Taylor 上界和 (J2)。

按 (F6) 的测试和 (F1) 的坐标截距，
$$
 S_{-1}(V)\asymp\|h\|_X+\|\nabla_X E_s(U_s[X])\|_{\ell^2}
                 \ \ge c\big(\|h\|_X+\delta/n^{3/2}\big),\quad n\ge2 .
$$
(F4) 也适用，因余项多出的 $\epsilon$ 使远区总和至多 $Ce^{-2d}P_s$，而 $P_s\le C\delta\le C\epsilon$。这再给 $c W_s(d)/\sqrt n$ 的下界。以上结论先对任意 $\epsilon\to0,\delta/\epsilon\to0$ 的列成立，所有定量常数取自固定邻域的统一估计。若无相应的小常数门槛，逐次取两者都小于 $1/j$ 的违例即可矛盾。由此得 (T2)。

为见 (T2) 的量级最优，固定 $n=2$，取同心自对偶二度场作等变试场，能量为 $2\pi+C\epsilon$。在实径向 $f(r)e^{2i\theta},a(r)d\theta$ 类取极小，得不超过此值的驻点。简述直接法。截断可取 $0\le f\le1,0\le a\le2$。联络项给 $\int (a')^2\,dr/r<\infty$，由原点零迹有 $|a(r)|\le C r$，在每个紧环域的 $H^1$ 弱紧性与下半连续性给极小场。极限在原点附近有 $\int f^2 dr/r<\infty$，在外域 $\int[(f')^2+(1-f)^2]r\,dr<\infty$，故 $f\to1$。场在原点属于规定弱类，度由远处迹或好圆为二。原本在全部实径向类极小，因为截断不增能。任意紧支变分按旋转配以相位和反射配以共轭、联络变号取平均，成为此类的变分，故为真实驻点。下界 $2\gamma\ge2\pi$ 给超额 $O(\epsilon)$。同一个固定自对偶双核试场也说明仅要求 $\delta=O(\epsilon)$ 而不控制系数，不能保证中心间距发散。

#### 临界右侧的慢运动与两种分离时标

仍记 $\epsilon=s-1>0$ 且 $W_s$ 如 (J1)。本节先固定 $n\ge2$，允许 $s\downarrow1$，总能量超额 $\delta_0\le c_n\epsilon$。取 (H1) 的全时间解。令 $X$ 为下文相对于**修正场**选取的中心，$d$ 为其最短距，$r_{ij}$ 为距离，$n_{ij}=(p_i-p_j)/r_{ij}$，并记
$$
 P(t)=\sum_{i< j}W_s(r_{ij}),\qquad
 \mathcal F_s(X)_i=\sum_{j\ne i}(-W_s'(r_{ij}))n_{ij}.
$$
取 $c_n$ 和右邻域宽度充分小。常数允许依赖 $n$，与 $s$ 及时间无关。

**定理。** 存在 $\beta,\kappa>0$ 使解在全时间可连续选心，正时刻
$$
 \begin{split}
 \dot X&=\gamma(s)^{-1}\mathcal F_s(X)
                  +O(e^{-\beta d}P+e^{-\kappa t}\sqrt{\delta_0}),\\
 \|V-U_s[X]\|_X&\le C(P+e^{-\kappa t}\sqrt{\delta_0}).
 \end{split}                                                         \tag{LS1}
$$
场差在下述规范下计算。特别地，
$$
 \begin{split}
 P(t)&\asymp \big(P(0)^{-1}+t\big)^{-1},\\
 \delta(t)&=P(t)(1+O(e^{-\beta d}))+O(e^{-\kappa t}\delta_0).
 \end{split}                                                         \tag{LS2}
$$
对充分靠后的 $t\ge P(0)^{-1}$，定义大根 $\bar d$ 满足
$$
                  \frac{e^{\bar d}\sqrt{\bar d}}{\min(1,\epsilon\bar d)}
                      =t .
$$
则 $d(t)=\bar d+O_n(1)$。具体地，当 $\epsilon d(t)\le1$ 时
$$
          d(t)=\log(\epsilon t)+\tfrac12\log\log(\epsilon t)+O_n(1),
$$
而当 $\epsilon d(t)\ge1$ 时
$$
                 d(t)=\log t-\tfrac12\log\log t+O_n(1).                \tag{LS3}
$$
两式给出对数修正的相反符号。临界右侧任意小的 $\epsilon$ 下，前一时标可以持续到指数长时间，后一时标才是各固定 $s$ 的最终区间。

##### 一　修正场上的截面

在乘积标架中记 $U_0=U_s^0[X]$，$U_*=U_s[X]$，$Z$ 为 (M2) 的乘积协变平移，$G=G_{U_0}$。选取
$$
           V=U_*+h,\qquad Gh=0,\qquad Z^*h=0 .                        \tag{LS4}
$$
用 (T1) 的初始中心矩截面可得此表示。说明常数的一致性。选心时使用 (M6) 的平行标架，令 $J$ 为 $U_*$ 在当前点的移心导数。对某 $b>0$，
$$
 \|U_*-U_0\|_X+\|J-Z\|_{\ell^2\to\mathcal H_X}
                +\|GZ\|_{\ell^2\to L^2}\le C_n e^{-bd}.                \tag{LS5}
$$
前两项由联合降维的校正及其位置导数逐盘估计。具体说，对距组为 $R$ 的单位盘，除了 $Ce^{-b d}$ 的界还有与空组比较的 $Ce^{-bR}$ 界，取几何平均再求和。由局部标架换至 (M6) 时，外圆极角微分与单核联络之差存在指数尾，核盘内仅有有界乘子，故同一估计有效。末项由 (M7)–(M8) 或单核的规范正交和双尾估计。

因 $G(U_*-U_0)=0$，全局规范方程与 (M3) 相同，中心方程改为 $Z^*(V-U_0)=Z^*(U_*-U_0)$。其右边连同一阶位置导数为 $O_n(e^{-bd})$。由 (M11)–(M12) 的同一收缩，在中心矩截面与 (LS4) 间位置差至多 $C_n\|V-U_*\|_X$，右端取原截面的误差，因为在 $U_*$ 本身两种条件同时成立。场差也受同一界，反向同理，用 $C_X(U_*)=0$ 和中心显式导数可逆。由此在 (LS4) 中仍有 $\delta\asymp P+\|h\|_X^2$，因为小幅移心各边费用至多乘固定因子。这也给 $P\le C\epsilon$，最短距可统一要求充分大；各时刻由 (T1) 及耗散自动处于这一管内。按 (M3) 的唯一配对及时间隐函数论证得到全时间选心和标号。

##### 二　慢力的提取

令 $R=E_s'(V)$，$v=\dot X$，时间规范为 $\chi$。记 $N=\|h\|_X$，$a=e^{-bd}$，可减小 $b$。由 (J3)、(T1)、(F6) 中的中心链式法则，以下各界一致：
$$
 \|\nabla\mathcal E+\mathcal F_s\|\le C a P,\qquad
 \|E_s'(U_*)\|_2+\|\lambda\|\le C P,\qquad
 \|Z^*E_s'(U_*)-\nabla\mathcal E\|\le C a P .
$$
最后一式利用 $\nabla\mathcal E=J^*E_s'(U_*)$ 与 (LS5)。由 $E_s''(U_0)Z$ 的双尾估计 (M8)、(LS5) 及 Taylor 展开，
$$
      |Z^*R+\mathcal F_s|\le C(aP+a N+N^2),\qquad
                       \|R\|_{\mathcal H_X^*}\le C(P+N).
$$
也可对第一项仅用每个单核盘与单核平移零模的指数差及该列在盘外的指数尾。

在 (M13) 的两行中依次将 $GZv$ 换成 $GJv$，$Z^*Zv$ 换成 $Z^*Jv$，将被微分条件中的误差场换成 $h$。第一行直接得 $\|\chi\|_{H^1}\le C(\|R\|_2+(a+N)|v|)$。第二行有 $Z^*J=\gamma I+O(a)$、$\|G_V Z\|\le C(a+N)$，故 $|v|\le C\|R\|_2$。要保留慢力，还需没有耗散范数的估计。由 $G_V R=0$，
$$
       \|GR\|_{H^{-2}}\le C(a+N)(P+N)
$$
如 (M15)–(M18)，此处测试用 $(V-U_0)_P$ 乘 $H^2$ 函数的协变一阶范数。用 $S=-\Delta+\Re(\overline{P_{U_0}}P_V)$ 的二阶逆的对偶从第一行得到
$\|\chi\|_2\le C(a+N)(P+N+|v|)$。代回第二行，吸收小量即有
$$
       |\gamma v-\mathcal F_s|\le C(aP+aN+N^2).                         \tag{LS6}
$$

在 (LS4) 截面上，(M20) 与小扰动给
$$
  cN^2-CP^2\le L:=E_s(V)-\mathcal E(X)\le CN^2+CP^2,\qquad
                       N\le C(\|R\|_2+P).
$$
确线性项由 $CP N$ 控制，后一个估计用 $R$ 测试 $h$。结合 $|v|\le C\|R\|_2$ 有
$$
    L'=-\|R\|_2^2-\nabla\mathcal E\cdot v\le-cL+CP^2.
$$
由 (LS6) 速度一致充分小，且 $|\nabla P|\le CP$，故 $|(\log P)'|\le c/4$，向前积分时 $\int_0^t e^{-c(t-u)}P(u)^2du\le C P(t)^2$。于是 (LS1) 成立。由 (J2)–(J3) 及 $P\le C e^{-bd}$ 得 (LS2) 第二式。

##### 三　两个间距定律

按 (F1) 的截距速度且此处 $n$ 固定，有 $c_n P\le|\mathcal F_s|\le C_n P$。因 $\nabla P=-\mathcal F_s$，(LS1) 给
$$
         -C P^2-b(t)P\le P'\le-cP^2+b(t)P,\qquad
                 b(t)=C e^{-\kappa t}\sqrt{\delta_0}.
$$
对 $1/P$ 取积分因子，用 $\int b\le C$ 即得 (LS2) 第一式。由 (T1)，固定点数下 $P\asymp e^{-d}\min(1,\epsilon d)/\sqrt d$，此处单对随距离递减。故当 $t\ge P(0)^{-1}$ 时有大根且 $d(t)=\bar d+O(1)$，因为左端取对数后在大距离的一侧导数均不小于 $1/2$。若 $\epsilon d\le1$，取对数给 $d-\tfrac12\log d=\log(\epsilon t)+O(1)$，直接反解。若 $\epsilon d\ge1$ 则 $d+\tfrac12\log d=\log t+O(1)$，同理得 (LS3)。

##### 四　统一的径向时钟和相位修正

令 $\phi_s=-W_s'$，$\nu=\sqrt s-1$，$c_s^0=A_s\sqrt{\pi/2}/\gamma(s)$。由 (J1) 或 (T1) 末段的积分，对大 $r$ 一致有
$$
 W_s(r),\ \phi_s(r),\ -\phi_s'(r)
     = A_s\sqrt{\frac{\pi}{2r}}\,e^{-r}(1-e^{-\nu r})(1+O(1/r)) .      \tag{LS7}
$$
此记号表示三个量分别等于右式。确在积分中令 $x=(a-1)r$，各渐近因子可按 $1+O((1+x)/r)$ 取出，$e^{-x}$ 下从零到任意上限的条件一阶矩有界。系数差的相对贡献为 $O(\epsilon/(e^{\nu r}-1))=O(1/r)$，一阶和二阶导数同理。再微分一次也可得 $|\phi_s''|\le C\phi_s$。

取 $z_0=d(0)$，或与之相差有界的大数，令
$$
            z(0)=z_0,\qquad \gamma(s)\frac{dz}{dt}=\phi_s(z).
$$
由 (LS7) 对数斜率有界且远离零，积分知
$\phi_s(z)^{-1}\asymp\phi_s(z_0)^{-1}+t$。由 (LS2) 即有
$$
                 d(t)=z(t)+O(1)\qquad(0\le t<\infty).                 \tag{LS8}
$$
沿任意 $tP(0)\to\infty$ 的联合极限，$z-z_0\to\infty$，并且
$$
          \frac{t\phi_s(z)}{\gamma(s)}\to1,\qquad
          z=\log t-\tfrac12\log z+\log c_s^0+
                             \log(1-e^{-\nu z})+o(1).                 \tag{LS9}
$$
第一式对 $\gamma\int_{z_0}^z du/\phi_s(u)$ 在端点用 (LS7)，距端点 $l$ 的相对被积函数受 $Ce^{-l/2}$ 控制且逐点趋于 $e^{-l}$。

具体地，若 $\nu\log t\to b\in(0,\infty]$，则 $z/\log t\to1$。确 $\nu\gtrsim1/\log t$，在 (LS9) 用 $z\ge1$ 即给对数误差。因此
$$
 z=\log t-\tfrac12\log\log t+
                       \log\!\big[c_s^0(1-e^{-b})\big]+o(1).           \tag{LS10}
$$
若 $\nu\log t\to0$，则 $\nu z\to0$，且 $\epsilon t\to\infty$，后者由 $P(0)\le C\epsilon$ 得到。于是
$$
 z=\log(\epsilon t)+\tfrac12\log\log(\epsilon t)
                         +\log\!\big[c_1^0/2\big]+o(1).               \tag{LS11}
$$
其中 $c_1^0$ 取连续延拓。

##### 五　通过两个时间区间的形状变化总量

仅为此段假设中心初始直径至多 $C_0 z_0$，$C_0$ 固定，沿时间扣去瞬时重心。下述长度估计对 $s$ 和该初始类一致。以 $u=\log z$，$y=(X-\bar X)/z$。记 $\mathcal B_n$ 为满足 (S2)、最短距一的全部中心化形状构成的集合。则
$$
 \int_{\log z_0}^\infty |dy/du|\,du\le C,\qquad
 |\{u\ge\log z_0:\operatorname{dist}(y,\mathcal B_n)>\eta\}|
                              \le C_\eta\quad(\eta>0).                 \tag{LS12}
$$
因此即使改变耦合，轨道也不能在两类相隔固定正距离的形状之间往复任意多次。此估计没有断言随参数改变时最终射线连续。

**证明。** 在 $0\le t\le P(0)^{-1}$，由 (LS1)–(LS2) 有 $\int|\dot X|dt\le C$，$z-z_0\le C$，故归一化长度至多 $C/z_0$，对应的 $u$ 区间长度也有此界。之后以 $z$ 为时间，(LS1)、(LS7)–(LS8) 给
$$
 \frac{d X}{dz}=\sum_{i< j}\frac{\phi_s(|p_i-p_j|)}{\phi_s(z)}
                                N_{ij}(X)+O(e^{-c z}),                \tag{LS13}
$$
$N_{ij}$ 为两端带正负号的单位方向列。初始层尾已可吸收，因为 $t\gtrsim1/\phi_s(z)\gtrsim e^z$，且 $\phi_s(z)^{-1}\lesssim t$。所以 $y$ 和 $dy/du$ 有统一上界。采用 (S1) 的证明，改用
$$
 H_s(u,y)=|y|^2/2+\sum_{i< j}
             \frac{W_s(z\rho_{ij})}{z\phi_s(z)},\qquad
 a_{ij}=\frac{\phi_s(z\rho_{ij})}{\phi_s(z)},\quad
 g=\nabla_y H_s .
$$
由 (LS7) 对数导数为 $-1+O(1/r)$，且 $z\rho_{ij}\ge z-C$，得 $a_{ij}\le C e^{-(z/2)(\rho_{ij}-1)_+}$，
$|\partial_u H_s|\le C/z$。前述有限维证明所需的
$$
 L=H_s+C_1/z,\qquad L'\le-c(|g|^2+1/z),\qquad
 |Q(y,\sqrt{a/\rho})-L|+|\nabla_b Q(y,\sqrt{a/\rho})|\le C/z
$$
均一致成立，仍有 $\nabla_y Q=g$。

令 $\mathcal V$ 是包含所有这些变量的固定闭盒中 $Q$ 的所有临界值，必要时扩大盒使含原点。由 (S6) 及远离临界值处的紧性，统一取 $\theta<1$ 使
$$
 \operatorname{dist}(L,\mathcal V)^\theta\le C(|g|+z^{-1/2}).
$$
可取 $\theta\ge1/2$。因 $L$ 严格递减，在其固定有界值域上
$$
 \int |g|\,du\le C\int\frac{-L'\,du}{\operatorname{dist}(L,\mathcal V)^\theta}
                           \le C'
$$
由有限多个幂次小于一的奇点可积。加上 (LS13) 的误差即得长度界。对任意 $\eta>0$ 和充分大的 $z$，若 $\operatorname{dist}(y,\mathcal B_n)>\eta$ 则 $|g|\ge c_\eta$，否则取 $z\to\infty$ 子列，点位和权重收敛，(LS8) 使最短距趋一，非接触权重消失，$g\to0$ 即得 (S2)，矛盾。积分 $-L'$ 控制这些时刻的测度。小 $z$ 区间长度对给定 $\eta$ 有界，得 (LS12)。

##### 六　能贯穿临界转换的真实轨道

任意满足 (X0) 的全正接触构型 $Y$，以及 (Z4) 中有严格互补分量平移的构型，均可由一族真实耗散解实现，使
$$
 X=zY+v\log z+r_*+k_*+m_*+O(z^{-\sigma})                              \tag{LS14}
$$
在整个 $z\ge z_0$ 上对 $\epsilon$ 一致。全正时置 $v=0$。$z_0$ 可取充分大的固定常数，常数向量与对应固定参数定理相同。沿 $tP(0)\to\infty$，
$$
     \frac{t\delta(t)}{\gamma(s)}\longrightarrow |Y|^2,\qquad
                            t\dot X\longrightarrow Y .                 \tag{LS15}
$$
故 (LS10)–(LS11) 在这些轨道上给出带常数项的位置展开，并非仅以一维方程作形式插值。

**证明。** 始终取 $0<\epsilon\le\epsilon_0$，先固定构型及 (Z5) 的一组常数解（全正时固定 $m_*$），再取 $z_0$ 充分大，最后逐参数选初值。初始参数现在选择 $U_s[X(0)]$ 本身，不用乘积。能差至多 $C\epsilon\sqrt{z_0}e^{-z_0}$，而 (LS4) 的初始 $h=0$。在 (LS6) 之后积分时 $L(0)=0$，故 $N\le C P$，(LS13) 自 $z_0$ 即成立，常数对初值小参数球和耦合一致。有限时间的连续依赖见热流第六节，校正场对中心的连续性用 (LS5)。对 $r=z+l,\ |l|\le C\log z$，由 (LS7)
$$
 \frac{\phi_s(z+l)}{\phi_s(z)}
           =e^{-l}\left(1+O((1+|l|)/z)\right)
$$
对整个右邻域一致。在 (Z4) 的证明中，$P$ 边对应 $l=O(1)$，$D$ 边对应 $l=O(\log z)$。强稳定方程的 $O(1/z)$ 和慢方程的 $O(z^{-\eta})$ 均保持原阶，投影到 $K$ 时 $P$ 边的纵向误差仍被消去。故常数方程、线性化及收缩球的出入方向不变，按同样退缩法可选出数据。详言之，在快变量半径 $M/z$ 的面上外向速度至多 $(-cM+C)/z<-M/z^2$。对慢变量取 $u=\log z$，半径 $R=e^{-\sigma u}$，两球内慢余项为 $o(R)$。非负谱面上 $(|\xi_+|^2-R^2)'/2\ge\sigma R^2-o(R^2)>0$，负谱面上相应导数不超过 $-(\lambda_--\sigma)R^2+o(R^2)<0$，$\lambda_-$ 为最小负谱绝对值，空谱略去。初始位于出口面时，由带约束光滑初值的正向导数或对上述严格界向右积分，任意近的稍后时刻已有严格外点。因此首触时间在初始边界也连续，闭球退缩反证仍成立。由此，得 (LS14)。全正情形直接去掉 $D$ 边相关项，允许预设 $m_*$。这里不使用高阶展开。最后，非接触权重指数小，零权接触贡献消失，$P$ 边的权重趋于 $e^{-B_e\cdot r_*}$。由 (LS9)、(LS13)、权重和恒等式及 $L=O(P^2)$，得到 (LS15)。

### 第五卷　临界流形、簇间应力与异号分支

#### 包括重核的临界慢流

前述大间距近似不适用于几个核正在相遇的时段。这里允许固定点数下涡旋任意重合，并处理随着时间无限分开的轨道。关键是用首一多项式系数作局部坐标。重核处分开标号的零点本身一般不可微。

##### 一　结论

固定 $n\ge1$。令 $\mathcal M_n$ 为度 $n$ 自对偶解模规范的集合，按 [V1, JM5] 由根的多重集合参数化。写 $U(q)$ 为 $q\in\mathcal M_n$ 的代表。置
$$
 \mathcal H(q)=\tfrac18\int(1-|P_{U(q)}|^2)^2,\qquad
 T_j=\partial_j U-\mathscr D_U a_j,\qquad
 (-\Delta+|P_U|^2)a_j=G_U\partial_j U,\qquad
 g_{ij}=\langle T_i,T_j\rangle_{L^2}.
$$
代表取同一无穷远标架，$G_U=\mathscr D_U^*$，所以 $T_j$ 是与规范方向正交的导数。以 $g$ 定义长度及距离。由下文，$g$ 为完备光滑度量，$\mathcal H$ 光滑，均允许重根。令 $\Psi_\tau$ 为
$$
                  \frac{dq}{d\tau}=-\operatorname{grad}_g\mathcal H(q) \tag{A1'}
$$
的流。它在全部有限正负时间存在。

**定理。** 在 (H2) 的有限能量弱解类中按共轭约定取 $\deg V(0)=n\ge1$，常数可依赖固定的 $n$。令 $\epsilon=s-1\ge0$ 充分小，$E_1(V(0))-\pi n=\Delta_0$ 充分小。解 (H1) 可以在全时间取连续参数 $q(t)$ 和局部规范表示
$$
 V(t)=U(q(t))+w(t),\qquad G_Uw=0,\qquad T^*w=0.
$$
在以 $U(q(t))$ 为参照的协变一阶范数下，对某常数 $C,\kappa>0$ 有
$$
 \begin{aligned}
 \|w(t)\|_{U(q(t))}&\le C(\sqrt{\Delta_0}e^{-\kappa t}+\epsilon),\\
 |\dot q+\epsilon\operatorname{grad}_g\mathcal H(q)|_g
                       &\le C(\Delta_0 e^{-\kappa t}+\epsilon^2).
 \end{aligned}                                                        \tag{A2'}
$$
速度式用于正时刻。特别对每个固定 $L<\infty$，任意起始时刻 $t_0\ge0$ 及 $\epsilon>0$，
$$
 \sup_{0\le\tau\le L}\operatorname{dist}_g
 \big(q(t_0+\tau/\epsilon),\Psi_\tau(q(t_0))\big)
              \le C_L(\Delta_0 e^{-\kappa t_0}+\epsilon).              \tag{A3'}
$$
这些界不预设参数所在的紧集。$\epsilon=0$ 时解模规范以指数速度趋向某一自对偶解。对于 $\epsilon>0$，(A3') 是长度 $O(\epsilon^{-1})$ 的逐窗估计，未声称一条固定初值的近似轨道在无限时段都一致接近。

##### 二　流形和二阶型

在复坐标 $\zeta=x_1+i x_2$ 下，令 $p$ 为以指定根为零点的首一多项式，在其系数的任意有界小邻域取
$$
 P^0=\frac{p}{\sqrt{1+|p|^2}},\qquad
 A^0=\tfrac12\nabla^\perp\log(1+|p|^2).
$$
于是 $D_+P^0=0$。在包含全部根的固定大盘外，$\arg(p/\zeta^n)$ 可取趋零的实提升，在环带截断，对两者施负此相位的规范。这样无穷远的标量相位固定为 $n\theta$，各阶参数导数的所有固定阶空间范数平方可积，直接由 $|p|\gtrsim|\zeta|^n$ 得到。写
$$
       U=(e^{a/2}P^0,A^0-\nabla^\perp a/2),\qquad
       -\Delta a+|P^0|^2(e^a-1)=1-|P^0|^2-2B^0 .
$$
由 [V1, JM5] 解存在，$a$ 在根处光滑，因为点源对数部恰消掉；无穷远 $a$ 及导数由自对偶场的指数尾与参照模的代数尾控制。指数尾可在 $h=-\log|P|^2$ 的方程中以 $C e^{-c|\zeta|}$ 作比较，再用逐盘内估计。故 $a$ 属于各阶 $H^m$。线性化 $-\Delta+|P|^2$ 在一阶型上有正谱隙，由无穷远 $|P|\to1$ 和局部紧性即可。椭圆隐函数定理给各阶空间的光滑系数依赖。选外域相位固定后，实际标量和联络减去真空标架的差连同参数导数均有指数尾。对参数导数，在外盘对 $h$ 方程微分，出现 $-\Delta+e^{-h}$ 及由低阶导数产生的指数小源，以外域比较或小权共轭逐阶得到。联络由 $A=n\,d\theta+\nabla^\perp h/2$ 得出。

在 $U$ 上令
$$
                 \mathcal L=E_1''(U)+G_U^*G_U .
$$
其二次型为两项自对偶方程的一阶线性化及规范条件的平方和，由 (B4) 即得。核恰为 $2n$ 个 $T_j$ 的实张成，其中 $j$ 遍历多项式系数的实虚部。确实它们在核内。反之设核向量 $(\xi,a)$，由椭圆性光滑。在根外写 $b+ic=\xi/P$。第一式给
$$
 \partial_+(b+ic)=i(a_1+i a_2),\quad
               a=\nabla c-\nabla^\perp b .
$$
后两式给 $(-\Delta+|P|^2)(b+ic)=0$。局部扣去 $\partial_+$ 方程一个光滑特解后，商为全纯函数，重数 $m$ 根处至多有 $m$ 阶极点。

全部主部唯一对应于一个 $\dot p/p$，$\deg\dot p< n$，由部分分式分解即知。系数微分和水平校正只在该主部之外加光滑项，故 $T_j$ 线性无关，减去相应组合后商在平面光滑且在外域平方可积。这时带正势的方程使商为零，联络差也为零。因而度量正定。由外域真空型、带规范椭圆性和局部紧性，如首研第八节，在 $\ker T^*$ 上有严格一阶强制界，且在系数紧集上一致。

**无界点组。** 给出所用的一致性论证。任意有限 $n$ 的点组序列可取子列，分成组内直径有界、组间距离趋于无穷的若干组。各组取平移后首一因子的系数为实坐标。不同组的因子互素，乘积映射有可逆微分，局部确给原流形坐标。各组在平移后的固定坐标邻域中操作，其大小不随序列缩小。以各组的自对偶场作乘积，记为 $(P^b,A^b)$。该乘积有 $D_+P^b=0$，$2B^b-(1-|P^b|^2)$ 为不同组模亏的乘积和。它在全局各固定阶 Sobolev 范数为 $O(e^{-\alpha R})$，$R$ 为组间距，参数微分同样，因为组数固定，模亏及导数有一致指数尾。$-\Delta+|P^b|^2$ 用互不交的组盘及外域平方和分割，有一致谱隙。于是上面的实标量方程用收缩得到各固定阶均为 $O(e^{-\alpha R})$ 的校正，连同参数微分。校正后由唯一性就是所求多组解。

在各组的大盘内扣除其余组真空相位，靠近单组处各阶局部系数和导数与单组解趋同。这里组的相位在外域已固定，故扣除其他相位不依赖正在变化的系数。全局普通参数导数是相应单组参数导数的移植加 $o(1)$，误差在任意固定阶协变范数趋零，可在半径 $R/4$ 截断移植。对水平校正 $a_j$ 同样成立，因为单组校正及导数也由带质量方程有指数尾，代入多组方程的残差趋零。各阶参数导数的范数及度量的有限阶导数有界，度量趋于各组度量之直和。$\mathcal H$ 及其导数也趋于分组之和。

对 $\mathcal L$ 的一阶强制性，给每个单组加上 $\sum_j|\langle T_j,w\rangle|^2$ 后有严格正下界。用支在半径 $R/4$ 内、在 $R/8$ 内等于一的平方和分割，导数产生 $O(R^{-2})$ 误差，外部真空型一致正。局部投影项由上述移植近似给出全局投影项加 $o(1)\|w\|_{U}^2$。这证明对所有点组有同一常数
$$
 \mathcal L[w]+\|\operatorname{proj}_{\operatorname{ran}T}w\|_2^2
                      \ge c_n\|w\|_U^2 .                              \tag{A4'}
$$
否则取违反序列分组即矛盾。相同的子列论证说明，每一点都有半径统一的局部系数图，内含以该点为心的固定度量球，图内 $g,g^{-1}$ 和所需有限阶导数、$\mathcal H$ 的相应导数有统一界。具体可取图中系数球半径下界、最小度量特征值下界及各范数上界倒数之最小值，对所有可选分组及系数图取上确界。若不能统一，就有此上确界趋零的序列，与子列分组所得的固定正下界矛盾。度量支配从图心到图边的长度，故 Cauchy 序列最终在一图的内部紧集，流形完备。$\operatorname{grad}_g\mathcal H$ 和其协变一阶导数有界，给 (A1') 的完备性和有限时间流微分界。

##### 三　管邻域确实包含全体低能场

先证明对任意 $\Delta_0\to0$，原场在某规范下与一个 $U(q)$ 的协变一阶差趋零。按 (T3) 取 $s=1$，这里热流全能量证明只用 $s>0$ 的初值构造、局部热估计、能量恒等式及延拓；定理 A 的下界换成自对偶平方下界即可。也可按 (T5)–(T7) 取得光滑比较场 $V_2$，其与截模初值的 $L^2$、标量协变梯度差和旋度差均为 $O(\sqrt{\Delta_0})$，模统一有界。它的能量趋于 $\pi n$，局部模规范紧，任意平移子极限都是有限能量自对偶场，由平方配方即可。

依次取相互距离发散的中心使 $|P_{V_2}|\le1/2$，每次过子列。每个极限是非真空自对偶场，有正整数度，故至多取 $n$ 次。取尽后在各中心的固定充分大半径盘外模大于 $1/2$。各盘的度由局部收敛和单组外圈非零迹给出，故总和为 $n$，所有能量都落入这些组，即先取序列上极限再令盘半径趋无穷，外部能量趋零。按上一节将各极限场按实际中心组合为 $U(q)$。每个固定盘内两场模规范一阶误差一致趋零，因为从盘心平移观察，或同时趋向同一个群，或都趋向真空。

可按全局规范引理的单位盘拼接取得与 $U(q)$ 的全局一阶小差。说明在重核下所需的变化。固定正半径的每个小重叠盘内 $|P_U|$ 有统一正的 $L^2$ 下界，否则取分组极限给在开集上恒零的真空或有限度自对偶场。故原拼接的相位商估计仍成立。局部能量小时仍可取真空规范，小差在内盘用局部收敛，外盘用两场的能量和的平方根，按有限重叠求平方和，先令序列趋于极限再扩大盘半径。分析原初值时，可在单位盘上先取联络差的 Coulomb 规范，按 (T7) 后的还原论证。亦可直接注意原截模场的两种能量密度与 $V_2$ 相差在 $L^1$ 趋零，由 (T6)–(T7) 且总能量有界，故同一外部能量论证适用。去掉截模用抗磁及 $L^4$，如 (CL1)。这证得所需管邻域入口。

在入口表示附近用未知数 $(\beta,q)$ 解
$G_U(g_\beta V-U)=T^*(g_\beta V-U)=0$，$\beta$ 取实 $H^2$。在基准解上对相位的导数为 $(-\Delta+|P_U|^2,0)$，中心列下块为 $-g$。标量逆及 (A4') 一致，故如 (M11) 以统一收缩半径得到局部唯一表示。换图时以下两点保证一致。

1. 同一组自对偶场用不同标架表示时，条件在相应相位下等变。若两个近表示的参数不能落在同一小图，则可取误差趋零的序列，按第一组中心分组。在每个簇的固定平移窗内，两组自对偶场的模之差局部趋零。由分组紧性和模唯一决定根及其重数，第二组在这些窗内各簇的根集按重数收敛到同一极限。总数为 $n$，因此在第一组所取系数图中坐标差趋零，矛盾。
2. 两个代表已在同一小图时，相对相位 $g_0$ 满足 $\|d g_0\|_{H^1}$ 小（先控制 $-i\bar g_0d g_0$ 的一阶范数再用二维四次嵌入），且 $\|(g_0-1)P_U\|_2$ 小。这由两个联络和标量的差以及同图代表的光滑性给出。$-\Delta+|P_U|^2$ 的统一正隙给 $\|g_0-1\|_{H^2}$ 小，亦可逐盘用模的局部下界和 Poincaré 直接求和。因而可取统一小的实 $H^2$ 提升，属于同一局部唯一范围。

由 (A4') 及 Taylor 估计，所取截面中 $E_1(V)-\pi n\asymp\|w\|_U^2$。而耗散保证
$$
 E_1(V(t))-\pi n\le E_s(V(0))-\pi n\le\Delta_0+\epsilon(\pi n+\Delta_0).
$$
故轨道不离开这一管。参数由一阶连续性连续，正时刻可微，按 (M13) 前的弱拓扑隐函数论证，用标量方程在 $H^1\to H^{-1}$ 的同一逆。

##### 四　临界势的水平力

在所算时刻选瞬时水平标架，即用实相位导数 $-a_j$ 消去 $\partial_j U$ 的竖直部分。记 $N=\|w\|_U$。由 (M13) 原样微分，换 $Z$ 为 $T$，背景为 $U$，此时 $G_U T=0$ 精确成立。由 $G_V R(V)=0$ 及逐盘乘法估计，
$$
 \begin{split}
 \|\chi\|_{H^1}&\le C(\|R(V)\|_2+N|\dot q|),\\
 \|\chi\|_2&\le C N(N+\epsilon+|\dot q|),\\
 |g\dot q+T^* R(V)|&\le C N(\|\chi\|_2+|\dot q|).
 \end{split}
$$
第二式如 (M15)，因为在协变一阶范数的对偶中 $\|R(V)\|\le C(N+\epsilon)$。第三式用 $G_VT-G_U T$ 的范数至多 $CN$，以及参数导数的统一界。这先给 $|\dot q|\le C\|R(V)\|_2$。再由 $E_1''(U)T=0$，临界势的规范不变性及其导数界，
$$
    T^*R(V)=\epsilon\,d\mathcal H(q)+O(\epsilon N+N^2).
$$
于是 $|g\dot q+\epsilon\,d\mathcal H|\le C(\epsilon N+N^2)$。

置 $L=E_s(V)-\pi n-\epsilon\mathcal H(q)$。如 (LS6) 之后的法向估计，由 (A4')、$E_s'(U)=O(\epsilon)$ 一致有
$$
 cN^2-C\epsilon^2\le L\le CN^2+C\epsilon^2,\qquad
 N\le C(\|R(V)\|_2+\epsilon).
$$
故
$L'=-\|R(V)\|_2^2-\epsilon\,d\mathcal H(\dot q)\le-c'L+C\epsilon^2$。
积分给 (A2')，用 $2\epsilon N\le\epsilon^2+N^2$。在慢时间将 $q(t_0+u/\epsilon)$ 代入 $\Psi_{\tau-u}$，以流微分的一致有界性沿 $0\le u\le\tau$ 对误差积分，得到 (A3')。$\epsilon=0$ 时参数速度可积，结合完备性、局部光滑表示及法向估计得所称指数收敛。

#### 任意固定度临界点的紧性与簇间应力

这里的“簇”可以包含任意固定个重合或不重合的核，各簇的内部形状不作对称假设。使用前节的临界流形，但不要求总势能接近该流形上的最低值。

**定理。** 固定 $n\ge2$。

1. $\mathcal H$ 在 $\mathcal M_n$ 上的全部临界点模平移构成紧集。特别存在 $b_n>0$，所有临界值均在 $n c_*+b_n$ 以上或等于该数。
2. 若 $s_j=1+\epsilon_j,\ \epsilon_j>0,\ \epsilon_j\to0$，$V_j$ 为度 $n$ 的任意有限能量驻点，$E_{s_j}(V_j)\to\pi n$，则在平移和规范之后，可取子列向某个自对偶场 $U(q)$ 在全局一阶场差范数收敛，且 $q$ 为 $\mathcal H$ 的临界点。因此
$$
                E_{s_j}(V_j)=n\gamma(s_j)+
                   \epsilon_j(\mathcal H(q)-nc_*)+o(\epsilon_j).       \tag{Y1}
$$
若各驻点二阶稳定，则该临界点的 Hessian 非负。

这里的困难在于只有每个簇内的尺度有界，不能把各簇当成简单单核。又因 $\epsilon$ 与最短簇间距 $d$ 的倒数可任意比较，误差必须保留临界端的消去。下文不使用临界势沿任一分离路径的全局单调性。

##### 一　局部矩与带约束分支

为排除分裂，假设抽到至少两簇。若全局紧性失败，在第一种情形取临界点序列，在第二种情形用临界慢流第三节的静态入口，得到至少两个相互分离的簇，簇数和各度固定。每簇在其参考点 $p_i$ 附近的自对偶模参数有界，取子列使之收敛，写 $d=\min_{i\ne j}|p_i-p_j|\to\infty$。对第二种情形，因 $E_1\le E_s$，入口确实适用。每个驻点可取光滑规范。

在每个极限簇的固定盘内取实光滑紧支函数 $\psi_l$，使
$$
                   C_l(V)=\int\psi_l |P_V|^2
$$
在该簇的模空间上给局部坐标。其个数为该簇度的两倍。确任一模方向若模平方的导数处处为零，按前节核计算，其商在根外纯虚，各极点主部都必须为零，故方向为零。有限维对偶性遂给出有限个所需函数，可扩大一次固定盘包含其支撑。每组测试平移至 $p_i$。取实际待考察场的各矩值为固定右端 $c_l$，在下文改变 $s$ 时不动。在分离极限它们收敛到各对应极限簇的矩值。

在每个单独的簇及合簇场上解
$$
                 E_s'(U_s)+C'(U_s)^*\lambda_s=0,\qquad C(U_s)=c .     \tag{Y2}
$$
在单簇问题中只用其对应的那些坐标。对单簇，先在 $s=1$ 取给定坐标的自对偶解。以之为背景 $U_b$，在 (Y2) 首式加 $G_b^*G_b(U_s-U_b)$。由 (A4') 和矩微分在核上的可逆性，带约束微分从 $H^1\oplus\mathbb R^{2m}$ 到 $H^{-1}\oplus\mathbb R^{2m}$ 可逆，$m$ 为簇的度。具体先分解平移及形状核与其正交补，矩条件给核分量，亦可用矩的有界右逆先求零矩空间的强制方程再取乘子。逐盘椭圆估计给各高阶逆。由隐函数定理解在固定邻域光滑依赖参数和矩值。对规范方向测试，$(-\Delta+\Re(\overline P_b P_s))G_b(U_s-U_b)=0$，故规范项消失。

单簇在固定外盘取真空标架，模、磁场和速度 $v=d\arg P-A$ 对真空之差连同固定阶导数及一阶 $s$ 导数以 $C e^{-.998 r}$ 衰减，$r$ 相对于本簇参考点。给出理由。在固定的自对偶外部标架中带规范线性化在盘外趋于对角真空算子 $-\Delta+1$，背景的尾及各阶导数可取任意小于一的速率。以 $\exp(.999\sqrt{1+r^2})$ 为权，其共轭算子在远外域由实部估计有下界 $1-.999^2-o(1)$ 和梯度项控制。先截断权的对数，分部时实部损失仅为对数斜率平方，固定内盘误差由无权逆控制。逐盘内估计求和给高阶加权逆，矩项全在固定盘。隐函数定理可在同一权空间内使用，因为参数源乘 $1-|P_b|^2$ 指数衰减。对 $s,c$ 只需一次缩小固定邻域，换到模和速度表达即有所称界。

令 $U_s^b$ 为各单簇 (Y2) 解的乘积，联络相加。将这些解和乘子合并作 (Y2) 的初始值，规范条件相对于 $U_s^b$ 取。全局残差在任一所需固定阶范数及其 $s$ 导数，连同矩残差及导数均至多 $C e^{-.95d}$。在簇的固定盘内，去掉其他簇的外部真空相位，因其他场与真空相差 $O(e^{-.998(d-C)})$，亦覆盖紧支乘子项。外部残差作乘积展开，每项至少含两簇的尾，按 $r_i+r_j\ge d$ 留小指数后可积分。相位在外部取固定代表使 $s$ 导数没有长程项。由 (A4') 的分组证明和矩微分的分块可逆性，合簇问题的带规范线性逆有统一界，因单簇分支与自对偶场及乘子相差 $O(s-1)$，可取为固定小扰动。收缩并对 $s$ 微分，得到精确合簇解 $U_s^a$ 及乘子，满足
$$
       \|U_s^a-U_s^b\|_{H^4_{\rm cov}}+
       \|\partial_s(U_s^a-U_s^b)\|_{H^4_{\rm cov}}\le C e^{-.95d}.      \tag{Y3}
$$
这里采用同一乘积外部标架及相对小规范；有界重叠盘内的局部范数平方和给协变范数。背景随 $s$ 的导数在局部标架一致有界。规范项消失的证明同单簇。

此分支在 $s=1$ 恰为自对偶场。由临界慢流第二节的分组近似，合簇自对偶场的矩函数及一阶导数趋于单簇直和，在单簇矩取值附近解合簇矩方程即可。其场和乘子零在上述唯一性邻域。这里以及对原序列的识别都可先以小规范解 $G_b(V-U_s^b)=0$，由 $-\Delta+|P_b|^2$ 的一致逆和一阶小量收缩得到。因而若最初取的是临界点序列，$U_1^a$ 正是所取自对偶场。若取第二种序列，原场在 $s=s_j$ 满足 (Y2)、乘子为零，且在一阶小邻域内，由一阶型空间的同一局部唯一性，正是 $U_{s_j}^a$。

##### 二　单簇远处的定向系数

在单簇外部令 $T=1-|P|^2$，$m=\sqrt s$。由无约束 Euler 方程
$$
 (-\Delta+s)T=sT^2+2|DP|^2,\qquad
 (-\Delta+1)B=T B-\nabla\log F\cdot\nabla B,\qquad F=|P|^2 .
$$
源项及其相应导数以 $O(e^{-1.9r})$ 衰减。设 $(\lambda,f)=(1,B)$ 或 $(m,T)$，则以 $\omega=x/r$ 在本簇坐标中有
$$
 \begin{split}
 f(x)/K_0(\lambda r)&=c_f(\omega,s)+O_{C_s^1}(r^{-1}),\\
 \nabla f(x)/K_0(\lambda r)&=-\lambda\omega\,c_f(\omega,s)
                                                +O_{C_s^1}(r^{-1}).    \tag{Y4}
 \end{split}
$$
误差记号指归一化后的余项及其 $s$ 导数，系数的角导数也一致有界。事实上以固定盘内真实光滑函数延拓，令 $L=(-\Delta+\lambda^2)f$，则
$$
              c_f(\omega,s)=\tfrac1{2\pi}\int e^{\lambda\omega\cdot y}L(y)\,dy .
$$
在 $|y|\le r/2$ 内用
$|x-y|=r-\omega\cdot y+O(|y|^2/r)$，
$|x-y|\ge r-\omega\cdot y$，将卷积核除以 $K_0(\lambda r)$，其与 $e^{\lambda\omega\cdot y}$ 的差受 $C(1+|y|)^3 e^{\lambda |y|}/r$ 控制。对梯度用 $K_0'=-K_1$，对质量微分用两个对数导数相减并利用 $||x-y|-r|\le |y|$，至多另加固定次幂。外部 $|y|>r/2$ 由源的更快衰减和核在零的可积奇性给指数小量，取 $m<1.1$ 即足够。

在 $s=1$，$T=2B$，所以 $c_T=2c_B$。此时 $(-\Delta+1)T=T^2+2|DP|^2$ 在全平面非负且不恒零，故对各簇及全部方向有共同正下界 $c_B(\omega,1)\ge c>0$。这个论据不要求单簇为径向场。

##### 三　合簇应力在垂直平分线上的通量

用实应力
$$
 S_{ab}=\Re(\overline{D_aP}D_bP)
           -\tfrac12\delta_{ab}(|DP|^2-B^2+sT^2/4).
$$
在无约束区域 $\operatorname{div}S=0$。确展开散度，标量实部用 $D_A^2P=-sTP/2$，协变导数交换项与 $B\nabla B$ 按磁方程抵消。若按 (Y2) 加入实标量乘子，则散度只多出 $\sum_l\lambda_l\psi_l\nabla |P|^2$，支集在核盘。自对偶场在 $s=1$ 时 $S=0$ 逐点成立。

在参考点的 Voronoi 分区上记两胞共边为 $\Gamma_{ij}$，从 $i$ 指向 $j$ 的单位法向为 $e$，间距 $l=|p_j-p_i|$。只有正长度共边需要计入。对 $l\le1.02d$，令
$$
   c_{ij}=c_{B_i}(e,s)c_{B_j}(-e,s),\qquad
   D_\epsilon(l)=\frac{e^{-l}}{\sqrt l}(1-e^{-(m-1)l}).
$$
我们证明
$$
 \int_{\Gamma_{ij}}S(U_s^a)e\,d\ell
       =2\pi\sqrt{\pi/2}\, c_{ij}\,D_\epsilon(l)
                               \left(e+O(l^{-1/2})\right)
                +O(\epsilon e^{-(1+c)d}).                               \tag{Y5}
$$
对 $l>1.02d$ 只有末项。此处 $c>0$ 可取很小。各估计在 $s\downarrow1$ 后除以 $\epsilon$ 仍有效，首项按其连续极限理解。

**把误差限于远场。** 每条共边上任一点到所有中心的距离至少 $l/2$。各单簇尾及其 $s$ 导数在共边的平方可积范数至多 $C e^{-.995 l/2}$。这是用 $e^{-.998 r_i}$ 留出小指数沿直线积分。对于合簇校正，用 (Y3) 及沿直线的迹估计，场差和一阶协变导数差及其参数微分的迹二范数为 $O(e^{-.95 d})$。在真空附近 $S$ 至少二次，故修正场与乘积场的通量差及其 $s$ 导数均为 $O(e^{-1.4d})$。两场在 $s=1$ 的应力差未必为零，下文总是把比较式在 $s=1$ 的值减掉，利用精确场此时 $S=0$。

若 $l>1.02d$，单簇尾的乘积给所需严格指数余量。否则平分线过中点、长 $0.2d$ 的中心段都在共边内。确其他中心到中点的距离至少为 $\sqrt{d^2-l^2/4}$，到该段至少 $0.75d$。段外共边到各中心的距离至少 $\sqrt{(d/2)^2+(.1d)^2}$，平方尾乘 $.995$ 速率仍有严格指数余量。因此只需在中心段保留两簇应力的二次交叉项，所有三次项、含第三簇的交叉项及其参数导数有严格指数余量。两簇自项分别按完整单簇应力处理。沿整条平分线，每个单簇的通量为零，因为背向该簇的半平面无乘子源，其余无穷远边界通量由指数衰减消失。故中心段上单簇自项也只有严格指数余量。这些估计都对一次参数微分成立。

**交叉项的符号。** 取法切坐标 $1,2$，记切向坐标为 $y$，$r=(l^2/4+y^2)^{1/2}$。在真空标架 $v=-\nabla^\perp B/F$，$\nabla|P|=-\nabla T/(2\sqrt F)$。两簇乘积的 $B,v$ 相加，$T$ 为相加减乘积。故法向交叉应力的二次部分为
$$
 B_iB_j+\partial_2B_i\partial_2B_j-\partial_1B_i\partial_1B_j
       +\tfrac14(\partial_1T_i\partial_1T_j
                         -\partial_2T_i\partial_2T_j-sT_iT_j).
$$
切向通量为
$$
 -\partial_1B_i\partial_2B_j-\partial_2B_i\partial_1B_j
       +\tfrac14(\partial_1T_i\partial_2T_j+\partial_2T_i\partial_1T_j).
$$
在 $s=1$ 两式均逐点为零。

由 (Y4) 把这两项组成的向量写为
$K_0(r)^2 M_s(y)-K_0(mr)^2 N_s(y)$。$M_1=N_1$ 恰好成立，两个系数的一阶 $s$ 导数一致有界，且
$$
           M_s(y)=2c_{ij}e+O((1+|y|)/l)
$$
因两方向分别偏离 $e,-e$ 至多 $C|y|/l$。将向量换为 $(K_0(r)^2-K_0(mr)^2)M_s(y)$ 的误差为 $O(\epsilon)K_0(mr)^2$。沿中心段积分，因 $2r-l\ge cy^2/l$，积分误差相对于 $D_\epsilon(l)$ 至多 $C\epsilon/(e^{(m-1)l}-1)\le C/l$。这里保留了实际 $s$ 的磁系数。

由 $K_0'=-K_1$，
$$
 K_0(r)^2-K_0(mr)^2
 =\int_1^m 2rK_0(a r)K_1(a r)\,da
 =\frac{\pi e^{-2r}}{2r}(1-e^{-2(m-1)r})(1+O(1/r)).
$$
末步用指数权下 $a-1$ 的加权平均为 $O(1/r)$。令 $y=\sqrt l\,v$，则 $2r-l=2v^2+O(v^4/l)$ 且中心段内 $2r-l\ge c v^2$。
$(1-e^{-2(m-1)r})/(1-e^{-(m-1)l})$ 夹在一与 $2r/l$ 之间。故高斯积分给出 (Y5)，方向和系数误差在积分后相对为 $O(l^{-1/2})$。在 $s=1$ 减值的一切严格指数余量由微分界乘 $\epsilon$。

##### 四　排除分裂

在每个 Voronoi 胞上积分散度。若胞无界，可在趋于无穷的圆上截断，有限能量给一列圆上边界通量趋零，面上积分已绝对收敛。得
$$
     \sum_j\int_{\Gamma_{ij}} S(U_s^a)e_{ij}\,d\ell
                 =\sum_{l\ {\rm 属于}\ i}
                    \lambda_{s,l}\int\psi_l\nabla |P_{U_s^a}|^2 .       \tag{Y6}
$$
$e_{ij}$ 从 $i$ 指向 $j$，所有固定矩支集最终都在各自胞内。第二种序列右边在 $s_j$ 为零。第一种序列看 $s\downarrow1$ 的导数。沿矩右端 $c$ 微分合簇能量得 $\partial_c E_s(U_s^a)=-\lambda_s$，因为约束微分为恒等矩阵。于 $s=1$ 先作 $s$ 微分，得 $\mathcal H(q(c))$，场微分项因自对偶驻性为零。故在临界点 $\partial_s\lambda_s|_1=0$。又 $\lambda_1=0$，第一种序列 (Y6) 左边除以 $\epsilon$ 的极限也必须为零。

用 (F1) 的两坐标截距构造作用于参考点 $p_i$ 的向量 $v_i$，则 $\max |v_i|$ 仅依赖簇数，且 $(v_j-v_i)\cdot e_{ij}\ge1/2$。将 (Y6) 与 $-v_i$ 内积求和，内部共边一对合并。近边由 (Y5) 各贡献至少 $cD_\epsilon(l)$，另加 $O(\epsilon e^{-(1+c')d})$。最短对必为近边，且 $D_\epsilon(d)\ge c\epsilon e^{-d}/\sqrt d$。因而总和严格正，除以 $\epsilon$ 后在每个充分大但固定的分离组上，临界端的极限亦严格正。两种序列都矛盾。

临界集闭，故模平移紧。由 (B11) 或 (JM2) 的严格性，临界集上 $\mathcal H-n c_*$ 有正下界。对原场只余一簇，在紧参数图内仍按 (Y2) 取矩坐标。$E_s(U_s^a)=\pi n+\epsilon\mathcal H(q(c))+O(\epsilon^2)$ 在该图上连同两阶坐标导数一致，故真实驻点极限满足所称临界性，给 (Y1)。二阶稳定时此限制函数在所取参数处 Hessian 半正定，取极限给最后一句。这里的变分在统一无穷远标架下属一阶空间，可由紧支变分逼近。

#### 无需势函数的多簇远距运动

在多个簇同时分离、各簇内部仍在运动时，簇间排斥系数随时间变化。对常系数相互作用能量求导的方法不再可用。下面的定理只需一对点受到的主力大小相同方向相反，允许不同对的系数按任意可测规律变化。

##### 一　陈述

点数 $k\ge2$ 固定，质量 $m_i>0$ 固定。以 $M=\mathrm{diag}(m_i I_2)$ 及 $|x|_M^2=x^T M x$ 记质量内积。设 $x(t)$ 在充分大 $t$ 上局部绝对连续，距离 $r_e=|x_i-x_j|$，$N_e=\nabla_x r_e$，$d=\min r_e\to\infty$。给定实数 $b$，令 $\phi(r)=r^b e^{-r}$。假设几乎处处
$$
 M\dot x=\sum_e c_e(t)\phi(r_e)N_e(x)+R(t),\qquad
    0< c_0\le c_e(t)\le C_0,\qquad |R(t)|\le C\phi(d)d^{-\alpha}         \tag{U1}
$$
其中 $\alpha>0$。结论为
$$
 \begin{split}
 d(t)&=\log t+b\log\log t+O(1),\\
 x(t)/\log t &\longrightarrow Y,\quad
 \min |Y_i-Y_j|=1,\quad
 MY=\sum_e\lambda_e N_e(Y),\\
 \lambda_e&\ge0,\qquad \lambda_e=0\quad(|Y_i-Y_j|>1).
 \end{split}                                                          \tag{U2}
$$
$Y$ 是全轨道唯一极限，无须挑子列，重心按质量计为零。允许系数跳跃或剧烈振荡，不假设速度的逐点极限。第一行只要求 $R=o(\phi(d))$。

##### 二　最短距在重新计时后的增长

置 $ds/dt=\phi(d)$。则 $dx/ds$ 有界，且 $s\to\infty$，否则全部距离有界。证明存在固定 $T>0,c>0$ 及起始时刻，使得此后的每个长度 $T$ 的区间，
$$
                       d(s+T)-d(s)\ge cT .                            \tag{U3}
$$
反设对下文要给出的固定 $c$ 没有这样的 $T$。取 $T_j=j$，则可取 $s_j\to\infty$ 使上式反向且 $d_j=d(s_j)\ge j^2$。将
$$
                \xi_j(u)=\frac{x(s_j+j u)-x(s_j)}j,\quad 0\le u\le1
$$
取一致收敛子列，极限 $\xi$ 为 Lipschitz。各边初始单位方向列趋于 $N_e^0$，因 $d_j/j\to\infty$，在整个区间列向量也一致趋于这些常列。过子列令 $(r_e(s_j)-d_j)/j\to h_e\in[0,\infty]$。于是
$$
  (d(s_j+ju)-d_j)/j\longrightarrow
            D(u)=\min_{e:h_e<\infty}(h_e+N_e^0\cdot\xi(u))
$$
一致成立。

各有界非负权重 $c_e\phi(r_e)/\phi(d)$ 取弱星极限 $\omega_e$，则 $\sum\omega_e\ge c_0$，$M\xi'=\sum\omega_e N_e^0$。若某边在一个时刻没有达到上式的最小值，在其充分小邻域内该权重一致指数趋零；无穷初值边同理。因此极限权重仅支在取最小的边上。极限速度仍一致远离零。确对每组初始点按 (F1) 取有界截距速度 $v_j$，取极限 $v$，使 $N_e^0\cdot v\ge1/2$ 对所有边同时成立，故
$$
                     |\xi'|_M |v|_M\ge\tfrac12\sum_e\omega_e .
$$
在全部函数可微处，达到最小的每个仿射复合函数的导数等于 $D'$。于是
$$
             D'\sum\omega_e=|\xi'|_M^2,\qquad
             D'\ge\frac{c_0}{4\sup_j|v_j|_M^2}.
$$
截距速度的上界只用点数及质量，取该正下界的一半为 $c$，得到矛盾。这证明 (U3)。

将任一较长区间分成长度 $T$ 的整段和余段，利用 $d$ 对 $s$ 的 Lipschitz 性，
$$
 c(s-s')-C\le d(s)-d(s')\le C(s-s') \quad (s\ge s'\gg1).
$$
由于 $-(\log\phi)'$ 最终在 $1/2$ 与二之间，积分 $dt/ds=1/\phi(d)$ 时，从末端回溯单位长度给下界，较早部分用上式给指数可和上界。于是 $t\asymp1/\phi(d)$，即 (U2) 第一行。还得到 $|x(t)|=O(\log t)$。

##### 三　单位接触约束的比较流

记 $\mathcal C=\{y:\rho_e(y)=|y_i-y_j|\ge1\}$，$f(y)=|y|_M^2/2$。先从任意有界可行点构造一条长度为一的时间路径 $p$，使
$$
  Mp'=-Mp+\sum_e b_eN_e(p),\qquad
           b_e\ge0,\quad b_e(\rho_e(p)-1)=0 .                          \tag{U4}
$$
路径可行，速度和系数有共同上界，且 $f(p)'=-|p'|_M^2$。

确取步长 $h=1/N$，从 $p_0$ 依次在 $\mathcal C$ 上极小化
$f(p)+|p-p_j|_M^2/(2h)$。由与原点位比较，$f$ 不增，在相应有界球上 $f$ 为 Lipschitz，故步长距离至多 $C h$。极小点 $p_{j+1}$ 上目标梯度为其全部接触法向 $N_e$ 的非负组合。若不然，用有限生成闭锥分离得下降向量在各接触方向内积非负，加小倍 $p_{j+1}$ 使严格正，因 $N_e\cdot p_{j+1}=1$，矛盾。与 $p_{j+1}$ 内积还表明系数和有界。分段线性插值取一致极限，逐步终点与插值差 $O(h)$，系数弱星取极限，得 (U4) 及互补性。因为在约束取等处 $\rho_e(p)'=0$ 几乎处处，方程乘 $p'$ 得耗散恒等式。

若 $a,b$ 为两组位置，距下界均至少 $1/2$，则
$$
       N_e(a)\cdot(a-b)\le \rho_e(a)-\rho_e(b)+C|a-b|^2 .
$$
这是展开距离平方即可得到的单侧不等式。因而 (U4) 对两条可行解作差，标量乘其位置差时，各法向只贡献至多 $C|a-b|^2$。故同一起点解唯一。

令 $z=\log t+b\log\log t$，$u=\log z$，$y=x/z$。由第二节，$\rho_e(y)\ge1-C/z$，$y$ 有界，且
$$
 My'=-My+\sum_e a_e N_e(y)+r,\quad
 0\le a_e\le C,\quad \sum a_e|\rho_e(y)-1|\le C/z,\quad |r|\le Cz^{-\alpha},
$$
其中撇表示 $d/du$。确 $a_e=c_e\phi(z\rho_e)dt/dz$，有界是因 $\phi(d)t\asymp1$，对 $\rho_e>1$ 还有 $C e^{-z(\rho_e-1)/2}$ 的界。

取足够大的整数 $j$，把 $y(j)$ 乘 $\max(1,1/\min\rho_e(y(j)))$ 作 (U4) 的初值，在 $[j,j+1]$ 得路径 $p_j$。以上述单侧不等式比较 $y,p_j$，两组法向项各自至多贡献 $C|y-p_j|^2+Ce^{-j}$，因为一条满足精确互补，另一条满足近似互补及近似可行性。故
$$
                 \sup_{[j,j+1]}|p_j-y|\le Ce^{-\sigma j},\qquad
                  \sigma=\min(1/2,\alpha)>0 .                         \tag{U5}
$$
这里使用初始差 $O(e^{-j})$ 和 Gronwall 不等式。比较并不对原权重求导。

##### 四　可和的逐窗位移

令 $D_j=\int_j^{j+1}|p_j'|_M^2$，取 $A>0$ 充分大，则
$$
 L_j=f(y(j))+Ae^{-\sigma j},\qquad
           L_j-L_{j+1}\ge D_j+e^{-\sigma j},\qquad L_j\to\ell .
$$
由 (U4)，$\ell$ 是多项式
$Q_M=f(p)-\tfrac12\sum l_e^2(\rho_e(p)^2-1)$ 的临界值，取 $l_e=\sqrt{b_e}$ 即可。确在每个区间取一个方程成立且速度不超过 $\sqrt{2D_j}$ 的点，令 $j$ 趋于无穷取聚点。由于互补性，在整条比较路径上几乎处处 $Q_M=f(p_j)$，$\nabla_l Q_M=0$，$\nabla_p Q_M=-Mp_j'$。

在上述速度小的点，$|L_j-f(p_j)|\le D_j+Ce^{-\sigma j}$。对包含所有比较位置和乘子的固定盒用 (S6)，最终有某 $1/2\le\theta<1$ 使
$$
  (L_j-\ell)^\theta\le C(\sqrt{D_j}+e^{-\sigma j/2}).
$$
由幂函数凹性，
$$
 (L_j-\ell)^{1-\theta}-(L_{j+1}-\ell)^{1-\theta}
              \ge c(\sqrt{D_j}+e^{-\sigma j/2}) .
$$
故 $\sum\sqrt{D_j}<\infty$。由 (U5) 每个区间上 $y$ 的振幅至多 $C(\sqrt{D_j}+e^{-\sigma j})$，所以有唯一极限。由 $d/z\to1$ 和上述小速度点的 (U4) 取极限，得到 (U2)。这里可和的是逐窗振幅；原系数快速振荡时无需假定原曲线可求有限总长度。

#### 临界慢流的长期分簇和唯一极限形状

考虑任意固定度数的方程 (A1')，以 $\tau$ 为时间。这里不要求临界势能接近最低值。将根按重数计，簇中心定义为簇内根的算术平均。该坐标在根相遇时仍光滑。

**定理。** 每条轨道最终有固定的分簇。簇内直径有界，各簇扣除自身重心后的形状到相应度数的临界集的距离趋零。若只有一个簇，则轨道有界。否则各簇相互分离，中心 $x_i$、度数 $m_i$ 满足
$$
 \begin{split}
 d&=\min_{i\ne j}|x_i-x_j|
          =\log\tau+\tfrac12\log\log\tau+O(1),\\
 x_i/\log\tau&\longrightarrow Y_i,\qquad
 \min_{i\ne j}|Y_i-Y_j|=1,\qquad
 m_i Y_i=\sum_{j:|Y_i-Y_j|=1}\lambda_{ij}(Y_i-Y_j),
 \end{split}                                                         \tag{V1'}
$$
其中 $\lambda_{ij}=\lambda_{ji}\ge0$。不假设簇内形状及远场的方向系数各自收敛。若
$\mathcal H(q(0))< n c_*+\min_{2\le j\le n}b_j$
且 $n\ge2$，则各簇全为单点，且
$$
 \tau(\mathcal H(q(\tau))-n c_*)\to\pi\sum_i|Y_i|^2,\qquad
                         \tau\, dx_i/d\tau\to Y_i.                     \tag{V2'}
$$
$b_j$ 取簇间应力定理的正差距。各簇均为单点时，取 $\tau=\epsilon t$，径向比较解 $z$ 的常数项与 (LS11) 一致。实际最短距还有形状修正。例如两单核的间距速度由 (V4′) 的两个端点贡献，渐近为 $-2W_c^{\prime}(d)/\pi$，积分得 $d-z\to\log 2$。

##### 一　最终分簇

由能量下降 $\int_0^\infty |\dot q|_g^2<\infty$，且梯度和协变二阶导数统一有界，故 $|\dot q|_g\to0$。沿任一时刻列 $\tau_j\to\infty$ 作临界慢流第二节的分组，度量和势的微分各自趋于各组直和，所以每个有界组的极限必为对应度数的临界点。由簇间应力定理，度数不超过 $n$ 的所有临界点直径有同一个有限上界 $D$。任意固定的 $R>D+1$，所有根间距离最终避开 $[D+1,R]$，否则沿违反序列分组给出矛盾。取 $R>2(D+1)$，距离小于 $D+1$ 就给出等价关系。连续变化的根多重集不能越过禁区，故从某时刻起可沿时间跟踪这些簇，且簇间距趋于无穷。再用同一子列论证得簇内形状趋近临界集。

##### 二　平移度量的精确公式

在一个重数总和为 $m$ 的有限自对偶场上，以 $Z_l=(-D_lP,-\iota_l dA)$ 表示沿第 $l$ 坐标同时移根的正向水平导数。对任意模切向量 $T=(\xi,a)$，
$$
                \langle Z_l,T\rangle=\pi m\,\partial_T x_l,           \tag{V3'}
$$
$x$ 为全部根的重心。确自对偶方程 $D_2P=iD_1P$、$2B=1-F$ 给
$$
 \delta_T(A+j)=2B a+2\Im(\bar\xi D_AP)+d\Im(\bar P\xi).
$$
故 $2\langle Z_1,T\rangle=-\int\delta_T(A_2+j_2)$，
$2\langle Z_2,T\rangle=\int\delta_T(A_1+j_1)$。可取外部相位固定的代表，水平校正也指数衰减。两式即 $\partial_T\int x_l^{\rm sp}(B+\operatorname{curl}j)$，$x^{\rm sp}$ 指空间变量。自对偶时 $j=\nabla^\perp F/2$，故
$$
 B+\operatorname{curl}j=2\pi\sum_a\delta_{p_a}+
                                \Delta(h+F-1)/2,\qquad h=-\log F.
$$
最后一项对线性函数积分为零，由指数尾及分布分部积分即可。先用此恒等式计算一阶矩再微分，重合根处也合法。这证明 (V3')。总重心因势的平移不变性保持不变，特别只有一簇时位置有界。单簇内以重心和中心化多项式参数为坐标，单簇度量的平移块为 $\pi m I$，与形状块正交。

##### 三　簇组的度量和势的精确误差

将各已分离簇记为 $i$，归一至重心零的系数在固定紧集。写 $F_i=|P_i|^2$，$b_i=1-F_i$，
$u_i(x)=e^{-|x-x_i|}/\sqrt{1+|x-x_i|}$。
各单簇外部为固定真空标架。$b_i$ 及其所需的空间、参数导数均为 $O(u_i)$，由 (Y4) 和相同的源项卷积论证，形状微分可先用临界慢流第二节的带小指数界，再在源项乘积中用较快尾。原点附近套用固定紧集界。水平切向量也有这一精度的尾。为说明后一句，在外部写成模及相位速度，未作水平校正的参数导数由 $F_i$ 和 $\nabla h_i$ 给出，标量为实径向于复数纤维，联络为余梯度，故规范散度为零。水平校正满足带势 $F_i$ 且外部源为零的标量方程，移到 $-\Delta+1$ 后的源含 $b_i$ 和已有指数尾。由 (Y4) 同型卷积即可。

令 $\phi(l)=\sqrt l\,e^{-l}$，$\rho(l)=e^{-l}/\sqrt l$，以下大距离误差均按最短簇距 $d$。有
$$
 \|u_i u_j\|_\infty\le C\rho(d),\qquad \int u_i u_j\le C\phi(d).
$$
第一式用距离三角不等式，第二式因 $u_i\le C K_0(|x-x_i|)$ 和
$$
 \left(\frac{K_0}{2\pi}*\frac{K_0}{2\pi}\right)(x)
                         =\frac{|x|K_1(|x|)}{4\pi}.
$$
此处等式由对 $(-\Delta+\lambda)^{-1}$ 在 $\lambda=1$ 微分取负得到。

记 $F^b=\prod F_i$，合簇的 $F=F^b e^a$，则
$$
       -\Delta a+F^b(e^a-1)=1-F^b-\sum b_i .
$$
右端及各坐标一阶导数是 $O(\sum_{i< j}u_i u_j)$。因此解与一阶坐标导数有全局 $H^2$ 界 $O(\sqrt{\rho(d)\phi(d)})$，及 $L^\infty$ 界 $O(\rho(d))$。前者按临界慢流的统一逆，微分时把系数导数乘 $O(a)$ 吸收进已有量级。后者用以任一点为心的衰减小指数权，从加权 $L^2$ 到局部二阶的逆一致有界，且 $a$ 已知一致小。对空间导数可同样升阶。

用这些界，在重心及中心化系数坐标中有
$$
             g=\bigoplus_i g_i+O(\phi(d)).                              \tag{V4'}
$$
具体地，对来自某一簇的水平导数，先构造其在乘积中的导数，标量分量乘上其他各簇标量，联络分量保持原样。该导数的规范散度只多出含其他簇模亏的乘积，二范数至多 $C\sqrt{\rho(d)\phi(d)}$。合簇校正和其导数改变场及切向量的相应一阶范数也至多该量级。故再用标量逆作水平校正，改变至多同阶。不同簇的乘积导数之间的内积由 $\int u_i u_j$ 控制，同簇块因多出的其他簇模亏也由同一量控制。得 (V4')。所有测试均可先在当前参数取瞬时水平代表，故不要求沿整个参数图选取平坦连接。

势能满足带一阶坐标导数的估计
$$
        \mathcal H=\sum_i\mathcal H_i+\tfrac14\sum_{i< j}\int b_i b_j
                                        +O(\rho(d)).                   \tag{V5'}
$$
事实上 $1-F=\sum b_i+v$，$v$ 及导数在无穷范数为 $O(\rho(d))$，二范数为 $O(\sqrt{\rho(d)\phi(d)})$。乘 $\sum b_i$ 或其导数时用一致的一范数界，得 (V5')。

令 $S_i=(-\Delta+1)b_i$ 用簇自身的重心坐标，$c_i(e)=\int e^{e\cdot x}S_i(x)\,dx/(2\pi)$。由 (Y4) 在各方向一致上下正界，$S_i$ 及其形状导数有更快指数衰减。记 $r=|x_i-x_j|,\ e=(x_i-x_j)/r$。由上述卷积恒等式，
$$
 \int b_i b_j=\pi c_i(-e)c_j(e)\,rK_1(r)+O(\rho(r)).                     \tag{V6'}
$$
同样对一阶导数成立。确置 $\check S_i(y)=S_i(-y)$，$L(x)=|x|K_1(|x|)/(4\pi)$。取 $X=x_i-x_j$，有 $\int b_i b_j=\iint S_i(y)S_j(w)L(X+y-w)\,dy\,dw=(L*\check S_i*S_j)(X)$。这一步保留了非径向源的反射，固定 $|y|\le r/2$ 时以
$|r e-y|=r-e\cdot y+O(|y|^2/r)$ 及 $(rK_1)'=-rK_0$ 估计，主项相对的余核界为 $C(1+|y|)^3 e^{|y|}/r$，外域用源的快速衰减。对形状只需微分源，方向微分在平移力中自带 $1/r$。

##### 四　从变化系数力到固定形状

取 (A1') 的平移各行，代入 (V3')–(V6')。设 $r_{ij}=|x_i-x_j|$，则
$$
 m_i\frac{dx_i}{d\tau}
   =\sum_{j\ne i}\frac{\sqrt{\pi/2}}4 c_i(-e_{ij})c_j(e_{ij})
               \phi(r_{ij}) e_{ij}
       +O(\rho(d)+\phi(d)|\dot q|_g),\qquad
                     e_{ij}=(x_i-x_j)/r_{ij}.                         \tag{V7'}
$$
系数对无序点对相同，有一致正上下界。最后一项为 $o(\phi(d))$，故 (U1)–(U3) 的第一部分给 (V1') 首行。为推形状极限还须处理 $|\dot q|_g$ 可能没有点态幂次速度的问题。

按 (U5) 的证明以 $z=\log\tau+\tfrac12\log\log\tau,\ u=\log z$ 换时。额外的归一化误差至多为 $C|\dot q|_g$，这里上点仍指原时间 $\tau$ 的速度。因 $du/d\tau\le C/(\tau\log\tau)$ 且原速度平方在原时间可积，在各 $[j,j+1]$ 上
$$
 \int_j^{j+1}|\dot q|_g^2\,du\le C e^{-j}\int_0^\infty|\dot q|_g^2\,d\tau .
$$
故 (U5) 的距离平方微分不等式中用 Young 不等式产生的额外误差，在单位时间窗的积分仍至多为 $Ce^{-j}$。比较流和可和的振幅论证完全保留，得 (V1')。

由势的分组直和及临界集间隙，定理中的严格低势条件使所有最终簇度为一。此时用 (J29) 的真实零点版本提高 (V7') 的误差精度。两体势为
$$
        W_c(r)=(A'_1-D'_1)K_0(r)+(A_1/2)r K_1(r)
$$
且一阶位置导数的总余项为 $O(e^{-(1+c)d})$，因点数固定。平移度量的误差 $O(\phi(d))$ 乘速度 $O(\phi(d))$ 也可并入此界。令 $z$ 从足够大值起解 $dz/d\tau=-W_c'(z)/\pi$。如 (LS7)–(LS9)，
$$
 z=\log\tau+\tfrac12\log\log\tau+
       \log\!\left(\frac{A_1}{2\pi}\sqrt{\pi/2}\right)+o(1),\qquad
              \tau z'\to1,\quad d=z+O(1).
$$
以 $u=\log z$，使用 (S1) 中的势，径向项换成 $W_c(z\rho)/(z(-W_c'(z)))$。因 $W_c,-W_c',W_c''$ 均为同一正常数乘 $\phi$ 再乘 $1+O(1/r)$，偏导和 Hessian 界不变，归一化误差是 $O(e^{-cz})$。故归一化速度 $d(x/z)/du\to0$，权重和趋于 $\sum|Y_i|^2$。这给 (V2')，并解释 (LS11) 中同一常数的来由。

#### 有界能量驻点的量子化、分簇与异号不稳定性

不再要求驻点接近其度数的最低能量。记 $s=1+\epsilon$，$\epsilon>0$。考虑全平面临界点对所有紧支一阶变分均驻定的通常意义，二阶稳定指 Hessian 在所有紧支光滑变分上非负。这里能量上限固定，可以覆盖任意多给定的激发层。

**定理。** 给定 $E_*<\infty$。对 $\epsilon_j\downarrow0$ 的任意有限能驻点列 $V_j$，设 $E_{s_j}(V_j)\le E_*$。取子列后，存在有限个相互远离的非真空簇，度数为 $\sigma_i m_i$，$\sigma_i=\pm1$，$m_i$ 为正整数。各簇的极限是相应自对偶场或其共轭，参数 $q_i$ 是 $\mathcal H$ 在 $\mathcal M_{m_i}$ 上的临界点。设 $N=\sum_i m_i$，$n=\deg V_j$。则
$$
 \begin{gathered}
 n=\sum_i\sigma_i m_i,\quad N\ge |n|,\quad N-|n|\in2\mathbb Z,\quad
                            \pi N\le E_*,\\
       E_{s_j}(V_j)=\pi N+\epsilon_j\sum_i\mathcal H(q_i)
                                     +o(\epsilon_j).                    \tag{I1'}
 \end{gathered}
$$
若簇全同号，则至多有一个簇。若两号共存，令 $D$ 为异号簇中心的最短距，$d$ 为全部簇中心的最短距。则
$$
       K_0(D)\le C\epsilon_j e^{-c d}.
                                                                         \tag{I2'}
$$
更重要的是，每个充分靠后的这类驻点有严格负二阶方向，可使其 $L^2$ Rayleigh 商不超过 $-c K_0(D)$。这里常数可依赖所取分簇极限。

从而对每个固定 $E_*$，在充分小的临界右邻域，二阶稳定驻点必为真空或属于同号的紧簇。后一情形的临界模极限有半正定的势 Hessian。特别，预给 $E_*,\eta>0$，在依赖于二者的充分小右邻域，任何满足能量上限、落在激发层 $E_s\ge\pi|n|+\eta$ 的驻点，在此参数范围必不稳定。不把这一判定延伸为每个有界同号紧簇都不稳定。

##### 一　无损的簇极限

在盘上按 JT4 用 $B$ 的零边值位势取 Coulomb 联络 $A^c$。由能量控制和 $P\in L^4_{\rm loc}$，变换后的标量也属 $H^1_{\rm loc}$，因为 $A^cP\in L^2_{\rm loc}$。新规范的光滑紧支测试拉回后，标量分量是有界紧支 $H^1$ 函数。以一致有界的光滑卷积在 $H^1$ 及几乎处处逼近，乘原 $A\in L^2_{\rm loc}$ 的项由支配收敛处理。故驻性和二阶型符号均能传递，反向转回紧支负方向也一样。先用 $j\in L^{4/3}_{\rm loc}$ 和标量方程的 $L^{4/3}_{\rm loc}$ 右端作椭圆内估计，继之自举。此处只用固定盘总能量界，毋须极小性。由 $\Delta F=2|DP|^2+s(F-1)F$，$(F-1)_+$ 为 $L^2$ 次调和函数，均值不等式给零。由此取得与所选平移无关的内界。

由有限能量、一致的能量上界、$|P|\le1$ 及驻点方程，在固定盘内有统一的局部规范及各阶内估计。任意平移极限是有限能量 $s=1$ 驻点。解释其自对偶性。两种符号的有界次调和正部给 $|B|\le(1-F)/2$，如 (B2) 后的论证。全平面应力守恒，用 $x$ 乘大圆截断测试，环带误差被能量尾控制，故
$\int(B^2-(1-F)^2/4)=0$。
于是逐点等号成立。非真空时 $1-F>0$，由 $(-\Delta+1)(1-F)=(1-F)^2+2|DP|^2$ 和强最大值原理可见。因此 $B$ 符号固定，$\Delta Q=F Q+|\chi|^2$ 或其共轭给出自对偶方程。特别任何非真空极限至少消耗 $\pi$ 的能量并含零点。

依次以 $|P|\le1/2$ 的点为中心抽取互距发散的子序列观察窗，取至不能继续，至多 $\lfloor E_*/\pi\rfloor$ 个。所得参考点记为 $p_i$。充分大固定半径盘的并以外最终 $|P|>1/2$，且在距全部中心趋于无穷时场模规范趋于真空，否则在额外的平移极限中有非平凡场并可增补一个点。无中心时全平面 $|P|\ge1/2$，真空结论也由下面的外部方程直接给出。

为核对无能量遗失，在外部写 $v=d\arg P-A$，$f=|P|$。有
$$
  -\operatorname{div}(F^{-1}\nabla B)+B=0,\quad
  v=-\nabla^\perp B/F,\qquad
  \big(-\Delta+sf(1+f)/2\big)(1-f)=fv^2 .
$$
以各簇为心的 $C\sum_i e^{-\alpha|x-p_i|}$ 对第一式为正上屏障，取 $\alpha$ 足够小，因 $F^{-1},\nabla F$ 有界；在固定边界取 $C$ 足够大。每个固定场在无穷远趋于真空，由有限能和内估计得到。故比较原理控制 $|B|$，内估计给导数及 $v$ 同界，再以稍小指数控制 $1-f$ 及其导数。无中心时用外部方程在全平面和无穷远零边界即可。故全部能量集中在所列簇，度数由各圈迹相加，有 (I1') 第一行和 $E_s\to\pi N$。

若只有一号，当 $N\ge2$ 时簇间应力定理经共轭直接适用。当 $N=1$ 时只有一簇，临界势恒定，在下段同样的全局规范接近下由单簇 (Y2) 的局部唯一性和能量展开得结论。以下假定有两号。原场与各极限簇乘积在适当规范下全局一阶接近。在各中心盘先去掉其他簇的外部相位，按局部收敛选代表。外部标量不消失，可把它的相位取到乘积相位，因为其比在各内圈上度零。重叠环上以局部收敛取小提升将两种表示接合。外部协变误差由刚证指数尾控制。先增大盘半径使尾小，再沿对角列取局部收敛，得所需接近。内部相位及环上过渡均为实提升，故是合法全局规范。

##### 二　把两个符号分别视为一个整体

用簇间应力第一节的紧支矩，负簇用共轭后的相同测试。以 $p=(p_i)$ 表示测试支集随之平移的参考点，$c$ 为固定的矩值，$F_s(p,c)$ 记合簇 (Y2) 的能量。此节的 $F_s$ 是实函数，模平方仍写 $F$。令 $F_s^\pm$ 为相同构造限制在各自符号的所有簇所得能量。无论两号的最短距离 $D$ 比 $d$ 大多少，这些分支均在固定半径参数邻域内存在。理由是 (A4') 的模规范强制性在负簇上只差共轭，各盘加矩后的型一致正，外域真空，故 (Y2) 的局部构造完全保留。在实际驻点处 $F_s$ 对 $(p,c)$ 的一阶导数在固定 $s=s_j$ 时为零，因为对应的乘子全为零。变动位置时始终保留同一总度，在无穷远扣除参数相关的度零相位后求导。

记 $F_{i,s}(c_i)$ 为各簇单独的能量。对 $D_{p,c}^{\,a}\partial_s^b$，$0\le a\le2,\ 0\le b\le1$，有
$$
             F_s(p,c)-\sum_i F_{i,s}(c_i)=O(e^{-c' d}).                \tag{I3'}
$$
这是 (Y3) 的直接能量版本。乘积与单簇之和相差不同簇尾的乘积，修正的全局一阶范数也指数小。位置和矩的微分可在各自核盘随动、盘外固定的坐标中作，局部算子及其有限阶导数一致有界，微分后残差仍至少含两个簇的尾，逆的导数由解方程逐阶获得。远处角相位和随动中心的处理同 (M6)。每簇个数固定，故这些界不含点组直径因子。

设两种符号单独求得的场为 $U_s^+,U_s^-$，乘积为 $U_s^b$，乘子列为 $\lambda^\pm$。以到相应符号中心集的距离为径向变量，两个场的真空偏差在固定核盘外均为 $O(e^{-.98r})$，连同所需空间及簇参数的一、二阶导数。详述一致性：在各自构造中，以
$$
            \rho(x)=\left(\sum_{i\ {\rm 同号}}e^{-.99\langle x-p_i\rangle}
                       \right)^{-1}
$$
为外部权，$\langle x\rangle=\sqrt{1+|x|^2}$。其对数斜率至多 $.99$，各固定阶对数导数有界。在各大核盘之外，真空标架下的带规范线性化是 $-\Delta+1$ 的小扰动，取盘半径大并缩小参数区间使实部的损失小于 $(1-.99^2)/2$。如 (Y3) 前的加权论证，截断权后，外部一阶型吸收，所有固定盘内的代价由无权估计控制。未修正场自身有 $.998$ 速率，残差在此权下也趋零：每项有两个不同簇尾，可用 $.99$ 抵消其中一个的部分指数，至少余 $.008$ 倍距离和。校正可在加权空间中同样收缩，微分后系数有界。此论证也控制 $s$ 导数。由于权与 $e^{.99 r}$ 等价且簇数固定，给出所称估计。标架的规范变化不影响以下物理量。

把 $U_s^b$ 及两列乘子代入合簇方程，相应残差、各矩误差及其至多二阶参数微分均为 $O(e^{-.92D})$，因为乘积只剩不同符号之间的尾，且乘子项的支集在固定盘内。这次使用的是 $D$。用同样的带矩逆及局部唯一性，合簇解 $U_s^a$ 与 $U_s^b$ 之差在全局一阶范数、合簇乘子与 $(\lambda^+,\lambda^-)$ 之差在欧氏范数均为 $O(e^{-.92D})$，含同样的导数。首先用以 $U_s^b$ 为背景的相对规范求解；与以各个簇乘积为背景的解通过小规范一致，因两背景在一阶范数下趋近，约束是规范不变的。

两个场有以下两种精度。

* 在 $s=1$，给定各自的矩右端，$U_1^\pm$ 分别为正、负自对偶场，$\lambda^\pm=0$ 恒成立。于是 $E_1'(U_1^b)=O(e^{-.92D})$，连同参数微分。能量 Taylor 公式给 $F_1-E_1(U_1^b)=O(e^{-1.84D})$，含对 $p,c$ 至多两阶微分。
* 在实际 $s=s_j$ 及实际矩值处，合簇乘子为零，故 $\lambda^\pm=O(e^{-.92D})$。只沿所有正簇共同平移 $a\in\mathbb R^2$、所有负簇不动的参数方向，这两列独立求出的乘子分别**恒定**，因为各自问题平移不变。于是 $F_s-E_s(U_s^b)=O(e^{-1.84D})$，含沿 $a$ 的一、二阶微分。此处不能在任意内部形变下直接断言该乘子的微分仍同样小。

##### 三　相反符号的首项不会相消

在这两种比较中令 $T_\pm=1-|P_\pm|^2$，$H_\pm=(-\Delta+s)T_\pm$，$M_\pm=(-\Delta+1)B_\pm$。乘子只出现在标量方程，因此 $j_\pm=-\nabla^\perp B_\pm$，$H_\pm=2|D P_\pm|^2+s T_\pm^2$ 加上由紧支乘子产生的项。该项在第一种比较中为零，第二种比较中为 $O(e^{-.92D})$，在与另一号的 $T$ 相乘时再获得 $.98$ 的距离指数。于是由 (J14) 的精确乘积计算，
$$
 F_s-F_s^+-F_s^-
       =\int M_+ B_- -\tfrac14\int H_+ T_- + O(e^{-1.7D}).              \tag{I4'}
$$
包括各自准许的导数。确多出的 $sT_+^2 T_-^2/8$ 可按两侧各 $.98$ 的双尾平方估计。

把同号各源平滑分配给自己的各个参考点。可用 $e^{-4\langle x-p_i\rangle}$ 除以同号权和。所得 $M_i,H_i$ 在各自中心坐标中受 $C e^{-1.8|x|}$ 控制，含所需导数。确离所有同号中心距离 $r$ 大时，源在真空区都至少二次小，故有 $Ce^{-1.96r}$，再乘分配权；在固定核盘内用有界性和分配权即可。若为第一种比较，保持每簇矩值不动而移动任一参考点，$M_i,H_i$ 在自身**随动坐标**中的偏导数在各固定盘趋于零，因 (I3') 的场构造及其导数在那里趋向独立单簇。对 $c$ 微分只需有界。若为第二种比较，沿共同平移在自身坐标中的导数恰为零。

对 $i$ 正、$j$ 负，令 $r=|p_i-p_j|$，$e=(p_j-p_i)/r$。令
$$
  \beta_i(e)=\tfrac1{2\pi}\int e^{e\cdot x}M_i(x)\,dx,\qquad
  \eta_i(e)=\tfrac1{2\pi}\int e^{\sqrt s\, e\cdot x} H_i(x)\,dx ,
$$
负簇同样定义。由局部光滑收敛、源的一致可积尾及临界端处 $T_i=2\sigma_i B_i$ 的单簇关系，$\sigma_i\beta_i,\eta_i$ 在两个比较中均一致有正下界。对 (I4') 的两项作 (Y4) 同样的源卷积，某一对的贡献为
$$
          -a_{ij} K_0(r)-b_{ij}K_0(\sqrt s\,r)
                +O(K_0(r)/r),                                         \tag{I5'}
$$
其中 $a_{ij}=-2\pi\beta_i(e)\beta_j(-e)>c$，$b_{ij}=(\pi/2)\eta_i(e)\eta_j(-e)>c$。系数有界，误差在相应导数下仍同阶。

对二阶平移微分，内区 $|y|< r/2$ 的核由 $K_0''=K_0+K_1/r$ 及方向导数给相同渐近，外区对含核奇点的部分用光滑截断将导数分部到卷积源上，源的空间导数仍有严格更快尾。第一种比较中，保持 $c$ 不动对 $p$ 微分系数为 $o(1)$，因为方向微分为 $O(1/r)$，自身坐标的源导数由支配收敛趋零。第二种比较中，按第二种方向的系数一、二阶微分均为 $O(1/r)$。

##### 四　激发层与负方向

先在 $s=1$ 选 (F1) 的截距向量同时移动各个簇参考点。每个异号距离的一阶导数至少为 $1/2$。因 $F_1^\pm$ 恒为相应度数绝对值乘 $\pi$，(I4')–(I5') 表明此方向
$$
                             D_p F_1[v]\ge c K_0(D).
$$
最短异号对给出下界，其余对的距离项同号，系数微分误差可吸收。由 (I3') 的混合参数导数界，
$|D_p F_s[v]-D_p F_1[v]|\le C\epsilon_j e^{-c'd}$。前者在实际驻点为零，故得 (I2')。

再用 $F_s$ 的矩导数为零。由 (I4')–(I5')，$\partial_c F_1=O(K_0(D))=o(\epsilon_j)$。由 (I3') 及每一簇的自对偶极限，$\partial_c(F_s-F_1)/\epsilon_j$ 趋于对应单簇临界势的微分，故各 $q_i$ 确为临界点。又 $F_1-\pi N=O(K_0(D))$，同样对 $s$ 积分即得 (I1') 的能量式。

最后在实际参数用第二种比较。两种单号能量对共同平移不变。对 $a$ 取二维 Laplace 算子，由 $\Delta K_0(mr)=m^2K_0(mr)$，得
$$
   \left.\Delta_a F_s\right|_0
      =-\sum_{i+,j-}\{a_{ij}K_0(r_{ij})+s b_{ij}K_0(\sqrt s\,r_{ij})\}
                      +O(K_0(D)/D)\le-c K_0(D).
$$
必有一个坐标方向的二阶导数至多为 $-cK_0(D)/2$。原场是驻点，故此二阶导数就是 Hessian 在相应场导数上的二次型值。该变分可在随动平行规范下取全局一阶范数一致有界的代表。具体将 $U_s^+$ 平移时，以平移路径上该场联络的线积分校正相位，使导数为 $(-D_l P_+,-\iota_l dA_+)$，乘另一簇后仍一阶范数有界。合簇校正按 (Y3) 的位置导数估计，在同一局部标架全局一阶有界；平移的相位导数与远域真空相位导数之差是指数尾，乘校正不引入远程项。因此可在每个固定场上以紧支变分逼近，保留例如一半负量和统一二范数上界。得到所称严格负方向。

以上均对任意违例列成立，故也给定理中的有界能量一致陈述。若 $N=|n|$ 不可能有异号；若 $N>|n|$，二者差至少二，且有异号。特别对任意 $0<\eta<\pi$ 和充分小 $\epsilon$，能量不超过 $E_*$ 的驻点在开区间
$(\pi|n|+\eta,\pi(|n|+2)-\eta)$ 内根本不存在。

#### 每个固定高绕数的非径向驻点及其精确 Morse 指数

异号簇不稳定这一结论并非空泛的分类条件。下面以固定个数的涡旋构造一整族解。仍用 $s=1+\epsilon$。

**定理。** 对每个固定整数 $k\ge7$，存在 $\epsilon_k>0$，使每个 $0<\epsilon<\epsilon_k$ 均有如下整平面光滑有限能量驻点。

* 度为 $k-1$。有一个负一度简单零点位于原点，另有 $k$ 个正一度简单零点位于同心正 $k$ 边形的顶点，此外无零点。解具有二面体对称，反射同时配合共轭和联络变号，均模规范理解。
* 令 $b=2\sin(\pi/k)<1$，$L=\log(1/\epsilon)$。外圈半径满足
$$
           R=\frac{L-\log L+\log(4(1-b)/b^{3/2})}{1-b}+o(1).          \tag{O1}
$$
正多边形矩平衡半径在 (O1) 的任一固定有界偏移窗内至多一个。固定参数后，所构造的驻点在一阶邻域内局部唯一，模平移、旋转和规范。能量为
$$
 E_s=(k+1)\gamma(s)+
          2k A_1(1/b-1)K_0(R)(1+o(1)).                               \tag{O2}
$$
* 模规范的 Morse 指数恰为 $k$，核仅为两平移和一转动。指数用全平面一阶变分中二阶型的最大负定子空间维数定义，等价地可用紧支光滑变分计算。因而每个 $n\ge6$ 都有一个度 $n$、指数 $n+1$ 的非径向分支，在 $\epsilon\downarrow0$ 时能量趋于 $\pi(n+2)$。负度由共轭得到。没有声称参数门槛独立于 $k$，也没有把局部唯一性扩大到同度所有驻点。

##### 一　一个保留临界抵消的有限维能量

先以矩中心为坐标。取 $p_0=0$，$p_j=R e_j$，其中 $e_j$ 的极角为 $2\pi j/k$，$1\le j\le k$。在所有这些点的固定小位置邻域内作带符号的 (Y2)，使用 (N2) 的局部矩，右端取零，中心 $p_0$ 用负单核。记所得场为 $U_s(p)$，能量为 $E(p)$。该场对同号标号置换、平面刚体运动及配以共轭的反射等变，来自矩、背景和局部唯一性。矩对场的两个坐标微分在各自平移方向可逆，矩对显式中心微分的矩阵也一致可逆。因此和 (F6) 相同，$E(p)$ 驻定当且仅当乘子全为零。

下文的展开在
$$
          R=\frac{L-\log L}{1-b}+O_k(1)                              \tag{O3}
$$
上成立，包括在所述处对全部点位分别作至多二阶导数。以 $r_{ij}=|p_i-p_j|$，写
$$
 E(p)=(k+1)\gamma(s)+\sum_{1\le i< j\le k} W_s(r_{ij})
                 -2 A_1\sum_{i=1}^k K_0(r_{i0})+o_{C^2}(K_0(R)).        \tag{O4}
$$
证明分三步。

**正环的自能。** 单独的正簇采用与 (J2) 相同的矩和亚稳邻域内唯一的约束解，单独的负簇恰为负单核。因此两组能量之和等于 (O4) 的前两项加 $O_k(\epsilon e^{-1.20 bR})$，包括点位导数。由 (O3)，
$$
              \epsilon R e^{(1-b)R}\asymp_k1,                         \tag{O5}
$$
故此误差为 $o(K_0(R))$。正簇的乘子及其位置导数到二阶至少有 $O_k(\epsilon)$ 界，由临界端乘子恒零以及统一位置和参数微分可得。这里及以下使用 (J3) 邻域的高一阶光滑性，亦可反复微分 (Y2) 的局部方程。

**两种符号合并。** (I4') 中的第二种比较原先只沿共同平移求导。这里直接按其证明保留正簇乘子项。任意点位导数至多二阶时，合簇校正及其导数仍为 $O_k(e^{-.92R})$，未修正乘积的能量梯度和这些导数为 $O_k(\epsilon+e^{-.92R})$。所以 Taylor 余项（含一次项）为
$$
              O_k(e^{-1.84R}+\epsilon e^{-.92R})=o(K_0(R)).
$$
确 $b\le2\sin(\pi/7)<.87$，故 $.92+1-b>1$。标量源中未消失的乘子乘另一号的模亏同样可忽略。这给出 (I4') 的积分表达式，误差是所需的 $o_{C^2}$。

**源的系数。** 沿 (O3) 各单盘趋于单核，按 (I5') 的分配，在各自随动坐标内源趋于临界单核源，对点位的前两阶导数趋零。确乘积背景的其他核项在固定盘内指数小，合簇的校正和导数同样小；整个源在各自坐标有一致 $Ce^{-1.8|x|}$ 上界，导数也有此界。故 (I5') 的两个正系数均趋于 $A_1$，点位微分均为 $o(1)$。又 $\epsilon R\to0$，两种质量的 $K_0$ 尾及其前两阶径向导数之比均趋一。因此 (O4) 成立。

##### 二　径向平衡与真实的零点

在正多边形上，由旋转及反射对称性，中心梯度必为零，环上各点梯度沿半径且标量相同，故只需使函数 $\mathcal E(R)=E(0,R e_1,\ldots,R e_k)$ 的导数为零。相邻边有 $k$ 条，长 $bR$。非相邻边长至少 $b'R$，其中 $b'>b$ 对固定 $k$ 成立。由 (J27) 和 (O5)，后一部分及其导数均为 $o(K_0(R))$。在相邻边上由 (LS7) 和 $\epsilon R\to0$，
$$
       W_s(r),\ -W_s'(r),\ W_s''(r)
                    \sim \tfrac12 A_1 \epsilon rK_0(r)\quad(r=bR).
$$
记 $Q=\epsilon b^{3/2}R e^{(1-b)R}/4$，则
$$
 \frac{\mathcal E'(R)}{2 k A_1 K_0(R)}=1-Q+o(1),\qquad
 \frac{\mathcal E''(R)}{2 k A_1 K_0(R)}=-1+bQ+o(1).                    \tag{O6}
$$
$Q$ 在 (O1) 的显式主值处趋于一，向左右平移固定小量时极限分别小于、大于一。故有根，且任一根都满足 $Q\to1$，取对数即 (O1)。在此处的固定小邻域内第二式严格负，故在 (O3) 的任一固定有界偏移范围内至多有一个这样的半径。分支由隐函数定理光滑延拓于充分小的开参数区间。由 $W_s(bR)/(2 A_1 K_0(R))\to1/b$ 和 (O4)，得到 (O2)。

在所得解的各中心附近，局部规范下与相应单核的差在 $C^1$ 中指数小，固定小盘内导数与中心处的可逆矩阵充分接近，而在核盘外模有正下界。各小圆的边界度由一致接近保持，且小盘中导数接近同一可逆矩阵保证单射。因此各有唯一简单零点，符号与相应单核相同。二面体对称性迫使中心点就在原点，外圈各点仍为同向正多边形。实际半径与矩半径指数接近，将 (O1)–(O2) 中半径换成实际值不影响公式。

##### 三　全场的负方向数目

模掉平移，固定中心速度为零。令外圈点的速度为 $v_i=u_i e_i+w_i e_i^\perp$，指标循环。将距离型 Hessian 除以 $2A_1 K_0(R)$，由 (O4)–(O6) 得到下列极限型
$$
 \mathfrak q(u,w)=\frac1b\sum_i
 \left[\frac b2(u_{i+1}+u_i)+
             \cos(\pi/k)(w_{i+1}-w_i)\right]^2-\sum_i u_i^2 .           \tag{O7}
$$
确每条边仅留下纵向长度的一次变化之平方，横向项含额外距离倒数。中心至外圈的边贡献负号，相邻边的二阶径向系数极限为 $1/b$。常数块与两个零均值分量组成的子空间正交分块。当 $u,w$ 均为常数时，型为 $(b-1)\sum u_i^2$；常数 $w$ 为转动。对均值零的两个向量，把 $w$ 换成方括号内的整个向量是固定 $u$ 下的可逆仿射换元，因为循环差分在零均值子空间可逆。于是负维数为 $1+(k-1)=k$，正维数 $k-1$，仅余一个零方向。有限但充分大 $R$ 的型精确有转动零方向，因为在驻点上沿对称性微分梯度为零。谱连续性给同一惯性。加回两平移，核恰三维。

核实这确是原场的指数。取所构造驻点的 $L^2$ 水平规范 $G_U a=0$。任一一阶变分可减去唯一的一阶规范方向到此空间，解 $(-\Delta+|P_U|^2)\xi=G_U a$ 即可。规范方向在驻点的 Hessian 全部配对中消失。在水平空间令 $D=C'_p(U)$，以 $Jv$ 表示场对位置的微分再作水平投影。由矩方程 $DJ=-\partial_p C_p(U)$ 可逆，故变分直和分解为 $\ker D$ 和 $\operatorname{ran}J$ 两部分，均取水平代表。

对 (Y2) 的首式求位置导数，因原乘子为零，
$E_s''(U)Jv=-D^*(\partial_p\lambda_s)v$。故两部分的 Hessian 交叉项为零。在 $\ker D$ 的水平部分，单核正隙、局部矩可逆和真空外部给统一强制下界，如 (Y3) 所用的带规范型证明。对 $\operatorname{ran}J$ 恰为所求位置 Hessian。由此得全场的指数和核。用截断光滑逼近任一有限维负子空间的基，仍为负定，故紧支意义相同。

最后，邻近的同度驻点由可逆的显式中心微分唯一选取附近的矩中心，再用小规范回到 (Y2) 的唯一范围。位置 Hessian 扣除刚体运动可逆，故在每个所构造点的邻域内，驻点模这些对称性唯一。这是逐参数的局部判定，未对邻域半径作独立于 $\epsilon$ 的要求。

#### 重核的非退化性及任意整数度的异号分支

本节把正多边形的构造推广到中心含多个单位磁通的情形。需要先解决自对偶重核沿分裂方向的二阶符号。仅知道重合处为严格最大值，并不能推出 Hessian 非退化。

##### 一　临界势在全重合点的 Hessian

**定理。** 对每个 $m\ge2$，$\mathcal H$ 在 $m$ 度全重合解处，平移以外的 $2m-2$ 个实方向上严格负定。

令 $H$ 为原点重数 $m$ 的径向自对偶 $-\log |P|^2$，$F=e^{-H}$，$b=1-F$，$v=-H'$。用临界慢流的多项式图，依次取 $p=z^m+w z^{m-l}$，$1\le l\le m$，$w$ 为复参数。写 $F_w^{\rm fld}=|p|^2 e^{-u_w}$ 表示该场的模平方，$u_w$ 光滑依赖复参数的两个实分量，且 $\Delta u_w=1-F_w^{\rm fld}$。本节 Wirtinger 导数均在 $w=0$ 求值。根外有
$$
 \eta=\partial_w\log F_w^{\rm fld}=z^{-l}-\partial_w u_w,\qquad
 \partial_w\partial_{\bar w}F_w^{\rm fld}
          =F(|\eta|^2-\partial_w\partial_{\bar w}u_w).
$$
后一式各项都局部可积并延至全盘。由方程，
$$
 (-\Delta+F)\partial_w\partial_{\bar w}u_w=F|\eta|^2,\qquad
               (-\Delta+F)\eta=0\quad(z\ne0).
$$
在无穷远 $\eta$ 和混合导数指数衰减，因该处 $\partial_w\partial_{\bar w}\log |p|^2=0$，可直接用模及其导数的尾界。旋转对称给 $\eta=h_l(r)e^{-il\theta}$，其中 $h_l$ 在原点主项为 $r^{-l}$，无穷远趋零。径向方程的最大值原理及实系数给其为正实函数。

令 $L=-\Delta+F$，$A=L^{-1}(2Fb)$。直接微分 $\tfrac18\int(1-F_w^{\rm fld})^2$，用 $L$ 的自伴性得
$$
             4\partial_w\partial_{\bar w}\mathcal H
               =\int F h_l^2 S,\qquad S=2F-1+A/2.                     \tag{OC1}
$$
中心化旋转在系数上分别以权 $l$ 作用，故一阶导数全零，实 Hessian 块间无交叉，各块为标量阵。$l=1$ 是平移方向，其右边为零。

关键是 $S$ 只变号一次。由 $0< A<2$、$\Delta F=-Fb+Fv^2$，
$$
 S(0)<0,\qquad S(\infty)=1,\qquad
                         L S=F(1+b-2v^2).                              \tag{OC2}
$$
确 $L(2-A)=2F^2$，由强最大值原理知严格。置 $k_0=b/v$。有 $v'=-b-v/r$ 及 $k_0'=k_0^2+k_0/r-F$，$k_0$ 在零附近如 $r/(2m)$，无穷远趋一。在 $k_0'=0$ 处 $k_0''=-k_0/r^2-Fv<0$，而在 $k_0\ge1$ 处必有 $k_0'>0$。故 $k_0'>0$，如分数源比较。于是 $2v^2/b=2v/k_0$ 严格递减，$(1+b)/b$ 严格递增，(OC2) 右端从负到正恰变号一次。设变号处为 $r_*$。若 $S(r_*)\ge0$，外部由最大值原理为正，内部不可能有两端非正的正段；若 $S(r_*)<0$，则内部为负，外部不可能有两端非负的负段。接触零而不穿过时也由严格源的极值原理排除负区内的零最大及正区内的零最小。因此存在 $r_0>0$，其内 $S\le0$，其外 $S\ge0$，两侧都有严格区域。

对 $l>1$，
$$
        [r(h_l'h_1-h_lh_1')]'=(l^2-1)h_lh_1/r>0 .
$$
方括号在无穷远趋零，故 $h_l/h_1$ 严格递减。在 (OC1) 中减去 $l=1$ 积分乘 $(h_l(r_0)/h_1(r_0))^2$，被积函数处处非正且在开集严格负。这就证明了定理。

还有一个直接推论。若 $\mathcal H$ 在某度数下除全重合外没有其他临界点，则该固定度对任意预给的 $E_*<\infty$，在 $0<\epsilon<\epsilon_0(|n|,E_*)$ 及 $E_s\le E_*$ 内没有二阶稳定驻点（度绝对值至少二）。因为异号簇已有负方向，而重合点 Hessian 严格有负方向。此处不预设上述临界集分类。

##### 二　单中心等变分支

在原点重数 $m$ 的临界场上，为每个复权 $l$ 取局部矩
$$
                C_l(P)=\int \psi_l(r)e^{il\theta}|P|^2
$$
的两个实分量，$\psi_l$ 为非负非零、紧支在固定环带的光滑函数。对负度也使用同一模。由 $\partial_w F=F h_l e^{-il\theta}$，这些矩与同权系数之间的实微分可逆。沿用 (Y2) 在固定小矩邻域内求解，将矩值记为 $c$。能量具有一致二阶展开
$$
      E_s^{(m)}(c)=\pi m+\epsilon\mathcal H(q(c))+O_{C^2}(\epsilon^2).   \tag{OC3}
$$
$c=0$ 为旋转不动点，没有不动的一次矩方向。故此处能量对 $c$ 的导数为零，所有乘子为零，得到中心等变场。由局部唯一性在选定的径向背景规范下场本身也保持配相位的连续旋转和反射对称性。记此处能量为 $\gamma_m(s)$。由 (OC1)–(OC3)，在 $l\ge2$ 的方向负定。两平移为精确零方向，因为真实平移构成驻点族，且对一阶矩的微分可逆。垂直于矩及规范的空间仍强制，分解如 (O7) 后。故模规范的负指数恰为 $2m-2$，核只有两平移。$m=1$ 同一结论由单核强制性给出。

##### 三　环绕负重核的正多边形

**定理。** 取任意固定整数 $k\ge7$、$m\ge1$。在 $0<\epsilon<\epsilon_0(k,m)$，存在度 $n=k-m$ 的非径向驻点，能量趋于 $\pi(k+m)$，Morse 指数恰为
$$
                            k+2m-2.                                    \tag{OC4}
$$
模规范只有平移和旋转构成的三维核，模这些对称性局部唯一。它有一个局部度为 $-m$ 的中心簇和正 $k$ 边形排列的单核。记 $c_{B,m}$ 为临界正重核磁尾系数，$c_{B,1}$ 为正单核的相应系数，置 $A_{1m}=2\pi c_{B,1}c_{B,m}>0$。令 $b,L$ 如 (O1)，则
$$
 \begin{split}
 R&=\frac{L-\log L+\log(4(1-b)A_{1m}/(b^{3/2}A_1))}{1-b}+o(1),\\
 E_s&=k\gamma(s)+\gamma_m(s)+
                 2k A_{1m}(1/b-1)K_0(R)(1+o(1)).
 \end{split}                                                          \tag{OC5}
$$
此处 $-m$ 为固定小盘边界上的度，并不要求中心簇在每一非临界参数下仍为恰一个 $m$ 重零点。

**证明。** 取中心 $p_0$ 与相应的 $m$ 个复矩，规定 $C_1=0$，把其余矩右端合记为 $c$。外圈仍用各自的单核矩。现在 $p=(p_0,\ldots,p_k)$ 及 $c$ 共 $2(k+m)$ 个实参数。对矩约束中显含的参数求导，所得矩阵一致可逆，因单中心的一阶矩对平移可逆，形状矩方程对各自右端系数为负单位阵。这在固定小邻域稳定成立。因此全部参数上的驻点给出原方程解。

以 $G_s(c)=E_s^{(m)}(0,c)$，即固定一阶矩为零的单中心能量。取 (O3) 中的偏移窗为 $O_{k,m}(1)$，不要求偏移界独立于 $m$。在此固定有界偏移窗和其点位邻域内，一致有
$$
 E(p,c)=G_s(c)+k\gamma(s)+\sum_{1\le i< j\le k} W_s(r_{ij})
           -\sum_i a(c,\omega_i)K_0(r_{i0})+o_{C^2}(K_0(R)),           \tag{OC6}
$$
其中 $\omega_i$ 由中心指向第 $i$ 点，末项求和遍历外点。令 $\beta_m(c,\omega)$ 是单独临界负簇的磁源尾系数，按 (I5') 上文定义。则 $a(c,\omega)=-4\pi c_{B,1}\beta_m(c,\omega)$ 为正，$a(0,\omega)=2 A_{1m}$ 与方向无关。

为核实此式，中心单独解的乘子及其对矩右端至多二阶微分均为 $O(\epsilon)$，由临界时恒零及 (Y2) 的光滑性。外圈乘子界如 (O4)。两组相乘后解的修正、乘积的能量梯度以及 Taylor 误差分别仍有 (O4) 证明中的三个界，含所有 $c$ 微分至二阶，因为有限个紧支矩的带边逆有界，中心簇尾连同这些导数有 (I3') 后给出的同一指数。因而在 (I4') 中乘子项付出 $O(\epsilon e^{-.92R})$，仍可舍去。按 (I5') 作两阶源卷积时，随动源收敛到单独临界源，保留中心形状导数而不将它们置零。紧参数邻域上的统一可积界控制微分后尾部。临界端两种源之比及 $\epsilon R\to0$ 给上述系数。由此得 (OC6)。

$m=1$ 时没有形状变量，可直接省略以下消元。这里 $k$ 可以不大于 $m$，此时仅靠旋转不能消掉权为 $k$ 的形状力。由 (OC1)–(OC3)，$G_s''$ 在固定小形状球内满足 $G_s''\le-c_*\epsilon I$，且 $G_s'(0)=0$。又
$$
                         K_0(R)/\epsilon=O(\sqrt R\,e^{-bR})=o(1).
$$
故在每个 $p$ 上，形状球内的严格凹函数 $E(p,\cdot)$ 的唯一最大点 $c_*(p)$ 在内部，且 $|c_*(p)|+\|D_pc_*(p)\|=O(K_0(R)/\epsilon)$。此处 $c_*$ 作函数时表示最大点，作正常数时只表示凹性下界。代入后有
$$
 \widehat E(p)=E(p,c_*(p))=
 \gamma_m(s)+k\gamma(s)+\sum_{1\le i< j\le k} W_s(r_{ij})
                           -2 A_{1m}\sum_i K_0(r_{i0})+o_{C^2}(K_0(R)).
$$
能量值的代入误差为 $O(K_0(R)^2/\epsilon)$，一阶导数只求偏导后代入。二阶导数是 $E_{pp}-E_{pc}E_{cc}^{-1}E_{cp}$，第二项亦为 $O(K_0(R)^2/\epsilon)$。第一项由 (OC6) 及系数连续性得到。无需求估计 $c_*(p)$ 的二阶导数。

形状解由唯一性保持等变。故对 $\widehat E$ 重复 (O6)，归一分母中 $A_1$ 改为 $A_{1m}$，$Q$ 改为 $Q A_1/A_{1m}$。就得 (OC5) 及半径的唯一根。二阶型先按 $E_{cc}$ 作合同分解，贡献 $2m-2$ 个负方向；剩余位置二阶型按 $2 A_{1m}K_0(R)$ 归一仍为 (O7)，贡献 $k$ 个负方向及恰三个刚体运动零方向。场上由 (O7) 后的直和分解完成，只需在中心用 (A4') 的带矩隙。由同一局部坐标和隐函数定理得模对称性局部唯一。外点简单、圆外无额外零点由同样的局部收敛与外部正下界得到，这里的圆外指去掉中心小盘及各外点小盘之后。中心盘可取任意固定充分小半径，由边界收敛其度为 $-m$。

若 $k>2m$，更有中心盘内恰一个 $m$ 重零点。事实上在以原点为心的径向规范下，转角 $2\pi/k$ 对标量的作用只差常相位，因为两联络的径向分量都为零且规范光滑。由中心圆周度可知相位恰为 $e^{-2\pi i m/k}$，将一段圆弧的相位增量累加 $k$ 次即可。因此在 Taylor 式中 $z^a\bar z^d$ 只能有 $a-d\equiv-m\pmod k$，次数至多 $m$ 时只有 $\bar z^m$。其系数由径向规范下对临界重核的 $C^{m+1}$ 局部收敛而模有正下界。余项一致为 $O(|z|^{m+1})$，给出断言。

**任意多解。** 对任意固定 $n\in\mathbb Z$ 和正整数 $J$，取 $J$ 个不同的 $k\ge\max(7,n+1)$，逐一令 $m=k-n$。取有限多个存在区间之交，则其中每个参数都至少有 $J$ 个不同的度 $n$ 非径向驻点，能量极限 $\pi(2k-n)$ 两两不同。各支指数 $3k-2n-2$ 也两两不同。特别包括总磁通为零的非真空驻点，因为外部 $d\arg P-A$ 指数衰减，沿大圆积分给 $\int B=2\pi n$。这里可先任意指定解数再缩小参数范围，不能互换两者次序而声称在同一参数上有无穷多个解。

### 第六卷　激发层、接触几何与分支分类

#### 异号分裂的必要尺度和几何限制

##### 一　两种最短距

取 (I1') 中有两种符号的任意分裂列。记 $D$ 为最小异号距离，$\ell$ 为最小同号距离，若不存在取为无穷。距离取各簇参考点之间的距离。置
$$
 \nu=\sqrt s-1,\qquad f(r)= e^{-r} r^{-1/2},\qquad
       w(r)=f(r)(1-e^{-\nu r}),\qquad L=\log(1/\epsilon).
$$
**定理。** 同号对必存在，且
$$
 \ell\asymp D,\qquad w(\ell)\asymp f(D),\qquad
 D-\ell=\log^+\!\frac1{\epsilon\ell}+O(1),\qquad \ell\gtrsim L.       \tag{B1'}
$$
这里 $\log^+ x=\max(0,\log x)$。常数可依赖所取簇极限。这是 (I2') 的双向加强。

有一项几何限制。取子列使 $\ell/D\to b$，则 $0< b\le1$。以 $D$ 作长度单位，在扣除各组独立平移后可分为有界点组，各组间在扣除独立平移前的距离在此单位下发散。至少有一组存在非零平衡，边及其系数满足

* 同号点间距至少为 $b$，异号点间距至少为一。只在各自达到等号的边上施力；
* 同号边排斥，异号边吸引。每边两端的力互为相反数，每个点的总力为零，允许某些接触上力为零。

对给定的簇数，可能的 $b$ 只有有限多个。如果 $b<1$，则
$$
          D=(L-\log L+O(1))/(1-\ell/D).                               \tag{B2'}
$$
这里尚未将分母直接替换成极限值。

**证明。** 写 $N_{ij}=\nabla_p |p_i-p_j|$，以下梯度保持局部矩 $c$ 不动。先单独看两种符号中的一种。其约束能量 $F_s^\sigma$ 对参考位置 $p_i$ 的梯度恰为该簇的 (Y6) 右边。事实上 $C_{p_i}$ 对 $p_i$ 的显式微分为 $\int\psi_l\nabla |P|^2$，代入 $E'=-C'^*\lambda$ 及约束微分即可。负簇取共轭，通量不变。由 (Y5)，两种符号的单独能量之和 $F^\circ$ 满足
$$
      \nabla_p F^\circ=-\sum_{\rm 同号} a_{ij} w(r_{ij}) N_{ij}
                                  +o(w(\ell)),\qquad
                         0< c\le a_{ij}\le C.                            \tag{B3'}
$$
用 (Y5) 的磁系数乘 $2\pi\sqrt{\pi/2}$，符号取正。超过各自最短距 $1.02$ 倍的边可任配有界正系数，因为 $w(r)/w(h)\le\sqrt{r/h}\,e^{h-r}$ 对 $r\ge h$ 成立。没有同号对时整个右端为零。用 (F1) 的测试速度，若存在同号对，梯度的范数与 $w(\ell)$ 可比。

下面证明在**实际驻点的参数处**
$$
      \nabla_p(F_s-F^\circ)=
          \sum_{\rm 异号} b_{ij} f(r_{ij}) N_{ij}+o(f(D)),
                    \qquad 0< c\le b_{ij}\le C .                        \tag{B4'}
$$
此处 $F_s$ 是 (I3') 的合簇能量。先排除 $D/\ell$ 无界且 $\ell<\infty$ 的情形。按 (I3') 后的两号合并，实际驻点上各单号乘子有 $O(e^{-.92D})$ 界，故 $\nabla_p F^\circ$ 亦有此界。若沿子列 $D/\ell\to\infty$，则
$$
       \min(\epsilon\ell,1)\lesssim\sqrt\ell\, e^{\ell-.92D}.
$$
因而 $\epsilon=O(e^{-.8D})$。而单号所有乘子及其一阶位置微分又是 $O(\epsilon)$，由临界端乘子恒零及一致混合导数界得到。于是推导 (O4) 时的 Taylor 余项及紧支源误差对任意位置的一阶导数仍至多 $C(e^{-1.84D}+\epsilon e^{-.92D})$。由 (I5') 的源卷积，随动源在固定盘内趋向各自的单簇源，位置导数趋零。这里单簇可以非径向，方向系数对位置的微分仍趋零。故有 (B4')，其中可取权为 (I5') 的两个正系数分别乘 $K_1(r)/f(r)$ 和 $\sqrt s\,K_1(\sqrt s\, r)/f(r)$ 后之和。若根本无同号对，两单号问题的乘子沿位置变化恒定且在实际参数处指数小，同理成立。

在这两种情形 (B3') 和 (B4') 之和为零。借 (F1) 逐种估计，排除同号对为空。并得 $w(\ell)\asymp f(D)$。取与 (F1) 相同的截距速度，但每个坐标间隔 $h$ 改为 $\min(h/D,1)$ 后累加。因此范数有界，最短异号距离导数至少 $1/2$，所有异号距离导数非负，任意同号距离导数至多 $r_{ij}/D$。若 $D/\ell\to\infty$，同号力主项作功至多 $C w(\ell)\ell/D=o(f(D))$，两式余项的作功另为 $o(w(\ell)+f(D))$，不能抵消异号项。这就排除了无界情形。

于是可设 $D\le C_0\ell$。现在补证此范围的 (B4')，包括 $\epsilon D$ 不小时的情形。选固定 $\delta>0$，使 $2\delta<\min(1/4,.9/C_0)$。在 (I3') 后的指数估计中，可以把 $.92$ 改为 $1-\delta$。只需依次将 $.998,.99,.98$ 选为小于一、严格递减、均大于 $1-\delta$ 的数，先在单簇取更快的权，然后收缩右邻域并增大固定核盘。由 (Y3) 及其位置微分版本，单号乘子的任一位置导数为 $O(e^{-.9\ell})$，因为单簇本身的乘子不依赖其位置，单号内不同簇的补偿才影响该导数。在实际点上乘子本身仍为 $O(e^{-(1-\delta)D})$。合并比较能量时，含一阶导数的 Taylor 余项和乘子源误差故至多为
$$
                C(e^{-2(1-\delta)D}+e^{-(1-\delta)D-.9\ell})=o(f(D)).
$$
确一阶微分至多将一个乘子换成其导数，修正及导数仍保留合并指数。其余按 (I5')，磁项独自提供正下界，质量不同的标量项不必和磁项等价。得到 (B4')。

再用截距测试即得 $w(\ell)\asymp f(D)$。由 $w(\ell)\le f(\ell)$ 得 $\ell\le D+O(1)$。取对数并用 $1-e^{-\nu\ell}\asymp\min(\epsilon\ell,1)$ 给 (B1')，其中 $\ell\gtrsim L$ 还用 $D=O(\ell)$。若 $b<1$ 则 $\epsilon\ell\to0$ 且 $\ell\asymp L$，从而 (B2') 成立。

选子列使每对距离除以 $D$ 后有扩充极限，有限者给出等价关系，各组扣除一参考点后取坐标极限。以 $f(D)$ 除 (B3')–(B4')，有限条边上的权有界，可取极限，超过相应最小极限距离的边权趋零。至少取到最短异号距离的固定边，以及取到最短同号距离的固定边保留正权。平衡由驻性得到。

固定点数及一组非零平衡的正权支集。长度约束、正权平衡以及 $0< b\le1$ 是半代数条件，投影到 $b$ 轴是有限个点和区间。若有非常数区间，可由半代数选择在子区间取光滑点位及权，以 $b$ 为参数。将平衡与点位导数内积，同号边的长度导数均为一，异号边均为零，迫使同号权和为零。另一方面同号支集非空，由平衡与全部位置内积可知。矛盾。有限多个支集并起来仍有限。这也说明有限性不要求平衡的刚性。


##### 二　到极限比例的有界误差

可以将上一结论加强为
$$
 \ell=bD+O(1),\qquad
 \begin{cases}
 D=(L-\log L)/(1-b)+O(1),& b<1,\\
 \epsilon D\ge c>0,& b=1 .
 \end{cases}                                                         \tag{B5'}
$$
需要避免单凭平衡的极限推断收敛速率。为此先将 (B3') 中的相对误差改成 $O(1/\ell)$。在 (Y5) 的中心段，(Y4) 的方向主项由两个单位向量及其定向系数作光滑乘积而成。它们对 $y/l$ 在固定区间有一致二阶导数界。故在 $M_s(y)$ 上将主项于零展开到一次，余项为 $O(1/l+y^2/l^2)$。奇次项对中心段上的偶核积分为零，余项对该核的相对积分为 $O(1/l)$，由 (Y5) 同一高斯界。$M_s-N_s$ 所付的误差已经是 $O(1/l)$。在 (B4') 中，各源在自身坐标的点位导数即使乘方向指数及固定幂次后积分也指数小。确在全域有 $Ce^{-1.8|x|}$，在自身半径 $\alpha\ell$ 内由单号 (Y3)、他簇尾及分配权的微分有 $Ce^{-c\ell}$，先取 $\alpha$ 足够小再作积分。系数方向微分为 $O(1/D)$，卷积余项及其导数也已达此阶。因此 (B4') 的相对误差可取 $O(1/D)$。

置 $t=1/D$，$h=\ell/D$。在上节的各有界组中，以 $X_i$ 为除以 $D$、扣除平移后的坐标，组间边忽略，它们的归一权指数小。令 $a_e$ 为两式中每条组内边除以 $f(D)$ 后的力的大小，$\sigma_e=1$ 表示同号，$\sigma_e=-1$ 表示异号。写 $u_e=|X_i-X_j|$，$q_e(h)$ 对同号取 $h$，异号取一。于是对常数 $C$ 有
$$
 \begin{gathered}
 |X|+\sum a_e\le C,\quad a_e\ge0,\quad\sum_{\rm 同号}a_e\ge 1/C,\quad
 \left|\sum_e\sigma_e a_e\nabla u_e\right|\le Ct,\\
     u_e\ge q_e(h),\qquad a_e(u_e-q_e(h))\le Ct .                      \tag{B6'}
 \end{gathered}
$$
最后一界由真实距离每增 $v$，权比至多 $C(1+v)e^{-v}$ 得出。

若 $|h-b|/t$ 无界，则在上述半代数不等式中加变量 $z=t/|h-b|$，沿子列有 $z\to0$。将到该极限点的总平方距离作为首变量，按 (S6) 后的消元构造，在趋零的开区间上取得相应的光滑代数曲线。$\delta=|h-b|$ 沿曲线趋零且为正，缩短区间后严格单调、导数非零（其代数导数只有有限个零点），可反过来作为参数。于是 $t=o(\delta)$，$h=b\pm\delta$。对任一有界代数函数 $g$，有 $|g'|=O(1/\delta)$，若不恒为零则更有 $|g'|\le C|g|/\delta$。确缩短区间后 $|g|$ 和 $|g'|$ 单调，且 $|g|$ 与某幂次可比，如 (S6) 对代数根所作的两项大小比较。对 $|g'|$ 用 $[\delta/2,\delta]$ 或 $[\delta,2\delta]$ 上的平均值即得所称界。用于 $X$ 及 $g_e=u_e-q_e(h)$，故
$$
 O(t/\delta)=\sum_e\sigma_e a_e u_e'
         =\pm\sum_{\rm 同号}a_e+O(t/\delta),
$$
不可能。该论证只选取满足代数不等式的点，未假定原方程解依赖于参数的方式为半代数。由此得第一式，另两式代入 (B1')–(B2') 即得。

##### 三　只有一个异色簇时

若一个符号只有一个簇，令其位于原点。非零力支集中的其余点必须全在该点的单位圆周上。首先，每个非零力连通分量都必须含有异号边，由平衡与位置的内积可见，所以均连接原点。若支集内最远点半径超过一，该点只受同色排斥力，每条的径向分量都严格向外，矛盾。每个外点还须有同色邻点，否则无法平衡。单位圆上距离恰为 $b\le1$ 的同色邻点只可能在左右两个固定偏角处，必须同时出现以平衡切向力。故各点所在的这条弦的两侧延伸都不能停止。又同色距离不小于 $b$，弦的短弧内不可再放点。所以支集必是正 $k$ 边形连同全部辐条和边，且
$$
               k\ge6,\qquad b=2\sin(\pi/k).                            \tag{B7'}
$$
切向平衡令环边力全相等，径向平衡令每条辐条的力为它的 $b$ 倍。所有这些边的归一力均有正极限，由权的指数上界，其实际长度分别为 $\ell+O(1)$ 和 $D+O(1)$。以中心为原点，固定首点的方向后，由余弦定理各偏角的误差为 $O(1/D)$。所以支集中的外点在半径 $D$ 的正多边形顶点的有界邻域内。

这已经排除 $\pi(|n|+2)$ 激发层在 $|n|\le4$ 处的聚集。确此层的少数符号总重数为一，多数符号总重数为 $|n|+1$，不足六。$n=0$ 时两侧均为一，同样适用。临界的 $|n|=5$ 情形需要进一步区分两种传播质量。

#### 临界六边形与第一激发层的精确门槛

多边形平衡在 $k=6$ 时有一个额外零方向。两种传播质量在这个方向上决定分支的有无。本节给出两条结果。

**第一激发层。** 固定整数度 $n$。在 $\epsilon\downarrow0$ 时，存在能量趋于 $\pi(|n|+2)$ 的全平面驻点序列，当且仅当 $|n|\ge6$。存在侧在每个充分小的 $\epsilon>0$ 均有这样的分支。不存在侧有一致的开区间排除该能量，即有 $\eta>0$ 使充分小时没有驻点的能量距该数小于 $\eta$。

**另一种空间分离尺度。** 中心取负重数 $m_0$，外环依次取六个正重数 $m_1,\ldots,m_6$，全部固定。以下七簇指 (I1′) 中的全部簇，能量趋于 $\pi\sum_{i=0}^6m_i$，位置指矩中心。设 $c_i=c_{B,m_i}$，$\overline c=(\prod_{i=1}^6c_i)^{1/6}$。若 $\overline c>c_0$，则每个充分小的 $\epsilon>0$ 都有非径向驻点，各簇的极限为相应重核，外点在半径 $R$ 的正六边形顶点的有界邻域内，且
$$
  \nu R\to\rho_*=\log\frac{\overline c+c_0}{\overline c-c_0},
  \qquad \nu=\sqrt{1+\epsilon}-1 .                                     \tag{HX1}
$$
模规范的负指数恰为 $6+2\sum_{i=0}^6(m_i-1)$，核只来自平移和转动。模这些对称性，分支在所给极限及有界位置偏移条件下局部唯一。若 $\overline c\le c_0$，则没有 $\nu R$ 趋于有限严格正数的上述构型。这里重数按簇的度数绝对值计。

条件确可实现。例如 $m_0=1$ 而任一外重数严格大于一。为见 $c_{B,m}$ 随 $m$ 严格递增，取两个重数 $m'>m$，令 $h=H_{m'}-H_m$ 为 (OC1) 中相应对数之差。由对数方程的比较原理 $h>0$，因原点趋正无穷，远处趋零，根外 $\Delta h=a(x)h$ 且 $0< a<1$。固定一圆，在其外用正倍的 $K_0(r)$ 作下解比较得 $h\ge c K_0(r)$，故磁尾之差系数严格正。于是同一 $n\ge6$、同一极限能量 $\pi(n+2)$ 下已有两种空间分离尺度，分别取 (O1) 及中心一重、外环总重数 $n+1$ 的 (HX1)。指数依次为 $n+1$ 和 $2n-4$。

##### 一　相近距离下的径向核公式

对七个径向重核，距离至少 $R-C$，参数 $\nu R\ge c>0$。选择各自位置及形状矩如 (OC6)，以 $\sigma_i$ 为符号。消去所有形状变量后的能量满足
$$
 \begin{split}
 \widehat E(p)&=\sum_i\gamma_{m_i}(s)+
   2\pi\sum_{i< j}\left[
   \sigma_i\sigma_j c_i(s)c_j(s) K_0(r_{ij})
                   -d_i(s)d_j(s)K_0(\sqrt s\,r_{ij})\right]
                                    +O_{C^2_p}(e^{-(1+\alpha)R}),      \tag{HX2}\\
 c_i(s)&=c_{B,m_i}(s),\qquad d_i(s)=c_{T,m_i}(s)/2 .
 \end{split}
$$
这里 $c_i(s)$ 取正号单独等变场的磁尾，均如 (Y4) 定义，$c_i(1)=d_i(1)=c_i$，$\alpha>0$ 固定。这个精度尤其用于 $\nu R\to\infty$ 时的相消。

证明如下。形状为零的各单独场是真实驻点。其乘积对合并方程的残差连同所需的至多两阶位置导数为 $O(e^{-.93R})$，如 (Y3)，符号不影响此估计。能量校正故为 $O_{C^2_p}(e^{-1.86R})$。乘积能量的两两交叉项仍为 (J14)，只需磁项乘符号积；磁流反号，模亏不变，单场驻性给同一源等式。其余项在核盘中保留至少两个其他尾因子，外部至少有三个不同尾因子或两种尾各二次，见 (J16) 的乘积展开。三个不同尾的距离和至少 $3(R-C)/2$，所以连同至多两次位置微分积分均为 $O(e^{-1.3R})$。两两卷积的源为径向，按 (J9)、(J15)，首项正是 (HX2) 内的两种 $K_0$，余项有严格更快指数。该处只用源及导数尾快于相应质量并有统一余量，由 (Y4) 保证。

对形状允许小变动时，合并能量减去各单独能量及其至多二阶参数微分有 $O(e^{-.9R})$ 界，按 (Y3) 及乘积估计即可，混合导数再高一阶也成立，由同一带矩方程多作一次微分。按 (OC6) 后的消元，所有非空形状块均严格负定，最大点及其位置微分有 $O(e^{-.9R}/\epsilon)$ 界，能量和两阶导数变化为 $O(e^{-1.8R}/\epsilon)$。因 $1/\epsilon=O(R)$，得到 (HX2)。同理任何有该簇极限的驻点序列按 (I3') 的邻域识别都在所述坐标中。中心及外点的平移矩可先用局部极限的可逆微分归零，各位置只变化有界量。

##### 二　去掉尺度后的十个方向

记 $Y_0=0$，$Y_i=e_i$ 是单位正六边形的顶点。中心固定不动，选择方向和尺度使外圈点写为
$$
         p_i=R e_i+h_i,\qquad
         h\in H=\{e,e^\perp\}^\perp\subset(\mathbb R^2)^6 .
$$
这里 $e$、$e^\perp$ 各指整个六元向量。对有界偏移的构型，将坐标投影到此二维平面，取该投影的极坐标即可。十二条接触边的长度微分组成 $N$，对辐条有 $(Nv)_i=u_i$，对外边有
$$
           (Nv)_{i,i+1}=(u_i+u_{i+1})/2+
                      (\sqrt3/2)(w_{i+1}-w_i),
 \quad v_i=u_i e_i+w_i e_i^\perp.
$$
故 $N$ 在全空间的核只有转动，像是外边总和等于辐条总和的超平面。在 $H$ 上它双射到外边总和、辐条总和各为零的十维空间。

令 $\rho=\nu R$，在紧子区间 $0<\rho<\infty$ 上，将 $\widehat E-\sum\gamma_{m_i}(s)$ 除以 $2\pi K_0(R)$。所得函数及 $h$ 的前两阶导数趋于
$$
 {\cal P}(\rho,h)=
 \sum_{\rm 外边} c_i c_{i+1}(1-e^{-\rho})e^{-(Nh)_{i,i+1}}
    -\sum_{\rm 辐条} c_0c_i(1+e^{-\rho})e^{-(Nh)_i}.                   \tag{HX3}
$$
对 $\rho$ 一次微分及其与一次 $h$ 微分的混合导数也收敛。确 $r=R+(Nh)_e+O(1/R)$，余项对 $R$ 求导有 $O(R^{-2})$ 界。$K_0'(x)/K_0(x)=-1-1/(2x)+O(x^{-2})$，故作商时 $R$ 的对数微分主项相消，同质量商导数为 $O(R^{-2})$，异质量商留下 $-\nu+O(R^{-2})$ 的对数微分。除以 $\nu$ 即得所需收敛。对 $h$ 导数用同一展开及 $K_0''=K_0+K_1/x$，非接触项和误差即使多乘 $1/\nu=O(R)$ 仍指数小。若 $\rho\to\infty$，仅断言对 $h$ 至二阶的收敛，取指数因子 $e^{-\rho}=0$。

在 $H$ 上驻定要求每一组的六个带指数正权各自相等。两组的共同值分别为
$$
 U(\rho)=\overline c^2(1-e^{-\rho}),\qquad
 V(\rho)=c_0\overline c(1+e^{-\rho}).
$$
故只有一个解 $h_*$，将各原系数除以对应共同值后取对数并施以 $N|_H$ 的逆即可，且与 $\rho$ 无关。Hessian 在两种零和坐标中是正、负两个标量块，惯性各五。因此固定 $R$ 的真实横向方程有唯一附近解 $h_s(R)=h_*+o(1)$，且有界偏移窗内任何解都必须趋于该点。这里用统一可逆的极限线性化和一阶收敛作收缩。对有界正 $\rho$ 区间，函数在 $\rho$ 参数上也一阶收敛。


##### 三　尺度方程和符号

在横向解上计算固定 $h$ 的径向偏导数。由于 $h$ 导数为零，等于消去横向变量后的全导数。有
$$
 \frac{\partial_R\widehat E(R,h_s(R))}{2\pi K_0(R)}
                \longrightarrow 6\big(V(\rho)-U(\rho)\big).           \tag{HX4}
$$
在 $\rho$ 的正紧区间仍是一阶收敛。事实上对于每项的 $R$ 微分，(HX3) 中的核商改为核商乘以 $-\lambda K_1(\lambda r)\partial_R r/K_0(\lambda r)$，$\lambda=1$ 或 $\sqrt s$。这个因子本身趋于负一，其 $R$ 导数为 $O(R^{-2})$，除以 $\nu$ 后仍趋零。故 (HX2) 的二阶精度足以直接对 (HX4) 求所需导数，无须对整个 (HX3) 作两次 $\rho$ 微分。

若 $\rho\to\infty$，同一径向因子趋于负一，由 (HX3) 无穷端的横向收敛可得 (HX4) 的值极限，毋须参数导数收敛。右端严格递减，有正根当且仅当 $\overline c>c_0$，根即 (HX1)。故真实分支由导数收敛和中值定理得到，且消去横向变量的径向二阶导数严格负。加回五个负的横向特征值和所有形状负块，按 (O7) 后的直和分解即得指数、核和局部唯一性。若 $\overline c\le c_0$ 则任何有限严格正极限均被排除。

还须处理所有重数都为一且 $\rho\to\infty$。此时 $h_*=0$。在每个实际 $R$ 上，$h=0$ 由二面体对称性已是横向驻点。横向线性化在极限仍可逆，所以必有 $h=0$。在正六边形上外边和辐条的同质量磁项**逐项相消**，标量项全部给正径向导数。由 (HX2)，
$$
         \partial_R\widehat E(R,0)=
             24\pi d_1(s)^2\sqrt s\, K_1(\sqrt s R)
                              +O(e^{-(1+\alpha')R}),                  \tag{HX5}
$$
其中取 $0<\alpha'<\min(\alpha,\sqrt3-1)$。其他距离至少 $\sqrt3 R$。即使 $\nu R\to\infty$，由于 $\nu\to0$，主项仍严格占优。故不能驻定。

由 (B7')，$|n|=5$ 且极限能量 $\pi(|n|+2)$ 时，正负号互换后只有一个负簇和六个正簇，重数全部为一，且在上述有界偏移窗。由 (B5') 有 $\nu R$ 一致远离零。取子列的每一种可能极限已被 (HX4) 或 (HX5) 排除。连同更小度的排除及 (O1) 的构造，第一激发层定理得证。若没有所称统一能量开区间，取 $\epsilon<1/j$ 及能量距离小于 $1/j$ 的驻点，即与刚证明的序列排除矛盾。

#### 单个异色簇时的全部中心及其位置约束

##### 一　排除非活跃外点

对 (I1') 中恰有一个负簇、至少一个正簇的分裂，(B7') 描述了极限力的非零支集。现在证明**所有正簇**都属于该支集。允许各簇有多个零点及非径向的模极限。对换符号同样成立。

反设有额外正簇。负簇参考点选在原点，记 (B7') 的正簇组为 $P$，其余正簇组为 $Z$，均以参考点表示。定义
$$
 H=\min_{z\in Z,\ y\in P\cup Z,\ y\ne z}|z-y|,\qquad T=\min_{z\in Z}|z|.
$$
由 (B5') 及 (B7')，
$$
 T\ge H+(1-b+\eta)D,\quad H\ge\ell\ge bD-O(1),\quad
      \min(1,\epsilon H)\gtrsim e^{-(1-b)D}                            \tag{SC1}
$$
其中 $\eta>0$ 固定。确对 $r=|z|\ge D$，总有一正环点距它至多 $r-D+2D\sin(\pi/(2k))+O(1)$，而 $2\sin(\pi/(2k))< b$。最后一界由 (B1') 的权重可比性。

以下仅对 $Z$ 各点位置求导，矩值固定。写 $N^Z_{ij}$ 为距离对这些位置的梯度。我们将证明在实际参数上有
$$
 \nabla_Z F_s=
 -\sum_{\substack{i,j\in P\cup Z,\ i< j\\ \{i,j\}\cap Z\ne\varnothing}}
              a_{ij} w(r_{ij}) N^Z_{ij}+o(w(H)),\quad 0< c\le a_{ij}\le C. \tag{SC2}
$$
相对于 $w(\ell)$ 的小误差可能远远不够。

先说明矛盾。沿子列按除以 $H$ 后的有界距离分组，$P$ 和原点在同一组。该组内令 $z$ 的速度为 $z/H$，环点不动。其余各组各自扣除本组一参考点后除以 $H$ 作为速度。这些速度有界，各组内含额外点的正号边长度导数有共同正下界。对于环点 $p$，用
$$
 z\cdot(z-p)=\tfrac12(|z-p|^2+|z|^2-|p|^2)
                 \ge \tfrac12(|z-p|^2-O(D))
$$
即可。组间权为 $o(w(H))$。对 (SC2) 测试即与驻性矛盾。

##### 二　单号问题中只移动额外点

先把负簇去掉，记所得约束能量为 $F_s^+$。视整个 $P$ 为一组，每个额外簇各自一组，各组先分别求 (Y2)，再作乘积并校正。

各组乘积对合并问题的场与矩残差为 $O(e^{-.94H})$，包括一次 $s$ 微分、一次 $Z$ 微分及其混合导数。只需在 (I3') 后的加权证明中取所有外尾速率大于 $.97$，再用任意两个异组中心之距离至少为 $H$。由 (Y3) 的带矩逆，校正有相同界。各组乘子只依赖 $s$ 和内部数据，不随组平移而变，在 $s=1$ 为零，故为 $O(\epsilon)$。

展开校正后的能量，有三类项。

1. 各组自能之和不随 $Z$ 变化。
2. 各两组 $A,B$ 的源配对
$$
 \int M_A B_B-\tfrac14\int H_A T_B,\qquad
 M_A=(-\Delta+1)B_A,\quad H_A=(-\Delta+s)T_A.                         \tag{SC3}
$$
3. 还余两类误差。一类有 $O(e^{-1.3H})$ 界，连同上述微分。另一类含一个单组乘子和在其支集处的另一组尾，值和位置导数为 $O(\epsilon f(H))$。

为核对第三项，在未修正的乘积上，各单组磁方程精确，标量方程只在紧支乘子处改动，故 (J14) 的分部计算产生 (SC3) 加紧支的乘子乘另一组的 $T$。其余非线性项按 (HX2) 所用的三组或双平方估计。对校正的一次 Taylor 项，将乘积的梯度写为负的合并矩微分伴随作用于各组乘子，加上 $O(e^{-.94H})$ 残差。与校正配对，后一项已二次小。前一项可按精确矩约束换成乘子乘未校正场的矩误差，代价为校正平方。矩误差也只含对应支集上其他组的模亏。由 (I5') 的源分配及 (Y4) 的快源卷积，其他组模亏及空间导数在支集上至多 $Cf(H)$。各估计对 $Z$ 微分不变，因各单独组只有刚性平移。这证明分类，也避免用 $O(\epsilon e^{-.94H})$ 代替所需的锐界。

在 $s=1$，各 (SC3) 逐一为零，合并能量恰为各组自能之和，乘子项亦为零。因此第一类误差总和在减去端点值后改进为 $O(\epsilon e^{-1.3H})$，包括位置导数。对 (SC3) 作 (I5') 的源分配及卷积。各分配源在自身坐标下不随 $Z$ 变化，随 $s$ 及其导数有统一快尾。对距离 $r$ 的一对，其位置梯度为
$$
 -f(r) A(s) + e^{-\nu r} f(r) B(s),
$$
此处 $A,B$ 是归一化的两个精确向量，$A(1)=B(1)$，因为采用相同分配权，在端点 $T=2B_{\rm mag}$。如 (Y4)，归一化后对 $s$ 的导数有界，且 $A(s)=a_{ij}N^Z_{ij}+O(1/r)$，$a_{ij}$ 有共同正上下界，由单簇极限的正方向磁系数得到。故主项是 (SC2) 中相应一项，误差至多 $Cw(r)/r+C\epsilon e^{-\nu r}f(r)$。后者也是 $O(w(r)/r)$。又 $\epsilon f(H)=o(w(H))$，因 $\epsilon\to0,\ H\to\infty$。这就证明了对 $F_s^+$ 的 (SC2)。


##### 三　把负簇放回

分两种距离范围证明
$$
                             \nabla_Z(F_s-F_s^+)=o(w(H)).              \tag{SC4}
$$

**$H=O(D)$。** 加入负簇对任一正簇乘子和内部物理场的局部影响为 $O(e^{-a|p_i|})$，$a<1$ 可任取固定且充分近于一。确用 $F_s^+$ 的约束场和单独负簇场作乘积。其合并残差在权 $e^{a\langle x\rangle}$ 的固定阶范数下仍趋于零，矩误差和乘子分量取权 $e^{a\langle p_i\rangle}$。每项包含负簇外尾乘正组尾，或在一侧核盘含另一侧的尾，可先取外尾速率严格大于 $a$。为应用带矩逆，对每个盘心半径 $|p_i|$（含零）删去半径变量中它前后长度 $3R_0$ 的区间，即以从零到 $|x|$ 未被删去的长度乘 $a$ 作对数权，再在一维用单位尺度光滑化。这里 $R_0$ 是固定充分大的局部化半径。于是权与 $e^{a\langle x\rangle}$ 常数可比，在各 $2R_0$ 核盘内恒定，且对数斜率不超过 $a$。

对带背景规范的带矩线性化，同时以权共轭场和乘子空间，把约束写成对同权变量的约束。核盘内系数未变，在各矩微分的核上有正隙，见 (Y2)。盘外真空型实部损失至多 $a^2+o(1)$ 倍的场二范数平方，来自梯度共轭，第一阶项的额外损失在远外部可任意小。用平方和为一的截断分割，盘截断在矩支集为一，局部化误差为 $O(R_0^{-2})$ 倍二范数平方，故零矩空间仍强制。用紧支矩右逆解非齐次约束即得一般逆界，高阶由局部估计。权可先截断上界并取极限。非线性部分在小球收缩，乘子及场的加权校正有界，且与无权解一致。合并前后的正簇盘内，扣除负簇外相位，未修正乘积与正组也只相差该局部尾界。故所称局部估计成立。按 (Y6) 右端的位置导数表达式，$\nabla_Z(F_s-F_s^+)=O(e^{-aT})$。由 (SC1) 和 $H\le C_0 D$，取 $(1-a)(C_0+2)<\eta/2$ 即为 (SC4)。

**$H/D\to\infty$。** 现在不能在 $H$ 前损失固定指数。把中心与 $P$ 合成一组 $P_0$，额外点仍各自成组。合并前后乘子的差是 $O(e^{-.94H})$，而实际驻点的合并乘子全零，故单独各组的乘子有同一界，移动 $Z$ 时不变。故 (SC3) 直接适用，乘子误差、其他余项和位置导数均为 $O(e^{-1.3H})$。由于 $H\gg D$，这些已是 $o(w(H))$。在纯正号比较中仍将 $P$ 视为一组，额外各组相同，沿用第二节的误差界。

只须比较 $P_0$ 与 $P$ 的整组源。令 $d_0(x)$ 为到 $P_0$ 的最近距离。以 $\delta M,\delta H$ 表示两组相应源的差。由刚证的加权校正（这次只向 $P$ 加入原点负簇），规范不变量 $B,|P|^2$ 及其固定阶空间导数的差全域至多 $Ce^{-a|x|}$。确在外域还控制 $d\arg P-A$，仅在此处使用这一速度。真空区域中乘积加入的负场物理量本身满足此界，而带权校正按高阶估计逐点受控。在核盘外，源是模亏、磁场、物理速度和这些量的一阶导数的至少二次式，允许有真空附近光滑系数。由 (I3') 后的单组外域论证（带符号时同一真空线性化及乘积尾界），二组自身偏差至多 $Ce^{-a d_0(x)}$。故
$$
                |\delta M(x)|+|\delta H(x)|
                       \le C e^{-a|x|-a d_0(x)}.                      \tag{SC5}
$$
核盘处由第一因子即可。取 $\xi>1-a$ 充分小，$2\xi<\eta$，用 $|x|\le D+O(1)+d_0(x)$，得
$$
 \int (1+|x|)^{1/2}e^{|x|}(|\delta M|+|\delta H|)\le C e^{2\xi D}.
$$
与 $z$ 处单簇配对，对 $Z$ 求一次导数，只须在 (SC3) 中对该单簇的场求空间导数，其绝对值至多
$C e^{-|x-z|}/\sqrt{1+|x-z|}\le C f(|z|)e^{|x|}\sqrt{1+|x|}$。
因此总差至多 $C f(T)e^{2\xi D}=o(w(H))$，由 (SC1)。这证明 (SC4) 和 (SC2)，从而排除了所有额外正簇。全程没有用 $T$ 与 $D$ 上界可比的假设。

#### 给定接触图的存在性、指数与径向簇构型的分类

##### 一　两种接触长度

给定有限个点 $Y_i$，两种符号 $\sigma_i$，重数 $m_i\ge1$。假设同号间距至少 $b\in(0,1)$，异号间距至少一。取所有达到相应下界的边为 $E$，其长度微分为矩阵 $N$，记平移和转动的正交补为 $H$。令 $c_i=c_{B,m_i}$，$\delta_e=\sigma_i\sigma_j$，$R$ 取正解
$$
                   \epsilon R e^{(1-b)R}=1 .                           \tag{FG1}
$$
各簇置于 $p_i=R Y_i+h_i$，$h$ 在固定有界集内。令
$$
 \mathcal F(h)=\sum_e \delta_e a_e\exp(-(Nh)_e),\qquad
 a_e=c_i c_j
          \begin{cases}\sqrt b/4 & \delta_e=1,\\ 1 & \delta_e=-1 .
          \end{cases}                                                 \tag{FG2}
$$

**定理。** 若 $\mathcal F$ 在 $H$ 上有非退化临界点 $h_*$，则每个充分小的 $\epsilon>0$ 上有光滑有限能量驻点分支，各簇极限为所给符号的径向重核，位置为 $RY+h_*+o(1)$，能量为
$$
 E_s=\sum_i\gamma_{m_i}(s)+4\pi K_0(R)(\mathcal F(h_*)+o(1)).
$$
模规范指数为 $\operatorname{ind}_H D^2\mathcal F(h_*)+2\sum_i(m_i-1)$，核仅有刚体运动，模对称性局部唯一。反过来，给定径向极限的这种有界偏移驻点列，经刚体运动归到该切片后，每个偏移极限都必须是 $\mathcal F$ 的临界点。

证明中不能把 (HX2) 的余项直接用于尺度 $bR$。分别对两个符号作单号问题，每簇用 (OC6) 的位置和形状参数。选 $\max(b,0.9)< a<1$。单号内合并能量减去各簇单独能量之和是 $O_{C^2}(\epsilon e^{-a bR})$，并可多取一次形状微分。确按 (Y3) 调整权至比 $a$ 更快，至少有 $O(e^{-a bR})$ 界，含一次 $s$ 微分，而端点在全部这些参数上恒等抵消。形状全零时，各单簇是径向驻点，此时在单号组内有更精确的展开
$$
   \sum_i\gamma_{m_i}(s)+
    2\pi\sum_{i< j}\{c_i(s)c_j(s)K_0(r_{ij})
             -d_i(s)d_j(s)K_0(\sqrt s\,r_{ij})\}
                 +O_{C^2_p}(\epsilon e^{-1.2bR}).
$$
事实上 (HX2) 中消去形状之前的径向乘积证明及误差对 $s$ 一次微分仍有 $O(e^{-1.2bR})$ 界。各单簇和合并解由 (Y2) 光滑依赖，场与源的微分仍有快尾，Taylor 校正仍二次小。端点的每个主项配对恰为零，故余项也可提出 $\epsilon$。


再将两号合并。各单号乘子及其至多二阶位置、形状导数为 $O(\epsilon)$，按 (OC6) 有 $O_{C^2}(e^{-2aR}+\epsilon e^{-aR})=o(K_0(R))$ 的校正能量及乘子源余项，因为 $a>b$。异号主项来自 (I5')，合计 $O_{C^2}(K_0(R))$。形状零时等于
$-4\pi\sum_{\rm 异号} c_i c_j K_0(r_{ij})+o_{C^2_p}(K_0(R))$，
这里距离都是 $O(R)$，$\epsilon R\to0$。所有非空形状块仍有一致的负定界 $-\kappa\epsilon I$，其中 $\kappa>0$ 可依赖矩图和重数，形状球内唯一最大点的大小至多 $C(e^{-a bR}+K_0(R)/\epsilon)$。按 (OC6) 的 Schur 补计算，消去形状对值和位置至二阶导数的改变量是
$$
   O(\epsilon e^{-2a bR}+K_0(R)^2/\epsilon)+o(K_0(R))=o(K_0(R)).
$$
对位置二阶的代入，单号部分用刚保留的第三微分，异号部分用带形状的源系数连续性及 $o_{C^2}$ 界。

同号边若长为 $r=bR+O(1)$，其径向配对值及前两阶导数分别渐近于
$(-1)^j\pi c_i c_j\epsilon rK_0(r)$，$j=0,1,2$。确两系数差为 $O(\epsilon)$，质量差为 $\epsilon/2+O(\epsilon^2)$，可对质量积分。其余同号非接触项有严格指数余量，异号亦然。用 $r_e=R|Y_i-Y_j|+(Nh)_e+O_{C^2}(1/R)$ 及 (FG1)，遂得
$$
 \frac{\widehat E(RY+h)-\sum_i\gamma_{m_i}(s)}{4\pi K_0(R)}
          \longrightarrow \mathcal F(h)\quad\text{于局部 } C^2.          \tag{FG3}
$$
切片 $H$ 在有界偏移处对刚体运动仍横截。由平移、转动不变性，切片上的临界点是真临界点。非退化零点的稳定性和 (O7) 后的全场分解完成证明，必要性由 (FG3) 直接得出。

##### 二　只有一个独立平衡权时

若 $N$ 在 $H$ 上单射，且 $\ker N^T$ 在边空间中恰由一向量 $\tau$ 张成，$\delta_e\tau_e>0$ 对每边成立，则 (FG2) 在 $H$ 上恰有一个临界点，非退化，负指数恰为异号接触数。

确 $\tau$ 与长度向量 $NY$ 正交。因此
$$
      \sum_e \tau_e=(1-b)\sum_{\rm 同号}\tau_e>0 .
$$
临界点条件等价于有 $r>0$ 满足 $(Nh)_e=\log(a_e/|\tau_e|)-\log r$。右端与 $\tau$ 正交唯一决定 $\log r$，其后 $h$ 唯一。临界点处 Hessian 在边空间中即 $\mathrm{diag}(r\tau)$ 限制到 $\tau^\perp$。全一向量与该子空间关于此型正交并有严格正值，故限制不损失负方向且非退化。


##### 三　单个负簇的分类

将上节取为中心负簇与 $k\ge7$ 个正外簇的单位半径正多边形。同号接触是环边，异号接触是辐条。由 (O7) 中的长度微分，核恰为三个刚体运动，唯一平衡权可取环边 $1/b$、辐条 $-1$。故**任意给定的重数排列**均给出唯一有界偏移解，负指数为 $k+2\sum(m_i-1)$。结合 (B5')、(B7') 和 (SC2)，若负号只有一簇且所有簇极限均径向，则只要正簇数 $k\ge7$，上述构造已穷尽所有此类极限列。这里唯一性允许对外环标号作循环替换，并固定一个方向，随后模平移、旋转、规范理解。

作为具体分类，设 $n\ge6$，极限能量为 $\pi(n+2)$，且只考虑所有极限簇均为径向重核的情形。负簇只有一个，重数一。正簇数在六与 $n+1$ 之间。每个正簇重数和为 $n+1$ 的环形有序分拆，在模循环置换后恰给一支。六簇时因至少一重数大于一，$\overline c>c_0$，(HX4) 的极限在 $\rho\to\infty$ 非零，故只能是 (HX1)。七簇及以上由 (FG3) 处理。若连同配共轭的反射一并视作等价，则再识别反序。指数一律为
$$
                         2n+2-k .                                     \tag{FG4}
$$
特别在 $n=6$ 的上述范围只有七单核外环和带一个双核的六点外环两种，指数分别为七与八。没有在此假定或证明任意有界自对偶临界簇必径向。


##### 四　指数的计数和无径向假设的下界

在 $n\ge6$ 时设 $N_+=n+1$。固定 $6\le k\le N_+$，每个充分小的 $\epsilon>0$ 上，模平移、转动和规范，指数 $2n+2-k$ 的 (FG4) 分支数为
$$
 \frac1{N_+}\sum_{d\mid\gcd(N_+,k)}
                  \varphi(d)\binom{N_+/d}{k/d}.                        \tag{FG5}
$$
这里 $\varphi$ 是 Euler 函数。确在 $N_+$ 个循环位置选 $k$ 个切口，由连续切口的正间隔得到相同的环形分拆。一个阶为 $d$ 的旋转的不变切口集是长度为 $d$ 的轨道的并，故需 $d\mid k$，并有上式相应的二项式种选法。对旋转求不动点数之和，每个轨道贡献 $N_+$。有限种分拆可共用一小参数窗。不同分拆不可能沿趋零子列产生等价场，因每个有界直径且簇间距发散的极限分解逐簇由局部度读出。合计至少
$$
     \frac{2^{n+1}-\sum_{k=0}^5\binom{n+1}{k}}{n+1}
$$
个不同解。因而即使不假定全部临界簇径向，仍有这个随度指数增长的第一激发层下界。参数窗依赖于度。


下面不再对簇极限作径向假设。对任意 (I1') 的异号驻点列，沿 (B6') 所取子列，令 $\tau_e$ 为各边由 (Y5)、(I5′) 的实际归一化力给出的极限带符号权，同号为正。则真实场的负指数最终至少是
$$
    \sum_i \operatorname{ind} \mathcal H''(q_i)
                  +\operatorname{ind}\big(N^T\mathrm{diag}(\tau)N\big). \tag{FG6}
$$
$N$ 用各个有界组的极限边长微分，零权边可删。特别在第一激发层，正向取度时正簇数 $k$ 若至少七，第二项为 $k$，若等于六则为五。这给出不依赖簇内临界集分类的统一下界五。

**形状与位置。** 这里局部记号 $c$ 改指矩右端。取参考点 $p$ 的约束函数 $F_s(p,c)$，在各实际驻点的相应参数处先说明
$$
 \begin{split}
 \frac{\partial_p^2 F_s}{f(D)}
             &\longrightarrow N^T\mathrm{diag}(\tau)N,\qquad
 \partial_p\partial_c F_s=O(f(D)),\\
 \epsilon^{-1}\partial_c^2 F_s&\longrightarrow
               \bigoplus_i D_{c_i}^2(\mathcal H\circ q_i).              \tag{FG7}
 \end{split}
$$
最后的 $q_i$ 在右端指单簇矩图。上式包含冗余的平移坐标，取负子空间时会自然去掉。

单号内先把各簇独立求解后相乘，作 (SC3) 的两两配对。这里每组仅含一个簇，故每个源依赖自身矩值而与相对位置无关。未配对的余项为 $O(\epsilon e^{-1.3\ell}+\epsilon f(\ell))$，前项由临界减值，后项为乘子误差。对位置及形状至多二阶仍成立。确各簇及其矩微分有 (Y4) 的快源性质，位置微分只作平移，源卷积二阶导数在远处用 (I5') 的分部积分。带矩校正与 Taylor 二次项的估计在微分后仍成立。乘子及其形状微分在端点全为零，故其紧支项保留 $\epsilon$。余项是 $o(w(\ell))$。


在合并两个符号时用更精确的恒等抵消。按 (Y2) 的符号约定，写组内 $\Lambda_A=\sum\lambda_l\psi_l$，则 $H_A=2|DP_A|^2+sT_A^2+4\Lambda_A |P_A|^2$。由 (J14) 计算，乘积能量相对于 (SC3) 多出的乘子项是
$$
        \sum_{A\ne B}\int\Lambda_A |P_A|^2 T_B .
$$
校正的一次 Taylor 项中，负矩微分乘乘子与校正的配对恰为 $\lambda\cdot(C(U^b)-c)+O(e^{-1.84D})$，$U^b$ 为乘积。这给出同一积分的负值，因只有两组。故仅余 $O(e^{-1.3D})$，包括矩及位置总共至多二阶导数。这里合并乘积的残差取扣除矩乘子后的残差，由 (I3') 后的估计，一切微分后仍为 $O(e^{-.92D})$。以上消去避免将乘子本身的小量界误用于其形状导数。

同号配对的距离 Hessian 在归一化后由 (SC3) 后的两个相等端点系数给出。具体，对距离 $\rho$ 的一对，磁项的 Hessian 除以 $f(\rho)$ 为
$$
   a_{ij}N_{ij}N_{ij}^T+O(1/\rho),\qquad
   a_{ij}=2\pi\sqrt{\pi/2}\,c_{B_i}(e,s)c_{B_j}(-e,s).
$$
标量项除以 $-e^{-\nu\rho}f(\rho)$ 的矩阵在临界端与之完全相等，且两个归一化矩阵的 $s$ 导数有界。由 (Y4) 对二阶核导数的同一卷积证明，方向导数另带距离倒数。故其和为 $w(\rho)$ 乘上述矩阵加 $O(\epsilon e^{-\nu\rho}f(\rho))$。带矩微分的交叉项及纯矩项以同一减值给 $O(w(\rho))$。


异号配对的两项符号均负。随动源及其位置导数至二阶趋于单簇源及零，矩导数有界，见 (I5')。故每条异号边的位置 Hessian 为
$-b_{ij} f(\rho)N_{ij}N_{ij}^T+o(f(\rho))$，其中 $b_{ij}$ 取 (B4') 的正系数。确第二径向导数与负的一阶径向导数之比为 $\sqrt s+O(1/\rho)$ 或 $1+O(1/\rho)$，都趋一；系数的位置微分趋零。其余二阶导数均为 $O(f(\rho))$。结合单簇能量展开、(B1') 和 $f(D)=o(\epsilon)$ 得 (FG7)。这里 (B6') 中权取 (Y5)、(I5') 的实际系数，指数可忽略的边任取有界正系数不影响极限。

把位置和矩方向分别除以 $\sqrt{f(D)}$ 及 $\sqrt{\epsilon}$，所得 Hessian 趋于两块直和，因交叉块趋零。原场驻定，参数负定子空间的场微分必单射且保持负定，故得 (FG6)。一个负簇时由 (B7') 及 (SC2)，位置极限型模掉平移后恰为 (O7) 的正倍数。当 $k=6$ 时 $b=1$，常数径向块为零，零均值块仍有五个负方向。故得所称下界。由取违例子列可知，在每个固定度数上，存在 $\epsilon_*>0,\eta>0$，使 $0<\epsilon<\epsilon_*$ 且 $|E_s-\pi(|n|+2)|<\eta$ 的每个驻点，模规范负指数至少五。


##### 五　临界六边形的能量差与半径常数项

在 (FG2) 的单平衡权情形，临界值为 $r\sum\tau_e>0$。六边形情形则 (HX3) 在参数根处为零，不能以 $K_0(R)$ 作非零首项。记
$$
                 P_*(\rho)=6(U(\rho)-V(\rho)).
$$
当 $\overline c>c_0$，(HX1) 分支有
$$
 E_s-\sum_{i=0}^6\gamma_{m_i}(s)
      = 2\pi\nu K_0(R)\{P_*'(\rho_*)+o(1)\}>0.                         \tag{FG8}
$$
确将横向解上的左边除以 $2\pi K_0(R)$ 记为 $P_s(\rho)$。由 (HX3) 及横向消元在 $\rho_*$ 的邻域 $P_s\to P_*$ 于 $C^1$。在真实驻点上严格有 $P_s=\nu (K_0(R)/K_1(R))\partial_\rho P_s$，从而得证。

为将此式写成仅含耦合的直接渐近，以下给出实际矩半径的常数项。令 $s=(1+\nu)^2$，对每一条接触边 $e=ij$，记
$$
 \begin{split}
 l_e&=(Nh_*)_e,\quad u_e=|h_{*,i}-h_{*,j}|^2-l_e^2,\quad h_{*,0}=0,\\
 C_e&=c_i c_j,\quad C'_e=\left.\partial_\nu(c_i(s)c_j(s))\right|_0,\qquad
 D'_e=\left.\partial_\nu(d_i(s)d_j(s))\right|_0,\qquad
 t_e=(u_e+l_e)/(2\rho).
 \end{split}
$$
令 $\delta_e$ 如 (FG2)，并置
$$
      Z(\rho)=\sum_e e^{-l_e}
       \{\delta_e(C'_e-C_e t_e)
          -e^{-\rho}[D'_e-C_e(t_e+l_e+1/2)]\}.
$$


则有
$$
              R=\rho_*/\nu+1-Z(\rho_*)/P_*'(\rho_*)+o(1).              \tag{FG9}
$$
确在固定紧 $\rho$ 区间和有界 $h$ 上，将上述 $l_e,u_e,t_e$ 先按 $h$ 定义。由长度展开 $r=R+l_e+u_e/(2R)+O(R^{-2})$ 和 (HX4) 中的对数导数积分，有
$$
 \begin{split}
 K_0(r)/K_0(R)&=e^{-l_e}(1-\nu t_e+O(\nu^2)),\\
 K_0((1+\nu)r)/K_0(R)
  &=e^{-\rho-l_e}\{1-\nu(t_e+l_e+1/2)+O(\nu^2)\}.
 \end{split}
$$
展开对 $h$ 一阶导数亦成立，由相同核的对数导数直接微分验证。故真实横向根为 $h_*+O(\nu)$，用 (HX3) 在 $h_*$ 的驻性，其代入对值影响为 $O(\nu^2)$。由 (HX2) 得 $P_s=P_*+\nu Z+o(\nu)$。代入 (FG8) 证明中的精确标量等式，先得 $\rho-\rho_*=O(\nu)$，再取一次 Taylor 展开即得 (FG9)。因此 (FG8) 右端可用
$$
 2\pi\sqrt{\frac{\pi}{2\rho_*}}P_*'(\rho_*)\,
 \nu^{3/2}\exp\!\left[-\frac{\rho_*}{\nu}-1+
                                  \frac{Z(\rho_*)}{P_*'(\rho_*)}\right]
$$
作等价量。这种超出耦合常规幂次的差额是在扣除各个真实单簇能量之后出现的。


##### 六　异号解的最低总能级

不固定总度数时，还可确定一个统一的首个异号能级。这里只需两色平衡的凸包初等下界，附录中进一步的小点数分类不参与此推论。具体而言，对任何有界能量驻点列，若 (I1') 极限有两号，则
$$
                          N\ge8 .                                      \tag{FG10}
$$
在 (B6') 中取一个有非零权的极限连通分量。由两色平衡附录的角点与边界弦结论，凸包有至少六个角点及至少一个严格内点。这里 $N$ 是总重数。连通分量点数 $N_{\rm a}$ 满足 $7\le N_{\rm a}\le N$。若 $N\le7$，只能有六个角点及一个内点，七个重数全为一，无其他簇。由该附录的单内点结论，这七点是六轮缘和异号单中心。因此 $|n|=5$，结合 (B5′)、(B7′) 已由 (HX4)–(HX5) 排除。反过来，(O1) 取 $k=7$ 即实现 $N=8$，所以此界精确。

因此，对任意预给的 $\eta>0$，在充分小的严格右邻域内，能量至多 $8\pi-\eta$ 的所有全平面有限能驻点（度数不限）必一致接近单一同号临界簇或真空，接近按 (I1') 的全局一阶规范意义。确违例列必能抽取 (I1') 的分解，异号被上式排除，绝对度至少二的同号分裂由 (Y1) 排除，一度时由总重数和一度模平移唯一性直接得到结论。故此处还可取一致的紧模参数范围，因为只剩有限多种度数而其临界集模平移紧。

#### 两色平衡的凸包与小点数分类

在平面上取有限个两色点。同色距离至少为 $b$，异色距离至少为一，$0< b\le1$。每条活跃边取严格正的权，两端沿连线受到大小为此权、方向相反的力。同色边长 $b$ 并排斥，异色边长一并吸引。不要求所有达到距离下界的点对都活跃。设至少有一条活跃边，每个点上力平衡。删去所有孤立点，记剩余点数为 $N$，凸包角点数为 $h$，严格内点数为 $m$，边界上在线段内部的点不计入 $h$ 和 $m$。令
$$
 \beta=2\arcsin(b/2),\qquad \alpha=\arccos(b/2)=(\pi-\beta)/2 .
$$

**定理。** 凸包有内点，并且
$$
 h\ge \left\lceil\frac{2\pi}{\beta}\right\rceil\ge6,\qquad m\ge1.
$$
在 $m=1$ 时，全部点恰为一个中心和以它为心的单位圆上的同色正 $h$ 边形，中心与外圈异色，$b=2\sin(\pi/h)$。活跃边恰为各边和全部辐条，边权只差一个整体正因子。除此之外，$m\ge3$，且若全部严格内点同色，则 $N\ge3h\ge18$。两色各至少两点时 $N\ge12$，且十二点可达。因此 $N\le11$ 时恰有 $7\le N\le11$ 对应的单中心正 $(N-1)$ 边形。

##### 一　角点的三条力和内点

在任何一点，指向活跃邻点的射线互不相同。若两射线重合，邻点或者相同，或者异色却距离 $1-b<1$。故点组不能共线，否则端点无法平衡。在凸包角点 $v$ 处，所有射线落在开角小于 $\pi$ 的扇形内。把同色与异色邻点的正权单位方向向量分别求和，两者相等且非零。依角度排序的邻点颜色至少改变两次，否则两个正锥不能有共同的非零向量。

两邻点异色时，射线长度一条为 $b$、另一条为一，第三边至少为一，夹角至少为 $\alpha$。两邻点同色时，射线长度相等，夹角至少为 $\beta$。因 $2\alpha+\beta=\pi$ 且 $\alpha\ge\beta$，恰有三条射线，两侧邻点同色，中间邻点为另一色。角点内角至少 $2\alpha$，故外转角至多 $\beta$，累加得 $h$ 的下界。

**边界弦的长度。** 从给定点组中任选两个不同的边界点，沿凸包边界把途中的点组成员依次列出，起讫点也可在平直边上。取内部总转角较小的一条弧，其总转角 $T$ 至多为 $\pi$，不计起讫处转角。把每段投影到首末两段方向的角平分线上，各段有向夹角依次为 $\theta_1=T/2\ge\cdots\ge\theta_l=-T/2$，其中相邻之差至多为 $\beta$。弦长 $a$ 满足
$$
 a\ge b\sum_{j=1}^l\cos\theta_j
     \ge 2\sin\frac{T+\beta}{2}.
$$
确由
$$
 \sin\theta_j-\sin\theta_{j+1}
 =\tan\frac{\theta_j-\theta_{j+1}}2
       (\cos\theta_j+\cos\theta_{j+1})
 \le \tan(\beta/2)(\cos\theta_j+\cos\theta_{j+1})
$$
求和并代入 $b=2\sin(\beta/2)$ 即得。若弦长至多一，则由 $0< T+\beta\le4\pi/3$ 知 $T+\beta\le\pi/3$。此时每段之间的点积严格正，弦方向与首段的夹角至多 $T$。若弧中还有点，它到两端的距离都严格小于弦长。弦为同色活跃边时这违反距离下界，为异色活跃边时该点至少与一个端点异色，同样矛盾。

因此每条边界点间的活跃边只连边界循环顺序相邻的两点。角点的中间射线与两条凸包边的夹角都至少为 $\alpha$，故其中间邻点必严格在内。特别 $m\ge1$。

##### 二　内点同色或仅有两个内点时的边界

暂设严格内点全部同色，或恰有两个异色内点。若全部同色，角点两侧的邻点不能有任何一个在内部，因为中间邻点已经在内部，且与两侧邻点均异色。于是角点两侧各有活跃边界边。平直边上的点沿法向平衡，故不能连向任何内点，只能沿边界两侧各有一条活跃边。整个边界成为活跃圈。

若只有两个异色内点，也能得到相同结论。每个边界点至少有一个边界邻点。确实角点有三条射线，平直边上的点仅靠指向严格内点的力至多有两条，要平衡须射线反向或重合，均不可能。若某一对循环相邻的边界点之间没有活跃边，其两端各仅有一条沿边界的活跃边。投影到各自已有的那条活跃边界边的内法向可知，两端都必须连接两个严格内点，且两个内点异色。

这两个端点不可能在同一条支撑线上。为见此，取异色内点 $q=(0,0),r=(d,0)$，$d\ge1$。同时连向两者的点的两距离为 $(b,1)$ 或 $(1,b)$，横坐标只能为
$$
 \frac{d^2\pm(1-b^2)}{2d}\in(0,d).
$$
两种选择的纵坐标绝对值相同。同半平面中的两个不同的此类点必为异色，距离却至多为 $(1-b^2)/d<1$。而在异侧的两点连线段穿过内线段 $qr$。纵坐标为零时点本身已在内部。故缺边不可能，整个边界为活跃圈。每个角点恰有一条指向内点的活跃边，另外两条为边界边。

**边界上每一点的两个边界邻点同色。** 对角点已有证明。平直边上的点若无向内活跃边，由水平平衡即得。否则需要两个异色内点的力在法向上相消。若两个边界邻点异色，将四条射线在半平面内按角度排序，颜色改变次数为奇数。仅一次改变时，两色正向量和的方向分离，不能相等。故有三次改变，需 $3\alpha\le\pi$，即 $b=1$ 且三个角均为 $\pi/3$。

在此例外情形，以该平直边界点为原点，边界线为横轴，两个内点为 $(\pm1/2,\sqrt3/2)$。所在凸包边的两端角点必须各自距其中某个内点为一，故它们只能是 $(-1,0)$ 和 $(1,0)$。两者的中间邻点分别为左右两个内点。原点是两端共同的边界邻点，理应与两个异色内点同时异色，矛盾。于是边界的循环颜色只可能全部相同或严格交替。

##### 三　内点数与取等分类

若边界颜色交替，所有边界边长一。每个角点的中间邻点与它自身同色，距离 $b$，因而也是最近内点。按这条活跃边给角点分配内点。若凸包循环相邻的两个角点分配到同一个内点，它们的距离严格小于 $2b$，因为共同内点在支撑线内侧。因此两角点之间不能有平直点，因而颜色不同。这与两者都和所分配的内点同色矛盾。故每两个相邻角点都必须分配给不同内点。若只有两个异色内点，这要求标签沿凸包严格交替。两内点的垂直平分线穿过凸包内部，只在边界的两个点相交。由最近性，即使平分线上的角点任意归属，标签沿凸包也至多改变两次，与 $h\ge6$ 矛盾。

若交替边界的全部内点同色，所有角点也同色，因此相邻角点之间至少有一个平直点，各凸包边长至少为二。只对角点应用第一节的弦长估计，首式的 $b$ 以二替代，故任意两角点距离至少为 $4\sin((T+\beta)/2)/b\ge2$，非相邻角点时严格大于二。又相邻角点不能分给同一内点，故角点所分配到的内点互不相同。这给 $m\ge h$ 及 $N\ge3h\ge18$。这个界确可达。取 $b=1$，在同心同向的半径一和二的正六边形上各取六个红顶点，在外六边形每边中点取一个蓝点。沿内六边形各边、阈值为一的六条径向红边及外六边形的各半边均施单位力。各点在单位三角格上，距离合格。内顶点上两条内边的排斥合力径向朝外，外顶点上两条半边的吸引合力径向朝内，均恰好抵消径向边的单位排斥。蓝点的两力相反。

再设边界同色。若 $m=1$，所有角点都距唯一内点一且与其异色。边界不能还有平直点，否则它在一条圆弦内部，距中心小于一且与其异色。边界边长都为 $b$，中心在凸包内部，故依次的圆心角均为 $\beta$，得到正 $h$ 边形。平衡的切向分量迫使相邻边权相等，设其值为 $a>0$，则径向分量给各辐条的权为 $ba$。反过来这些权使每一点平衡，包括中心。距离下界也都满足。

若只有两个异色内点，所有角点只能连接其中与边界异色的那个。仍由圆弦论证知没有平直点，另一内点至多有一个活跃邻点，矛盾。若 $m\ge2$ 且所有内点同色，则都与边界异色。平直点无向内的活跃边，每个角点分配给所连内点，平直点则任意分给最近内点。每个内点分配给自己。对点 $x$ 记分配结果为 $V_x$。每个点均分给最近内点，故
$$
 (x-y)\cdot(V_x-V_y)\ge0 .
$$
这是将两个最近点距离平方不等式相加所得。异色活跃边端点分配相同。将各点的平衡方程与 $V_x$ 作内积再求和，所有同色活跃边的上式必须取等。特别，两个不同内点之间不能有活跃边。因已去掉孤立点，所有内点都必须有边界邻点。因此活跃边界圈上有分配不同的相邻两点，取等使其同时位于它们对应的两个内点的垂直平分线上。该直线穿过凸包内部，不可能包含一条边界边，矛盾。

最后，当 $m\ge3$ 且 $N\le9$，只可能 $h=6,\ m=3$ 而无平直点。此时 $\beta=\pi/3$，$b=1$，各角点内角恰为 $2\pi/3$，三条射线夹角依次都是 $\pi/3$。两侧射线沿边界，故六边形各边长至少一，若有一条边长大于一，则其两端沿该边长一处必有平直点。于是凸包为单位正六边形，中间射线全都到达同一个中心。六个单位正三角形覆盖凸包，每个三角形内除三顶点外的点都与某顶点距离小于一。不能再放另外两个内点。故 $N\le9$ 的分类成立。

##### 四　改变中间邻点的角度代价

以下先假定边界没有平直点。角点 $v$ 的中间邻点记为 $Q_v$。从 $v$ 的每条凸包边向内转到 $vQ_v$ 所成的角记为 $\alpha+\delta$，分别记录左右两侧。由第一节的角度约束，
$$
 0\le\delta\le\beta,\qquad \sum_{\text{各角点两侧}}\delta=h\beta-2\pi .
$$
若某一边 $vw$ 活跃而 $Q_v\ne Q_w$，则该边两侧的角度余量之和满足
$$
                         \delta_v+\delta_w\ge\beta .
$$
确以 $a=|v-w|$，则 $|v-Q_v|=|w-Q_w|=c$。同色边有 $(a,c)=(b,1)$，异色边有 $(a,c)=(1,b)$。设 $z=(\delta_v+\delta_w)/2<\beta/2$。在以 $vw$ 为横轴的坐标中，
$$
 |Q_v-Q_w|^2=a^2+4c^2\cos^2(\alpha+z)
  -4ac\cos(\alpha+z)\cos((\delta_v-\delta_w)/2).
$$
同色边右侧在 $|\delta_v-\delta_w|=2z$ 处最大，其值为 $4\sin^2 z< b^2$，因一端角度余量为零时只转动另一端的单位线段，初始两个中间邻点重合。异色边的两中间邻点异色，而 $c\cos(\alpha+z)< a\cos z$，故右侧严格小于一。两者都矛盾。

称不活跃的凸包边为缺边。缺边 $vw$ 两端靠向该边的侧射线必指向严格内点，因而各自对支撑线成正角 $\phi$，且 $\phi\le\delta$。若两个中间邻点相同，三角形 $vwQ_v$ 在 $v,w$ 两角均严格大于 $\alpha$，顶角小于 $\beta$。当两腰均为一时底边小于 $b$，均为 $b$ 时小于 $b^2$，当两腰分别为 $1,b$ 时底边平方小于 $1+b^2-2b\cos\beta\le1$ 而两端异色，均矛盾。又侧射线所指内点到缺边支撑线的距离至多 $\sin\phi<\sin\beta$，因为中间射线与另一侧边界的夹角至少为 $\alpha$ 且角点内角严格小于 $\pi$。中间邻点到此支撑线的距离至少 $b\sin\alpha=\sin\beta$。故同一内点不能在缺边一端为侧邻点而在另一端为中间邻点。

##### 五　三个严格内点与十点分类

**命题。** 若 $m=3$ 且无平直点，则 $h\ge9$。

只需排除 $h\le8$，此时 $h\beta-2\pi\le2\beta$。内点全同色已经排除，故记它们为蓝点 $q$、红点 $r,s$。若没有缺边，外圈颜色必全同或交替。交替时每条边都改变中间邻点，角度总量不够。若全红，中间邻点全为 $q$，则 $r$ 至多连向 $s,q$，一条力不能平衡，两条力若平衡必同一射线，亦不可能。若全蓝，$q$ 只能连向 $r,s$，故同时连向两者并为它们的中点，$|r-s|=2$。外圈必同时用到 $r,s$，否则其中一个至多连向 $q$。在改变中间邻点的边 $vw$ 两端，角度余量之和必须恰为 $\beta$，因为沿外圈至少改变两次。代入上一节距离公式得 $|r-s|=b$，矛盾。

若有缺边，两端都连向至少两个异色内点，故必都连向 $q$。任何一端若连接全部三个内点，就会和另一端共用同一对异色内点，违反第二节的交点计算。由上一节，$q$ 在两端只能均为朝向缺边的侧邻点，两个中间邻点分别为 $r,s$。不同缺边不共端点，否则 $q$ 在同一点占用两条射线。至多有两条缺边，因为同时连向 $q,r$ 的边界点至多两个，连向 $q,s$ 的也至多两个，见第二节的交点计算。

缺边占用严格正的角度余量，故所有活跃凸包边合计至多有一次中间邻点的改变。沿任一段连续的活跃凸包边，两端角点的中间邻点都是红色，因此中间邻点从未取蓝色。该段每条边两端必均为蓝色，因为边的另一端必与本端的中间邻点异色。故全部角点都是蓝色。

若仅有一条缺边，则 $q$ 的全部活跃边界邻点就是该缺边两端，另可连向 $r,s$。两端给它朝内的排斥，$r,s$ 到缺边支撑线的距离都严格大于 $q$，对它的吸引也朝内。不能平衡。

若有两条缺边，四个端点均在以 $q$ 为心的半径 $b$ 圆上。由于 $q$ 严格在内，绕 $q$ 看角点的循环次序就是边界次序。两条缺边各自所对的角为 $\pi-\phi_v-\phi_w$，在这两段之外的另两个角间隔均至少为 $\pi/3$，由四端点间距至少为 $b$ 得到。所以
$$
  2\pi/3\le\sum_{\text{缺边两端}}\phi
        \le h\beta-2\pi\le2\beta\le2\pi/3 .
$$
全取等，$h=8,\ b=1$，活跃凸包边没有中间邻点改变。每段连续活跃凸包边上的角点均在同一红色中间邻点 $p$ 的单位圆上，各步圆心角 $\pi/3$。段的两端 $v,w$ 还与 $q$ 距离为一，因 $|p-q|\ge1$，它们在 $p$ 处所对的短弧角至多 $2\pi/3$。此段必须走长弧。确若走短弧且有中间角点，它到 $q$ 的距离小于一。若走短弧且只有一条边，则 $q$ 和 $p$ 在该弦异侧，违反两者都在凸包内部。故每段至少走四步，有五个角点。两段不共端点，不能只有八个角点。命题得证。

因此 $N=10$ 也只有单中心正九边形。确当 $m\ge3$ 时，$h=7$ 要求 $m=3$ 且无平直点，已经排除。$h=6$ 至多有一个平直点。这时各边方向依次转过 $\pi/3$，每条无平直点的边长为一。若恰有一条边带平直点，则该边长大于一，其余五条边长为一，不能闭合。若无平直点，用第三节末尾的正六边形论证即可。

##### 六　七个角点和四个严格内点

本节排除 $h=7,\ m=4$ 而无平直点。此时 $2\pi/7\le\beta\le\pi/3$，角度余量 $7\beta-2\pi\le\beta$。若没有缺边，中间邻点绕一周不可能恰好改变一次，因而不变。于是七角点共用单位圆心，相邻圆心角为 $\beta=2\pi/7$。不能再放内点。确圆内任一点若距圆心至少 $b$，取角距离至多 $\pi/7$ 的一个顶点，则其距离平方至多
$$
 \max_{b\le t\le1}(1+t^2-2t\cos(\pi/7))< b^2 .
$$
这由凸性只核两端即可。故至少有一条缺边。缺边需正角度余量，故每条活跃凸包边两端的中间邻点相同。沿凸包以缺边分段，同一段的中间邻点记作该段的中心，跨过缺边中心必改变。允许一段只有一个角点。段数 $g$ 等于缺边数，且 $g\ge2$。每段若至少有两个角点，则本段角点都同色，和中心异色，并按中心的单位圆连续走步长 $\beta$ 的圆弧。

**平面性给出的次数界。** 活跃线段内部没有点，且不交叉。确有内点位于一条活跃线段上时，到至少一端的距离小于其颜色下界。若两边交叉，选择将第一边端点与第二边端点配成两对，使新两对的距离下界之和至少为原两边长之和。两边均为异色边时选两个异色对，均为同色时任配，只有一条同色边时两种新对各有一个。通过交点的严格三角不等式给出矛盾。线段重叠同样由内部无点排除。

沿凸包循环记录各角点连接的内点，从靠前一边的射线到靠后一边的射线依序记下，将相继相同的符号合并，包括首尾。所得循环序列不能含有两个不同内点的交替子列 $A,B,A,B$。事实上在各角点截去互不相交的极小邻域，指向内点的线段在新边界上给出互异端点。若交替，则两条以 $A,B$ 为折点的折线连接交错的边界端点，必相交。这个论证也覆盖同一角点的多条射线。

有 $p\ge2$ 个不同符号、不相邻重复、不交替的循环序列长度至多 $2p-2$。若有重复符号 $A$，切成相邻两次 $A$ 之间的各段内部，均非空，各段用到的其他符号集合互不相交。若一段有 $t$ 种符号，则长度至多 $2t-1$，由对更少符号的循环结论再允许首尾重复一次即得，$t=1$ 时直接成立。加回各个 $A$ 后即得归纳。无重复时结论直接。这里 $p\le4$。本题的序列在每一段贡献中心一次，每一缺边两端朝向缺边的侧邻点贡献一或两次。第四节的高度比较保证侧邻点与缺边两端的中心都不同。故
$$
                             2g\le 2p-2\le6 .
$$

**同一侧邻点的限制。** 若一段两端朝向缺边的侧邻点为同一内点 $X$，本段至少有五个角点。确单点段的两条侧射线不同，故可设本段沿中心 $C$ 的单位圆走弧。两端到 $X$ 的距离均为 $b$，$|X-C|\ge1$。按余弦定理，每端向量与 $CX$ 的夹角至多 $\beta$，于是两端短弧角至多为 $2\beta$，短弧正对 $X$。短弧内部的点到 $X$ 距离小于 $b$，而若直接连两端为凸包边，则 $X,C$ 落在边的异侧。因此本段所走圆弧长至少 $2\pi-2\beta$，至少四步。

若 $g=3$，每条缺边都只能有一个共同侧邻点。因此三段中心两两不同且同色，所有侧邻点只能是剩下的第四个内点，每段至少五点，矛盾。

若 $g=2$，两段中心分别为 $C,D$，两缺边的所有侧邻点只能用剩下的 $X,Y$。若 $C,D$ 异色，则每段的两个侧邻点由颜色唯一确定，仍是矛盾。因此两中心同色。若有单点段，另一段在同一单位圆上走五步，其两端弦长为 $2\sin((2\pi-5\beta)/2)\le2\sin\beta$。但在单点段的角点，这两个端点分别沿两侧凸包边，距离均至少为 $b$，夹角严格大于 $2\alpha$，因为两条缺边都留有正角度余量。故两端距离严格大于 $2b\sin\alpha=2\sin\beta$，矛盾。

剩下两段均至少有两个角点，所有角点与所用侧邻点都同色。较短段只有二或三个角点，两端的侧邻点必须不同，记为 $X,Y$。以该段中心 $C$ 为原点，从 $CX$ 经本段到 $CY$ 的圆周角等于本段各步角之和加上两端各一个 $(0,\beta]$ 中的角。设首端为 $v$，其次为 $w$，取逆时针方向。因 $vC$ 在 $vX,vw$ 两射线之间，$X,w$ 分处直线 $Cv$ 两侧，所以 $CX$ 在 $Cv$ 的顺时针一侧，末端同理反向。角上界由 $|CX|,|CY|\ge1$ 及侧射线长度 $b$ 得到。故此总角在 $(\beta,4\beta]$ 中，而 $4\beta<2\pi-\beta$。于是 $|X-Y|>b$，两者间无活跃边。

若两条缺边各自两端的侧邻点都不同，上一循环序列在去掉两中心后不能为 $X,Y,X,Y$，只可能两段各自两端侧邻点相同，与短段矛盾。若只有一条缺边的两侧邻点相同，则另一条缺边有一个侧邻点只服务于该缺边的一个端点。若两条缺边的两侧邻点分别相同，则短段保证所用的是不同内点，每个只服务于一条缺边。因此总能找到一个侧邻点，其所有边界邻点都在同一条缺边上。它受到这些端点向内的排斥，若另有力则只能是来自 $C,D$ 的吸引。两中心距该支撑线都更深，故内法向不平衡。七角点四内点的情形至此全部排除。

##### 七　十一点的其余情形与达到下界的例子

只剩 $m=3,\ h=7$ 带一个平直点的情形，以及 $h=6$ 的情形。先讨论前者，沿用第五节的内点 $q$ 蓝、$r,s$ 红，平直点记为 $x$。

**平直点两侧必须都是活跃边。** 否则取一条相邻的缺边 $xv$。角点 $v$ 至少连向两个异色内点。$x$ 沿法向平衡也要连向两个异色内点。两端都不能连到全部三个内点，否则两端同时连向同一对异色内点，违反第二节的交点计算。仅靠最多两条指向严格内点的射线不能平衡，故两端各有一条边界力和两条内点力，各有三条射线、两次颜色改变。对 $x$，这个角度断言也由三条射线落在开角严格小于 $\pi$ 的扇形内得到，因为只用了一侧边界力。于是全边界八个点均有三条射线。仍可使用第四节的角度记账，总角度余量为 $8\beta-2\pi\le2\beta$，其中 $x$ 一点贡献 $\beta$。

说明将第五节的缺边论证用于 $x$ 所需的端点调整。缺边沿边界循环的每个缺失小段计，任一缺边两端各用且只用两个异色内点，均含 $q$。对于 $x$ 朝向缺边的侧射线，允许 $\phi_x=\beta$，故其高度至多 $\sin\beta$。但在另一个端点即真角点，中间射线与缺边的角严格在 $(\alpha,\pi-\alpha)$，高度严格大于 $\sin\beta$。反向比较仍有真角点侧射线高度严格小于 $\sin\beta$。共同中间邻点的三角形排除也不变。因此 $q$ 仍须为每条缺边两端的侧邻点，而 $r,s$ 分别为两端中间邻点。

至多两条缺边，且不共端点。按第五节同样的角度代价，每段两端中间邻点都是红色，段内中间邻点至多改变一次，故边界全蓝。一条缺边时 $q$ 内法向不平衡。两条缺边时四端点圆周角计数仍迫使 $b=1$ 且 $\sum\phi=8\beta-2\pi$。此时 $x$ 的全部角度余量皆用于朝缺边的侧射线，故 $\phi_x=\beta$。这条缺边两端到 $q$ 距离相等，故另一端也有 $\phi=\beta$，与真角点处严格小于 $\beta$ 矛盾。这证明 $x$ 两侧均活跃。

**沿其余六条角点间的凸包边计数。** 当这六条边都活跃时，沿它们七个角点的中间邻点至多改变一次。又各内部角点的前后邻点同色，所以七角点全同色或交替。交替须改变六次，不可能。若中间邻点不变，则七角点在一个单位圆上走六步，首末弦长至多 $b$，却要容纳 $x$，矛盾。若恰改变一次，则 $b=1$，这次改变耗尽全部角点余量。两个不同的中间邻点皆红，故为 $r,s$，七个角点只能全蓝。端点处两侧邻点同色，故 $x$ 也为蓝色。以 $x$ 为原点，两相邻角点为 $(\pm1,0)$，中间邻点分别为 $(\pm1/2,\sqrt3/2)$，因两端在靠近 $x$ 的一侧都没有角度余量。于是不存在供 $q$ 连接 $x$ 的位置，半径一的上半圆已有四点将其分成三段 $\pi/3$ 的弧。$q$ 至多连向 $r,s$，这两点间距为一，不可能使 $q$ 在中点距两者均为一。仍矛盾。

若六条边中有缺边，所有活跃的角点间边都没有中间邻点变化。每一缺边两端的侧邻点均为 $q$，中间邻点分别为 $r,s$。沿七角点的链，以缺边分段，各段包括单点段都各用一个红色中间邻点。因此 $x$ 为蓝色。若有两条缺边，链首末角点的中间邻点相同，记为 $p$。若其中一个端点红色，它到 $p$ 的距离为 $b$，到 $x$ 的距离为一。蓝色端点这两个距离分别为一和 $b$。故只要有红色端点，首末间距就至少为经 $p$ 的折线长度，违反严格三角不等式。两端都蓝时，$x$ 位于以 $p$ 为心的一条单位圆弦内部，亦不可能。

剩一条缺边时，两段中的非单点段全为蓝色。若另有单点段，该点同时连向 $x$ 和 $q$，两条侧射线夹角至少 $2\alpha$，故 $|x-q|\ge2b\sin\alpha>1$。此时 $x$ 无法从内点得到相消的法向力，只能有边界力，因而两侧邻点同色，也均为蓝色。故总可设七角点及 $x$ 都是蓝色。

此时 $x$ 仍不能连接 $q$。确若连接，则还须连向一个红色内点以平衡法向力。取这两条向内的射线及两条边界射线。四条射线中三条指向蓝点，一条指向红点，三个间隔至少共 $2\alpha+\pi/3$，故必须 $b=1$ 且三个角间隔均为 $\pi/3$。以 $x$ 为原点，设 $q=(1/2,\sqrt3/2)$，另一个向内邻点为 $(-1/2,\sqrt3/2)$。右端角点 $(1,0)$ 的中间邻点为红色，位置为 $(1-\cos\theta,\sin\theta)$，其中 $\pi/3\le\theta<2\pi/3$，因尚有缺边占用正余量。它与 $q$ 的距离小于一，矛盾。故 $q$ 的边界邻点只有缺边两端，再由缺边内法向失衡排除。

**六角点。** $h=6$ 时 $b=1$，若 $m\ge3,\ N\le11$ 则至多两个平直点。前面已排除零个或一个。若两个平直点在一边，仍由等角六边形闭合性排除。若分属两边，则两边长各为二且必须相对，其余边长一。可取顶点为
$$
 (0,0),(2,0),(5/2,\sqrt3/2),(2,\sqrt3),(0,\sqrt3),(-1/2,\sqrt3/2).
$$
角点的中间射线迫使 $(1/2,\sqrt3/2),(3/2,\sqrt3/2)$ 均为内点。此两点、六角点和两平直点已将六边形铺成单位正三角形，不能再放第三个内点。

**达到十二点。** 取 $b=1$，以 $(\pm\sqrt3/2,0)$ 为两蓝色中心，各作外接半径一的红色正六边形，共用从 $(0,-1/2)$ 到 $(0,1/2)$ 的一边。两中心加十个不同红点共十二点，在同一单位三角格内。叠加两个单中心平衡，共用红边权为二，其余活跃边权为一，逐点仍平衡。因此两色各至少两点时最少十二点。此处没有断言十二点例子唯一，也没有从离散平衡的存在反推原场的存在。

