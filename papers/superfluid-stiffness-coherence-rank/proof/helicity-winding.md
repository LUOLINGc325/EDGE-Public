# 有限自由易感性蕴含平衡螺旋模量消失

设无限图有自由、共紧的 $\mathbb Z^2$ 周期作用，每胞有 $q$ 个点、有限个边型，各边的两端胞坐标之差有统一界 $r$。取有限非负周期键 $J_e$、固定 $0\lt \beta\lt \infty$ 及标准相互作用 $-J_e\cos(\theta_u-\theta_v)$。取 $N\times N$ 胞的周期环面，沿每种有向边给定在无限覆盖图中的胞位移 $\delta_e\in\mathbb Z^2$。总扭角 $\alpha\in\mathbb R^2$ 在该边上施加相位 $\alpha\cdot\delta_e/N$。改变元胞代表只引起规范变换。令 $Z_N(\alpha)$ 为配分函数，$F_N(\alpha)=-\beta^{-1}\log Z_N(\alpha)$。

**定理。** 若每种根点 $a$ 的无限体积自由基本易感性 $\sum_y\langle\cos(\theta_a-\theta_y)\rangle_{\rm free}$ 有限，则存在只依赖固定图、耦合和温度的 $C,c>0$，使充分大的 $N$ 满足

$$
  \sup_{\alpha\in\mathbb R^2}|F_N(\alpha)-F_N(0)|
       \le C N^4 e^{-cN},
  \qquad
  0\preceq D_\alpha^2 F_N(0)\preceq C N^4 e^{-cN}\,I .
  \tag{H1}
$$

在单位胞的正交坐标下，总扭角 Hessian 正是二维平方环面按面积归一的相位梯度响应。一般原胞基矩阵 $B$、面积 $A=|\det B|$ 下，面积归一的物理张量是 $A^{-1}B D_\alpha^2F_N(0)B^{\mathsf T}$。因此静态平衡螺旋模量在上述区域的热力学极限为零。结论适用于微观原图，且允许不同键型、零键、交叉通道和固定尺寸的束状元胞。

## 1. 周期环面上的统一指数相关

写 $g_N(x,y)=\langle\cos(\theta_x-\theta_y)\rangle_N$，$g_S$ 为诱导有限图 $S$ 上的自由相关。由有限易感性与 Ginibre 单调性，每个根点型都有一个有限胞盒 $S_x$，使 $\sum_{z\in\partial S_x}g_{S_x}(x,z)\le\eta\lt 1$。具体地，充分大胞盒的内边界落在无限图相关尾和小于 $\eta$ 的区域。点型有限，可统一选择 $\eta$ 及所有胞盒的最大半径 $R\ge1$。当 $N$ 大于这些胞盒连同一层邻域的直径时，它们的所有平移均同构地嵌入周期环面。只要 $y\notin S_x$，Lieb–Rivasseau 不等式给出

$$
  g_N(x,y)\le
     \sum_{z\in\partial S_x} g_{S_x}(x,z)\,g_N(z,y).
$$

