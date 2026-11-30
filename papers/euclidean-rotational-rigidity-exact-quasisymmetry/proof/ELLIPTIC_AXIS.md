# 一族通过四阶方程的椭圆函数磁轴无法支撑光滑准对称平衡

考虑[秩一下三角、$[v^2]c_2=0$ 的变曲率闭轴](RANK_ONE_DRIFTS.md)。其中存在嵌入闭轴能通过全部四阶方程。对任一这样的候选，逐阶计算先给出退化方向上的约化磁通全阶平坦。再以实际场强作坐标，比较同一场强值上两张光滑柱面的演化，可证明磁通在一条穿过轴点的横截曲线上处处临界。这同邻近磁面的正则性矛盾，因而排除了这一整支。证明容许无穷阶平坦的光滑剖面。

## 轴上一族曲线的横向变化

上文已得 $z=\kappa^2/4,\ p=(\log\kappa)',\ t=\tau-m=b+a/z,\ H=p^2+t^2+z$。本篇以 $a$ 表示前文的非零常数 $\alpha$，令 $g=m+b,\ K=H-b^2,\ q=1/z,\ y=q/4$。在很小的横盘上，每个已完成的有限阶都可以保面积地消去磁通中含 $u$ 的高阶项。具体地，对任意含因子 $u$ 的齐次项 $uD$，相应 Hamilton 换标的方程为 $eu\,\partial_v G=uD$，沿 $v$ 积分即可。首个尚未判定的纯核项及纵向速度的同阶系数均留作自由参数。

为求第 $n$ 阶混合旋度，先把新增输入取为仅依赖 $u$ 的函数，称其余量为 $R^0$，再补入一般的齐次剖面。可把这些有限阶输入任意光滑延成一变量函数。取 $\alpha=-\Phi_u/c$，$\beta_0(0)=0,\ \partial_u\beta_0=c k_\Phi+P_\Phi$，并定义
$$
 M^2=(k+\alpha\beta_0)/c,\quad B_0=\beta_0/(cM),\quad
 A=(\alpha_u B_0-M_u)/M,\quad j=(MA)^{-1},\quad
 d\rho=A\,du,\quad 2m=(\partial_uB_0+A B_0)/(jA).
$$
取轴上的正支，$M=A=j=1$。以下点号为 $d/d\rho$，$X$ 为位置映射，$b_F$ 为 Frenet 副法向。引入
$$
 S=(\partial_s+\alpha\partial_v)/M,\qquad V=(\partial_v-B_0 S)/j,\qquad
 \chi=X_u\cdot b_F/\kappa,\qquad N=(\partial_u-\chi V)/A .
$$
$S,V$ 对易。轴上 $S=\partial_s,\ V=\partial_v,\ N=\partial_u-\chi\partial_v$。由上面一变量函数的定义还精确地有
$$
 2m=k_\Phi+\frac{kP_\Phi}{c(k+\alpha\beta_0)}.                                      \tag{1}
$$

这里给出求参考余量的局部计算。$O_j$ 表示横向总次数至少 $j$，$S$ 不降低此阶。设之前的旋度已通过，$R^0$ 取下一次齐次项，次数为 $n-1$。将 $B\cdot X_u$ 规约为零，以 $B\cdot X_s=k,\ \det DX=1$ 和圆盘旋度得
$$
 B\cdot X_v=\beta_0+\int_0^u R^0(s,\eta,v)\,d\eta+O_{n+1}.
$$
这些规约在计算时可多做一阶而不改变 $R^0$。实际磁线取单位 Frenet 标架，$p=S\log\kappa,\ H_*=p^2+(\tau-m)^2+z$ 可在所需阶内计算。因为 $\alpha=O_1$，$SX=T+O_{n+1}$。对它沿 $u,v$ 求导、利用上述两个内积与体积，得到
$$
 X_u=(A/\kappa)n_F+\chi\kappa b_F+O_n,\qquad X_v=B_0T+j\kappa b_F+O_n .
$$
在第二式的切向分量，须保留 $(B\cdot X_v-\beta_0)/(cM)$ 的首项。将 $\partial_u X_v=\partial_v X_u$ 投影到切向、副法向分别给出
$$
\begin{split}
 S\chi&=-2Aty-\alpha_u j/M+yR^0+O_n,\\
 V\chi&=j_u/j+B_0\alpha_u/M+A-2Ay(Sp-2t\tau)+O_{n-1}.
