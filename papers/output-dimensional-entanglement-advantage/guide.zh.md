# 纠缠辅助通信的输出维数界与二次增益构造

对应[公开论文](paper.md)。

**研究导读｜2026 年 11 月 28 日**

本文件解释英文论文的结果、证明结构、文献关系与适用范围。英文稿给出所有新命题的完整证明；本导读使用同一符号，并保留关键有限参数公式。当前交付是一项理论研究及其后续形式化工作说明，不代表实验验证、外部同行评审或已经完成的 Lean 证明。

## 一、研究解决的具体问题

考虑一个量子信道 $T$：发送方输入量子态，接收方得到输出量子态。比较两种传递经典信息的方式：双方事先共享无限量纠缠资源时的容量 $C_E(T)$，以及没有预共享纠缠时的经典容量 $C(T)$。两者均以每次信道使用可可靠传递的经典比特数计量。

已有的正式研究证明，比值 $C_E/C$ 可以由输入 Hilbert 空间的维数统一控制，并明确留下另一问题：只固定接收端的输出维数，允许输入端维数任意增大，容量比是否仍有统一有限上界？本项目针对这一问题开展研究。[1]

这里的“输出维数”采用有效维数：将所有可能输出态的支撑合起来，其线性张成空间的维数记为 $m$。环境中完全不被占用的维度不计入 $m$。把全部输出态构成的集合看成实仿射集合，其维数记为 $r$。因为所有输出态都是迹为一的 Hermitian 矩阵，

$$
0\le r\le m^2-1.
$$

本项目得到统一上界，并给出一个显式信道族，证明全类最坏情形的增益至少达到二次量级。上下界之间仍有一个幂次的差距。

## 二、主要结果与精确含义

### 1. 对全部有限维量子信道的统一上界

定义两个以自然对数计量的熵量：

$$
H(T)=\sup_{\{p_x,\rho_x\}}
\left[S\!\left(\sum_xp_xT(\rho_x)\right)
-\sum_xp_xS(T(\rho_x))\right],
$$

$$
E(T)=\sup_{\psi_{RA}\ {\rm pure}}
I(R:B)_{(\operatorname{id}\otimes T)(\psi)}.
$$

第一式对所有有限输入系综取上确界，是单次 Holevo 信息；第二式对输入及其参考系统的所有纯态取上确界，是最大参考—输出互信息。这里 $S(\rho)=-\operatorname{Tr}\rho\log\rho$，并约定 $0\log0=0$。

英文稿 Theorem 1.1 证明

$$
\boxed{E(T)\le16mr\,H(T)\le16m(m^2-1)H(T).}
$$

该不等式对任意有限输入维数成立，不需要对任何非零输出特征值设置统一正下界。若 $r=0$，信道将所有输入替换为同一个输出态，此时 $E=H=0$，直接使用不等式，不写无意义的 $0/0$。

已有的编码定理给出

$$
C_E(T)=E(T)/\log2,\qquad C(T)\ge H(T)/\log2.
$$

因此得到操作性容量上界

$$
\boxed{C_E(T)\le16mr\,C(T)\le16m(m^2-1)C(T).}
$$

这里没有假设一般量子信道的 Holevo 信息可加，也没有声称一般信道满足 $C=H/\log2$。从熵量到操作容量的这一步引用既有 BSST 与 HSW 编码理论。[3–5]

### 2. 明确可构造的二次增益族

对每个整数 $m\ge2$，设

$$
r=m^2-1,\quad d=2^{\lfloor r/2\rfloor},
\quad0 \lt \varepsilon\le\frac1{2r\sqrt m}.
$$

构造 $r$ 个作用在 $d$ 维输入空间上的两两反对易 Hermitian 矩阵 $\Gamma_\alpha$，以及 $m$ 维输出空间上的无迹 Hermitian 基 $F_\alpha$，归一化为

$$
\Gamma_\alpha^2=I_d,\qquad
\operatorname{Tr}(\Gamma_\alpha\Gamma_\beta)=d\delta_{\alpha\beta},
\qquad
\operatorname{Tr}(F_\alpha F_\beta)=\delta_{\alpha\beta}/m.
$$

信道定义为

$$
T_\varepsilon(X)=\operatorname{Tr}(X)\frac{I_m}{m}
+\varepsilon\sum_{\alpha=1}^{r}
\operatorname{Tr}(\Gamma_\alpha X)F_\alpha.
$$

它有有限测量—制备实现：

$$
E_{\alpha,\pm}=\frac{I_d\pm\Gamma_\alpha}{2r},\qquad
\sigma_{\alpha,\pm}=\frac{I_m}{m}\pm r\varepsilon F_\alpha,
$$

$$
T_\varepsilon(X)=\sum_{\alpha,\pm}
\operatorname{Tr}(E_{\alpha,\pm}X)\sigma_{\alpha,\pm}.
$$

所有效应算子均为正，和为恒等算子；所有制备态均为正且迹为一。因此这是真实的完全正保迹映射，并且会破坏输入与任意参考系统之间的纠缠。不能仅凭单系统输出为正就推出这一性质；完整证明使用上述任意辅助系统下的测量—制备分解。

