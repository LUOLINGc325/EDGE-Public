# 稳健 Hellinger 检验：有限样本等价、逐对阈值与临界样本代价

对应[公开论文](paper.md)。

本文是一份中文详细研究说明，按问题、结构定理和证明机制组织，便于理解各个结论之间的联系；它不是英文学术稿的逐句翻译。

## 一、问题、距离与统一性

给定两个不同的已知模型 $P_0,P_1$，观测来自一个未知但固定的分布 $Q$。目标是在模型可能失配时判断哪个模型更接近 $Q$。全文使用平方 Hellinger 距离：

$$
\begin{aligned}
H^2(P,Q)
&=\frac12\int(\sqrt p-\sqrt q)^2\,d\mu\\
&=1-\int\sqrt{pq}\,d\mu.
\end{aligned}
$$

其值在 $[0,1]$ 内；未平方的 $H$ 满足三角不等式。共同支配测度 $\mu$ 是实验中固定的一部分，模型和所有允许目标均相对于它有密度。允许目标在两个模型密度同时为零的区域上有质量，不要求密度具有正下界。

给定 $\gamma \gt 1$，承诺集合为

$$
\mathcal H_i(\gamma)
=\{Q:\gamma H^2(Q,P_i)\le H^2(Q,P_{1-i})\},
\qquad i=0,1.
$$

严格承诺集合 $\mathcal H_i^ \gt (\gamma)$ 将其中的弱不等式改成严格不等式。由于模型不同，两类承诺不相交；模型 $P_i$ 自身属于第 $i$ 类。较小的 $\gamma$ 接纳更多失配目标，因此要求更强的稳健性。这里的系数乘平方距离；采用 $\eta H$ 约定的结果应通过 $\gamma=\eta^2$ 换算。

检验可随机化。令 $\varphi_n\in[0,1]$ 表示报告第 1 类的概率，最大错误定义为

$$
\mathcal E_n(\varphi_n)=
\max\left\{
\sup_{Q\in\mathcal H_0}E_{Q^{\otimes n}}\varphi_n,\ 
\sup_{Q\in\mathcal H_1}E_{Q^{\otimes n}}(1-\varphi_n)
\right\}.
$$

“固定模型对可测试”要求：对每个误差水平 $\delta \gt 0$，存在有限样本量和检验，对承诺内全部 $Q$ 同时保证误差不超过 $\delta$。样本量可依赖已知模型对，不能依赖未知目标。普适可行则要求这个性质对每个允许的模型对成立。一次实验从同一个 $Q$ 独立同分布抽样，不是每次观测重新选取目标。

下面的完整逐对分类假设有限测度

$$
\nu=P_0+P_1
$$

没有原子，即每个正测度集合都可分出测度严格介于零与原集合之间的可测子集。该假设只约束模型支持的部分。环境测度 $\mu$ 以及目标在模型共同零集上的质量仍然可以有原子。

## 二、核心结构：每个有限实验都可无损凸化

令 $u=\sqrt{p_0}$、$v=\sqrt{p_1}$、$c=\gamma-1$，并定义

$$
\begin{aligned}
h_0&=\gamma u-v,& a_0&=(h_0)_+,\\
h_1&=\gamma v-u,& a_1&=(h_1)_+.
\end{aligned}
$$

原承诺可以写成带符号的亲和度约束：
$\int h_i\sqrt q\,d\mu\ge c$。
若只保留正部，就得到较大的集合

$$
\mathcal K_i(\gamma)
=\left\{R:\int a_i\sqrt r\,d\mu\ge c\right\}.
$$

直接丢弃负部通常只能证明包含关系。这里的结构定理更强：对于每个固定有限 $n$，原问题与正部问题具有相同的样本律闭凸包。具体记

$$
\mathfrak C_n(\mathcal A)
=\overline{\operatorname{conv}}^{\,\mathrm{TV}}
\{R^{\otimes n}:R\in\mathcal A\},
$$

其中闭包使用总变差距离。则在 $\nu$ 无原子的条件下，

$$
\begin{aligned}
\mathfrak C_n(\mathcal H_i^ \gt )
&=\mathfrak C_n(\mathcal H_i)\\
&=\mathfrak C_n(\mathcal K_i),
\qquad i=0,1.
\end{aligned}
$$

这一等式在优化检验之前就成立。因为有界统计量的期望对混合是仿射的、对总变差收敛是连续的，所以**每个给定的有限样本检验**，在三种对应目标类上的最坏错误完全相同。结论不只是最优风险相同，也不只是大样本近似。

