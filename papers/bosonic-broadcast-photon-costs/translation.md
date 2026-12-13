# 条件位移后的公共秩下界

[返回正文](paper.md) · [附录目录](README.md)

## 1　命题

令 $\Phi_T$ 是 n 模同参热退化器，$\lambda=e^{-T}\in(0,1)$、环境平均光子 r 严格正、输出噪声 $v=(1-\lambda)r$。允许参数随 n 在上述开域的固定紧子集内变化。置

$$
 \phi_T(u)=g(\lambda g^{-1}(u)+v),\qquad s_n=\sqrt{\log n/n}.
$$

给任意可测系综 $p(dY)\sigma_Y$，均态 $\sigma$ 的能量是 $O(n)$，并满足

$$
 \chi(Y:B)=o(n),\qquad
 \operatorname{Tr}G_n\sigma=1-o(1),\qquad
 \|G_n\sigma G_n\|_\infty\le e^{-nr_0+o(ns_n)},                       \tag{1}
$$

其中 $G_n$ 为 $\sigma$ 的谱投影、$r_0\ge0$ 固定或一致有界。给可测位移 $\beta_Y$，$\sup_Y\|\beta_Y\|\le C\sqrt{\log n}$。若同一有限秩投影 P 满足 $P\le 1_{\{N_{\rm tot}\le C_0n\}}$，且

$$
 \operatorname{Tr}P\Sigma=1-o(1),\qquad
 \Sigma=\int D(\beta_Y)\Phi_T(\sigma_Y)D(\beta_Y)^\dagger\,p(dY),
                                                                         \tag{2}
$$

则

$$
 \log\operatorname{rank}P\ \ge\ n\phi_T(r_0)-o(ns_n).                 \tag{3}
$$

有限秩效果可用其支撑投影。若用逐块迹预算的正收缩，可取半谱阈值投影，失质量增加至多因子 2。没有标签数、中心总张成或逐字乘积假设。结论是 (2) 的条件谱尾转移。这里用自然对数，$g(x)=(1+x)\log(1+x)-x\log x$，$\ell_x=\log(1+1/x)$，$D(\beta)$ 表示多模 Weyl 位移。下文证明传秩结论。位移后的高接受性由构造扩展测试另行保证。

## 2　平滑、返回与共用输出熵上界

先在原系综作共同谱投影 $G_n$，按成功更新 p 及各态。总成功趋 1，由温和界保持 (2)。成功标记的局部信道和互信息链式法则给成功概率乘成功后 $\chi$ 至多原 $\chi$。又 $G_n$ 与均态可交换，$G_n\sigma G_n\le\sigma$，故条件均态平均能量仍 $O(n)$。以下重用 p、$\sigma_Y$、$\sigma$，这时 $\sigma\le a_n I$，$a_n=e^{-nr_0+o(ns_n)}$。

取标准高斯热 Stinespring $W$，写

$$
 W_Y=(D(\beta_Y)\otimes I)W,\qquad A_Y=W_Y^\dagger(P\otimes I)W_Y,
 \qquad \widehat\sigma_{\rm sub}=\int A_Y\sigma_Y A_Y\,p(dY).
$$

$0\le A_Y\le I$，返回的迹 $p_*=\operatorname{Tr}\widehat\sigma_{\rm sub}\ge
2\int\operatorname{Tr}A_Y\sigma_Y\,p(dY)-1=1-o(1)$。按返回成功归一的系综记为 $\pi(dY)\rho_Y$，平均 $\widehat\sigma=\widehat\sigma_{\rm sub}/p_*$。其经位移热通道的平均记 $\widehat\Sigma$。

输出投影 P 的总数截止保证 $\widehat\sigma$ 的平均能量 $O(n)$。具体地，位移协变给
$A_Y=D(\beta_Y/\sqrt\lambda)^\dagger A_0D(\beta_Y/\sqrt\lambda)$，$A_0=\Phi_T^*(P)$。由 [单端计数第 2 节](single.md)的总数生成函数，
$\|1_{\{N_{\rm tot}\ge l\}}A_0\|\le\min(1,\exp(Cn-cl))$，故 $\|\sqrt{N_{\rm tot}}A_0\|=O(\sqrt n)$。对位移用 $a_\ell D(\alpha)=D(\alpha)(a_\ell+\alpha_\ell)$ 和范数三角，得到同一 $O(\sqrt n)$ 上界于 $A_Y$。故 $\operatorname{Tr}N_{\rm tot}\widehat\sigma=O(n)$。整体返回系综与刚才平滑后系综的 cq 迹距是 $o(1)$，由 $A_Y^2$ 的平均温和界及归一化。两平均能量 $O(n)$ 时这只改变 $\chi$ 达 $o(n)$，故 $\widehat\chi=\chi_\pi(Y:B)=o(n)$。此处只需能量连续性的一阶精度，证明见 [微分与连续性](translation-calculus.md)。

