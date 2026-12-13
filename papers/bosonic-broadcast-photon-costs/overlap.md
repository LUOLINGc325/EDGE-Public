# 低能量下两端检验的重叠

[返回正文](paper.md) · [附录目录](README.md)

## 1　算子命题和依赖

取 $E_{BC}=E$，沿用正文的 $\eta_j,v_j,G_j,r_j,E_j,E_{BC},D$ 和 $M_j\ge e^{nr_j}$。边缘记为 $\mathcal E_B,\mathcal E_C$。令 $\lambda=\eta_C/\eta_B\in(0,1)$，$d=v_C-\lambda v_B\ge0$，$\mathcal T$ 是透射率 $\lambda$、真空输出均值 $d$ 的热衰减器，因此 $\mathcal E_C=\mathcal T\circ\mathcal E_B$。下文 $\mathcal E_B,\mathcal E_C,\mathcal T$ 表示相应的 $n$ 次幂，星号为对偶映射。$U_m,V_k$ 为分别作用于 B、C 输出并与总光子数对易的正收缩，且 $\sum_m U_m,\sum_k V_k$ 在各自空间上均至多 $n^p I$，$p$ 固定。令

$$
 A_{mh}=\Pi_h\mathcal E_B^*(U_m)\Pi_h,\qquad
 Z_{kh}=\Pi_h\mathcal E_C^*(V_k)\Pi_h .
$$

**引理 6。** 存在 $\delta_0,c,C>0$，使所有充分大 $n$ 和 $0<\delta\le\delta_0$ 满足

$$
 \sup_{h\le n(E_{BC}-\delta)}
 \frac1{M_B M_C}\sum_{m,k}\|A_{mh}Z_{kh}\|
 \le C\exp(-c n\delta^2).                                      \tag{25}
$$

常数依赖于固定信道、速率和 $p$，不依赖具体译码器。引理只用两个边缘和退化恒等式，也可用于没有共同物理实现的两个假想边缘。下文的成本结果仍取原物理模型。引理没有把分立成功率的和当作联合成功概率。

以下用到[谱估计与解析补充](details.md)中的两项结论。

1. 谱估计给出如下秩界。$\phi(x)=g(\lambda g^{-1}(x)+d)$。有限秩输出投影 $P$ 满足

$$
 \operatorname{rank}\mathbf1_{[\theta,1]}(\mathcal T^*P)\ge b\ge1
 \quad\Longrightarrow\quad
 n\phi(\log b/n)\le\log\operatorname{rank}P+
 C_1\big(\sqrt{n(1+\log(1/\theta))}+\log(1/\theta)\big).        \tag{26}
$$

该界依赖正文引用的多模有限能量热衰减最小输出熵定理。不会把投影秩的比较换成一般态的精确 Rényi 优化。
2. 对单个强端的逐次 Stinespring 等距 $W$（以下 $W$ 表示 $n$ 次幂），像投影的多项式逼近给出下文使用的乘积积分估计。这里 $\mathcal P=WW^*$，积分分割为 B 和该等距的环境。$X_u,Y_u$ 是与任何标签无关的收缩。

## 2　弱端投影的秩转移

只需证明 $n\delta^2$ 足够大时的 (25)，其他情形增大常数 $C$ 后由范数至多 1 得出。以下常数的选择先固定速率及信道，令 $\delta_0<\min(1,E_{BC}/2)$ 充分小。写

$$
 x=v_B+\eta_BE_B,\qquad y=v_C+\eta_C E_B,\qquad z=v_C+\eta_C E_{BC}.
$$

于是 $g(x)=g(v_B)+r_B$，$g(z)=g(y)+r_C$，$\phi(g(x))=g(y)$，且 $x,y,z>0$。