正部集合还是显式的普通 Hellinger 球。设

$$
\frac{dP_i^+}{d\mu}
=\frac{a_i^2}{\|a_i\|_2^2},
\qquad
\rho_i^2=1-\frac{c}{\|a_i\|_2}.
$$

便有

$$
\mathcal K_i
=\{R:H^2(R,P_i^+)\le\rho_i^2\}.
$$

写 $s=H^2(P_0,P_1) \gt 0$，可验证
$\|a_i\|_2\ge c+s \gt c$，故球心和半径都有定义，且 $0 \lt \rho_i^2 \lt 1$。

这里没有声称原目标集合逐点相等，也没有给出把每份原始数据直接变换为另一实验数据的映射。相等的是乘积律在有限混合与总变差极限下形成的集合。尤其不能把它误写成允许不同观测坐标分别选取目标的模型：混合始终作用于整个 $Q^{\otimes n}$，一个目标一旦选定，就生成全部观测。

## 三、为什么负部能在有限样本中被隐藏

结构定理的关键是一个可实现性引理。给定密度 $r$ 和平方可积函数 $h$，设

$$
A=\int h_+\sqrt r\,d\mu \gt c.
$$

若 $R$ 在负区域 $E_-=\{h \lt 0\}$ 上无原子，那么任意固定有限样本量下，都能用严格满足
$\int h\sqrt q\,d\mu \gt c$
的目标密度构成有限先验，使样本混合律任意接近 $R^{\otimes n}$。

构造保留 $E_+=\{h\ge0\}$ 上的密度。将 $E_-$ 分为 $N=KL$ 个等 $R$-质量单元，随机选取其中 $K$ 个，令其并集为 $S_J$，并定义

$$
q_J=r\mathbf1_{E_+}+Lr\mathbf1_{S_J}.
$$

每个 $q_J$ 的总质量仍为一。负区域原有的质量被集中到随机位置，密度放大 $L$ 倍；平方根只放大 $\sqrt L$ 倍。若
$D_-=\int h_-\sqrt r\,d\mu$，随机负贡献 $Z_J$ 满足

$$
\int h\sqrt{q_J}\,d\mu=A-Z_J,
\qquad E Z_J=\frac{D_-}{\sqrt L}.
$$

先把 $L$ 选得足够大，就能使绝大部分目标满足严格承诺。随后增大 $K$，让有限样本重复落入同一细分单元的概率很小。在没有重复单元时，随机子集产生的单元序列与原 $R$ 抽样产生的序列具有相同的条件分布，因而未筛选先验满足

$$
\operatorname{TV}(\widetilde M_n,R^{\otimes n})
\le\binom n2\left(\frac1K+\frac1N\right).
$$

删去不满足承诺的少量先验成员，只会增加不超过被删先验概率的总变差误差。两个误差都可任意小。若原正部亲和度恰好等于 $c$，先把 $R$ 与球心 $P_i^+$ 作极小比例混合，就能得到严格余量，再取极限。

原问题中 $\{h_i \lt 0\}\subset\{p_{1-i} \gt 0\}$，所以任意目标在该负区域上的有限测度都受 $\nu$ 支配，继承无原子性。共同零集不必细分，原有质量保持不变。这解释了为何只需要 $\nu$ 无原子，而不需要整个环境无原子。

所有先验都只在开始时选择一次目标。分区及先验可依赖固定的 $n$ 和所需近似精度；模型、共同支配测度和系数不变。证明没有要求一个分区同时适用于所有样本量。

## 四、三积分给出可测试性的充要判据

为简化记号，写 $a=a_0,b=a_1$。只需计算

$$
\alpha=\int a^2\,d\mu,\qquad
\beta=\int b^2\,d\mu,\qquad
\chi=\int ab\,d\mu.
$$

令

$$
\begin{aligned}
D&=\alpha+\beta-2\chi \gt 0,\\
\theta_*&=\operatorname{clip}_{[0,1]}
\frac{\beta-\chi}{D},\\
f&=\theta_*a+(1-\theta_*)b,\qquad m=\|f\|_2.
\end{aligned}
$$

这是从原点到两函数所张成线段的最短距离，因为

$$
\|\theta a+(1-\theta)b\|_2^2
=\beta+2(\chi-\beta)\theta+D\theta^2.
$$

