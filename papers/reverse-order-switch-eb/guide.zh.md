# 阅读范围

对应[公开论文](paper.md)。

本文解释完整英文论文 *Reflection symmetry and sharp entanglement lifetimes in forward-reverse quantum switches* 的主要结果、证明机制和适用边界。 严格定理与全部证明以同目录英文稿为准。

研究对象始终是同一有限维信道的独立调用、正序与完整逆序两个排列、一个固定且与消息无关的控制 qubit。没有控制输入编码、中间纠错、增加排列数或免费的 time-flip 操作。接收方保留目标系统和控制系统。

# 1. 为什么普通混合速度不足以决定纠缠寿命

设 $E(Y)=\sum_iK_iYK_i^\dagger$ 为 $d\ge2$ 维 CPTP 信道。本文采用归一化、迹为一的 Choi 矩阵，张量次序为输出在前、输入参考在后。EB 是 entanglement breaking，即信道对任意输入参考都破坏纠缠；NPT 指部分转置存在负特征值，因而可以确定仍有纠缠。

本文的 primitive 假设是存在正定密度矩阵 $\sigma$，使

$$
E^n(Y)\longrightarrow\operatorname{Tr}(Y)\sigma
$$

在有限维算子范数意义下成立。仅有“唯一稳态”不足以替代这个假设。普通连续使用最终接近一个重置通道，但正逆双序的干涉由另一个矩阵控制：

$$
L_E=\sum_iK_i\otimes\overline{K_i},\qquad
 A_E=\sum_iK_i\otimes K_i^\dagger.
$$

前者描述普通迭代，后者描述逆序交叉项。问题的关键是 $A_E^n$ 是否衰减；不能用 $E^n$ 的混合直接代替这一步。

# 2. 完整结构分类：只需要检查两个线性核

对平衡相干控制，英文稿 Theorem S.1 给出任意 primitive 信道的必要充分分类：

$$
\boxed{\quad
 S_{n,+}\text{ 最终 EB}
 \iff
 \ker\{K_iX-XK_i^{\mathsf T}\}_i=\{0\}
 \ \text{且}\ 
 \ker\{K_iX+XK_i^{\mathsf T}\}_i=\{0\}.
 \quad}
$$

如果其中一个系统有非零解，则所有充分大的长度都 NPT。这里的结论覆盖整个后来尾段，不只是无穷多个孤立长度。进一步，非零解自动满足

$$
K_iX=\lambda XK_i^{\mathsf T},\qquad
 X^{\mathsf T}=\eta X,\qquad
 XX^\dagger=s\sigma,
 \quad\lambda,\eta\in\{+1,-1\},\quad s \gt 0.
$$

解自动可逆；只有一个符号 $\lambda$ 可行，对应核是一维。因此无需在一个大核里额外搜索可逆矩阵。按行向量化后，只需计算两组堆叠矩阵 $K_i\otimes I\mp I\otimes K_i$ 的零空间。

## 证明机制

先用稳态把信道化为 unital 形式，再把传递矩阵写成行余等距与列等距的乘积。外围模长等于一时，范数不等式必须取等号，从而产生 transpose intertwiner。primitive 谱条件排除了奇异解、非实外围相位及两个独立解。

下一步才把这一代数结构接回实际通信装置。对接收输出施加可逆局部滤过后，两个支路精确变为

$$
\frac12H_n(I\pm\eta\lambda^nF),\qquad
 H_n\longrightarrow\frac{I}{ds},
$$

其中 $F$ 为交换算子。一个支路支撑在反对称子空间上；当它非零时，交换算子给出严格负的部分转置见证。如果两个核都为零，交叉项衰减，两个支路则进入正定乘积态附近的可分锥内点。

混合传递矩阵的 gauge 判据与反射符号在矩阵乘积态理论中已有先例。这里的新连接是它们与固定正逆两序通信装置的完整 EB/NPT 边界、非 unital 滤过及后续寿命律之间的对应关系。具体归属见英文稿 [R13–R20]。

# 3. 相同谱、相同普通收缩，寿命仍可完全不同

令 $X,Y,Z$ 为 Pauli 矩阵，定义

