# 一维空间相位在无穷曲率处的平方应变界

设 $S=1$，$z=1/(4\kappa^2)$ 非恒定，全相位函数域在 $\mathbb C(z)$ 上有限。记 $X=d/ds,\ p=Xz/(2z),\ L=w-p,\ M=z+m-\tau,\ J=L^2+M^2$。在相位曲线光滑紧化上，每个 $z=0$ 点都满足
$$
                                  zJ=O(1).
$$
结合[另一端的估计](SPATIAL_CURVE_STRAIN_NORM.md)，可将 $J$ 的极点限制在至多四个确定的曲率纤维，且各极阶都不超过相应纤维的重数。证明容许任意 Puiseux 分歧及磁通 Hessian 秩一。

## 发散的剪切

使用三条[原物理旋度行](../reproduction/proofs/spatial_contact_certificate.py)的等价组合 $D,F,T$，再写
$$
                        \widehat F=F+\frac{5(w^2+A)}{3z}D,\qquad
                        F_2=\widehat F-4MD .
$$
运动学给 $M=z/2+p\,dw/dz-(w^2+A)/(2z)$。若 $w\sim b z^\alpha,\ p\sim c z^\gamma,\ \alpha<0$，在 $\alpha<\gamma$ 时，第一行最高项系数为 $-b^6$。在 $\gamma<\alpha$ 时，它是
$-64\alpha^2(\alpha+\gamma-1)(2\alpha+3\gamma-1)b^2c^4\ne0$。
余下 $\alpha=\gamma$，令 $u=b/c$。在 $u\ne 2\alpha$ 时，$D,\widehat F$ 分别给
$$
 u^2+(22-46\alpha)u+160\alpha^2-112\alpha+16=0,\qquad
 u^2+(35-77\alpha)u+160\alpha^2-112\alpha+16=0 .
$$
两式相减与 $\alpha<0,\ u\ne0$ 矛盾。因此 $u=2\alpha$。

令 $z\sim Z w^\lambda,\ \lambda=1/\alpha<0$。则 $Xw\sim w^2,\ p/w\to\lambda/2,\ L/w\to d=1-\lambda/2,\ M=o(w^{2-\lambda})$。假设 $M\sim a w^\mu,\ \mu>\max(1,-\lambda/2)$。第一行最高项系数 $-4a^2(4\mu+1)(\lambda+2\mu-2)$ 迫使 $\mu=1-\lambda/2$。在此直线上 $\widehat F$ 的最高系数为 $-4a^3(13\lambda-36)\ne0$。当 $\lambda\le-2$，于是 $L,M=O(z^{-1/2})$。

当 $-2<\lambda<0$，若 $M=o(w)$，第一行余 $-5\lambda(\lambda-2)^2$。故 $M\sim a w$，同一行要求 $a^2=-d^2$。取 $\sigma^2=-1$ 使 $n=L-\sigma M=o(w)$。若 $n\sim a_1w^\nu$ 且 $-1-\lambda<\nu<1$，第一行最高项系数为 $4a_1(2\nu+3)(\lambda-2)(\lambda+\nu-1)$，非零。因此 $n=O(w^{-1-\lambda})$，$J=n(2\sigma M+n)=O(1/z)$。

## 有界剪切与发散的曲率对数导数

写 $x=1/z,\ p\sim c x^g,\ g>0$。对 $w$ 有界，运动学给 $M=O(x^{1+g})$。设 $M\sim a x^v$。若 $v>\max(g,1/2)$，则第一行的最高系数为 $-64a^2c^2v(g+2v-1)\ne0$。若 $g>1/2,\ v<g$，则该系数为 $-64c^4g(3g-1)\ne0$，亦覆盖 $M$ 恒零。因此 $g>1/2$ 只容许 $v=g$，此时同一行给 $a^2+c^2=0$。

在这条特征方向取 $n=L-\sigma M,\ M\sim \sigma c x^g$。若 $n\sim a_1x^e,\ 1-g<e<g$，第一行给 $64a_1c^3(g+e)(2g+e-1)\ne0$。若 $e<1-g$ 或 $n$ 恒零，该行余 $-2c^2g$。恰在 $e=1-g$，第一行余 $2c^2g(32ca_1-1)$，同 $\widehat F$ 对 $a_1$ 的结式为 $-512\sigma c^6g^2(g+1)(2g+1)\ne0$。所以剪切有界、$p$ 发散时，必有 $p,M=O(z^{-1/2})$。

## 剪切与曲率对数导数均有限

记 $w\to b,\ p\to c$，值可为零。运动学给 $M=O(1/z)$。若 $M\sim a/z$，则 $a=-(b^2+A)/2\ne0$。除去 $b^2+A$ 的非零幂，$D,\widehat F$ 要求 $b^2+22bc+16c^2+4A=b^2+35bc+16c^2+6A=0$。于是 $A=-13bc/2,\ b^2-4bc+16c^2=0$。若 $c=0$ 即矛盾；否则置 $u=b/c$，由第三原行消去 $A$，再模 $u^2-4u+16$，余 $122904u-125496$，无公共根。

若 $M\sim a z^{-v},\ 1/2<v<1$，有 $A=-b^2$。把 $L\to b-c,\ X^jM/M\to(-2cv)^j$ 代入首两行。第一行给 $(4vc+3b-2c)(8vc-b)=0$。在 $c\ne0$ 时，两根在第二行分别要求 $(2v-1)(47v-4)=0$ 和 $24v^2=0$。故 $c=0$，再由第一行得 $b=A=0$。

## 退化磁通剖面

