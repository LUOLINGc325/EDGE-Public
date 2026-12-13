# 谱估计与解析补充

[返回正文](paper.md) · [附录目录](README.md)

## 1　单端与低能量段

[单端计数](single.md) 逐块主序可用下述归纳复核。M 粒子输入加 k 粒子的未归一放大块为
$A_{M,k}(\rho)=\sum_{|\alpha|=k}(a^\dagger)^\alpha\rho a^\alpha/\alpha!$。
Ky Fan 范数凸，先取纯字 $\psi$。令 $T|\alpha\rangle=(a^\dagger)^\alpha\psi/\sqrt{\alpha!}$，则 $TT^*=A_{M,k}$。将 $T^*T$ 正规排序得

$$
 T^*T=\sum_{l=0}^{\min(k,M)}
             \binom Ml A_{l,k-l}(\rho_l),\qquad
 (\rho_l)_{\gamma\delta}
   =\frac{\langle\psi|(a^\dagger)^\delta a^\gamma|\psi\rangle}
          {\sqrt{\gamma!\delta!}\binom Ml}.
$$

这里 l 粒子约化为 Gram 矩阵的转置，正且迹一。具体地，矩阵元 $(\alpha,\beta)$ 中缩并多指标 t 后取 $\gamma=\alpha-t,\delta=\beta-t$，系数为 $\sqrt{\alpha!\beta!}/(t!\gamma!\delta!)$。$l=0$ 项为恒等，$l>0$ 项添加数严格下降。k 从 0 起归纳，各比较态同取第一方向，右侧比较块在首模数 b 的特征值均为 $\binom bl$，同序故每个 Ky Fan 和同时极大。非零谱传回 $TT^*$，再按损耗后的留存数混合，末块比较态仍同序。此论证容许纠缠及混合字。由此得 单端尾界 的逐端范数上界。用于 (2) 只需首项比值优化，改变门限 $O(\log n)$ 不影响该项。可达性证明中 Chernoff 给上界，无需把单侧上界当作等价式。

[低能量重叠](overlap.md) 的指数取决于两段不同的规模。C 截止使合格标签的迹预算比 $e^{ng(a_C)}$ 小 $e^{-c n\delta}$，拉回阈值 $e^{-a n\delta^2}$ 使谱误差 $O(\sqrt a\,n\delta+a n\delta^2+\sqrt n)$ 可被吸收，a 固定充分小。其余总数尾与阈下误差为 $e^{-\Omega(n\delta^2)}$。不要把直接在联合强逆外面乘 $e^{O(\sqrt{nk})}$ 的老估计外推到 $\delta=Ks$。后一方法只足以降到较粗的窗口。

## 2　无输入截止的谱估计

在[重叠引理](overlap.md)的 (26) 中把投影 P、阈值、维数依次记为 $Z,\tau,D$，令 $R=\operatorname{rank} Z$。先给该证明与[条件位移](translation.md)共同使用的像投影逼近。

单次热通道采用两模真空经双模压缩制备环境及其纯化，再以分束器耦合输入的等距膨胀。像投影是 $I\otimes|0,0\rangle\langle0,0|$ 的高斯酉共轭。单模

$$
 |0\rangle\langle0|=\int_{\mathbb C} e^{-|z|^2/2}D(z)\,d^2z/\pi.
$$

两边在相干态上的对角元均为 $e^{-|u|^2}$，乘 $e^{|u|^2}$ 后展开即定出所有矩阵元。高斯酉把位移变成位移的乘积。因而输出与环境之间有乘积积分表示 $w\int U\otimes Y\,d\mu$，其中 $\mu$ 是概率，因子为收缩，输出因子为 Weyl 位移，标量相位可吸收入 Y。各积分按向量理解，乘积用 Fubini，质量上界 w 在加法与乘法下分别相加与相乘。用 $P_i$ 表示第 i 个单次像投影，则 $J=\sum_i(I-P_i)/n$ 的质量至多 5，谱在 $\ell/n$ 的网格上，零谱投影为整体像投影。

对 $1\le k\le n/2$，令 $u_r=2^r k/n$，从 $r=0$ 取到 $u_r\le1/2$ 为止。取 $d_r=\lceil3k/\sqrt{u_r}\rceil$，用第一类 Chebyshev 多项式构造

$$
 q_k(x)=\prod_{l=1}^k(1-nx/l)
 \prod_r\frac{T_{d_r}((1+u_r-2x)/(1-u_r))}
 {T_{d_r}((1+u_r)/(1-u_r))}.