令

$$
t=\varepsilon\sqrt m,\qquad u=r\varepsilon\sqrt m\le1/2.
$$

英文稿 Theorem 7.1 给出四个有限参数界：

$$
\frac{\varepsilon^2}{2(1+t)}
\le H(T_\varepsilon)
\le\frac{\varepsilon^2}{2(1-t)},
$$

$$
\frac{r\varepsilon^2}{2(1+u)}
\le E(T_\varepsilon)
\le\frac{r\varepsilon^2}{2(1-u)}.
$$

所以

$$
r\frac{1-t}{1+u}
\le\frac{E(T_\varepsilon)}{H(T_\varepsilon)}
\le r\frac{1+t}{1-u}.
$$

在每个固定 $m$ 下令 $\varepsilon\downarrow0$，严格得到

$$
\boxed{\lim_{\varepsilon\downarrow0}
\frac{E(T_\varepsilon)}{H(T_\varepsilon)}=m^2-1.}
$$

这一极限使用对所有输入成立的辅助上界，而不仅是最大纠缠输入给出的下界；也不需要假设最大纠缠输入在非零 $\varepsilon$ 下恰好最优。由于这一信道族已被证明是纠缠破坏信道，可以引用 Shor 的可加性定理及既有编码定理，得到同样的 $C_E/C$ 极限。[3–6]

### 3. 最坏情形目前被夹在什么范围

令 $G(m)$ 表示输出有效维数为 $m$、输入维数任意有限、且 $H(T) \gt 0$ 的全部信道上 $E/H$ 的上确界，则

$$
\boxed{m^2-1\le G(m)\le16m(m^2-1),\qquad m\ge2.}
$$

| 输出维数 $m$ | 构造的极限比 $m^2-1$ | 一般上界 $16m(m^2-1)$ | 构造所用输入维数 $d$ |
|---:|---:|---:|---:|
| 2 | 3 | 96 | 2 |
| 3 | 8 | 384 | 16 |
| 4 | 15 | 960 | 128 |
| 8 | 63 | 8064 | $2^{31}$ |

表中一般上界是统一保证，并非每个信道的实际增益。二次下界排除了全类的普适 $O(m)$ 上界；它没有证明二次阶已经最优。

## 三、上界证明为什么不再支付输入维数

### 第一步：在实际输出集合中选择中心

将信道像集记为 $\mathcal K$。在有效支撑上，$\mathcal K$ 含有正定态：选取有限个输出态使其支撑张成整个有效空间，它们的平均态就是正定态。

在紧集 $\mathcal K$ 上选择行列式最大的态 $\sigma$。沿着通向任意输出 $\omega$ 的线段，对 $\log\det$ 求单侧导数，得到

$$
\operatorname{Tr}(\sigma^{-1/2}\omega\sigma^{-1/2})\le m,
\qquad\omega\le m\sigma.
$$

这个中心是实际输出，所以存在输入态 $\eta_0$ 使 $T(\eta_0)=\sigma$。这里不把它认作相对熵信息半径的最优中心；后续比较不依赖这种认同。

### 第二步：用同一个 Hessian 二次型度量偏离

对正定矩阵 $P$，定义

$$
K_P(X)=\int_0^\infty
\operatorname{Tr}\!\left[X(P+sI)^{-1}X(P+sI)^{-1}\right]ds.
$$

这是负熵函数 $f(P)=\operatorname{Tr}P\log P$ 的 BKM Hessian 二次型，也就是 $-D^2S$。稿件证明其逆序单调性和缩放关系，并处理奇异目标态的端点极限。定义

$$
\delta=\max_\rho K_\sigma(T(\rho)-\sigma).
$$

已知的相对熵—Hessian 估计是证明工具，不是本项目新提出的对象。[1]

### 第三步：用实际二元系综控制半径

把输入 $\eta_0$ 和任意输入 $\rho$ 各取一半概率。沿两输出之间的线段，由 $\omega\le m\sigma$ 得到负熵曲率下界，进而得到该二元系综的 Holevo 信息至少为 $K_\sigma(T(\rho)-\sigma)/(8m)$。于是

$$
H(T)\ge\delta/(8m).
$$

这一步解决的是中心选择问题：任意固定中心的最大相对熵，不能未经证明就被上界为最小信息半径。

### 第四步：用输出差分空间的坐标控制辅助放大

在输出差分空间中选取 BKM 正交基。这个实空间只有 $r$ 维。相应的输入端对偶 Hermitian 算子记为 $A_\alpha$，它们满足

$$
\|A_\alpha\|_\infty^2\le\delta.
$$

对任意纯参考—输入态 $\psi$ 做 Schmidt 分解，记其参考与输入边缘态为 $\rho_R,\rho_A$。先把参考空间限制到 $\rho_R$ 的支撑，使 $\rho_R\otimes\sigma$ 在该空间正定，再令 $\Delta=(\operatorname{id}\otimes T)(\psi)-\rho_R\otimes\sigma$。在每个非零 Schmidt 概率权重上使用标量对数差商估计，双重指标求和最终变成

