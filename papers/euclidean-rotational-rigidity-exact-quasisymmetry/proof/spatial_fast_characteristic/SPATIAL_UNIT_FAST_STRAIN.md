# 平方应变为曲率代数时的快应变复极点

令 $J=L^2+M^2\ne0$ 代数于 $z$。在一般 $z$ 相对曲线的应变极点，假定 $w=o(M)$（亦允许有限 $w$）且 $L/M\to\sigma,\ \sigma^2=-1$。置 $n=L-\sigma M,\ g=1/(zMn)$，取特征图导子 $\delta=X/(\sigma M)$。因为 $J=n(2\sigma M+n)$，有 $x=\operatorname{res}(\sigma g/16)=-1/(8zJ)$。图的另外几何变量 $q=n/M,\lambda=1/M,a=(w-\sigma z)/M$ 都消失，唯一异常项 $b=\Lambda a^3qg^2/\lambda$ 亦消失。在一般 $z$ 上取这些留数，全部六个原分子分母没有任何剩余正 $z$ 次数。fast_H_unit.py 逐项验证。

记 $k=\operatorname{res}(\delta\log M),u=\operatorname{res}(\delta\log n), h=k+u,v=\delta k$。上述对数速度有界：在相对极因子一般点，$\delta z=-2z$ 的留数非零且 $\delta\log w$ 有界；将两应变分量以相应剪切幂归一即可取各自对数导数。有限 $w$ 亦可改用原特征图的相对局部参数，原导子在归一化离散赋值环保阶。所有留数皆代数于 $z$。原场给出
$$
 \delta z=-2z,\quad\delta x=x(2-h),\quad
 \delta h=-h^2-hk+2h+kx,\quad\delta k=v,
$$
及 $\delta v=-2hk^2-2hk-2hv+4h-2k^3+k^2x-4k^2-4kv+vx-2v-4x$。设 $y=h-x$，直接相减得 $\delta y=(2-h-k)y$。最后一条物理行是以 $v$ 为首一二次式的 $C(v,h,k,x)=0$，其 25 个单项由同一脚本从原行核准。在有界 $x$、$k$ 趋无穷且 $h=o(k)$ 时，设 $V=v/k^2$。$C/k^4$ 是关于 $V$ 的首一二次式，系数有界且极限式是 $(1+V)^2$。故 $v/k^2\to-1$。

若 $x$ 非恒，其紧代数曲线上必有 $x=1$ 之点。假设 $y\not\equiv0$。如 $h\sim H(x-1)^{-e}$，$e>0$，由 $\delta x=x(2-h)$ 及 $y\sim h$ 得
$$
 k=2-h-\delta\log y\sim-eH(x-1)^{-e-1},\qquad
 v/k^2\longrightarrow-(e+1)/e,
$$
与原末行冲突。如 $h$ 有界而 $k$ 发散，则 $\delta\log y/\delta\log k\to1$，其中分母 $v/k\sim-k$。对两代数函数的微分取比，极限等于其局部阶数之比，故 $y$ 与 $k$ 同有极点，仍矛盾。因此 $h,k$ 有界，而 $C$ 在 $v$ 上首一也使 $v$ 有界。

在此点可将 $C$ 及其前六次流导数按 $x=1$ 特化。直接有理标准基给商长六并有 $(h-1)^6=0$（字典序的首个消元式实际为 $(h-1)^3$）。故 $h=1,\delta x=1$。若 $y$ 非恒零，则局部 $y\sim c(x-1)^a$，其零阶 $a>0$ 给 $\delta\log y$ 一个极点，与有界 $2-h-k$ 矛盾。于是 $h=x$。若 $x$ 为非零常数，则 $h=2$，$0=\delta h=k(x-2)$。若 $x\ne2$ 就有 $k=v=0$，而 $\delta v=4(2-x)\ne0$。故常支只有 $x=2$，亦满足 $h=x$。

由 $\delta x=x(2-x)$ 和 $\delta z=-2z$ 积分，全部实际候选满足
$$
                 J=C_0-\frac1{16z},\qquad C_0\in\mathbb C.
$$
此结论只使用代数性和原物理行。结合[特殊范数的二维排除](../spatial_norm_bridge/NORM_BRIDGE_SPECIAL.md)，一般曲率纤维上这种相对极点不存在。
