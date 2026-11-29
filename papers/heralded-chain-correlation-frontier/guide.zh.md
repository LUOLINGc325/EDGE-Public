# 中文学术导读：量子中继中的相关源、精确界与记录不可区分性

对应[公开论文](paper.md)。

## 阅读目标

这项研究讨论一个具体问题：**即使每条量子链路的完整状态都已知，且中间测量的记录统计完全符合独立源预测，能否据此保证筛选后的端点仍然纠缠？**

答案取决于对不同链路之间相关性的限制，以及接受哪些测量结果。本文给出相同isotropic链路边际下的精确最坏情形界，并构造局部状态与全部记录分布均相同、接受后输出却不同的两种源。本导读面向具备线性代数和概率基础的读者；完整量词、边界与证明见同题英文论文。

## 一、需要区分的三种信息

设有$n\ge2$条基本链路，第$j$条连接系统$A_j,B_j$，各单系统维数为$d\ge2$。记$D=d^2$，理想最大纠缠态及其投影为

$$
|\Phi\rangle=\frac1{\sqrt d}\sum_{a=0}^{d-1}|a,a\rangle,
\qquad P=|\Phi\rangle\langle\Phi|.
$$

首先研究每条完整链路边际都相同的情形：

$$
\omega_d(F)=FP+\frac{1-F}{D-1}(I_D-P).
$$

$F$是相对理想Bell态的保真度。已知这些边际，意味着每条链分别进行完整状态层析所得的密度矩阵都确定了；它仍不能确定总状态$\rho$。独立源对应$\omega_d(F)^{\otimes n}$，而研究中的不确定性集合包含所有具有这些边际的全局密度矩阵。

密度矩阵须半正定且迹为1，边际由偏迹得到。类比概率论，给定各随机变量的分布并不确定其联合分布；这里还要允许量子相干，因此不能用一张经典相关概率表代替所有合法源。论文的反例均明确构造成满足这些条件的物理密度矩阵。

中间节点对$B_j,A_{j+1}$实施理想Bell测量。先固定接受一个完整记录，例如每个节点均得到$\Phi$。其未归一化收缩记为$K$，并令

$$
Q=K^*K,\quad R=K^*PK,\quad
p=\operatorname{tr}(\rho Q),\quad t=\operatorname{tr}(\rho R).
$$

$p$是该记录的概率，$t$是未归一化目标Bell权重；只有$p \gt 0$时才定义条件保真度$f=t/p$。独立Bell对角源的该记录概率为

$$
q=D^{1-n}.
$$

因此，**局部密度矩阵、跨链路相关性、条件化所用的记录**是三个不同层面的信息。筛选后的除以$p$操作，使小概率分支中的差异可能远大于筛选前差异。

## 二、指数维状态空间怎样压缩为两个矩阵

Bell态用群$G=(\mathbb Z/d\mathbb Z)^2$中的标签表示。输入Bell字符串$(a_1,\ldots,a_n)$经固定记录收缩后，输出标签为$\sum_j a_j$，振幅绝对值为$D^{(1-n)/2}$。Weyl相位可吸收到输入正交基的坐标中；这只是数学表示，不是额外实施的物理操作。

把字符串按总标签分区，再按非零标签数$k$分层。局部平均Bell投影

$$
H=\frac1n\sum_jP_j
$$

在第$k$层的特征值为$h_k=1-k/n$。总标签为零，以及一个指定非零标签时的字符串数分别为

$$
N_{0k}=\binom nk\frac{(D-1)^k+(D-1)(-1)^k}{D},
\qquad
N_{1k}=\binom nk\frac{(D-1)^k-(-1)^k}{D}.
$$

它们可由“下一标签非零”时的两状态计数递推直接证明。零总标签的有效权重是$J_0=\{0,2,\ldots,n\}$，非零总标签是$J_1=\{1,\ldots,n\}$，各有$n$项。设$M=D^{n-1}$，定义

$$
A_r=\operatorname{diag}(h_k:k\in J_r),
\qquad (u_r)_k=\sqrt{N_{rk}/M}.
$$

**完整可行域定理**断言：$(F,p,t)$能由具有规定完整边际的物理源实现，当且仅当存在两个$n$阶实对称半正定矩阵$Y,X$以及$z_0,z_1\ge0$，满足

$$
\operatorname{tr}Y+\operatorname{tr}X+z_0+z_1=1,
$$

$$
F=\operatorname{tr}(A_0Y)+\operatorname{tr}(A_1X)
 +(1-1/n)z_1,
$$

$$
t=u_0^TYu_0,\qquad p=t+u_1^TXu_1.
$$

