# 磁轴场强振幅决定的单螺旋度最佳一致误差

在收缩到同一磁轴的一族环面上，给定任意本原螺旋相位，只要它在物理子午圈上的度数非零，用一个相位函数拟合场强的最佳最大误差便收敛到轴上场强极差的一半。有限半径误差由场强的物理连续模控制，对全部允许的相位一致。Landreman 的一个有磁剪切的解析平衡给出精确极限 $1/20$。

## 1　固定磁面的最佳拟合

在紧环面 $T$ 上取连续实标量 $b$ 和光滑纤维化 $\chi:T\to S^1$。在 Boozer 角中可取 $\chi=M\theta-N\zeta$，其中 $(M,N)$ 本原。以场强为例，$b=|B|$。在物理点计算误差，允许拟合函数随磁面变化。定义
$$
D_\infty(T,\chi;b)=\inf_{f\in C(S^1)}\,\max_{x\in T}|b(x)-f(\chi(x))|.
$$
**命题 1。** 写 $U(a)=\max_{\chi=a}b$、$L(a)=\min_{\chi=a}b$。则
$$
D_\infty=\tfrac12\max_{a\in S^1}(U(a)-L(a)),\qquad f_*(a)=(U(a)+L(a))/2 .
$$
在局部平凡化下各纤维与同一紧空间同胚，故两个极值连续。每个拟合值要同时逼近该纤维的最大和最小值，误差至少是其极差的一半。中点逐纤维达到此界。将连续轮廓一致光滑逼近也给相同的光滑拟合下确界。这里不要求光滑最优解存在。

## 2　一个与角坐标选择无关的极限

在嵌入闭曲线 $\Gamma$ 的管邻域取最近点投影 $\pi$。设 $T_\rho$ 位于距 $\Gamma$ 至多 $\rho$ 的位置。在每一轴点 $s$ 的横盘中，$T_\rho$ 含有一条子午圈 $m_s$，且 $\chi_\rho|_{m_s}$ 的度数非零。标准轴管中的磁面满足这一条件：近轴轴向投影沿非零 $B$ 是次浸没，纤维在标准轴管中是子午圈。相位在其上的度数为 $\pm M$。不要求角函数穿过磁轴有光滑极限。置
$$
\omega_b(\rho)=\sup_{\mathrm{dist}(x,\Gamma)\le\rho}|b(x)-b(\pi x)|,\qquad
A_\Gamma=\tfrac12(\max_\Gamma b-\min_\Gamma b).
$$
上确界取在 $b$ 的管内定义域。连续性和紧致性给 $\omega_b(\rho)\to0$。

**定理 2。** 对以上每个相位，
$$
\max(0,A_\Gamma-\omega_b(\rho))\ \le D_\infty(T_\rho,\chi_\rho;b)
\ \le A_\Gamma+\omega_b(\rho).
$$
故对每层上任意非空的允许相位集合，分别取上确界或下确界，极限都等于 $A_\Gamma$。若 $b$ 在整管 Lipschitz，可取 $\omega_b(\rho)\le\operatorname{Lip}(b)\rho$。

**证明。** 令 $s_+,s_-$ 为轴上最大、最小值点。任取相位 $a$，两条横盘子午圈上的非零度映射都满射。同一纤维便各含一点投到 $s_+,s_-$。其场强差至少为 $2A_\Gamma-2\omega_b(\rho)$。命题 1 给出下界。用轴上两极值的中点作常数拟合给上界。这样的证明同时允许随 $\rho$ 改变角规、螺旋度和轮廓，亦适用于其他连续物理标量。

轴上等场强时该定理给零极限。跨所有边界和剖面的统一正误差仍是另一问题。若允许子午度数为零，取 $b=b_0\circ\pi$ 及轴向相位，任意非常数 $b_0$ 都可精确拟合。这是几何假设的反例。最大模控制每个物理点，从它换算为环面的均方 Fourier 模误差需要额外的测度信息。

## 3　有剪切解析平衡的可复核数值

采用 Landreman 第 3 节的无量纲有剪切族，在其坐标中 $S>0$，$\epsilon>0$，令 $h=\sqrt{4S^2+\epsilon^2}$，$a^2=(h-\epsilon)/2$，$b_1^2=(h+\epsilon)/2$。磁轴为 $(a\cos\zeta,b_1\sin\zeta,0)$。将原式 (31)、(32)、(38)–(46)、(50) 限到 $X=Y=z=0$，得 $B_z=0$ 及
$$
|B|_\Gamma(c)=\frac{\cosh\!\left(\frac{\epsilon}{2}\sqrt{1-c^2}\right)}
                         {2\sqrt{(h+\epsilon c)/2}},\qquad c=\cos 2\zeta .