于是一般情形只需把截断后的 $\theta_*$ 代入二次式；只有极小点在内部时，才可直接使用

$$
m^2=\frac{\alpha\beta-\chi^2}{D}.
$$

投影性质给出 $\langle a,f\rangle,\langle b,f\rangle\ge m^2$，并导出

$$
m=\max_{\substack{r\ge0\\\int r\,d\mu=1}}
\min\{\langle a,\sqrt r\rangle,\langle b,\sqrt r\rangle\}.
$$

最优密度为 $r_\star=(f/m)^2$。因此两个显式 Hellinger 球相交，当且仅当 $m\ge c$。共同密度出现在两类样本律的闭凸包里时，任意检验的两个最坏错误中至少有一个不小于 $1/2$。无损凸化还说明，这个结论对原来的严格承诺也成立。

反之，若 $m \lt c$，由 $\alpha,\beta\ge(c+s)^2 \gt c^2$ 可知极小点不能在端点，故 $0 \lt \theta_* \lt 1$，并有
$\langle a,f\rangle=\langle b,f\rangle=m^2$。
定义

$$
t_\gamma=
\begin{cases}
\theta_*a/f,&f \gt 0,\\
1/2,&f=0.
\end{cases}
$$

加权 Cauchy–Schwarz 给出

$$
\begin{aligned}
E_Qt_\gamma
&\ge L:=\frac{c^2\theta_*}{m^2},
&&Q\in\mathcal H_0,\\
E_Qt_\gamma
&\le U:=1-\frac{c^2(1-\theta_*)}{m^2},
&&Q\in\mathcal H_1.
\end{aligned}
$$

由于各类分别包含 $P_0,P_1$，必有 $0\le U \lt L\le1$。期望间隔为

$$
G=L-U=\frac{c^2}{m^2}-1 \gt 0.
$$

在 $(L+U)/2$ 处检验经验均值，Hoeffding 不等式保证最大错误不超过 $\exp(-nG^2/2)$。由此得到完整判据：

$$
\boxed{\quad\text{固定无原子模型对可测试}
\iff m_\gamma \lt \gamma-1.\quad}
$$

失败时每个有限 $n$ 的 minimax 最大错误恰为 $1/2$。上界证书本身不依赖无原子性；把证书失败解释为统计不可能性，则确实依赖无原子凸化定理。“三积分”指积分已知后只剩有限维计算，不意味着任意模型积分都能高效求值。

## 五、每个模型对都有唯一临界值

上述判据不仅判断一个给定的 $\gamma$。每个不同模型对都有唯一的标量根

$$
m_{\gamma_{\mathrm c}}=\gamma_{\mathrm c}-1.
$$

在无原子情形下，它就是该模型对的精确临界值，可行系数构成开区间
$(\gamma_{\mathrm c},\infty)$。

唯一性来自两个性质。首先，正部随 $\gamma$ 单调增加，且
$0\le a_{\gamma+h}-a_\gamma\le hu$，对 $b$ 亦然，所以

$$
0\le m_{\gamma+h}-m_\gamma\le h.
$$

因此 $m_\gamma-(\gamma-1)$ 连续且非增。其次，在任何零点处，极小混合权重 $\theta_{\mathrm c}$ 严格位于内部，并且

$$
r_0=
\|\theta_{\mathrm c}u+(1-\theta_{\mathrm c})v\|_2
=\sqrt{1-2\theta_{\mathrm c}(1-\theta_{\mathrm c})s} \lt 1.
$$

用临界权重评估较大系数的线段范数，得到

$$
m_{\gamma_{\mathrm c}+h}
\le(\gamma_{\mathrm c}-1)+hr_0.
$$

所以离开零点后函数立即严格为负，不能出现一段零值区间。结合 $\gamma=1$ 时 $m_1 \gt 0$ 和普适上界，就得到唯一根。

临界值满足

$$
1+(1+\sqrt2)s\le\gamma_{\mathrm c}\le2+\sqrt2.
$$

上端点具有精确分类：

$$
\gamma_{\mathrm c}=2+\sqrt2
\iff p_0=p_1
\quad\mu\text{-几乎处处于 }\{p_0p_1 \gt 0\}.
$$

它不只包括互不相交的支持，也包括“完全相同的共同部分加上互斥剩余部分”。若两密度在某个正测度区域上同时为正且不相等，则其临界值严格低于普适边界。

一个可显式计算的例子是两个单位区间 $A,B$ 上的对称两层密度：

