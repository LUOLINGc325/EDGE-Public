# 全纯弧长、有限曲率坐标上无剪切极点的四次投影

设实际一维相位域为实结构下的 F，非恒定 z=1/(4κ²)，w 在每个有限 z 处有界，且 ω=ds 在紧归一化上全纯。则 [F:C(z)] 至少为六。这里允许可动分歧、任意亏格、A=0 及其余实剖面参数为零。

先令 K=C(z,w)。剪切无穷端定理给 w−σz 有界，σ=±i；令 U=w+iz,V=w−iz，则二者的极点互斥且实共轭，极除子次数同为 [K:C(z)]/2。这立即排除奇数。时间微分的剪切迹非零，故 g(K)≥1。若 [K:C(z)]=2，U、V 各自次数一，矛盾。若 [F:C(z)]=4，只剩 F=K。[U,V] 给双有理的 (2,2) 曲线像，其算术亏格等于一。故归一化是亏格一，且像本身光滑。以下排除这一情形。

记其仿射方程为 H(w,z)。两个剪切投影在无穷没有共同极点，所以 (∞,∞) 不在像上，可以令 U²V² 的系数为一。三次项只由 U²V、UV² 产生。因此在实坐标 w,z 下，最高项为 (w²+z²)²，齐次三次项为 (w²+z²) 的一次式倍数。

ω 在椭圆曲线处处非零。在 z 的每一零点，p=dlog z/(2ω) 有极，故有限剪切强参数定理给 z 为二重零、X²z=−1/8、M 有界。总次数四，恰有两个零点，其 w 值 r₁,r₂ 相异（模型已光滑且完整嵌入）。于是 H(w,0)=φ(w)²，φ=w²+cw+d 为无重根实二次式。利用三次项形式，整个模型恰为

    H=(w²+z²+cw+d)² + z[B(w²+z²)+e w+f] + g z².

由 (2,2) 模型的伴随公式，dz/H_w 为非零全纯微分（在 U,V 坐标这是 dU/H_V 的常数倍；遇到相应偏导为零时改用 −dV/H_U）。故存在实常数 λ≠0，Xz=λH_w，Xw=−λH_z。每个 (r,0) 处 H_w=0，H_z≠0，所以 w−r 是参数。原运动学 Xw=w²+A−z²+2zM 给多项式 −λH_z(w,0)−w²−A 在 r₁,r₂ 各有至少二重零。该多项式次数不超过二，恒为零，因而 B=−1/λ、e=0、f=−A/λ。由 X²z=−1/8 得

    2λ φ′(r_j)²(r_j²+A)=−1/8.

二根的 φ′ 平方相等，故 r₁²=r₂²，c=0，d≠0，64λd(A−d)=1。令 u=λ(w²+z²+d)/z，b=λ(A−d)，q=1/λ，G=λ²g，K=u²−u+G，v=Kw。由以上方程逐项有

    d=1/(64b),   A=d+bq,   z=b/K,   v²=D(u)=bquK−dK²−b²,
    Xu=−2v,      Xv=−D′,  w=v/K,   p=(2u−1)w,
    L=2(1−u)v/K,              M=2(1−u)b/K−Gq.

F=C(u,v) 为亏格一的二次扩张，故 1,v 独立；u 非恒，因为 z=b/K 非恒。真实物理轴上的迹 T₀=(w²+z²+A)/(2z)=q(u²+G)/2 严格为正。

从配套原始等价三行 D,F,T，将上述有理函数和 X 作用产生的射流代入。清 K 的幂，约去公共的 K 幂，再模 v²−D 和 b·ib−1 化为 1,v 两列。D 的 vu 和 v 系数分别为 (−3 ib²/16−12q)h03 与 (3 ib²/16−12q)Gh03。若 h03≠0，则 q=−ib²/64<0，G=0，与 T₀>0 冲突。置 h03=0 后，仅取偶列，D,F,T 各产生 5、9、15 个多项式。每一个都与 h13 无关且仅通过 k2+P2 依赖 k2、P2，故以 P2 表示其和。附加 b·ib−1、q·iq−1 后，在有理数域的十三元多项式环中，Singular 的 slimgb 原样算得唯一约化基元 1。所有实或复参数皆无解。

独立运行 python curve_elliptic_degree4_certificate.py。它从配套spatial_contact_certificate.physical_strain_rows 取物理三行，以 curve_elliptic_quartic_global.py 重建每一次幂和两个奇系数，断言上述剖面消去、行数及特征零标准基。只调用配套的 planar_axis_certificate 确定变量顺序、spatial_finite_characteristic.finite_singular 调用 Singular。时间迹与低次界证明分别见 CURVE_HOLOMORPHIC_TIME_TRACE.md 及配套SPATIAL_CURVE_INFINITY_SLOW_OFFSET.md、SPATIAL_CURVE_ZERO_SHEAR.md。