现在 $w,p\to0,\ A=0$。横向磁通在轴上取极小，故其限制 $\Phi(\xi,0)$ 的三次系数 $h_{30}=0$。若 $w$ 恒零，运动学直接给 $M=z/2$；否则写 $w\sim b z^\alpha,\ p\sim c z^\gamma,\ \alpha,\gamma>0$，此处 $b,c$ 为非零首项系数。要使 $zJ$ 有极点，必须有 $\min(2\alpha,\alpha+\gamma)<1/2$。

* $\alpha<\gamma$ 时，第一行最高系数 $-b^6$。
* $\gamma<\alpha$ 时，第一行要求 $2\alpha+3\gamma=1,\ 0<\gamma<1/5$。在这条线的 $\gamma<1/7$ 段，$F_2$ 的最高系数为 $bc^3(3\gamma-1)(\gamma-3)^2/2$；在 $\gamma>1/7$ 段为 $4b^4c^4(7\gamma+2)(3\gamma-1)^3$。因此只余 $\gamma=1/7,\ \alpha=2/7,\ 24b^3c=-25$。
* $\alpha=\gamma<1/4$ 时，首两行给出发散剪切节相同的两个二次式，除非 $b/c=2\alpha$。因 $13-31\alpha\ne0$，只能取这个例外比。此时令 $\lambda=1/\alpha>4,\ w\to0$，仍有 $Xw\sim w^2$。若 $M\sim a w^\mu$ 使 $zJ$ 有极点，须有 $2-\lambda<\mu<-\lambda/2$。第一行最低系数为 $-4a^2(4\mu+1)(\lambda+2\mu-2)$，在此开区间没有零点。

上述各个 Newton 区域以有理顶点和无界方向校验，对多值复芽和任意实剖面都适用。[逐单项支撑、首项与结式](../reproduction/proofs/spatial_curve_zero_norm.py)

## 排除最后的七次分歧候选

令 $x=z^{1/7},\ W=w/x^2,\ P=p/x,\ \delta=X/x=(2P/7)x\partial_x$。候选要求 $W\to b,\ P\to c=-25/(24b^3)$。置 $l_j=X^j L/x^{1+j},\ u_j=x^{4-j}X^jM$。则 $P=xW-l_0,\ q=2P/7$，且
$$
 \delta W=xW^2-x^{11}+2u_0-2qW,\quad
 \delta l_j=l_{j+1}-(1+j)q l_j,\quad
 \delta u_j=u_{j+1}+(4-j)q u_j .
$$
物理行 $\mathcal D=x^6D,\ \mathcal F=x^9F_2,\ \mathcal T=x^8T$ 关于这些变量都是多项式。$\mathcal D$ 对 $u_2$ 线性；用 $\delta\mathcal D,\mathcal F$ 消去 $\mathcal T$ 的 $l_3,u_3$，行列式的首项为 $-256u_0^2x^9$，再以完整的 $\mathcal D$ 消去 $u_2$。清分母后的多项式整体被 $x^{10}$ 整除；商记为 $V$。其留数方程为
$$
                        131736761856 b^{14}h_{40}+47119140625=0 .
$$

为验这同一支的后两阶，令 $W,P$ 的相对扰动为 $u x^r,v x^r$。在 $\mathcal D,\mathcal F$ 两行中，其系数矩阵的行列式为一个非零有理常数乘
$$
             b^{-18}r(21r^3-378r^2+760r+8400).
$$
它在 $0<r\le2$ 无零点。若有首个非整阶，先前的整数阶乘积不能在该阶形成强迫，线性齐次方程只容许零系数。因此到二阶可直接解整数次系数，且每阶唯一。具体用 $E=x\partial_x$ 及精确运动学
$$
              L=x(xW-P),\qquad x^4M=P(2+E)W/7-xW^2/2+x^{11}/2
$$
代回。在以 $\mathcal D,\mathcal F$ 解得一、二阶并代入 $V$ 后，约去非零常数和 $b$ 的幂，$h=h_{12}$ 须同时满足
$$
             2400h-163399363=0,\qquad
             181440000h^2+3880882035600h-3540543723952939=0 .
$$
两多项式在有理数上互素。故七次候选不存在，$z=0$ 上的全部分支满足所述界。[权次、完整消元、指标行列式及两阶回代](../reproduction/proofs/spatial_curve_zero_resonance.py)

## 全曲线上的极点

令 $R$ 为[有限挠率的剪切极点条件](SPATIAL_RELATIVE_ORDINARY_POLES.md)中关于 $z$ 的三次多项式，$Q$ 为 $zR(z)$ 的首一无重因子部分。其次数至多四。整个相曲线上 $Q(z)J$ 在有限 $z$ 处正则。在一般有限非零曲率值上，这来自[有限与无限弧长端的分类](SPATIAL_AXIS.md)。有限弧长且挠率发散时，同一分类给 $J=O(1)$。有限挠率而剪切发散时，$x=1/w,\ Xx\to-1,\ p=O(x)$ 给 $z-Z=O(x^2)$、$J=O(x^{-2})$，并且 $R(Z)=0$。在 $z=0$ 处使用本篇的证明。在 $z=\infty$ 处，已有 $J=O(1)$，故 $QJ=O(z^{\deg Q})$。

具体地，若 $J$ 在 $\mathbb C(z)$ 上的首一最小多项式为 $y^d+\sum_{k=1}^d a_k(z)y^{d-k}$，则每个 $Q^ka_k$ 都是次数至多 $k\deg Q$ 的多项式。这由全部共轭根的上述极点界和基本对称多项式直接得到。尚需判定哪些曲线能同时满足其余欧氏旋度方程与真实闭轴条件。
