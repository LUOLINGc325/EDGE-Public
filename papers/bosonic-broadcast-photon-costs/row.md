# 近临界行的粒子熵

[返回正文](paper.md) · [附录目录](README.md)

## 1　近临界单行的必要条件

沿用 [正文](paper.md) 的定数、两率和物理信道。记 $x=E_B$、$a_j=v_j+\eta_j x$、$s_n=\sqrt{\log n/n}$。取固定 $h/n=E+O(s_n)$ 的一行，$M$ 个均匀私字 $\rho_m$ 支撑在 $h$ 光子扇区，$\log M=nr_B+O(\log n)$。假定 B 有合法私译、C 有一个共用正收缩 P，两边平均错误都是 $O(s_n)$。P 满足[正文](paper.md)的逐块预算 $\operatorname{Tr}P_q\le n^p d_{n,q}/M_C$，$M_C=\lceil e^{nr_C}\rceil$，$p$ 固定。投影版本也适用。对 $\rho_m$ 的任意 $r$ 粒子约化态 $\sigma_{m,r}$，令

$$
 \bar{\mathcal S}=\frac1M\sum_m\max_{0\le r\le h}S(\sigma_{m,r}).
$$

则

$$
 \bar{\mathcal S}=O(ns_n\log n)\quad (v_B>0),\qquad
 \bar{\mathcal S}=O(ns_n)\quad (v_B=0).                               \tag{1}
$$

这一步使用任意满足逐块预算的 P，包含一般纠缠、混合字。

**弱行熵。** 定数输入的 C 行均态按输出总数 q 分块。记归一块为 $\omega_q$，权重为 $p_q$。若 P 为效果，先取其 q 块谱阈值 $1/2$ 的投影 $R_q$，秩至多两倍原迹，漏失至多两倍原漏失。令 $e_q=\operatorname{Tr}(I-R_q)\omega_q$。投影及补投影的夹块删除相干使熵不减，因此

$$
 S(\omega_q)\le H_2(e_q)+(1-e_q)\log\operatorname{rank}R_q
                     +e_q\log d_{n,q}
 \le \log d_{n,q}-(1-e_q)(nr_C-O(\log n))+\log 2 .
$$

若 $R_q=0$，用 $e_q=1$，最后一个不等式直接成立。截止外用相同分支。全数均值是 $n(v_C+\eta_C h/n)$，其 Shannon 熵至多同均值几何数的熵，故 $H((p_q)_q)=O(\log n)$。$\log d_{n,q}\le ng(q/n)$ 可用独立同分布、均数为 $q/n$ 的几何变量的计数概率的归一化直接看出，并对 q 平均用 $g$ 的凹性。由 $\sum_qp_qe_q=O(s_n)$ 得

$$
 S(C_{\rm row})\le ng(v_C+\eta_C h/n)-nr_C+O(ns_n)
                =ng(a_C)+O(ns_n).                                   \tag{2}
$$

即使逐 $q$ 预算只在截止内陈述，先将 P 压缩到该截止也仅丢固定指数小的总数尾。[单端计数](single.md)

**强端逐字熵。** 退化模拟器的透射为 $\xi=\eta_C/\eta_B$、输出热噪声为 $v_C-\xi v_B\ge0$。以 EPnI 作用在 B 的行均态，

$$
 S(C_{\rm row})\ge n g\!\left(v_C-\xi v_B+
                 \xi g^{-1}(S(B_{\rm row})/n)\right).
$$

结合 (2) 及 $v_C-\xi v_B+\xi a_B=a_C$，反推 $S(B_{\rm row})\le ng(a_B)+O(ns_n)$，所用反函数在相应正参数处光滑。Fano 和 Holevo 给
$S(B_{\rm row})-\frac1M\sum_m S(B_m)\ge nr_B-O(ns_n)$。于是

$$
 0\le \frac1M\sum_m S(B_m)-ng(v_B)\le O(ns_n),                       \tag{3}
$$

下界由 B 边缘上的同一 EPnI。

**转到纯损耗粒子约化。** 固定任一 $\eta_B<t<1$，把 B 写成 $\mathcal L_t$ 纯损耗接上参数 $(\eta_B/t,v_B)$ 的热衰减。这里第二个参数是输出加的噪声，组合律由 Weyl 特征函数直接给出。记 $u_m=S(\mathcal L_t(\rho_m))/n$，$\kappa=\eta_B/t$。第二次用 EPnI 得 $S(B_m)/n\ge f(u_m)$，
$f(u)=g(v_B+\kappa g^{-1}(u))$。为核验平均所需凸性，令 $x_0=g^{-1}(u)>0$、$y=v_B+\kappa x_0$、$J(z)=z(1+z)\ell_z$。$f'(u)=\kappa\ell_y/\ell_{x_0}$，其导数符号由 $J(y)-\kappa J(x_0)$ 决定。$J'(z)=(1+2z)\ell_z-1>0$，而 $(J(z)/z)'=\ell_z-1/z<0$，因此 $J(y)\ge J(\kappa x_0)\ge\kappa J(x_0)$，凸性延伸到零。以 (3) 和 Jensen，在 $v_B>0$ 时得 $g^{-1}(\frac1M\sum_m u_m)=O(s_n)$，即平均 $u_m=O(s_n\log n)$。在 $v_B=0$ 时可直接用 $f(u)\ge\kappa u$，平均 $u_m=O(s_n)$。

在纯损耗输出，$q$ 扇区以 $Q\sim\mathrm{Bin}(h,t)$ 加权，归一态恰为 $\sigma_{m,q}$。这是真实对称粒子分裂等距映射后丢失 $h-q$ 粒子，适用于混合或纠缠字。故 $S(\mathcal L_t(\rho_m))=H(Q)+\mathbb E_Q S(\sigma_{m,Q})$。序列 $S(\sigma_{m,q})$ 离散凹，由强次可加性作用在两个具有 $q-1$ 个公共因子的 $q$ 粒子组。它非负且在 $q=0$ 取零。连接任一最大点和两端可得

$$
 S(\sigma_{m,q})\ge \min(q/h,1-q/h)\max_r S(\sigma_{m,r}).
$$

该最小因子的二项期望有固定正下界。对 m 平均即证 (1)。
