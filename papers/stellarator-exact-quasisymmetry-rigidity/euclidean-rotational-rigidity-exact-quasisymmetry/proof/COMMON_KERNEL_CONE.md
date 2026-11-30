# 非圆磁轴在大曲率下的变化率与挠率不能保持在同一尺度

**定理。** 固定共同核秩一分支的允许横向剖面。记 $z=\kappa^2/4,\ p=\kappa'/\kappa,\ t=\tau-m$。对任意 $0<\eta\le K$，存在只依赖于剖面、$K,\eta$ 的 $R$，使该剖面下所有可能的非圆实闭磁轴都满足
$$
 \sqrt z>R\quad\Longrightarrow\quad
 \frac{\sqrt{p^2+t^2}}{\sqrt z}\notin[\eta,K].
$$
因此，沿任何曲率趋于无穷的实候选序列，只要 $|\kappa'|/\kappa^2,|\tau-m|/\kappa$ 均有界，两者就都趋于零。这里允许剪切、扭转量及其余轴数据变化。结论对同一剖面的不同候选轴一致，单条光滑闭轴本身的曲率有界。曲率始终有界、两个比值趋零，以及两者中至少一个无界的情形仍可能出现。[相闭包曲面定理及原始方程](COMMON_KERNEL_PHASE.md)

更具体地，每个实际候选的 $(z,p,t)$ 代数曲面，在给三个变量权 $2,1,1$ 后，其既约实定义方程的最高权项必须是 $Cz^a(p^2+t^2)^l$，其中 $C\ne0,\ a,l$ 为非负整数，$a+l>0$。这限制了整个曲面的方程，包括趋于复无穷的剪切和高阶轴数据。

## 实际曲面的加权极限

