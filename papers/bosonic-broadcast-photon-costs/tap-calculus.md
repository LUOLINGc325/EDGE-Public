# 抽头微分和无限维极限

[返回正文](paper.md) · [附录目录](README.md)

以下正当化 [整行异频位移§§2–3](directions.md) 的发生率、相对熵二阶展开及期望交换。各步可先固定有限 n、h。在中间闭区间 $J\Subset(0,T)$ 内 $v_t>0$，随后定理的误差常数由 整行异频位移 (7)、(10) 给出，对 n 一致。

## 1　高斯底测度、多项式与热下界

用 $\gamma(dy)=\pi^{-n}e^{-\|y\|^2}d^{2n}y$ 作异频底测度。输入限制于总数 h 时，抽头的 Kraus 密度为

$$
 K_\delta(y)=(\sqrt{1-\delta})^{N_{\rm tot}}
                     \exp\!\left(\sqrt{\delta}\sum_\ell\bar y_\ell a_\ell\right).
                                                                         \tag{A1}
$$

指数在输入扇区是有限和，这也可直接从分束器的数态展开得到。相对似然 $L_\delta(y)=\operatorname{Tr}K_\delta(y)\omega K_\delta(y)^\dagger$ 是至多 $2h$ 次的正多项式。因为载荷 h 扇区只来自未抽走光子，原 h 扇区的投影权重恰为 $(1-\delta)^h$，所以

$$
 (1-\delta)^h\le L_\delta(y)\le C(1+\|y\|)^{2h}.
                                                                         \tag{A2}
$$

第二抽头在已有 y 后的相对似然等于
$L_{\delta+\Delta}(\tilde y)/L_\delta(y)$，其中 $\tilde y$ 是两端高斯读数的被动线性组合，参见 整行异频位移 §3。故新似然有多项式上界和反多项式下界。$\delta=0$ 同样适用。第二抽头的未归一载荷在 $u=\sqrt\Delta$ 的零点有有界阶数的矩阵值 Taylor 展开，导数由 y、Z 的多项式包络。以此相对似然归一后仍有同类包络。

以输出平均噪声 v 表示热衰减，写成透射 $\kappa/(1+v)$ 的纯损耗后接增益 $1+v$ 的量子极限放大。给定 y，纯损耗中丢去 h 个光子的 Kraus 项只能作用在载荷最高 h 扇区，并输出真空。因此

$$
 \rho_{t,\delta,y}\ \ge\
  \frac{[(1-\kappa/(1+v))(1-\delta)]^h}{L_\delta(y)}
                           \,\tau_v^{\otimes n},
        \qquad \kappa=\eta_t/(1-\delta),                              \tag{A3}
$$

其中 $\tau_v$ 是单模热态。这给出非规范不变态的满秩下界，且对 y 至多付反多项式。二次抽头后把 y 换为综合读数即可得到同一类下界。

对固定 n,h，热输出及用到的有限阶参数导数在 Fock 基的矩阵只出现有限个多指标差。对 $|\mathbf p|,|\mathbf q|\le h$，放大器把 $|\mathbf p\rangle\langle\mathbf q|$ 变成共同平移 $\mathbf u\ge0$ 的和，系数为

$$
 (1+v)^{-n-(|\mathbf p|+|\mathbf q|)/2}\!
 \left(\frac v{1+v}\right)^{|\mathbf u|}
 \prod_\ell\sqrt{\binom{p_\ell+u_\ell}{u_\ell}
                       \binom{q_\ell+u_\ell}{u_\ell}} .
                                                                         \tag{A4}
$$

纯损耗的前段留在有限数扇区。由 (A4)，相关矩阵元按总数指数衰减，因微分、乘 a 而来的因子只为多项式。局部限制 v 的范围，使 $\beta_{\max}^2<\beta_{\min}$，$\beta=v/(1+v)$。取最小参数的热态为 $Q$。可用单一矩阵元包络 $M_{pq}$ 控制相关差商和导数，并有

$$
  \sum_{p,q}|M_{pq}|^2/\min(Q_p,Q_q)<\infty,\qquad
  \sum_{p,q}|M_{pq}|(1+|p|+|q|)<\infty .                              \tag{A5}
$$

这里有限位移带宽会吸收到常数。带有异频读数时再乘相应多项式即可。(A2)–(A3) 使所需的逆下界也至多按多项式增长。按有限个局部热参数区间覆盖 J 即可。

## 2　熵生成元、BKM 与可积极限

