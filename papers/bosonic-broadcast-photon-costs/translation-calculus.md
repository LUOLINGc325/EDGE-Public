# 能量连续性与可积 Fisher 分数

[返回正文](paper.md) · [附录目录](README.md)

本文补 [位移传秩](translation.md) 的能量连续性与 (8)–(10) 的微分界。

## 1　能量约束下的 cq 连续性

若两个 cq 系综归一、迹距 $\varepsilon=o(1)$，其量子平均能量都 $\le Kn$，则量子均态熵及平均条件熵各差 $o(n)$。经典标签可测集合任意。以下将迹距视为迹范数的一半。

将量子总数截到 $L=\lceil Kn/\zeta\rceil$，尾质量并入公共擦除态，$\zeta\to0$。各系综平均尾率 $\le\zeta$。在一个条件态，先夹块，熵增至多二元块熵，再丢掉尾归一态的加权熵。以热最大熵和透视凹性平均，熵差至多 $H_2(\zeta)+n\zeta g(K/\zeta)$ 的同阶量。均态相同。截断维数 $d$ 有 $\log d=O(n(1+\log(1/\zeta)))$。有限维平均条件熵的连续性无须标签维数。对两 cq 态取差的正负部分，定义共同混合态

$$
 (\rho+\varepsilon\Delta_-)/(1+\varepsilon)
       =(\sigma+\varepsilon\Delta_+)/(1+\varepsilon),
$$

$\Delta_\pm$ 是归一的正负部分。这些态保持 cq，对两项混合，条件熵与加权条件熵差在 0 与混合旗标的二元熵之间。因 $S(B|Y)$ 在 $[0,\log d]$，两原条件熵的差至多
$\varepsilon\log d+(1+\varepsilon)H_2(\varepsilon/(1+\varepsilon))$。均态是退去标签的同一情形。令 $\zeta=\sqrt\varepsilon$ 即得所述结论。固定 n 时同一证明给趋零连续性。

## 2　严格热流的微分正当性

先固定 n。对每个输入态使用共同的有限光子截断，尾放入真空，再混入固定小权重 $\epsilon$ 的真空。按原标签平均，该近似在迹距趋于原系综，平均能量不增加，由 §1 保持端点熵及输入 Holevo 信息的极限。经有限范数位移和热映射，输出仍有一致有限平均能量，故也保持端点熵极限。以下先对近似态证明 (8)，最终按固定 n 去掉两个近似。

I 是内部闭区间，正热流输出有一个权重 $\epsilon$ 的位移热态分量。对有限范数 $\alpha$，用热态的正相干表示直接有

$$
 D(\alpha)\tau_v^{\otimes n}D(\alpha)^\dagger
  \ge (v'/v)^n e^{-\|\alpha\|^2/(v-v')}\tau_{v'}^{\otimes n},
          \qquad 0<v'<v .
$$

即比较相干振幅上方差 v、均值 $\alpha$ 的高斯密度与方差 $v'$、均值零的高斯密度，对二次式配方。因此在 I 对条件态和均态有一个共同的正热下界，常数可依固定 n、截断及 $\epsilon$。对数受线性总数二次型控制。

有限入射光子扇区、[抽头微分](tap-calculus.md) 给出热态及其参数导数的指数矩。加入有界位移也保持稍弱的指数矩。一个直接核验是

$$
 \|e^{cN_{\rm tot}}D(\alpha)e^{-dN_{\rm tot}}\|_2^2
   =\operatorname{Tr}\big(e^{2cN_{\rm tot}}D(\alpha)
                                 e^{-2dN_{\rm tot}}D(\alpha)^\dagger\big)
                  <\infty\qquad(0<c<d).
$$

右侧是位移热态的指数矩，用正相干表示时，积分因子为 $\exp[(e^{2c}-1)\|z\|^2]$，被方差 $(e^{2d}-1)^{-1}$ 的高斯密度积掉。在 $\alpha$ 的有界集一致。保留一小段指数余量，产生、湮灭算子和参数导数仅多固定阶的数目因子。于是条件态、均态、t 与 u 导数均有可逐矩阵元截断的共同指数包络。用 [抽头微分](tap-calculus.md)，$S'=-\operatorname{Tr}\rho'\log\rho$ 合法，并可交换标签积分。交叉跳率的绝对可积性仍由热下界的线性对数及二阶数矩给出。热生成元包含损耗和正扩散，故整行异频位移熵率恒等式适用。没有依赖对角计数输入。

## 3　共用分数的有界近似

固定 t,u,s 并略去这些下标。用均态 $\bar\omega$ 的前 m 个本征向量投影 $E_m$，令有界分数 $\bar Z^{(m)}_{\ell,s}=E_m\bar Z_{\ell,s}E_m$。个别分数按 Fisher 变分式的二次范数理解，由热环境给有限度量值。它与 I 的加权内积为 $\operatorname{Tr}X_{\ell,Y}=0$，所以 $\operatorname{Tr}\omega_Y Z_{\ell,s,Y}=0$。取有界共用分数平方展开，

$$
 \mathbb E_\pi\|Z_{\ell,s,Y}-\bar Z^{(m)}_{\ell,s}\|^2_{\Omega_{s,Y}}
 =\mathbb E_\pi\mathcal K_s^{\omega_Y}(X_{\ell,Y})
    -\mathcal K_s^{\bar\omega}(X_{\ell,\operatorname{avg}};m).
$$

最后一项仅求和前 m 个谱指标，随 m 单调增至完整值。理由是共用分数的一次项由 $\mathbb E X_{\ell,Y}=X_{\ell,\operatorname{avg}}$ 决定，二次项由 $\mathbb E\Omega_{s,Y}=\Omega_{s,\operatorname{avg}}$ 决定。热环境位移上界使积分有限。对这些有界分数作模式、标签和 s 上的 Cauchy–Schwarz，得到 条件位移传秩 (10) 的截断版，右端由上面的式子收敛。

左端用谱矩阵元计算。令 $B_\ell=\mathbb E_\pi \overline{v_{Y,\ell}}\omega_Y$。由每个 $\omega_Y$ 正性与标签 Cauchy–Schwarz，
$B_\ell=\bar\omega^{1/2}K_\ell\bar\omega^{1/2}$，$\|K_\ell\|\le\sup_Y|v_{Y,\ell}|$。对数的加权二次矩有限，因为热下界给
$|\log\lambda_i|\le C(1+\langle i|N_{\rm tot}|i\rangle)$，可对均态的二阶数矩平均。此时
$\bar\omega^{1/2}[a_\ell,\log\bar\omega]\bar\omega^{1/2}$ 为迹类。两项分别是 $a_\ell$ 或 $a_\ell^\dagger$ 乘 $\bar\omega^{1/2}$ 的 Hilbert–Schmidt 因子，与 $(\log\bar\omega)\bar\omega^{1/2}$ 的 Hilbert–Schmidt 因子之积。亦可在本征基直接对各双和用同两个加权二范数作 Cauchy–Schwarz。故积分有界共用分数，再以 $m\to\infty$，得到

$$
 \lim_m\int_0^1\operatorname{Tr} B_\ell\bar Z^{(m)}_{\ell,s}ds
                   =\operatorname{Tr}B_\ell[a_\ell,\log\bar\omega].
$$

这就是位移熵导数所需循环移项的谱诠释，两侧双和绝对收敛。结合上一平方恒等式，完成 (10)。再用 §2 的端点熵连续性收回一般能量输入时的 (8)。不需先对未截断的所有条件态断言逐个可微。
