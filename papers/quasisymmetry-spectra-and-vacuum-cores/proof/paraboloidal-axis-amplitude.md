# 无剪切精确真空场的近轴场强振幅下界

Sengupta 等的抛物型真空场含有旋转变换恒为 $1/\sqrt{5}$ 的平衡，磁剪切为零。取论文附录 A.1 的参数 $v_0=\delta=0$、$K'/K=5/2$、$\kappa=2K'/\pi$，写 $h=\cosh u_0=\sqrt{5}\,\mathrm{sech}(2\pi/5)$、$s=\sinh u_0=\sqrt{h^2-1}$。 此处 $k$ 是 Jacobi 模量，$m=k^2$，$K=K(m)$，$K'=K(1-m)$。原文式 (7) 给出磁轴
$$
\Gamma(\zeta)=\left(s\cos\zeta,\ s\sin\zeta,\ \tfrac12\sin 2\zeta\right).
$$
由 $s>0$ 及 $1,\cos\zeta,\sin\zeta,\sin 2\zeta$ 的线性独立性，磁轴为非平面曲线。原文式 (1)、(3) 及附录 A 给出正则近轴管中的精确、无零点真空场和收缩到该轴的嵌套磁面。[Sengupta 等，原文式 (1)、(3)、(5)–(7) 和附录 A.1](https://arxiv.org/html/2610.28466v1)

沿磁轴，式 (1) 的两个 Jacobi 自变量是 $K+it$ 和 $K+i(K'+t)$，其中 $t=\kappa\zeta$。写 $d=\operatorname{dn}(t\mid 1-m)$。实四分之一周期平移和 Jacobi 虚变换给出 $\operatorname{sn}(K+it\mid m)=\operatorname{cd}(it\mid m)=1/d$。虚半周期平移给出 $\operatorname{sn}(K+i(K'+t)\mid m)=d/k$。两个值均为正实数，所以原文式 (6) 的 $b=e=0$、$A=1/d+d/k$。由式 (5) 和 (7)，$|\Gamma'(\zeta)|=\sqrt{D}=\sqrt{s^2+\cos^2(2\zeta)}$，故
$$
|\mathbf B|_\Gamma(\zeta)=\frac{1/d+d/k}{\sqrt{s^2+\cos^2(2\zeta)}} .
$$
互补模量的实四分之一周期平移给出 $\operatorname{dn}(K'-t\mid 1-m)=k/\operatorname{dn}(t\mid 1-m)$。因此 $d(0)=1$，而 $t=K'/2$ 时正支给出 $\operatorname{dn}(K'/2\mid 1-m)=\sqrt{k}$。取 $\zeta=0,\pi/4$，相应轴上场强为
$$
B_0=\frac{1+1/k}{h},\qquad B_1=\frac{2}{\sqrt{k}\,s}.
$$
[DLMF §22.4(iii) 的周期平移](https://dlmf.nist.gov/22.4.iii) · [DLMF §22.6(iv) 的虚变换](https://dlmf.nist.gov/22.6.iv)

## 区间证书

令 $q=e^{-5\pi/2}$。由 $k=(\theta_2(0,q)/\theta_3(0,q))^2$，有
$$
k=4\sqrt q
\left(\frac{\sum_{n\ge0}q^{n(n+1)}}{1+2\sum_{n\ge1}q^{n^2}}\right)^2.
$$
两和取到 $n=3$。因 $0<q<1$ 且每个后续指数至少增加一，尾和分别至多 $q^{20}/(1-q)$ 和 $2q^{16}/(1-q)$，第二项包含系数 $2$。脚本以 Machin 恒等式和反正切交错级数包围 $\pi$，每个反正切取 32 项。对 $0\le x\le8$ 计算 $e^x$ 时求和至 $x^{100}/100!$，余项介于零与 $2x^{101}/101!$。所有区间端点按 $10^{-45}$ 的整数网格向外舍入，显示时再向外舍入至 13 位小数。[DLMF §22.2 的 nome 和模量](https://dlmf.nist.gov/22.2) · [DLMF §20.2(i) 的 theta 级数](https://dlmf.nist.gov/20.2.i)

以 $B_0$ 为归一化参照，$\Delta=(B_0-B_1)/2$。运行 [有理区间证书](../reproduction/paraboloidal_axis_bound.py) 得到以下封闭区间。

```
q [0.0003882032039, 0.0003882032040]
k [0.0786892785458, 0.0786892785459]
h [1.1774371135856, 1.1774371135857]
s [0.6215771524508, 0.6215771524509]
b0 [11.6424150480487, 11.6424150480488]
b1 [11.4703632428343, 11.4703632428344]
halfDifference [0.0860259026071, 0.0860259026072]
relative [0.0073890084017, 0.0073890084018]
```

在 [近轴一致误差的定理 2](axis-strength-uniform-error.md) 的记号下，轴上半极差 $A_\Gamma\ge\Delta\ge 0.0860259026071$，亦即 $A_\Gamma/B_0\ge 0.0073890084017$。绝对量沿用原文的场强单位。对沿物理子午圈绕数非零的每个允许相位，有限半径也有 $D_\infty\ge\max(0,\Delta-\omega_b(\rho))$。定理中的最优拟合极限等于全轴半极差，以上区间仅包围选定两点的半场强差。
