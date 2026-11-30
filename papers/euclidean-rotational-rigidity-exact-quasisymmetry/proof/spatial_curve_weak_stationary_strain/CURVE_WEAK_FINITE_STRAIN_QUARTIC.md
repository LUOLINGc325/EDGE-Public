# 零曲率纤维的有限剪切、有限 p 弱应变极点

设固定实剖面、$A>0$、$h_{03}=h_{13}=0$，且 $z\to0$ 时 $w,p=X\log z/2$ 有限。对任何次数、任何亏格，第二应变 $M$ 都不能有 $M\sim c z^{-v}$、$0<v<1/2$、$c\ne0$ 的代数芽。证明只用该点处的方程。

记 $b=w(0), U=p(0)/b$。运动学 $Xw=A+w^2-z^2+2zM$ 给 $b^2=-A\ne0$。设 $y=1/w,\eta=z/y^2,\ell_j=y^{j+1}X^j L,m_j=y^jX^j M$，其中 $L=w-p$。取 $s=1/M,r=\eta M^2,d_j=s m_j$，故 $r,s\to0$。在任一本地参数中 $Xz=2zp$ 给
$$
 y\to1/b,\qquad \ell_0\to1-U,\quad \ell_j\to0\ (j>0),\qquad d_j\to(-2Uv)^j.
$$
该断言含 $p(0)=0$；此时正阶函数的 $X$ 导数仍趋零。

将配套的 `spatial_curve_polar_faces.rows('weak')` 的前两行分别乘 $1,s$，逐单项代 $\eta=rs^2,m_j=d_j/s$，都得到 $r,s$ 的整式。在原点，第一行给 $h_{30}=b^2(h_{12}-1-U/2)$，代入第二行给 $2E=0$，其中
$$
 E=(2v^2-2v-4)U^2+(v+6)U-2.
$$
由于 $E(1,v)=v(2v-1)$，所研究的开区间内 $U\ne1$。

以 $a=\sqrt z$、$n_j=aX^j M$ 作第三必要余行。配套的 `spatial_curve_polar_faces.residue` 消去最高导数。保留 $a^i$ 至 $i=8$，逐项可验所有支撑 $(i,j)$ 均有 $i\ge4,i+j\ge8$，其中 $j$ 是 $n$ 的总次数。权重为 $i+(1-2v)j$；唯一最小顶点是 $(4,4)$，高于八次的幂均比它高。除以 $a^4(aM)^4$ 取极限得 $32768H=0$，其中
$$
 H=-72b^4h_{04}+48b^2 h_{12}^2-24b^2h_{12}U-48b^2h_{12}-24b^2h_{22}
       +3b^2U^2+20b^2U+12b^2+24h_{40}.
$$

从原始欧氏旋度 $R_{4,0,3}$ 及第二阶 $R_{2,1,0}$ 出发，配套的 `spatial_curve_strict_slow_fourth/exact_reduce.py` 用 $D,F$ 的流导数消去三至六阶、再消去 $X^2 L$，得到全部 11749 项的有理系数多项式。被消去的因子只在这里用作非恒零的亚纯因子；$y\to1/b\ne0,\ \ell_0\to1-U\ne0$，而 $J=L^2+M^2$ 的首项为 $M^2$。完整余式由其原变量转至 $(\eta,\ell_j,m_j)$ 后乘 $s^4$，记作 $Q$。若原强时标的幂净值是 $2i$，原角射流总次数为 $j$，其单项在 $(r,s)$ 中有指数 $(i,4+2i-j)$。所有指数均非负。

保持 $y,\ell_0,\ell_2,\ldots,d_0,d_1,\ldots$ 和全部剖面为独立变量。弱 $D$ 在 $r=0$ 对 $\ell_1$ 的偏导恒为 $-1$，因此在角点附近存在唯一解析代换 $\ell_1=h$ 使 $D=0$。以下三次计算逐项使用完整输入。

1. 在 $r=0$ 精确代 $\ell_1= D|_{r=0}+\ell_1$ 后，$Q=0$，此处保留任意 $s$。
2. 在 $\mathbb Q[\ldots,r,s]/(s^2)$ 中，$D$ 对 $\ell_1$ 的偏导也恒为 $-1$。精确代 $\ell_1=(D+\ell_1)\bmod s^2$ 后，$Q=0$，此处保留任意 $r$。
3. 在 $(r^2,s^3)$ 商环内代入唯一隐函数，得到 $rs^2$ 乘不含 $r,s$ 的多项式。其系数在所述射流极限处等于
$$
  {2^{38}(U-1)^2\over3b^6}\left[b^2G+4(2U-1)H\right],
$$
其中
$$
 G=8U^3v^3-40U^3v^2+16U^3v+48U^3+34U^2v^2-22U^2v-116U^2+7Uv+90U-22.
$$

由于前两恒等式对全部剩余射流和剖面成立，完全解析函数 $Q|_{D=0}$ 被 $rs^2$ 整除。实际芽上 $r,s\ne0$，可以相除并取极限，得到 $G=0$。此论证控制所有较高 $\eta$ 幂乘以发散 $M$ 的项，亦允许各射流的未知次项具有任意正有理阶。关于 $U$ 的精确 Sylvester 结式为
$$
 \operatorname{Res}_{U}(G,E)=128v^4(2v-1)^2.
$$
其在整个 $0<v<1/2$ 非零，证成所述局部定理。

[`python reproduction/run_proof.py spatial_curve_weak_stationary_strain`](../../reproduction/run_proof.py) 在独立临时目录内，从 `orthogonal_axis_certificate.physical_curl_slots` 重建二阶与四阶原始槽，调用配套的 `spatial_curve_strict_slow_fourth/{raw_fourth,lower_normal,exact_reduce}.py` 重建完整余式，并由 `spatial_curve_polar_faces.py`、`spatial_curve_zero_norm.py` 和原三阶 `spatial_contact_certificate.py` 重算全部判定。所用 Python 与代数库见[复现说明](../../reproduction/README.md)。无需现存输入缓存，也无需积分常数或特殊化角射流。