令 $\Phi_L$ 为截断到光子数 $\le L$，将外部概率放入独立擦除标记的 CPTP 映射。截断态的熵趋于原态的熵。一次两块夹块测量增加熵至多其二元 Shannon 熵，随后丢弃尾归一态的加权熵。稀有块的加权熵被固定热 Gibbs 上界控制为尾能量的常数倍加尾概率的常数倍，都由 (A5) 趋零。上述一致估计也适用于局部参数集。

对下界 $\rho\ge cQ$，有 $0\le-\log\rho\le-\log(cQ)$，右侧对总数线性。截断块对数的固定矩阵元收敛到原对数矩阵元。用 resolvent 的积分表示可以看出这一点，固定正 resolvent 参数下压缩态在算子范数收敛，其对数积分由 $cQ$ 上界支配，擦除块的对数仅为 $O(L+|\log c|)$。因此对任意满足 (A5) 的导数 D，$\operatorname{Tr}\Phi_L(D)\log\Phi_L(\rho)\to\operatorname{Tr}D\log\rho$，用对数二次型界控制矩阵尾。把有限维导数在参数区间积分再取极限，得到 $S'=-\operatorname{Tr}\rho'\log\rho$。

短热段对这样的指数矩态的导数为
$\sum_\ell[(1+R)\mathscr D[a_\ell]+R\mathscr D[a_\ell^\dagger]]$，可由纯损耗接放大的短时参数和 (A4) 的一阶项核对。也可在 Weyl 特征函数中求导，两者的微分和均有解析尾界。计算熵导数时，$\log\rho$ 的二次型受 $C(1+N_{\rm tot})$ 控制。以 $\rho$ 本征基展开跳率项，譬如
$\sum_{i,j}\lambda_i|\langle j|a|i\rangle|^2|\log\lambda_j|
\le C\operatorname{Tr}\rho(1+N_{\rm tot})^2$，用对数上界先对 j 求和，再用湮灭算子作用在数扇区。对角和产生算子项同样受二阶数矩控制。因此 (4) 的谱求和及积分合法。

对 Hermitian D，有限维对数 Hessian 等于

$$
 \mathcal B_\rho(D)=\int_0^\infty
       \operatorname{Tr}D(\rho+\xi)^{-1}D(\rho+\xi)^{-1}\,d\xi
                =\int_0^1 \mathcal K_s^\rho(D)\,ds.                   \tag{A6}
$$

后一恒等式由谱式逐项给出。对非 Hermitian D，把第一 D 写作 $D^\dagger$ 给同一二次量。若 $\rho\ge cQ$，resolvent 的 Hilbert–Schmidt 二次型由

$$
 \sum_{p,q}\frac{|D_{pq}|^2}{(cQ_p+\xi)(cQ_q+\xi)}
$$

控制。因为两边乘夹的正算子可由逆序关系和两侧收缩比较。对 $\xi$ 积分后至多为 $c^{-1}\sum |D_{pq}|^2/\min(Q_p,Q_q)$。这个支配既控制截断，也控制参数族的连续性。在固定 $\xi>0$ 的 resolvent 与导数按算子或 Hilbert–Schmidt 范数连续，故 (A5) 与积分支配给 BKM 连续性。

有限截断的二阶相对熵公式对 $\sigma=\rho+D$ 的线段积分。极限中若两端都由共同 $cQ$ 控制，同一支配给

$$
 D(\sigma\|\rho)=\int_0^1(1-u)\mathcal B_{\rho+uD}(D)\,du .            \tag{A7}
$$

例如截断 BKM 的上界也可由 $\Phi_L$ 的量收缩得到，极限相反方向由 (整行异频位移 §2) 变分式取有限 Fock 支撑的测试获得。左侧的截断收敛由上面对数矩阵元和熵收敛给出。

将新条件态差的 $1/\sqrt\Delta$ 差商代入 (A7)。(A1)–(A5) 使差商按加权 Hilbert–Schmidt 范数收敛到 整行异频位移 (9)，全程有读数多项式包络。由 (A6)–(A7)，相对熵除以 $\Delta$ 的极限正是 BKM 的一半。乘真实读数的相对似然后，包络仍为多项式乘标准高斯，可对两次读数交换极限。第二次似然在 $\Delta=0$ 为 1，所以使用标准圆高斯的二阶矩。所得右导数在 $\delta$ 的闭小区间内连续，同样由 (A1)–(A6) 的支配。这证明 整行异频位移 (10) 的积分公式，包括从 $\delta=0$ 起的积分，以及 t 熵率的期望交换。没有用到每本征态自身对总数的规范不变性。
