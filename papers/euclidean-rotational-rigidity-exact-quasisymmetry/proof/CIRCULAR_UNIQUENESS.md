# 光滑圆形磁轴上的唯一延拓

设 $\Gamma$ 是半径 $R_0$ 的几何圆，用 $x=R-R_0,\ y=Z,\ z=R_0\phi$，并令 $K=\partial_\phi$。定向取准对称生成元 $H=K$ 于轴上，定义 $d\Phi=(H\times B)^\flat$。若轴上某处 $\Phi_{yy}\ne0$，则整个实心环体有普通旋转对称性。这覆盖所有横向 Morse 圆轴，也覆盖某些横向 Hessian 秩一的圆轴。磁场、生成元与压强均只须光滑。定理把圆轴上的全阶相等提升为真正的开管相等。[圆轴全阶相等](MAGNETIC_AXIS.md) · [正则磁面的全域延拓](SMOOTH_CONTINUATION.md)

## 物理方程与磁镜截面

写 $E=|B|^2,\ I=B\cdot H,\ P=\mu_0 p,\ a=dI/d\Phi,\ \gamma=dP/d\Phi$。由全阶相等，$I,P,\Phi,E$ 的横向 Taylor 系数均与 $z$ 无关。在固定 $z$ 的直线 $x=0$ 上，$\Phi_{yy}\ne0$ 使 $\Phi$ 在一维 Morse 坐标中为 $\Phi_0\pm t^2$。$I,P$ 在每张磁面上恒定，因此是 $t$ 的光滑偶函数，也就是 $t^2$ 的单侧光滑函数。故本证明用到的 $a,\gamma$ 及其磁通导数有界。

设
$$
f=K\Phi,\quad u=[K,B],\quad U=u+\gamma f B/E,\quad g=B\cdot U,\quad
W=EH=IB+B\times\nabla\Phi,\quad D=2\gamma W+B\times\nabla E.
$$
$U,f$ 在整轴上所有横向阶都消失。用 $j=aB+\gamma H$、$K$ 是等距生成元以及 $WE=0$ 得到
$$
|\operatorname{curl}U|+|\operatorname{div}U|\le C(|U|+|f|),\quad
Bf=-U\cdot\nabla\Phi,\quad
Df=2Wg+(afB+Iu+u\times\nabla\Phi)\cdot\nabla E .                  \tag{1}
$$
在 $[K,j]$ 中出现的 $\gamma B\times\nabla f/E$ 与 $\operatorname{curl}(\gamma f B/E)$ 中的导数项抵消。轴上 $\nabla E=e\,e_R,\ e=-2E_0/R_0\ne0$，且 $Dx=0,Dy\ne0$。

固定 $0<\delta<1$，用权 $\varphi=-\log\rho+\rho^\delta$，以 $\|F\|_\varphi=\|\exp(\lambda\varphi)F\|_2$ 记加权范数。对去轴小管的截断 $\xi$，令 $F=\xi U,\ q=\xi f,\ b_\xi=|\nabla\xi|(|U|+|f|)$。有如下输运估计
$$
\|q\|_\varphi\le C\{\|F\|_\varphi+
 \lambda^{-1/2}\|\rho\nabla F\|_\varphi+\|b_\xi\|_\varphi\}.          \tag{2}
$$

若 $\Phi_{xy}\ne0$，取 $\rho=r=\sqrt{x^2+y^2}$。由于 $B_R=-\Phi_y/R$ 模整轴平坦项，在 $y=0$ 的两条射线上 $B\varphi$ 的极限非零。$rD\varphi$ 趋于 $-(Dy)|_\Gamma\sin\theta$，$\theta$ 为子午极角，因而 $(B\varphi)^2+(rD\varphi)^2$ 在整个小管有正下界。向量场 $V=(B\varphi)B+(rD\varphi)rD$ 的散度有界。对 $\exp(2\lambda\varphi)q^2V$ 积分散度得 $\lambda\|q\|_\varphi\le C\|Vq\|_\varphi$，代入 (1) 即得 (2)。

若 $\Phi_{xy}=0$，令 $S=E_x\Phi_y-E_y\Phi_x$。因 $S_y|_\Gamma=e\Phi_{yy}\ne0,\ S_x|_\Gamma=0$，零集含磁镜截面 $\Sigma=\{y=s(x,z)\}$，其中 $s=O(x^2)$。$HE=H\Phi=0$ 且 $H\phi\ne0$，所以 $\Sigma$ 上有完整的一形式等式 $E_xd\Phi=\Phi_x dE$。由 $KE=2g-2\gamma f$ 得 $|f|\le C|x||U|$。从 $\Sigma$ 以 $D/(Dy)$ 发流，坐标为起点 $(b,s(b,z_0),z_0)$ 与流时 $t$。取 $\rho=(b^2+t^2)^{1/2}$。此坐标的体积密度正且上下有界，且 $\rho/r=1+O(r)$ 在吹起的极坐标中光滑。轴向沿流的位移可为 $O(t)$。

在 $t$ 的每个半轴置 $v=\operatorname{arsinh}(|t|/|b|)$，于是 $\rho=|b|\cosh v,\ |dt|=\rho\,dv$。对 $v\ge w\ge0$，$\exp(\lambda\varphi)\sqrt\rho$ 在两点的比值至多为 $\cosh(v-w)^{-\lambda/3}$；这来自 $\cosh v/\cosh w\ge\cosh(v-w)$ 和充分小的 $\rho$。该核的 $L^1,L^2$ 范数依次为 $O(\lambda^{-1/2}),O(\lambda^{-1/4})$。沿 $t$ 积分 $q$，用卷积估计后，内部项为 $C\lambda^{-1/2}\|\rho\partial_t q\|_\varphi$；起点迹项至多为 $C\lambda^{-1/4}\|\exp(\lambda\varphi(|b|))|b|^{1/2}q(b,0,z_0)\|_2$。在 $|t|\le|b|/\sqrt\lambda$ 上权可与中心值一致比较，用一维迹不等式及 $\Sigma$ 上的界将此迹项控制为 $C(\|\rho F\|_\varphi+\lambda^{-1/2}\|\rho^2\partial_t F\|_\varphi)$。再用 (1) 控制 $\partial_tq$，即得 (2)。

## 包含任意轴向频率的散度与旋度估计

对上面任一种 $\rho$ 与紧支于去轴小管的光滑一形式 $F$，有
$$
\mathcal A(F)=\sqrt\lambda\|\rho^{\delta/2-1}F\|_\varphi+
 \lambda^{-1/2}\|\rho^{\delta/2}\nabla F\|_\varphi
\le C(\|\operatorname{div}F\|_\varphi+\|\operatorname{curl}F\|_\varphi). \tag{3}
$$
证明用欧氏 Hodge–Dirac 算子 $d+d^*$。令 $s_0=\log\rho$，沿 $\nabla\rho/|\nabla\rho|^2$ 输运子午极角和轴弧长坐标 $\theta,z$。相对原几何坐标，它们对 $\rho$ 的流速分别为 $O(1),O(r^2)$，系数在吹起空间光滑。取 Clifford 乘法 $c(v)=v^\flat\wedge-\iota_v$，将 $\rho(d+d^*)$ 左乘 $-c(n)/|\nabla\rho|$，$n$ 为单位法向。在极限旋转标架中表示分量，并对层上固定测度 $d\theta dz$ 取切向算子的自伴部分。所得算子为
$$
\partial_{s_0}+A+1/2+O(\rho),\qquad
A=A_0+Q,\quad A_0=J_1\partial_\theta+Z,\quad Z=J_2\rho\partial_z .
$$
$J_i$ 为反对易的实反对称正交常矩阵，$J_i^2=-1$。极角标架的 Clifford 旋转给出常数 $1/2$，其反周期符号不影响分部积分。这里 $n,\rho\nabla\theta,\nabla z$ 与极限法向、角向、轴向单位矢量的差均为 $O(\rho)$，同样的阶数适用于 $\partial_{s_0},\partial_\theta,\partial_z$ 导数。因此若 $d_0^2=\|\partial_\theta w\|^2+\|\rho\partial_z w\|^2$，则单层有 $\|Qw\|+\|Q'w\|\le C\rho(d_0+\|w\|)$。体积元与 $\rho^2ds_0\,d\theta\,dz$ 一致可比。

