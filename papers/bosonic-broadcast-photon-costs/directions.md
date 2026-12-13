# 严格热退化下的行整体异频位移

[返回正文](paper.md) · [附录目录](README.md)

## 1　结论与输入量词

取 [粒子熵§1](row.md) 的任意近临界单行。即 h 光子输入、$w=h/n=E+O(s_n)$，$\log M=nr_B+O(\log n)$，合法 B 私译与任意共用 C 逐块低秩测试，两端平均错 $O(s_n)$。行输入均态记 $\omega$。假定严格退化

$$
 \lambda=\eta_C/\eta_B,\qquad T=-\log\lambda,\qquad
 r=\frac{v_C-\lambda v_B}{1-\lambda}>0 .
$$

以 $t\in[0,T]$ 标记中间信道

$$
 \eta_t=\eta_B e^{-t},\qquad v_t=r+(v_B-r)e^{-t},\qquad
 a_t=v_t+\eta_t x,\quad x=E_B .
$$

在输入用真空分束抽出比例 $\delta$，对抽出端的 n 模作固定异频测量 $Y$。剩余载荷的条件输入态为 $\tau_{\delta,Y}$。令

$$
 m_{\delta,Y}=\frac{\sum_{\ell=1}^n
                 |\operatorname{Tr}a_\ell\tau_{\delta,Y}|^2}{n(1-\delta)}.
$$

对任意 $\delta=\delta_n\to0$ 且 $\delta_n/s_n\to\infty$，

$$
 m_{\delta_n,Y}\longrightarrow E-x\quad\text{于 }L^2 .
 \tag{1}
$$

后验方向由整行均态和 Y 决定，不使用私字标签。若方向取后验平均振幅向量的单位归一化，则该方向的条件光子期望至少为 $n(1-\delta)m_{\delta,Y}$。这不要求载荷字为乘积、规范不变或共享先验中心。抽头的模式数为 n。

这里是在输入上对行均态作数学构造，未将抽头作为新增的接收端资源。$E,x,s_n$ 和原信道参数沿用[正文](paper.md)。下文 $a_t$ 表示标量，带模式下标的 $a_\ell$ 表示湮灭算子。

稿件使用固定 [EPnI Corollary 1.2](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-entropy-photon-number-inequality-September-24-2026/build/sections/00-introduction.tex)，每段输入有限能量，环境为独立同参乘积热态。适用条件见 [粒子熵](row.md)。

## 2　整行熵与非对称位移 Fisher 量

设 $\rho_t=\mathcal T_{\eta_t,v_t}(\omega)$。同粒子熵附录，低秩弱测给 $S(\rho_T)/n\le g(a_T)+O(s_n)$，B 私译、Holevo 和 B 最小输出熵给 $S(\rho_0)/n\ge g(a_0)-O(s_n)$。路径任两点由相同环境 r 的热衰减连接，EPnI 从两端夹逼，得到

$$
 S(\rho_t)/n=g(a_t)+O(s_n)\qquad(0\le t\le T).                         \tag{2}
$$

取内部固定闭区间 $J\subset(0,T)$，其内 $v_t$ 有正下界。令
$\rho_{t,\delta,Y}=\mathcal T_{\eta_t/(1-\delta),v_t}(\tau_{\delta,Y})$。当 $\delta$ 足够小时，该参数合法，按 Y 平均恰为 $\rho_t$。每条条件链也由环境 r 的同一热半群连接。以下一般写 $\rho$ 表示其中之一。

对谱基 $\rho|i\rangle=\lambda_i|i\rangle$，定义

$$
 N_\rho(s)=\frac1n\sum_{i,j,\ell}
  |\langle j|a_\ell|i\rangle|^2
  \frac{(\lambda_i-\lambda_j)^2}{(1-s)\lambda_i+s\lambda_j},
       \qquad 0<s<1.                                                 \tag{3}
$$

对单模热光子均值 a 的 n 重态，$N_*(s)=1/(a+s)$。不要求 $\rho$ 与总数对易。有限维公式和无限维极限见 [抽头微分](tap-calculus.md)。

将损耗生成元记作 $\mathscr L_-=\sum_\ell \mathscr D[a_\ell]$、对称扩散记作 $\mathscr L_D=\sum_\ell(\mathscr D[a_\ell]+\mathscr D[a_\ell^\dagger])$，$\mathscr D[L](\rho)=L\rho L^\dagger-\{L^\dagger L,\rho\}/2$。对应熵率为

