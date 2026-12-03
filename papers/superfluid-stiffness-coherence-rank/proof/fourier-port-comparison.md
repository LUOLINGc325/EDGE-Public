# 多端余弦器件的傅里叶比较与共同角星替换

真实器件可以用许多不同物理自旋同时对外连接。下述有限图定理将一个器件的有限多个低阶 Fourier 系数用于任意大网络，所得比较对网络大小和外部整数角色同时成立。

## 1　有限端口的正核判据

在 $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ 上使用归一化 Haar 测度。真实有限器件有 $P$ 个不同端口角 $\theta\in\mathbb T^P$、内部角 $\eta$，各键为 $J_e\cos\ell_e(\theta,\eta)$，其中 $J_e\ge0$，$\ell_e$ 是齐次整数线性形式。普通微观键取相邻两角之差。令 $F(\theta)$ 为积分掉内部角后的端口联合密度，再归一以使 $\int F=1$。它为实、偶、连续，记 $M(a)=\int F(\theta)e^{-ia\cdot\theta}d\theta$。逐边 Bessel 展开给 $M(a)\ge0$。任选另一实偶端口概率密度 $H$，记其系数为 $N(a)$。

称连续实核 $D(u,v)$ 正定，如果任意有限点集的矩阵 $[D(u_i,u_j)]$ 半正定。真实器件满足
$$
                  D_{F,F}(u,v)=F(u-v)F(u+v)\quad\text{正定}.           \tag{T1}
$$
事实上，把两份内部角写成 $\eta_-=r-s,\ \eta_+=r+s$。这一满射群同态推前乘积 Haar 到乘积 Haar，且
$$
 \sum_e J_e[\cos\ell_e(u-v,r-s)+\cos\ell_e(u+v,r+s)]
   =2\sum_e J_e\cos\ell_e(u,r)\cos\ell_e(v,s).
$$
展开右端的指数，逐项对 $r,s$ 积分便得到非负系数乘 $g_{\mathbf d}(u)g_{\mathbf d}(v)$ 的和，其中 $g_{\mathbf d}(u)=\int\prod_e\cos(\ell_e(u,r))^{d_e}\,dr$。绝对一致收敛来自 $\exp(2\sum J_e)\lt \infty$，归一常数为正。

若存在端口环面上的概率测度 $\nu$ 使 $H=F*\nu$，则
$$
                     D_{F,H}(u,v)=F(u-v)H(u+v)\quad\text{正定}.         \tag{T2}
$$
对每个 $t$ 选任一可测的半角 $t/2$。(T2) 的左侧是 $D_{F,F}(u-t/2,v-t/2)$ 按 $\nu(dt)$ 的平均，所选半角的不同代表给相同乘积。其 Fourier 形式也给出完整的整数奇偶限制。按 $e^{ip\cdot u-iq\cdot v}$ 排列的系数矩阵为
$$
 \mathcal K_{p,q}=
 \begin{cases}
 M((p+q)/2)N((p-q)/2),&p\equiv q\pmod2\text{ 逐坐标},\\
 0,&\text{其他}.
 \end{cases}                                                         \tag{T3}
$$
在相同奇偶类写 $p=\varepsilon+2i,\ q=\varepsilon+2j$。若 $N(b)=M(b)\widehat\nu(b)$，(T3) 正是 (T1) 的该块与正定矩阵 $[\widehat\nu(i-j)]_{i,j}$ 的 Schur 乘积。平移证明也适用于 $\nu$ 有奇异部分的情形。

## 2　固定多个端口与带限星

给一个依参数 $K$ 变化的真实器件族。固定有限 $P$，设存在 $\gamma_i>0$ 使
$$
 \lim_{K\to\infty}M_K(b)=\prod_{i=1}^P\gamma_i^{|b_i|}
 \quad\left(b\in\mathcal S_P:=
       \{0,\pm1\}^P\cap\{b:\textstyle\sum_i b_i=0\}\right).           \tag{T4}