[谱估计与解析补充第 2 节](details.md) 的标准热膨胀给每个尺度 k 的像投影近似，输出因子 $U_s$ 为 Weyl 位移，近似误差 $\varepsilon_k=e^{-2k}$（$k<n$）和 $\varepsilon_n=0$，质量至多 $e^{C\sqrt{nk}}$。$W_YW_Y^\dagger$ 的近似通过位移共轭取得，$D(\beta_Y)U_sD(\beta_Y)^\dagger$ 只多一个相位。于是

$$
 B=\sum_{k=1}^n2^{-k}B_k,\qquad B_k=\int U_s P U_s^\dagger\,d\mu_k(s)
$$

对所有 Y 完全相同，$0\le B\le I$、$\operatorname{Tr}B\le R=\operatorname{rank}P$。设 $Q_x=1_{[0,e^{-x}]}(B)$。对任意起始单位向量 u，使用未归一返回向量 $W_Y A_Yu=W_YW_Y^\dagger(P\otimes I)W_Yu$。[谱估计与解析补充 §2](details.md) 的同一 Cauchy–Schwarz 界给

$$
 \|(Q_x\otimes I)W_Y A_Yu\|
     \le \varepsilon_k+ e^{C\sqrt{nk}+(k\log2-x)/2}.
$$

不要求每个向量或每个标签的成功下界。以原 p 对返回态求平均，再只除以全局 $p_*$。按 像投影逼近 的尺度层积分，从 $x_1=O(\sqrt n)$ 后按 $x_k=O(\sqrt{nk})$，在 k 段尾使用 $O(e^{-4k})$，末段用精确近似，得
$\operatorname{Tr}\widehat\Sigma(-\log B)\le O(\sqrt n)$。对 $B/\operatorname{Tr}B$ 用 Gibbs 不等式即

$$
 S(\widehat\Sigma)\le\log R+O(\sqrt n).                                \tag{4}
$$

## 3　返回均态的平滑最小熵

把位移由热信道输出移到输入热环境，环境其中一组移动 $\beta_Y/\sqrt{1-\lambda}$，余下输出的局部位移不影响 $(P\otimes I)$。将环境纯化使用的双模压缩酉撤去，得到 2n 模相干环境向量 $e_Y$，其总光子均值 $\le C\log n$。设 $U_0$ 为含固定纯化酉及分束器的公共酉，$K=U_0^\dagger(P\otimes I)U_0$。则精确地

$$
 A_Y=(I\otimes\langle e_Y|)K(I\otimes|e_Y\rangle) .                  \tag{5}
$$

e 的总数为 Poisson，截到 $L=\lceil C'\log n\rceil$ 后归一，取足够大的 $C'$，范数误差为 $O(n^{-A})$，A 可预定。该截断环境维数 $d=\binom{2n+L}{L}$ 的对数 $O(\log^2 n)$。用固定位于该空间的正交基展开归一环境系数 $c_{i,Y}$，

$$
 A'_Y=\sum_{i,j}\bar c_{i,Y}c_{j,Y}K_{ij},\qquad
 K_{ij}=(I\otimes\langle i|)K(I\otimes|j\rangle).
$$

这 $d^2$ 个收缩与 Y 无关，系数平方和为 1。对任意正 $\sigma_Y$ 用 Cauchy–Schwarz 得

$$
 \int A'_Y\sigma_Y {A'_Y}^\dagger\,p(dY)
   \le \sum_{i,j}K_{ij}\sigma K_{ij}^\dagger\le d^2 a_n I.            \tag{6}
$$

$\|A'_Y-A_Y\|=O(n^{-A})$ 一致，故真实、截断返回次归一均态的迹距 $O(n^{-A})$。取真实归一态 $\widehat\sigma$ 大于 $2d^2a_n/p_*$ 的谱投影，(6) 使其谱质量 $\le O(n^{-A})/p_*$，这是因为在该投影上截断返回态至多贡献真实质量的一半，再用迹距测试即可。其余谱给

$$
 S(\widehat\sigma)\ge nr_0-o(ns_n),                                   \tag{7}
$$

因为 $r_0$ 有界、$\log d=O(\log^2n)$。这一步没有把 $o(1)$ 迹距乘以 n 当作 $o(ns_n)$。

## 4　正热下的信息与位移熵漂移