$$
E_0=\frac{\operatorname{Ad}_X+\operatorname{Ad}_Y+\operatorname{Ad}_Z}{3},
 \qquad W=\frac{3I+4iZ}{5},\qquad
 E=E_0\circ\operatorname{Ad}_W.
$$

这里 $\operatorname{Ad}_U(A)=UAU^\dagger$。两条信道都 primitive、都 EB，而且具有以下完全相同的数据：

| 数据 | $E_0$ 与 $E$ |
|---|---|
| 归一化 Choi 谱 | $(0,1/3,1/3,1/3)$ |
| Choi 秩 | 3 |
| 每个普通 $n$ 次幂的 Bloch 收缩奇异值 | 三个值全部为 $3^{-n}$ |

但平衡相干控制下，$E_0$ 在每个允许的 $n\ge2$ 都有非零的旗标幺正支路，因而持续非 EB；$E$ 的**最终 EB 截止恰为 3**。

这个截止有精确证书：$n=2$ 一个支路的部分转置特征值为 $-7/225$；$n=3$ 两个两比特支路的所有首要主子式严格为正；对全部 $n\ge4$，同一范数估计给出支路部分转置的最小特征值严格大于 $13/9000$。所以这不是从几个数值点猜出的尾段。

更一般地，对任意 Choi 秩为三的 unital qubit 信道，Choi 核向量可以对应一个幺正矩阵 $Q$。持续情形恰为 $Q$ 正比于单位矩阵或 $\operatorname{Tr}Q=0$；其余情形最终 EB。独立输入与输出旋转不能被当作这个重复开关的免费不变变换。

# 4. 控制资源的阈值是归一化相干 $1/d$

写固定控制态为

$$
\omega=\begin{pmatrix}a&z\\\bar z&b\end{pmatrix},\qquad
 a+b=1,\quad |z|^2\le ab,
 \qquad\kappa=\frac{|z|}{\sqrt{ab}}\quad(ab \gt 0).
$$

接收方的可逆对角滤过把 EB 判定化为两个正交旗标支路的可分性：

$$
B_{n,\pm}^{(\kappa)}
 =\frac{J(E^n)\pm\kappa J(R_n)}2.
$$

滤过及其逆保持可分锥和 NPT，但不保持纠缠量、成功概率或容量。当 $ab=0$ 时，正性迫使 $z=0$，装置退化为带固定旗标的普通 $E^n$。

对上节的非零反射核类，有精确的严格阈值：

| 固定控制 | 全部充分大长度的结论 |
|---|---|
| $\kappa \lt 1/d$ | EB |
| $\kappa \gt 1/d$ | NPT |
| $\kappa=1/d$ | 极限在可分边界；不能只凭极限推出有限时间结果 |

原因是滤过后的极限支路为 $(I\pm\kappa F)/(2ds)$，而 Werner 算子 $I-rF$ 恰在 $r\le1/d$ 可分。严格小于阈值时，证明使用统一的可分球内点裕量；没有把高维 PPT 当作可分的充分条件。

任何两个布居都非零的相干纯控制都有 $\kappa=1$，即使其原始非对角元很小。因此原始 $|z|$ 单独不能判断 EB；当布居高度偏置、一侧布居很小时，可取得的纠缠量或滤过成功概率仍可能很小。

# 5. 同稳态重置污染：精确主阶寿命常数

设 primitive 基信道具有上面的反射结构，令

$$
T_\sigma(Y)=\operatorname{Tr}(Y)\sigma,\qquad
 E_\epsilon=(1-\epsilon)E+\epsilon T_\sigma.
$$

定义最终寿命为

$$
N_\epsilon=\min\{N\ge2:\text{每个整数 }n\ge N\text{ 的开关均 EB}\}.
$$

定义允许早期的 EB 区间或奇偶变化，不假定整个序列单调。对任意固定 $\kappa \gt 1/d$，Theorem C.4 证明

$$
\boxed{\quad
 \epsilon N_\epsilon\longrightarrow
 \frac{\log(d\kappa)}{1-\lambda\eta\operatorname{Tr}(\sigma^2)}.
 \quad}
$$