$$
 E_-/n=\int_0^1 s N_\rho(s)ds-1,\qquad
 E_D/n=\int_0^1 N_\rho(s)ds .                                         \tag{4}
$$

逐谱项记 $x_0=\lambda_i,y_0=\lambda_j,d=x_0-y_0$。积分 $d^2/(x_0-sd)$ 给 $d(\log x_0-\log y_0)$，加 s 后积分给 $x_0(\log x_0-\log y_0)-d$。另有 $\sum_{i,j,\ell}|\langle j|a_\ell|i\rangle|^2d=-n$，故两式成立。对合法热衰减导数用 EPnI，分别取环境零和环境 R 后除以 R 令 $R\to\infty$，得

$$
 E_-/n\ge -b\ell_b,\qquad E_D/n\ge\ell_b,\qquad b=g^{-1}(S(\rho)/n).
                                                                         \tag{5}
$$

熵率用时间生成元 $\mathscr L_-+r\mathscr L_D$。

为证位移收缩，写
$\mathcal K_s^\rho(D)=\langle D,[(1-s)R_\rho+sL_\rho]^{-1}D\rangle_{\rm HS}$，其中左右乘分别为 L、R。由对有界测试 Z 的变分式

$$
 \mathcal K_s^\rho(D)=\sup_Z
 \big(2\operatorname{Re}\operatorname{Tr}Z^\dagger D
       -\operatorname{Tr}Z^\dagger[(1-s)R_\rho+sL_\rho]Z\big)
$$

和对偶通道的 Kadison–Schwarz，不增于 CPTP 映射。此量正是 (3) 各位移导数的和除以 n，取复导数产生 $[a_\ell,\rho]$，符号对二次量无影响。分束通道上，输入两位移速度 $u,v$ 满足 $\sqrt{\kappa}\,u+\sqrt{1-\kappa}\,v=1$ 时合成输出速度 1。乘积态的导数范数是
$u^2 N_{\rm in}+v^2 N_{\rm env}$。例如对 X 的第一分量，左右乘作用在 $Z\otimes I$ 上后带第二态为张量因子，逆形式分离。交叉项为两个零迹导数之积。也可由两态的乘积谱直接验证。优化 $u,v$ 得

$$
 \frac1{N_{\rm out}(s)}\ge\frac{\kappa}{N_{\rm in}(s)}
                       +\frac{1-\kappa}{N_{\rm env}(s)} .              \tag{6}
$$

有零谱时使用变分式并允许无穷值。只取环境位移甚至不需要输入的 N 有限。固定热输出下正性由 Cauchy–Schwarz 给 $N_\rho(s)\ge1/(\operatorname{Tr}\rho N_{\rm tot}/n+s)$. 对 $\rho_{t,\delta,Y}$，只取环境位移得

$$
 N_{\rho_{t,\delta,Y}}(s)
       \le\frac1{v_t+(1-\eta_t/(1-\delta))s}.                          \tag{7}
$$

沿 t 半群则由 (6) 得有限步的 Riccati 不等式

$$
 N(t+u,s)^{-1}\ge e^{-u}N(t,s)^{-1}+(1-e^{-u})(r+s).
                                                                         \tag{8}
$$

由 (7)，对正时间差分的上界可一致展开为
$\partial_tN\le N-(r+s)N^2$，按分布理解也成立。具体地，将 (8) 的倒数展开至 $O(u^2)$，乘非负紧支撑测试函数再令 $u\downarrow0$。不需要先证明 N 按 t 可微。

## 3　异频抽头的精确熵导数

记 $H_\delta(t)=\mathbb E_Y S(\rho_{t,\delta,Y})/n$，$\bar m_\delta=\mathbb E_Y m_{\delta,Y}$。给定已有 Y，再在剩余载荷分出比例 $d\delta/(1-\delta)$，测独立附加异频读数 Z。把两个抽头的读数经被动线性组合，等价于总比例 $\delta+d\delta$ 的一次抽头及一路独立真空读数。因为两抽头的输入信号分量可用被动旋转集中至一端，乘积异频 POVM 对相同旋转协变。新载荷送 $\eta_t/(1-\delta-d\delta),v_t$，平均后恰为原 $\rho_{t,\delta,Y}$。