设任意输入系综 $\pi(dY)\rho_Y$ 有有限平均能量，$\rho_*=\mathbb E_\pi\rho_Y$，$\chi_*=\chi_\pi(Y:B)$，位移范数上界 $\mathfrak b=\sup_Y\|\beta_Y\|$。下式单独成立，常数在上述严格热参数紧集上一致

$$
 S\!\left(\mathbb E_\pi D(\beta_Y)\Phi_T(\rho_Y)D(\beta_Y)^\dagger\right)
      \ge n\phi_T(S(\rho_*)/n)-C\mathfrak b\sqrt{\chi_*+\mathfrak b^2}.
                                                                         \tag{8}
$$

令 $\Phi_t$ 为同一 r 的热半群，$u\in[0,1]$，

$$
 \omega_{t,u,Y}=D(u e^{(T-t)/2}\beta_Y)\Phi_t(\rho_Y)D^\dagger,\qquad
 \bar\omega_{t,u}=\mathbb E_\pi\omega_{t,u,Y}.
$$

选 $I=[T/3,2T/3]$。每固定 u 的条件态和均态都沿未改动的热半群。I 的初点 $t_0=T/3$ 处，位移可通过输入正热环境的位移实现，其范数 $\le C\mathfrak b$。给定 Y 的输入为 $\rho_Y$ 张量该位移热环境。熵次可加性及通道单调性给

$$
 \chi(t_0,u)\le\chi_*+\mathbb E_\pi
 D(\text{位移环境}_Y\|\text{原热环境})
               \le\chi_*+C\mathfrak b^2 .
$$

最后相对熵是 $\ell_r$ 乘环境位移平方，由热 Gibbs 态直接计算。无需估计初始位移后的均态熵。

以 [整行异频位移§§2–4](directions.md) 的 $N_\rho(s)$ 写

$$
 G_j(t,u)=\mathbb E_\pi\int_0^1s^j N_{\omega_{t,u,Y}}(s)\,ds-
                       \int_0^1s^j N_{\bar\omega_{t,u}}(s)\,ds .
$$

该量非负，由 Fisher 二次式的联合凸性（变分式）。两项熵率相减得到
$-\partial_t\chi(t,u)=n(G_1+rG_0)$。利用 $r>0$，可得

$$
 \int_I\int_0^1G_0(t,u)\,du\,dt\le(\chi_*+C\mathfrak b^2)/(nr).      \tag{9}
$$

对于位移方向 $v_Y=e^{(T-t)/2}\beta_Y$，还有

$$
 |\partial_u S(\bar\omega_{t,u})|
                       \le2\sup_Y\|v_Y\|\sqrt{nG_0(t,u)} .           \tag{10}
$$

为说明，写 $X_{\ell,Y}=[a_\ell,\omega_Y]$，
$\Omega_{s,Y}=(1-s)R_{\omega_Y}+sL_{\omega_Y}$，
$Z_{\ell,s,Y}=\Omega_{s,Y}^{-1}X_{\ell,Y}$，同样定义均态分数 $\bar Z_{\ell,s}$。平方展开给

$$
 \int_0^1\mathbb E_\pi\sum_\ell
    \|Z_{\ell,s,Y}-\bar Z_{\ell,s}\|_{\Omega_{s,Y}}^2\,ds=nG_0(t,u).
$$

其中二次范数为 $\langle Z,\Omega_{s,Y}Z\rangle$。个别分数的 $\omega_Y$ 期望为零，因交换子对角为零。积分均态分数得到 $[a_\ell,\log\bar\omega]$。位移熵导数因此为
$-2\operatorname{Re}\mathbb E_\pi\sum_\ell\overline{v_{Y,\ell}}\int_0^1
\operatorname{Tr}\omega_Y(\bar Z_{\ell,s}-Z_{\ell,s,Y})ds$。对 s、Y 和模式作 Cauchy–Schwarz 得 (10)。[微分与连续性](translation-calculus.md) 用有界谱分数证明该式，并正当化一般能量输入的限制与极限。

在 I 对 (10) 积分并用 (9)，可选一个 t 使
$|S(\bar\omega_{t,1})-S(\bar\omega_{t,0})|\le
C\mathfrak b\sqrt{\chi_*+\mathfrak b^2}$。未移时从 0 到 t、已移时从 t 到 T 分别用 Corollary 1.2。热熵函数 $\phi_t$ 单调且 1-Lipschitz，$\phi_{T-t}\circ\phi_t=\phi_T$，故得 (8)。对 §2 返回系综，$\mathfrak b=O(\sqrt{\log n})$、$\widehat\chi=o(n)$，右侧误差 $o(ns_n)$。将 (7) 代入 (8)，再比 (4) 即证 (3)。