令 $h=ef,\ e\lambda_*<0,\ eh\ne0$。在每个实际非圆轴的六维相闭包上，作权为 $(2,1,1,1,3,4)$ 的缩放
$$
 (Z,u,v,b,j,n)=(\epsilon^2 z,\epsilon p,\epsilon t,\epsilon h w,
                   \epsilon^3 J,\epsilon^4 J'),\qquad k=n+6bZv .
$$
记 $d=u^2+v^2,\ H=d+Z,\ Y_\epsilon=\epsilon X$，其中 $X$ 是弧长导子，$Y_\epsilon\epsilon=0$。复数结论是任一实际相曲面的全部有限加权极限都满足 $Z(u^2+v^2)=0$。先把普通区 $Zd\ne0$ 的候选限制到静止平面 $u=b=k=0,\ j=-(2v^2+Z)v$，再沿平面的第一项非零改变量排除它。

原相闭包是不可约曲面。把 $\epsilon\ne0$ 上的缩放族取 Zariski 闭包，得不可约三维簇。特殊纤维由单个非零函数 $\epsilon$ 截出，其每个不可约分量都是二维，且保持加权数乘。写 $Y=Y_0$ 为极限导子。原相闭包的消失理想在弧长导子下稳定。在 $Zd\ne0$ 区域，$Y_\epsilon$ 正则并保持族的理想，故 $Y$ 保持特殊纤维及各既约分量。这里可以直接把 $u',v'$ 代回原始混合旋度槽，未消元的槽只有 $Z$ 的分母，方向场只再引入 $d$ 的分母。先在 $v\ne0$ 处求出的正则缩放恒等式据此延至 $v=0$。在特征零下，导子保持微分理想的根及其极小素理想。也可在分量的一般光滑点用局部流看出切向性。后文只用一般点上的恒等式，再在普通开集取闭包。[原始旋度槽](../reproduction/proofs/common_kernel_algebraic.py) · [缩放系数与混合原函数](COMMON_KERNEL_PHASE.md#从原始方程导出的共同尺度)

沿 $Y$ 取导，以圆点表示，有
$$
 \dot Z=2uZ,\quad
 \dot u=\{uZ(b-u)+v[j+(2d+Z)v]\}/d,\quad
 \dot v=\{vZ(b-u)-u[j+(2d+Z)v]\}/d,
$$
$$
 \dot H=2bZ,\quad \dot j=k-6bZv,\quad \dot k=\dot b=0,\qquad
 j=v\dot u-u\dot v-(2H-Z)v .
$$
混合原函数 $M$ 是上一结果中分母为 $Z^2d^2$ 的显式有理函数，并满足 $\dot M=-\beta b^2,\ \beta=9(1-8e\lambda_*/h^2)>9$。真实向量场还有精确方程 $Y_\epsilon b=eh\epsilon^2+hv\epsilon^3/(2Z)$。以下两处用到紧黎曼曲面上的留数定理以及全纯函数为常数。[留数定理与紧曲面上的微分](https://orbilu.uni.lu/bitstream/10993/22995/1/LectureNotes15-16.pdf)

## 由留数排除非零剪切

设某个普通分量一般有 $b\ne0$。因 $b$ 的权为一，其一般非零等值集是一维代数曲线。取其中一个既约分支，$Y$ 与它相切且 $YH=2bZ\ne0$。常数 $k$ 在该曲线上固定。函数 $s=-M/(\beta b^2)$ 满足 $Ys=1$。因此在曲线的光滑射影模型上，各状态都有关于 $s$ 的局部 Puiseux 展开，圆点就是对 $s$ 求导。

先看 $s=\infty$ 上方的一点。写 $Z\sim C s^\alpha,\ C\ne0$，故 $u=\alpha/(2s)+o(s^{-1})$。$\dot H=2bZ$ 排除 $\alpha=-1$，因为精确微分在分歧点也没有留数。若 $\alpha>-1$，或 $-3<\alpha<-1$ 且 $H(\infty)=0$，则
$$
 H\sim d\sim D s^{\alpha+1},\quad D=2bC/(\alpha+1),\qquad
 v^2\sim d,\quad j\sim-2dv .
$$
末式来自 $v\dot u-u\dot v=O(v/s^2)$。在 $M$ 中含 $k$ 的项为 $O(kv/Z^2)$，当 $\alpha>-1/3$ 时它是 $o(s)$。当 $\alpha<-1/3$ 时 $\dot j,Zv\to0$ 强制 $k=0$。在等号情形 $v\sim V s^{1/3},\ V^2=3bC$，故 $\dot j\to-2V^3=-6bCV$，仍有 $k=0$。把以上首项代入精确原函数，得到
$$
 M=2bd/Z-2u d^2/Z^2+o(s)
   =4b^2s/(\alpha+1)^2+o(s) .
$$
这与 $M=-\beta b^2s$ 矛盾，其中 $\alpha$ 为有理数，$\beta>0$。复剪切也可约去 $b^2$。为检验这个可能涉及相消的首项，可取 $A=us,\ B=d/(Zs),\ L=j/(dv),\ E=1/s,\ Q=1/(s^2d)$。去掉含 $k$ 项后，$M/s$ 对 $E,Q$ 在零处正则，取 $L=-2,\ E=Q=0$ 恰得 $2bB-2AB^2$。[精确复算](../reproduction/proofs/common_kernel_cone.py)

若 $\alpha<-1$ 且 $H(\infty)=H_0\ne0$，则 $d\to H_0,\ v\to V,\ V^2=H_0,\ j\to-2V^3,\ k=0$。此时 $M\sim-2uH_0^2/Z^2$，增长次数 $-1-2\alpha>1$，也与 $M$ 对 $s$ 一次矛盾。所以在 $s$ 的每个无穷点都有 $\alpha\le-3,\ H=O(s^{-2})$。

再看 $s=s_0$ 有限而 $H$ 有极点的点。令 $\xi=s-s_0$，则
$$
 Z\sim C\xi^{-a},\quad a>1,\quad H\sim\frac{2bC}{1-a}\xi^{1-a},
 \quad u\sim-\frac{a}{2\xi},\quad d\sim-Z .
$$

* $a>2$ 时 $v^2\sim-Z,\ j\sim Zv$。$\dot j$ 比 $k-6bZv$ 多一阶极点。
* $1<a<2$ 时写 $v=qu+r,\ q^2=-1$。由 $d\sim-Z$ 得 $r\sim C\xi^{1-a}/(qa)$。代入 $r\dot u-u\dot r+(Z-2H)v$，得 $j\sim-qC\xi^{-1-a}$，求导仍比右端多一阶极点。
* $a=2,\ C\ne-1$ 时 $v\sim V/\xi,\ V^2=-C-1\ne0$。运动学项 $v\dot u-u\dot v$ 的三阶首项相消，故 $j\sim CV/\xi^3$，同样矛盾。

唯一剩下 $a=2,\ C=-1$。于是 $H\,ds$ 在每个这样的点的留数是 $2b$ 乘以 $s$ 的正整数分歧指数。其余有限点以及 $s=\infty$ 上方均无留数。非恒定亚纯函数 $H$ 必有极点，所得留数之和非零，矛盾。这排除整个 $b\ne0$ 普通分量。

## 从第二个漂移到全部非静止的中心曲线

若 $b=0,\ k\ne0$，同理用权为四的 $k$ 截取一般曲线。取 $s=j/k$，则 $Ys=1,\ H$ 恒定，$M$ 恒定。在 $s=\infty$ 仍有 $u=O(1/s)$。若 $Z$ 有界，则 $v,\ j=v\dot u-u\dot v-(2H-Z)v$ 有界，与 $j=ks$ 矛盾。因此 $Z\sim Cs^\alpha,\ \alpha>0,\ v^2\sim-Z,\ j\sim Zv$，必有 $\alpha=2/3$。此时
$$
 M=\frac{[j+(Z-d)v]k-uj(j+2Zv)+2u dH^2}{Z^2d}
     \sim -\frac{2k^2}{C^3s}.
$$
一个常数无此非零首项，故 $k=0$。

在 $b=k=0$ 上 $H,j$ 守恒。直接求导还得到
$$
 I=(j^2+2Zvj)/d-2H^2,\qquad YI=0,\qquad M=-uI/Z^2 .
$$
若一条非静止轨道有 $I\ne0$，则 $u=cZ^2,\ c\ne0$，否则 $\dot Z=0,\ u=0$ 使整条轨道静止。若 $j\ne0$，由 $I,H$ 恒定知 $v=A+B/Z$。这与变化的 $Z$ 满足 $c^2Z^4+v^2=H-Z$ 矛盾。若 $j=0$，则 $I\ne0$ 要求 $H\ne0$，由 $\dot v=-2uHv/d$ 得 $v=C(H-Z)/Z$，同样矛盾。非静止轨道只能位于 $I=0$。

当 $j\ne0$，该中心上定 $H,j$ 的曲线写成
$$
 v=-H^2/j+(H^3/j-j/2)/Z,\quad y=Zu,\quad
 y^2=Z^2(H-Z)-[H^3/j-j/2-H^2Z/j]^2 .
$$
右侧是三次式，曲线既约，且 $dZ/(2y)$ 是 $Y$ 的时间微分。若 $H=j=0$，则 $v$ 恒定，$Z=-(u^2+v^2),\ \dot u=u^2+v^2$。下面用原问题的二阶剪切漂移检验这些轨道。

## 二阶剪切漂移不能沿中心曲线积分

令 $F_2,F_3,F_4$ 为完整缩放混合方程的一至三次时间导数，在 $\epsilon=0$ 即 $Y^2M,Y^3M,Y^4M$。考虑它们对 $(j,k,b)$ 的三阶行列式 $\Delta$。在上式的每条 $j\ne0$ 曲线上，$\Delta$ 在一般点非零。以下是涵盖全部 $j$ 的有理数检验。

若 $H\ne0$，用加权数乘化为 $H=1$，另保留 $H=0$。先求导并取三行的分子，分母 $Z^2d^{r+2}$ 与三个微分变量无关。令 $x=Z,\ L=2xj,\ V=2H^2(H-x)-j^2,\ y_1=Lu$，则 $v=V/L,\ y_1^2=L^2(H-x)-V^2$。逐行清 $L$ 的分母，在 $1,y_1$ 基底上求行列式，并保持 $j$ 为不定元。在 $x=-1,2$ 两个截面上，奇部均为零，两个偶部的首一最大公因式分别为
$$
           H=1:\quad j^{33},\qquad H=0:\quad j^{51}.
$$
两个截面均有 $xd\ne0$。若某 $j\ne0$ 的整条曲线秩亏，两个偶部都得在该 $j$ 上为零，矛盾。对 $H=j=0,\ v\ne0$ 的轨道，用加权数乘化为 $v=1$。在 $u=1,\ Z=-2$ 上这三个分子给出 $\Delta$ 的分子行列式 $-19327352832$。这也证明了该轨道在一般点满秩。[保留参数的两个精确公因式](../reproduction/proofs/common_kernel_cone.py)

在这些曲线的一般点，$I_j=2(j+Zv)/d\ne0$。对 $j\ne0$，沿曲线这个分子的零点由 $j^2+2H^2(H-Z)=0$ 限制，$H=0$ 时它恒非零。对 $j=H=0,\ v\ne0$ 直接有 $I_j=-2v$。在任一满秩普通点附近，三行唯一确定解析函数 $(j,k,b)$ 于 $(Z,u,v,\epsilon)$。零阶图是 $I=0,\ k=b=0$。一阶时也可以保持 $k_1=b_1=0$。具体地，在 $b=k=0$ 处原导子至一阶等于 $Y$，而混合原函数的一阶项为
$$
 M_1=2muj/Z^2+2(a_0-4m)u(j+2vH)/(Zd).
$$
由于 $Z(j+2vH)/d=-j+H(I+2H^2)/j$，只需调整 $j_1$ 使
$$
 I=\epsilon\{2mj+2(a_0-4m)(-j+2H^3/j)\}+O(\epsilon^2).
$$
此式右侧的一阶系数在零阶轨道上守恒，且 $M+\epsilon M_1$ 的各阶沿流导数至一阶同时消失。在 $j=H=0,\ v\ne0$ 的简单根附近，零阶中心关系给出 $2H^3/j=H(j+2Zv)/d$，从而上述一阶解解析延拓至该点。这个构造在整个底坐标邻域成立，三行的唯一性给出其中的 $b=\epsilon^2 B_2(Z,u,v)+O(\epsilon^3)$。隐式微分两次只要解同一非奇异线性系统。因此 $B_2$ 是基变量与所选零阶根的有理函数，限制到中心曲线即为亚纯函数。[完整方程的一阶与二阶系数](COMMON_KERNEL_PHASE.md#两个有限候选都不能延回原方程)

实际相曲面及其缩放族对 $Y_\epsilon$ 不变。在三行所定的图上沿实际族微分上述 $b$ 的展开，除以 $\epsilon^2$ 再取极限。展开的余项及其一阶底坐标导数在所取邻域有界，而 $Y_\epsilon b/\epsilon^2\to eh$。故在每条能延回实际曲面的上述中心轨道的一般点都有 $YB_2=eh$。因此时间微分须是 $B_2/eh$ 的全微分。

若 $j\ne0,\ H=0$，三次式为 $-Z^3-j^2/4$ 且无重根。若 $jH\ne0$，令 $x=Z/H,\ \rho=j^2/H^3$。曲线的三次式在乘上非零常数后为 $P=4\rho x^2(1-x)-(2-\rho-2x)^2$。三个多项式 $P,P_x,P_{xx}$ 在 $\mathbb Q[x,\rho]$ 中生成单位理想，故所有 $\rho\ne0$ 都没有三重根。[有理数核验](../reproduction/proofs/common_kernel_cone.py)

无重根时，$dZ/(2y)$ 在紧化曲线上处处全纯且非零。它若为亚纯函数的全微分，该函数就无极点，只能恒定。有二重根时，在正规化上 $dZ/(2y)$ 在该根上方有非零留数，同样不能是全微分。对于 $H=j=0,\ v\ne0$，时间微分 $du/(u^2+v^2)$ 的两个简单极点都有非零留数。这排除了全部上述非静止轨道。仅余非静止的 $H=j=v=0,\ Z=-u^2$ 是一维，不能含有特殊纤维任何二维分量的一般点。因此每个与 $Zd\ne0$ 相交的分量都在静止集内，在普通部分由方向场得 $u=b=k=0,\ j=-(2v^2+Z)v$。

## 静止平面的第一个非零速度

反设特殊纤维有一个分量的一般点在 $Zd\ne0$。由上文它就是整个静止平面的一般部分，$Z,v$ 因而代数独立。可在该分量上方的一个分歧分支，将其余相坐标展开为 $\epsilon$ 的 Puiseux 级数，系数在 $\mathbb C(Z,v)$ 的代数闭包内。具体地，缩放族的函数域有限于 $\mathbb C(\epsilon,Z,v)$。在上述一般点，$\epsilon$ 的除子赋值限制到底域是通常的 $\epsilon$ 进赋值的正整数倍，因为 $Z,v$ 在剩余域仍代数独立。在底域完备化、扩张常数至 $\overline{\mathbb C(Z,v)}$ 后取对应分支即可。保持 $\epsilon$ 固定的偏导在展开中逐项微分，不降低 $\epsilon$ 阶。

令 $g=\min(\operatorname{ord}_\epsilon u,\operatorname{ord}_\epsilon b)>0$，记这两个速度在 $\epsilon^g$ 的系数为 $P,B$，至少一个非零。对真实方程逐项考察。写 $a=j+(2v^2+Z)v$。在底坐标 $Z,v$ 上，$Y_\epsilon Z=2Zu$ 且 $Y_\epsilon v=O(\epsilon^g)$，所以沿 $Y_\epsilon$ 求导至少增加 $g$ 阶。$Y_\epsilon u$ 的方程于是给出 $a=O(\epsilon^{2g})$。再用 $Y_\epsilon j=k-6bZv$，有
$$
 Y_\epsilon v=Z(b-u)/v+O(\epsilon^{3g}),\qquad
 k=(Z/v)[(4v^2+Z)u-Zb]+O(\epsilon^{3g}).
$$
精确剪切方程 $Y_\epsilon b=eh\epsilon^2+O(\epsilon^3)$ 强制 $g\le1$。记 $\mathcal D=\lim\epsilon^{-g}Y_\epsilon$ 在首项系数上的导子，$x=v^2/Z$ 是超越元。取 $E=eh$ 若 $g=1$，取 $E=0$ 若 $g<1$。上一组式子以及第三漂移给出
$$
 \mathcal D Z=2ZP,\quad \mathcal D v=Z(B-P)/v,\quad
 \mathcal D x=2[B-(x+1)P],\quad \mathcal D B=E ,
$$
$$
 A=(4x+1)P-B,\quad K=Z^2 A/v,\quad \mathcal D K=2EZv .
$$
其中 $K$ 为 $k$ 在 $\epsilon^g$ 的系数。第三漂移的 $b^2$ 项带有额外的 $\epsilon$，故在 $\epsilon^{2g}$ 上只可能留下 $2ehZv\epsilon^2$。展开 $K$ 得到之后使用的方程
$$
 (4x+1)\mathcal D P+4P\mathcal D x-E+
       (3P-\mathcal D x/(2x))[(4x+1)P-B]=2Ex. \tag{1}
$$

在静止平面把 $M$ 展开到 $\epsilon^g$，系数是
$$
       N=2[(x+19)B-x(x+4)P].
$$
完整混合方程在 $\epsilon^{2g}$ 的系数为
$$
               \mathcal D N=-\beta B^2-c_1B-c_0 . \tag{2}
$$
这里 $g<1$ 时 $c_1=c_0=0$，$g=1$ 时两者只是固定剖面常数。还可直接从两个物理旋度槽检验所有慢速度的误差阶。令 $\delta=1-g$，以 $r=1/\epsilon$ 为大参数，$z,p,p',p'',t,w$ 的增长次数逐个至多为 $2,\delta,2\delta,3\delta,1,\delta$。用能量等式消去 $t',t''$ 后，物理原函数须保留的项恰为
$$
 -24\lambda_* w^3-9c_{03}e w^2+\ell w+
 2[(x+19)hw-x(x+4)p],\qquad x=t^2/z ,
$$
其中 $\ell$ 是剖面常数。其余每个单项式的次数都严格低于 $\delta$。源 $\Pi$ 保留 $3h w^2/2+3Ae/2+3a_0e^2/4-3e$，余项次数严格低于 $2\delta$。复算逐项检查次数作为 $\delta$ 的仿射函数在 0 处的严格界、在 1 处的弱界，覆盖 $0\le\delta<1$。沿物理时间求导至多增加 $\delta$ 阶。三次项求导与 $6h\Pi$ 的二次项一起给出 $\beta B^2$。二次项的导数及常数源只在 $\delta=0$ 时贡献 $c_1,c_0$。这里源中的 $A,a_0$ 均为原横向剖面系数。[原始分层检验](../reproduction/proofs/common_kernel_phase.py) · [慢速度的原始旋度槽与两端次数核验](../reproduction/proofs/common_kernel_cone.py)

**当 $g<1$。** 若 $B=0$，则 $P\ne0$，$\mathcal D x=-2(x+1)P$。由 (2) 解得 $\mathcal D P=2(x+1)(2x+4)P^2/[x(x+4)]$。代入 (1) 后是 $P^2$ 乘以 $x$ 的有理式，这个有理式在 $x=1$ 为 33，与 $x$ 超越矛盾。

若 $B\ne0$，它是 $\mathcal D$ 的常数。令 $s=-N/(\beta B),\ q=P/B$，此处撇号表示 $\mathcal D/B$，因而 $s'=1$。方程化为
$$
 q=\frac{x+19+\beta s/2}{x(x+4)},\quad x'=2[1-(x+1)q],\quad
 ((4x+1)q-1)'+(3q-x'/(2x))((4x+1)q-1)=0. \tag{3}
$$
用前两式在第三式代入 $q'=q_s+q_x x'$，得到 $x,s$ 的非零代数关系。其有理左端在 $x=-1$ 的 $s^2$ 系数为 $-\beta^2/4$。故可在 $s=\infty$ 取代数分支。若 $x$ 有界，第二式强制 $x\to-1$，否则 $x'$ 发散。此时 $q\sim-\beta s/6,\ x'=o(1/s)$，第三式的二次项矛盾。若 $x\sim Cs^\gamma,\ \gamma>0$，第二式给出 $\gamma=1,\ C^2=-\beta$。于是 $q=(1/C-1/2)/s+o(1/s)$，$(4x+1)q-1\to3-2C$。该有界代数函数的导数为 $o(1/s)$，所以第三式给出 $(3/C-2)(3-2C)=0$。这要求 $C=3/2$，与 $\beta>0$ 矛盾。

**当 $g=1$。** $E=eh\ne0$，取 $s=B$，则 $\mathcal D s=E$。由 (2) 直接积分 $N/2=T(s)$，其中 $T=a s^3+a_2s^2+a_1s+a_0,\ a=-\beta/(6E)\ne0$。积分常数允许在剩余函数域的常数域中取值。于是
$$
 P=\frac{s(x+19)-T(s)}{x(x+4)},\quad
 E\,\frac{dx}{ds}=2[s-(x+1)P]
       =\frac{2[(x+1)T(s)-(16x+19)s]}{x(x+4)} . \tag{4}
$$
将 $\mathcal D P=E P_s+P_x\mathcal D x$ 代入 (1)，得 $x$ 代数于常数域和 $s$。确因左端减右端在 $x=-1$ 的 $s^6$ 系数为 $-a^2$，不依赖积分常数。若在 $s=\infty$ 处 $x$ 有界，(4) 强制 $x\to-1$，于是 $P\sim a s^3/3$。(1) 的乘积项首项为 $-9P^2$，其余项增长次数至多二，矛盾。若 $x\sim Cs^\gamma,\ \gamma>0$，(4) 强制 $\gamma=2,\ C^2=a/E$，故 $P=O(s^{-1}),\ \mathcal D x=O(s)$。(1) 左侧各项均有界，右侧 $2Ex$ 发散。所有慢速度均被排除，从而整个静止平面也无法作为特殊纤维的分量。至此复数结论成立。

## 普通构形上没有逃向复无穷的剪切

还须排除 $Z,u,v$ 趋向任一普通有限值、但高阶相变量逃向无穷的复序列。在普通紧集上先证 $|j|=O(1+|Zb|)$，包括 $u\to0$ 的情形。否则可取 $L=|j|\to\infty,\ Zb/L\to0$。首一加速度方程给出 $n/L^2$ 有界，而最高快速齐次式给出 $n/L^2\to0$。确实，以 $Zb,j,n$ 的快速权 $1,1,2$ 计算，四次项正比于 $(Zb\,j-d n/2)^2+(Zb)^4$，在所取紧集上系数正则且非零。[快速剪切估计与四次项](COMMON_KERNEL_PHASE.md#剪切无界时的两个复方向)

把缩放时间再加快 $L$ 倍，取状态 $Z,u,v,b/L,j/L,n/L^2$。新方向场在 $Zd\ne0$ 的紧邻域随参数 $\epsilon,1/L$ 正则。极限初值的最后三项为 $0,\sigma,0$，其中 $|\sigma|=1$。它们沿极限流保持该值，$Z,d$ 也恒定，且
$$
             du/ds=\sigma v/d,\qquad dv/ds=-\sigma u/d .
$$
当原先 $u\to0$ 时，$v\ne0$，在同一条极限轨道上取一个短的固定时间，就有 $u\ne0$。由常微分方程对参数与初值的连续依赖，原复相曲面在相应点仍有 $j/L\to\sigma,\ b/L\to0$，而 $Z,u,d$ 均与零分离。这与该紧集上已经证明的 $|j|=O(1+|Zb|)$ 矛盾。再用首一方程得 $n=O((1+|Zb|)^2)$。若 $b$ 有界，此时全部相变量有界，已被前文排除。

若 $|b|\to\infty$，取 $\eta=1/b,\ U=j/b,\ V=k/b^2$，则 $U,V$ 有界。在这张图取原缩放族的闭包。集合 $\epsilon=\eta=0$ 的每个分量至多二维，保持加权数乘以及快速导子 $D_f=\eta Y_\epsilon$。确实，$D_f\eta=-\eta^3Y_\epsilon b,\ D_f\epsilon=0$，其余各分量也在普通图正则。在共同边界上
$$
 D_f Z=D_f V=0,\quad D_fd=2Z,\quad D_fU=V,\quad
 D_f u=(Zu+vU)/d,\quad D_f v=(Zv-uU)/d .
$$
在任一普通分量，权为二的 $Z\ne0$ 随加权数乘变化，且定 $Z$ 的纤维上 $D_fd=2Z\ne0$。故分量一般的定 $Z$ 纤维是代数曲线，$d$ 是其非恒定函数。快速最高混合槽给出 $U=dV/(2Z)+\delta Z,\ \delta=\pm i$。对此曲线上的 $u+i v\ne0$ 有
$$
 \frac{\partial_d(u+i v)}{u+i v}
       =\frac{1-i\delta}{2d}-\frac{iV}{4Z^2}.
$$
在 $d=\infty$ 的任一上方点，代数函数的对数导数是 $O(1/d)$。$V$ 在曲线上恒定，故 $V=0,\ U=\delta Z$。

最后检验这些点能否以 $\eta\ne0$ 延回原方程。取 $G_r=\eta^{r+3}F_r,\ C_r=(-1)^{r+1}(2Z)^r(r+1)!/(Z d^{r+2})$，令 $H_r=(G_r-(C_r/C_1)G_1)/\eta$。在 $(U,V,\eta)=(\delta Z,0,0)$ 上，$G_1,H_2,H_3$ 对全部普通 $Z,u,v$ 及所有小 $\epsilon$ 均消失。该恒等式来自始终保留底坐标为不定元的快速一次系数，以及与 $C_r$ 成比例的唯一额外 $\epsilon$ 项。[两条边界截面的原始计算](COMMON_KERNEL_PHASE.md#剪切无界时的两个复方向)

用加权数乘令 $Z=1$。在 $\epsilon=0$ 对这三行逐行清去分母 $d^{r+2}$，取其关于 $(U,V,\eta)$ 的 Jacobian。对全部 $u,v,\beta$，行列式恰为
$$
              -3072\,(u-\delta v)^4(u+\delta v)^7 .
$$
代码按快速权抽取三个相邻幂次，在 $\mathbb Q(i)[u,v,\beta]$ 内核对完整多项式。因 $d\ne0$，行列式可逆。隐函数定理给出的唯一局部解恰在 $\eta=0$，与实际序列的 $\eta\ne0$ 矛盾。有限普通构形因此全部排除，无须对任何复相变量另加限制。[完整行列式](../reproduction/proofs/common_kernel_cone.py)

## 曲面最高权项与实轴上的一致性

把曲率 $z$ 留作系数时，构形曲面的既约方程还能归一为关于 $p,t$ 的最高总次项恰是 $(p^2+t^2)^l$。这来自对一般有限曲率边界的单独分析。[有限曲率的两个复方向](COMMON_KERNEL_TORSION_BOUNDARY.md)

对一条实际轴，记其 $(z,p,t)$ 既约闭包的定义方程为 $F$。以 $\epsilon^2z,\epsilon p,\epsilon t$ 缩放，该超曲面族的特殊纤维恰由 $F$ 的最高权齐次部分 $F_{\rm top}$ 截出。相曲面到构形曲面的像支配后者，因此缩放后其像在三维总族中也含稠密开集。每个特殊纤维的复点都能由 $\epsilon\ne0$ 的该像中点逼近。前文排除了 $Zd\ne0$ 上全部这样的有限构形点。故 $F_{\rm top}$ 的每个既约因子只能是 $z,p+i t,p-i t$ 之一。实际轴的实点在该既约曲面稠密，故 $F$ 可取实系数，后两个因子的重数相同。这给出 $F_{\rm top}=C z^a(p^2+t^2)^l$。

固定剖面后，这样的 $F$ 只有有限多个，因为全部都是上一结果中统一消失多项式的既约因子。若实结论失败，取 $r=\sqrt z\to\infty$，转到一张固定曲面，使 $\eta\le\sqrt{(p/r)^2+(t/r)^2}\le K$。取实收敛子列后 $Z=1,\ d\ge\eta^2$。但 $F_{\rm top}=0$ 要求 $Z^a d^l=0$，矛盾。[统一构形方程与有限扩张](COMMON_KERNEL_PHASE.md#非圆真实闭轴的相闭包恰为曲面)
