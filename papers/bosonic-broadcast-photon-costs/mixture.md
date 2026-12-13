# 相干混合的强化损耗分数与辅助后验

[返回正文](paper.md) · [附录目录](README.md)

本附录取 $v_B/\eta_B=v_C/\eta_C=b_0$，沿用[正文](paper.md)的行记号。$T=\log(\eta_B/\eta_C)$，$\eta_t=\eta_B e^{-t}$，$a_t=\eta_t(x+b_0)$，$s=\sqrt{\log n/n}$。

沿 [正文](paper.md) 和 [相干插值](coherent.md)。记 $\omega_{\rm coh}=\mathbb E_X|\zeta_X\rangle\langle\zeta_X|$，$\|\zeta_X\|^2=O(n)$，$s_0=n^{-1/16}$。仅在这个辅助混合上构造第二抽头。该辅助读数不会传给实际接收器。

## 1　相干混合上的有限步不等式

令 $\Phi_\kappa$ 为纯损耗、$T_\kappa=\Phi_\kappa^*$，对任意有界 Z 及任意相干态 $|\alpha\rangle$，

$$
 \langle T_\kappa(ZZ^\dagger)-T_\kappa(Z)T_\kappa(Z)^\dagger\rangle_\alpha
 \ \ge (1-\kappa)
     \big(\langle ZZ^\dagger\rangle_{\sqrt\kappa\alpha}
                  -|\langle Z\rangle_{\sqrt\kappa\alpha}|^2\big).
                                                                         \tag{M1}
$$

先位移回真空。将 $Z^\dagger|0\rangle$ 与环境真空张量，投回分束等距映射的像。其 q 粒子分量的平方范数只保 $\kappa^q$，因为投回时环境真空部分就是保留全部 q 的分量。故左边至少是 $1-\kappa$ 乘非真空质量。复位移只使输出真空换为 $|\sqrt\kappa\alpha\rangle$，得 (M1)。再由 Schwarz，右侧可下界为 $(1-\kappa)\langle ZZ^\dagger-Z^\dagger Z\rangle_{\sqrt\kappa\alpha}$。

若 $\rho$ 是任意相干态混合，按其相干测度平均，并对另一项 $Z^\dagger Z$ 用普通 Schwarz，得到

$$
 \|T_\kappa Z\|_{\Omega_z^\rho}^2
    \le \|Z\|_{\Omega_{\kappa z}^{\Phi_\kappa\rho}}^2,
 \qquad \Omega_z=(1-z)R_\rho+zL_\rho .
$$

又位移协变的导数给
$[a_j,\Phi_\kappa\rho]=\kappa^{-1/2}\Phi_\kappa([a_j,\rho])$。按同一 Fisher 变分式对有界 Z 优化，

$$
 \kappa N_{\Phi_\kappa\rho}(\kappa z)\le N_\rho(z).                   \tag{M2}
$$

这里 $N$ 为 [条件振幅](posterior.md) 的非对称位移量。这个有限步证明不使用无界 Fisher 分数的算子导数。

## 2　辅助第二抽头及新 Fisher 正系数

在辅助相干混合上作比例 u 的异频抽头，读数记 $\widetilde Y$。给定原相干振幅 $\zeta$，读数是标准圆高斯加 $\sqrt u\,\zeta$。后验载荷仍为振幅 $\sqrt{1-u}\,\zeta$ 的相干混合。再送透射 $\eta_t/(1-u)$ 和热增量 $v_t$，每个条件输出是位移热态的混合，因热态正相干表示，它仍是相干混合。t 方向全由纯损耗连起。记条件平均熵每模为 $H_u(t)$，后验归一振幅平方的平均为
$\bar m_u=\mathbb E\|\mathbb E(\zeta_X\mid\widetilde Y)\|^2/n$，无条件能量每模 $w_{\rm coh}$。

辅助异频熵导数用 [整行异频位移(10)](directions.md) 的同一形式。对此处的相干混合，也可直接核验：后续小抽头在标准高斯底测度下的条件似然一阶为 $1+\sqrt{du}\sum(\bar Z_j\zeta_j+Z_j\bar\zeta_j)$，输出平均位移始终是 $\sqrt{\eta_t}\,\zeta$。对每个输出位移热态，$(1+v_t)a_j\rho-v_t\rho a_j=\sqrt{\eta_t}\zeta_j\rho$，所以贝叶斯归一后的随机导数正是原式 (9)。振幅有固定 n 的上界，似然和其逆的界至多指数线性于高斯读数，热输出有较冷共同热底。以 [抽头微分](tap-calculus.md) 的 BKM 相对熵展开可积求导。原纯损耗时本段仍用微温 $b_0=n^{-4}$，输出和误差的界用 $N\le1/(v_t+c z)$，不要求一致正温。