$$

零点值为一，前 k 个正网格值为零。各归一化因子在 $[0,1]$ 上模至多一，在 $x\ge u_r$ 时至多 $2e^{-6k}$，因 $\operatorname{arcosh}((1+u)/(1-u))\ge2\sqrt u$。余下网格点令 l 为满足 $u_l\le x$ 的最大下标，第一积为绝对值 $\binom{nx-1}k\le(4e\,2^l)^k$。合并得误差至多 $e^{-2k}$。次数为 $O(\sqrt{nk})$，系数绝对值和至多 $\binom{n+k}k15^{\sum_r d_r}$，由三项递推和仿射变换系数和至多 7 即得。故 $q_k(J)$ 的质量为 $\exp(O(\sqrt{nk}))$，因为 $k\log(e(n+k)/k)=O(\sqrt{nk})$。当 $k>n/2$ 改用精确乘积，质量至多 $4^n$。

**返回空间的熵。** 记等距的 n 次幂为 W。

秩界 (26) 只需单个热衰减边缘。真空投影的 Weyl 积分总变差为 2，热纯化用两个真空模，局部界 4。像投影的低阶逼近在第 k 层误差 $\le e^{-2k}$，总变差 $\le e^{C\sqrt{nk}}$，第 n 层精确。对秩 R 的 Z，先按有限正交基截尾再正交化，算子误差 $\le\tau/2$。在原 D 维见证空间上返回向量 $WW^*(Z\otimes I)Wu$ 范数至少 $\tau/2$，故返回子空间仍为 D 维。用[单端计数](single.md)的母函数取 $0<z<1$，若截尾后支持于 q 不超过 b，则输入总数 $\ge l$ 的截出概率至多
$z^{-b}(1+v(1-z))^{-n}[1-\eta(1-z)/(1+v(1-z))]^l$。
取伴随给全部返回态有限能量。

共用正算子 $B=\sum_{k=1}^n2^{-k}\int U Z U^*d\mu_k$ 的迹至多 R。任一归一化返回向量在 B 的 $[0,e^{-x}]$ 输出谱质量至多

$$
 4\tau^{-2}\left(\varepsilon_k+\exp(C\sqrt{nk}+(k\log2-x)/2)\right)^2 ,
 \qquad \varepsilon_n=0,\quad\varepsilon_k=e^{-2k}\ (k<n).
$$

选 $x_k=(2C+6)\sqrt{nk}$，从 $\lceil1+\log(1/\tau)\rceil$ 逐层积分，最后用精确层。起层超过 n 时只用精确层并将起点增加 $2\log(1/\tau)$。得 $O(\sqrt{n(1+\log(1/\tau))}+\log(1/\tau))$。对返回空间均态用 Gibbs 不等式及固定的热熵定理即可。这一步只把外部熵定理作为输入。

## 3　后验方向与两个无限维补证

[粒子熵](row.md) 的弱熵上界只损 $O(\log n)+O(ne_C)$，强熵下界的 Fano 项为 $O(1)+O(ne_B)$。EPnI 在行平均正熵点局部反演。真空强端向前延伸用 $g(\kappa z)\ge\kappa g(z)$，再用粒子熵离散凹性，故无额外对数损失。热强端在正温短段以逐字 $x=0$ 套用[整行异频位移(15)](directions.md)，插入的短段两端温度正，常数可取固定。正文中 r 的改变只放大这些起始误差。以下两处给相干插值与相干混合所需的解析论证。

**(i) [相干插值(C3)](coherent.md) 的迹极限。** 把标签和环境作为列指标，令 R 的列来自 $W_X\sqrt{\theta_X}$，$A_j$ 的列来自 $W_X a_j\sqrt{\theta_X}$，用相同测度和环境基。$RR^*=\rho$，$A_jR^*=C_j\sqrt\rho$，后式用 R 的极分解，$\sum_j\|C_j\|_2^2\le{\cal E}_{\rm res}$。对式 (C2) 先用 $L_H=\min(-\log\rho,H)$，减掉常数后有限秩，正谱向量由能量矩属于产生湮灭算子的定义域。迹换序后的两项受
$2\sqrt{{\cal E}_{\rm res}}(\sum_j\|[a_j,L_H]\sqrt\rho\|_2^2)^{1/2}$
控制。谱基内截断对数差的绝对值不增。以 i 为列、l 为行，用
$\lambda_i/[(1-z)\lambda_i+z\lambda_l]\le1/(1-z)$，Minkowski 给第二因子（平方和开根部分）