把 $V_k$ 压到末端总数 $q\le n(z-\eta_C\delta/2)$，得 $V_k^0$。因 $V_k$ 与总数对易，差为正且由高数投影控制。对 $h\le n(E_{BC}-\delta)$，所有归一化 $h$ 光子输入在 C 输出的总数律是 [单端计数 (5)](single.md)，均值至多 $n(z-\eta_C\delta)$。其中心对数矩母函数在原点附近至多 $C_2 n s^2$，因加数只有两类且 $h=O(n)$。取正 $s$ 为 $\delta$ 的充分小常数倍，得

$$
 \|\Pi_h \mathcal E_C^*(V_k-V_k^0)\Pi_h\|\le e^{-c_2 n\delta^2}.    \tag{27}
$$

令 $\kappa=\eta_C\ell_z/2>0$。截断空间维数至多
$\exp(n g(z-\eta_C\delta/2))\le\exp(n(g(z)-\kappa\delta))$。
前一步由 $\binom{n+q}{q}\le e^{n g(q/n)}$，后一步由 $g$ 的凹性。均匀平均弱标签，得到

$$
 \frac1{M_C}\sum_k\operatorname{Tr}V_k^0
 \le n^p e^{n(g(y)-\kappa\delta)} .
$$

除去至多 $\exp(-\kappa n\delta/8)$ 比例的标签，均有
$\operatorname{Tr}V_k^0\le e^{n(g(y)-3\kappa\delta/4)}$。
为此用 Markov 并吸收 $p\log n\le\kappa n\delta/8$，该吸收对 $n\delta^2$ 充分大且 $n$ 充分大一致成立。

在合格标签上取 $\theta=e^{-\alpha n\delta^2}$，$\alpha>0$ 为小常数。置

$$
 P_k=\mathbf1_{[\theta,1]}(V_k^0),\qquad
 W_k=\mathcal T^*P_k,\qquad Q_k=\mathbf1_{[\theta,1]}(W_k).
$$

$V_k^0\le P_k+\theta I$ 本身只是算子序比较。为控制乘积，先精确分解
$V_k^0=P_k V_k^0 P_k+R_k$，$0\le R_k\le\theta I$，并记
$B_k=\mathcal T^*(P_k V_k^0 P_k)$。则 $0\le B_k\le W_k\le I$，且

$$
 \|(I-Q_k)B_k\|^2
 =\|(I-Q_k)B_k^2(I-Q_k)\|
 \le \|(I-Q_k)W_k(I-Q_k)\|\le\theta .                     \tag{28}
$$

这里不要求 $B_k,W_k$ 对易。选择 $\alpha\delta_0\le \kappa/4$，则
$\operatorname{rank}P_k\le\theta^{-1}\operatorname{Tr}V_k^0
 \le e^{n(g(y)-\kappa\delta/2)}$。
若 $P_k$ 为零则 $Q_k=0$。否则用 (26)，先充分减小 $\alpha$，再取 $n\delta^2$ 足够大，使其误差除以 $n$ 至多
$C_1\delta(\sqrt{\alpha+1/(n\delta^2)}+\alpha\delta)\le\kappa\delta/4$。
故 $Q_k$ 有限秩，且非零时
$\phi(n^{-1}\log\operatorname{rank}Q_k)\le g(y)-\kappa\delta/4$。
$\phi$ 递增且为 1-Lipschitz，因为对 $s>0$，
$\lambda\ell_{\lambda s+d}\le \lambda\ell_{\lambda s}\le\ell_s$。
由 $\phi(g(x))=g(y)$ 得

$$
 \operatorname{rank}Q_k\le \exp(n(g(x)-\beta\delta)),\qquad
 \beta=\kappa/4.                                            \tag{29}
$$

## 3　先截取强端输出谱，再近似像投影

固定 $h\le n(E_{BC}-\delta)$。对每对合格弱标签与任意强标签，取单位向量 $\psi_{mk}\in\operatorname{ran}\Pi_h$ 实现 $\|A_{mh}Z_{kh}\|$。记 $v_{mk}=W\psi_{mk}$，其强端约化态为 $\rho_{mk}$。在 $v_{mk}$ 中仅保留强端 $\rho_{mk}$ 本征值不超过