$$
每个 $\gamma_i$ 可以依端口位置。取 $0\lt s_i\lt \min(1/2,\gamma_i/2)$。让一个均匀共同角 $\phi$ 对所有端口发出条件密度 $1+2s_i\cos(\theta_i-\phi)$，并记积分后的归一密度为
$$
 H(\theta)=\int\prod_i[1+2s_i\cos(\theta_i-\phi)]\,d\phi,\qquad
 N(b)=\mathbf1_{\mathcal S_P}(b)\prod_i s_i^{|b_i|}.                 \tag{T5}
$$
则对所有充分大的 $K$，(T2) 对 $(F_K,H)$ 成立。为证此点，在 $\mathcal S_P$ 上置 $\widehat\nu_K(b)=N(b)/M_K(b)$，其余整数处均置零。(T4) 使所需的全部分母严格正。对应有限三角多项式一致收敛到
$$
 \int\prod_i[1+2(s_i/\gamma_i)\cos(\theta_i-\phi)]\,d\phi
             \ \ge\ \prod_i(1-2s_i/\gamma_i)>0.                     \tag{T6}
$$
所以 $\nu_K$ 在充分大的 $K$ 上有正密度，常数系数为一。逐项 Fourier 乘积即得 $F_K*\nu_K=H$。器件数种类型有限时取各阈值之最大。这里先选 $P$，再选 $K$；阈值允许依赖 $P$。固定 $K$ 后每种器件的复制数没有上限。高于一次的端口 Fourier 系数没有出现在 (T4) 的假设中。

## 3　同时替换与真实观测

取全网公共变量 $X\in\mathbb T^d$，对每块 $B$ 用整数群同态 $L_B$ 读出其端口角。允许不同块使用公共变量。设所有公共键的权为 $A(X)=\exp[\sum_j J_j\cos(\ell_j\cdot X)]$，$J_j\ge0$。考虑两个归一概率密度
$$
 p_F(X)\propto A(X)\prod_B F_B(L_BX),\qquad
 p_H(X)\propto A(X)\prod_B H_B(L_BX).
$$
若每个 $(F_B,H_B)$ 满足 (T2)，则任意 $m\in\mathbb Z^d$ 满足
$$
               \langle\cos(m\cdot X)\rangle_F
                    \ge \langle\cos(m\cdot X)\rangle_H.               \tag{T7}
$$
两边之差乘两份配分函数。真变量取 $X=U-V$，星变量取 $X'=U+V$。余弦之差为 $2\sin(m\cdot U)\sin(m\cdot V)$，两份密度的未归一乘积成为核
$$
 A(U-V)A(U+V)\prod_B D_{F_B,H_B}(L_BU,L_BV).
$$
公共键部分由 (T1) 正定。拉回、有限个核的点乘均保持正定。将核与 $2\sin(m\cdot U)\sin(m\cdot V)$ 作双重 Haar 积分为非负，可用有限 Riemann 和取极限。这一证明把全部块同时替换。带限单键 $1+2s\cos$ 的自双核一般不正定，例如 (T3) 中 $p=2$ 的对角为零而 $(p,q)=(2,0)$ 的系数为 $s^2$。同时替换只需要真块与对应星块之间的混合核正定。

普通端口整数源可直接取作 $m$。在周期网络中也可把两个割缝角 $\alpha$ 纳入 $X$，将带割缝的公共微键写成整数线性形式。若各块内部穿缝相位是端口变量的整数规范变换，可在 $L_B$ 的端口坐标中加入相应 $\alpha$ 的整数倍。取 $m\cdot X=w\cdot\alpha$ 时，(T7) 比较两模型指定绕数相对各自零扇区的权重比，归一化由对 $\alpha$ 作 Fourier 投影给出。一个带任意固定受挫相位的外环境需要另行检查上面的公共双核条件。真实原图的扭角角色与 (D2)–(D4) · [Ginibre 的一般相关不等式](https://doi.org/10.1007/BF01646537)