这保留了跨权重层之间的相干。$Y$记录零总标签的有效块，$X$汇总非零总标签的有效块；两个标量保存对$H$有贡献、却被$K$消去的剩余部分。必要性来自保持相关可观测量的正交压缩；充分性则把这些块重新嵌入Bell字符串空间，并补上明确的残差投影。

充分性还有关键加强：每个可行点都能实现为条件输出$\omega_d(t/p)$。所以该描述不是只包含真实区域的松弛，也没有仅匹配局部保真度而遗漏边际的其他矩阵元。固定正的$p$后，可以在此区域内精确优化$t$；矩阵阶数为$n$不等于数值精度或位复杂度与$d$无关。

论文还给出两条异质链的精确区域：只需一个$2\times2$半正定块、一个$3\times3$半正定块和一个非负残差量，即可分别保留$F_1,F_2$。这一结果没有自动推广为任意长异质链的完整解。

## 三、条件保真度的精确边界与正确根

若只规定共同边际$F$，允许成功率在所有$p \gt 0$中变化，最坏条件保真度可写成显式多项式。先在$1-1/n\lt F\lt 1$定义

$$
S_0(F)=\sum_{k\in J_0}\frac{N_{0k}/M}{h_k-F},
\qquad
S_1(F)=\sum_{k\in J_1}\frac{N_{1k}/M}{F-h_k}.
$$

$S_0$在这一区间严格递增，恰有一个零点$\mu$。在$\mu\lt F\lt 1$上，精确下界为

$$
\gamma_{n,D}(F)=\frac{S_0(F)}{S_0(F)+S_1(F)}.
$$

证明把零总标签与非零总标签块分别作秩一减法、加法，构造全空间的算符上界；取$\rho$的期望后得到$f\ge\gamma$。再用两类达到谱上界的向量按特定比例混合，恢复每条完整边际，并以正成功率达到等号。

令$\delta=n(1-F)$，利用部分分式和Newton插值可得

$$
\gamma_{n,D}(F)=g_{n,D}(\delta)
=1-\sum_{j=1}^{n}\frac{D^{j-1}}{j!}
\delta\prod_{k=1}^{j-1}(k-\delta).
$$

必须使用正确分支：$\delta_0=n(1-\mu)$是$(0,1)$中的唯一零点，正保真度边界对应$0\lt \delta\lt \delta_0$。虽然多项式在$\delta=1$也等于零，这个端点不对应$S_0$的零点，不能用它确定物理阈值；多项式也不必在整个$(0,1)$上单调。

完整可达到的保真度集合是

$$
\mathcal F_{n,d}(F)=
\begin{cases}
[0,1],&0\le F\lt \mu,\\
(0,1],&F=\mu,\\
[\gamma_{n,D}(F),1],&\mu\lt F\lt 1,\\
\{1\},&F=1.
\end{cases}
$$

特别地，$F=\mu$时的零下确界**不取到**：若条件保真度恰为零，状态就被迫落入唯一的暗态方向，而该方向的成功率为零。可以让正成功率输出的保真度任意接近零，却不能把零成功率暗态称为已经得到的条件输出。

## 四、两条qubit链的具体数值

$n=2,d=2$时，$\mu=3/4$，高保真分支简化为

$$
\gamma_{2,4}(F)=(2F-1)(4F-3).
$$

取每条完整边际保真度$F=0.9$，三种源类给出不同答案：

| 对源的限制 | 条件输出保真度 | 对应记录概率 |
|---|---:|---:|
| 任意兼容全局相关源的最坏情形 | $12/25=0.48$ | 达界构造为$13/66$ |
| 任意相关、但已在乘积Bell基中对角的源的最坏情形 | $4/5=0.8$ | $1/4$ |
| 两条边际状态的独立张量积 | $61/75\approx0.8133$ | $1/4$ |

isotropic态可分当且仅当$f\le1/d$。因此第一行的达界输出确实可分，而不只是某个纠缠见证未能检出。这个结论依赖显式构造的输出恰为isotropic态；对任意未知输出，仅有$f\le1/d$不能推出可分。

这一判据的必要方向很直接：任意归一化乘积向量$a\otimes b$满足$|\langle\Phi|a\otimes b\rangle|^2\le1/d$，对乘积态的凸混合仍成立。反方向由$\omega_d(0)$与$\omega_d(1/d)$的有限乘积态分解给出，再取凸组合覆盖中间值。这样，保真度边界与真正的可分性边界被严格连接起来。

共同边际对所有兼容源保证纠缠的精确阈值是

