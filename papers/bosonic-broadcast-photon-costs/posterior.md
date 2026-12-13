# 纯损耗路径上的条件振幅与矩

[返回正文](paper.md) · [附录目录](README.md)

沿[正文](paper.md)取退化等号情形，$b_0=v_B/\eta_B=v_C/\eta_C$，$\eta_t=\eta_B e^{-t}$，$0<t<\log(\eta_B/\eta_C)$。写 $s=s_n=\sqrt{\log n/n}$、抽头比例 $u$、谱积分变量 $z\in(0,1)$、$p=x+b_0$、$a=\eta_t p$、$v=\eta_t b_0$、$c(t)=\eta_t\ell_a$。在任意固定内部区间 I 上工作，可先在包住 I 的较大固定内部区间 J 使用导数和光滑截断。

若原 $b_0=0$，仅本证中取 $b_0=n^{-4}$。对原同透射的纯损耗加 $v=\eta_t b_0$，n 模环境与真空的迹距 $O(n^{-3})$，由乘积环境的真空质量。输入与输出能量仍 $O(n)$。[微分与连续性](translation-calculus.md) 在迹距 $O(n^{-3})$ 取尾参数 $O(n^{-3/2})$，熵差除以 n 为 $o(s)$。抽头和载荷态不依此人为噪声。$a_t$ 的改变 $O(n^{-4})$，固定内区间上 $a_t$ 仍有一致正下界。最后的行振幅结论适用于未加噪的原载荷。

## 1　损耗熵矩与单调残差

沿用[整行异频位移第 2、3 节](directions.md)的 $N_\rho(z)$、$\mathcal K_z^\rho$ 和异频熵导数。给定 u，条件输出 $\rho_{t,u,Y}$ 由透射 $\eta_t/(1-u)$、热增量 $v_t$ 的载荷通道产生。各条条件链随 t 都是纯损耗。令

$$
 H_u(t)=\mathbb E_Y S(\rho_{t,u,Y})/n,\quad
 \bar m_u=\mathbb E_Y\|\operatorname{Tr}a\tau_{u,Y}\|^2/[n(1-u)],
 \quad
 \varepsilon=\mathbb E_Y N_{\rho_{t,u,Y}}(z)-(a+z)^{-1},\quad
 e_j=\int_0^1 z^j\varepsilon\,dz .
$$

两端熵夹逼用整行异频位移的不变步骤，在这里模拟环境为真空，依然给 $H_0=g(a)+O(s)$。人为微温时先做原路径夹逼再用上述连续性。环境位移上界
$N(z)\le1/[v_t+(1-\eta_t/(1-u))z]$ 代入异频导数 (10)，其中 $\int z^2N$、$\int z N$ 一致有界，$v_t^2\int N$ 即使微温也有界。故

$$
 H_u(t)=g(a)+O(s+u),\qquad \|e_1\|_{L^1(J)}=O(s+u).                  \tag{P1}
$$

后一条用 $\partial_t(H_u-g(a))=e_1$，以及纯损耗 EPnI 切线。函数 $1-b\ell_b$ 对 $g(b)$ 凸，在 a 处线性支撑给 $e_1\ge-O(s+u)$，从而用端点误差控制绝对积分。去均振幅后的最大熵还给 $D=(w-x-\bar m_u)/p\ge-O(s+u)$。D 按固定 u 不随 t 变。

定义

$$
 U(z)=D+\frac{(a+z)^2}{a}\varepsilon(z),\qquad F(z)=U(z)-D,
 \qquad h(z)=\frac{z}{(a+z)^2}.
$$

此处 h 是权函数，不是输入光子数。U 非负，并且 $zU$ 随 z 不减。准确地，对每条件态，把
$A_\ell=(1+a)a_\ell\rho-a\rho a_\ell-\mu_\ell\rho$ 代入谱式（$\mu_\ell=\operatorname{Tr}a_\ell\rho$），则

$$
 aU(z)=n^{-1}\mathbb E_Y\sum_\ell\mathcal K_z^\rho(A_\ell).          \tag{P2}
$$

分子是谱对上 $(\lambda_i+a(\lambda_i-\lambda_j))^2$，除以 $(1-z)\lambda_i+z\lambda_j$，展开给中心化能量减 a、再加 $(a+z)^2\varepsilon$。中心化平均光子每模为 $v+\eta_t(w-\bar m_u)$，所以常项恰为 $aD$。对每个固定谱项，$z/[(1-z)\lambda_i+z\lambda_j]$ 不减，故 $zU$ 不减。无需 $\rho$ 对总数对角。

纯损耗的非对称 Fisher 倒数界在整行异频位移 (8) 取 $r=0$，使条件 $\partial_tN_Y\le N_Y-zN_Y^2$。减热解并乘 $w_z=(a+z)^2/a$，线性项恰由 $a'=-a$ 抵消，得

$$
 \partial_t F\le -z w_z\,\mathbb E_Y(N_Y-(a+z)^{-1})^2\le0.
$$

因此 $L=-\partial_tU$ 是非负分布测度。可先用有限步 Stam 式乘 t 光滑测试，再让步长趋零。只需固定 z 并用紧支撑的 t 检验函数。后续加权积分可由非负性及 Fisher 上界作极限。

## 2　矩与能量

取 $Q=D+e_2/a=D+\int z hF$。时间导数的分布估计指对固定紧支撑光滑测试函数积分，常数允许依赖测试函数。

## 3　正热的无权矩误差

若原 $b_0>0$，需要 $\partial_t(e_0/\ell_a)=O_{\rm dist}((s+u)^{1/3})$。固定 u，取 $q=(s+u)^{2/3}$，在辅助路径上将 $b_0$ 改成 $b_0\pm q$，保持同一载荷与 Y。对 n 足够大温度仍一致正。对所有 t，用热扩散微分 $\partial_vS/n=\int N$ 及正温环境界，$H_u^\pm-H_u=O(q)$。这些新路径仍为纯损耗，参考体仍可选原 $a_t$。如 (P1) 再做一次，新的加权矩误差 L¹ 为 $O(s+u+q)$。加噪对应单位增益的位移协变通道，由 Fisher 收缩，N 随噪声单调不增。故在两端之间，$\int_J\int_0^1z\,|\Delta N|\,dz\,dt=O(q)$。由于正温下 N 一致有界，切成 $z<\sqrt q$ 与其余得到无权 $O(\sqrt q)$。将增噪熵微分积分，

$$
 H_u^\pm-H_u=\pm\eta_t q(\ell_a+e_0)+O_{L^1(J)}(q^{3/2}).
$$

对每条路径，纯损耗 EPnI 与热熵函数的凸性使 $(H_u^\pm-g(a))/c(t)$ 不减。代入上式，两符号给 $e_0/\ell_a$ 的分布导数双向界
$O((s+u)/q+\sqrt q)=O((s+u)^{1/3})$。这一证明使用正温噪声两侧，其常数只依原内区间和固定 B 正温。

## 4　抽头导数

以整行异频导数 (10) 展开，其准确形式是

$$
 -(\partial_u H_u)/c
 =x^2+p^2Q/(a\ell_a)+2v e_1/(\eta_t^2\ell_a)+b_0^2 e_0/\ell_a .
                                                                         \tag{P5}
$$