共轭后置 $m=1/2-\lambda\varphi_{s_0}\asymp\lambda$，记 $h=\|(A+m)w\|,\ v_0=\|w\|$。反对易性给出 $d_0=\|A_0w\|$ 及 $\operatorname{Re}\langle A_0w,Zw\rangle=\|Zw\|^2$，故 $d_0\le C(h+mv_0)$。平方积分有正项 $\|w_{s_0}\|^2,\ h^2,\ \lambda\delta^2\rho^\delta v_0^2$，须扣去 $\operatorname{Re}\langle A'w,w\rangle$。其中 $A'=Z+Q'$。用
$$
m\operatorname{Re}\langle w,Zw\rangle=
\operatorname{Re}\langle(A+m)w,Zw\rangle-\|Zw\|^2-\operatorname{Re}\langle Qw,Zw\rangle
$$
得 $\operatorname{Re}\langle w,Zw\rangle\le Ch^2/m+C\rho^2mv_0^2$。另有 $|\langle Q'w,w\rangle|\le h^2/8+C\rho m v_0^2$。由于 $\rho=o(\rho^\delta)$，缩小固定管并取充分大 $\lambda$ 可吸收这些误差和零阶项。用 $d_0$ 的界恢复切向导数，解开共轭恢复法向导数，再用体积元的可比性即得 (3)。

在 $\rho<\epsilon$ 上有 $\|F\|_\varphi+\lambda^{-1/2}\|\rho\nabla F\|_\varphi\le C\epsilon^{1-\delta/2}\mathcal A(F)$。将 (1)–(3) 联立得 $\mathcal A(F)+\|q\|_\varphi\le C\|b_\xi\|_\varphi$。固定 $\lambda$，先令内截断半径 $\eta\downarrow0$；由整轴平坦性，该误差对任意整数 $N>\lambda$ 是 $O(\eta^{N-\lambda})$。再令 $\lambda\to\infty$，外截断上较小的权迫使内管 $U=f=0$。于是 $[K,B]=KP=0$，近轴每面 $E$ 非常数，保持 $E$ 的本原 Boozer 方向唯一，故 $H=K$。正则面唯一延拓给出整个实心环体的旋转。

## 副法向二次项为零时

若 $\Phi_{xx}\ne0,\Phi_{xy}=\Phi_{yy}=0$，用 $x$ 方向的一维 Morse 坐标仍可得到光滑剖面。全阶轴对称性给出模平坦项的方程 $\Delta^*\Phi=-II'-R^2P'$，其中 $\Delta^*=\partial_{xx}+\partial_{yy}-R^{-1}\partial_x$，撇号对 $\Phi$ 求导。若 $\Phi_y$ 有首个非零齐次项 $v_m$，沿 $y$ 微分可知 $v_m$ 是二维调和齐次多项式。只要 $v_m(1,0)=0$，这个角零点便是单根。由 $R^2E=I^2+\Phi_x^2+\Phi_y^2$ 模平坦项，得 $E_y=O(r^m)$ 与 $S=e v_m+O(r^{m+1})$。将 $x^{-m}S(x,xu,z)$ 光滑延至 $x=0$，用隐函数定理同样得到 $y=O(x^2)$ 的磁镜截面，故 (1)–(3) 继续适用。若 $m$ 为偶数，$\Phi(0,y)$ 在轴取极值迫使 $v_m(0,1)=0$，调和性又给出 $v_m(1,0)=0$。奇数阶一般不保证此条件。

具体地，在 $x=0$ 给定 $\Phi(0,y)=y^4,\ \Phi_x(0,y)=d y^3,\ d\ne0$，解析方程 $\Delta^*\Phi=R^2$ 可对 $\Phi_{xx}$ 解出，Cauchy–Kowalevski 定理给出轴对称局部平衡。取 $I$ 为非零常数、$P=-\Phi$。沿固定 $y$ 的线有极小点 $x=O(y^3)$，极小值为 $y^4+O(y^6)$，故磁轴被嵌套小磁面包围。此时 $v_3=4(y^3-3x^2y)+d(3xy^2-x^3)$，所有 $y=o(x)$ 上 $S=-ed x^3+o(x^3)$。这说明一般光滑平衡确实允许这里使用的磁镜截面偏离指定切线。

## 有磁剪切而磁通沿整轴平坦的精确对照

