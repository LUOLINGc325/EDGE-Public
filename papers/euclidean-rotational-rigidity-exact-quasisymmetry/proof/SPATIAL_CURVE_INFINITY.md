# 一维空间相位在零曲率处的增长界

在 $S=1$ 的实普通弧上固定横向剖面，设完整相位函数域在 $\mathbb C(z)$ 上有限，其中 $z=1/(4\kappa^2)$ 非恒定。记 $X=d/ds,\ p=Xz/(2z),\ L=w-p,\ M=z+m-\tau$。则在相位曲线光滑紧化的每个 $z=\infty$ 点都有
$$
                         w=O(z),\qquad p=O(z),\qquad M=O(z).
$$
这把多值一维相位上非圆闭轴的无穷远分类缩减到有限的剪切比和挠率比，不要求覆盖的分歧指数有界。

## 三个增长幂的第一组方程

运动学给 $Xw=A+w^2-z^2+2zM$。在 Puiseux 支上记 $w\sim b z^\alpha,\ p\sim c z^\gamma$。于是
$$
 M=z/2+p\,dw/dz-(w^2+A)/(2z),\qquad
 [z^{v+j\gamma}]X^j z^v=(2c)^j\prod_{k=0}^{j-1}(v+k\gamma).
$$
只须排除 $\max(\alpha,\gamma)>1$。三条必要方程 $D,F,T$ 皆从原欧氏旋度行取得。必要时用 $F_*=F+5w^2D/(3z)$。

* 若 $\alpha>\max(1,\gamma)$，$M\sim-w^2/(2z)$。$D$ 的最高系数是 $-b^6$。
* 若 $\gamma>\alpha>1$，$M\sim\alpha c b z^{\alpha+\gamma-1}$。$D$ 的最高系数为 $-64\alpha^2(\alpha+\gamma-1)(2\alpha+3\gamma-1)b^2c^4\ne0$。
* 若 $\gamma>1,\ \alpha\le1$，则 $w,z=o(p)$。写 $B=\lim M/p$。$\alpha<1$ 时 $B=0$，$\alpha=1$ 时 $B=b$。$D$ 的最高系数是 $-64c^4\gamma(3\gamma+1)(B^2+1)$。这也处理恒定剪切。余下 $w/z\to\sigma,\ \sigma^2=-1$。
* 若 $\alpha=\gamma>1$，置 $u=b/c$。除去 $u$ 的幂和公共因子 $(2\alpha-u)^2$ 后，第一式分别同后两式对 $u$ 取结式。两个结式的最大公因式正比于 $(2\alpha-1)^2(5\alpha-1)(9\alpha-4)$。故 $u=2\alpha$。

证书逐单项比较各锥的顶点与无界方向，并在有理系数上计算结式。[原方程的 Newton 面与消元](../reproduction/proofs/spatial_curve_infinity.py)

## 曲率对数导数比 $z$ 增长更快

在第三种情形写 $M\sim C z^g,\ g=\gamma>1,\ H=w-\sigma z,\ n=L-\sigma M$。有 $p\sim-\sigma M,\ H=o(z),\ n=o(M)$，且
$$
                           XH=A+H^2+2\sigma z n .
$$
若 $H\sim h_0 z^k$ 发散，$0<k<1$，上式迫使 $n\sim a z^r,\ r=g+k-1$。若 $H$ 有界则按有界的 $H$ 比较单项。

在两种情形，$D$ 的最高组都在 $z^{-1}M^2,\ M^3n$ 两种尺度中，$F$ 的两种尺度为 $z^{-1}M^3,\ M^4n$。它们的系数依次为
$$
\begin{array}{c|cc}
 &\text{无 }n&\text{关于 }n\text{ 的一次组}\\
D&-2gC^2&64\sigma aC^3(g+r)(2g+r+1)\\
F&-4C^3(2g^2+5g-2)&128\sigma aC^4 f(g,r)
\end{array}
$$
其中 $f=6g^3-g^2r+g^2-4gr^2+8gr+2g-r^3+3r^2+2r$。若 $r>-g-1$，第一行只许 $r=-g$，而 $f(g,-g)=4g^2(g-1)$。若 $r<-g-1$ 或 $n=0$，第一行的无 $n$ 项非零。两组同阶时 $D$ 要求 $\sigma Ca=-1/32$，第二行变为 $2g(2g-1)(g-1)=0$。由此排除 $g>1$。[逐单项支撑与两个首项](../reproduction/proofs/spatial_curve_infinity_resonance.py)

## 剪切比 $z$ 增长更快

在剩下的对角情形写 $z\sim Z w^\lambda,\ \lambda=1/\alpha\in(0,1)$。有 $Xw\sim w^2,\ p/w\to\lambda/2,\ L/w\to d=1-\lambda/2,\ M=o(w^{2-\lambda})$。若 $M\sim a w^\mu,\ 1<\mu<2-\lambda$，第一行的最高系数为 $-4a^2(4\mu+1)(\lambda+2\mu-2)$。若 $M=o(w)$，系数为 $-5\lambda(\lambda-2)^2$。所以 $M\sim a w$，此时第一行要求 $a^2=-d^2$。选 $\sigma^2=-1$ 使 $M/w\to-\sigma d$，记 $n=L-\sigma M=o(w)$。