以下复用 [条件振幅](posterior.md) 的 $a=\eta_t(x+b_0)$、$c(t)=\eta_t\ell_a$、$p=x+b_0$、$e_j$、$D=(w_{\rm coh}-x-\bar m_u)/p$、$U(z)$、$h(z)$、$Q=D+e_2/a$。据 (C4) 及有界异频熵导数，

$$
 H_u(t)=g(a)+O(s_0+u),\qquad \|e_1\|_{L^1}=O(s_0+u),\qquad
 D\ge -O(s_0+u).
$$

这些由 条件振幅 §1 的纯损耗切线相同推出。正热时，条件振幅 §3 的横向噪声比较也相同，把 $s+u$ 换为 $s_0+u$，给 $(e_0/\ell_a)'=O_{\rm dist}((s_0+u)^{1/3})$。这里 $U(z)\ge0$ 来自谱残差 (P2)。

令 $m_j(t)=\int_0^1 z^jN(t,z)dz$，先用 (M2) 乘 $z(1-z)$ 积分，并令 $\kappa=e^{-h}$。换变量 $v=\kappa z$，得到

$$
 \int_0^\kappa \big[(v-v^2)+h(v-2v^2)+O(h^2v)\big]
                  N(t+h,v)\,dv\le m_1(t)-m_2(t).
$$

靠近 1 的遗漏项为 $O(h^2)$，因 $N$ 在该端有界且 $v-v^2$ 一阶消失。近 0 处 $vN$ 一致有界。用紧支撑时间检验函数令 $h\downarrow0$，得到
$m_2'+2 m_2\ge m_1'+m_1$ 的分布式。可以先逐标签证明再平均。热解 $(a+z)^{-1}$ 在 (M2) 取等，故

$$
 e_2'+2 e_2\ge e_1'+e_1,\qquad
 Q'\ge D-Q+(e_1'+e_1)/a .
$$

因为 $U\ge0$、$0\le z\le1$，

$$
 Q=D+\int z h(z)(U-D)\,dz
        \le D[(1+2a)\ell_a-1]+e_1/a .
$$

令 $\vartheta=-\partial_t\log(a\ell_a)=1-1/[(1+a)\ell_a]$，把此上界代入 $Q'+\vartheta Q$（乘子 $1-\vartheta$ 正），得

$$
 \partial_t[Q/(a\ell_a)]
  \ge \frac{1-a\ell_a}{(1+a)\ell_a\,a\ell_a}\,D
                         +O_{\rm dist}(s_0+u).                     \tag{M3}
$$

系数严格正，因为 $a\log(1+1/a)<1$。固定正率与固定内区间使它有正下界。

## 3　辅助振幅量级

把新 (M3) 代入 条件振幅 (P5) 的异频导数，先对 $u\in[0,u_*]$ 平均，再对 t 作分布微分。左侧 t 导数用纯损耗支撑线与 $H_0-g(a)=O(s_0)$，上界 $O(s_0/u_*)$。右侧在固定正的内支撑测试上控制平均 D，横向噪声项用 $(s_0+u_*)^{1/3}$，微温项用 $n^{-8}\log n$。依次抽头使 $\bar m_u$ 不减（条件均值是鞅），所以

$$
 w_{\rm coh}-x-\bar m_{u_*}
      \le O(s_0/u_*+(s_0+u_*)^{1/3}).
$$

下界为 $-O(s_0+u_*)$。取 $u_*=n^{-1/24}$，并用 $w_{\rm coh}=E+O(n^{-1/7})$，得到

$$
 \mathbb E_{\widetilde Y}\|\mathbb E(\zeta_X\mid\widetilde Y)\|^2/n
                  =d+O(n^{-1/72}).                                 \tag{M4}
$$

固定一个内部热输出，(M4) 与 $H_{u_*}=g(a)+O(s_0+u_*)$ 给其条件真态对均振幅移动后的参考热态平均 KL $O(n^{71/72})$，由热 Gibbs 对数及中心化平均能量直接算出。给该内部输出再做异频 Z，所用 KL 仍不变阶。$\widetilde Y$ 与 Z 的信息量至多 $2ng(u_*w_{\rm coh})$，来自分束后辅助抽出端的能量和量子互信息数据处理。这里只用辅助观测得到方向网，不拿它做真实译码。