$$
K_{\rho_R\otimes\sigma}(\Delta)
\le2\sum_{\alpha=1}^r
\operatorname{Tr}(\rho_AA_\alpha P_AA_\alpha)
\le2r\delta.
$$

其中 $P_A$ 是实际 Schmidt 输入子空间的投影。当 Schmidt 秩不足时，它不等于恒等算子；证明使用 $P_A\le I$，保留正确的不等式方向。最终只计数输出坐标 $r$，没有计数任意大的输入维数。

### 第五步：合并相对熵与互信息

利用

$$
D(\omega_{RB}\|\rho_R\otimes\sigma)
=I(R:B)_\omega+D(\omega_B\|\sigma)
$$

及最后一项的非负性，得到 $E(T)\le2r\delta$。再代入第三步，即得 $E(T)\le16mrH(T)$。

## 四、二次构造的机制

Clifford 反对易关系使所有输入态的期望向量
$a_\alpha=\operatorname{Tr}(\rho\Gamma_\alpha)$
恰好填满实单位球。其显式实现是
$\rho_a=(I+\sum_\alpha a_\alpha\Gamma_\alpha)/d$。
因此普通输出以 $I_m/m$ 为中心，在 BKM 范数下的半径为 $\varepsilon$，等价的 Hilbert–Schmidt 半径为 $\varepsilon/\sqrt m$；单次 Holevo 信息按 $\varepsilon^2/2$ 缩小。

最大纠缠输入同时建立 $r$ 个正交方向的参考—输出相关，得到至少约 $r\varepsilon^2/2$ 的互信息。更强的 Schmidt 权重估计

$$
pq\,\frac{\log p-\log q}{p-q}\le\frac{p+q}{2}
$$

在 $p=q$ 处按连续值解释，给出对所有其他纯输入也成立的同量级上界。两侧有限误差因子最终都趋于一，故比值趋于 $r=m^2-1$。

纠缠破坏性质与这里的纠缠辅助优势并不矛盾：前者是信道作用后输出与原参考系统可分；后者比较的是允许发送前共享纠缠资源的通信任务与无辅助任务的最优经典信息速率。两项性质使用不同的操作定义。

## 五、文献关系与新意边界

| 对照材料 | 已有结果 | 本项目的具体差异 |
|---|---|---|
| Wolff 等，PRL 134, 020802 (2025) [1] | 输入维数控制的统一容量比界；明确提出输出维数问题 | 改由有效输出维数及输出像集仿射维数控制，完全不含输入维数 |
| Belzig 博士论文，第 4 章 [2] | 相近输出维数估计仍包含中心最小特征值；讨论变秩极限问题 | 最终系数没有输出最小特征值参数 |
| BSST、HSW 与 Shor [3–6] | 操作容量的熵表达、编码可达性、纠缠破坏信道可加性 | 作为已知基础引用，没有作为新证明申报 |
| Arhancet，JFA 288, 110790 (2025) [7] | 同一 Clifford 代数上的径向乘子及辅助容量 | 本构造将较大 Clifford 输入映射到独立 $m$ 维输出基，并研究 EB 信道的容量比极限 |

查新覆盖了检得的原始文献和相关近期材料，未在该范围发现等价结果；这不等于全球优先权认证。Clifford 表示、BKM Hessian、Schmidt 分解和既有编码定理本身均不被计为本项目创新。

## 七、尚未解决的问题

最优输出维数增长阶仍位于二次与三次之间；常数 $16$ 未优化。构造的输入维数随 $m^2$ 指数增长，因此没有给出输入与输出规模相近时的同阶最坏例。辅助资源没有施加有限纠缠预算，信道也没有记忆或连续变量能量约束。两个容量在构造极限中同时趋于零，因此相对优势很大不意味着绝对通信速率很高。

这些限制已纳入英文稿的定理量词与讨论。成果可作为进一步证明改进、容量资源比较和形式化验证的起点，不能直接解释为量子通信硬件性能承诺。

## 参考文献

1. Wolff, Belzig, Christandl, Durhuus, Tomamichel. *Fundamental Limit on the Power of Entanglement Assistance in Quantum Communication*. PRL 134, 020802 (2025). https://doi.org/10.1103/PhysRevLett.134.020802
2. Belzig. *Quantum communication and fault-tolerance*. PhD thesis (2023), Chapter 4. https://arxiv.org/abs/2412.20736v1
3. Bennett, Shor, Smolin, Thapliyal. *Entanglement-assisted capacity of a quantum channel and the reverse Shannon theorem* (2002). https://doi.org/10.1109/TIT.2002.802612
4. Schumacher, Westmoreland. *Sending classical information via noisy quantum channels* (1997). https://doi.org/10.1103/PhysRevA.56.131
5. Holevo. *The capacity of the quantum channel with general signal states* (1998). https://doi.org/10.1109/18.651037
6. Shor. *Additivity of the Classical Capacity of Entanglement-Breaking Quantum Channels* (2002). https://doi.org/10.1063/1.1498000
7. Arhancet. *Entanglement-assisted classical capacities of some channels acting as radial multipliers on fermion algebras* (2025). https://doi.org/10.1016/j.jfa.2024.110790