$$
 d_*=\exp[-n(g(v_B)-\beta\delta/2)]
$$

的分量 $v_{mk}^0$。则

$$
 \|v_{mk}-v_{mk}^0\|\le C_3 e^{-c_3 n\delta^2},\qquad
 \rho_{mk}^0=\operatorname{Tr}_{\rm env}|v_{mk}^0\rangle\langle v_{mk}^0|
 \le d_* I.                                                 \tag{30}
$$

$v_B=0$ 时直接成立。若 $v_B>0$，舍去向量的平方范数至多
$2\operatorname{Tr}(\rho_{mk}-(d_*/2)I)_+$。固定总数输入使输出按总数分块，[单端计数](single.md)的主序把每块正部的迹上界化为方向输入比较量。比较谱 (6) 的每一项至多
$\exp[-(n-1)\log(1+v_B)-\ell_{v_B} t]$。
要大于 $d_*/2$，必要条件是
$t<(n-1)v_B-\beta n\delta/(4\ell_{v_B})$
（对足够大 $n\delta$）。其总比较质量由 $n-1$ 个均值 $v_B$ 的几何变量的下尾控制，Chernoff 界给 (30)。这是关于整个 $h$ 光子空间的结论。

因为 $W^*U_mW$ 与 $\Pi_h$ 对易，原乘积对 $\psi_{mk}$ 的作用为

$$
 \Pi_h W^* U_m\mathcal P\,(\mathcal T^*V_k\otimes I)v_{mk}.
$$

在此式先用 (27) 截断弱端，误差至多 $e^{-c_2 n\delta^2}$。严格地说，(27) 是输入压缩界，故此步在原来的 $A_{mh}Z_{kh}$ 表达式中完成，再用 $W^*U_m W$ 与 $\Pi_h$ 对易去掉中间的 $\Pi_h$。其次丢去 $R_k$，用 (28) 把 $B_k$ 换成 $Q_kB_k$，最后以 (30) 换成 $v_{mk}^0$。三步误差之和至多 $\theta+\sqrt\theta+C_3e^{-c_3 n\delta^2}$。至此所有误差前面都只有收缩。

现在才使用[谱估计与解析补充第 2 节](details.md)的像投影逼近，取近似阶数 $k_0=\lfloor\alpha' n\delta^2\rfloor$。其范数误差至多 $e^{-2k_0}$，总质量至多 $e^{C_4\sqrt{\alpha'}n\delta}$。固定积分项 $u$，去掉左侧收缩后有

$$
 \begin{aligned}
 &\|(U_m X_u Q_k B_k\otimes Y_u)v_{mk}^0\|^2\\
 &\qquad\le d_*\operatorname{Tr}
    (U_m X_u Q_k B_k^2 Q_k X_u^* U_m)
 \le d_*\operatorname{Tr}(U_m X_u Q_k X_u^*).
 \end{aligned}
$$

这里先用 $Y_u^*Y_u\le I$，再用 $\rho_{mk}^0\le d_*I$，最后用 $B_k^2\le I$、$U_m^2\le U_m$。固定 $k,u$ 后在 $m$ 上平均，得到

$$
 d_* n^p\operatorname{rank}(Q_k)/M_B
 \le n^p \exp(-\beta n\delta/2)
$$

作为平均平方范数的上界，使用了 (29) 和 $g(x)=g(v_B)+r_B$。取均方根，再乘近似质量，选 $\alpha'$ 足够小使 $C_4\sqrt{\alpha'}<\beta/8$。积分后此项至多 $e^{-c_4 n\delta}$。对于 $n\delta^2$ 足够大的范围，$e^{-2k_0}\le C_5 e^{-c_5 n\delta^2}$。加上先前误差和不合格弱标签的比例，得到 (25)。若在舍去强端高谱分量之前就展开像投影，近似质量可能压过 $e^{-c_3 n\delta^2}$，不能由该计算推出结论。
