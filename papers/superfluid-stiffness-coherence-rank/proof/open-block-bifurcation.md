# 自由布朗轨道方块的临界分岔与全部边界端口

取固定 \(\ell>0\)，令 \(Q_\ell\) 是从归一化 Haar 分布出发、生成元为 \((\ell/2)\partial_\theta^2\) 的圆布朗路径 \(X(t)=(\cos\theta_t,\sin\theta_t)\)，\(0\le t\le1\)。在闭单位正方块中，水平行以 \(y\) 作标签，竖直列以 \(x\) 作标签。两族条件路径律记为 \(\nu_H^y,\nu_V^x\)，标签边缘均为 Lebesgue 测度。记
\[
 h(x,y)=\mathbb E_{\nu_H^y}X(x),\qquad
 v(x,y)=\mathbb E_{\nu_V^x}X(y).
\]
在所有这样的概率核上考虑
\[
 {\cal F}_\lambda=\lambda\!\int_{[0,1]^2} h\cdot v
 -\int_0^1 D(\nu_H^y\Vert Q_\ell)\,dy
 -\int_0^1 D(\nu_V^x\Vert Q_\ell)\,dx .                         \tag{B1}
\]
引入 \(L^2[0,1]\) 的实对称积分算子
\[
 C(s,t)=\tfrac12e^{-\ell|s-t|/2},\qquad r=\|C\|_{2\to2}.
\]
取正首本征函数 \(p\)，令 \(\int p^2=1\) 并设 \(\phi(x,y)=p(x)p(y)\)。

**定理。** 若 \(0\le\lambda\le1/r\)，(B1) 的极大点只有两族零场参考律。在每个固定 \(\ell>0\)，存在 \(\delta_\ell>0\)，使 \(1/r\lt \lambda\lt 1/r+\delta_\ell\) 时，全部极大点恰组成一条共同 \(O(2)\) 旋转轨。它们的连续代表满足
\[
 h(x,y)=h_\lambda(x,y)n,\qquad v(x,y)=v_\lambda(x,y)n,
 \qquad n\in S^1,
 \qquad \min_{[0,1]^2}\{h_\lambda,v_\lambda\}>0.                    \tag{B2}
\]
这里下界对每个固定 \(\ell,\lambda\) 成立。因此整个闭方块包括角点与边界标记轨的倾斜均值同向严格为正。还有 \(\ell r\to2\)。从这些已证明的右邻区间中可选 \(\ell_j\to\infty,\ \lambda_j/\ell_j\downarrow1/2\)。

## 1. 自由布朗的逐偶矩界及严格四阶余量

对实向量试场 \(f\in L^1([0,1];\mathbb R^2)\)，写
\[
 Y_f=\int_0^1 f(t)\cdot X(t)\,dt,\qquad \Psi(f)=\log\mathbb E_{Q_\ell}e^{Y_f}.
\]
对任意 \(M\lt \infty\) 有常数 \(c_{\ell,M}>0\)，使 \(\|f\|_1\le M\) 时
\[
 \Psi(f)\le\tfrac12\langle |f|,C|f|\rangle-c_{\ell,M}\|f\|_1^4
            \le\tfrac r2\|f\|_2^2-c_{\ell,M}\|f\|_1^4.               \tag{B3}
\]

写 \(a=\ell/2\)。对于有序时刻 \(t_1\le\cdots\le t_{2m}\)，记 \(d_j=t_{j+1}-t_j\)。展开每个余弦的两个字符，Haar 初值只留下 \(\sum_i\epsilon_i=0\)，各独立布朗增量的特征函数给
\[
 \mathbb E\prod_i\cos\theta_{t_i}
 =2^{-2m}\sum_{\epsilon_i=\pm1,\ \sum\epsilon_i=0}
    \exp[-a\sum_{j=1}^{2m-1}S_j^2d_j],
 \qquad S_j=\sum_{i\le j}\epsilon_i .                               \tag{B4}
\]
若将某个余弦换成 \(\cos(\theta_{t_i}-\alpha_i)\)，各项仅乘单位复相。故任意向量试场的偶矩不大于将所有方向改为同一方向、幅度取 \(|f|\) 后的偶矩。奇矩因同时旋转半周而为零。

从左到右读一条平衡符号序列。遇到与栈顶相反的符号时将二者配成一对并弹出栈顶，否则将新符号入栈。每步剩余符号同号，第 \(j\) 个间隙上的跨越对数恰为 \(|S_j|\)。给定无向配对至多有 \(2^m\) 种原始符号序列，因为每一对可选两种方向。由 \(S_j^2\ge|S_j|\)，(B4) 上界为
\[
 \sum_{\pi\ {\rm 配对}}\prod_{\{i,j\}\in\pi} C(t_i,t_j).
\]
这是协方差为 \(C\) 的实高斯过程的 Wick 偶矩。于是 \(\mathbb E Y_f^{2m}\) 逐阶不超过方差 \(\sigma^2=\langle|f|,C|f|\rangle\) 的中心高斯偶矩。

