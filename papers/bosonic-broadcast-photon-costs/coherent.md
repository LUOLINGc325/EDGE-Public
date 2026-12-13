# 逐字余能与辅助相干混合

[返回正文](paper.md) · [附录目录](README.md)

本附录取 $v_B/\eta_B=v_C/\eta_C=b_0$，沿用[正文](paper.md)的行记号。$T=\log(\eta_B/\eta_C)$，$\eta_t=\eta_B e^{-t}$，$a_t=\eta_t(x+b_0)$，$s=\sqrt{\log n/n}$。

取真码的共同总数 h，$w=h/n$，抽头比例 $\delta=s^{2/3}$。第一抽头后仍用真字与真后验 $\tau_{m,Y}$，令 $\mu_{m,Y}=\operatorname{Tr}\mathbf a\tau_{m,Y}$、$\theta_{m,Y}=D(-\mu_{m,Y})\tau_{m,Y}D(-\mu_{m,Y})^\dagger$。这里 D 的方向符号选为去掉振幅。

## 1　B 为真空时的逐字余能

正热 B 可直接用 [方向与计数支撑§1](support.md) 的平均逐字证明，即使 B→C 的模拟器为真空也不影响前插正热短段。因此只需补 $v_B=0$。

[粒子熵(1)](row.md) 给逐字粒子约化熵的平均最大值 $O(ns)$。故任意固定内部纯损耗透射下，逐字输出平均熵还只需加二项总数熵 $O(\log n)$，仍为 $O(ns)$。与 [条件振幅](posterior.md) 相同，仅在辅助熵估计内加 $v_t=\eta_t n^{-4}$。由环境真空质量和能量连续性，该平均熵仍 $O(ns)$。在第一抽头比例为任意 $u\in[0,\delta]$ 时，把后验送 $(\eta_t/(1-u),v_t)$ 并平均恢复未抽头字态。熵凹性因此有

$$
 0\le H_u(t)=\mathbb E_{m,Y}S(\rho_{t,u,m,Y})/n\le O(s)
$$

一致于 u 和固定内部 t 区间。条件链仍按纯损耗连接。写 $M_1=\mathbb E\int_0^1 z N_{\rho_{t,u,m,Y}}(z)\,dz$。熵率有 $M_1=1+\partial_tH_u$，纯损耗的 Stam 倒数给
$\partial_tM_1\le M_1-\mathbb E\int z^2N^2 dz$，其差分形式同原整行稿。故固定非负光滑内支撑测试 $\varphi$ 下

$$
 \int \varphi(t)\mathbb E\int_0^1(zN-1)^2\,dz\,dt
 \le \int\varphi(1-M_1-\partial_tM_1)\,dt=O(s).
$$

右侧把 $M_1-1$ 和 $M_1'$ 分部积分，分别使用 $H_u$ 的测试一次和二次导数。微温时各有限 n 的 Fisher 积分仍有限，一致估计依 $N\le1/(v_t+c z)$。

[整行异频位移(10)](directions.md) 按 $(m,Y)$ 平均仍成立，其 $\int z^2N$ 残差用上一平方估计得
$\int\varphi(\int z^2\mathbb E N-1/2)=O(\sqrt{s})$。微温的其余噪声项至多 $O(n^{-4}+n^{-8}\log n)$。因此

$$
 -\int\varphi\,\partial_uH_u
           =(\int\varphi)(w-\bar m_u)+O(\sqrt{s}),\qquad
 \bar m_u=\mathbb E\|\mu_{m,Y}(u)\|^2/[n(1-u)].
$$

按原抽头的鞅步骤，固定字内逐步抽头使平均条件振幅平方不减，再对字平均同样不减。将上式对 $u\in[0,\delta]$ 积分，用 $H_0-H_\delta=O(s)$，得
$0\le w-\bar m_\delta\le O(s/\delta+\sqrt s)$。故两温度情形一致给

$$
 {\cal E}_{\mathrm{res}}=\mathbb E\operatorname{Tr}
         \theta_{m,Y} N_{\rm tot}
       =(1-\delta)n(w-\bar m_\delta)=O(n^{6/7}).                     \tag{C1}
$$

辅助微温不改变实际后验振幅。

## 2　衰减余能只造成小熵偏移

把 $(m,Y)$ 合记 X，令 $k_0=\sqrt{\eta_t/(1-\delta)}$，沿真正行的内部 t 取 $0\le k\le k_0$，定义

