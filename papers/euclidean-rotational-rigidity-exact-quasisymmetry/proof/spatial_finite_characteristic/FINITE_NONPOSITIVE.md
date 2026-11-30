# 一般曲率纤维上有限剪切的全部应变极点

设真实变曲率普通弧的完整相位域 F 有超越次数 2，z,w 代数独立，固定横向剖面满足原物理条件。在一般曲率相对紧曲线上，**w 有限的点处 L、M 均无极点**。结论允许任意有限 Puiseux 分歧、任意复留数和秩一横向极小。这里只论二维场的有限 w。

若有应变极点，配套SPATIAL_RELATIVE_ORDINARY_POLES.md 的有限剪切定理给出 M、L 同极阶，L/M→σ，σ²=−1，w→σt+c，c∈C，且 δ=X/(σM) 保持相对赋值。记 t=z、λ=1/M、n=L−σM、q=n/M、r=−σq、W=w−σt。一般曲率相对赋值上 t 为单位，其留数超越于 C；δ 在原留数 C(t) 上是 −2t d/dt。若 J=L²+M² 在 F 中恒零，则在真实普通弧上 L=M=0，解析延拓与假设矛盾。以下 n 非零，定义
$$
 x=\frac{\sigma}{16tMn},\qquad G=16x/\sigma,\qquad r=\frac{\lambda^2}{16tx},\qquad
 k=\delta\log M,\quad u=\delta\log n,\quad v=\delta k .
$$
由于 δ 保持赋值且在有限分歧下连续，这些对数斜率及其 δ 导数都正则。展开 J=(2σ+q)Mn。因此 x→0 等价于 J 有极点，已由 FINITE_POSITIVE_FINAL.md 排尽。以下给出其余两种赋值的完整证明。

## J 趋零

此时 x→∞。原三行消元得到 δu=U、δv=V、C=0。有限角图的原环项 j^d e^a N^b H^h 在当前坐标对应 t^(a+b+h−d) λ^(a+2b) G^(h−b)。对 U、V 乃至 C 的分子，每一项 h−b≤1，分母每一项 h−b≤0。λ⁰ 带中 t 的指数全零，分母为非零常数。有限场 U、V 的 x 一次系数恰为 k、k²+v−4。故 U/x、V/x 的留数迫使 k̄=0、v̄=4，而 v̄=δ̄k̄=0。finite_Hvanish.py 逐项核对所有原符号检测，适用任意趋零速率。

## J 为单位时的全局留数分类

x 为单位。在 q=λ=0 的原物理留数场令 a=k+2、h=k+u−x、p=v+k(k+2)。这是多项式可逆换元。得到
$$
 Dx=x(2-x-h),\quad Da=p+2a-a^2,\quad Dh=h(4-a-x-h),\quad Dp=(4-x-2a-2h)p+2ah .
$$
原 C 除非零数为 p 的首一二次式 C₀=p²+c₁p+c₀。记 L₁=DC₀ mod C₀，Lⱼ₊₁=DLⱼ mod C₀，j=1,2,3。各 Lⱼ=Aⱼp+Bⱼ；所有物理点均满足这些方程。写 Nⱼ=Bⱼ²−c₁AⱼBⱼ+c₀Aⱼ²、Mᵢⱼ=AᵢBⱼ−AⱼBᵢ。全程只以首一 C₀ 作余。

当 x 非常数时，在 Q[h,x] 中 Resₐ(N₁,M₁₂) 和 Resₐ(N₁,M₁₃) 的首一公因式为 h⁶F²。F 在 Q[h,x] 不可约，对 h,x 的次数为 8,11。第三个必要结式 Resₐ(N₂,M₂₃) 不含 F：F 在 mod101 的 (x,h)=(1,41) 为零，而此结式取值 61。所有单首分母在此可逆，且取值守住两种 a 次数，故由高斯引理可在 Q[x,h] 排除整除。于是在 Q(x)[h] 中三结式的公因式只含 h。这个特征零恒等关系在扩域 C(x) 后仍成立，覆盖每个代数轨道及任意积分常数。

置 h=0，N₁,N₂,M₁₂,M₁₃ 的公因式是 a(a−x)(2a−x) 的非零常数倍。故 a=αx，α=0,1/2,1，Dx=x(2−x)，而 Da 给 p=a(a−x)。当 x 本身恒定且非零，Dx=0 即 k+u=2。对 C、DC 至 D⁵C、k+u−2 的前三个导数取该平面的标准基，(x−2)²、v、[k(k+1)(k+2)]² 在 Q 上均约为零。因此静止留数也只有 x=2 上这三个平衡点。finite_Hunit_residue.py 从配套的物理行冷建以上多项式、结式、公因式、专化见证及常数点标准基。既没有用 h、p 或 Aⱼ 作除数，也不需假设某个交点一般。

总之留数 k=−2+αx、u=2+(1−α)x、v=αx(2−x)。由于 Dt=−2t，非静止时 x=2C/(t+C)，C∈C*；另有 x≡2。两种都在 t→0 时趋于 2。这是原相对留数上的第二个位置，t 本身在第一相对赋值始终是单位。

## 中轨