每次迭代使根的环面胞距离至多移动 $R$。以 $d_N$ 表示周期胞坐标的 $\ell^\infty$ 距离，迭代至多保留 $\eta^{\lfloor d_N(x,y)/R\rfloor-1}$ 倍的平凡上界。因此存在与 $N$ 无关的 $C_0,\mu>0$，使 $g_N(x,y)\le C_0e^{-\mu d_N(x,y)}$。这里自由内盒与周期外图的区别确保估计适用于零扭角周期态。[Lieb 不等式](https://doi.org/10.1007/BF01982712) · [Rivasseau 的平面转子证明](https://doi.org/10.1007/BF01982714) · [van Engelenburg–Lis，引理 17](https://doi.org/10.1007/s00220-022-04550-3)

## 2. 总扭角测量整数电流绕数

把每条边的 Boltzmann 因子展开为两个有向指数的幂级数。角积分要求流量守恒。零扭角的有向股数为 $n_e^+,n_e^-\ge0$，其权重正比于 $\prod_e(\beta J_e/2)^{n_e^++n_e^-}/(n_e^+!n_e^-!)$ 并满足离散散度为零。选定边方向后置 $j_e=n_e^+-n_e^-$ 和

$$
  W=\frac1N\sum_{e}\delta_ej_e\in\mathbb Z^2 .
$$

任意守恒电流可分为有向闭路；每条闭路提升到覆盖图后的胞位移是 $N$ 的整数倍。这也给出了 $W$ 的整数性。符号约定取 $Z_N(\alpha)/Z_N(0)=\mathbb E_0 e^{i\alpha\cdot W}$；反转全部方向说明分布关于零对称。局部股数有所有矩，故

$$
   D_\alpha^2 F_N(0)=\beta^{-1}\mathbb E_0[WW^{\mathsf T}].
   \tag{H2}
$$

## 3. 用基本相关压制绕行概率

给定有向守恒电流，在每个点把进入的股与离开的股作独立的均匀配对。这给出 van Engelenburg–Lis 的定向闭环系综。对任意不同的 $a,b$，以 $m_{a,b}$ 表示从 $a$ 到 $b$ 且内部不再经过 $a,b$ 的闭环片段数。一条闭环同时访问 $a,b$ 等价于 $m_{a,b}>0$。引理 8 的路径反转恒等式以及引理 12 的二次谐波不等式给出

$$
 \mathbb P_0(m_{a,b}>0)
 \le 2\langle\cos 2(\theta_a-\theta_b)\rangle_N
 \le 4 g_N(a,b)^2 .
 \tag{H3}
$$

这两条有限图结论不依赖平面嵌入。异质边权下，原路径反转保持每条无向边的总股数，因此因子 $\prod_e(\beta J_e/2)^{n_e^++n_e^-}$ 在对应项中相同；二次谐波界来自逐边非负耦合的 Ginibre 不等式。零边可直接删去。[van Engelenburg–Lis，第 3 节、引理 8 和 12](https://doi.org/10.1007/s00220-022-04550-3)

若 $W\ne0$，每种配对都至少产生一条有非零绕数的闭环。沿此环提升，从任意起点出发，在一条非零绕行坐标上，达到半周期的首次跨越给出一对顶点，其环面胞距离至少为 $N/2-r$。对至多 $q^2N^4$ 对顶点使用并集界、(H3) 和第 1 节的指数估计，即得

$$
  \mathbb P_0(W\ne0)\le C_1N^4e^{-c_1N} .
  \tag{H4}
$$

## 4. 绕数二阶矩和自由能

置 $M_e=n_e^++n_e^-$。对任意 $s>0$，只将一条边的耦合乘 $e^s$ 并比较原角积分，得到

$$
  \mathbb E_0 e^{sM_e}
  =\frac{Z_N(0;J_e\mapsto e^sJ_e)}{Z_N(0;J)}
  \le \exp[(e^s-1)\beta J_e] .
$$

因此每边股数的四阶矩有统一上界。由 $\#E(G_N)=O_G(N^2)$、$|\delta_e|\le C_G$ 与 Minkowski 不等式，$\lVert |W|\rVert_4\le C_2N$。Cauchy–Schwarz 不等式和 (H4) 给出

$$
  \mathbb E_0 |W|^2
  \le \lVert |W|\rVert_4^2\,\mathbb P_0(W\ne0)^{1/2}
  \le C_3 N^4e^{-c_1N/2}.
$$

这与 (H2) 证明 Hessian 界。对任意实总扭角，$|Z_N(\alpha)/Z_N(0)-1|\le2\mathbb P_0(W\ne0)$；当 $N$ 充分大时，取对数得到 (H1) 的自由能界。证毕。

## 5. 加强单个铁磁耦合时的有限体积比较

对任意有限余弦图和任意固定实边相位 $A$，扭转代价 $\Delta F_J(A)=F_J(A)-F_J(0)$ 单调不减于每个 $J_e$。其导数是

$$
 \partial_{J_e}\Delta F_J(A)=
  \langle\cos(\nabla_e\theta)\rangle_0-
  \langle\cos(\nabla_e\theta-A_e)\rangle_A\ge0.
 \tag{H5}
$$

符号可由 Messager–Miracle-Solé–Pfister 的比较得到，也可直接证明。用独立变量 $\theta=u+v,\ \eta=u-v$ 作 Haar 积分；这个满射群同态把乘积 Haar 测度推为乘积 Haar 测度。分子中两份能量之和在替换 $v\mapsto-v$ 后为 $\sum_f2\beta J_f C_f(u)C_f(v)$，其中 $C_f(u)=\cos(\nabla_f u-A_f/2)$。标记边上的余弦差成为 $2S_e(u)S_e(v)$，其中 $S_e(u)=\sin(\nabla_eu-A_e/2)$。展开指数后每一项均为非负系数乘上实积分 $\int S_e(u)\prod_f C_f(u)^{k_f}\,du$ 的平方。这证明 (H5)。对 $J'\ge J$ 和 $A$ 取任意一参数扭转 $tA$，两项扭转代价在零点均取零，沿 $t$ 作二阶展开即得 $D^2F_{J'}(0)\succeq D^2F_J(0)$，其中 Hessian 限于同一组扭转方向。[Messager–Miracle-Solé–Pfister](https://doi.org/10.1007/BF01624786) · [Dario–Garban，命题 A.16](https://doi.org/10.1007/s00220-025-05269-7)

## 适用边界

(H1) 使原微图的有限易感证书成为同一温度严格零静态面积刚度的证书。正温刚度下界需要对至少一个方向证明 $\liminf_{N\to\infty}\mathbb E_0[(p\cdot W)^2]>0$；正定张量需要在所有单位方向取得统一的正下界。基本相关或二次谐波的代数下界可以由可收缩的大环贡献，因此已有代数相关比较没有提供这个绕数下界。此处保留低温正刚度和临界跃变的判定。