取 Constantin、La 与 Vicol 的轴对称局部解 $\psi$。它在 $(R_0,0)$ 有 Morse 极小值；其无量纲式 (66)、(73)、(93) 给出正定 Hessian。记其解析剖面为 $A,P_b,F^2$，有 $A=a\psi,\ P_b'=-(a+b)$，其中 $a,b>0$，并满足
$$
|\nabla\psi|^2+F^2=2R^2 A,\qquad -\Delta^*\psi=(F^2)'/2+R^2P_b'.
$$
原构造中环向分量的平方根在轴线上退化。下式只使用其平方和上述两个精确恒等式。[原文式 (15)、(22)、(23)、(50) 及定理 2](https://web.math.princeton.edu/~const/remgav.pdf)

取 $I_0>0$ 和 $\lambda(\psi)=\psi^k$（正整数 $k$）或 $\lambda(\psi)=\exp(-1/\psi)$ 并光滑延以零。置
$$
\Phi=\int_0^\psi\lambda(t)\,dt,\quad I^2=I_0^2+\lambda^2 F^2,\quad
P_\psi=\lambda^2 P_b'-2\lambda\lambda' A,
\quad B=R^{-1}(-\Phi_y\,e_R+I\,e_\phi+\Phi_x\,e_Z).
$$
$B$ 与 $P$ 穿轴光滑。直接对 $\Phi$ 用链式法则得 $-\Delta^*\Phi=(I^2/2)_\Phi+R^2P_\Phi$，故力平衡精确成立。小磁面处 $P_\psi<0$，且 $E=I_0^2/R^2+2\lambda^2A$。每张充分小的正则面有两个简单磁镜转向极值，因为 $R$ 在围绕 Morse 极小值的小等值线上恰有两个非退化极值。作用角可在每张正则面取通常的轴对称 Boozer 角，螺旋度为 $(1,0)$。

令 $D(\psi)=\partial_\psi\int_{\psi'\le\psi}R^{-1}\,dR\,dZ$，其中 $\psi'$ 表示积分点处的值。Morse 坐标和圆周平均给出光滑且轴值为正的 $D$。一周场线所经环向角为 $I D/\lambda$，所以 $\iota=2\pi\lambda/(I D)$。因 $\lambda'/\lambda\to+\infty$，充分小的每张正则面上都有非零磁剪切。幂函数给任意高的有限消失阶；指数函数使全部横向磁通系数消失，与纯环向真空场的磁场 Taylor 系数也完全相同。尽管空间场光滑，指数例的 $P_{\Phi\Phi}\sim-2a/\psi^3$。故磁剪切、压力梯度和磁镜条件确实容许没有有界二阶磁通剖面的圆轴。这里的构造具有欧氏旋转对称性。

## 有限阶退化时只剩两种首项

设 $h=\pm(\Phi-\Phi|_\Gamma)>0$ 于去轴小管，且首个横向非零 Taylor 项为 $H_{2k}(x,y)$，$k\ge2$。取号的依据是小管中的 $\Phi$ 为正则磁面标签，所有横向系数与 $z$ 无关。则 $H_{2k}$ 只能为正数乘 $(x^2+y^2)^k$ 或某个非零实线性式的 $2k$ 次幂。还有 $|j|=O(h^{1-1/k})$。在第一种情形下，$u=h^{1/k}$ 是穿轴光滑且横向 Morse 的磁面标签。

取一条横截面直线，使 $H_{2k}$ 在其上为正，且 $R$ 和 $E$ 的方向导数非零。这些条件的公共方向集非空。作保向一维光滑换元，线上有 $h=t^{2k}$。$t$、$-t$ 对应同一磁面，故对 $L=j\cdot B$ 有
$$
a=\frac{L(t)-L(-t)}{E(t)-E(-t)},\qquad \gamma=(L-aE)/I .
$$
分子分母除以 $t$ 得光滑偶函数，分母在零非零。因此 $a,\gamma$ 都是 $u=t^2$ 的单侧光滑函数。取环向电流的分量，利用 $H-K$ 整轴平坦，得 $\Delta^*\Phi=-Ia-R^2\gamma$ 模平坦误差。在线上左端为 $O(t^{2k-2})$，其两侧差是 $O(t^{2k-1})$。两侧 $R^2$ 相差非零一次项，于是 $\gamma=O(u^{k-1})$，回代得 $a=O(u^{k-1})$。这也给出所述电流界。

取环向方程的最低阶，得到 $\Delta H_{2k}=c H_{2k}^{(k-1)/k}$。若 $c=0$，非负齐次调和多项式在圆周上的均值为零，矛盾。取 $k$ 次方并作唯一因子分解，由 $k,k-1$ 互素知 $H_{2k}$ 为某二次式 $Q$ 的 $k$ 次幂乘正常数。$Q$ 可选为非负；若 $k$ 偶且 $Q$ 变号，则右端在两符号区域分别等于符号相反的同一次多项式，不能同时等于 $\Delta H_{2k}$。代回得到 $|\nabla Q|^2$ 正比于 $Q$，所以 $Q$ 的各非零特征值相等，给出所列两类。

若 $H_{2k}=c(x^2+y^2)^k$，在子午极坐标中，$u/r^2$ 穿过 $r=0$ 光滑且有正极限。为了验证笛卡尔光滑性，设 $S=\mathbb C[[x,y]]$，通过极坐标嵌入 $\mathbb C(e^{i\theta})[[r]]$。环向方程给出 $D=u^{k-1}A(u,x)$，其中 $D\in S$，$A(0,0)\ne0$，后者由最低阶 $\Delta H_{2k}\ne0$ 得到。按指数模 $k$ 将 $A$ 分组，利用 $u^k=h\in S$，可视其为系数在 $S$ 的关于 $u$ 的多项式。$u$ 在 $\operatorname{Frac}(S)$ 上的任何共轭均为 $\omega u$，$\omega^k=1$。共轭保持 $D$，比较最低径向阶得 $\omega^{k-1}=1$，故 $u\in\operatorname{Frac}(S)$。由 $S$ 整闭及 $u^k\in S$，得 $u\in S$。取该形式级数的光滑实现，实际函数与之相差极坐标平坦项。任何有限次笛卡尔微分损失的 $r$ 的幂均被平坦性吸收，轴向微分同理。于是 $u$ 整轴光滑，横向 Hessian 定号。将正的环向磁通密度在其小圆盘内积分，亦得横向 Morse 的归一化环向磁通。首项为线性式幂的分支缺少各方向统一的径向下界，全平坦的对照也不属于该有限阶分类。

## 有限阶圆形首项的光滑唯一延拓

在上一节的 $H_{2k}=c(x^2+y^2)^k$ 分支，整个实心环体仍具有普通旋转对称性。证明须允许 $a_\Phi,\gamma_\Phi$ 在轴上发散。

保留式 (1) 的 $U,W,D$，令 $d=2k-2\ge2,\ s=d\Phi/du=\pm ku^{k-1}$，置 $\eta=K\Phi/u=\pm ku^{k-2}Ku$。因 $a,\gamma=O(u^{k-1})$ 在 $u$ 中光滑，有 $|u a_\Phi|+|u\gamma_\Phi|\le C$。故散旋式右端改为 $C(|U|+|\eta|)$，又有 $B\eta=-(s/u)U\cdot\nabla u=O(r^{d-1}|U|)$。$E_xu_y-E_yu_x=0$ 给出 $y=O(x^2)$ 的截面 $\Sigma$；面上 $E_xdu=u_xdE$ 和 $KE=2B\cdot U-2\gamma K\Phi$ 给 $|\eta|\le Cr^{d-1}|U|$。由 $T=D/(Dy)$ 取前述坐标 $(\beta,t,z_0)$、$\rho^2=\beta^2+t^2$。因 $u=c_0r^2+O(r^3),\ c_0>0$，有 $u\asymp\rho^2$。$T$ 的几何坐标分量和 $\Sigma$ 的横向系数与轴角无关至任意阶，对输运常微分方程逐阶微分得 $\partial_z\beta,\partial_z t$ 平坦。$\nabla\Phi=H\times B$ 则给出 $|B\beta|+|Bt|\le C\rho^{d+1}$。

下面各范数取同一权。选 $\lambda\in\mathbb N+1/2$，此时式 (3) 的左端还可加 $\|F/\rho\|_\varphi$，记加强的左端为 $A_\lambda(F)$。为验证此项，在 (3) 的平方积分中保留 $\|Zw\|^2/(2m)$，它由该式证明中的反对易恒等式和 Cauchy 不等式给出。在 $\lambda\rho^\delta\ge 1/8$ 处，正项 $\lambda\rho^\delta\|w\|^2$ 已足够。其余层上 $m=1/2+\lambda-\lambda\delta\rho^\delta$ 到所有半整数的距离至少 $3/8$。角频率 $n\in\mathbb Z+1/2$、轴频率 $\zeta$ 的极限算子 $A_0$ 谱为 $\pm\sqrt{n^2+\rho^2\zeta^2}$。若正根距 $m$ 小于 $1/8$，则 $|n|\le m-3/8$，必有 $\rho^2\zeta^2\ge c m$。逐频得 $\|w\|\le C(\|(A_0+m)w\|+\|Zw\|/\sqrt m)$。以 $A$ 替代 $A_0$ 时，$O(\rho)(h+m\|w\|)$ 的误差可吸收，因为此区有 $\rho m=O(\epsilon^{1-\delta})$。积分与还原体积元给出所需加强项。

对去轴截断记 $F=\xi U,q=\xi\eta,G=B\cdot F,e_\xi=\rho^{-3}|\nabla\xi|(|U|+|\eta|)$。$Bq=O(\rho^{d-1}|F|+e_\xi)$。将 (1) 中 $Df$ 的方程除以 $u Dy$ 可写为
$$
Tq=(c_1/u)BG+(Y/u)\cdot\nabla G+R,
\quad c_1=2I/(Dy),\quad Y=2(B\times\nabla\Phi)/(Dy),\quad
|R|\le C(\rho^{-2}|F|+\rho^{-1}|q|+e_\xi),
$$
其中 $|Y|\le C\rho^{d+1}$。为处理 $BG/u$，写 $w=e^{\lambda\varphi}$，在 $t$ 的两个半管以
$$
m_0=\operatorname{sgn}(t)\,\rho[2+\exp(-\sqrt\lambda\,|t|/\rho)]/\sqrt\lambda
$$
作乘子。令 $v=|t|/\rho$，则 $-w^{-2}\partial_t(w^2m_0)$ 等于 $2(1-\delta\rho^\delta)\sqrt\lambda v(2+e^{-\sqrt\lambda v})+(1-v^2)e^{-\sqrt\lambda v}-v(2+e^{-\sqrt\lambda v})/\sqrt\lambda$。按 $\sqrt\lambda v\le1$ 或 $\ge1$ 分区得正的统一下界。乘以 $w^2m_0q$ 积分时，光滑体积密度带来的误差为 $O(\rho/\sqrt\lambda)$。有 $|Bm_0|\le C\rho^{d+1},\ |B\varphi|\le C\rho^d$。

沿 $B$ 将 $BG$ 分部积分。$Bu=0$；导数落在 $q$ 上的内部项由 $C\lambda^{-1/2}\|\rho^{(d-2)/2}F\|_\varphi^2$ 及截断项控制。落在 $m_0,c_1,w^2$ 上时，$w^2|qF|$ 的系数依次至多为 $C\rho^{d-1},C/(\sqrt\lambda\rho),C\sqrt\lambda\rho^{d-1}$。$Y$ 项中的微分系数至多 $C\rho^d/\sqrt\lambda$；$R$ 项贡献至多 $C\lambda^{-1/2}(\|q\|_\varphi\|F/\rho\|_\varphi+\|q\|_\varphi^2)$ 加截断误差。两次分部积分在 $\Sigma$ 上的迹，由 $|q|\le C\rho^{d-1}|F|$ 及 $|Bt|\le C\rho^{d+1}$ 控制为 $C\int_\Sigma w^2\rho^{2d-1}|F|^2/\sqrt\lambda$。在 $|t|\le |\beta|/\sqrt\lambda$ 上用一维迹不等式，得到 $C(\|\rho^{d-1}F\|_\varphi^2+\lambda^{-1}\|\rho^d\nabla F\|_\varphi^2)$。合并后
$$
\|q\|_\varphi\le C(\lambda^{-1/4}+\epsilon^{1-\delta/2})A_\lambda(F)+C\|e_\xi\|_\varphi .
$$
这利用 $d\ge2$，例如 $\sqrt\lambda\rho^{d-1}|F|\le\epsilon^{d-\delta/2}\sqrt\lambda\rho^{\delta/2-1}|F|$。散旋估计给出 $A_\lambda(F)\le C(\|F\|_\varphi+\|q\|_\varphi+\|e_\xi\|_\varphi)$。先缩小 $\epsilon$，再取大 $\lambda$，即能吸收。固定 $\lambda$ 时整轴平坦性足以去掉内截断，再令 $\lambda\to\infty$ 得内管 $U=\eta=0$。故 $[K,B]=KP=0$，从开管的欧氏旋转按正则面延拓到全域。

## 秩一有限阶首项也有光滑磁面标签

设圆轴上 $h=\pm(\Phi-\Phi_0)$ 的首项为 $c^k\ell^{2k}$，其中 $k\ge2$、$c>0$，$\ell$ 为子午平面上的单位线性坐标。即使退化方向上没有任何幂次下界，$u=h^{1/k}$ 仍穿轴光滑。取子午正交坐标 $(x,y)$ 使 $x=\ell$，固定轴角，在每条固定 $y$ 的直线上求局部极小值得 $\rho(y)$。则 $\rho(y)>0$ 于小的 $y\ne0$，而 $\rho$ 在 $0$ 的全部导数均为零。这排除了退化方向上极小值有有限消失阶的候选，也排除了此分支的全部普通轴对称平衡。

由前文同一磁面的两点相减，$a=u^{k-1}\bar a(u),\ \gamma=u^{k-1}\bar\gamma(u)$，两系数均单侧光滑。物理标量 $W=j\cdot B$ 满足精确等式
$$
 W=u^{k-1}A(X,u),\qquad A(X,t)=E(X)\bar a(t)+I(X)\bar\gamma(t).
$$
$A$ 在轴上非零。事实上 $\Delta^*h$ 的首项为 $2k(2k-1)c^k x^{2k-2}$，由模平坦项的环向方程，$I_0\bar a(0)+R_0^2\bar\gamma(0)\ne0$，又有 $E_0=I_0^2/R_0^2$。

若连续非负 $t(X)$ 的 $h=t^k$ 与 $W=t^{k-1}A(X,t)$ 均光滑且 $A(X,0)\ne0$，则 $t$ 光滑。将 $1,W,\ldots,W^{k-1}$ 作为参数 $t$ 的函数，分别写成 $\sum_{i=0}^{k-1}t^i D_{ij}(X,t^k)$，其中 $D_{ij}$ 单侧光滑。这种分组可先将 Taylor 系数按指标模 $k$ 取带参数的光滑 Borel 实现，剩余的平坦函数代入 $t=h^{1/k}$ 后对 $h$ 仍平坦。第 $j$ 列的最低 $t$ 次数为 $j(k-1)$，系数为 $A(X,0)^j$。这些次数模 $k$ 各不相同。行列式中惟一同时选到各列最低次数的排列给出
$$
 \det D=h^m\big[\pm A(X,0)^{k(k-1)/2}+O(h)\big],\qquad m=(k-1)(k-2)/2 .
$$
取伴随矩阵，$h^m t^i$ 对 $0\le i<k$ 均可写成 $X,h,W$ 的光滑函数。$k=2$ 时直接给出 $t$。$k>2$ 时 $t^{km},t^{km+1}$ 同时光滑，由 Joris 关于互素幂的定理，$t$ 光滑。该定理的多变量形式也可沿所有光滑曲线用 Boman 判据得到。应用于上述物理 $W$ 即得所需根标签。由 $K h=k u^{k-1}Ku$ 及子午形式幂级数环没有零因子，$Ku$ 的所有横向系数也为零。[Joris 与 Preissmann](https://aif.centre-mersenne.org/article/AIF_1987__37_2_195_0.pdf) · [多变量互素幂定理](https://pmc.ncbi.nlm.nih.gov/articles/PMC8550781/)

固定轴角，由 $u_{xx}=2c$ 于轴上，隐函数定理给唯一的中心线 $u_x(\beta(y),y)=0$，$\beta(0)=\beta'(0)=0$。记 $\rho(y)=u(\beta(y),y)$。在原物理子午平面使用 $\Delta^*=\partial_R^2+\partial_Z^2-R^{-1}\partial_R$，取 $\varepsilon=\pm1$ 满足 $\Phi=\Phi_0+\varepsilon h$。定义
$$
 \mathcal E=\Delta^* h+\varepsilon(Ia+R^2\gamma)
          =\Delta^*h-u^{k-1}D(X,u),\qquad D(X,t)=-\varepsilon[I(X)\bar a(t)+R^2\bar\gamma(t)] .
$$
圆轴的全阶相等说明 $\mathcal E$ 在整轴平坦。沿 $y=0$ 的正交射线，$u=cx^2+O(x^3)$ 给 $|\nabla_\perp u|^2/u\to4c$，故 $D(X_0,0)=2kc+4k(k-1)c$。在极小值曲线上，$\nabla_\perp u=(0,\rho')$，且 $\rho(0)=\rho'(0)=\rho''(0)=0$。非负光滑函数的一维 Taylor 不等式给 $\rho'^2/\rho\to0$。固定小区间，用其上 $\sup|\rho''|$ 对下降方向的 Taylor 余项估计，再令区间缩小即可。两条路径均有 $\Delta^*u\to2c$。由 $\Delta^*(u^k)=ku^{k-1}\Delta^*u+k(k-1)u^{k-2}|\nabla_\perp u|^2$ 得精确的必要极限
$$
 \lim_{y\to0,\ y\ne0}\frac{\mathcal E(\beta(y),y)}{\rho(y)^{k-1}}
       =-4k(k-1)c .
$$
若 $\rho$ 有有限消失阶，分子空间平坦使此极限为零，矛盾。若磁场与磁面具有普通轴对称性，则环向 Grad–Shafranov 方程使 $\mathcal E$ 恒为零，也矛盾。真正三维的候选仍可能有正的全平坦极小值，以及在这个尺度达到上述非零极限的几何误差。

## 平坦极小值迫使闭轨发生多大变形

在上一节的秩一分支，$H$ 的真实圆周作用给出比空间平坦性更精确的必要条件。用其流将一张子午横截面参数化为轨道商盘，记周期拉回平均为 $\langle\ \rangle$。定义
$$
 \bar\alpha=\frac{\langle H^\flat\rangle}{\langle |H|^2\rangle},
 \qquad d\bar\alpha=\chi\,\mu,\qquad \mu=\iota_H dV .
$$
因 $\bar\alpha(H)=1$ 且它不随流改变，$d\bar\alpha$ 确实降到商盘。$\chi$ 是圆周作用由欧氏度量诱导的平均连接曲率。对任一有界的实数区间，关于 $t$ 一致有
$$
 \lim_{y\to0,\ y\ne0}\frac{\chi(\beta(y)+t\sqrt{\rho(y)},y)}{\rho(y)^{k-1}}
 =-\frac{4\varepsilon k(k-1)c}{I_0R_0^2}(1+ct^2)^{k-2}.
 \tag{4}
$$

为核验相对误差，置 $\omega=B^\flat/I$。由 $dI=a\,d\Phi,\ \nabla\Phi=H\times B$ 得
$\operatorname{curl}(B/I)=(aE+\gamma I)H/I^2$，所以 $d\omega=(aE+\gamma I)\mu/I^2$，且 $\omega$ 不随 $H$ 的流改变。将 $(\nabla\Phi)\times H=|H|^2 B-IH$ 的欧氏对偶沿轨道平均，即得
$$
 \bar\alpha=\omega-\frac{\langle((\nabla\Phi)\times H)^\flat\rangle}
                         {I\langle |H|^2\rangle}.
$$
右端的分式是商盘上作用于 $d\Phi$ 的光滑线性算子。在圆轴上取物理子午坐标 $(R,Z)$，算子的轴值为 $(\Phi_R dZ-\Phi_Z dR)/(I_0R_0)$，且 $\mu=-R_0\,dR\wedge dZ$。非负光滑的 $u$ 满足 $|\nabla_\perp u|\le C\sqrt u$，因而 $|\nabla_\perp\Phi|=O(u^{k-1/2})$，$|\nabla_\perp^2\Phi|=O(u^{k-1})$。微分落在算子系数上的误差及以轴值替换二阶项系数的误差，依次为 $O(u^{k-1/2})$ 与 $O(r u^{k-1})$。故在整个去轴小管上，
$$
 \frac{\chi}{u^{k-1}}=
 \frac{aE+\gamma I}{I^2 u^{k-1}}+
 \frac{\Delta_\perp\Phi}{I_0 R_0^2u^{k-1}}+o(1).
$$
第一项有与路径无关的极限。$H-K$ 在整轴全阶消失，使 $\chi$ 也在轴上平坦。在 $y=0$ 的射线上，$u\sim cx^2$，故上式左端趋零。用这条射线消去剖面常数，得
$$
 \frac{\chi}{u^{k-1}}=
 \frac{\varepsilon k(k-1)}{I_0R_0^2}
 \left(\frac{|\nabla_\perp u|^2}{u}-4c\right)+o(1).
$$
在式 (4) 的点上作 Taylor 展开，$u/\rho\to1+ct^2,\ u_x/\sqrt\rho\to2ct,\ u_y/\sqrt\rho\to0$。末式用到 $\rho'/\sqrt\rho\to0$ 和 $u_{xy}(0)=0$。代入即得 (4)。任何逐条反向参数化这些闭轨的同一欧氏反射都会将 $\bar\alpha$ 拉回为 $-\bar\alpha$，且在商盘诱导恒等映射。这会迫使 $\chi=0$，与 (4) 矛盾。这里的反射条件强于仅把整张磁面映回自身。

还有一个不依赖任何反射的幅度界。记物理轨道 $F=\operatorname{Rot}_\tau(m+v)$，其中 $m$ 是反向转过 $\tau$ 的位置均值，$\langle v\rangle=0$。令 $L$ 表示该空间旋转的矩阵生成元，$p=Lm,\ w=Lv+\partial_\tau v$。在商盘截面上有
$$
 \bar\alpha_i=\frac{p\cdot\partial_i m+\langle w\cdot\partial_i v\rangle}
 {|p|^2+\langle |w|^2\rangle}.
$$
其中 $p\cdot dm/|p|^2$ 是 $m$ 的方位角微分。故 $\bar\alpha$ 与此闭形式之差由 $C\|v\|_{C^1}^2$ 控制，范数包括轨道方向及两个横向的一阶导数。以 $(\beta(y),y)$ 为心取半径 $\sqrt{\rho(y)}$ 的截面小圆盘。由于 $(\sqrt\rho)'\to0,\ \beta'\to0$，盘内各点相应的 $\rho$ 与中心值之比一致趋于一，(4) 使整个盘上 $\chi$ 同号且 $|\chi|\ge c_1\rho^{k-1}$。用 Stokes 公式和周长估计，得盘边界的轨道中至少有一处
$$
     |v|+|\nabla_{\tau,x,y}v|\ \ge\ c_2\,\rho(y)^{(2k-1)/4}.
$$
单独的空间全阶平坦性允许这种大小。要排除一般的这一分支，仍须从完整平衡给出更强的闭轨变形上界，或由其他独立约束产生矛盾。

## 用周期作用排除整个有限阶秩一分支

上述下界与真实平衡的四个度量方程不相容。因此，圆轴上 $k\ge2$ 的有限阶磁通首项若有秩一光滑根，整个分支均被排除。结合前文首项分类、圆形首项的光滑延拓以及[六阶消失时的闭轴定理](DEGENERATE_AXIS.md)，任何横向首阶为有限偶数 $2k\ge6$ 的本文所述的平衡都有全域普通旋转对称性。四阶且首项在轴的 Frenet 副法向为零的平衡也被排除，因为这时已有圆轴，而圆形四次首项在该方向非零。

**以圆轨的均值取坐标。** 对物理作用 $F(\tau,q)$ 取反向转过 $\tau$ 的平均位置，以其方位角调整轨道时间原点，再以其柱半径和高度作 $q=(R,Z)$。因 $H-K$ 在整轴全阶消失，此换标在商盘上光滑可逆。写
$$
 F=\operatorname{Rot}_\tau(R+A,Rb,Z+C),\quad V=(A,b,C),\quad D=\partial_\tau .
$$
三个分量均为周期零均值，且 $V$ 的所有阶导数在轴上消失。记 $\Pi$ 为去轨道均值，$G_{ab}$ 为拉回的欧氏度量，$Q_s=\{u\le s\}$。近轴取整张小子水平盘。这个集合内任一点到轴点都有长度一致有界且留在集合内的路。事实上光滑换标保留 $u$ 的秩一正 Hessian，取其正方向 $x$，缩管使 $u_{xx}>0$。由 $du\ne0$，两侧极小值线上的函数 $\rho$ 各自单调。先走极小值线，再沿 $x$ 直线到目标点即可。

真实平衡给出以下精确等式，其中 $i,j$ 为 $R,Z$，$T_i{}^j\Phi_j=((\nabla\Phi)\times H)^\flat_i$，
$$
 \Pi G_{\tau\tau}=E^{-1}\Phi_i\Phi_j\,\Pi G^{ij},\qquad
 \Pi G_{\tau i}=\omega_i\Pi G_{\tau\tau}-I^{-1}\Phi_j\,\Pi T_i{}^j .
 \tag{5}
$$
这是因为 $E|H|^2=I^2+|\nabla\Phi|^2$，且 $\omega=B^\flat/I$ 不随轨道时间改变。两个投影系数由 $q,V,\partial V$ 光滑决定，在 $V=0$ 时为零。设 $\delta=\sqrt{s}$。在 $Q_s$ 上，$\Phi_i$ 至二阶，以及 $\Phi_i\Phi_j$ 至三阶的空间导数均为 $O(\delta)$，包括零阶。由 $\Phi=\Phi_0+\varepsilon u^k,\ |\partial u|\le C\sqrt u,\ k\ge2$ 用乘积法则即可得到。更高的任一固定阶导数均有界。式 (5) 中的 $E,I,\omega_i$ 为光滑轨道不变量，且所用分母离零。

**度量与体积的线性部分。** 依次置
$$
 S=A+RDb,\qquad M=R^2 b_R+DA,\qquad N=R^2 b_Z+DC,\qquad
 J=A_R+A/R+Db+C_Z .
$$
在 $\Pi G_{\tau\tau},\Pi G_{\tau R},\Pi G_{\tau Z}$ 中，一次项分别为 $2RS,M,N$。体积雅可比与 $\tau$ 无关，除以 $R$ 后的投影一次项为 $J$。其余全是 $V,\partial V$ 的至少二次乘积，经 $\Pi$ 投影，至多三次。$R$ 在此正且有统一下界。

令 $f=(M-DS)/R,\ h=N_Z+D(S_R+S/R-J),\ Q=D^2(1+D^2)$，$D^{-1}$ 取在零均值空间。逐项微分上述定义可得
$$
\begin{split}
 Rb_R&=D^2b+f,\qquad R^2b_Z=N-DC,\\
 C_Z&=(1+D^2)Db+Df+J-S_R-S/R,\\
 C_R&=(2+D^2)C/R+D^{-1}[N_R-(2+D^2)N/R-Rf_Z],\\
 2Qb&=(2-R\partial_R+D^2)h+R^2 f_{ZZ}+D^2(R\partial_R-1)f .
\end{split}                                                     \tag{6}
$$
最后一式由 $(R^2\partial_{ZZ}+Q)b=h-D^2f$ 和交换子 $[R\partial_R-D^2,R^2\partial_{ZZ}+Q]=2R^2\partial_{ZZ}$ 得出。角频 $|n|\ge2$ 时 $Q$ 的特征值为 $n^2(n^2-1)$。对 $|n|=1$ 使用前四个一阶式，轴点给出 $b=C=0$。这保留了倾斜圆与平移对应的低频，空间方向上没有截断频率。

**统一的相对估计。** 为每个空间导数赋权 $3$，为每个 $D$ 赋权 $1$。记 $X_m(s)$ 为 $3|\nu|+l\le m$ 的 $\partial_q^\nu D^lV$ 在 $Q_s$ 上最大的 $L^2(S^1)$ 范数。对每个固定整数 $m\ge32$，有
$$
              X_m(s)\le C_m\delta X_{m+24}(s).                    \tag{7}
$$
先只估无空间导数的 $H^m(S^1)$ 范数 $Y_0$。对有限模态 $0<|n|\le n_*$，在上述有界长路上对 (6) 的一阶系统作 Gronwall 估计，再用 $A=S-RDb$。仅用到残差的一个空间导数，式 (5) 的磁通系数均为 $O(\delta)$。固定 $n_*$ 后，这部分至多为 $C_{m,n_*}(\delta X_{m+24}+\eta_m X_m)$，其中 $\eta_m(s)\to0$。

在 $|n|> n_*\ge2$ 用 (6) 最后一式和 $A=S-RDb,\ C=D^{-1}(N-R^2 b_Z)$。$b,A$ 至多用两个空间导数。$C$ 中仅 $M_{ZZZ},N_{RZZ}$ 会对混合度量取三次空间导数。这两项的角乘子均为 $D^{-1}Q^{-1}$ 的光滑 $R$ 倍数。如果三个空间导数全落在式 (5) 的一个磁通因子上，剩余投影系数的 $H^{m-4}$ 范数至多为 $C_m X_m$，因为它在 $V=0$ 消失且至多用一个空间导数。该乘子从 $H^{m-4}$ 到 $H^m$ 的高频范数至多为 $C/n_*$。其余项的磁通因子均为 $O(\delta)$，包括三次空间微分的速度平方项。故 $Y_0$ 的上界仅额外出现 $(C_m/n_*)X_m$，此常数独立于截频。

非线性余项的估计可以直接用乘积法则验证。在 $H^m$ 之外，(6) 的恢复式至多再用三个空间导数和五个角导数。计入三个原有的一阶导数因子后，总权重至多为 $m+23$。只要 $m\ge32$，每个至少二次的乘积中必有一个因子的权重至多为 $m$，对它用 $L^2$。其余因子的任一固定阶导数在 $Q_s$ 上一致趋零，对它们用 $L^\infty$ 即给 $\eta_m X_m$。对于式 (5) 的光滑投影系数，链式法则也给相同的线性控制，带 $O(\delta)$ 的项所需单因子权重至多为 $m+17$。

最后以 $Y_j$ 表示 $X_m$ 中仅含 $|\nu|\le j$ 的部分。式 (6) 的前四式和 $A=S-RDb$ 将一阶空间导数化为至多三阶角导数及残差，作用于残差的权重至多为三，空间阶至多为一；其中 $D^{-1}f_Z=(D^{-1}M_Z-S_Z)/R$。再作允许的 $j-1$ 个空间导数和角微分。若至少三个空间导数落在磁通因子上，剩余投影系数所用 $V$ 的空间阶至多为 $j-2$，权重至多为 $m-6$，由 $Y_{j-1}$ 控制。由此
$$
 Y_j\le C_m(Y_{j-1}+\delta X_{m+24}+\eta_m X_m).
$$
这一递推的常数独立于 $n_*$。迭代到 $\lfloor m/3\rfloor$，先选大 $n_*$ 吸收高模态的 $X_m/n_*$ 项，再缩小 $s$ 吸收 $\eta_m X_m$，得到 (7)。对 $m,m+24,\ldots$ 有限次应用 (7)，高阶范数由原场的光滑性控制。故任意固定 $j,L$ 都有 $\|V\|_{C^j(Q_s\times S^1)}=O(s^L)$，角向一致范数由一维 Sobolev 嵌入恢复。

在这些均值坐标中，上一节的 $p\cdot\partial_i m$ 恒为零。对平均连接作一次空间微分，给出 $\sup_{Q_s}|\chi|=O(s^L)$ 对每个固定 $L$ 均成立。商盘曲率 $\chi$ 与所取坐标无关，在原子午截面取 $s=\rho(y)$ 即与 (4) 在 $t=0$ 的非零极限矛盾。由此排除整个有限阶秩一分支。沿整轴全平坦的磁通另用[平坦磁通的唯一延拓](FLAT_RIGIDITY.md)。

## 二阶秩一磁通的有限阶轴向变化

设 $\Phi_{RR}\ne0,\ \Phi_{RZ}=\Phi_{ZZ}=0$ 于圆轴。若 $\Phi_Z$ 有首个非零横向齐次项 $v_m$，则整个环体具有普通旋转对称性。这里允许镜点图线以非零斜率穿轴。仍用原物理坐标 $x=R-R_0,\ y=Z$。式 (1) 的剖面已由 $R$ 方向一维 Morse 换标证明光滑。

取另一轨道不变量 $L=BE$。有 $HL=0,\ DE=0,\ D\Phi=IL$。在 $DL\ne0$ 之处，$dE,dL$ 张成消去 $H$ 的一形式平面，所以
$$
 d\Phi=\alpha dE+\beta dL,\qquad
 \beta=IL/(DL),\qquad \alpha=(\Phi_x-\beta L_x)/E_x .
$$
前文的环向方程模平坦项给 $v_m$ 调和、$m\ge2$，且 $E_y=O(r^m)$。因 $B_R=-\Phi_y/R$ 模平坦项，有 $L=c v_m+O(r^{m+1})$ 及 $DL=c d_0\partial_y v_m+O(r^m)$，其中 $c=-E_x|_\Gamma/R_0\ne0,\ d_0=Dy|_\Gamma\ne0$。

若 $\partial_y v_m(1,0)\ne0$，取起始截面 $y=0$。否则非零调和齐次多项式的角零点必为单根，故 $v_m(1,0)\ne0$ 以及 $\partial_{yy}v_m(1,0)=-m(m-1)v_m(1,0)\ne0$。将 $x^{1-m}DL(x,xu,z)$ 光滑延到 $x=0$，其简单零点给出图线 $y=s(x,z)=O(x^2)$。在水平射线的小锥内，$|DL|\asymp |x|^{m-2}|y-s|$。此时取起始截面 $y=s+x^2$。两种截面都与 $y=0$ 二阶贴合。用 $T=D/(Dy)$ 的流时 $t$ 和起点的 $x=b$ 定义 $\rho=(b^2+t^2)^{1/2}$，故仍可应用式 (3)。

在 $|b|/(2\sqrt\lambda)<t<3|b|/\sqrt\lambda$ 上，$r\asymp |b|$。置 $h=r+\lambda^{-1/2}$，有 $|DL|\ge c_1 r^{m-1}h$。第二种截面的起点与零图相距 $b^2$，沿流 $T(y-s)=1+O(r)$，给出下界中的两项。由 $BL=O(r^m),\ B(DL)=O(r^{m-1})$ 可得 $|\beta|\le Cr/h,\ |B\beta|\le Cr/h^2\le C\sqrt\lambda,\ |\alpha|\le Cr,\ |B\alpha|\le C\sqrt\lambda$。用 $K$ 微分两个不变量，代入式 (1)，得到
$$
 (1+2\alpha\gamma+\beta\gamma L/E)f=
       2\beta Bg+2\alpha g+\beta U\cdot(\nabla E+2\gamma\nabla\Phi).
$$
左端系数为 $1+O(r)$。对去轴截断令 $q=\xi f,\ F=\xi U,\ G=B\cdot F,\ e_\xi=|\nabla\xi|(|U|+|f|)$。上述带内有 $q=A_1 BG+A_0\cdot F+O(e_\xi)$，其中 $A_1,A_0$ 有界且 $|BA_1|\le C\sqrt\lambda$。

取 $t\sqrt\lambda/|b|$ 的光滑截断 $0\le\chi\le1$，支撑在 $(1/2,3)$，在 $[1,2]$ 等于一，故 $|B\chi|\le C\sqrt\lambda$。用原权 $w=\exp(\lambda\varphi)$，乘 $w^2\chi q$ 并沿 $B$ 分部积分。由 $\operatorname{div}B=0,\ |B^2\varphi|\le C$，展开 $\|B(wq)-\lambda(B\varphi)wq\|_2^2$ 给
$\lambda\|(B\varphi)q\|_w\le\|Bq\|_w+C\sqrt\lambda\|q\|_w$。$B$ 的横向分量在轴上消失，保证了该权的二阶沿场导数有界。用 $|Bq|\le C(|F|+e_\xi)$，得
$$
 \int w^2\chi q^2\le C[(\sqrt\lambda\|F\|_w+\|e_\xi\|_w)\|q\|_w
                  +(\|F\|_w+\|e_\xi\|_w)\|F\|_w].
$$
沿 $T$ 的 $\cosh$ 核估计还给 $\|q\|_w^2\le C(\int w^2\chi q^2+\lambda^{-1}\|\rho Tq\|_w^2)$。具体地，取 $b_0=|b|/\sqrt\lambda$，在 $[0,2b_0]$ 权与中心值一致可比，用
$|q(0)|^2\le 2b_0^{-1}\int_{b_0}^{2b_0}|q|^2+4b_0\int_0^{2b_0}|\partial_tq|^2$
控制两半管共同的起点迹。式 (1) 给 $|Tq|\le C(|\nabla F|+|F|+|q|+e_\xi)$。结合式 (3)，在 $\rho<\epsilon$ 有 $\|q\|_w\le C\epsilon^{1-\delta/2}\mathcal A(F)+C\|e_\xi\|_w$。缩管后将它代入散旋估计并吸收，去掉内截断再令 $\lambda\to\infty$，得到开管内 $U=f=0$。[正则磁面的全域延拓](SMOOTH_CONTINUATION.md)完成证明。

## 柱面比较排除二阶秩一磁通的剩余退化

仍设 $\Phi_{RR}\ne0,\ \Phi_{RZ}=\Phi_{ZZ}=0$ 于圆轴。若 $\Phi_Z$ 在整轴全阶消失，则这类平衡不存在。与上一节及前文另外的 Hessian 方向合并，**只要圆轴上的螺旋磁通有非零的有限阶横向 Taylor 项，整个本定理的环体便具有普通旋转对称性**。

取前文的轨道均值坐标 $(R,Z,\tau)$，其嵌入位移仍记 $V=(A,b,C)$。记 $\phi=\Phi$ 在商盘上的函数。其 Taylor 系数与原物理子午坐标相同。剖面 $I,a,\gamma$ 已由一维 Morse 换标证明关于 $\phi$ 单侧光滑。用其任一光滑延拓解径向初值问题
$$
 F''-F'/R=-I(F)a(F)-R^2\gamma(F),\qquad F(R_0)=\Phi_0,\quad F'(R_0)=0.
$$
由模全阶平坦项的环向方程及 $\Phi_Z$ 的假设，$v=\phi-F$ 的所有导数在商盘中心为零。事实上对径向形式方程从二阶开始逐阶递推即与 $F$ 相同。设 $h=RF'/I(F)$，则 $h(R_0)=0,\ h'(R_0)\ne0$。这里 $h$ 为比较磁场沿 $Z$ 和沿 $\tau$ 的速度之比。

**比较场的线性估计。** 记 $D=\partial_\tau,\ Z_1=\partial_Z,\ T=D+hZ_1,\ G=R^2+h^2,\ k=2h-Rh'$，置 $U=R^2b+hC$。在基准圆柱嵌入附近，将保持 $B^\flat$ 和体积的四个方程对嵌入线性化，基准磁场方向取 $\partial_\tau+h\partial_Z$。齐次部分为
$$
 TA=-U_R+2Rb+h'C,\quad TC=-Z_1U,\quad TU=-RA,\quad
 A_R+A/R+Z_1C+Db=0.                                             \tag{8}
$$
例如混合度量两式的线性左边是 $DA+R^2 b_R+h(A_Z+C_R)$ 和 $DC+R^2 b_Z+2h C_Z$，速度平方槽为 $2R(A+RDb)+h(DC+R^2b_Z)$。线性组合后即得 (8)。

下面的等式均允许在右端加上对 (8) 残差施以固定有限阶线性微分算子所得的项。系数在中心光滑有界，角向逆导数 $D^{-1}$ 仅作用于零均值函数。用 $A=-TU/R$ 消去 $A$ 得
$$
 RU_R=(T^2+2)U-kC,\qquad (GZ_1+kT)C=(T^3+T+Rh' Z_1)U .
$$
第二式和 $TC=-Z_1U$ 的二元行列式为
$$
 \mathscr P=T^4+T^2+2hTZ_1+GZ_1^2 .
$$
因 $T,Z_1$ 在固定 $R$ 的层上对易，$\mathscr P U$ 和 $\mathscr P C$ 都已由残差控制。沿 $R$ 微分，再用 $RU_R$ 的等式可控制 $\mathscr P_R U$，其中下标对算子所有系数微分，也包括 $T_R=h'Z_1$。对 $C$，先在 $T C_R=-Z_1U_R-h'Z_1C$ 上施 $\mathscr P$ 得到 $T\mathscr P_R C$，又有 $\mathscr P\mathscr P_R C$ 已知。因
$$
 D^2=\left[T-2hZ_1-\frac{h^2}{G}(T^3+T+2hZ_1)\right]T
                         +\frac{h^2}{G}\mathscr P ,
$$
在零角均值上同样控制 $\mathscr P_R C$。此处没有除以磁力线频率。

写 $c_0=2h'/(R+2hh')$，在小管光滑且离零。直接有
$\mathscr P_R=2(R+2hh')Z_1[Z_1+c_0T(T^2+1)]$。对每个 $R$ 在两个交换符号 $T,Z_1$ 的多项式环中计算。$D^2(D^2+1)$ 属于 $(\mathscr P,Z_1)$。令 $Z_1=-c_0T(T^2+1)$ 后，$\mathscr P$ 成为首项系数 $Gc_0^2\ne0$ 的六次多项式。在其六维商代数上，分别对乘以 $D=T-hZ_1$ 和乘以 $Z_1$ 的矩阵使用 Cayley–Hamilton 定理，得到首一六次多项式 $p_2(D)$ 与 $q_2(Z_1)$，二者均属于 $(\mathscr P,Z_1+c_0T(T^2+1))$。这些商、余数和矩阵的系数都关于 $R$ 光滑。两个理想的乘积包含所需的表示，故
$$
 D^2(D^2+1)p_2(D),\qquad Z_1q_2(Z_1)\quad\text{均属于 }(\mathscr P,\mathscr P_R).
$$
第一项的次数固定且首一，故所有充分高的角频上均可一致求逆。对 $R$ 微分这一逆乘子，只引入至多多项式级的频率因子。

余下有限个非零角频由第二项得到关于 $Z$ 的首一七阶方程。在 $Z=0$ 上沿 $R$ 输运包含 $U,C$ 至六阶 $Z$ 导数的数据。$U_R$ 已知，$TC_R=-Z_1U_R-h'Z_1C$，且 $\mathscr P C_R$ 已由残差控制。由上面的 $D^2$ 恒等式得到 $C_R$ 的表达式，使用的更高 $Z$ 导数可用七阶首一方程消去。因此沿 $R$ 得到具有光滑系数的有限常微分系统，初值由 $V$ 在轴上的全阶消失给出为零。再沿固定 $R$ 用七阶方程走到目标点。两段路径均留在与目标点同半径的闭圆盘内。Gronwall 估计、$A=-TU/R$ 与 $b=(U-hC)/R^2$ 恢复所有低频分量。对更高导数可反复用这些已求出的径向方程及七阶方程，或微分高频乘子。于是对充分小的每个圆盘 $B_r$ 和任一固定 $m$ 都有
$$
 \|V\|_{C^m(B_r\times S^1)}\le C_m\|\mathcal R\|_{C^{M_m}(B_r\times S^1)}, \tag{9}
$$
其中 $\mathcal R$ 为四个线性残差，$M_m$ 有限且与 $r$ 无关。高频用角向 Sobolev 嵌入即可从乘子界得到此一致范数。[行列式、径向微分与消元的符号核对](../reproduction/proofs/axis_coefficients.py)

**真实平衡的余项。** 记实际 $B=c\partial_\tau+b^i\partial_i$，有向雅可比 $j_*$ 取次序 $(R,\tau,Z)$。由 $d\phi=(H\times B)^\flat$ 得
$(b^R,b^Z)=(-\phi_Z,\phi_R)/j_*$。又由 $B\cdot H=I(\phi)$ 得
$c=[I(\phi)-b^i\langle G_{\tau i}\rangle]/\langle G_{\tau\tau}\rangle$。这些量在小管光滑，$j_*,c$ 离零。因此 $b^i/c-(0,h)^i$ 为 $v,\partial v,V,\partial V$ 的光滑表达，在这些自变量全为零时消失。保持 $B^\flat$ 的精确去均值方程是
$\Pi[G_{\tau a}+(b^i/c)G_{ia}]=0$，$a=\tau,R,Z$，还精确保体积。圆柱零位移时各度量分量与 $\tau$ 无关。因此 (9) 右端的真实残差只含至少两个小因子的乘积，至少一个来自 $V$ 或其一阶导数，另一个来自 $V,v$ 或它们的一阶导数。其余系数光滑有界。

令 $M(r)=\sup_{B_r}|v|,\ A(r)=\sup_{B_r\times S^1}|V|$。对任一固定 $j$ 和 $\epsilon>0$，$V$ 至 $j$ 阶导数由 $C A(r)^{1-\epsilon}$ 控制，$v$ 的相应界为 $C M(r)^{1-\epsilon}$。这是缩小圆盘上的插值估计。具体地，向盘内取长度 $A(r)^{1/N}$ 的差分步，在统一内锥上用至 $N$ 阶有界的 Taylor 公式插值可得 $j$ 阶导数界 $C A(r)^{1-j/N}$。全阶消失保证步长为 $o(r)$；角向可在固定圆周上取差分。$M(r)$ 同理。对 (9) 的有限个余项作乘积估计，取 $\epsilon$ 任意小，即有
$$
 A(r)\le C[A(r)^{2-2\epsilon}+A(r)^{1-\epsilon}M(r)^{1-\epsilon}] .
$$
对小 $r$ 吸收第一项，故对任意固定 $j,L$ 都有 $\|V\|_{C^j(B_r\times S^1)}\le C_{j,L} M(r)^L$，包括 $M(r)=0$ 的情形。

在实际嵌入坐标下使用 $\operatorname{curl}B=aB+\gamma H$ 的环向分量。若在该式中取零位移且保持同一个 $\phi(R,Z)$，它正是 $\Delta^*\phi+I(\phi)a(\phi)+R^2\gamma(\phi)=0$。系数及磁场由 $B=[IH+(\nabla\phi)\times H]/|H|^2$ 光滑决定，分母离零，故实际左边的误差由 $C\|V\|_{C^2(B_r\times S^1)}$ 控制。减去径向初值方程后，$v$ 满足带光滑有界势的 $\Delta^*$ 方程，右端至多 $C_L M(r)^L$。

**排除非局部余项。** 令 $w=v/\sqrt R$，消去一阶导数。以 $M_w(r)=\sup_{B_r}|w|$ 记，有 $|\Delta w|\le C(|w|+M_w(r)^2)$。若 $M_w(r)>0$，在达到其最大模的点向盘内取半径为 $cM_w(r)$ 的小圆帽。由梯度有界及 $M_w(r)=o(r)$，其面积至少为 $c_1 M_w(r)^2$，其上 $|w|\ge M_w(r)/2$。故 $M_w(r)^4\le C\int_{B_r}|w|^2$。对任意小的固定 $a$ 和半整数 $\lambda>3$，Fubini 积分给
$$
 \int_0^a r^{3-2\lambda} M_w(r)^4\,dr
 \le \frac{C}{2\lambda-4}\int_{B_a} r^{4-2\lambda}|w|^2\,dx\,dy.
$$
以 $dt=d\log r$，二维拉普拉斯在极坐标满足 $r^2\Delta=\partial_t^2+\partial_\theta^2$。共轭算子的 Fourier 符号为 $(i\xi+\lambda-n)(i\xi+\lambda+n)$，模至少为 $\lambda/2$。因此在测度 $r^{-2}dx\,dy$ 下有 $(\lambda/2)\|r^{-\lambda}w\|_2\le\|r^{2-\lambda}\Delta w\|_2$，先对去轴截断使用。固定 $\lambda$ 可由全阶消失去掉内截断。用上式在 $r<a$ 吸收非局部项及有界势，外截断取在 $a\le r\le 2a$，误差至多为与 $\lambda$ 无关的常数乘 $a^{-\lambda}$。令 $\lambda\to\infty$ 即得 $w=0$ 于 $r<a$，从而 $V=0$。这将使 $\phi=F(R)$，在 $R=R_0$ 的整个小柱面上均有 $d\phi=0$，与孤立磁轴外的磁面正则性矛盾。

若螺旋磁通的全部横向 Taylor 项均为零，对任意嵌套磁面也得到全域旋转。[全平坦磁轴的延拓证明](FLAT_RIGIDITY.md)