在 \(m=2\)，四个同向角的 Wick 四点函数减去 (B4) 正好为
\[
 e^{-a(d_1+d_3)}
 \left[\tfrac12e^{-2a d_2}-\tfrac18e^{-4a d_2}\right]
 \ge \tfrac38e^{-3a}.                                                 \tag{B5}
\]
因此四阶偶矩差至少为 \((3/8)e^{-3a}\|f\|_1^4\)。对指数级数逐项相减，\(e^{\sigma^2/2}-\mathbb E e^{Y_f}\) 至少为该量除以 \(4!\)。因为 \(\sigma^2\le\|f\|_1^2/2\)，用 \(\log A-\log B\ge(A-B)/A\) 即得 (B3)。特别地，若 \(p>0\)，则
\[
 \kappa=\operatorname{cum}_4\!\left(\int p(t)\cos\theta_t\,dt\right)\lt 0.  \tag{B6}
\]

## 2. 全局极大点在临界右方一致趋零

极大点存在。把一族路径律看作固定标签边缘的概率测度，参考测度为 \(dy\,Q_\ell\) 或 \(dx\,Q_\ell\)。相对熵次水平集紧，标签边缘约束闭。能量是两联合测度的乘积对有界连续函数 \(((y,X),(x,Y))\mapsto X(x)\cdot Y(y)\) 的积分。参考律给值零，能量上界有限，故极大化序列的两个熵均有界，取弱极限即达极大。

在每个水平纤维对熵变分取 \(f=h(\cdot,y)/r\)，竖直纤维取 \(v(x,\cdot)/r\)。由于均值模长至多一，(B3) 可用统一常数。由 \(2h\cdot v\le|h|^2+|v|^2\) 得
\[
 {\cal F}_\lambda\le\tfrac{\lambda-1/r}{2}(\|h\|_2^2+\|v\|_2^2)
 -c\int_0^1\!\left(\int_0^1|h(x,y)|\,dx\right)^4dy
 -c\int_0^1\!\left(\int_0^1|v(x,y)|\,dy\right)^4dx.                  \tag{B7}
\]
当 \(\lambda\le1/r\)，达到零必有两均值为零，代回 (B1) 得两个熵均为零。这证明临界处的全局唯一性。对 \(\lambda\downarrow1/r\) 的最大解，(B7)、\({\cal F}_\lambda\ge0\) 与 Jensen 给 \(\|h\|_1+\|v\|_1=O_\ell((\lambda-1/r)^{1/4})\)。

对单纤维定义
\[
 G(f)(t)=\frac{\mathbb E[X(t)e^{Y_f}]}{\mathbb E e^{Y_f}} .
\]
单独极大化一族的条件路径律，熵变分等号给唯一的指数倾斜。因此每个极大点都满足
\[
 h=G_x(\lambda v),\qquad v=G_y(\lambda h),                            \tag{B8}
\]
下标表示沿该坐标逐纤维作用，条件路径律也由这些场唯一确定。对实试场，沿连接两试场的直线求导得到协方差，故 \(\|G(f)-G(g)\|_\infty\le2\|f-g\|_1\)。将 (B8) 的两式先后使用便有
\[
 \|h\|_\infty\le4\lambda^2\|h\|_1,\qquad
 \|v\|_\infty\le4\lambda^2\|v\|_1.                                    \tag{B9}
\]
这使所有极大点在临界右方一致进入一致范数的小球。

(B8) 有联合连续的代表。在有界倾斜下，纤维沿路径坐标的模连续度由 \(e^{2\lambda}\mathbb E|X(t)-X(s)|\le C_{\ell,\lambda}|t-s|^{1/2}\) 控制。先给几乎每个 \(x\) 的竖直纤维选取此连续版本；用 \(G_x(\lambda v)\) 重新定义 \(h\)。上段的 \(L^1\) Lipschitz 界把竖直纤维的一致模传给 \(h\) 的 \(y\) 方向，沿 \(x\) 的模则来自路径自身。于是 \(h\) 在闭方块联合连续。再用 \(G_y(\lambda h)\) 定义 \(v\)，两式依连续性处处成立。包括标签端点在内的条件律均用 (B8) 对应的连续倾斜版本。

## 3. 临界右方的唯一非零分支

在 \(E=C([0,1]^2;\mathbb R^2)\) 上消去 \(v\)，设
\[
 {\cal T}(h,\lambda)=h-G_x\big(\lambda G_y(\lambda h)\big).
\]
在零场附近这是实解析映射。纤维指数级数对复一致范数小球一致收敛，分母一致靠近一，可逐纤维展开逆元。其在 \(h=0\) 的导数为 \(I-\lambda^2 C_x C_y\)。\(C_xC_y\) 的空间核 \(C(x,s)C(y,t)\) 严格正、连续、对称，故紧；首特征值 \(r^2\) 的标量空间恰为 \(\mathbb R\phi\)，且 \(\min\phi>0\)。这可由正核的简单首本征值或单坐标谱的张量积得到。闭方块连续函数空间中的所有非零特征函数都与 \(L^2\) 积分算子的连续代表相同。

