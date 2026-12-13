# 正热取等时的相反噪声次序

[返回正文](paper.md) · [附录目录](README.md)

本附录取 $v_B/\eta_B=v_C/\eta_C=b_0$，沿用[正文](paper.md)的行记号。$T=\log(\eta_B/\eta_C)$，$\eta_t=\eta_B e^{-t}$，$a_t=\eta_t(x+b_0)$，$s=\sqrt{\log n/n}$。

假定固定噪声比 $b_0>0$。以下只处理扰动后
$b_H=v_B'/\eta_B'>b_L=v_C'/\eta_C'$。两者离 $b_0$ 都 $O(s)$。不把从较热到较冷的差当作物理退化。

## 1　中间两态与反证阈值

以下用 Y 表示[有限方向网第 3、4 节](labels.md)的聚合标签 L，与第一次异频读数相区别。低噪声态和高噪声态仍简记为 L 和 H。$P^+$ 指[标量模拟第 3 节](reduction.md)中总数截止后的 $P_{\rm cut}^+$，$x'_B$ 由该文第 4 节定义。

在固定闭内区间 $I\Subset(0,T)$ 取中间透射 $\eta_t=\eta_Be^{-t}$，对 n 大有 $\eta_C'<\eta_t<\eta_B'$。置

$$
 v_t(u)=\eta_t[b_L+u(b_H-b_L)],\qquad
 \beta_t(Y)=\sqrt{\eta_t/\eta_C'}\,\beta_{C,Y},\qquad 0\le u\le1.
$$

$\rho_{t,u,Y}$ 为同一行载荷 $\tau_Y$ 经标量参数
$(\eta_t/(1-\delta),v_t(u))$ 后位移 $\beta_t(Y)$，均态记 $\rho_{t,u}$。每个固定 u 的链随 t 都是纯损耗。u=0 记 L、u=1 记 H。L 经透射 $\eta_C'/\eta_t$ 的纯损耗恰到 C 模拟平均态。H 可由 B 模拟态经透射 $\eta_t/\eta_B'$ 的纯损耗，再位移
$\beta_t(Y)-\sqrt{\eta_t/\eta_B'}\beta_{B,Y}$ 获得。两种短位移均为 $O(\sqrt{\log n})$。固定 t，L 到 H 是各向同性加噪
$\Delta_t=\eta_t(b_H-b_L)=O(s)$，因位移不随 u 变。

若标量模拟所需的秩下界失败，则沿子列有固定 $\kappa>0$ 使

$$
 \log\operatorname{rank}P^+
           \le n g(v_C'+\eta_C'x_B')-\kappa ns.                     \tag{R1}
$$

把 C 投影按上述纯损耗拉回到 L，对拉回算子取阈值 $1/2$ 的投影 $Q_t$。原模拟 C 高接受，故 L 在 $Q_t$ 高接受，统一于 t。由 [谱界 (26)](overlap.md)（[证明第 2 节](details.md)），其动点秩经该纯损耗熵函数传下不超过 C 秩加 $O(\sqrt n)$。纯损耗熵函数递增、1-Lipschitz，故以 (R1) 得

$$
 \log\operatorname{rank}Q_t\le n g(\eta_t(x_B'+b_L))-\kappa ns+O(\sqrt n).
$$

对 L 的任意状态，谱惊奇高于 $\log\operatorname{rank}Q_t+\log n$ 的部分，在 Q 中接受至多 $1/n$，因为其子归一态算子范数至多 $1/(n\,\operatorname{rank}Q_t)$。所以 L 的低惊奇阈值可取 $D(t,0)-\kappa'ns$，高接受统一于 t，其中

$$
 D(t,u)=n g(v_t(u)+\eta_t x_B'),\qquad 0<\kappa'<\kappa .
$$

在 [谱扩散](spectrum.md) 证明相同结论可传至某个内部 $t_n$ 的 H，阈值为 $D(t_n,1)-\kappa'ns/2$。取 H 的该低惊奇谱投影，秩至多 $\exp(D(t_n,1)-\kappa'ns/2)$。需要高总数截止时，改取该投影在 $\Pi_{\le C_0n}$ 下的像空间支撑，秩不增。H 总数高尾趋零（见下节），故新投影仍高接受。具体地，投影到像空间外的幅度可由原谱投影外及总数截止外的两幅度之和控制。此投影与从 B 到 H 的条件短位移纯损耗满足 [真空退化器](vacuum.md) 假设。它给秩下界 $D(t_n,1)-o(ns)$，矛盾。$\eta_t/\eta_B'$ 在固定紧集，故允许 $t_n$ 变化。

## 2　热谱参照和集中矩

令 $a=a_t$、$\mu_Y=\operatorname{Tr}a_{\rm ann}\rho_{t,u,Y}$，其中 $a_{\rm ann}$ 是湮灭向量。内段所有这些态温度有正下界。固定位移前的噪声比为 $b_0$ 时，由[有限方向网第 4 节](labels.md)得条件熵平均 $ng(a)+o(n)$。有界正温下加减 $O(s)$ 热噪声，熵偏移 $O(ns)$，由 $\partial_vS=n\int N$ 与环境界。位移不改条件熵。和严格分支的标量比较一样，$\chi(Y:\rho_{t,u,Y})=o(n)$，由聚合标签熵上界直接得到。故均态熵也为 $ng(a)+o(n)$，均匀于 t,u。

标量位移前的振幅为 $\sqrt{\eta_t/(1-\delta)}\operatorname{Tr}a_{\rm ann}\tau_Y$，再加 $\beta_t(Y)$。位移去掉后平均能量每模 $v_t(u)+\eta_t(w-\bar m_\delta)=a+o(1)$。代入热 Gibbs 对数，得

$$
 \mathbb E_Y D(\rho_{t,u,Y}\|D(\mu_Y)\tau_a^{\otimes n}D^\dagger)=o(n).
                                                                         \tag{R2}
$$

因此以下几项在 t,u 上一致：

$$
 \begin{split}
 \mathbb E_Y\operatorname{Tr}\rho_Y(N_{\rm tot}-n(a+\eta_t d))^2&=o(n^2),\\
 \mathbb E_Y(\|\mu_Y\|^2-n\eta_t d)^2&=o(n^2),\\
 \mathbb E_Y\operatorname{Tr}\rho_Y
   (a(\mu_Y)-\|\mu_Y\|^2)^\dagger(a(\mu_Y)-\|\mu_Y\|^2)&=o(n^2).
 \end{split}                                                          \tag{R3}
$$

第二式由[有限方向网第 4 节](labels.md)的聚合振幅二阶集中得到，振幅平方本身一致 $O(n)$。第一式也可对原数态输入先用精确总数方差 $O(n)$，再考虑后移温度 $O(s)$ 和短移态。一个同时适用于去中心数 $N_{\mu_Y}$ 的证明如下。由 (R2) 与二元 KL，将 $N_{\mu_Y}$ 的参考热指数集中传给真实态，任何固定大小的归一偏离概率为 $o(1)$。归一四阶矩有界，所以提升到 L²。四阶矩控制不要求各不对易加数满足算子序。未移输出的四阶数矩由输入 $\le h=O(n)$ 的热计数律给 $O(n^4)$。对长度 $O(\sqrt n)$ 的位移，展开
$D^\dagger N_{\rm tot}D=N_{\rm tot}+a(\mu)+a^\dagger(\mu)+\|\mu\|^2$ 的二次幂作用向量。每个有序项由施加产生、湮灭后总数变化一的范数界，受 $C\|(N_{\rm tot}+1)^2\psi\|+C n^2\|\psi\|$ 控制。平方并平均给移位数的四阶界。这容许从二元 KL 提升到二阶，而不由低相对熵直接断言二阶矩。合并后也有原数第一式，此时短移幅度 $O(\sqrt{\log n})$ 且热基线的总数来自原固定 h。

第三式用[有限方向网第 4 节](labels.md)对 (L2) 聚合后的 e 方向残差。量化给 $\mathbb E\|\mu_{Y,e^\perp}\|^2=o(n)$，且短位移沿 e。e 模的中心化占数 $O(n\epsilon_0)$，通过标量热信道仍同阶。对余方向，点态中心化总数期望 $O(n)$，故余幅度乘该总数取期望为 $o(n^2)$。两个分量用平方根三角，得到第三式。把湮灭换作产生的差只是 $O(n)$ 的对易项。这里 $a(\mu)=\sum_j\bar\mu_j a_j$。

## 3　条件分数与共用分数接近

在 t 方向，每个 u 的平均条件熵与均态熵虽不严格相等，均为 $ng(a_t)+o(n)$。与 [条件振幅(P1)](posterior.md) 同理，条件平均和均态的 $e_1=\int z(N-N_*)dz$ 均在 t 上有 L¹ $o(1)$，一致于 u。由于条件与均态的平均热熵差就是 $\chi=o(n)$，也可由 $\partial_t\chi=-nG_1$ 得非负差 $\int_I G_1=o(1)$。

定义 $N_*=(a+z)^{-1}$、$X_j=[a_j,\rho]$、
$\Omega_z=(1-z)R_\rho+zL_\rho$、$Z_j=\Omega_z^{-1}X_j$ 为均态分数，$Z_{j,Y}$ 类似。对任意固定内谱区间 $z\in[\varepsilon,1-\varepsilon]$，下列结论均指在 t,u,z 上积分的二范数平方界。条件残差的谱平方和为

$$
 \mathcal R=\frac1n\mathbb E_Y\sum_j
   \mathcal K_z^{\rho_Y}((1+a)a_j\rho_Y-a\rho_Ya_j-\mu_{j,Y}\rho_Y)
 =b_{\mathrm{cent}}-a+(a+z)^2(\mathbb E N_{\rho_Y}-N_*),
$$

其中 $b_{\mathrm{cent}}$ 是去振幅后的平均每模能量。该量非负。乘 $z/(a+z)^2$ 并积分所得为 $o(1)$，由 $b_{\mathrm{cent}}=a+o(1)$ 和 e1 控制。另一方面，残差算子恰为
$\Omega_{z,Y}(a_j-\mu_{j,Y})+(a+z)X_{j,Y}$，故在该谱区间，条件分数接近 $-(a_j-\mu_{j,Y})/(a+z)$ 的均方误差总和为 $o(n)$。平均分数与条件分数的平方差由 [微分与连续性](translation-calculus.md) 的公共分数恒等式给出，其 z 加权积分由 $G_1$ 控制。所以同一结论对均态分数也成立，并同时控制以 $\sqrt{\rho_Y}$ 右乘的正、伴随两种误差。这是下面谱权估计的非对易输入。