\end{split}
$$
第一行的 $R^0$ 来自对刚保留的切向分量取 $\partial_u$，其余两个方向的 $O_n$ 项求导投到切向仍为 $O_n$。副法向误差允许少一阶。由 $VX=\kappa b_F+O_n$ 及 Frenet 方程，
$$
 V\log\kappa=l=-S\tau-2p\tau+O_n,\qquad V\tau=S(Sp+p^2-\tau^2+2z)+O_n .
$$
将这两式代入 $S(V\chi)-V(S\chi)=0$，保留次数 $n-2$。几何项是 $4Ay S H_*$，含余量的项是 $-y\partial_v R^0$。于是
$$
 \partial_vR^0=4[SH_*]_{n-2}.                                                         \tag{2}
$$
此式使用 $A=1+O_1$ 及同一交换关系给出的 $SH_*=O_{n-2}$。

另一横向方向有 $NX=n_F/\kappa+O_n$。由 $N,S$ 的定义和上面的 $S\chi$ 式，$[N,S]=S-2tyV$ 模 $O_{n-1}$ 系数。对 $T,n_F,b_F$ 依次微分，保留到 $O_{n-1}$，得到
$$
 N\log\kappa=L=1+y(-Sp+p^2+3\tau^2-4m\tau),\quad
 Np=p+SL-2tyl,\quad N\tau=2m+S(yl)-2ty(Sp+p^2-\tau^2).
$$
在轴的椭圆函数关系上，$p^2=K-1/q-2abq-a^2q^2,\ Sq=-2pq,\ Sp=-1/q+2aqt$。代入可得 $l=-2gp,\ V\tau=-2gS\tau$，以及
$$
\begin{split}
 &L=1+(K+3g^2-4mg)q/4+gaq^2/2,\\
 &N\tau-aNq=\dot g+\dot a q,\qquad NH_*=\dot H+\mathcal F q,\\
 &\dot g=m+g/2,\qquad b=g-m,\qquad
 \dot a=3a+gK-b(K-g^2)/2,\\
 &\dot H=(4m-2\dot m)b+(7H-3m^2)/2,\qquad
 \mathcal F=(4m+2g-2\dot m)a+H(g^2-K).
\end{split}                                                                          \tag{3}
$$
这些普通微分方程定义 $g,a,H$ 沿 $\rho$ 的参考延拓。第一条混合条件正是 $\mathcal F(0)=0$，因为 $\dot m(0)=k_\Phi(0)-2m(0)$。[椭圆曲线上的符号恒等式和四阶原始旋度复算](../reproduction/proofs/elliptic_axis_certificate.py)

## 按横向次数消去全部核项

令 $E_1=\tau-g-aq,\ E_2=H_*-H$。它们在轴上为零。在 $p\ne0$ 的弧上，若两者是 $O_d$，则其全部 $S$ 导数同为 $O_d$。因此将 $t=b+aq$、$H_*=H$ 及其 $S$ 导数代入上述 Frenet 方程，误差仍为 $O_d+O_{n-1}$。这里可由 $2p\,Sp=S(H_*-t^2-z)$ 依次解出所需的 $p$ 导数。由 $[V,S]=0$，$V$ 在椭圆关系及其各 $S$ 导数上的作用等于 $-2gS$。于是 $VE_1,VE_2,NE_1$ 都为 $O_d+O_{n-1}$，$NE_2=\mathcal F q+O_d+O_{n-1}$。

若 $\mathcal F$ 到 $n-4$ 阶导数已为零，则对 $d=1,\ldots,n-2$ 逐阶比较。$V,N$ 在横盘的一阶主部独立。若某个齐次项在这两个方向上的导数同为零，它就是零。首个可能非零的 $E_2$ 项因 $V=\partial_v$ 于轴上而与 $v$ 无关，其 $\partial_u$ 导数由 $NE_2$ 确定。因 $\rho=u+O_2$，得到
$$
 E_2=\frac{\mathcal F^{(n-3)}(0)}{(n-2)!}\,q\,u^{n-2}+O_{n-1},\qquad
 \partial_vR^0=\frac{4\mathcal F^{(n-3)}(0)}{(n-2)!}\,q' u^{n-2}.                    \tag{4}
$$
$q'$ 是轴上弧长导数。转向点由连续性补齐。这一步只处理有限次导数，无需横向级数收敛。