设 \(Pz=\phi\int\phi z\)。在 \((0,\lambda_c)\)、\(\lambda_c=1/r\)，\(I-\lambda_c^2 C_x C_y\) 限制于 \((I-P)E\) 可逆。解析隐函数定理对 \((I-P){\cal T}=0\) 给
\[
 h=\phi A+w(A,\lambda),\qquad Pw=0,\qquad
 \|w(A,\lambda)\|_\infty=O_\ell(|A|^3),\quad A\in\mathbb R^2.           \tag{B10}
\]
余项估计对附近 \(\lambda\) 一致。零次消失是因 \(h=0\) 始终为解，一次消失是因导数保持主空间，二次消失来自奇对称。\(O(2)\) 等变性使约化方程为
\[
 \int\phi\,{\cal T}(\phi A+w,\lambda)
 = A\left[1-\lambda^2r^2+b(\lambda)|A|^2+O_\ell(|A|^4)\right]=0 .      \tag{B11}
\]
具体地，固定一个单位方向，沿此直线的约化映射由镜像对称保持同一直线，限制其上的解析标量函数为奇，再作转动即可。

为计算符号，在该方向写 \(G(f)=Cf+D_3(f,f,f)/6+O(\|f\|_\infty^5)\)，其中 \(D_3\) 是 \(G\) 的三阶导数。对 \(f=\phi\)，逐纤维第四累积量给
\[
 \langle\phi,D_{3,x}(\phi,\phi,\phi)\rangle
 =\langle\phi,D_{3,y}(\phi,\phi,\phi)\rangle
 =\kappa\int_0^1 p^4 .
\]
\(C_x\phi=C_y\phi=r\phi\)。内层的三次项经外层线性化后投影，系数为 \(\lambda^4r\,\kappa\int p^4/6\)；外层的三次项投影给 \(\lambda^6 r^3\,\kappa\int p^4/6\)。线性余项 \(w\) 的投影经导数后仍为零，(B10) 中的 \(w\) 对其他项只贡献五阶及以上。因此
\[
 b(\lambda_c)=-\frac{\kappa\int p^4}{3r^3}>0 .                         \tag{B12}
\]
对 (B11) 括号内的解析函数，以 \(|A|^2\) 作标量未知量再用隐函数定理。在临界右方充分邻近处恰有一个小正根，其渐近值为 \((\lambda^2 r^2-1)/b(\lambda_c)\)。

对每个这样的 \(\lambda>1/r\)，两族分别用场 \(\epsilon\phi n\) 倾斜作试态。两种均值的首项均为 \(\epsilon r\phi n\)，每族积分熵为 \(\epsilon^2 r/2+O_\ell(\epsilon^4)\)。故试态值为 \((\lambda r^2-r)\epsilon^2+O_{\ell,\lambda}(\epsilon^4)>0\)，只需对给定 \(\lambda\) 取足够小的 \(\epsilon>0\)。任一极大点都非零，(B9) 又使它落在 (B10) 的唯一性邻域，故只剩 (B11) 正根对应的共同旋转轨。

取 \(A=sn\)、\(s>0\)。关于 \(n\) 轴的镜像固定 \(A\)，解的唯一性使 \(h,v\) 逐点平行于 \(n\)。由 (B10) 及 (B8)，两者在该轴的分量分别为 \(s\phi+O_\ell(s^3)\) 与 \(\lambda r s\phi+O_\ell(s^3)\)，均在整闭方块一致成立。\(\min\phi>0\) 给 (B2)。

## 4. 向弱交点阈值选取参数

Schur 界及常函数试探给
\[
 \frac2\ell-\frac{4(1-e^{-\ell/2})}{\ell^2}
 =\langle 1,C1\rangle \le r
 \le\sup_s\int_0^1C(s,t)\,dt \lt \frac2\ell .
\]
从而 \(\ell r\to2\)。对任一趋于无穷的 \(\ell\)，取
\(\lambda_\ell=1/r+\tfrac12\min\{\delta_\ell,1\}\)，即有 \(\lambda_\ell/\ell>1/2\) 且趋于 \(1/2\)；再取严格下降子列即可。此处每个 \(\ell\) 先固定，未使用对分岔区间长度或端口幅度一致于 \(\ell\) 的下界。(B1) 的开放器件路径极限与从有限端口接合得到宏观结论，分别需要相应的有限器件及接合证明。[开放器件的经验路径与标记端口](open-block-large-deviations.md)