$$
F \gt F_{\mathrm{ent}}(2,2)=\frac{5+\sqrt5}{8}\approx0.9045085.
$$

表中的首行允许优化$p$，不能据它断言在$p=1/4$时仍达到0.48。若记录概率也被固定，应使用前述完整锥区域。

## 五、连全部记录统计都一致，仍可能有条件输出分离

一个较强的定点构造首先保留相同isotropic边际。令$q=D^{1-n}$，可以使每条边际的保真度为

$$
F_{\mathrm{match}}=1-2(1-1/D)q,
$$

并让相关源与对应独立源的指定记录概率都恰为$q$。相关源接受后输出$\omega_d(0)$，独立源的条件保真度却为

$$
f_{\mathrm{ind}}=\frac{1+(D-1)(1-2q)^n}{D}\longrightarrow1.
$$

这个例子的$q$随$n$指数变小。更一般的结果允许预先指定任意非空接受集合$A$，令$q_A=|A|/M$；此时局部态放宽为可能异质的Bell对角状态$\tau_j$。

上面的对照是渐近结论。最小例$n=2,d=2$给$f_{\mathrm{ind}}=7/16$，独立输出自身也可分，不能表述为每个有限参数都有纠缠与可分的分离。

设$Q_s$为完整记录$s$的投影，$Q_A=\sum_{s\in A}Q_s$，$|I\rangle=|\Phi\rangle^{\otimes n}$。构造

$$
|\chi_A\rangle=Q_A|I\rangle/\sqrt{q_A},
\qquad |\psi_A\rangle=(I-Q_A)|I\rangle,
$$

$$
\rho_A=|\psi_A\rangle\langle\psi_A|
 +\frac{q_A}{D-1}\sum_{r\ne0}
 W_r|\chi_A\rangle\langle\chi_A|W_r^*,
$$

其中$W_r$只作用在最左端，把理想Bell态变换到相应非零Bell标签。由于记录投影互相正交，这一源具有如下性质：

- 每条完整边际恰为$\tau_j$，且$F_j=\operatorname{tr}(P\tau_j)\ge1-2q_A$。
- 它与独立源$\rho_{\mathrm{ind}}=\bigotimes_j\tau_j$的**每个**完整记录概率都为$1/M$，包括被拒绝的记录。
- 相关源在每个接受记录上的校正输出都是$\omega_d(0)$，拒绝记录上的校正输出则为$P$。
- 独立源的校正输出与记录无关，且$f_{\mathrm{ind}}\ge1-2nq_A$。

证明不只是比较总体接受率：每个记录的未归一化输出都被逐项确定。完整边际的匹配来自总Bell标签约束下的偏迹恒等式；独立对照确实使用这些相同密度矩阵。

当$q_A$较大时，$1-2q_A$或$1-2nq_A$可能为负，这些下界只是失去信息；实际态仍合法，但不能据此声称局部接近理想。近理想结论需要下一段明确的渐近条件。

固定$d$并选取

$$
|A_n|=\left\lfloor\frac{D^{n-1}}{n^2}\right\rfloor,
\qquad q_{A_n}\sim n^{-2},
$$

则所有局部保真度趋于1，独立源接受后的保真度也趋于1，而相关源接受后的输出始终可分。故这一分离不必依赖指数小的接受概率。但接受率仍趋于零；论文没有给出非消失接受率下的近理想反例。

量词也需保留：对每个事先固定的$A$可以构造相应源，并非同一个源同时击败全部接受规则。一般$A$下的边际未必相同或isotropic，因此此定理不等于把前面的精确共同边际优化推广到所有接受集合。

## 六、全局接近与筛选后分离可以同时成立