$\lambda$ 是传递矩阵的外围符号，$\eta$ 是反射解的转置对称性；不能把二者合成一个未区分的符号。分母严格为正，因为 $d\ge2$ 且 $\sigma$ 正定，纯度小于一。

## 为什么这个常数是尖锐的

归一化向量化 $X$ 同时是 $A_E$ 的左、右特征向量，即使该矩阵非正规。由此直接求得外围特征值模长的一阶下降率

$$
c=1-\lambda\eta\operatorname{Tr}(\sigma^2).
$$

在 $n\sim t/\epsilon$ 的尺度上，Werner 系数成为 $\kappa e^{-ct}$，穿越可分阈值的时间是 $t_*=\log(d\kappa)/c$。下界用严格 NPT 见证，上界用对所有 $n\ge t/\epsilon$ 统一有效的可分锥内点估计。后一个步骤排除了迟来的纠缠复现，是“最终寿命”与单纯缩放极限的区别。

| 基信道 | 反射符号及纯度 | 同稳态 reset 的寿命常数 |
|---|---|---|
| primitive Pauli 面，三个非零 Pauli 权重 | $\lambda=\eta=-1$，$\sigma=I/2$ | $2\log(2\kappa)$ |
| 英文稿 C18 的非 unital qubit | $\lambda=\eta=1$，$\sigma=\operatorname{diag}(225,169)/394$ | $\frac{77618}{38025}\log(2\kappa)$ |
| Werner–Holevo 信道，$d\ge3$ | $\lambda=-1,\eta=1$，$\sigma=I/d$ | $\log(d\kappa)/(1+1/d)$ |

Werner–Holevo 信道本身是已知例子，本文把它代入新的寿命公式。对固定 $\kappa \lt 1/d$，所有足够小的污染强度共享一个有限 EB 截止，不出现上述发散。

定理只针对指定的同稳态 reset 方向及固定超临界控制。切向扰动的一阶系数为零、非 primitive 基点和控制同时逼近临界值，都需要另行处理。

# 6. 临界控制：寿命从反噪声尺度改为对数尺度

考虑 primitive Pauli 面的内侧扰动

$$
p_\epsilon=(\epsilon,(1-\epsilon)r_1,(1-\epsilon)r_2,(1-\epsilon)r_3),
 \qquad r_i \gt 0,\quad\sum_i r_i=1.
$$

**本节的 $\epsilon$ 是缺失 Pauli 分量的质量，不是上一节 total-reset 的混合权重。** 在 qubit 的同稳态 reset 下，缺失分量获得的是 total-reset 权重的四分之一。若将 total-reset 权重另记为 $\delta$，则其三个非缺失分量为 $(1-\delta)r_i+\delta/4$；所以四分之一换元描述缺失质量，整个路径一般不等于这里固定 $r_i$ 的 $p_\epsilon$ 族。两套常数不能不经换元直接比较。

任意固定控制的完整 Pauli EB 判据为

$$
S_{n,\omega}\text{ EB}
 \iff 2q_{n,k}+\kappa|1-2p_k|^n\le1\quad(k=0,1,2,3),
$$

其中 $q_{n,k}$ 为 Klein 群上的 $n$ 次卷积权重。对以上扰动族，三种尺度为：

| 控制相干 | 奇数最终截止 | 偶数最终截止 |
|---|---|---|
| $\kappa \lt 1/2$ | 有界 | 有界 |
| $\kappa \gt 1/2$ | $\epsilon N_{\rm od}\to\log(2\kappa)/2$ | $\epsilon N_{\rm ev}\to\log(2\kappa)/2$ |
| $\kappa=1/2$ | 有界 | 对数发散，含 Lambert-$W$ 修正 |

令

$$
\rho=\max_i|2r_i-1|,\qquad c_0=-\log\rho \gt 0,
 \qquad m=\#\{i:|2r_i-1|=\rho\}.
$$

在临界控制下，

$$
N_{\rm ev}
 =\frac{1}{c_0}W\!\left(\frac{mc_0}{2\epsilon}\right)+O(1)
 =\frac{\log(1/\epsilon)-\log\log(1/\epsilon)+\log(mc_0/2)}{c_0}+O(1).
$$