$$
 \rho(k)=\mathbb E_X D(k_0\mu_X)
        \mathcal T_{k^2,v_t}(\theta_X)D(k_0\mu_X)^\dagger.
$$

$k=k_0$ 恢复真正行输出（真空时用同一微温），$k=0$ 是振幅 $k_0\mu_X$ 的位移热混合。每个条件输出可写成把 $\mathcal T_{k^2,v_t}$ 作用到有限 h 载荷，再移 $(k_0-k)\mu_X$，所以固定 n 的热下界及矩正则化由 [抽头微分](tap-calculus.md) 和 [微分与连续性](translation-calculus.md) 直接给出。最高载荷 h 项提供固定 n 的热底，$\|\mu_X\|^2\le h$，对标准异频高斯底测度只增加可积多项式。无须令 n 一致的对数下界常数有界。

以 Weyl 特征函数
$\chi_{\theta}(kz)e^{-[(1-k^2)/2+v_t]\|z\|^2}$ 求导，得到

$$
 \partial_k\mathcal T_{k^2,v_t}(\theta)
  =\sum_j[a_j^\dagger,\mathcal T_{k^2,v_t}(a_j\theta)]
            -[a_j,\mathcal T_{k^2,v_t}(\theta a_j^\dagger)] .        \tag{C2}
$$

具体地，左乘 $a_j$ 的输入特征函数为 $-\partial_{\bar z_j}\chi-z_j\chi/2$，右乘 $a_j^\dagger$ 为 $\partial_{z_j}\chi+\bar z_j\chi/2$。两个交换子分别补回一半 $k|z_j|^2\chi$，(C2) 包含 $k=0$。固定移位在这些交换子上只加抵消的标量。

由 $S'=-\operatorname{Tr}\rho'\log\rho$，对 (C2) 的两项取实部。用包含固定外位移的 Stinespring $W_X$，一项的迹可配成 $W_Xa_j\sqrt{\theta_X}$ 与 $([a_j,\log\rho]\otimes I)W_X\sqrt{\theta_X}$ 的 Hilbert–Schmidt 内积。对模式和标签 Cauchy–Schwarz 得

$$
 |S'(\rho(k))|\le
  2\sqrt{{\cal E}_{\mathrm{res}}}
   \left(\sum_j\|[a_j,\log\rho]\sqrt\rho\|_2^2\right)^{1/2}.
                                                                         \tag{C3}
$$

可先把交换子压至均态前有限谱再取极限。写
$Z_{j,z}=[(1-z)R_\rho+zL_\rho]^{-1}[a_j,\rho]$，谱式给
$[a_j,\log\rho]=\int_0^1 Z_{j,z}dz$，故 (C3) 的后一因子至多

$$
 \sqrt n\int_0^1\sqrt{N_\rho(z)/\min(z,1-z)}\,dz
                \le C\sqrt n(1+|\log v_t|).
$$

最后对每支只用环境位移的 $N\le 1/[v_t+(1-k^2)z]$，经固定位移不变，经混合凸。谱截断后该积分界仍成立，可逐矩阵元识别原分数并取加权 Hilbert–Schmidt 极限。配合热底及数矩，上述熵迹和交换子循环项绝对收敛。$k_0$ 一致离 1，在真空微温时也仅损 $O(\log n)$。由 (C1) 积分 k，熵差除以 n 是 $O(n^{-1/14}\log n)=O(n^{-1/16})$。

## 3　归一辅助振幅

定义 $\zeta_X=\mu_X/\sqrt{1-\delta}$，$\omega_{\rm coh}=\mathbb E_X|\zeta_X\rangle\langle\zeta_X|$，其振幅一律 $\|\zeta_X\|^2=O(n)$。平均能量每模
$w_{\rm coh}=w-O(n^{-1/7})$。该数学辅助态经 $(\eta_t,v_t)$ 恰为上段 $k=0$ 的输出。结合实际行熵夹逼 $g(a_t)+O(s)$，故固定内区间上

$$
 S(\mathcal T_{\eta_t,v_t}(\omega_{\rm coh}))/n
                           =g(a_t)+O(n^{-1/16}).                   \tag{C4}
$$

后面只用这份辅助混合推导有限方向网。它没有替换原字，也没有要求真实信号制备相干态。
