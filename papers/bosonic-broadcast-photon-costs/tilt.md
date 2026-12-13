# 物理扰动与实际测试的传递

[返回正文](paper.md) · [附录目录](README.md)

沿 [椭球优化](fisher.md) 和 [方向与计数支撑](support.md)。每标签在 e 及其补空间分组。热 B 对补空间再分一模 f 和余组。各组维数 $\nu_i/n\to\lambda_i$、输入数比趋于 $(1-\delta)d_i$。在 C $(d_0,d_1)=(d,x)$、$(\lambda_0,\lambda_1)=(0,1)$。热 B 取 $(d,x,0)$ 及 $(0,0,1)$，零热 B 取 $(d,x)$ 及 $(0,1)$。所有标签混合下的 L¹ 控制已见 计数支撑。

## 1　组 Kraus 似然

未扰动组在载荷上参数为 $(\eta/(1-\delta),v)$，扰动为 $((\eta+sA_i)/(1-\delta),v+s B_i)$。纯损耗分量透射率分别为 $p=t/(1-\delta)$、$p_i'=t_i'/(1-\delta)$，$t_i'=t+s c_i+O(s^2)$、$t=\eta/(1+v)$。真空热参数 v=0 时只许纯损耗，$B_i=0$。所有固定斜率最终给合法组信道。

以标准纯损耗接量子极限放大，用原、扰动信道相同的光子损失和增加的 Kraus 标签 $\mathbf k$。组总体损失 $L_i$、增加 $J_i$，末端数 $q_i$，保留数 $l_i=q_i-J_i$。扰动 Kraus 在输出侧为