省略 $t,\delta,Y$，写 $\rho=\rho_{t,\delta,Y}$、$v=v_t$、$\mu_\ell=\operatorname{Tr}a_\ell\rho$。新条件输出在一阶随机分量为

$$
 \sqrt{\frac{d\delta}{\eta_t}}\sum_\ell
          (Z_\ell^* A_\ell+Z_\ell A_\ell^\dagger),\qquad
 A_\ell=(1+v)a_\ell\rho-v\rho a_\ell-\mu_\ell\rho .                   \tag{9}
$$

新增抽头的 Kraus 在真空高斯底测度下先展开为
$I+\sqrt{d\delta/(1-\delta)}\sum_\ell Z_\ell^*a_\ell+O(d\delta)$，再按概率归一。热信道恒等式

$$
 \mathcal T_{\kappa,v}(a_\ell\tau)
  =\kappa^{-1/2}\big[(1+v)a_\ell\mathcal T_{\kappa,v}(\tau)
                       -v\mathcal T_{\kappa,v}(\tau)a_\ell\big]
$$

给 (9)。此恒等式也可在 Weyl 特征函数检验。对 $\chi(z)=\operatorname{Tr}\tau D(z)$，左乘 a 对应 $-\partial_{\bar z}\chi-z\chi/2$，右乘 a 对应 $-\partial_{\bar z}\chi+z\chi/2$。代入热映射 $\chi(\sqrt\kappa z)e^{-[(1-\kappa)/2+v]|z|^2}$ 即合。

由于后续抽头平均前后态相同，熵差恰是新条件态对现态的平均量子相对熵。其二阶项由 BKM 型
$\mathcal B_\rho(D)=\int_0^1\mathcal K_s^\rho(D)\,ds$ 给出。对真空底测度，Z 为标准圆复高斯，$\mathbb E Z_\ell Z_j=0$，$\mathbb E Z_\ell^* Z_j=\mathbf 1_{\ell=j}$，故 (9) 的二阶项是 $(d\delta/\eta_t)\sum_\ell\mathcal B_\rho(A_\ell)$。从熵差除以 $nd\delta$ 得

$$
 -\partial_\delta H_\delta(t)
 =\frac1{\eta_t}\mathbb E_Y\left[
 b_{t,Y}-\frac12+\int_0^1 s^2 N(s)ds
     -2v_t\left(1-\int_0^1 sN(s)ds\right)
     +v_t^2\int_0^1 N(s)ds
     -\frac{\sum_\ell|\mu_\ell|^2}{n}
 \right],\qquad b_{t,Y}=\frac{\operatorname{Tr}\rho N_{\rm tot}}n .    \tag{10}
$$

为展开，置 $d=\lambda_i-\lambda_j$。谱分子 $(\lambda_i+v d)^2$ 除以 $\lambda_i-sd$ 后，一次项的谱和分别给 $b_{t,Y}-1/2$ 及 $-2v_t$，余项是 $(s+v_t)^2d^2/(\lambda_i-sd)$。均值中心化只在对角谱元减去 $\sum|\mu_\ell|^2/n$。其期望等于 $\eta_t\bar m_\delta$。最后一式的导数与积分交换由 [抽头微分](tap-calculus.md) 论证。

由 (7)、$b_{t,Y}\le v_t+[\eta_t/(1-\delta)]w$ 及均值平方 $\le nb_{t,Y}$，(10) 在 J 上一致为 $O(1)$。结合 (2) 得

$$
 H_\delta(t)=g(a_t)+O(s_n+\delta)\qquad (t\in J).                      \tag{11}
$$

## 4　近等号强迫位移

对固定 $\delta$，记 $\varepsilon(t,s,Y)=N_{\rho_{t,\delta,Y}}(s)-(a_t+s)^{-1}$，
$e_j(t)=\mathbb E_Y\int_0^1 s^j\varepsilon(t,s,Y)\,ds$。由 (4)，
$\partial_t[H_\delta-g(a_t)]=e_1+r e_0$。由 (5) 分别得 $e_0,e_1\ge-O(s_n+\delta)$。为作平均，函数 $\ell_{g^{-1}(h)}$ 和 $1-g^{-1}(h)\ell_{g^{-1}(h)}$ 都对 h 凸。前者导数为 $-1/[b(1+b)\ell_b]$，后者为 $-1+1/[(1+b)\ell_b]$，均递增。故 Jensen 和 (11) 给所需下界。沿 J 积分并用边界 (11) 及 $r>0$，得到 $\|e_0\|_{L^1(J)}+\|e_1\|_{L^1(J)}=O(s_n+\delta)$。