$$
当 $\epsilon h<2$ 时它随 $c$ 严格递减。在 $c\ge0$ 这由两因子的单调性得出。在 $-1<c<0$，对其对数求导，第一项至多 $\epsilon^2|c|/4$，第二项为 $-\epsilon/[2(h+\epsilon c)]$。因 $\tanh x\le x$ 且 $\epsilon h<2$，总和为负。端点由连续性处理。

取 $a=1,\ b_1=5/4,\ S=5/4,\ \epsilon=9/16,\ \lambda=1$，满足原文形状约束，可任选充分小的正边界磁通。$\epsilon h=369/256<2$，轴场强范围为 $[2/5,1/2]$。定理 2 于是给出最佳最大误差的精确极限 **$1/20$**。该值采用来源论文的场强单位。在两轴端点取差后只给下界，此处的单调性还证明它恰是极限。无量纲参数和源场归于 Landreman。[原论文第 3 节](https://arxiv.org/html/2609.26742v2#S3)


这个参数组的磁剪切还可从原式 (42)、(46)、(48)、(49)、(51)、(53) 单独验证。写 $k^2=2\psi$，$\nu=\epsilon\sin(2\zeta)/2$，$f(s)=(4s^2+\epsilon^2)^{-1/2}$，$\langle\cdot\rangle$ 为相应角的均值。将原文体积 Jacobian 的绝对值换到 $(k,\chi,\zeta)$ 得 $J_k=kG/(\lambda h(\sigma)\sqrt{\cosh^2\nu-k^2}\sqrt{1-k^2\sin^2\chi})$。无散性使 $J_k(B^\zeta d\chi-B^\chi d\zeta)$ 在每一环面上为闭形式。减去它的两个常数周期分量后为恰当形式，原函数在紧环面上有界。沿完整磁力线提升到角平面并除以环向总转角，得到绕数比 $\iota=\langle J_k B^\chi\rangle_{\chi=0}/\langle J_k B^\zeta\rangle_{\zeta=0}$。分子沿 $\zeta$ 平均，分母沿 $\chi$ 平均。由于 $B^\zeta>0$，环向总转角趋于无穷。取这两张截面，约掉 $k/(2\lambda)$ 后有
$$
\iota(k)=N(k)/D(k),\quad
N=\left\langle(\cosh^2\nu-k^2)^{-1/2}\right\rangle_\zeta,\quad
D=\left\langle\frac{f(S+\arctan(k\cos\chi/\sqrt{1-k^2}))}
                         {\sqrt{1-k^2\sin^2\chi}}\right\rangle_\chi .
$$
在 $\chi=0$，$\sigma=S+\arcsin(k/\cosh\nu)$。$2G/h=1+\epsilon\cos(2\zeta)/h(\sigma)$ 中的余弦项在 $\zeta\mapsto\pi/2-\zeta$ 下相消。在 $\zeta=0$ 由原式 (42) 取得分母的反正切。两均值在零点附近为偶解析函数。以 $k^2$ 求导并在零点取值，
$$
 (\log N)'=\frac{\langle\mathrm{sech}^3\nu\rangle}{2\langle\mathrm{sech}\nu\rangle}\le\tfrac12,
 \qquad (\log D)'=\tfrac14[1+f''(S)/f(S)] .
$$
后式由 $\langle\sin^2\chi\rangle=\langle\cos^2\chi\rangle=1/2$ 得出。此例
$f''(S)/f(S)=(32S^2-4\epsilon^2)/(4S^2+\epsilon^2)^2=3193856/2825761>1$，故 $(\log\iota)'<0$。充分小的正则环壳具有严格磁剪切。原文的 $\psi$ 是正则近轴标签。改用单调正则的环向磁通，非零剪切性相同。[旋转变换的原始方程](https://arxiv.org/html/2609.26742v2#S3.SS3) · [椭圆算例的数值回归绕数](../reproduction/elliptic_equilibrium_check.py)

## 4　文献

定理 2 的量词覆盖任意连续标量和允许的绕行相位，且对近轴场强变化的指定构形给出可算的最优误差。命题 1 中的半纤维极差和中点最优算子均属已有的一致逼近结果。[Marshall–O’Farrell，§4.2](https://doi.org/10.4064/fm-104-3-203-211) · [Asgarova–Ismailov，定理 2.2](https://doi.org/10.1007/s12044-017-0337-4)

准对称的文献中，准轴与准螺旋对称的轴上等场强条件及近轴展开已有文献。这里的误差界直接在物理管内成立。[近轴原文第 6 节](https://doi.org/10.1017/S002237781900062X) · [近似准对称的旗舰数值对照](https://doi.org/10.1103/PhysRevLett.128.035001)
