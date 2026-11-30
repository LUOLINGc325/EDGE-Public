# 谱误差为零的非圆 Solov’ev 平衡

在 $\mu_0=1$ 的归一化单位下取 $R_0=1$。在柱坐标 $(R,\phi,z)$ 中设
$$
\psi=(R^2-1)^2+4R^2z^2,\qquad p=p_0-16\psi,\qquad
B_R=-\psi_z/R,\quad B_z=\psi_R/R,\quad B_\phi=F/R,\qquad F>0\ \text{为常数}.
$$
每个 $0<\psi<1$ 水平集在 $R>0$ 中的子午截面是正则闭曲线。确切地说，变量 $u=R^2-1,\ v=2Rz$ 给出到半平面 $u>-1$ 的光滑坐标变换，截面是 $u^2+v^2=\psi$ 的逆像。绕轴旋转给出正则环面。磁轴为 $R=1,z=0$ 的圆。磁通在轴上的子午 Hessian 等于 $8I_2$。

直接求导得
$$
\psi_R=4R(R^2-1)+8Rz^2,\qquad
\psi_{RR}=12R^2-4+8z^2,\qquad
\psi_{zz}=8R^2,\qquad
\Delta^*\psi=\psi_{RR}-R^{-1}\psi_R+\psi_{zz}=16R^2 .
$$
因此 $\Delta^*\psi+F\,dF/d\psi+R^2\,dp/d\psi=0$。上式的 $B$ 无散，且 $(\operatorname{curl}B)\times B=\nabla p$。所有量都不随环向角改变，可选与该欧氏旋转相容的 Boozer 角。此时 $|B|$ 只取一个允许的角相位，非保留磁谱功率为零。一般的单相投影定义见伴篇。 [准对称磁谱](../../quasisymmetry-spectra-and-vacuum-cores/paper.md)

沿磁力线以 $dx/dt=B(x)$ 参数化，则
$$
\dot u=-8Rv,\qquad\dot v=8Ru,\qquad\dot\phi=F/R^2.
$$
在正则磁面上写 $u=\sqrt{\psi}\cos\theta,\ v=\sqrt{\psi}\sin\theta$。每次子午绕转的环向角增量为 $\frac F8\int_0^{2\pi}(1+\sqrt\psi\cos\theta)^{-3/2}\,d\theta$，故子午绕转数与环向绕转数之比为
$$
\iota(\psi)=\frac{8}{F}
\left[\frac{1}{2\pi}\int_0^{2\pi}(1+\sqrt\psi\cos\theta)^{-3/2}\,d\theta\right]^{-1}.
$$
在 $0\le\psi<1$，对每个紧子区间可积分展开二项级数。平均消去奇数次项，所有偶数次项为正，括号内的函数为 $1+15\psi/16+O(\psi^2)$ 且严格递增。因此 $\iota$ 在全正则内区严格递减，轴上延拓的斜率为 $-15/(2F)$。

任取水平值 $c\in(0,1)$。其子午截面有 $z\mapsto-z$ 对称，等于给定 $R$ 的两个高度，且两个赤道端点为 $R_\pm=\sqrt{1\pm\sqrt{c}}$。若截面为圆，其圆心须位于 $z=0$，且 $z^2=(R_+-R)(R-R_-)$。实际高度平方与此圆的高度平方之比为
$$
\frac{(R_++R)(R+R_-)}{4R^2},\qquad R_-<R<R_+,
$$
随 $R$ 严格下降。因此每个这样的截面均非圆。系数取 $1$ 的另一个重建例给出 $\Delta^*s=10R^2$，两个算例由同一程序分开复算。 [旋转壳重建](reconstruction-and-finite-witnesses.md) · [精确复算](../code/verify_exact_examples.py)