$a_t'=r-a_t$，热指标恰解 Riccati 方程。从 (8) 的差分式减热解，再乘 $a_t+s$，得

$$
 \partial_t[(a_t+s)\varepsilon]
 \le -(r+s)\varepsilon-(a_t+s)(r+s)\varepsilon^2 .
\tag{12}
$$

在 Y 上平均（测度不随 t 变），再对 s 积分。取紧支撑于 J 内且在任一指定内部区间 I 上等于 1 的非负光滑函数，分部积分的线性项仅含 $e_0,e_1$，已是 $O(s_n+\delta)$。因 $a_t$ 和 r 有正下界，得

$$
 \int_I\mathbb E_Y\int_0^1 \varepsilon(t,s,Y)^2\,ds\,dt
                      =O(s_n+\delta).                               \tag{13}
$$

故 $\|e_2\|_{L^1(I)}=O(\sqrt{s_n+\delta})$。将 $N_*$ 代回 (10) 的三矩主项，使用 $\mathbb E b_{t,Y}=v_t+\eta_tw$ 和
$\int_0^1 s^2/(a_t+s)\,ds=1/2-a_t+a_t^2\ell_{a_t}$，得到

$$
 -\partial_\delta H_\delta(t)=w-x-\bar m_\delta+c(t)x^2
                     +O_{L^1(I)}(\sqrt{s_n+\delta}),\qquad
           c(t)=\eta_t\ell_{a_t}.                                   \tag{14}
$$

EPnI 及热熵函数对输入熵的凸性（见[粒子熵](row.md)）给 g(a) 处的支撑线。对 $t,t+u\in I$，支撑线斜率为 $c(t+u)/c(t)$。因此
$(H_\delta(t)-g(a_t))/c(t)$ 随 t 不减。另一方面 $c$ 严格递减。由
$c'/c=-1-(r-a_t)/[a_t(1+a_t)\ell_{a_t}]$，以及 $(1+a_t)\ell_{a_t}>1$ 即得。将 (14) 沿抽头比例从 0 积至 $\delta$，以 $I$ 内两个分开的固定小区间取平均。令
$B_\delta=w-x-\delta^{-1}\int_0^\delta\bar m_u\,du$，则归一熵差在 $L^1(I)$ 内为

$$
 \frac{H_\delta-g(a_t)}{c(t)}
       =-\delta x^2-\frac{\delta B_\delta}{c(t)}
           +O_{L^1(I)}(s_n+\delta\sqrt{s_n+\delta}).
$$

晚段平均不小于早段，且 $1/c(t)$ 的两均值有固定正差，故
$B_\delta\le O(s_n/\delta+\sqrt{s_n+\delta})$。依序抽头下固定 t 的输出条件均值是向量鞅，(9) 前的平均态恒等已保证该性质。因此 $\bar m_\delta$ 不减，得

$$
 w-x-O(s_n/\delta+\sqrt{s_n+\delta})\le\bar m_\delta
                       \le w-x+O(s_n+\delta).                       \tag{15}
$$

上界由去相干位移后的最大熵给
$H_\delta(t)\le\mathbb E_Y g(b_{t,Y}-\eta_t m_{\delta,Y})\le
g(v_t+\eta_t(w-\bar m_\delta))$，再用 (11) 反推。

最后，$b_{t,Y}$ 是不依私字的总数测量条件平均除以 n，其方差至多无条件总数方差除以 $n^2$，为 $O(1/n)$，见[单端计数](single.md)。对固定内部 t，$b_{t,Y}-\eta_t m_{\delta,Y}\in[v_t,O(1)]$。在该区间 g 的严格凹性给 Jensen 差对方差的固定正控制。由 (11)、(15) 及上述最大熵界，这个差趋零。所以 $b_{t,Y}-\eta_t m_{\delta,Y}$ 在 $L^2$ 趋于 $a_t$，从而 (1) 成立。