对 α=1/2 以瞬时 x 固定的形状扰动 (Δk,Δu,Δv) 解 C、DC、D²C。其三阶雅可比在 x=2 可逆。原行在 x=2、t=λ=q=0 处关于 (t,λ,q,x,W) 解析；原始项有负的 t 次数时用 tqG=λ² 改写，脚本逐项断言新指数均非负。因此三个形状解和其微分输运余量同样解析。λ、tλ 的每个可能剖面及 W 一阶源在整个 C(x) 上输运相容；t=0 的纯 q 源有缺陷
$$
                 \sigma(1251/92,-261/23,477/23)\quad (x=2).
$$
其余 q 源含 t。在原相对赋值处 q 和 λ² 同阶。余量除 q，再在第一留数域计算，得到纯 q 源和含 t 的 q 源，再加 (λ²/q) 乘一个在 (t,x)=(0,2) 正则的函数；实际 W→c 且 λ²/q=tG。沿任一上述 x(t) 到 t=0，后面各项皆零，留下的向量非零。这里的正规隐函数同时容许 W−c、x−x₀ 具有任意正分数阶，一阶 λ 系数在整条轨与所有 W 上恒零。finite_Hunit_half.py 独立核验三阶主元、各 λ 源、解析性和所列精确向量。

## 外轨以及静止的 x=2 特值

两轨都取 y=1/t。α=0 时取 e=tλ，De/e 在原留数为零，λ=ey、r=e²y³/(16x)，故 [e²]r 在 y=∞ 有三阶极点，首系数 1/32。α=1 时取 p₁=λ/x，Dp₁/p₁ 在原留数为零，λ=p₁x、r=p₁²xy/16，故 [p₁²]r 在 y=∞ 有一阶极点，首系数 1/8。这两个结论同时适用于 x≡2 与 x=2Cy/(1+Cy)。

外展开是在 C(e,y) 或 C(p₁,y) 的有限代数扩张中取的 Puiseux 展开，系数域有限于 C(y)。系数在 y=∞ 的微分方程是 2y f'γ=J(y)fγ+Sγ，J 在端点正则。理由是原 q=λ=0 场对任意 t,W 恒定为上文的纯 H 场；现在 t=1/y 在 y=∞ 自身正则，原全场中其余项亦已证明在 t=0 正则。Dy/y 的线性变化乘 y f'₀，在端点为零。W 增加一个零特征值。乘法、y∂y、e∂e 均不恶化按权给定的极阶。对各 γ 的归纳与 FINITE_H_ZERO_ALL.md 及 FINITE_H_ONE_DISCRETE.md 的端点论证遂在原 s=0 仍成立；为清楚起见，具体的权如下。

α=0 令 θ=2/3。若 e^γ 系数 y 极阶 d>γ/θ，则 2d 必为端点特征值 −2,2,2,2,6；γ<2 时 r 尚无项，受限谱不含 6。首个超界必 d=1, γ<θ。以 Y'=e^γy 提前放大，之后 1 不再超界，3 只可能在 e 次数≥2 时出现，故整场可取留数。此时 r=0 但出现非零一次形状。FINITE_H_ZERO_ALL.md 的端点 Frobenius 证书给理想 (12b+5n,nd²,n²d,n³)，其中 d 为三次 r 系数；它即使在 d=0 时也迫所有一次形状为零。矛盾保证原权界。在 Y=e^(2/3)y，r 的非零三次既定，证书和余下无共振递推给唯一内轨 x=r+2、u=r+4、k=−2(1+r)、v=−6r(r+2)、Dr=3r(r+2)。此处真实 t=e^(2/3)/Y、λ=e^(1/3)Y。FINITE_H_OUTER_ZERO.md 与 FINITE_H_ZERO_ALL.md 按 β≫λ、β=O(λ) 两种速率从原行与剪切排尽这条内轨；后者无需外轨中 y⁻¹ 非零，也不预设 β 非零。

α=1 的端点谱为 2,−2,−2,−2,0，唯一正特征值属于 r。若 p₁^γ 系数的 y 极阶 d>γ/2，则只能 d=1, γ<2，而此时 r 尚无项，矛盾。令 Y=p₁²y，r 的首项 Y/8。唯一的正共振给内轨 x=u=r+2、k=v=0、Dr=r(r+2)，并有 t=p₁²/Y、λ=p₁x。FINITE_POSITIVE_FINAL.md 中 b≫λ 与 b=O(λ) 的完整推导均只用此内轨的三个单位形状主元和真实输运。最后五列有理行列式模1009 为 832，适用任何 b 更早、更晚或恒零的形式叶。因此也不使用外 x 的 y⁻¹ 必须非零。两个重新排序均合法，因两层的 Puiseux 分歧分别有限，在固定的重排赋值上 Y 次数下界存在。

## 精确计算

运行 [`python verify.py bounded`](../../reproduction/proofs/spatial_finite_characteristic/verify.py) 可从物理三行重建本篇的三个判据。运行 [`python verify.py`](../../reproduction/proofs/spatial_finite_characteristic/verify.py) 会同时核验[正极阶的排除](FINITE_POSITIVE_FINAL.md)。[零极限](../../reproduction/proofs/spatial_finite_characteristic/finite_Hvanish.py)、[留数轨分类](../../reproduction/proofs/spatial_finite_characteristic/finite_Hunit_residue.py)和[中间分支的输运方程](../../reproduction/proofs/spatial_finite_characteristic/finite_Hunit_half.py)分别给出独立入口。