在第 $n\ge4$ 阶，保留一般的新输入，写
$$
 u^{n+1}\Pi(v/u)=\Phi_{n+1}+eu c_n/2 .
$$
纵向速度的变化对应保面积位移 $(G_v,-G_u)$，其中 $G_v=c_n/2$。与 $eu\partial_v$ 取交换子得到 Hamilton 函数 $eu c_n/2$。因此物理旋度新增项为 $-\Delta_{G^{-1}}(\Phi_{n+1}+eu c_n/2)$。在一点作常数剪切 $x=v-wu$，该算子变成 $-\kappa^2\partial_u^2-y\partial_x^2$。新增余量的 $u^{n-1-j}x^j$ 槽为
$$
 -\frac{\kappa^2(n+1-j)(n-j)\Pi^{(j)}(w)+y\Pi^{(j+2)}(w)}{j!},                     \tag{5}
$$
其中每阶的纯 $u$ 自由位移只影响 $j=0$。由 (4)，参考余量的所有 $j\ge2$ 槽均为零。先取 $j=n-1$，因 $w$ 在 $\mathbb C(z,z')$ 上超越而 $\Pi^{(n+1)}$ 是常数，$\Pi^{(n-1)}$ 必为常数，继而两项均为零。向下至 $j=2$ 即得 $\Pi''=0$。$j=1$ 槽给
$$
 \frac{4\mathcal F^{(n-3)}(0)}{(n-2)!}\,q'=n(n-1)\kappa^2\Pi'.
$$
对真实周期积分，右边常数因子 $\Pi'$ 必为零，再由 $q$ 非恒定得 $\mathcal F^{(n-3)}(0)=0$。由此闭合归纳。尤其 $v^{n+1}$ 系数必为零，而 $eu c_n/2$ 对这个系数没有贡献。前述保面积规约便可把过关的磁通及速度系数都化为仅依赖 $u$。

对每阶延续这一换标，原磁通存在一条形式临界曲线。因 $\Phi_{uu}(0)=-e\ne0$，它的 Taylor 级数由 $\Phi_u=0$ 唯一确定，与实际光滑曲线 $u=\gamma(v)$ 的各阶系数相同。因此其约化临界值全阶平坦。此结论在初始横截面的光滑换标下成立。

## 四阶为何确实容许闭轴

在 $n=4$，三个参考槽分别是 $0,0,2\dot{\mathcal F}(0)q'$，取 $c_4$ 为纯 $u$，再选 $\dot{\mathcal F}(0)=0$ 即可消去。若 $p_2=k_{\Phi\Phi}(0)+P_{\Phi\Phi}(0)$，由 (1) 及 $\Phi=-eu^2/2+O_5$ 得
$$
 \ddot m(0)=(2m-k_\Phi)\,[2+e(k_\Phi/2-2m)]-e p_2/2 .
$$
所以 $\dot{\mathcal F}(0)$ 对 $p_2$ 的斜率为 $ae\ne0$。这个改变至多要求重定前一阶的纯 $u$ 速度，后者在 $\ddot m(0)$ 中已相消。四阶纯 $u$ 槽若在 $\Pi_0=\ell_4=0$ 时为 $r_4(s)$，则一般值为 $r_4-20\kappa^2\Pi_0+4\kappa^2\ell_4'$。取 $\Pi_0=\oint yr_4\,ds/(20L_\Gamma)$，便有周期的 $\ell_4$，其中 $L_\Gamma$ 是积分所用轴长。这证明前文构造的嵌入闭轴确能通过全部四阶条件。[原始场的逐槽检验](../reproduction/proofs/elliptic_axis_certificate.py)

任何真实的孤立轴仍要求约化临界值在 $v\ne0$ 有严格符号。有限次 Taylor 系数无法检测全阶平坦的严格极值。以下转向真实磁场。

## 用物理场追踪退化方向上的实际曲线

在任意秩一轴的一个完整近轴管内，存在另一种光滑作用坐标，可将所有磁学系数写成一个商盘函数及两个一变量剖面。取 $a=|B|^2+2P$，$Y=B\times\nabla a$，这里 $a$ 是坐标，与前面椭圆曲线的常数无关。$\iota_Y\operatorname{vol}=B^\flat\wedge da$，所以准对称生成元 $H_{\rm QS}$ 与 $Y$ 对易。轴上 $da\ne0$，$Y$ 是非零副法向。在 $a$ 的一个局部横截曲线上选轨道相位，沿 $Y$ 流及周期的 $H_{\rm QS}$ 流铺开，得到 $H_{\rm QS}=\partial_s,\ Y=\partial_v$。由 $B^\flat(Y)=0$ 和上述收缩等式，写 $E=|B|^2=a-2P(\Phi)$，精确地有
$$
 \operatorname{vol}=k(\Phi)\,ds\,da\,dv,\qquad B^\flat=k(\Phi)(ds+h\,da).
$$
相位 $s\mapsto s+\chi(a)$ 可使 $h(a,0)=0$。由 $d\Phi=(H_{\rm QS}\times B)^\flat$ 及 $\iota_j\operatorname{vol}=dB^\flat$ 得
$$
 B^a=\Phi_v/k,\quad B^v=-\Phi_a/k,\quad B^s=E/k-hB^a,\qquad
 \partial_v h=-E k_\Phi/k-P_\Phi.                                                    \tag{6}
$$
最后一式用 $j=k_\Phi B+P_\Phi H_{\rm QS}$；分量 $j^s=-(kh)_v/k$ 中的 $k_\Phi\Phi_v h$ 与右边的同项相消。这些坐标式在 $\nabla\Phi=0$、$P_\Phi=0$ 或两者同时成立时仍正则，只除以轴上非零的 $k,E$。空间嵌入 $X$ 还须满足力平衡带来的曲线方程
$$
 X_v=2E^{3/2}\,T\times{\cal S}T,\qquad
 {\cal S}=(B^s\partial_s+B^a\partial_a+B^v\partial_v)/\sqrt E,\qquad T={\cal S}X .
$$
因为 $\nabla_B B=\nabla a/2$，这就是磁力线的副法向速度。式 (6) 中唯一的二变量磁学未知量为 $\Phi(a,v)$。其 $v$ 导数控制穿过 $a$ 等值面的速度。要从轴上的平坦性推出开集上的消失，仍须用嵌入的欧氏度量及周期条件。

已有等磁强结果在有界域的实解析平衡中假定 $B(|B|^2)$ 在全域恒零，并在相应边界条件下证明轴对称。本题要求一个环壳上存在磁镜俘获；此处需要证明的是，沿一条轴全阶消失的偏差能否在真实光滑场中出现。[Peralta-Salas 与 Slobodeanu，定理 1.1 及式 (1.3)](https://arxiv.org/html/2606.13462v1#S1)

## 在同一场强的柱面上排除光滑实现

归一化使轴上 $E=k=1,\ B=H_{\rm QS}=T$。取 $x=E$，令 $V=B\times\nabla x/k$。因为 $\iota_V{\rm vol}=B^\flat\wedge dx/k$，$V$ 与 $H_{\rm QS}$ 对易。用二者的流从商盘的一条横线生成坐标，记 $A=X_s=H_{\rm QS},\ W=X_x,\ V=X_v$，则 $\det(A,W,V)=1$。写 $q=\Phi_x,\ h=\Phi_v,\ d=x/k,\ \lambda=B\cdot W/k$。由 $d\Phi=(A\times B)^\flat$ 和 $B\cdot V=0$ 得
$$
 B=cA+hW-qV,\qquad c=d-\lambda h,\qquad h=B(E),\qquad
 \lambda_v=-xk_\Phi/k^2-P_\Phi/k.
$$
这些系数与 $s$ 无关。沿 Hessian 非退化方向取一条横线，其一维 Morse 坐标满足 $\Phi=\phi_0\pm t^2$。两侧同一小磁面上的 $k,P$ 相等，故它们作为 $\Phi$ 的函数在端点单侧光滑。原来的体积坐标中 $c=1+2u+Au^2+O_3,\ \Phi=-eu^2/2+O_4$，$B^\flat$ 的两个横向分量可取为 $0,Cu+O_2$。于是 $E=1+2u+\mathrm{const}\,u^2+O_3$，且 $B(E)=\Phi_v E_u-\Phi_u E_v=O_3$。在新坐标的轴点有 $q=h=0,\ q_x=Q\ne0$，$h$ 的全部一、二阶导数为零。

置 $L=|A|^2,\ \theta_i=A\cdot X_i/L,\ S_{ij}=X_i\cdot X_j-L\theta_i\theta_j$，其中 $i,j=x,v$。圆盘旋度方程逐个 $s$ 成立，形式为
$$
 {\rm div}_{x,v}\!\left(({\rm cof}\,S)\nabla_{x,v}\Phi\right)
 =k\omega-kk_\Phi/L-P_\Phi,\qquad \omega=\partial_x\theta_v-\partial_v\theta_x.       \tag{7}
$$
将 $B\cdot X_i=k\theta_i+S_{ix}h-S_{iv}q$ 代入 $(dB^\flat)_{xv}=k_\Phi c+P_\Phi$ 即得。这里
$$
 \omega=(W_s\cdot V-V_s\cdot W)/L
       -2[(A\cdot W_s)(A\cdot V)-(A\cdot V_s)(A\cdot W)]/L^2 .
$$
轴上 $V=2\kappa b_F,\ W_\perp=n_F/(2\kappa)+\kappa\eta b_F$，其中 $\eta=\sigma/2+c_*$，常数 $c_*$ 由初始横线确定。式 (7) 中 $(q_x,q_v,h_v)$ 的系数行除以 $\kappa^2$ 是 $(4,-4\eta,\eta^2+1/(4\kappa^4))$。由于 $\sigma$ 在轴的椭圆函数域上超越，这三个函数线性独立。可固定三个弧长点使矩阵可逆，小 $|v|$ 时逆一致有界。这项检验用同一个商盘磁通在整条闭轴各点均须满足旋度方程。[商盘旋度和轴上三个系数的独立代数复算](../reproduction/proofs/elliptic_axis_certificate.py)

在 $x=1$ 构造参考柱面。前文式 (5) 的固定向量 $\mathcal U$ 满足 $(2gT+\kappa b_F)'=-\mathcal U\times T$。故存在一个环境 Killing 场 $K(X)=-\mathcal U\times X+D$，在轴上等于 $2gT+\kappa b_F$。设 $G_v$ 为 $2K$ 的流，$X^r(s,v)=G_v\Gamma(s-4gv)$，记 $T_v$ 为同一等距变换和参数平移对向量场的作用，$A^r=X_s^r,\ V^r=X_v^r$。于是 $X_v^r=2A^r\times A_s^r$。实际力平衡给出
$$
 X_v=(2/k)B\times\nabla_B B+2P_\Phi(B-dA)
     =C A\times A_s+hF_1+qF_2,\qquad C=2x^3/k^4.                                   \tag{8}
$$
系数 $F_1,F_2$ 是实际光滑解及其有限阶导数的函数。由 $q_v=h_v=0$，在 $v=0$ 两个柱面有相同的 $X,X_v,X_{vv}$。写 $W_i=W|_{(x,v)=(1,0)}$，$w_1=\partial_v(T_v^{-1}W)|_0$。体积和 $B\cdot W=k\lambda$ 的一阶变化给出 $w_1=\ell A_i+j(s)V_i$，其中 $\ell=\lambda_v(1,0)$ 是常数。对 (7) 在移动标架中取 $v$ 导数。$q_{xv}=h_{xx},q_{vv}=h_{xv},h_{vv}$ 均为零，$\partial_v|T_v^{-1}V|^2=0$。于是只剩 $\omega$ 对 $w_1$ 的变分。因 $A_i\cdot V_i=(A_i)_s\cdot V_i=A_i\cdot(V_i)_s=0$，该变分为 $j'|V_i|^2$，故 $j$ 是常数。

取 $W^r=T_v(W_i+vw_1)$。它在整个柱面上以 $(\Phi,q,h,q_x,q_v,h_v)=(\phi_0,0,0,Q,0,0)$ 满足 (7)，因为给 $W$ 加常数倍的 $A^r,V^r$ 保持 $\omega, S_{vv}$。它也满足 (8) 的径向导数方程。具体写
$$
 \mathcal D_A U=2(A\times U_{ss}+U_s\times A_s),\qquad
 J^r=6A^r\times A_s^r+Q(-2V^r\times A_s^r-4A^r\times V_s^r-2P_\Phi(\phi_0)V^r).
$$
在 $v=0$，对实际 (8) 取 $x$ 导数恰给 $W_v=\mathcal D_AW+J^r$。在移动标架中参考方程的算子和源项均与 $v$ 无关。分别对 $X_v^r=2A^r\times A_s^r$ 取 $s,v$ 导数可知，相应齐次算子消去 $A_i,V_i$，所以 $W_i+vw_1$ 在移动标架中解该方程。

最后比较两组光滑柱面数据。在弧长周期圈上记 $Z=A-A^r,\ D=W-W^r,\ \delta=|\Phi-\phi_0|+|q|+|h|$，以下均取 $x=1$，$m=6$。式 (8) 给 $\|V-V^r\|_{H^{m-1}}\le C_0(\|Z\|_{H^m}+\delta)$。在三个选定弧长点相减 (7) 并求逆，得到
$$
 |q_x-Q|+|q_v|+|h_v|
 \le C_0(\delta+\|Z\|_{H^m}+\|D\|_{H^2}).                                          \tag{9}
$$
横向度量的横向导数只乘 $q,h$，可用实际解在小闭管上的光滑界。$H^2$ 控制 $W,W_s$ 的点值。为给径向演化同样的估计，展开 $\nabla_BB$ 的二阶导数部分为 $c^2 A_s+2chW_s-2cqV_s+h^2 W_x-2hqW_v+q^2V_v$，一次导数部分是 $(h\partial_x-q\partial_v)$ 分别作用于 $c,h,-q$ 再乘相应基矢。由此
$$
 F_2=(2/k)(-d^2V\times A_s-2d^2A\times V_s-dh_v A\times W+dq_v A\times V)
       -2P_\Phi V\pmod{(h,q)}.
$$
对 (8) 取 $x$ 导数后，$h_x=q_v$ 用 (9) 控制，$q_xF_2$ 的参考值为 $J^r$ 中乘 $Q$ 的项，$C_x$ 的参考值为 6。得到
$$
 D_v=C(A\times D_{ss}+D_s\times A_s)+f,\qquad
 \|f\|_{H^2}\le C_1(\delta+\|Z\|_{H^m}+\|D\|_{H^2}).
$$
对 $U=D_s$ 的方程，最高阶为 $C A\times U_{ss}$，与 $-U_{ss}$ 内积为零。余项 $C U\times A_{ss}$ 分部积分一次，$f_s$ 项同样分部积分一次。加上 $D,U$ 的 $L^2$ 能量即控制 $\|D\|_{H^2}^2$ 的导数。

设 $A_*=(A+A^r)/2$。因 $C$ 与 $s$ 无关，由 (8) 得 $Z_v=C(A_*\times Z_{ss}+Z\times(A_*)_{ss})+f_0$，其中 $\|f_0\|_{H^m}\le C_2\delta$。恒等式 $|A|^2=(k^2+|\nabla\Phi|^2)/x$ 和 $\nabla\Phi=q\nabla x+h\nabla v$ 控制 $A_*\cdot Z$ 及任意固定阶的 $s$ 导数，界为常数乘 $\delta$。将参考主法向投影到 $A_*^\perp$ 并归一化，取定向周期正交标架。$Z$ 的两个横向分量 $\zeta$ 的方程主部为 $aJ\zeta_{ss}+b_1\zeta_s$，其中 $a=C|A_*|>0$，$J$ 是平面直角旋转，$b_1$ 为实标量。因为该标架在平面内的联络是 $J$ 的标量倍数，上式中的一阶系数是实标量。纵向分量及其导数归入 $O(\delta)$ 的源。对 $j=0,\ldots,m$ 将 $\partial_s^j\zeta$ 的平方以 $a^{j-1}$ 加权积分，主部产生的一阶反对称项因 $(a^j)_s=ja^{j-1}a_s$ 相消。实标量输运项分部积分一次即可。这些能量之和 $N$ 满足 $|N'|\le C_3(N+\delta^2)$ 且 $\|Z\|_{H^m}^2\le C_4(N+\delta^2)$。

由 $\Phi_v=h$ 和 (9)，把 $N,\|D\|_{H^2}^2,(\Phi-\phi_0)^2,q^2,h^2$ 相加得零初值非负能量 $\Lambda$，满足 $|\Lambda'|\le C_5\Lambda$。双向积分给出 $q=h=0$ 于 $x=1$ 的一段开区间。商盘曲线 $(1,v)$ 正则并穿过轴点，与去轴小管中 $d\Phi\ne0$ 冲突。上述结论仅用到轴上 $B(E)$ 的二阶横向消失、已分类的椭圆函数轴和它的三个独立系数。余下秩一与一般秩二相位的排除见[有理相位归约](SPATIAL_CURVE_RATIONAL_REMAINDER.md)。[磁轴以外的正则性](MAGNETIC_AXIS.md)