$$
 \le\sqrt n\int_0^1\sqrt{\frac{N_\rho(z)}{1-z}}\,dz
 \le \pi\sqrt{\frac n{1-k^2}} .
$$

最后用环境位移 $N_\rho(z)\le1/[v_t+(1-k^2)z]$。这也给加权交换子的谱级数可支配极限。固定 n 有热底 $0\le L_H\le C_n(1+N)$，位移有界，$\rho'$ 的数基矩阵元有指数尾，故左侧迹也趋于所需值。固定 n 的常数只用于取极限。所得熵误差每模 $O(\sqrt{{\cal E}_{\rm res}/n})$ 足够。

**(ii) [相干混合§2](mixture.md) 的二阶余项。** 相干位移后不再有[抽头微分](tap-calculus.md) 中有限带宽。固定 n 在正温局部区间写 $b_v=v/(1+v)$，缩小区间后选
$\max b_v<b<\sqrt{b'}$ 且 $0<b'<\min b_v$。用 $Q=(1-b')^n(b')^N$。位移有界的正温热态的正相干高斯密度逐点下界为固定倍的较冷高斯，故条件输出和凸插值均 $\ge c Q$。又 $\operatorname{Tr} b^{-N}\sigma$ 一致有限，由 Poisson 母函数作高斯积分。矩阵元的绝对值至多 $C_n b^{(|p|+|q|)/2}$。按有界振幅展开异频贝叶斯权及其一阶差商，额外因子至多为高斯读数范数的指数线性函数乘多项式。

在 BKM 二次型的 resolvent 积分中，用 $\rho\ge cQ$ 分别控制左右逆，Hilbert–Schmidt 范数由两侧收缩控制。用准确积分

$$
 \int_0^\infty\frac{d\xi}{(cQ_p+\xi)(cQ_q+\xi)}
 =\frac{\log Q_p-\log Q_q}{c(Q_p-Q_q)}
 \le\frac1{c\sqrt{Q_p Q_q}},
$$

等点取极限。故平方和受常数倍 $(b/\sqrt{b'})^{|p|+|q|}$ 乘上述可积读数因子控制，固定 n 可求和。这给差商极限与对读数积分交换，微温也逐 n 合法。统一渐近只经环境界。由 (M1) 的 q 粒子返回率 $\kappa^q$ 推得 (M2)，对 $z$ 加权取一侧差商给 $e_2'+2e_2\ge e_1'+e_1$。代入 条件振幅 的 (P5) 后 (M3) 的系数 $(1-a\ell_a)/[(1+a)\ell_a\,a\ell_a]>0$，在任意固定内部区间均适用。

## 4　坏空间、剪谱及扰动

令 $\rho_i$ 是 M 个均匀强端输出，$0\le T_i\le I,\ \sum_iT_i\le K I$，平均漏检为 e。若 $\hat\rho_i\le\rho_i,\hat\rho_i\le aI$，平均失质量 $\le\tau$，则任意秩 R 投影 Q 有

$$
 \operatorname{Tr}Q\bar\rho\le \tau+(\sqrt e+\sqrt{aRK/M})^2.
$$

在 Hilbert–Schmidt 直和中于 $Q\sqrt{\hat\rho_i}$ 之间插 $I-T_i$ 与 $T_i$，用 $T_i^2\le T_i$。下列两次调用的精度不同。

* 扰动前 $K=1$。对 B 单字的高谱投影用第 2 节 $D=1,\tau=n^{-L}$，选 $a=\exp[-ng(v_B)+c n\epsilon_0/3]$。若质量大于 $\tau$，秩至多 $1/a$，与谱下界矛盾。若 $a\ge1$ 无须剪。故所有秩 $\le\exp[ng(a_B)-cn\epsilon_0]$ 的测试质量为 $O(e_B+n^{-L})$，$a_j=v_j+\eta_jx$。C 的低秩投影用原模拟器拉回，谱阈值 $n^{-L}$，第 2 节及热熵函数的 1-Lipschitz 性使秩缺口在 B 保留固定比例。先取相应较小 c 再作 B 剪谱。
* 扰动后取 $\tau=(\log n)^{-2},\ a=\exp[-ng(v_B')+\sqrt n(\log n)^{1/3}]$。第 2 节损失 $O(\sqrt{n(1+\log\log n)})$，严格小于所留差额。模拟位移可移入逐字标量输入，仍可取 $D=1$。正文的 $K=\exp(o(ns))$，$e=o(1)$，在均态的 $n^2 aK/M$ 以上谱剪掉 $o(1)$，保留平滑最小熵 $n(r_B+g(v_B'))-o(ns)$。

[扰动与测试](tilt.md) 的似然是输出侧乘子。固定损失和增加记录的占据平移一一，不先读出实际信号。故在新律下两级条件方差分别 $O(\log n)$，均值的主项靠输入组数比收敛，给 (T2)。多项式逼近仅用 $\|(F-p)G\|$，不交换 G 与方向计数或 P。真空 C 取 $B_0=B_1=0$，$I_C=(d A_0^2+x A_1^2)/[\eta_C(1-\eta_C)]$，线性目标 $[(\alpha-1)x A_1-d A_0]/\eta_C$ 的单位对偶范数仍为 $T_C$。在 B 真空同样删去热变量。

## 5　两个次序下的谱漂移

**顺序。** [有限方向网§§3–4](labels.md) 把 e 与单个舍入复数记为标签 L。总熵 $o(n)$，舍入误差通过环境位移送入，迹距 $O(s)$。这避免对发生元直接乘 $\sqrt n$。只对条件均态用此聚合，私译按原字平均。用[位移传秩](translation.md) 的返回法，环境程序振幅平方 $O(\log n)$，截断到足够大的常数乘 $\log n$ 光子，维数 $d_0=\exp(O(\log^2 n))$。需要共用参考时展开矩阵元，即使用 $d_0^2$ 项也只损 $o(ns)$。近一接受使平均返回权趋一，归一后的标签 Holevo 仍 $o(n)$。在[真空退化器](vacuum.md) 先补微温，环境代价 $O(n^{-3})$。中段 $\int G_1=o(1)$ 由 Holevo 耗散，位移熵导数积分在 $z<\epsilon$ 用 $\int_0^\epsilon\sqrt{G(z)}dz\le C\sqrt\epsilon$，其余用 $\sqrt{G_1\log(1/\epsilon)}$。先 n 大后 $\epsilon$ 小，熵差为 $o(ns)$。两侧用同一热半群，得到秩下界。

**反序。** 在 $v_B/\eta_B=v_C/\eta_C>0$ 且扰动使 B 噪声比更大时，按 [反序噪声§1](order.md) 走两条纯损耗轨道，中间正热扩散量 $O(s)$。不向 EPnI 代入负温。原行熵误差为 $O(nr)$ 时，有限方向网 §4 所用聚合条件熵仍为 $ng(a_t)+o(n)$，这一步只需小于线性阶。热参考 KL 为 $o(n)$，位移后四次数矩 $O(n^4)$，由二元 KL 和一致可积性给 (R3) 的前两项。第三项还可直接取 $e=\mu/\|\mu\|$，零向量任取，$0<c<\inf\ell_a$。在去中心的条件态对热参考使用 Gibbs 变分式，

$$
 c\,\mathbb E\langle N_e\rangle_{\rm cent}\le
 \mathbb E D+\sup_a\log[1-a(e^c-1)]^{-1}=o(n).
$$

再用 $\|\mu\|^2=O(n)$ 即得。

[谱扩散](spectrum.md) 只需带符号的 $\int_I e_1=o(1)$，由纯损耗熵率沿 t 积分及端点熵逼近给出。确切地，非负条件残差
$b_{\rm cent}-a+(a+z)^2(\mathbb E N-N_*)$
乘 $z/(a+z)^2$ 积分即为 $o(1)$。均态与条件分数差用 $\int_I G_1=[\chi(t_0)-\chi(t_1)]/n$。中间谱段由此及 (R3) 作 Gram 比较，端段保留原权用正温环境界，误差为 $O(\epsilon n)$。对 $b=ns$，(Q3) 中 $\lambda F((-\log\lambda-D)/b)$ 的二导为 $-(F'-F''/b)/(b\lambda)$，扩散跳率配对给原正号。谱插值误差与二阶项均 $O(n/b^2)$，$D'_v=n\ell_a+O(ns)$ 抵消一阶漂移。乘 $O(s)$ 并积分后为 $o(1)$。因此低惊奇高质量从低温传到某个内点高温，在 B 侧用顺序支反证秩不足。两种次序可按子列分别处理。这一段未要求固定 Fisher 方向使模拟器保持原有次序。
