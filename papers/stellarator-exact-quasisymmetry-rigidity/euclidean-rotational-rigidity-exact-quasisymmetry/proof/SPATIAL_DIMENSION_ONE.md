# 非圆普通磁轴的完整相位在曲率上代数

在原准对称平衡的 $S=1$ 分支取一段曲率 $\kappa>0$ 非恒定的普通实弧。令 $X=d/ds,\ z=1/(4\kappa^2),\ p=Xz/(2z)$，$w$ 为轴上剪切，$\tau$ 为挠率。对每组固定实剖面，完整相位及其弧长射流所在的函数域，在 $\mathbb C(z)$ 上为有限扩张。这里的 $p$ 为曲率半径的对数导数，等离子体压强仍取原命题的记号。[本文的平衡假设](../paper.md)

## 在一般曲率纤维上降维

三构形排除先给出 $z,w,\tau$ 的代数相关性。若 $w$ 代数于 $z$，完整相位已经至多一维。若 $z,w$ 独立，相关投影定理给出完整相位域有限于 $\mathbb C(z,w)$。后一种可能性在下文导出矛盾。[三构形结论](SPATIAL_CUBIC_SHEAR.md) · [相关投影与射流](SPATIAL_DEPENDENT_AXES.md) · [代数剪切](SPATIAL_ALGEBRAIC_SHEAR.md)

取 $k=\overline{\mathbb C(z)}$，在基变换后的一个几何不可约分量上取光滑射影相对曲线。写 $L=w-p,\ M=z+m-\tau,\ J=L^2+M^2$。$J$ 恒零时，实弧上的两个应变均为零，直接应用双应变定理。下设 $J\ne0$。若它在这条曲线上有极点，至少一个应变必有极点。普通首方向，以及剪切比应变快时普通首方向的例外剖面，均已由原行排除。[普通首方向](SPATIAL_RELATIVE_ORDINARY_POLES.md) · [普通慢应变的剖面例外](SPATIAL_SLOW_SHEAR_ZERO_PROFILE_RIGIDITY.md)

两应变最高项抵消时有 $L/M\to\sigma,\ \sigma^2=-1$。在有限 $w$ 的纤维，正极阶不容许。若 $w$ 本身有极点，可按它的极阶相对于 $M$ 较大、相等、较小分尽。等阶包含一般和驻定两种留数。各情形均排除了 $J$ 的正极阶。因此 $J$ 在整个相对曲线上正则，属于 $k$。这一步允许曲率的任意代数分歧。[有限剪切](spatial_finite_characteristic/FINITE_POSITIVE_FINAL.md) · [剪切较快](SPATIAL_SLOW_CHARACTERISTIC_SHEAR.md) · [等阶一般留数](SPATIAL_NONCONSTANT_CHARACTERISTIC_SHEAR.md) · [等阶驻定留数](SPATIAL_STATIONARY_CHARACTERISTIC_SHEAR.md) · [应变较快](spatial_fast_characteristic/SPATIAL_FAST_CHARACTERISTIC_SHEAR.md)

令 $f=L+iM$，另一代数因子是 $J/f=L-iM$。若 $f$ 或 $J/f$ 在这条曲线上有极点，两个应变会等阶发散，首方向为上述两个复方向之一。有限 $w$ 的极点已经单独排除。无穷 $w$ 的两个不等阶区间在 $J\in k$ 下也均排除。其中，微分恒等式容许的特殊函数 $J=C-1/(16z)$ 已用原行单独处理。[有限应变极点](spatial_finite_characteristic/FINITE_NONPOSITIVE.md) · [应变较快](spatial_fast_characteristic/SPATIAL_UNIT_FAST_STRAIN.md) · [应变较慢](spatial_norm_bridge/NORM_BRIDGE_SLOW.md) · [特殊平方范数](spatial_norm_bridge/NORM_BRIDGE_SPECIAL.md)

最后取等阶极点，记 $t=\operatorname{res}(w/(\sigma M))$。横截情形 $t=1$ 由原行排除。其余恒比由完整留数方程排除。比值非恒时，第一物理行给出代数函数 $y$，满足
$$
 (1-1/t)\,z\,\partial_z y=y .
$$
若 $y$ 非零，在其光滑射影函数曲线上比较 $z,y$ 的零极除子，迫使一个原行不允许的有理分歧指数。若 $y=0$，非恒 $t$ 必有零点。零第一积分时，实际紧留数曲线的全局有界性及同一剖面的零纤维展开，排除包括特殊中心在内的所有情形。两份推导的 $y$ 与 $B$ 是同一函数，恒等式见同阶证明。[横截留数](SPATIAL_CHARACTERISTIC_SHEAR_RESIDUES.md) · [非零第一积分](relative-poles/comparable-euler-divisor.md) · [零第一积分](relative-poles/comparable-zero-euler.md) · [同阶分类](spatial_unit_comparable/SPATIAL_UNIT_COMPARABLE_STRAIN.md)

零第一积分也可从 $z=0$ 的原行展开独立排除。[零纤维的独立消元](spatial_norm_bridge/NORM_EQUAL_ZERO_SINGLE.md)

于是 $f,J/f$ 都在相对曲线上全局正则。射影不可约曲线上的全局正则函数在代数闭基域中为常数，故 $L,M\in k$。双应变定理再由原方程和实弧证明 $w$ 也代数于 $z$，与独立性矛盾。全相位域从而等于 $\mathbb C(z,w,p,\tau)$，是 $\mathbb C(z)$ 的有限扩张；因为特征零下对 $z$ 求导封闭，弧长导子 $2zp\,d/dz$ 不会扩大该域。[双应变与完整射流](SPATIAL_ALGEBRAIC_STRAINS.md)

## 实闭轴的相位曲线

若变曲率非圆磁轴存在，则上述推导给出一条实代数相曲线及其真实周期轨道。物理闭合要求 Frenet 标架与空间位置同时闭合。[有理相位归约](SPATIAL_CURVE_RATIONAL_REMAINDER.md)排除其余相位；[四次族的周期计算](SPATIAL_CURVE_QUARTIC_PERIOD.md)给出空间净位移的一项直接应用。
