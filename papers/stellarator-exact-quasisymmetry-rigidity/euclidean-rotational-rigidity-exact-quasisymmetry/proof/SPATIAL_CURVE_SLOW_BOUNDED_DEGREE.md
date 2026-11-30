# 正定剖面零纤维上有界应变的慢剪切极点

设完整相位域在 $\mathbb C(z)$ 上有限，$A>0$，实剖面固定。在 $z\sim Z w^\lambda,\ w\to\infty,\lambda<-2$，且 $M=z+m-\tau$ 有界的支上，已有 $K=0$ 和 $\lambda=2h_*-2$。全部这样的支合计至多一个归一化点，此点为实点，$w$ 简单极、$z$ 的零阶为 $-\lambda$。而且
$$
 h_{03}\ne0:\ \lambda\in\{-3,-4,-5\},\qquad
 h_{03}=0:\ \lambda\in\{-4,-6,-8\}.
$$

置 $y=1/w, t=z/y^2\sim Z y^\nu,\nu=-\lambda-2>0$，$\ell=yL$、
$\ell_j=y^{j+1}X^jL, m_j=y^jX^jM$。$U=1+Ay^2-y^6t^2+2y^4tM, X=-U\partial_y$。在中心 $\ell_j=(1-\lambda/2)j!,\ m_j=(n,0,0,0)_j$。前两原行 $D,F_2$ 在 $y=t=0$ 的第二式关于 $n$ 的系数为 $-(2\lambda-3)(\lambda-2)\ne0$，故 $n$ 唯一。固定平衡中心，以 $y^r$ 扰动 $(\ell,M)$，两行的主矩阵三角，对角为
$$
 r+2,\qquad B(r)=r^2-\lambda r-2\lambda^2+7\lambda-6 .
$$
$B(0)<0,B(\nu)=13\lambda-2<0$，且仅一正根，故 $0<r\le\nu$ 无共振。取 $V$ 为弱图 (y,t) 的第三行由 $yXD,F_2$ 去最高两射流、再按 $D$ 去 $\ell_2$ 的二次伪余。已知其 $t^5$ 以下全零，$y^5$ 面在 $K=0$ 恒零，故必要行 $V/(y^6t^5)$ 解析。下文的 $V_*$ 指此归一行。其中心对 $h_{22}$ 的主元非零。代回中心式后，$V_*$ 对 $M_r$ 的系数为零，对 $\ell_r$ 的系数为 $-512(\lambda-2)^3(3\lambda r+2\lambda-13r-18)$。$D,V_*$ 对 $t$ 的一次系数分别为
$$
 -5\lambda(\lambda-2)^2,\qquad 512(\lambda-2)^5(4\lambda^3-21\lambda^2+59\lambda-112).
$$
由此前 $r\le\nu$ 的可逆性，若 $\nu$ 非整数，较低阶在 $(\ell,M)$ 中只能出现整次幂。$\nu$ 阶上 $D,V_*$ 对 $(\ell_\nu,Z)$ 的行列式是
$$
 -2048\lambda(\lambda-2)^5(\lambda-1)(\lambda^2-8\lambda+18)\ne0.
$$
因此非整 $\nu$ 会要求 $Z=0$。当 $\nu$ 整数，此子式唯一固定 $Z$。以后 $B$ 的判别式 $9\lambda^2-28\lambda+24$ 严介于 $(3|\lambda|+4)^2,(3|\lambda|+5)^2$，所以没有有理指标共振。$t/y^\nu$ 在固定 $Z$ 后的每个正阶由 $E\log t=2(\ell-1-U)/U$ 唯一确定，该系数在两角行中至少晚 $\nu$ 阶才出现。于是全相位的全部系数均为唯一整次实展开。$y$ 属函数域，故是实际参数；共轭给同一芽，点实。固定剖面的 $\lambda,n,Z$ 及全芽全部唯一。

为限制整数 $\nu$，在完整 $t=0$ 边记
$$
 d_0=4Am-2Ak_1+2h_{12}-4,\ d_1=12Ah_{03},\
 d_2=4A^2m-2A^2k_1-4Ah_{12}+5A-6h_{30}.
$$
原 $D$ 在边为 $3\ell-\ell_1+d_0+d_1y+d_2y^2$。取 $E=y\partial_y$，$\ell_1=(1+Ay^2)(\ell-E\ell)$。原点有界的唯一边界解为
$$
 \bar\ell=\beta+\chi y+\alpha[1-(1+Ay^2)^{3/2}]/y^2,\qquad
 \beta=d_2/A,\quad \chi=-4Ah_{03},\quad \alpha=(2\beta+d_0)/(3A).
$$
差解正比 $(1+Ay^2)^{3/2}/y^2$。将完整 $t^5$ 边按上式 $D=0$ 代去 $\ell_1$，有精确多项式恒等式
$$
 V_*\big|_{t=0}=\ell^2(\ell^2+y^2M^2)G(y,\ell).
$$
$G$ 有41项，对 $(y,\ell)$ 总次数至多二，不含任何应变射流。其 $\ell^2$ 与 $y\ell$ 系数为 $98304,589824Ah_{03}$，$h_{03}=0$ 时全部奇次 $y$ 项消失。预因子在中心是单位。由两角行在 $r<\nu$ 的可逆性和 $t=O(y^\nu)$，到严格低于 $\nu$ 的阶，实际角量与边界一致。若 $G(y,\bar\ell)$ 消失阶小于 $\nu$，则 $V_*$ 提前矛盾；若消失阶大于 $\nu$ 或恒零，$\nu$ 阶两行对 $(\ell_\nu-\bar\ell_\nu,Z)$ 是前列无源可逆系统，也矛盾。因此 $\nu$ 恰等于该函数的有限消失阶。

若 $\alpha=0$，$G(y,\bar\ell)$ 次数至多二。若 $\alpha\ne0$，写 $\bar\ell=\chi y+\ell_0+c_1 y^2+c_2y^4+c_3y^6+\cdots$，有
$$
 c_1=-3\alpha A^2/8,\quad c_2=\alpha A^3/16,\quad c_3=-3\alpha A^4/128.
$$
当 $h_{03}\ne0$，其 $y^3$ 系数等于 $(2\cdot98304\chi+589824Ah_{03})c_1=73728\alpha A^3h_{03}\ne0$。当 $h_{03}=0$，级数偶。若 $y^4,y^6$ 处都消失，消去 $G$ 中的线性 $\ell$ 系数要求 $c_1c_3=2c_2^2$，而差为 $\alpha^2A^6/1024\ne0$。这就分别给出 $\nu=1,2,3$ 或 $\nu=2,4,6$。

在配套几何代数环境运行 `python spatial_curve_zero_slow_bounded_degree.py`，由 [相位原行](../reproduction/proofs/spatial_curve_polar_faces.py) 直接重建各阶系数。