设 $n\sim a_1 w^\nu,\ \eta=m^2+3\sigma h_{03}$。当 $\eta\ne0,\ \nu>-1$ 或 $\eta=0,\ \nu>-1-\lambda$ 时，$D,F_*$ 共同要求
$$
\begin{split}
 &(2\nu+3)(\lambda+\nu-1)=0,\\
 &4\lambda^2\nu+6\lambda^2+6\lambda\nu^2-5\lambda\nu-39\lambda
                  -2\nu^3-25\nu^2-18\nu+81=0 .
\end{split}
$$
取 $\nu=1-\lambda,-3/2$ 时，第二式依次为 $4(\lambda-3)(\lambda^2-4\lambda-3)$ 与 $-9(4\lambda-13)/2$，均非零。

当 $\eta\ne0$ 且 $\nu<-1$ 或 $n=0$，第一行余 $4(\lambda-2)\eta$。在 $\nu=-1$，$D=0$ 给 $a_1(\lambda-2)+\eta=0$，代入 $F_*$ 要求 $112\sigma\eta(\lambda-2)(\lambda-3)=0$。当 $\eta=0$ 时实剖面给 $m=h_{03}=0$。置 $h=2Ak_1-2h_{12}$。若 $\nu<-1-\lambda$ 或 $n=0$，两行要求 $\lambda+h+2=0,\ 2\lambda^2-2\lambda+6h+17=0$，导出 $2\lambda^2-8\lambda+5=0$，与 Puiseux 指数有理矛盾。最后只须处理退化剖面的 $\nu=-1-\lambda$。[全部区间与边界系数](../reproduction/proofs/spatial_curve_infinity.py)

## 最后一次同阶平衡

用 $H=w-\sigma z\sim w,\ y=1/H,\ q=zy,\ t=1/z$，故 $y=qt,\ q,t\to0$。置
$$
 G=yp,\quad N=zn/y,\quad \delta=yX,\quad m_j=y^{j+1}X^jM,\quad n_j=z y^{j-1}X^j n .
$$
这里 $n_0=N$ 的留数非零，$G\to\lambda/2$。运动学给 $Xy=-U,\ U=1+Ay^2+2\sigma y^3N$，且 $G=1-\sigma m_0+\sigma q-q^2t^3N$。于是
$$
 \delta q=(2G-U)q,\quad \delta t=-2Gt,\quad
 \delta m_j=m_{j+1}-(j+1)U m_j,\quad
 \delta n_j=n_{j+1}-((j-1)U-2G)n_j .
$$
分别将 $D,F_*,T$ 乘以 $y^2z,y^3z,y^6z^2$。合并单项后，三行对 $q,t$ 均为多项式。用归一化第一行解 $n_2$，用其 $\delta$ 导数及第二行消去 $m_3,n_3$。在 $q=t=0$ 两个主元分别为 $-16\sigma m_0,\ 512\sigma m_0 N$，均为单位。第三行消元分子的 $q^0,q^1$ 两组对任意 $t$ 恒零，故可在每条实际支上除以 $q^2$。

以下 $G,N$ 记其留数，$0<G<1/2$。导子 $\delta$ 杀掉有界 Puiseux 芽的留数，故 $m_j=j![-\sigma(1-G)]$，$n_1=-(1+2G)N,\ n_2=2G(1+2G)N,\ n_3=(1-2G)n_2$。头两行对 $N,h$ 的线性行列式为 $128\sigma(G-1)^2(2G^2-G-4)\ne0$。因此
$$
 N=\frac{8G^2-16G+5}{256G^3-384G^2-384G+512},\qquad
 h=\frac{-88G^2+116G+59}{16G^2-8G-32}.
$$
代入第三行的 $q^2$ 组，其值为
$$
 -\frac{24(G-1)(2G-1)(8G^2-16G+5)(32G^3-216G^2+378G-185)}
 {(2G^2-G-4)^2}.
$$
三次因子在 $[0,1/2]$ 上严格递增，右端点的值是 $-46$。二次因子非零，因为 $N\ne0$。余式非零排除最后一支。[原三行、主元和二阶系数的精确校验](../reproduction/proofs/spatial_curve_infinity_resonance.py)

由此 $w,p=O(z)$，运动学再给 $M=O(z)$。令 $C=\lim w/z,\ P=\lim p/z,\ B=\lim M/z$，则 $2B=2PC-C^2+1$。若归一化应变平方和非零，所有归一化射流有界并给出 $Z=1$ 的普通齐次轨道，已由[齐次排除定理](SPATIAL_ORDINARY.md)排除。所以对某个 $\sigma^2=-1$，有 $C-P=\sigma B$，从而 $C=\sigma$ 或 $2P=C-\sigma$。这些有限比值仍需和实轴一周的闭合条件合用。

[平方应变的进一步估计](SPATIAL_CURVE_STRAIN_NORM.md)证明 $J=(w-p)^2+(z+m-\tau)^2$ 在上述每个复点均有界。
