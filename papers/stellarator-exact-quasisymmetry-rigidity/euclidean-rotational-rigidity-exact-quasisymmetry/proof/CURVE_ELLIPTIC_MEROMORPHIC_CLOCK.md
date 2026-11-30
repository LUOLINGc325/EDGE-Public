# 四次椭圆剪切曲线的全部亚纯弧长

若 [F:C(z)]=4，w 在每个有限 z 上正则，则真实闭非圆轴的相位归一化必须是有理曲线。等价地，此条件下正亏格不可能，弧长 ds 可有零点及极点。先由二次剪切常迹刚性，F=K=C(z,w)。剪切像为 (2,2)，若正亏格必为光滑椭圆嵌入。四个简单无穷点时由 CURVE_PROJECTED_VECTOR.md，X 在椭圆曲线上全纯且不恒零，因此 ds 全纯，已由 CURVE_ELLIPTIC_DEGREE_FOUR.md 排除。

只余两个共轭地方 P₊、P₋，在 z 上各有二重极点。选实结构下任一非零全纯微分 ω₀，Y 为其对偶导子，X=qY。有限 z 处 w,z 浸入，Xw,Xz 皆有界，所以 q 只可能在 P₊、P₋ 有极。在 Q=Pσ 取由 ω₀ 积分得的局部参数 s，Y=∂s。由 X(1/z) 有界知 q 的极阶至多一；若没有极点则回到全纯时间。实性使两处同时有简单极。写 z=Zσ/s²+O(1/s)，q=Rσ/s+O(1)。此时 p/z→−Rσ/Zσ≠0。

令 h=w−σz。因无穷嵌入在 (1/z,h) 图上光滑而 1/z 二重零，h−h(Q) 必为简单参数。故 Xh 有一阶极点。若 lim p/z≠σ，则无穷范数界给 z(L−σM) 有界，使 Xh=A+h²+2σz(L−σM) 有界，矛盾。因此 Rσ=−σZσ。由于 (w+σz)ω₀ 在每个符号一侧只有一个二重极点（另一侧正则），其留数为零；故 w 和 z 在两处均无 1/s 项。qω₀ 的留数和为零给 Z₊=Z₋=Z 为非零实常数。Yq 与 w 的两个二阶主部均为 σZ/s²，一级主部都为零，故 w=c+Yq，c 实。q²+Zz 仅能在两处各有一阶极点。椭圆黎曼–罗赫给这个二维空间由 1,q 张成，于是存在 g≠0、α、d₀ 实，使

    t=q+α,   z=g t²+d₀,   w=c+Yt,   X=(t−α)Y.

设 v=Yt，则 v²=D(t) 是实四次多项式。确实 t 为二次函数，其覆盖对合使全纯微分变号，v 因此为奇函数，在两无穷处各二阶极；v² 属 C(t)。由 v∼σg t² 及 w−σz 有界，

    D(t)=−g²t⁴+k t²+l t+d.

l≠0。否则 (t,v)↦(−t,v) 是椭圆函数域的非平凡自同构而固定 z,w，与 F=C(z,w) 矛盾。

在极限 p/z→σ 下配套SPATIAL_CURVE_INFINITY_OFFSET.md、SPATIAL_CURVE_INFINITY_POLAR_TIME.md 证明 L,M 有界、n=L−σM→0。在 x=1/z 的幂次中，Xh 的简单极要求 n 的首阶为 x^(1/2)，系数非零。若 M(∞)≠0，则同一原行的三个纯 n 指标要求小于 2 的非零首阶只能是 1，故 M(∞)=L(∞)=0。这一步仅用该文“极限时间斜率与剪切斜率相等”一节开头的第一行指标 (r−1)(2r+1)。

由 p=(t−α)g tv/z，L 有界首先迫 α=0，继而 L→c+σd₀。两共轭处均为零给 c=d₀=0。所以 X=tY，z=g t²，w=p=v。实际正 z 和实 t 迫 g>0。M=(Xw−w²−A+z²)/(2z)=(−lt/2−d−A)/(2g t²)。在 t=0，w 有限、M=O(z^(−1/2))，故 d=−A。以 a=√g t 重标两个常数 k,l，得

    w²=−a⁴+ka²+la−A,   Xa=aw,   L=0,   M=−l/(4a),   l≠0.

物理原 D 行模 w²−D、a·ia−1 后，偶部的 a² 系数恰为 −l²/2，矛盾。裸跑 python curve_double_resonant_certificate.py。仅需同目录 curve_double_resonant_shape.py 与配套spatial_contact_certificate、planar_axis_certificate。四阶有限非零剪切排除在本定理不必假定；这里的显式假设已经包含所有有限纤维正则。