$$
 K'_{\mathbf k}=R_{\mathbf k}(N_i)K_{\mathbf k},\qquad
 R^2=\prod_i (p_i'/p)^{l_i}
   \left(\frac{1-p_i'}{1-p}\right)^{L_i}
   \left(\frac{1+v}{1+v_i'}\right)^{\nu_i+l_i}
   \left(\frac{v_i'/(1+v_i')}{v/(1+v)}\right)^{J_i},                  \tag{T1}
$$

零热删后两因子。各 Kraus 的非零矩阵元按同一占据数组平移，再乘正幅度。由纯损耗、放大器的数态公式，二项系数在比例中抵消，得到 (T1)。在 Kraus 实际像外可用同一仿射指数定义 R。关于组最终数 $q_i$ 的 $\log R$ 是仿射式，各斜率 $O(s)$。

在新律中同时记录该 Kraus 标签和末端各组数。给定细损失、增加标签，Kraus 的占据平移是一一的，故这些测量联合效应只读载荷输入态的占据对角，允许跨组纠缠和数相干。合并同组记录，给定组输入总数 $l_i+L_i$，保留数为参数 $p_i'$ 二项。在给定保留数后，增加数是 $\nu_i+l_i$ 个均值 $v_i'$ 的几何数之和。于是两项 $\log R^2$ 的条件均值是相应 Bernoulli、几何 KL 乘试验数。两项的条件方差都是 $O(ns^2)$ 或 $O(s^2(\nu_i+l_i))=O(\log n)$。组能量比趋于名义值，固定参数二阶展开给

$$
 \frac{\log R^2}{\log n}\longrightarrow \frac{I}{2}
       \quad\text{在新联合律下依概率},\qquad
 I=\sum_i\left[\frac{d_i c_i^2}{t(1-t)}
       +\frac{(\lambda_i+d_it)B_i^2}{v(1+v)}\right].                 \tag{T2}
$$

零热仍删热项。系数 $1/2$ 来自 KL 的二阶项，$\delta\to0$ 只改有界 Fisher 系数的 $o(1)$。对热项可先按保留数条件化，其比率趋于 $d_i t$。给定 h 阶载荷上界 $h=O(n)$，上述方差界一致。这里 $q_i$ 从原末端分组数的不变可观测量读取，未插入任何私译测量。

## 2　公共支撑上的低次乘子

固定一个 $I<1$ 的扰动，选 $I/2<\xi<1/2$，取 $B_n=n^{\xi/2}$，$\epsilon_1=n^{-1/100}$。在原典型 q 窗口内，令 $z=N_e$ 或热 B 的 $z=(N_e,N_e+N_f)$，名义值 $z^0=(n\eta d)$ 或 $(n\eta d,n\eta E)$。其余组数由 q,z 决定。对每 Kraus 记录及 q，设

$$
 F(z)=f(\log(R(z)/B_n))\prod_\ell \chi\!\left(\frac{z_\ell-z_\ell^0}{n\epsilon_1}\right).
$$

其中 $f(u)=e^u$ 于 $u\le-1$，于 $u\ge0$ 为零，在中间光滑且 $0\le f(u)\le e^u$、$f\le1$。$\chi$ 光滑、$[0,1]$ 值，在 $[-1,1]$ 等于 1、在 $[-2,2]$ 外为零。窗口外 q 令 $F=0$。于是 $0\le B_nF\le R$。由 (T2)，新律上第一截断以概率趋 1 未触发。由 计数支撑 的末端 $L^1$ 控制，$\epsilon_0=o(\epsilon_1)$，其余方向窗也以概率趋 1 未触发。对每组名义值固定的内点计数，允许把仿射指数在实际像以外光滑延拓。这里直接用 (T1) 的仿射对数式，窗函数对其统一截断。新总数在原 q 窗口内的概率趋 1，由载荷全数二项律、组条件计数均值为原均值加 $O(ns)$ 以及条件方差 $O(n)$。在按 $(m,Y),\mathbf k,q$ 拼合的平方范数中，将新 Kraus 向量 $K'_{\mathbf k}\psi$ 换作 $B_nF K_{\mathbf k}\psi$ 的误差平方至多上述新律坏概率。因此该误差为 $o(1)$。混合载荷可用纯分解或 Hilbert–Schmidt 振幅。

$G_j$ 的像只需要在长方体 $0\le z_\ell\le z_\ell^0+n\epsilon_0$ 上近似。在该长方体令

$$
 z_\ell=(z_\ell^0+n\epsilon_0)(1+\cos\theta_\ell)/2 .
$$

因 $d,x>0$，各上端点同阶 n。所有非零的窗和其导数都处于距各上端点 $O(n\epsilon_1)$ 内，故 $|\sin\theta_\ell|=O(\sqrt{\epsilon_1})$。$\log(R/B_n)$ 的一阶角导数 $O(ns\sqrt{\epsilon_1})$，任意固定高阶为 $O(ns)$。同类窗参数一阶导 $O(\epsilon_1^{-1/2})$，高阶导 $O(\epsilon_1^{-1})$。设 $D=1+ns\sqrt{\epsilon_1}$，则各固定总阶 k 的乘子角偏导受 $C_k D^k$。这里高阶内函数导数都落在相应 $D^l$ 内，且 f 的导数在全实轴有界。乘积窗在某坐标支撑外使该混合偏导为零。常数与记录、方向、q 无关。

按频率立方体 $|\nu_\ell|\le k_n=\lceil n^{1/2-1/400}\rceil$ 截断该偶的周期光滑函数。用最大频率坐标分部积分固定 k 次，尾的绝对和 $\le C_k D^k k_n^{d_0-k}$，这里 $d_0=1$ 或 2 是变量数。因 $D/k_n=O(n^{-1/400}\sqrt{\log n})$，取足够大的**固定** k（例如 4000）使误差 $O(n^{-3})$。余弦改写为 Chebyshev，得总阶 $O(k_n)$ 的多项式 p，且按 $z_\ell/n$ 的幂展系数绝对和 $\le e^{O(k_n)}$。理由是 Fourier 系数模 $\le\|F\|_\infty\le1$，上端点除以 n 有固定正下界，Chebyshev 的递推给仿射换元后每阶系数绝对和的指数界。仅在 $G_j$ 的像上用
$\|(F-p)G_j\|\le O(n^{-3})$。G 不必与任何 N 对易。长方体外的 p 无须有小范数。

## 3　共用量子算子及两个增广测试

在 q 块上 $N_e=\sum_{ab} e_a\bar e_b a_a^\dagger a_b$，$N_e+N_f$ 另加 f 项。对典型 $q\le C_0n$，$a_a^\dagger a_b/(Cn)$ 皆为收缩，取 $C>C_0+1$。把 p 展开为这些收缩的词 $V_{q,l}$，包括空词。公共词库长度及每个 p 在其中的系数绝对和均可由

$$
 D_n=\exp(O(k_n\log n)),\qquad \log D_n=o(ns)                         \tag{T3}
$$

一致控制。因为原字数最多 $n^2$，阶数 $O(k_n)$，每个 N/n 的系数和至多 $O(n)$。词库可取共同的全套字词（再按 q 直和），不依方向、标签或 Kraus 记录。本稿不对量化方向逐个求像空间秩和。

原测试 U 是 C 的 P 或 B 字 m 的 $U_m$，按 q 块压缩。原 Kraus 向量 $\psi_{\mathbf k,q}$ 上，依次把 $F\psi$ 替换为 $FG_j\psi$、$FG_jU^{1/2}\psi$、$pG_jU^{1/2}\psi$。第一误差用 (S2) 与 $F$ 收缩，第二误差由
$(I-U^{1/2})^2\le I-U$ 和原译码误差 $O(s)$，第三用多项式在 G 像上的误差。乘回 $B_n$ 后在全直和意义下的误差平方至多
$O(n^\xi(s+n^{-6}))=o(1)$。结合 §2，这把真正扰动后的 Kraus 向量近似为同一公式中的
$B_n pG_jU^{1/2}\psi$。所有投影替换按给定次序完成，无需它们互相对易。

在 C 每块取全部 $V_{q,l}G_C P_q$ 的像空间的线性张成投影 $P_q^+$。于是其秩 $\le D_n\operatorname{rank}P_q$，且上述近似向量全落在该像空间。扰动后 C 接受趋 1。在 B 按 q 设

$$
 H_m=\sum_l V_{q,l}G_B U_mG_B V_{q,l}^\dagger,\qquad
 T_m=1_{[D_n^{-4}n^{-6},\infty)}(H_m),
$$

再按 q 直和。因 $\sum_mU_m\le I$，$\sum_mT_m\le D_n^5 n^6 I$。各单项的像振幅在 $I-T_m$ 上范数 $\le D_n^{-2}n^{-3}$，乘词系数和至多 $D_n$。最终 $\|(I-T_m)pG_BU_m^{1/2}\|\le D_n^{-1}n^{-3}$。乘 $B_n$ 后的残差仍趋零，故扰动 B 的平均 $T_m$ 接受趋 1。与 C 相同，$T_m$ 独立于 Y 与所选方向。这里只需要重叠受控的效果族。