用迹距离$T(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1$衡量两状态的可区分性。上述构造还满足

$$
T(\rho_A,|I\rangle\langle I|)
=\frac{q_A+\sqrt{4q_A-3q_A^2}}2,
$$

$$
T(\rho_A,\rho_{\mathrm{ind}})
\le\frac{q_A+\sqrt{4q_A-3q_A^2}}2+2nq_A.
$$

第一式来自暗态与接受部分张成的二维子空间：差算符的该块具有一正一负两个本征值，其他非零本征值的和为$q_A$。第二式结合独立Bell对角源距理想源的距离与三角不等式。

当$nq_A\to0$时，两种全局源的迹距离趋于零；接受后输出之间的迹距离却至少为$1-2nq_A$，因此趋于1。若$q_A\sim n^{-2}$，全局距离的上界为$O(n^{-1})$。这体现了条件化的放大作用，并不与量子通道的迹距离收缩性冲突：接受后又按成功概率归一化，已不是一个保持迹的无条件通道。相关源的无条件校正输出保真度仍为$1-q_A\to1$。

## 七、独立Bell去相干恢复什么保证

在每条链上实施Bell基去相干

$$
\mathcal D(\sigma)=\sum_{g\in G}P_g\sigma P_g,
\qquad P_g=|B_g\rangle\langle B_g|,
$$

并对总源使用乘积通道$\mathcal D^{\otimes n}$。它保持Bell对角的局部边际，消去不同Bell字符串间的量子相干；剩余经典标签仍可任意相关。可用各链独立的新双边Weyl随机化并对种子平均实现。保证针对这个平均通道及指定Bell记录，不包括再次按每个随机种子条件化的状态。

去相干后，每个Bell字符串对指定记录有相同概率，条件化不再改变标签分布。所有标签都为零必然使输出标签为零，故并集界给出

$$
f\ge\max\{0,1-n(1-F)\}.
$$

通过全零字符串、均匀单错误字符串，以及全非零且总标签非零的字符串构造，可以在全部$F\in[0,1]$上达到此界，且达界输出isotropic。因此精确纠缠保证为

$$
F \gt 1-\frac{1-1/d}{n}.
$$

相比之下，固定$d$时，未去相干的精确共同边际容错量满足

$$
1-F_{\mathrm{ent}}(n,d)
\sim(1-1/d)(d^2-1)d^{-2n}.
$$

前者是精确的$1/n$尺度，后者是指数尺度。比较的是给定信息下两种源类的**最坏保证**，并不意味着去相干改善每一个具体源，也未证明它在所有LOCC预处理方案中最优。

## 八、相关文献、核验性质与适用边界

独立输入中继链的近似误差和记录依赖性已有专门研究[1,7]；本文固定局部密度矩阵后允许任意兼容的全局源，改变的是信息模型。Bell测量的设备无关认证研究[2,3]处理不同的信任与源假设。isotropic兼容性和对称约化[4]、相干误差随机化[5,6]均为既有方法；本文使用这些背景，并对本文指定模型给出可实现的边界和反例。

书面推导辅以精确有理恒等式、有限维计算基构造、偏迹和谱计算。有限数值通过不能代替所有参数的证明，也不构成Lean内核验证或外部同行评议。阅读结论时还应保留：测量是理想且可信的；一般源允许全局量子相关；“局部层析”不含跨链路联合测量信息；一般接受集合结论没有给出其完整最优区域；有限样本误差、非理想探测、制备局域性、密钥率及非消失接受率仍需另行分析。

## 参考文献

编号与英文全文一致，以下区分期刊论文与作者预印本。

[1] B. Davies, G. Avis, S. Wehner. *On the accuracy of twirled approximations in repeater chains*. arXiv:2509.16689v1 (2025). [作者全文](https://arxiv.org/html/2509.16689v1)。

[2] J.-D. Bancal, N. Sangouard, P. Sekatski. *Noise-Resistant Device-Independent Certification of Bell State Measurements*. Physical Review Letters **121**, 250506 (2018). [DOI](https://doi.org/10.1103/PhysRevLett.121.250506)；技术比较所用作者版本为arXiv:1807.04941v1。

[3] M.-O. Renou, J. Kaniewski, N. Brunner. *Self-Testing Entangled Measurements in Quantum Networks*. Physical Review Letters **121**, 250507 (2018). [DOI](https://doi.org/10.1103/PhysRevLett.121.250507)；所用作者预印本为arXiv:1807.04956v2，不将其视为与期刊版逐字相同。

[4] P. D. Johnson, L. Viola. *Compatible quantum correlations: Extension problems for Werner and isotropic states*. Physical Review A **88**, 032323 (2013). [DOI](https://doi.org/10.1103/PhysRevA.88.032323)；作者版本arXiv:1305.1342v3。

[5] J. J. Wallman, J. Emerson. *Noise tailoring for scalable quantum computation via randomized compiling*. Physical Review A **94**, 052325 (2016). [DOI](https://doi.org/10.1103/PhysRevA.94.052325)；作者版本arXiv:1512.01098v3。

[6] A. Winick et al. *Concepts and conditions for error suppression through randomized compiling*. arXiv:2212.07500v1 (2022). [作者预印本](https://arxiv.org/abs/2212.07500)。

[7] J. Freund, J. Miguel-Ramiro, J. Wallnoefer, W. Duer. *Limitations of Error Model Approximations in Quantum Network Simulation*. arXiv:2607.00998v1 (2026). [作者全文](https://arxiv.org/html/2607.00998v1)，技术比较涉及Section IV.2和Appendix B。