这里 $W(x)e^{W(x)}=x$。实根层面的误差可做到 $o(1)$，偶数格点取整后只能一般地写 $O(1)$。当 $\epsilon=0$ 且控制恰临界时，充分大偶数长度仍有指数小的纠缠，尽管极限为零。

还可同时令 $\kappa_\epsilon=1/2+\delta_\epsilon$、$\delta_\epsilon\to0$，并定义

$$
\ell_\epsilon=-\log(1-2\epsilon),\qquad
 n_0=\frac{\log(1+2\delta_\epsilon)}{\ell_\epsilon}.
$$

实偶数根满足

$$
x_\epsilon=n_0+\frac1{c_0}
 W\!\left(\frac{mc_0}{\ell_\epsilon}e^{-c_0n_0}\right)+o(1).
$$

该式沿每条联合趋零序列成立，包括 $n_0 \lt 0$ 的亚临界路径；不是只对一个固定噪声比例成立。

# 7. 原有结论仍保留

英文稿附录 A、P 完整保留以下结论及证明。

1. 任意有限维严格 Choi 正定信道，正逆两序开关对全部固定输入无关控制最终 EB，并有显式充分截止界。
2. qubit 的完整十二维保迹 Choi 仿射空间内，半径 $1/40$ 的中心球对每个 $n\ge2$ 和全部固定控制都 EB，同时平衡控制的次序见证至少为 $109/400$。见证非零不保证参考与接收方仍纠缠。
3. 周期 rank-two 边界附近的原对称 Pauli 族 $p_\epsilon=(\epsilon/2,(1-\epsilon)/2,(1-\epsilon)/2,\epsilon/2)$ 具有奇偶分离；该族的偶数截止满足 $\epsilon N_{\rm ev}\to\operatorname{arsinh}(1)$。这个基点非 primitive，参数也不同于第 6 节的单个缺失质量，不能直接代入本次 primitive reset 定理。
4. primitive rank-three Pauli 反例在每个 $n\ge2$ 保留非零旗标恒等分支；既有两次蒸馏机制的文献归属继续保留。

非 EB 一侧不被反向解释为正的无辅助容量。 本文也不否定更丰富的循环排列、递归 superswitch 或不同 time-flip 资源。

# 8. 证据、归属与进一步阅读

一般量词由书面证明承担。有限核验包括原脚本 562 项重跑、41 项结构精确证书、1815 项 Pauli 卷积比较、384 组直接 Kraus 枚举的完整谱与负性比较，以及独立审读者的有理矩阵重算和联合极限高精度诊断。最大规模的普通测试没有替代无限长度或全部信道的证明。作者证书的另一个非 unital 参数例与正文 C18 不同；C18 的常数已有单独的独立精确重算。

没有声称完成 Lean 内核验证或外部同行评议，也不把有限检索当作全球优先权证明。Wu 等正式期刊全文未独立取得，涉及其具体命题措辞时仅依据明确读取的 arXiv:2407.02726v1。英文稿逐项区分已知工具、最近邻结论和本次操作性增量。

主要阅读入口如下：

- **完整论证**：同目录 `manuscript.en.md` 与 `manuscript.en.pdf`；Theorem S.1、Corollary S.2、Theorems C.2/C.4、Proposition C.3、Theorem L.2 及附录 A、P。
- **原始一般增强问题与 Pauli 分支**：Wu 等，[arXiv:2407.02726v1](https://arxiv.org/html/2407.02726v1)。
- **矩阵乘积态反射与混合传递先例**：Pollmann 等，[PRB 81, 064439](https://doi.org/10.1103/PhysRevB.81.064439)；Cirac 等，[RMP 93, 045003](https://doi.org/10.1103/RevModPhys.93.045003)。
- **不同的输入输出方向资源**：Liu、Yang、Chiribella，[NJP 25, 043017](https://doi.org/10.1088/1367-2630/acc8f2)。
- **控制环境碰撞研究**：Molitor 等，[Communications Physics 7, 373](https://doi.org/10.1038/s42005-024-01843-y)。其重复次数是两槽开关之后的环境碰撞数，与本文的基础信道词长不同。
- **已知高维例子**：Werner、Holevo，[JMP 43, 4353–4357](https://doi.org/10.1063/1.1498491)，原稿式 (6)–(7)。