$$
\begin{aligned}
p_0&=\omega\mathbf1_A+(1-\omega)\mathbf1_B,\\
p_1&=(1-\omega)\mathbf1_A+\omega\mathbf1_B,
\qquad \tfrac12 \lt \omega\le1.
\end{aligned}
$$

令 $U=\sqrt\omega,V=\sqrt{1-\omega}$，则

$$
\gamma_{\mathrm c}=\frac{\sqrt2-V}{\sqrt2-U}.
$$

当 $\omega\downarrow1/2$ 时临界值趋于 1；当 $\omega=1$ 时达到 $2+\sqrt2$。若把同样的两个概率向量放在两个真实原子上，情况不同：每个 $\gamma \gt 1$ 都可测试。区间实验允许未知目标在区间内部任意变化，两个原子则没有这种自由度。仅知道模型具有两个密度层次，不能确定实验的可测试边界。

## 六、每对模型自身临界点附近的样本率

令 $N_{\rm pair}(\gamma,\delta)$ 表示该固定模型对达到最大错误 $\delta$ 所需的最小样本量。对于无原子模型对，在

$$
0 \lt h:=\gamma-\gamma_{\mathrm c}\le s/4,
\qquad 0 \lt \delta\le1/8
$$

的范围内，有

$$
N_{\rm pair}(\gamma,\delta)
=\Theta_{P_0,P_1}
\left(\frac{\log(1/\delta)}{h^2}\right).
$$

这里上下界都针对同一对固定模型；隐含常数可依赖这对模型，不能读成只依赖 $s$ 的统一新结论。

显式常数可以写出。设

$$
\begin{aligned}
c_*&=\gamma_{\mathrm c}-1,\\
\tau_*&=\min(\theta_{\mathrm c},1-\theta_{\mathrm c}),\\
M&=\frac{(\gamma_{\mathrm c}/c_*)^2}{\tau_*^2}.
\end{aligned}
$$

另记 $\beta_0=1-r_0 \gt 0$、$C_*=c_*+s/4$。则

$$
\begin{aligned}
N_{\rm pair}(\gamma,\delta)
&\ge\frac{s^2\log(1/\delta)}{48Mh^2},\\
N_{\rm pair}(\gamma,\delta)
&\le
\left\lceil
\frac{2C_*^2\log(1/\delta)}{\beta_0^2h^2}
\right\rceil.
\end{aligned}
$$

上界使用前述线段估计，得到
$c_\gamma-m_\gamma\ge\beta_0h$，从而
$G_\gamma\ge\beta_0h/C_*$，再应用有界分数浓缩。实际检验需要在新的 $\gamma$ 下重新计算最优权重；临界权重只是估计新间隔的工具。

下界在临界共同密度 $r_\star$ 附近构造两个可见分布。以
$\varepsilon=2h/s\le1/2$
为混合比例，分别向两个新的正部球心移动：

$$
R_{i,\varepsilon}
=(1-\varepsilon)R_\star+\varepsilon P_{i,\gamma}^+.
$$

它们已经严格满足各自正部亲和度约束。由于临界权重严格位于零和一之间，$r_\star$ 对相关密度具有足够的共同支撑控制，可证明

$$
D(R_{0,\varepsilon}\Vert R_{1,\varepsilon})
\le\frac{16Mh^2}{s^2}.
$$

样本乘积的相对熵是单次相对熵的 $n$ 倍，测试平均错误至少为相应指数的四分之一。利用有限样本凸化，将这个困难比较实验转回原始严格承诺，就得到

$$
\mathcal R_n(P_0,P_1;\gamma)
\ge\frac14
\exp\left(-\frac{16Mnh^2}{s^2}\right).
$$

因此每个无原子模型对都在自身临界点上出现平方级样本代价，而不仅是某个特殊最坏模型对具有这种现象。

## 七、普适阈值及统一样本界仍然成立

对所有允许的不同模型对取普适要求，可行集合恰为

$$
(2+\sqrt2,\infty).
$$

该结论对一般共同支配实验成立：充分性不需要无原子性，而无原子模型对提供普适不可能性的见证。临界端点是下确界，不能作为普适可行最小值。

令

$$
\Delta_\gamma
=\frac{\gamma^2-4\gamma+2}{\gamma^2}.
$$

对每个 $\gamma \gt 2+\sqrt2$，可以取等权正部分数 $a/(a+b)$，在共同零集取 $1/2$。相应均值到判别阈值的距离至少为 $\Delta_\gamma s/4$，承诺内的方差不超过 $6s$。Bernstein 不等式给出普适错误界

$$
\exp(-ns\Delta_\gamma^2/256).
$$

令 $N_{\rm worst}$ 对所有距离为 $s$ 的模型对取最坏要求，允许各对选择自己的检验。在

$$
2+\sqrt2 \lt \gamma\le3+\sqrt2,
\qquad 0 \lt \delta\le1/8
$$

时，

$$
\begin{aligned}
N_{\rm worst}(s,\gamma,\delta)
&\ge\frac{\log(1/\delta)}{9s\Delta_\gamma^2},\\
N_{\rm worst}(s,\gamma,\delta)
&\le
\left\lceil
\frac{256\log(1/\delta)}{s\Delta_\gamma^2}
\right\rceil.
\end{aligned}
$$

下界可由“共同部分加互斥剩余部分”的固定区间模型实现，其逐对临界值恰好达到普适最大值。常数 $9,256$ 是有效显式界，不是最优前导常数。这个跨模型的统一结论与上一节含模型依赖常数的逐对结论具有不同量词，二者不能互相替代。

## 八、文献关系与结论边界

MBS2026 的最新版明确留下普适精确系数问题，记录了 $2+\sqrt2$ 的下界及 $3+2\sqrt2$ 的充分上界，并使用随机细分构造处理严格低于下界的情形。[1] BR2026 命题 7 的均值界结合反对称性和浓缩，可以推出平方距离系数 $\gamma \gt 5$ 时的普适测试；这是其公式的推论，不应把 MBS2026 记录的数值当作所有后续文献中的最强充分界。[2]

普通 Hellinger 球上的稳健检验、球相交边界和截断平方根似然形状已有文献研究。[3] 本研究的结构性结论是从原始相对拟合承诺到两个显式球的**逐个有限实验、逐个检验保风险归约**，以及由它得到的完整无原子逐对分类和临界样本规律。线段投影、Gram 二次式和经典浓缩工具本身不单独作为新方法主张。一般凸包分离与可检验性刻画已有 Le Cam 等经典工作，并由近期 Larsson、Ramdas、Ruf 的论文继续发展。[4] 凸复合假设的亲和优化检验也已有系统理论。[5] 本文显式计算特定非凸相对类在每个乘积实验中的闭凸包，不把一般凸化原理或指数检验二分视为首创。

非原子范围是必要的实质条件。可数空间中，每个固定不同模型对在所有 $\gamma \gt 1$ 下都可测试：平方根密度差的 $\ell_2$ 尾部可被有限原子集一致截断，再估计有限个原子概率即可。样本量可强烈依赖模型。对一般原子与非原子混合的模型支持，本说明没有给出完整必要充分分类。

目标若被额外限制为光滑密度、具有统一密度上界或只能进行有限分辨率变化，微结构实现可能不再可用，原判据的必要性应重新分析。其他边界包括未知模型估计、依赖观测、多模型选择，以及模型积分的算法成本；本文的统计结论没有自动覆盖这些问题。

## 参考文献

[1] Modak, E., Balakrishnan, S., and Suresh, A. T. *On Robust Hypothesis Testing with respect to the Hellinger Distance*. arXiv:2510.16750v3，2026 年 4 月 20 日版本。[原文](https://arxiv.org/html/2510.16750v3)

[2] Baraud, Y., and Romon, G. *Statistical Inference via T-Posterior Randomised Estimators*. arXiv:2605.03674v2，2026 年 8 月 21 日版本，命题 7。[原文](https://arxiv.org/html/2605.03674v2)

[3] Gül, G., and Zoubir, A. M. *Robust Hypothesis Testing with Squared Hellinger Distance*. EUSIPCO 2014，1083–1087 页，尤其第 2、4 节。[原文](https://www.eurasip.org/Proceedings/Eusipco/Eusipco2014/HTML/papers/1569926589.pdf)

[4] Larsson, M., Ramdas, A., and Ruf, J. *A complete characterization of testable hypotheses*. arXiv:2601.05217v3，2026 年 7 月 23 日版本。[原文](https://arxiv.org/abs/2601.05217v3)

[5] Goldenshluger, A., Juditsky, A., and Nemirovski, A. *Hypothesis testing by convex optimization*. Electronic Journal of Statistics 9:1645–1712，2015。[原文](https://doi.org/10.1214/15-EJS1054)
