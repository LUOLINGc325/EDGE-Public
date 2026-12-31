### 第九卷　自对偶涡旋的输运、正曲率与散射

#### 平面临界涡旋的度量比较、完整测地散射与无穷远边界

本节固定任意有限正度数，允许所有重根。主要结果是归一化模度量在除平移外的每个方向严格随尺度增大，以及无势测地线在正负两个时间端都唯一分解为匀速平移的固定构型，误差指数小。关键是 (PC5) 的点态平方和。它给出二阶矩的 Hessian 超出平坦值的精确正项，进而给出 (PC13) 的全时间控制。所用分析输入是平面临界方程及 (A1') 所在节的多项式图、完备性与分簇估计。对原来的四次慢势，(PC20) 给出全空间复 Hessian 的双边界。全距离单调性仍未解决。

##### 定点源方程

考虑 (JM1) 的平面点源问题，允许任意正整数重数。用 $t\in\mathbb R$ 调整密度，记 $\lambda=e^{-t}$。在固定源点 $p_i$ 处取
$$
 -\Delta h+\lambda b=4\pi\sum_i m_i\delta_{p_i},\qquad
 F=e^{-h},\qquad b=1-F,\qquad n=\sum_i m_i .
$$
约定 $m_i$ 为重数、$p_i$ 互异。物理坐标为 $y=\sqrt\lambda\,x$，故变动 $t$ 恰使通常临界解的源点同时收缩。记 $L=-\Delta+\lambda F$，下标 $t$ 或点表示**固定 $x$** 求导，置
$$
 c=h_t,\quad \rho=\lambda b,\quad u=\nabla c,\quad Q=u/\rho,\quad
 v=\nabla h,\quad d=Q\cdot v-c,\qquad M=DQ+\tfrac12 I_2 ,
$$
其中 $(DQ)_{ij}=\partial_jQ_i$。有如下恒等式与锐比较
$$
 \begin{split}
 Y&=c_t-\frac{|\nabla c|^2}{\rho},\\
 LY&=2\rho |M|^2+\lambda F\{d^2+(Q\times v)^2\},\qquad Y\ge0 .            \tag{PC1}
 \end{split}
$$
只要有两个不同源点，$Y$ 处处严格正。单个点源的任意重数解上 $Y\equiv0$。

**正则性。** 固定 $t$ 时由缩放和临界流形的局部图，点源处 $h+2m_i\log|x-p_i|$ 光滑依赖参数，$c$ 及其参数导数在全平面光滑。在根外微分方程并用点源奇性固定，得全平面恒等式
$$
 Lc=\rho,\qquad Lc_t=\lambda F(c^2+2c)-\rho .                            \tag{PC2}
$$
$\rho>0$，最大值原理给 $c>0$。无穷远的 $h,c,c_t$ 及各固定阶空间导数都有 $C_\alpha e^{-\alpha\sqrt\lambda |x|}$ 界，$0<\alpha<1$，这可由外域 $b/h\to1$ 对 $h$ 作指数比较，再依次对 (PC2) 作比较和内估计，逐次稍减指数。另有 $\rho\gtrsim e^{-\sqrt\lambda |x|}/\sqrt{|x|}$，因为 $(-\Delta+\lambda)h=\lambda(h-b)\ge0$ 在外域成立，可与足够小的正常数乘 $K_0(\sqrt\lambda |x|)$ 比较。因此 $Y$ 在无穷远趋零，公式中的除法合法。$Fv_iv_j$ 在每个点源附近局部有界，(PC1) 右侧按平方和整体理解时 $F|v|^2$ 由模的局部表达式光滑延拓。


**计算。** 在根外，
$$
 \nabla\rho=\lambda F v,\quad
 \Delta\rho=\lambda F(\rho-|v|^2),\qquad
 \Delta c=\lambda Fc-\rho,\quad
 \nabla\Delta c=\lambda F\big(u-(1+c)v\big).
$$
故 $\operatorname{tr} M=-\lambda Fd/\rho$。利用
$D^2 c-u\otimes\nabla\rho/\rho=\rho (M-I_2/2)$，有
$$
 \begin{aligned}
 L(|u|^2/\rho)
 &= -2\rho|M-I_2/2|^2-2Q\cdot\nabla\Delta c+
                  |Q|^2\Delta\rho+\lambda F |u|^2/\rho\\
 &= -2\rho|M|^2-\rho+
       \lambda F[-2d+2(1+c)Q\cdot v-|Q|^2|v|^2]\\
 &= -2\rho|M|^2-\rho+
      \lambda F[c^2+2c-d^2-(Q\times v)^2].
 \end{aligned}
$$
与 (PC2) 相减即得 (PC1)。强最大值原理给所称正性。若一点取等，则 $M=0$，$Q=-(x-p)/2$，又 $Q\times v=0$。故 $h$ 绕 $p$ 径向，源点只能在 $p$。反之仅有一个重数任意的源点 $p$ 时，由径向缩放 $c=-(x-p)\cdot\nabla h/2$，径向方程给 $Q=-(x-p)/2$，故取等。


##### 尺度响应的完整序与临界域

令 $m_i$ 为每个不同源点的重数，不重复列点。对任意 $\Psi\in C^1([0,n])$ 且 $\Psi'$ 非负，有
$$
 \begin{split}
 \frac{d}{dt}\int \rho\,\Psi(c)
    &=\int \rho\,\Psi'(c)\,Y,\\
 4\pi\sum_i\int_0^{m_i}\Psi(s)\,ds
    &\le \int \rho\,\Psi(c)
      \le 4\pi\int_0^n\Psi(s)\,ds .                                   \tag{PC3}
 \end{split}
$$
对至少两个不同源点和严格递增 $\Psi$，时间导数与两端差均严格正。两端差的估计在相似放大、缩小的极限分别取到。当 $p_i$ 固定时，$c(p_i)$ 也由 $m_i$ 向 $n$ 严格递增（仅一个点时恒为 $n$）。

证明先注意
$$
               \rho_t=\lambda Fc-\rho=\Delta c=\operatorname{div}(\rho Q).
$$
用 $c$ 的指数尾分部得 (PC3) 第一式。为核查取值范围及端点，在物理坐标下 $c$ 是质量一方程
$(-\Delta+F)c=b$ 的趋零解。$t\to+\infty$ 时场在原点附近趋于 $n$ 重径向场，另一端各局部图趋于各自重数的径向场，见 JM3 和 JM5 两节的椭圆紧性、唯一性及临界流形的分组估计。此处 $c$ 也有同样收敛。确各极限的 $-\Delta+F$ 都有正谱隙，由局部化及外域真空给统一逆。$b$ 总积分固定且 $0\le b\le1$，故给出 $c$ 的统一一阶界，局部椭圆收敛后由有限一阶解唯一性识别极限。特别在固定 $x$ 坐标下，$t\to+\infty$ 给 $c(x,t)\to n$。由 (PC1) 得 $0< c\le n$ 且非单源时处处严格递增。无质量遗失由 $b$ 总积分在物理坐标为 $4\pi n$ 及各局部极限积分相加即为此数得到。

每个重数 $m$ 的径向极限有 $c'(r)=-rb(r)/2$，$c(0)=m$，$c(\infty)=0$。故 $b\,dy$ 的 $c$ 像测度恰为 $[0,m]$ 上常密度 $4\pi$。取极限即得 (PC3) 第二行及锐性。若 $\Psi$ 严格递增，由 $c$ 在空间非常值、像含非空开区间，该区间内有 $\Psi'>0$ 的开子区间，故导数严格正。

**一个直接的单调势。** 写
$$
      \mathcal J(t)=\lambda\int(h-b),\qquad C(t)=\int\rho c .
$$
两个积分有限，有
$$
        \mathcal J'+\mathcal J=C,\qquad
        \mathcal J'(t)=\int_{-\infty}^t e^{s-t}
                           \int\rho(\cdot,s)Y(\cdot,s)\,dx\,ds.        \tag{PC4}
$$
第一式直接微分。$\mathcal J$ 在两端有界，因为根附近对数奇性可积，根聚合时由多项式图保持一致可积，分簇极限外有指数尾。于是积分第一式再用 (PC3) 即得第二式。径向情况 $\mathcal J=C=2\pi m^2$。所以通常临界方程上
$$
       2\pi\sum_i m_i^2\le \int(-\log(1-b)-b)\,dy\le 2\pi n^2 ,
$$
两端限制在单源才取等，且沿任何相似收缩严格递增，除非只有一个点。因此势密度 $-\log(1-b)-b$ 的积分沿任意非单源伸缩射线都没有驻点。


##### 复模参数的点态正性

将尺度比较推广到全部模切向量。$w\mapsto P(z,w)$ 是首一 $n$ 次多项式系数空间中的全纯曲线，允许重根，$\partial_z,\partial_w$ 用 Wirtinger 约定。下文 $P$ 专指多项式，场的标量写作 $\phi$。在前述固定源坐标中记
$$
 U=h+\log|P|^2,\quad \Delta U=\rho,\quad
 \eta=h_w,\quad g=4U_{w\bar z},\quad G=U_{w\bar w},\quad V=g/\rho .
$$
$\eta=U_w-P_w/P$ 在根外使用，其他量全平面光滑。则
$$
 LZ=\tfrac12 \rho|\nabla V|^2+\lambda F|\eta-h_z V|^2,\qquad
 Z:=G-\frac{|g|^2}{4\rho}\ge0 .                                       \tag{PC5}
$$
若非无穷小整体平移，$Z$ 在全平面处处严格正。换言之，$U$ 在空间坐标和全部系数上联合多重次调和，且 Levi 形式的核恰为同时平移观察点与所有根的复直线。在无根处，$h$ 本身也满足相同结论。

确由 $\Delta U=\rho$ 得
$$
 LG=\lambda F|\eta|^2,\quad g_z=\lambda F\eta,\quad
 \Delta g=\lambda Fg-4\lambda F h_{\bar z}\eta,\quad
 \Delta\rho=\lambda F(\rho-4|h_z|^2) .
$$
对 $|g|^2/(4\rho)$ 用商法则得
$$
 L\frac{|g|^2}{4\rho}=-\tfrac12\rho|\nabla V|^2+
    \lambda F\big(2\operatorname{Re}(\bar V h_{\bar z}\eta)-|Vh_z|^2\big).
$$
相减即得 (PC5)。右边第二项由 $P\eta=PU_w-P_w$ 与 $P h_z=P U_z-P_z$ 延拓。$G,g$ 在远处指数衰减，按 (PC1) 的上下尾界得 $Z\to0$。若一点取等则 $V$ 为复常数 $k$，$\eta=k h_z$，因而 $(P_w-k P_z)/P$ 在每根处可去。次数比较给 $P_w=kP_z$，该系数切向量由速度 $-k$ 的整体平移生成，可用 $P(z+kw,0)$ 实现，不要求原曲线的逐根速度存在。反之同步移动可直接取 $U(z,w)=U(z+kw,0)$ 计算，任意曲线的 Levi 形式只用其一阶速度。最后联合 Levi 形式在速度 $(\dot z,\dot w)=(\xi,1)$ 上就是 $Z+\rho|\xi+V|^2/4$。

##### 全部模方向的 Samols 度量比较

用 $\mathsf g$ 记 (A1') 的水平 $L^2$ 度量，$\delta_s$ 为将所有根乘正数 $s$ 的映射，即第 $j$ 个首一多项式系数（次数 $n-j$）乘 $s^j$。对 $s=e^{-t/2}$ 有
$$
 \begin{aligned}
 (s^{-2}\delta_s^*\mathsf g)(\dot P,\dot P)
      &=\int_{\mathbb C}\left(F|\eta|^2+\frac{|g|^2}{4\lambda}\right),\\
 \partial_t (s^{-2}\delta_s^*\mathsf g)(\dot P,\dot P)
      &=-\int_{\mathbb C} b Z .
 \end{aligned}                                                        \tag{PC6}
$$
此处 $\dot P=P_w$ 是**固定系数空间**的实切向量，以沿 $\operatorname{Re} w$ 的系数速度表示。因此除整体平移外，归一化度量在每个方向随尺度放大严格增大。这包括重合根的分裂方向，不必给每个根选择速度。

**证明。** 先在 $z$ 坐标写场 $\phi=P e^{-U/2}$，联络 $A=\nabla^\perp U/2$，即物理场按 $y=sz$ 拉回（联络按一形式拉回）。沿 $\operatorname{Re}w$ 微分，再加无穷小规范 $\chi=-\operatorname{Im}U_w$，得到
$$
 \xi=-\phi\eta,\qquad
 a=\nabla^\perp\operatorname{Re}U_w-\nabla\operatorname{Im}U_w,\qquad
 a_1+i a_2=2i U_{w\bar z} .
$$
$\operatorname{div}a=-\lambda F\operatorname{Im}\eta=\lambda\operatorname{Im}(\bar\phi\,\xi)$，正是物理平面上规范正交的拉回。切场在根处光滑，在远处指数衰减。且 $\chi$ 减去外域标架修正 $-\operatorname{Im}(P_w/P)$ 后也指数衰减，所以该方案与 (A1') 的水平提升一致。按物理体积和一形式范数换算，未归一化的模长平方为
$$
 E=\int\big(\lambda F|\eta|^2+4|\partial_{\bar z}\eta|^2\big),
$$
$\partial_{\bar z}\eta$ 取根外经典导数 $g/4$，不得另加分布极点。此式也直接证明度量为 Hermitian 型。

固定 $P$、$\dot P$ 求 $t$ 导，$\eta_t=U_{wt}$ 在全平面光滑且指数衰减，故
$$
 \int\left(\lambda F\eta\overline{\eta_t}
                +g\,\overline{\partial_{\bar z}\eta_t}\right)
        =\int(\lambda F\eta-g_z)\overline{\eta_t}=0 .
$$
从而 $E'=-\int\lambda F(1+c)|\eta|^2$。又
$$
 \int\lambda F c|\eta|^2=\int c LG=\int\rho G .
$$
对 $E/\lambda$ 求导即得 (PC6)。证明没有用额外的模空间几何公式。


##### 二阶矩、正定缺量和二核严格单调

以下在 $\lambda=1$ 书写，$\mathsf g$ 的实内积为上式极化的实部。令 $D$ 是 $\delta_{e^\tau}$ 在 $\tau=0$ 的生成向量场，置
$$
  \mathcal K=\tfrac14\int |z|^2 b,\quad
  S=\sum_i m_i |p_i|^2,\quad
  \mathsf A(\dot P,\dot P)=\int bZ .
$$
$\mathsf A$ 是半正定光滑二次型，核恰为整体平移，光滑性也可直接从 (PC6) 的度量导数看出。用 $\mathcal J'$ 表示在所考察点从 $t=0$ 开始按 (PC4) 缩放的导数。有
$$
 \begin{aligned}
 \mathcal K&=\pi S+4\pi n+\mathcal J,&
 \operatorname{grad}_{\mathsf g}\mathcal K&=2D,\\
 \tfrac12\operatorname{Hess}_{\mathsf g}\mathcal K&=\mathsf g+\mathsf A,&
 \mathcal K-|D|_{\mathsf g}^2&=4\pi n+\int b c .
 \end{aligned}                                                        \tag{PC7}
$$
这里 $\operatorname{Hess}$ 是实协变 Hessian。特别地，
$$
  4\pi n+2\pi n\ \le\ \mathcal K-|D|^2_{\mathsf g}
                  \le\ 4\pi n+2\pi n^2 .                             \tag{PC8}
$$

由分布方程和指数尾得 $\int |z|^2 b=4\pi S+4\int h$。根矩本身在系数坐标下未必光滑，但 $\mathcal K$ 光滑，且由下界为穷竭函数。为了核对梯度，将所有根乘 $e^w$，复参数的实轴方向即 $D$。物理 $h$ 可用固定源方程在 $(e^{-w}z,-w-\bar w)$ 的值写出。故
$$
      \eta_D=-z h_z-c,\qquad g_D=-zb-4c_{\bar z}.
$$
在任意复系数速度方向，与 $D$ 的 Hermitian 配对为
$$
 \begin{aligned}
 \int(F\eta_D\bar\eta+g_D\bar g/4)
   &=-\int z(Fh_z\bar\eta+b\bar g/4)\\
   &=\int z\partial_z(F\bar\eta)-\tfrac14\int z\bar g\\
   &=\tfrac14\int |z|^2 F\bar\eta=\partial_{\bar w}\mathcal K .
 \end{aligned}
$$
第一步用 $\bar g_{\bar z}=F\bar\eta$，最后一步还用 $\int F\bar\eta=0$。分部只对全平面光滑的 $F\bar\eta,\bar g,c$ 作，故无根边界项。取实部得所称梯度。再由 (PC6)，
$$
 \operatorname{Hess}_{\mathsf g}\mathcal K
 =\mathcal L_D\mathsf g=2(\mathsf g+\mathsf A).
$$
沿收缩有 $\mathcal K'=-|D|^2_{\mathsf g}=-\pi S+\mathcal J'$，故 $\mathcal K-|D|^2_{\mathsf g}=4\pi n+\mathcal J+\mathcal J'$。用 (PC3)–(PC4) 即得 (PC7)–(PC8)。

在伸缩方向有 $\mathsf A(D,D)=\int bY$。确对上面的复伸缩求混合导数，
$$
 G_D=|z|^2 b/4+2\operatorname{Re}(z c_z)+c_t ,
$$
故 $Z_D=Y$。在任意 $t$ 物理场上，同式换回固定源给 $\mathsf A(D,D)=\int\rho Y$。特别地，对两枚单位核令 $p_1=-p_2=\sigma e^{i\theta}$，$\sigma>0$。由 Hermitian 性与旋转不变性，相对度量为
$\eta_{\rm rel}(\sigma)(d\sigma^2+\sigma^2 d\theta^2)$。于是
$$
  0<\eta_{\rm rel}(\sigma)<2\pi,\qquad
  \frac{d}{d\sigma}\eta_{\rm rel}(\sigma)
           =\frac{2}{\sigma^3}\int bY>0 .                              \tag{PC9}
$$
右侧可直接在该物理点组取 $\lambda=1$。确 $|D|^2=\sigma^2\eta_{\rm rel}=2\pi\sigma^2-\mathcal J'$，严格上界来自 (PC4)，导数由 $\mathcal L_D\mathsf g$ 得到。两端分别趋零和 $2\pi$，前者由碰撞坐标为 $\sigma^2e^{2i\theta}$ 的光滑性，后者由 (PC3)–(PC4) 的有界性。所证是相对运动度量的全距离严格比较，无需假定相对度量的曲率符号。

另一个方向的直接后果是任意次调和观测窗的磁通矩比较。若 $f$ 二阶连续且连同前两阶导数至多多项式增长，$\Delta f\ge0$，则
$$
 \partial_w\partial_{\bar w}\int f b
         =\int (\Delta f)G\ \ge\ \int (\Delta f)\frac{|g|^2}{4b}.
$$
这是 $\Delta U=b$ 微分后的分部及 (PC5)。当 $\Delta f$ 不恒零且模方向非零，左侧严格正，除平移外不等号也严格。取 $f=|z|^2/4$ 还得
$\mathcal K_{w\bar w}=\int G=\mathsf g(\dot P,\dot P)+\mathsf A(\dot P,\dot P)$，其中用到 $\int FG=\int F|\eta|^2$。


##### 尺度收缩与远处分簇

令 $a=n^{-1}\sum_i m_i p_i$ 是重心。模空间是重心复平面 $(\mathbb C,\pi n|da|^2)$ 与重心零流形的等距直积。为核对，单位平移 $T$ 给 $\eta_T=-h_z$、$g_T=-b$，同 (PC7) 的分部给出
$$
 \int(F\eta_T\bar\eta+g_T\bar g/4)
     =-\tfrac14\int\bar g=\tfrac14\int\bar z F\bar\eta
     =\pi n\,\overline{\partial_w a}.
$$
最后一步用 $\int z b=4\pi n a$。联同平移不变性即得分解。

记 $d$ 为 $\mathsf g$ 的距离，$\mathbf d$ 为按重数展开后，最优匹配的平面平方距离之和开方。则
$$
 \begin{gathered}
 d(\delta_s q,\delta_s r)\le s\, d(q,r),\qquad 0< s\le1,\\
 d(q,r)\le\sqrt\pi\,\mathbf d(q,r),\qquad
 \mathbf d(q,r)\le C_n(1+d(q,r)).
 \end{gathered}                                                       \tag{PC10}
$$
前两个不等式在 $0< s<1$ 且 $q,r$ 的去重心形状不同时严格。形状相同则取等。

首式由 (PC6) 对最短线积分，最短线存在由完备性。若形状不同，中间必有非平移速度的开区间，故严格。其次，对不同源点组的任意速度 $v_i$（同源的重数一起移动），(PC6) 给
$$
 \pi n\left|n^{-1}\sum_i m_i v_i\right|^2
       \ \le\ |\dot P|_{\mathsf g}^2\ \le\ \pi\sum_i m_i |v_i|^2 .
$$
右端由 $s\to\infty$ 的分簇极限得出，左端由重心分解得出，除平移外皆严格。这里极限中单簇的整体平移范数正由上述分解确定。沿最优匹配后的直线插值，除恒同轨迹以外只有有限次不同根相遇，故可分段积分得到 (PC10) 第二式及严格性。重心相差一次平移时，重心下界与显式平移曲线相合。

为证最后一式，给出更精确的输运比较。把 $b\,d^2z$ 看作质量 $4\pi n$ 的磁通测度 $\mu_q$，以 $W_2$ 表示同质量测度间的最小平方输运成本的平方根（不除总质量）。则
$$
 \begin{aligned}
  \sqrt\pi\,\mathbf d(q,r)-\sqrt{\int h_q}-\sqrt{\int h_r}
     \ \le\ \tfrac12 W_2(\mu_q,\mu_r)
     \ \le\ d(q,r)\ \le\ \sqrt\pi\,\mathbf d(q,r).
 \end{aligned}                                                       \tag{PC10a}
$$
第二个不等式除整体平移外严格。由 (PC4)，两项平方根之和至多 $2\sqrt{4\pi n+2\pi n^2}$，故给出与构型直径无关的加性界。

沿任意模曲线，将 $g$ 视作实平面向量，因 $\partial_z g=F\eta$，
$\dot b=2\operatorname{Re}(F\eta)=\operatorname{div} g$，真实连续性方程的速度为 $-V=-g/b$。由 (PC5)–(PC6) 有精确分解
$$
 \begin{aligned}
 \mathsf g(\dot P,\dot P)
   &=\tfrac14\int b|V|^2+\int FZ\\
   &=\int\left\{\tfrac14 b|V|^2+
              \tfrac12 b|\nabla V|^2+\frac{b^2}{F}|\partial_z V|^2\right\}.
 \end{aligned}                                                       \tag{PC10b}
$$
第一步用 $\int FG=\int F|\eta|^2$，第二步用 $\int FZ=\int LZ$ 及 $b\,\partial_z V=F(\eta-h_zV)$。对 $\int LZ$ 可用大盘截断趋一，$Z$ 的指数尾使误差消失。根上的表面分母按 (PC5) 处理。

取 $[0,1]$ 上恒速最短线。为不依赖 $V$ 的无穷远特性，先将密度替为 $b+\epsilon(1+|z|^2)^{-3}$，速度替为 $-g$ 除以新密度，连续性方程仍成立。对固定 $\epsilon>0$，速度及一阶空间导数由紧曲线上的一致指数尾而有界。沿速度的常微分方程及其 Jacobian 公式给出两端新密度间的输运。轨道位移平方至多为其速度平方积分，故输运成本不超过 $\int_0^1\int |g|^2/b$。令 $\epsilon\downarrow0$，由两边缘测度紧性取输运计划弱极限，再对截断成本取极限即得原密度间的同一上界。由 (PC10b)，只要有非平移速度的开区间，该界严格小于 $4d(q,r)^2$。

为比较离散根测度 $\nu_q=4\pi\sum_i m_i\delta_{p_i}$，令 $W=b/h$ 在根处取零。它非负、在远处趋一。对 $-\Delta+W$ 将 $h$ 分解为对应单个源项 $4\pi m_i\delta_{p_i}$ 的正 Green 解 $h_i$ 之和。确可先截断各点的对数奇项，再用正谱隙解余项，外域有指数尾，最大值原理给正性。于是 $b=\sum W h_i$，由对各方程测试常数和 $|z-p_i|^2$ 得
$$
 \int W h_i=4\pi m_i,\qquad
 \int |z-p_i|^2 W h_i=4\int h_i .
$$
所以 $W_2(\nu_q,\mu_q)\le2\sqrt{\int h_q}$。离散等质量匹配给 $W_2(\nu_q,\nu_r)=2\sqrt\pi\,\mathbf d(q,r)$，因为按重数展开后的双随机矩阵可分解为置换矩阵的凸组合。三角不等式给出 (PC10a)。特别地，将度量缩小 $R^{-1}$，将根除以 $R$ 后匹配，则与平坦商空间 $(\mathbb C^n/\mathfrak S_n,\sqrt\pi\,\mathbf d)$ 的全局距离误差至多 $2\sqrt{4\pi n+2\pi n^2}/R$。

下节还用到如下定量事实。若组内重心零形状在固定紧集，组间重心距离至少 $R$，则在各组重心和重心零系数坐标中，度量、逆及 Christoffel 符号与各自孤立组的直积量之差，连同每个固定阶系数导数，均为 $O(e^{-\alpha R})$，可取某个 $\alpha>0$。说明指数率的依据。按 (A1') 的多组临界解构造，$h=\sum h_j+u$，其中 $u$ 在任意固定阶 Sobolev 范数连同参数微分为 $O(e^{-\alpha R})$。事实上不同组模亏乘积的这些范数有该界，代入 $h$ 方程后，由 $-\Delta+\prod F_j$ 的统一谱隙及椭圆估计得到。每个孤立组的 $(\eta_j,g_j)$ 在根盘外连同所需参数导数有一致指数尾。代入 (PC6) 的第一式，$g=\sum g_j+4u_{w\bar z}$。对 $F|\eta|^2$ 在每组固定核盘先把该组的多项式乘入 $\eta$ 消去所有极点，再用其他组的指数尾。盘外用同一乘积估计。由此度量及系数导数均为直积加指数小误差，取逆、微分后结论保持。


##### 全部临界测地线的散射完备性

本节时间记作 $\tau$，与尺度参数 $t$ 无关。讨论 (A1') 所定义的平面临界模度量的无势测地流。此结论不需要绝热近似，也不把测地线直接等同于全场演化解。

**定理。** 固定任意 $n\ge1$ 和任意仿射参数测地线 $\gamma$。在 $\tau\to+\infty$ 有唯一的一组散射数据（不计组次序）
$$
      \big\{(n_j,v_j,a_j,Q_j)\big\}_{j=1}^k,\qquad
 \sum_j n_j=n,\quad v_j,a_j\in\mathbb C,\quad
 v_i\ne v_j\ (i\ne j),\quad Q_j\in\mathcal M^0_{n_j},                 \tag{PC11}
$$
其中 $\mathcal M^0_m$ 为重心零的 $m$ 度空间。充分晚时根集按不同速度分组，每组的重心 $x_j$ 和重心零多项式系数 $q_j$ 满足某 $\beta>0$ 下的
$$
  x_j=v_j\tau+a_j+O(e^{-\beta\tau}),\qquad
  q_j=Q_j+O(e^{-\beta\tau}) .                                         \tag{PC12}
$$
误差对任意固定阶时间微分亦成立。反之，每组这样的数据确定一条且只确定一条全时间测地线，且
$|\dot\gamma|^2=\pi\sum_j n_j |v_j|^2$。负时间端独立有相同结论。这里没有假设初始核很远、所有极限速度互异或最初有既定分簇。一个速度组可以含有重合根及相互距离有限的多个根。

**第一步，所有轨道都在一条相似射线的有界邻域。**
令 $e=|\dot\gamma|_{\mathsf g}^2$ 为常数，$K(\tau)=\mathcal K(\gamma(\tau))$。由 (PC7)，
$$
 \begin{aligned}
 K'&=2\langle D,\dot\gamma\rangle,&
 K''&=2 e+2\mathsf A(\dot\gamma,\dot\gamma),\\
 C(\tau)&=K-\tau K'+e\tau^2
    =|D-\tau\dot\gamma|^2+\mathcal K-|D|^2,&
 C'(\tau)&=-2\tau\mathsf A(\dot\gamma,\dot\gamma).
 \end{aligned}
$$
所以在两端
$$
 |D-\tau\dot\gamma|^2\le C(0)-6\pi n=:B^2,\qquad
 2\int_0^\infty \tau\mathsf A(\dot\gamma,\dot\gamma)\,d\tau\le B^2 .       \tag{PC13}
$$
负时间积分将 $\tau$ 换成绝对值。对固定 $r>0$、$\tau\ge r$，对 $\delta_{r/\tau}\gamma(\tau)$ 求导并用 (PC6) 得
$$
 \left|\frac{d}{d\tau}\delta_{r/\tau}\gamma(\tau)\right|
   \le \frac r{\tau}\,|\dot\gamma-D/\tau|
   \le \frac{rB}{\tau^2}.
$$
先取 $r=1$，完备性给 $\delta_{1/\tau}\gamma(\tau)\to q_\infty$。再对任意 $r$ 积分，由固定 $\delta_r$ 的连续性得
$$
                 d(\gamma(r),\delta_r q_\infty)\le B .                 \tag{PC14}
$$
由 (PC10)，最优匹配的误差在根坐标下也一致有界。$q_\infty$ 的不同根 $v_j$ 及其重数 $n_j$ 唯一给出分组。足够晚时各根在 $v_j\tau$ 附近的固定大小圆盘内，盘间距线性增长，此时按盘分解的多项式因子光滑。组内 $q_j$ 留在紧集中。

**第二步，各组形状指数收敛。**
若有不止一组，前述带导数的指数分簇给出
$$
   |\ddot x_j|+\big|\nabla^{(j)}_\tau\dot q_j\big|\le C e^{-\alpha \tau} .
$$
这里 $\nabla^{(j)}$ 是孤立组重心零度量的联络。理由是总速度有界，在乘积坐标中各速度一致有界，孤立组重心部分恰为平坦直积。仅一组时同式左边为零。由 $x_j-v_j\tau$ 有界，积分得重心结论。形状速度平方的导数为 $O(e^{-\alpha\tau})$，故有极限，且误差指数小。将该组的 $\mathcal K$ 限制在重心零空间，沿 $q_j$ 求二阶导。由 (PC7) 和形状紧性，
$$
         (\mathcal K_j(q_j))''\ge 2|\dot q_j|^2-C e^{-\alpha\tau}.
$$
若形状速率平方的极限为正，函数 $\mathcal K_j(q_j)$ 将无界，矛盾。因此形状速度为 $O(e^{-\alpha\tau/2})$，积分便给唯一极限 $Q_j$ 及指数率。测地线方程逐次微分给余下导数结论。取总速度的极限得能量公式。特别地，单速度组必为全程整体平移，允许零速。


**第三步，从未来数据构造轨道。**
单组情形直接取整体平移。多组时，在 $\tau\ge T$ 采用直积坐标，以
$X_0(\tau)=(v_j\tau+a_j,Q_j)_j$ 为参照，写 $X=X_0+y$。在 $|y|+|y'|\le1$、$T$ 大时，精确测地线方程为
$$
 y''=N(\tau,y,y') .
$$
由重心平坦直积，孤立组的项只含组内速度的二次项，余项由前节的指数估计给出。故有
$$
 |N|\le C(|y'|^2+e^{-\alpha\tau}),\quad
 |\partial_y N|\le C(|y'|^2+e^{-\alpha\tau}),\quad
 |\partial_{y'}N|\le C(|y'|+e^{-\alpha\tau}).
$$
取 $0<\beta<\alpha$，在范数 $\sup_{\tau\ge T}e^{\beta\tau}(|y|+|y'|)$ 的闭单位球中，
$$
          y\longmapsto\int_\tau^\infty (u-\tau)N(u,y(u),y'(u))\,du
$$
为自映射且严格压缩。确代入的大小和 Lipschitz 常数都可由 $C_\beta(e^{-\beta T}+e^{-(\alpha-\beta)T})$ 控制，对一阶导数同样。定点给出所求测地线，按完备性全时间延拓。若有两条满足 (PC12) 的测地线，取更小的正 $\beta$、更大的 $T$，两者都落入同一压缩球，故相同。负时间结果由时间反演得到。

###### 散射数据的光滑性及例外集

对固定 $(n_1,\ldots,n_k)$ 按组编号，$v_i\ne v_j$，由未来数据到零时初值的映射光滑。确在每个数据点的小邻域取公共速度间距下界及公共紧形状集。上面的收缩构造可取公共 $T,\beta$。对数据求任意有限阶导数时，组间误差导数至多多出时间多项式，依旧有严格快于 $e^{-\beta\tau}$ 的界，孤立组项仍是内部速度二次式。用定点方程的隐函数定理，得 (PC12) 的余项对局部数据光滑，导数仍指数衰减。有限时段延拓保持光滑性。

此数据空间的实维数为 $4k+\sum_j(2n_j-2)=2n+2k$。当 $k< n$ 时小于相空间的 $4n$，故像为光滑体积零集，只有有限种整数分拆。过去端亦同。因此几乎每条测地线在两端均散为 $n$ 枚彼此速度不同的单位核。

用模度量识别切丛和余切丛，约定典范辛形式为 $\sum dx_\ell\wedge dp_\ell$。未来数据映射拉回此形式为
$$
       \pi\sum_j n_j
      \left(d\operatorname{Re} a_j\wedge d\operatorname{Re}v_j
        +d\operatorname{Im} a_j\wedge d\operatorname{Im}v_j\right) .      \tag{PC15}
$$
确由测地 Hamilton 流的保辛性，可在时间 $\tau$ 计算拉回。用 (PC12) 及其数据微分、指数分簇和孤立组平坦重心因子，重心动量为 $\pi n_j v_j$ 加指数小误差，形状动量连同数据微分均指数小。重心位置微分中的 $\tau\,dv_j$ 与相同分量速度微分作外积为零，余项取 $\tau\to\infty$ 即得。对过去端沿原时间方向记录速度时符号相同。数据映射还是浸入，因若零时微分为零，则沿全程变分都为零，由 (PC12) 的数据微分依次读出 $\delta v_j,\delta a_j,\delta Q_j$ 全零。故在仅有单位组的开集，去掉组次序后数据映射为到其像的辛微分同胚。双方均属此类的散射映射在各自的开稠密满测集上保辛。


###### 严格时间差与二核偏折

分别用下标 $+$、$-$ 记录未来与过去数据，速度都按原时间方向。定义
$$
 B_\pm=\pi\sum_j n_j^\pm a_j^\pm\cdot v_j^\pm,\qquad
 L_\pm=\sum_j\big(\pi n_j^\pm|a_j^\pm|^2+
                              \mathcal K_{n_j^\pm}(Q_j^\pm)\big).
$$
由分簇和 (PC12)，$K(\tau)=e\tau^2+2B_\pm\tau+L_\pm+o(1)$，余项及前两阶导数均指数小。这里可直接用磁通二阶矩定义，组间误差的二阶矩仍指数小，因为质心仅线性增长，模亏及误差有核外指数尾。更明确地，多组解及其孤立组和的差在各固定阶范数指数小，在半径 $C(1+|\tau|)$ 盘内乘二次权至多损失多项式，盘外用各组的统一指数尾加总。该尾界对参数导数由线性化外域比较给出。也可用 (PC7) 消去权。记 $F_*=\prod_j F_j,\ b_*=1-F_*$，取 $F=F_* e^{-u}$。根矩和总度严格可加，故
$$
 \mathcal K-\sum_j\big(\mathcal K_{n_j}(q_j)+\pi n_j|x_j|^2\big)
 =\int\!\left\{\sum_j b_j-b_*+b_*u+ F_*(e^{-u}-1+u)\right\}.
$$
首差由异组乘积控制，线性项以 $b_*$ 及其导数的一致二范数配对 $u$，末项保留两个小因子。各固定阶微分亦然。于是
$$
 \begin{aligned}
 B_+-B_-&=\int_{\mathbb R}\mathsf A(\dot\gamma,\dot\gamma)\,d\tau,\\
 L_+-L_-&=-2\int_{\mathbb R}\tau\,\mathsf A(\dot\gamma,\dot\gamma)\,d\tau .
 \end{aligned}                                                       \tag{PC16}
$$
这是分别对 $K''-2e$ 和 $C'$ 的积分。除整体平移外，第一式严格正。尤其对 $e>0$，若用时刻 $t_R^-< t_R^+$ 表示轨道穿过 $\{\mathcal K=R^2\}$ 的两次时间，则
$$
 \lim_{R\to\infty}
   \left(t_R^+-t_R^- -\frac{2R}{\sqrt e}\right)
                   =-\frac{B_+-B_-}{e} .
$$
两次穿越的存在及唯一由严格凸性和两端渐近保证。所测时间差在每条非整体平移的轨道上严格为负。

对二核重心零的非静止测地线，可更直接读出角度。令
$r=\int_0^\sigma\sqrt{\eta_{\rm rel}(u)}\,du$ 和
$f(r)=\sigma\sqrt{\eta_{\rm rel}(\sigma)}$，角坐标 $\theta$ 周期为 $\pi$。则相对度量为 $dr^2+f(r)^2d\theta^2$，且
$$
       1< f'(r)=1+\frac{\mathsf A(D,D)}{|D|^2}<3 \quad (r>0).
$$
上界由 $\mathsf A(\dot P,\dot P)=\int Fc|\eta|^2-\int |g|^2/4$ 和 $c<2$ 得到。$f'(0+)=2$，由碰撞处系数图的光滑正定性。另有 $f'(\infty)=1$，由前述指数分簇及一阶导数控制。将相对测地线归一到单位速度，取角动量绝对值 $\ell=f^2|\dot\theta|>0$。$f$ 严格递增，从零到无穷，故仅有一次最近接触 $f=\ell$。由径向能量式，沿整条轨道连续提升的角坐标总变幅为
$$
 \Theta(\ell)
    =2\int_0^{\pi/2}\frac{d\alpha}{f'(f^{-1}(\ell/\sin\alpha))},
 \qquad \frac{\pi}{3}<\Theta(\ell)<\pi .                               \tag{PC17}
$$
这里在单侧轨道令 $f=\ell/\sin\alpha$。特别地，任意有限非零角动量都有非平凡偏折，且没有多周缠绕。由有界收敛，$\ell\downarrow0$ 时趋 $\pi/2$，$\ell\to\infty$ 时趋 $\pi$。恰好零角动量时穿过重合点，在光滑坐标 $\sigma^2e^{2i\theta}$ 中速度不为零，对应直角散射。


##### 度量的平面变分表示与原慢势的复 Hessian

回到 $\lambda=1$，延用 (PC5) 的复切向量记号。取
$$
 B(h)=e^h-1-h,\qquad C(h)=h-b,\qquad
 \mathfrak E(W)=\int\big(B|\partial_z W|^2+C|\partial_{\bar z}W|^2\big).
$$
两权都严格正。对光滑复值函数 $W$ 和系数切向量 $v=P_w$，令
$$
 T_v(W)=-\sum_i\operatorname{Res}_{p_i}
    \left(\frac vP\sum_{\ell=0}^{m_i-1}
       \frac{\partial_z^\ell\bar W(p_i)}{\ell!}(z-p_i)^\ell\right).
$$
这只对显式亚纯式取留数。则有
$$
 \begin{aligned}
 \mathsf g(v,v)
 &=\mathfrak E(V)+\pi\sum_i m_i|V(p_i)|^2\\
 &=\sup_W\left(2\pi\operatorname{Re}T_v(W)
                   -\mathfrak E(W)-\pi\sum_i m_i|W(p_i)|^2\right).
 \end{aligned}                                                       \tag{PC18}
$$
上确界可取遍具有有限 $\mathfrak E$ 的光滑紧支测试函数。特别地，若每个重根整体以速度 $v_i$ 移动，则有下列变分刻画
$$
 \pi\sum_i m_i|v_i|^2-\mathsf g(v,v)
   =\inf_W\left(\mathfrak E(W)+\pi\sum_i m_i|W(p_i)-v_i|^2\right)
   =\mathfrak E(V)+\pi\sum_i m_i|V(p_i)+v_i|^2 .                         \tag{PC19}
$$
因而前述根速度比较的缺量有显式正表达，且 (PC18) 在不能给重根指定速度的分裂方向仍成立。

**证明。** 置 $p=\partial_z V,q=\partial_{\bar z}V$，仅在本节 $p$ 不带下标时表示此导数。由
$$
 bp=F(\eta-h_zV),\qquad
 b\partial_{\bar z}p=-h_{\bar z}p-Fh_zq,\qquad
 B'=(B+C)/b,\quad C'=F(B+C)/b
$$
得到根外的一阶守恒式
$$
                 \partial_{\bar z}(Bp)+\partial_z(Cq)=0 .
$$
在重数 $m$ 的根处 $p=O(|z-p_i|^m)$，$\mathfrak E(V)$ 局部有限。无穷远处 $V,\nabla V$ 至多以任意小正指数增长，由尾界和 $b$ 下界即可得到，而 $B,C=O(h^2)$，故全平面积分有限。$V$ 可在远处截断，截断使能量收敛且保留所有根处数据。

对守恒式在挖去小盘的区域与 $\bar W$ 分部。$Cq$ 至多对数增长，$Bp=(1-F h/b)(\eta-h_zV)$，其中 $Fh/b$ 乘右端括号后趋零。在每个根的正向小圆积分时，$-v/P$ 乘 $\bar W$ 的贡献恰由上面 $T_v$ 的留数给出，因为 Taylor 展开的每个含 $\bar z-\bar p_i$ 的非纯项在筛出相应角频率后仍有严格正的小半径幂。$-h_z V$ 的贡献为 $m_iV(p_i)\bar W(p_i)$。内界方向给负号，$\partial_{\bar z}$ 的留数因子为 $\pi$。故
$$
 \mathfrak E(V,W)+\pi\sum_i m_i V(p_i)\bar W(p_i)=-\pi T_v(W),
$$
其中 $\mathfrak E(V,W)$ 表示首变量线性的极化。其次在根外
$\partial_{\bar z}(\bar g\eta)=F|\eta|^2+|g|^2/4$。按相同小圆公式，该等式积分为 $-\pi T_v(g)=-\pi T_v(V)$，最后用 $g=bV$ 且 $b-1$ 在根处的相应低阶导数全零。第一式取 $W=V$（通过截断）即得 (PC18) 首行，平方配方给第二行，在有限能量完备化中极值函数为 $-V$，在紧支测试类中其截断给出极大化序列。若重根整体移动，$T_v(W)=\sum m_i v_i\bar W(p_i)$，再次配方得 (PC19)。


**对 $\mathcal H=\int b^2/8$ 的直接应用。** 在整个系数空间包括碰撞点有
$$
 \begin{aligned}
  8\mathcal H_w&=\int b^2 p,\\
  8\mathcal H_{w\bar w}
       &=2\int bF Z-\int b^2\big((2/F-1)|p|^2+|q|^2\big),\\
 -\tfrac52\mathfrak E(V)
       &\le 8\mathcal H_{w\bar w}\le 2\mathsf A(v,v).
 \end{aligned}                                                       \tag{PC20}
$$
后一行两端均仅平移取等。因而在有根速度时下界还可将 $\mathfrak E(V)$ 换成 (PC19) 的度量差，在分裂方向也总能换成 $\mathsf g(v,v)$。

确有 $b_w=(bV)_z$，故首式由分部得出。再用
$$
        V_{\bar w}-\bar V V_{\bar z}=4Z_{\bar z}/b
$$
（对 $b V=4U_{w\bar z}$ 求 $\bar w$ 导数即得）。微分首式，把 $(b^2)_{\bar z}\bar V p$ 分部，得
$$
 8\mathcal H_{w\bar w}=\int b^2\left(|p|^2+|q|^2+
                        \partial_z(4Z_{\bar z}/b)\right)
        =\int b^2(|p|^2+|q|^2)+2\int(\Delta b)Z .
$$
由 $\Delta b=Fb-Lb$ 和 (PC5)，
$LZ=b(|p|^2+|q|^2)+b^2|p|^2/F$，遂得第二式。所有分部可用外圆截断，指数尾支配仅由 $V$ 及其有限阶导数带来的任意小指数增长，根处的 $|p|^2/F$ 由 (PC5) 中消去极点后的表达式解释。

最后 $b^2\le2C$，且 $b^2(2/F-1)\le(5/2)B$。为证后者，注意
$$
 \frac{FB}{b^2}=\sum_{j=2}^\infty\frac{b^{j-2}}{j(j-1)} .
$$
截到 $j=6$ 后乘 $5/2$ 再减 $1+b$ 得
$b^4/12+b^3/8+5b^2/24-7b/12+1/4$。此凸多项式在 $b=7/10$ 的切线为 $199/30000+77(b-7/10)/12000$，整段上为正。因此有第三式。非平移时 $Z>0$，故两端严格。特别地，$\frac52\mathcal K+8\mathcal H$ 与 $2\mathcal K-8\mathcal H$ 皆为全模空间严格多重次调和函数。

(PC20) 的伸缩方向给出了原势沿相似伸缩的二阶导数的两项相反贡献。既未证明 $\mathcal H$ 在所有距离严格单调，也未排除中间尺度的非平移临界点。上述严格正性、测地线定理及相对度量单调性均不依赖这一未决符号。


##### 给定起点的无穷远边界问题

散射定理还可控制所有最短线及距离函数的无穷远极限。记
$$
  o=\{0,\ldots,0\},\qquad
  R(q)=\sqrt\pi\,\mathbf d(o,q),\qquad
  \Sigma=\{q:R(q)=1\}.
$$
这里尺度作用在根上。以下结论中的球面取平坦商的拓扑，即重数不另作标号。

**速度映射及最短线。** 对任意固定起点 $x$，将初速度送至 (PC14) 的 $q_\infty$，得到连续、满且适当的映射
$$
         T_x\mathcal M_n\ \longrightarrow\ \mathbb C^n/\mathfrak S_n
                        \simeq\mathbb C^n .                            \tag{PC21}
$$
右侧最后的识别用首一系数。按系数定向，此映射的拓扑度为一。每个 $v\in\Sigma$ 都能由一条从 $x$ 出发的单位速全程最短射线实现。另一方面，在整个实时间轴上每一段都最短的测地线恰为整体平移。

确对 $\gamma_u(0)=x,\dot\gamma_u(0)=u$，由 (PC14) 和 (PC10a)，
$$
 \sqrt\pi\,\mathbf d(\delta_{1/T}\gamma_u(T),q_\infty)
      \le \frac{\sqrt{\mathcal K(x)-6\pi n}+2\sqrt{4\pi n+2\pi n^2}}{T}.
$$
此界对初速度一致。于是速度映射连续，且 $R(q_\infty)=|u|$，因而适当。每个有限 $T>0$ 的映射 $u\mapsto\delta_{1/T}\gamma_u(T)$ 度为一。只需说明 $\exp_x$ 度为一，因前后复合的正标量乘法或加权正伸缩保持定向。先在全局系数图中用固定线段把基点从 $x$ 连到 $o$ 并识别切向量。由 (PC7)，
$$
 \mathcal K(\exp_{x'}u)\ \ge
     \mathcal K(x')-2|D(x')|\,|u|+|u|^2.
$$
这里范数取在 $x'$，在紧线段上一致等价于系数范数，故该同伦适当。于 $o$ 有 $D(o)=0$，所以 $\exp_o(w)=o$ 必有 $w=0$。再用系数图中 $u\mapsto t^{-1}\exp_o(tu)$，$0< t\le1$，连接到 $t=0$ 的恒等映射。若同伦像有界，则 $\exp_o(tu)=O(t)$。上述下界控制 $tu$，若 $t\to0$，则 $tu$ 每个极限均为零，因而局部逆给 $|u|$ 有界。这就证出适当性及所称拓扑度。最后在固定初速度单位球面上，有限 $T$ 的映射在 $T$ 大时一致趋向 $\Sigma$ 上的速度映射，故在系数图中可直线同伦而不穿过原点。一致端点界另保证 $T$ 充分大时，有限 $T$ 的映射在单位球外没有原点的逆像。于是速度映射也度为一。

给定 $v\in\Sigma$，从 $x$ 至 $\delta_T v$ 取参数区间为 $[0,T]$ 的最短线，速度范数由 (PC10a) 趋一。取收敛初速度子列，极限测地线每个有限段最短，且由一致端点界和速度映射连续性，其未来速度为 $v$。反之，若单位速测地线全实轴都最短，在 $\pm T$ 取端点后除以 $T$，得平坦商中两个单位方向的距离为二。展开为有标号向量，则每个置换的匹配距离均达到三角不等式上界二。由等号条件，两个向量在任意置换下都必须互为相反数，故每个向量的所有分量相同。由 (PC12) 单速度组结论，该线是整体平移。反向由等距直积显然。


###### 距离函数边界

对逃向无穷的点 $q$，将距离函数减去在 $o$ 的值，取局部一致收敛的拓扑。则全部极限由 $\Sigma$ 一一连续参数化。精确地，若 $R(q_j)\to\infty$，则
$$
 \delta_{1/R(q_j)}q_j\to v\quad\Longleftrightarrow\quad
 d(\,\cdot\,,q_j)-d(o,q_j)\ \longrightarrow\ \mathcal B_v ,
                                                                         \tag{PC22}
$$
其中
$$
 \mathcal B_v(x)=\lim_{T\to\infty}
          \big(d(x,\delta_T v)-d(o,\delta_T v)\big) .
$$
每个边界点都是最短射线的归一化 Busemann 函数，且取决于未来速度，和组内形状及截距无关。

**证明。** 先由 (PC10) 有 $d(\delta_S v,\delta_T v)\le |T-S|$，所以 $d(x,\delta_T v)-T$ 随 $T$ 非增，且由 (PC10a) 有下界。对 $x$ 的一致 Lipschitz 性给出局部一致极限。

关键是两个基点的距离差在远处的局部 Lipschitz 常数随半径衰减。取 $x$ 在固定紧集中，令 $r=d(x,q)$。对任何由 $x$ 抵达 $q$ 的单位速最短线，(PC13) 给端点单位速度 $u$ 的界
$$
                |u-D(q)/r|\le \sqrt{\mathcal K(x)-6\pi n}/r .
$$
由 (PC8)、(PC10a) 及 (PC4) 知 $r=R(q)+O(1)$，$|D(q)|=O(1+R(q))$。故对基点 $x,o$ 的任意这两种端速度，它们的差都是 $O(1/R(q))$。沿一条远离基点的弧长曲线，距离函数绝对连续。在其与曲线均可导的时刻，由最短线端点第一变分，上导数至多为任一最短线的端速度与曲线速度之积。反向取同一最短线得反向界，故可导时就是等式。这给出
$$
 \left|\frac{d}{ds}\left(d(x,q(s))-d(o,q(s))\right)\right|
                  \le C/R(q(s)) \quad\text{几乎处处}.
$$
该论证允许终点属于割迹。

若左侧方向收敛，将 $q_j$ 以最短线连至 $\delta_{R(q_j)}v$。由 (PC10) 线长为 $o(R(q_j))$，全线 $R$ 与 $R(q_j)$ 同阶，积分即得 (PC22) 的正向结论。对两个单位方向 $v,w$，同法在半径 $T$ 连线，若 $\sqrt\pi\,\mathbf d(v,w)<1/3$，线长至多为 $T\sqrt\pi\,\mathbf d(v,w)$，全线 $R\ge T/2$（$T$ 大时）。这也证明边界参数的连续性。

要区分两个方向，将 $x=\delta_S w$ 代入，并先令 $T\to\infty$。由 (PC10a) 对有标号展开的平坦商计算，有
$$
 \mathcal B_v(\delta_S w)
     =-S\max_{\pi_0\in\mathfrak S_n}
               \left(\pi\sum_{i=1}^n v_i\cdot w_{\pi_0(i)}\right)+O_n(1).
$$
确平坦距离是相应各 $\sqrt{T^2+S^2-2ST\langle v,\pi_0 w\rangle}$ 的最小值，此处内积已含因子 $\pi$，减 $T$ 取极限即得。最大内积等于一当且仅当方向相同。再令 $S\to\infty$ 即得单射。由 $\Sigma$ 紧性得到 (PC22) 反向结论及同胚。最后，每个方向由 (PC21) 的最短射线实现，将该射线上的点作 $q_j$ 即得 Busemann 描述。

#### 伸缩速度的加权符号和临界慢势

##### 一　径向权的分部公式

以下采用 (PC1)–(PC7) 的无量纲表示，在所考察的物理点组上取 $\lambda=1$。$F=1-b$，点源按正整数计重。用正向伸长的输运速度
$$
   U_0=z+2Q,\qquad Q=c_x/b+\mathrm i c_y/b,\qquad
   p=\partial_z U_0,\quad q=\partial_{\bar z}U_0 .
$$
这里 $Q$ 为向量的复数写法。$U_0$ 是 (PC5) 中取伸缩方向时的 $-V$，故 $p,q$ 与 (PC20) 所用导数同时反号。特别有
$$
 \begin{gathered}
 \Re p=1+\operatorname{div} Q,\qquad
  (U_0-z)h_z=c-\frac{b}{F}p,\qquad
   b\,\partial_{\bar z}p=-h_{\bar z}p-Fh_z q,\\
        \frac d{dt}\int \lambda b^2\bigg|_{t=0}
                       =\int b^2\Re p .                               \tag{PW1}
 \end{gathered}
$$
末式中 $t$ 取 (PC1) 的正向收缩，来自 $\partial_t(\lambda b)=\operatorname{div}(\lambda b Q)$。两个复数公式也可直接用 $Q=2c_{\bar z}/b$ 及 $\Delta c=Fc-b$ 微分。对第二个，从 $bp=Fc-2FQ h_z$ 求 $\bar z$ 导数，注意 $h_{z\bar z}=b/4$ 和 $2 c_{\bar z}=bQ$ 即得。

设 $\alpha,\beta$ 是 $0< b<1$ 上一阶连续可微的实函数，且 $b\beta_b=\alpha+\beta$。令
$$
     K=F\alpha_b-\frac{\alpha+\beta}{b}.
$$
则
$$
 \int(\alpha-cK)\Re p
       =\int\left[\left(\alpha-\frac{bK}{F}\right)|p|^2+
                                                    \beta|q|^2\right]. \tag{PW2}
$$
此处先假定 $\alpha,\beta$ 在 $b=1$ 附近有界且一阶导数有界，在 $0$ 端函数及乘 $b$ 的一阶导数为 $O(b^{1+\epsilon})$，$\epsilon>0$。


确因 $q_z=p_{\bar z}$，
$$
       \partial_{\bar z}(\alpha p)+\partial_z(\beta q)=K h_{\bar z}p .
$$
与 $\overline{U_0-z}$ 相乘，分部并取实部得 (PW2)。在点源处 $p=O(|z-z_i|^{2m_i-1})$，$|p|^2/F$ 可积，$q$ 光滑，内圆界趋零。无穷远由 (PC1)–(PC2) 的尾及下界，$U_0,p,q$ 至多作任意小正指数增长，分部合法。

取 $1<\nu\le2$，
$$
   \alpha=b^\nu,\quad \beta=b^\nu/(\nu-1),\quad
       D_\nu=-K=\nu b^{\nu-1}\left(\frac1{\nu-1}-F\right)\ge0 .
$$
于是
$$
 \int (b^\nu+cD_\nu)\Re p
   =\int\left[\left(b^\nu+\frac{bD_\nu}{F}\right)|p|^2
                                  +\frac{b^\nu}{\nu-1}|q|^2\right].   \tag{PW3}
$$
两边严格正，除非只有一个不同的源点。确取等给 $U_0$ 常值，(PC1) 中的 $M$ 恒零，从 $\nabla c=bQ$ 和径向 $Q$ 得 $b$ 绕同一点径向，故所有源重合。反之直接验证。尤其
$$
     \int b^2(1+2c)\Re p
               =\int b^2\big((2/F-1)|p|^2+|q|^2\big).               \tag{PW4}
$$
它在 (PC20) 中恰与 $2\int bF Y$ 竞争。由于 $c$ 不是常量，(PW4) 尚未给出 (PW1) 末式的单独符号。


##### 二　三变量的消权判据

在射线导数外保留两个局部变量
$$
    r=|Q|^2,\qquad c=h_t,\qquad
    T=Fc\,\partial_b+br\,\partial_c-r\,\partial_r .
$$
下式给出 (PW1) 符号的一个**充分条件**。它要求在实际三元组 $(b,c,r)$ 覆盖的区域上验证系数条件。设 $\alpha,\beta$ 是这三变量的光滑实函数，满足
$$
      T\alpha=\alpha+\frac cb(\alpha+\beta)-b^2,\qquad
      T\beta=\frac{Fc}b(\alpha+\beta).                                \tag{PW5}
$$
并令
$$
 \begin{split}
 A_0&=\alpha+\frac{\alpha+\beta}{F}-b\alpha_b+r\alpha_r,\qquad
 B_0=\beta+r\beta_r,\\
 C_0&=r\alpha_r+\alpha+\beta-b\beta_b+r\beta_r .
 \end{split}
$$
若分部边界项为零，下面各项可积，即有
$$
 \int b^2\Re p=\int\left\{ A_0 |p|^2+B_0 |q|^2+
                 C_0\Re\left(\frac{\bar Q}{Q}\,p q\right)\right\}.   \tag{PW6}
$$
非根处若 $Q=0$，右侧按连续延拓解释。若 $A_0,B_0>0$ 且 $4A_0 B_0>C_0^2$，得到多源时所需的严格正号。分部所需边界条件例如在根旁系数有界，外部系数指数衰减，同时所有展开项可积。


为核查，写 $\zeta=\bar Q/Q$。用 (PW1) 以及
$$
  2c_{\bar z}=bQ,\qquad
  2r_{\bar z}=\bar Q q+Q(\bar p-1)
$$
展开与 (PW2) 相同的分部。在右侧的二次项之外，$p$ 的实部系数为
$T\alpha-c(\alpha+\beta)/b$，$\Re(\zeta q)$ 的系数为 $T\beta-Fc(\alpha+\beta)/b$，分别来自 $\alpha_{\bar z}$ 和 $\beta_z$ 连同 $p_{\bar z}=q_z$。故 (PW5) 恰给 (PW6)。在非根处 $r=0$ 且 $c>0$ 时，(PW5) 第二式给 $b\beta_b=\alpha+\beta$，故 $C_0=0$。这也直接由未除以 $Q$ 的分部得到。若零速点同时为根，只要求所用乘积在根外定义并可积，有限个根上的取值不影响积分。

沿 $T$ 的积分曲线可取 $r$ 为自变量，$r>0$ 时有
$$
        c_r=-b,\quad h_r=-c/r,\quad b_r=-Fc/r .
$$
写 $A=\alpha/b,\ B=\beta/b$。由 $T b=Fc$，有 $TA=(1+c)A+(c/b)B-b$，$TB=FcA/b$。仅就满足上述条件且 $r>0$ 的特征曲线而言，(PW5) 在曲线上的限制等价于
$$
    (rA)_r=b-cA-\frac{c}{b}B,\qquad
    B_r=-\frac{Fc}{rb} A,\qquad
    -\left(\frac{r^2 b}{c} B_r\right)_r+\frac{Fc}b B=bF .               \tag{PW7}
$$
将第一式乘 $F$ 并用 $F_r=Fc/r$，可将左边合并为 $(FrA)_r$。最后的二阶式配合第二式可恢复前两式。虽然该一维算子的零阶项为正，(PW6) 中的系数还含有**横跨**不同积分曲线的导数，故不能单凭一维解为正便宣布消权成功。

#### 共线点源的横向二阶变分与磁通投影序

以下把 (PC1) 的源点限制在实轴，记作 $a_i$，允许任意正整数重数 $m_i$，取 $\lambda=1$。坐标为 $(x,y)$，$h,b,F,c$ 如 (PC1)。令第 $i$ 点沿虚轴移到 $a_i+\mathrm i s v_i$，$v_i\in\mathbb R$，保持其重数，写所得场为 $h^{(s)}$。本节先求这个横向变分的实 Hessian，再取 $v_i=a_i$ 处理伸缩。最后说明为何四次慢势不能在此直接套用单符号比较。

##### 四维正系统

对 $y$ 的偶函数，用同一字母表示在 $\mathbb R\times\mathbb R^3$ 上以 $|Y|$ 代替 $|y|$ 的延拓，记
$$
 L_2=-\partial_x^2-\partial_y^2+F,\qquad
 L_4=-\partial_x^2-\partial_y^2-\frac2y\partial_y+F .
$$
后一个作用在上述四维函数上。于是 $L_2(yf)=yL_4 f$。令
$$
 L_4\gamma_i=8\pi^2m_i\delta_{(a_i,0)},\qquad
 \gamma=\sum_i\gamma_i,\qquad
 T=\frac{\sum_i v_i\gamma_i}{\gamma}.
$$
点源解在无穷远趋零，且严格正。有
$$
           -h_y=y\gamma,\qquad
           \dot h:=\partial_s h^{(s)}|_0=y\gamma T .                 \tag{XT1}
$$
确两个左侧场均为 $y$ 的奇函数，在根外属于 $L_2$ 的核。除以 $y$ 后，第 $i$ 点的奇项分别为 $2m_i/r_i^2$ 及 $2m_i v_i/r_i^2$，其中 $r_i^2=(x-a_i)^2+y^2$。对数奇项以外为光滑函数，奇函数除以 $y$ 后光滑偶延拓。四维 $-\Delta(r_i^{-2})=4\pi^2\delta_{(a_i,0)}$，故由唯一性得 (XT1)。

这里 $F$ 光滑，趋一，$L_4$ 有正谱隙，可由大球外的正下界及球内带一圈外部控制的 Poincaré 不等式得到。$\gamma_i$ 可扣除截断奇项后求解，因 $F/r_i^2$ 在对应根处光滑。正性由最大值原理，$\gamma_i$ 及其各固定阶导数在远处有任意小于一的指数衰减率。在根旁 $T-v_i=r_i^2 f_i$，其中 $f_i$ 光滑，故 $\gamma|\nabla T|^2$ 与 $F\gamma$ 光滑。远处的 $T$ 及各固定阶导数有界，由 $\gamma>0$ 的局部 Harnack 不等式、$\gamma_i\le\gamma$ 与内估计即得。

定义 $E,D$ 为趋零解
$$
 \begin{split}
       L_4 E &= 2\gamma|\nabla T|^2+2D,\\
       L_4 D &= F\gamma E .
 \end{split}                                                        \tag{XT2}
$$
则解存在唯一。$v_i$ 不全相同时 $E,D$ 处处严格正，否则二者恒零。为证这一点，令 $R=L_4^{-1}$ 表示有界右端的有界解算子。它保持正性。对指数衰减右端先用谱隙，再作外域比较即可。对一般有界右端可用 $R1=1+R b$ 控制大球零边界解取极限。唯一性可对有界齐次解乘以缓慢指数衰减权，利用正谱隙吸收权的导数。令
$$
            A=2(1+c),\qquad C=-2c_y/y .
$$
由 (PC2) 和 (XT1)，
$$
              L_4 A=2+2C,\qquad L_4 C=F\gamma A.
$$
从而 $C>0$，并有
$$
       2R^2(F\gamma A)=A-2R1\le A-2 .
$$
因 $2\le A\le 2(1+n)$，算子 $f\mapsto2R^2(F\gamma f)$ 在范数 $\sup |f|/A$ 下的范数至多 $n/(1+n)$。由正项级数解
$E=2R(\gamma|\nabla T|^2)+2R^2(F\gamma E)$，再取 $D=R(F\gamma E)$。若 $v_i$ 不全相同，$T$ 的根值使其非常值，于是两次正逆给严格性。所得场及其导数都指数衰减。

##### 逐条直线的严格变分

对任意 $\Phi\in C^2([0,\infty))$，设 $\Phi(0)=0$，前两阶导数至多多项式增长。每个固定 $x$ 都有
$$
 -\left.\frac{d^2}{ds^2}\right|_{s=0}
      \int_{\mathbb R}\Phi(h^{(s)}(x,y))\,dy
   =\int_{\mathbb R} y^2
          \big[\Phi''(h)\gamma E+\Phi'(h)D\big]\,dy .                \tag{XT3}
$$
因此对严格递增凸函数，每条竖线的二阶变分均严格负，除非所有点作同一平移。此结论允许 $x=a_i$。任意非负横向观测权 $w(x)$ 只要至多多项式增长且在正测度集上严格正，积分后仍有同样严格性。

证明令 $k=y\gamma$，$\ddot h=\partial_s^2 h^{(s)}|_0$，在根外写
$$
 P=-\ddot h-\partial_y(kT^2).
$$
它延拓为光滑函数。确在第 $i$ 根旁 $\ddot h$ 的奇项是 $v_i^2$ 乘对数奇项的 $yy$ 导数，而 $k(T^2-v_i^2)$ 光滑。由 $L_2\ddot h=F\dot h^2$、$L_2(kT^2)=-2k|\nabla T|^2$ 及 $F_y=Fk$，得
$$
                  L_2 P=2\partial_y(k|\nabla T|^2).
$$
另一方面
$$
 L_2\partial_y(yE)=\partial_y(yL_4E)-F_y y E,\qquad
 L_2(y^2D)=y^2L_4D-2\partial_y(yD) .
$$
故由 (XT2) 和衰减解唯一性，
$$
                    P=\partial_y(yE)+y^2D .                          \tag{XT4}
$$
当 $x$ 不经过根时，直接微分积分，用 $\dot h=kT$、$h_y=-k$ 分部，左侧化为 $\int\Phi'(h)P\,dy$。再用 (XT4) 即得 (XT3)。若 $x$ 靠近 $a_i$，先在整条竖线上换元 $y\mapsto y+s v_i$，使唯一可能的对数奇项不动。对光滑余项微分，局部由 $C(1+|\log|y||)^N$ 控制，远处用指数尾。因此左侧连续延至 $x=a_i$。右侧有 $y^2\gamma$ 局部有界，同样连续。

##### 伸缩的点态不等式和投影磁通

以下取 $v_i=a_i$。由匀速转动的一阶变分，
$$
     y\gamma T=y h_x-x h_y,\qquad X=(x-T,y),\qquad
                      \nabla h=-\gamma X .
$$
于是 (XT2) 有显式表示
$$
      E=2c-|\nabla h|^2/\gamma,\qquad D=-2c_y/y-b .                   \tag{XT5}
$$
确 $L_4(\gamma T)=L_4\gamma=0$ 在根外成立，用
$X\cdot\nabla\gamma=-b-(2-T_x)\gamma$，展开得
$$
 L_4(\gamma |X|^2)
    =-4X\cdot\nabla\gamma
       -2\gamma(4-2T_x+|\nabla T|^2)
    =4b-2\gamma|\nabla T|^2 .
$$
$\gamma |X|^2$ 光滑延至根，因为 $T-a_i=r_i^2 f_i$。又 $L_4 b=F|\nabla h|^2+2F\gamma$，代入即满足 (XT2) 且衰减。由唯一性得 (XT5)。

若有至少两个不同点，得到 $2c>|\nabla h|^2/\gamma$ 和 $-2c_y/y>b$ 两个处处严格的不等式，根和轴上取连续延拓值。特别地，(PW1) 的伸长输运速度满足
$$
                  b(U_0)_y=-yD                                      \tag{XT6}
$$
（此处下标表示向量的第二分量）。当所有根沿实轴按 $e^\tau$ 放大，物理磁通 $b_\tau$ 满足 $\partial_\tau b_\tau+\operatorname{div}(b_\tau U_0)=0$，因为 $\partial_\tau h=-2c-(x,y)\cdot\nabla h$。故每个 $R_0>0$ 上
$$
 \left.\frac d{d\tau}\right|_{0}
       \int_{|y|< R_0} b_\tau\,dx\,dy
                =2R_0\int_{\mathbb R}D(x,R_0)\,dx>0 .                \tag{XT7}
$$
这给出到点列所在直线的绝对距离 $|y|$ 在磁通测度下的随机序，对带符号投影所比较的是对称区间质量。任意正宽度的中心条带内，磁通随点列放大严格增加。反向收缩时严格减少。两端的极限分别为各孤立 $m_i$ 重径向场的条带磁通之和及 $n$ 重径向场的条带磁通，由 (PC3) 所用分簇与聚合即得。

又因 $a_i+\mathrm i s a_i$ 相当于统一旋转与倍率 $\sqrt{1+s^2}$，对全平面无权积分，(XT3) 的左边等于沿 (PC1) 收缩的两倍一阶导数。特别地，在 (XT3) 的正则与增长条件下，任何严格递增凸 $\Phi(h)$ 的积分沿共线多源的相似收缩严格递增。

##### 四次慢势的两种表示及一项符号障碍

仍取 $v_i=a_i$，令 $A_*=L_2^{-1}(Fb)$，$V_*=-\partial_y A_*/y$。延拓到四维有
$$
         L_4 A_*=Fb+2V_*,\qquad
         L_4 V_*=F\gamma(2F-1+A_*) .
$$
令 $I'$ 表示 (PW1) 末式，则
$$
 \begin{aligned}
 I' &=\int_{\mathbb R^2} y^2 F
             \big[(2F-1)\gamma E+b D\big]\\
    &= 2\int_{\mathbb R^2}y^2\gamma |\nabla T|^2 V_*\\
    &= \sum_{i< j}(a_i-a_j)^2
         \int_{\mathbb R^2} y^2 F(2F-1+A_*)\gamma_i\gamma_j .
 \end{aligned}                                                     \tag{XT8}
$$
首行由 (XT3) 取 $\Phi(h)=b^2$。第二行用 $L_4$ 在 $y^2\,dx\,dy$ 下对称、(XT2) 和上述伴随式。最后令 $S=\sum_i a_i^2\gamma_i-\gamma T^2$，则 $S$ 在根旁光滑，$L_4S=2\gamma|\nabla T|^2$，且 $\gamma S=\sum_{i< j}(a_i-a_j)^2\gamma_i\gamma_j$。再一次分部即得。

**中点处的反号。** 两个单位根 $\pm a$ 充分接近而不重合时，$V_*(0,0)<0$。故不能用 $V_*\ge0$ 证明 (XT8) 的严格正号，即便只考虑两个单位根。

确以 $z^2-u$ 为多项式，取实参数 $u=a^2$，把相应伴随解记为 $A_u$。由系数光滑性及 $L_2$ 的可逆性，$A_u$ 在原点附近关于 $u$ 光滑依赖。重合场上用 (OC1) 的 $m=l=2$，记其径向函数为 $h_2$，则
$$
 \left.\partial_u h\right|_{0}=2 h_2(r)\cos(2\theta),\qquad
 \left.\partial_u A_u\right|_{0}=g(r)\cos(2\theta),
$$
$$
    -g''-g'/r+(4/r^2+F)g
                      =2F(2F-1+A_0)h_2 .
$$
其中 $A_0$ 是 (OC1) 中伴随场的一半。$g(r)=d r^2+O(r^4)$，$h_2(r)=r^{-2}+O(r^2)$。将末式乘 $r h_2$，减去 $h_2$ 的齐次方程乘 $rg$，在正半轴积分得
$$
       4d=2\int_0^\infty r F(2F-1+A_0)h_2^2\,dr<0 .
$$
严格性由 (OC1) 的分裂方向负定性。因径向 $A_0$ 在原点满足 $\Delta A_0=0$，故
$V_*(0,0)=-\partial_{yy} A_u(0,0)=2d a^2+O(a^4)<0$。另一方面 $A_u(0,0)>0$ 而 $A_u(0,y)\to0$，所以同一条竖线也有 $V_*>0$ 的区域。(XT8) 仍需加权积分的比较，以上结果未给出原四次慢势在所有距离的符号。

##### 任意点组的单轴收缩与凸观测序

下面给出一个不要求共线的加强。这里 $a_i,d_i$ 为任意点组的实部、虚部，固定 $a_i$，只给虚部指定速度 $-\omega(d_i)$，其中 $\omega$ 非减。只用各不同高度上的有限个值，同高度给相同速度。以下用保持单调的连续分段线性插值，在两端作线性延拓。特别地，$\omega(y)=y$ 对应 $d_i\mapsto e^{-\tau}d_i$。保持物理方程质量为一，令 $h$ 为当前的物理解，$\sigma$ 为在 $\tau=0$ 沿所给速度的导数。对每个不经过根的竖线 $x$ 及任意有限区间 $I=(u,v)$，有
$$
        \int_u^v \sigma(x,y)\,dy
             \ \ge\ \omega\left(\frac{u+v}{2}\right)\big[h(x,v)-h(x,u)\big].             \tag{XT9}
$$
只要所给速度不全相同，所有这些不等式同时严格。因而在 (XT3) 的正则与增长条件下，若 $\Phi$ 严格递增且凸，则
$$
        \left.\frac d{d\tau}\right|_{0}
              \int_{\mathbb R}\Phi(h_\tau(x,y))\,dy>0                 \tag{XT10}
$$
对每条这样的竖线成立，$h_\tau$ 表示单轴收缩后的物理解。特别地，对任意不全重合的点组，$\int_{\mathbb R^2}\Phi(h)$ 沿 (PC1) 的相似收缩严格递增。这包括任意轴向的单独压缩和逐轴合成的比较，对于等倍率单轴收缩，严格性只要求该轴上的投影不全相同。

**区间比较的两种保持性。** 对一维非负光滑趋零函数 $f$ 和可积函数 $w$，称它们满足区间不等式，若 (XT9) 的 $h,\sigma$ 换为 $f,w$ 后对所有有限区间成立。这里所用的 $f$ 在每条无根竖线上有界且导数可积。

第一，若 $G(0)=0$，$G$ 二阶光滑、递增、凸，则 $G(f),G'(f)w$ 满足同一不等式。只需验证 $G(f)=(f-t)_+$ 和相应的 $\mathbf 1_{f>t}w$，再对 $G''(t)\,dt$ 积分并加回非负线性部分。把 $I\cap\{f>t\}$ 拆成开区间。在内部分量上两端等高，对应的 $w$ 积分非负。仅触到 $v$ 的分量中点不小于 $I$ 的中点，故其中点的 $\omega$ 值也不小，乘非负的 $f(v)-t$ 给出所需下界。仅触到 $u$ 的分量中点不大于 $I$ 的中点，对应的 $\omega$ 值也不大，乘非正的 $t-f(u)$ 也给出所需下界。两端均触到时直接用原式。对可数分量可用 $w$ 的可积性求和。

第二，若 $K$ 是一维非负、偶、径向递减的可积光滑核，则 $K*f,K*w$ 也满足区间不等式。令 $m=(u+v)/2$，测试函数 $W(z)=\int_I K(y-z)\,dy$ 关于 $m$ 对称且从中点向外递减。把 $W$ 按水平集写成一族中点均为 $m$ 的区间指示函数的正叠加，即得
$$
 \int_I K*w=\int Ww\ge \omega(m)\int W f'
                    =\omega(m)\big[(K*f)(v)-(K*f)(u)\big].
$$
对平面正的径向递减核逐条竖线作此计算，再对横坐标积分，结论保持。下文用到的基本解只在原点奇异，可忽略横坐标相同的零测度切片，积分的绝对收敛由原点对数奇性及各场的局部界得到。

**应用到点源方程。** 设 $J(z)=K_0(|z|)/(2\pi)$ 为 $-\Delta+1$ 的正基本解，其总积分为一。记 $h_{\rm lin}=4\pi\sum_i m_i J(x-a_i,y-d_i)$，$\sigma_{\rm lin}$ 为其单轴收缩导数。则
$$
 h=h_{\rm lin}+J*(h-b),\qquad
 \sigma=\sigma_{\rm lin}+J*(b\sigma).                                 \tag{XT11}
$$
第一对 $h_{\rm lin},\sigma_{\rm lin}$ 满足 (XT9)。确第 $i$ 点在不等式左边减右边的贡献是
$$
 4\pi m_i(\omega(d_i)-\omega(m))
       \big[J(x-a_i,v-d_i)-J(x-a_i,u-d_i)\big]\ge0,
$$
由径向严格递减，仅 $\omega(d_i)=\omega(m)$ 时取等。保持真实的 $h$ 不变，从 $w_0=\partial_y(\omega(y)h)$ 开始迭代
$$
                    w_{j+1}=\sigma_{\rm lin}+J*(b w_j).
$$
$h,w_0$ 满足区间不等式，因为余量等于 $(\omega(v)-\omega(m))h(x,v)+(\omega(m)-\omega(u))h(x,u)\ge0$。若 $h,w_j$ 满足该式，取 $G(h)=h-b$，正有 $G'=b,G''=F$，故两种保持性及 (XT11) 给出 $h,w_{j+1}$ 的区间不等式，余量至少是线性部分的显式余量。

根旁 $w_0,\sigma$ 至多有一阶极点和对数项，远处指数衰减。因此 $w_1-\sigma=J*(b(w_0-\sigma))$ 有界，可用 $J\in L^3$ 和 $w_0-\sigma\in L^{3/2}$。又
$\|J*b\|_\infty<1$，因为 $b<1$ 几乎处处，卷积连续且趋零。故 $w_j-\sigma$ 从第一步起在一致范数几何趋零。这就证明了 (XT9) 和严格性。

**严格性与全平面积分。** 当 $\omega(d_i)$ 不全相同，对 $0< t<\sup_y h(x,y)$，$\{h(x,\cdot)>t\}$ 的每个区间分量两端等高。故 (XT9) 给
$$
                   \int_{\{h(x,\cdot)>t\}}\sigma(x,y)\,dy>0 .
$$
把 $F(t)=e^{-t}$ 作权积分，即得 $\int b\sigma\,dy>0$。而 $\int\sigma_{\rm lin}\,dy=0$。由 (XT11) 第二式沿 $y$ 积分，用横向严格正卷积核 $\int J(x,y)\,dy$，得 $\int\sigma\,dy>0$。最后将 $\Phi'(h)$ 按 $\Phi'(0)$ 和 $\Phi''(t)$ 分层，严格递增性保证两种正贡献至少有一种非零，得到 (XT10)。若 $\omega(d_i)$ 全相同，所给速度只是整体平移，竖线积分不变。

全平面上 $\Phi'(h)\sigma$ 也可积，根旁至多是对数幂乘一阶极点。微分与积分交换可将根旁的积分用随各根平移的小盘截断函数分开，使奇项固定后再分部，内圆边界由半径乘对数幂趋零。因 (PC1) 的相似收缩速度恰为两个正交单轴收缩速度之和的一半，且至少一个投影不全相同，得到一般点组的结论。有限收缩的比较沿路径积分即可。特别地，在任意与点组不交的水平分割线两边分别取常速度的情形，只要两边非空且彼此靠近，则每条无根竖线上的凸观测均严格增加。旋转坐标后，分割线方向任意，位移沿分割线法向。此处的凸性针对 $h$ 本身，$\Phi(h)=(1-e^{-h})^2$ 在 $h>\log 2$ 时二阶导数为负，因而原慢势仍超出此结论。

###### 垂直于收缩方向的凸序与割线力

仍取 (XT9) 的任意点组与非恒定速度。令 $b_\tau=1-e^{-h_\tau}$。对于至多多项式增长的任意非仿射凸函数 $q(x)$，有
$$
 \left.\frac d{d\tau}\right|_0\int_{\mathbb R^2}q(x)b_\tau(x,y)\,dx\,dy
        =\int_{\mathbb R} \left(\int_{\mathbb R}\sigma(x,y)\,dy\right)
                        q''(dx)>0 .                                  \tag{XT12}
$$
内层积分在过根的垂线上按连续延拓解释，$q''$ 是非负测度。也就是说，收缩一轴时，磁通在正交轴的投影按凸序严格增大，位置的一阶矩和总质量不变。

为处理原子测试，置 $M_\tau(x)=\int h_\tau(x,y)\,dy$。它在全实轴连续，且
$$
 M_\tau(x)=2\pi\sum_i m_i e^{-|x-a_i|}
         +\frac12\int e^{-|x-u|}
                    (h_\tau-b_\tau)(u,v)\,du\,dv .
$$
这是 (XT11) 第一式沿竖线的积分，第一项与 $\tau$ 无关。差的导数 $b_\tau \partial_\tau h_\tau$ 在平面上一阶可积且关于 $\tau$ 在 $L^1$ 中连续，由平移固定对数奇项及一阶极点的局部可积性可知。外域的指数尾还允许小指数权。因此 $M_\tau$ 的导数在全轴连续且指数衰减。由 (XT11) 后对 $\int b\sigma\,dy$ 的严格性及严格正卷积核知该导数在所有点严格正。对平面方程作竖线积分，得 $\int b_\tau(x,y)\,dy=4\pi\sum_i m_i\delta_{a_i}+M_\tau''$，等式按分布理解。用光滑化和外部截断测试 $q$，再对 $\tau$ 微分即得 (XT12)。凸函数的多项式增长使 $q''$ 在增长区间上也至多有多项式质量，故全部极限合法。

最后令 $J_\Phi=\int_{\mathbb R^2}\Phi(h)$，仍用 (XT10) 的凸观测。以 $p_i=(a_i,d_i)$ 为各整体运动的重根，写 $f_i=\nabla_{p_i}J_\Phi$。任取单位向量 $e$，按不同投影值从小到大排列点组 $G_1,\ldots,G_k$。若 $k\ge2$，则
$$
           \sum_{i\in G_1\cup\cdots\cup G_j} f_i\cdot e>0
                   \qquad(1\le j< k).                               \tag{XT13}
$$
确在前 $j$ 组取速度 $e$，其余点速度零，满足 (XT10) 的速度次序。由 $e$ 的任意性，每个凸包顶点沿任意严格支撑方向的外向导数均严格负。故全部这些势的平移约化临界点只有全重合点。这里最后一句对系数空间只在泛函可微处理解，沿整体移动重根的参数则已由上面的积分微分证明。

###### 三点组的逐边严格比较

对三个带固定正整数重数的标号点，允许在比较的端点发生重合。若两个构型 $P,Q$ 满足 $|p_i-p_j|\le |q_i-q_j|$ 对全部点对成立，至少一处严格，则对于 (XT10) 的任一凸观测，
$$
                           J_\Phi(P)>J_\Phi(Q).                       \tag{XT14}
$$
先看非共线三角形。三条平方边长 $\ell_{ij}=|p_i-p_j|^2$ 是模刚体运动的局部光滑坐标。反射不改变积分，故 $J_\Phi$ 是平方边长的单值函数。其梯度满足
$$
                f_i=2\sum_{j\ne i}
                    (\partial_{\ell_{ij}}J_\Phi)(p_i-p_j).
$$
固定边 $ij$，剩余标号为 $k$。取 $e$ 垂直于 $p_i-p_k$，指向 $p_j$ 所在一侧。此时 $f_i\cdot e$ 中的 $ik$ 项消失。要单独提取 $ij$ 的系数，只须证 $f_i\cdot e>0$。因 $p_i,p_k$ 并列，(XT13) 直接给出的是两点之和，以下核对单点的严格性。

固定速度，令 $p_i$ 沿 $e$ 运动而 $p_j,p_k$ 不动。取法向 $e'$ 略向使 $p_i$ 成为唯一最低投影点的一侧偏转，对于相应的速度 $e'$，(XT13) 给 $f_i\cdot e'>0$。在这一极限中，(XT9) 证明中的线性余量不会全部消失。确以 $e'$ 为纵轴，给 $p_i$ 指定 $\omega=-1$，其余两点指定 $\omega=0$，两层间作线性插值，两端常值延拓。极限中对任意中点投影严格高于 $p_i$ 的固定区间，$\omega(m)=0$，来自第 $i$ 点的显式余量严格正。中点投影严格低于 $p_i$ 时，$\omega(m)=-1$，来自第 $j$ 点的显式余量严格正。对不经过根的竖线和固定有限区间，可由场和一阶变分在无根紧集上的连续性取极限。因此每个两端等高的区间都给非负的 $\sigma$ 积分，且中点投影不同于 $p_i$ 时严格正。这里 $\sigma$ 为第 $i$ 点单独沿 $e$ 运动的场变分。

事实上每条无根竖线上的超水平积分均严格正。记并列的最低投影为 $d$。原场在这条线上满足 $h(x,d+r)>h(x,d-r)$ 对每个 $r>0$ 成立。确关于 $y=d$ 反射，线上两根的源抵消，差在上半平面解零边界、非负零阶系数的椭圆方程，右端是第 $j$ 点的正源，故由强最大值原理严格为正。这排除了两端等高的非退化区间中点为 $d$。因此 (XT10) 的分层和卷积论证仍给 $f_i\cdot e>0$。由 $(p_i-p_j)\cdot e<0$ 得 $\partial_{\ell_{ij}}J_\Phi<0$。这对三条边均成立。

最后在两组平方边长之间作线性插值。以第一个点为原点，另外两个向量的 Gram 矩阵也沿线性插值，始终半正定。若开段上正定，则刚证的三个偏导数使积分沿全开段严格递减。否则两个端点矩阵有共同的非零核向量，均为同一秩一半正定矩阵的非负倍数，只需用相似收缩比较。端点连续性由多项式图给出，根附近至多为有限个平移的对数幂之和，局部一致可积，外部有统一指数尾。于是得到 (XT14)。

#### 平面临界涡旋度量的全纯双截曲率

##### 一　定理

本章取通常临界平面及任意正整数度 $n$，模空间 $\mathcal M_n$ 含全部碰撞层，采用 (PC6) 的水平 $L^2$ 度量 $\mathsf g$。以首一多项式系数为复坐标。用 Hermitian 度量分量使实线元写成 $g_{i\bar j}dw_i\,d\bar w_j$。曲率号取
$$
 R(v,\bar v,w,\bar w)
   =\langle[\nabla_v,\nabla_{\bar v}]w,w\rangle ,
$$
即正曲率球面的全纯截曲率为正。$Z_{v\bar w}$ 表示 (PC5) 的 $Z$ 在模方向的极化，首变量线性。$L=-\Delta+F$。则
$$
 \boxed{\quad R(v,\bar v,w,\bar w)
      \ \ge\ \int Z_{v\bar v} L Z_{w\bar w}
               +\int Z_{v\bar w}\, L\overline{Z_{v\bar w}}\ \ge 0 .\quad} \tag{HC1}
$$
当且仅当 $v,w$ 至少有一个是整体平移方向（含零向量）时曲率为零。故平面中心化模空间 $\mathcal M_n^0$ 在 $n\ge2$ 时处处有严格正的全纯双截曲率，包括任意重根处。这不先验决定所有实二平面的截曲率。证明将给出全曲率张量的平方分解；单证明全纯截曲率的符号再作极化，在一般情形不足以推出 (HC1)。

沿用 $U,h,b,F,\phi,A$ 的临界表示。本章 $p,q$ 均恢复 (PC18) 的符号约定。对一个常系数方向 $v$，记
$$
 \begin{gathered}
 \psi=\phi\eta,\quad \eta=h_v,\quad k=2U_{v\bar z},\quad
  G=U_{v\bar v},\quad V=2k/b,\quad p=V_z,\quad q=V_{\bar z},\\
 X_v=(\psi,k),\qquad Z=G-b|V|^2/4 .
 \end{gathered}
$$
向量 $X_v$ 表示物理水平切场的一个固定酉坐标选择，按 (PC6) 有 $\|v\|_{\mathsf g}^2=\int(|\psi|^2+|k|^2)$。所用场和切场都在单一光滑标架中，$\phi=P e^{-U/2}$，对 $\eta$ 的书写只用于根外。


##### 二　两个正交的法向分量

取 $D_z=\partial_z-U_z/2,\ D_{\bar z}=\partial_{\bar z}+U_{\bar z}/2$，则 $D_{\bar z}\phi=0$。在系数方向取同一酉联络
$$
        \nabla^0_v=\partial_v-U_v/2,\qquad
        \nabla^0_{\bar v}=\partial_{\bar v}+U_{\bar v}/2
$$
作用于带荷分量，非带荷分量用普通微分。故 $\nabla^0_v\phi=-\psi,\ \nabla^0_{\bar v}\phi=0$。定义两个空间一阶算子
$$
  \mathcal A f=(\phi f,2\partial_{\bar z}f),\qquad
  \mathcal B(\xi,l)=2D_{\bar z}\xi-\phi l .
$$
伴随均在全平面的复二范数中取。直接有
$$
 \begin{gathered}
 \mathcal A^*(\xi,l)=\bar\phi\xi-2\partial_z l,\qquad
 \mathcal B^* u=(-2D_z u,-\bar\phi u),\\
 \mathcal B\mathcal A=0,\qquad
 \mathcal A^*\mathcal A=L,\qquad
 \mathcal B\mathcal B^*=H=-4D_{\bar z}D_z+F
                         =-4D_zD_{\bar z}+1.                          \tag{HC2}
 \end{gathered}
$$
最后一步用 $[D_z,D_{\bar z}]=b/4$。两正算子均有正隙。共同零空间 $\ker\mathcal A^*\cap\ker\mathcal B$ 正是所有 $X_v$。包含关系来自 (PC5) 前的方程。为核对反向，设 $(\xi,l)$ 为共同零向量。由椭圆性光滑，在每个根的小盘上解 $\partial_{\bar z}f=l/2$，则 $(\xi-\phi f)e^{U/2}$ 全纯，$\xi/\phi$ 的极部至多为该根重数。每个极部由 $-P_v/P$ 唯一插值，共 $n$ 个系数。这是把分母统一为 $P$，在无穷远取零的部分分式。减去 $X_v$ 后便有 $\xi/\phi$ 光滑且在全域平方可积，$l=2\partial_{\bar z}(\xi/\phi)$，故此差落在 $\mathcal A$ 的像中，又与像正交，必为零。上述分部可先在紧支场作，取闭延拓；$L,H$ 的正隙给出闭像。


设 $\Pi$ 是到此共同零空间的正交投影。对常坐标向量 $v,w$，由场表达式
$$
   \nabla^0_{\bar w} X_v=\mathcal A U_{v\bar w},\qquad
   \nabla^0_w X_v=\nabla^0_v X_w .
$$
第一式说明 $\Pi\nabla^0$ 的反全纯部分是系数空间的 $\bar\partial$，第二式说明其挠率为零。它保持 Hermitian 度量，因而是 Kähler 度量的 Levi-Civita 联络。可微性只用有限维模坐标中的光滑场图。系数方向的 $U_v$ 在无穷远为 $P_v/P$ 加指数小量，混合导数指数小，$X_v$ 及各系数微分在外域指数小，足够作所有投影微分。

继续对 $\mathcal A^*X_v=\mathcal B X_v=0$ 求导。由 $\nabla^0_v\bar\phi=0$（用对偶联络）及 $[\nabla^0_v,2D_{\bar z}]=k$，
$$
      \mathcal A^*\nabla^0_v X_v=0,\qquad
      \mathcal B\nabla^0_v X_v=-2k\psi .
$$
故全纯方向的法向导数为 $-\mathcal B^* H^{-1}(2k\psi)$，反全纯方向的法向导数为 $\mathcal A G$。由投影联络的曲率公式，
$$
 \begin{split}
 R(v,\bar v,v,\bar v)
 &=\langle[\nabla^0_v,\nabla^0_{\bar v}]X_v,X_v\rangle
          +\|(1-\Pi)\nabla^0_{\bar v} X_v\|_2^2
          -\|(1-\Pi)\nabla^0_v X_v\|_2^2\\
 &=2\int G|\psi|^2-\langle H^{-1}(2k\psi),2k\psi\rangle .             \tag{HC3}
 \end{split}
$$
首式可将两次 $\Pi\nabla^0$ 之间的 $\Pi$ 写成 $1-(1-\Pi)$，利用法向场与 $X_v$ 的零配对微分得到。第二式用带荷分量上的联络曲率 $G$ 与 $LG=|\psi|^2$。两个同号项都不可忽略。


##### 三　扣除局部平移

置
$$
   a=2k\psi,\qquad u=V\psi/2,\qquad
   P_1=\frac{k p}{\bar\phi},\quad P_2=q\psi .
$$
在根外有 $D_z\phi=-h_z\phi$ 及 $bp=F(\eta-h_z V)$，故 $P_1=k(\psi+V D_z\phi)/b$ 是全平面光滑场。下面的余项有恰好的分解
$$
               a-Hu=P_1+2D_z P_2 .                                    \tag{HC4}
$$
确 $H\psi=b\psi-2kD_z\phi$，所以
$$
 a-Hu=k(\psi+V D_z\phi)+2pD_{\bar z}\psi+2D_z(q\psi).
$$
前两项为 $k b p/\bar\phi+p\phi k=k p/\bar\phi$。这一步用了 $F+b=1$，也固定了系数 $1/2$。

令 $\mathcal T r=(r,-2D_{\bar z}r)$，则 $\mathcal T^*\mathcal T=H$，$\mathcal T H^{-1}\mathcal T^*$ 为到 $\mathcal T$ 的闭像的正交投影。定义
$$
  \mathcal R(v,v)=(1-\mathcal T H^{-1}\mathcal T^*)(P_1,P_2).
$$
这是取值于一对平方可积场的复二次齐次映射，极化成复对称双线性映射。由 (HC4)，
$$
 \langle H^{-1}(a-Hu),a-Hu\rangle
          =\|P_1\|_2^2+\|P_2\|_2^2-\|\mathcal R(v,v)\|_2^2.
$$
因此
$$
 R(v,\bar v,v,\bar v)-\|\mathcal R(v,v)\|_2^2
  =2\int G|\psi|^2-\Re\langle a,u\rangle
   -\Re\langle a-Hu,u\rangle-\|P_1\|_2^2-\|P_2\|_2^2 .                 \tag{HC5}
$$


现逐项消去 (HC5) 中的非定号部分。先有 $\Re\langle a,u\rangle=\int b|V|^2|\psi|^2/2$，第一、二项相减得到 $2\int Z|\psi|^2$。再对 $2D_zP_2$ 分部，
$$
 \begin{split}
 -\Re\langle a-Hu,u\rangle-\|P_1\|_2^2-\|P_2\|_2^2
   &=\tfrac14\Re\int
        \left[-b|V|^2\bar\eta p-
            \frac{b^2}{F}|V|^2|p|^2+bF\bar V^2 q\eta\right].           \tag{HC6}
 \end{split}
$$
确 $2D_{\bar z}u=q\psi+V\phi k/2$，与 $P_2$ 配对的第一部分恰抵消 $\|P_2\|^2$。为化简，代 $\eta=h_z V+bp/F$。方括号变为
$$
   -\frac{2b^2}F |V|^2 |p|^2+b^2\bar V^2 q p
                   +b V\bar V^2(-h_{\bar z}p+F h_z q).
$$
由 (PC18) 的一阶方程
$$
   b(-h_{\bar z}p+F h_z q)=\partial_z(b^2 q).
$$
分部最后一项，$\partial_z(V\bar V^2)=p\bar V^2+2|V|^2\bar q$。于是混合项准确消失，(HC6) 的值为
$$
      -\tfrac12\int b^2|V|^2 (|p|^2/F+|q|^2)
                   = -2\int (G-Z)L Z .                              \tag{HC7}
$$
最后一步用 $LZ=b(|p|^2/F+|q|^2)$。在上面各式中，根处的 $F|\eta|^2$、$|p|^2/F$ 都光滑延拓，因 $\psi$ 和 $p/\bar\phi$ 光滑。分部的 $b^2 q$ 与 $V$ 也都光滑。无穷远按 (PC5) 的界，$V,p,q$ 及其所需各阶导数至多以任意小正指数增长，其余各乘积具有足够指数衰减。因此没有碰撞点的附加项。


##### 四　精确张量公式

由 (HC5)–(HC7)、$LG=|\psi|^2$ 及 $L$ 的自伴性，
$$
      R(v,\bar v,v,\bar v)=2\int Z L Z+\|\mathcal R(v,v)\|_2^2 .       \tag{HC8}
$$
在同一点将 $v$ 换成 $v+\zeta w$，取 $\zeta\bar\zeta$ 项。Kähler 对称性使左端该项为 $4R(v,\bar v,w,\bar w)$。利用 $Z$ 的 Hermitian 性、$\mathcal R$ 的复双线性和 $\int f Lg=\int g Lf$，得到
$$
    R(v,\bar v,w,\bar w)
       =\int Z_{v\bar v}L Z_{w\bar w}
          +\int Z_{v\bar w} L\overline{Z_{v\bar w}}
          +\|\mathcal R(v,w)\|_2^2 .                                \tag{HC9}
$$
第二项由正隙非负。第一项由 (PC5) 的两个正性结论非负，且只要两方向都不是整体平移，它就严格为正。反过来若任一方向为平移，由 (PC10) 前的等距直积，曲率为零。这证明 (HC1)。

还有更强的点态结论。在 $\operatorname{Sym}^2 T^{1,0}\mathcal M_n^0$ 上，按两全纯指标和两反全纯指标分组，曲率给出严格正定的 Hermitian 型。确设
$$
 Z_{i\bar j}=Z(e_i,\bar e_j),\qquad
 S_{k\bar l}=L Z_{k\bar l}.
$$
在任一复基中，全张量为
$$
 R_{i\bar j k\bar l}=
      \int (Z_{i\bar j}S_{k\bar l}+Z_{i\bar l} S_{k\bar j})
                +\langle\mathcal R(e_i,e_k),\mathcal R(e_j,e_l)\rangle .
$$
两项积分的全纯对称性由 $L$ 分部保证。对称张量 $\xi^{ik}$ 上两项积分贡献相同。固定每个空间点，$Z$ 在中心化切空间上严格正定，$S$ 半正定，故 $\xi^{ik}\bar\xi^{jl} Z_{i\bar j}S_{k\bar l}\ge0$。若积分为零，每一行 $\xi^{i\,\cdot}$ 都落在各点 $S$ 的核中，(PC5) 使其必为零。未中心化时核恰为含整体平移因子的对称张量所张成的子空间。

#### 全部中心化涡旋空间的曲率积分

##### 一　答案和归一化

设 $d=n-1$，$\nabla$ 是 (HC2)–(HC3) 中得到的 Kähler 联络，$\mathcal F=\nabla^2$。用标准 Chern–Weil 归一化
$$
             C=\frac{\mathrm i}{2\pi}\mathcal F,\qquad
             \det(I+u C)=\sum_{j\ge0} u^j c_j .
$$
本章在非紧流形上积分的是这个特定度量的微分形式。它们的最高次积分一般不由普通上同调决定。以 $x_\alpha$ 为 $C$ 的形式根，等价地把下述乘积解释为行列式。

**定理。** 对任一常数项为一的形式幂级数 $f$，
$$
 \boxed{\quad
     \int_{\mathcal M_n^0}\left[\prod_{\alpha=1}^{n-1} f(x_\alpha)\right]_{2d}
                 =\frac{1}{n^2}[u^{n-1}] f(u)^n .
       \quad}                                                        \tag{CI1}
$$
各项绝对收敛，$n=1$ 取点上的积分为一。特别，若 $\sum i_j=n-1$ 且 $i_j>0$，则
$$
 \int_{\mathcal M_n^0} c_{i_1}\cdots c_{i_l}
    =\frac1{n^2}\prod_j\binom{n}{i_j},\qquad
 \int_{\mathcal M_n^0} c_d=\frac1n,\qquad
 \int_{\mathcal M_n^0} c_1^d=n^{\,n-3}.                               \tag{CI2}
$$
对首式，取独立形式变量 $s_1,\ldots,s_l$，令 $f(u)=\prod_{j=1}^l(1+s_j u)$。在 (CI1) 两端取 $\prod_{j=1}^l s_j^{i_j}$ 的系数。左端将乘积按 $j$ 重排为 $\prod_j\det(I+s_j C)$，所取项正是 $\prod_j c_{i_j}$，由 $\sum_j i_j=d$ 已在最高次。右端在 $\prod_j(1+s_j u)^n$ 中取同一项得 $u^d\prod_j\binom n{i_j}$，再取 $u^d$ 的系数并除以 $n^2$。即使若干 $i_j$ 相等，其变量仍各自独立，不产生额外阶乘。数值上，所有这些积分同时等于复射影 $d$ 空间相应 Chern 数的 $1/n^2$，这里用到的比较仅是多项式 $(1+u)^n$。流形本身作为复流形为仿射空间。

关键困难是无穷远处包含彼此分离、各自仍有内部曲率的多簇。直接只用平坦置换商作边界模型会漏掉这些贡献。下面先在所有度数的含重心空间上计算带高斯因子的积分，再用集合分拆扣除全部分簇项。


##### 二　相隔点组的估计

令 $X$ 为以角速度一旋转所有根的实向量场，$D$ 仍是 (PC7) 的伸缩生成元，$J$ 为复结构。置
$$
  X=JD,\qquad H=\mathcal K/2,\qquad
  \omega(Y,Z)=\mathsf g(JY,Z),\qquad
  \iota_X\omega=-dH .
$$
末式由 (PC7) 得到。重心 $a$ 与中心化构型分离，$H=\pi n|a|^2/2+H^0$。记 $\sigma_n:\mathbb C^n\to\mathcal M_n$ 为从标号根至首一多项式的映射，$z=(z_1,\ldots,z_n)$，$D_z$ 在本章专表根组直径。下述估计均在固定 $n$ 下使用。

**分簇引理。** 将根分成非空的两组，跨组距离至少 $R$。当 $R$ 大时，在自然的局部直积坐标下，$\mathsf g$ 及其局部各固定阶导数、联络及曲率，与两组度量的直积及其相应量相差 $O(e^{-cR})$。这里坐标可取两组内各自的有界直径子簇的重心与中心化多项式系数。$H$ 与两组的 $H$ 之和相差 $O(e^{-cR})$；$\nabla X$ 与两组直积量相差 $O((1+D_z)e^{-cR})$。所有这些估计在拉回到标号根的**标量形式**上仍成立，容许乘 $D_z$ 的固定多项式。另有
$$
   H\circ\sigma_n=\tfrac\pi2\sum_i |z_i|^2+O_n(1),                     \tag{CI3}
$$
且上述张量在适当小簇标架下有一致界，$\nabla X$ 至多为 $O_n(1+D_z)$。$\nabla X,\mathcal F,\omega$ 平移不变。


证明由 (PC10b) 后的直积论证加强一步。对任意点组列取子列，使每对根的距离或一致有界或趋于无穷，取有界距离等价类作小簇。所有小簇的形状在固定紧集中，联合坐标是每小簇的重心和中心化多项式系数。局部坐标合法，因为互素多项式的乘法在首一系数上微分可逆，对各因子分别取模即可看出。由原直积论证得各阶局部一致界和度量的统一正下界。还需指出，跨两大组的误差要用 $R$ 度量，不能只用各小簇间的最小距离。

对此，先分别在两个大组内部取真实临界解。各解在离该组最近根距离 $s$ 的外域内，模亏及各预定阶坐标微分有 $C e^{-\alpha s}$ 界，$\alpha$ 可预设为任意固定的较小正数。确在小簇的固定大盘外，$h$ 一致小，由原直积估计及局部尾得到。在外域用各根处起算的指数和比较 $-\Delta h+(b/h)h=0$；对坐标微分的方程用 $-\Delta+F$，逐阶的右端为低阶指数尾的积。取固定 $\alpha$ 小于外域两质量的平方根即可，空间导数再用内估计。对盘内的 $F$ 和参数导数在光滑多项式图内取一致界。$-\Delta+F_1F_2$ 的正隙由所有小簇的分割得到。因此以两个大组的解作 (PC10b) 后的乘积校正，右端的每项含两组的模亏或其导数，有 $C e^{-cR}$ 的全域各固定阶范数。按距两组之和至少 $R$ 留出一半指数，另一半用于全域积分。场、度量和参数导数的误差由同一带隙逆和切场比较得到。对 $H$，由 (PC7) 可只估计 $\int(h-h_1-h_2)$，避免乘绝对位置的平方。此校正满足带正势的方程，源为两模亏之积，用带小指数权逆或对两组距离之和再保留小部分权即可给同样的一范数界。具体可用到所有根之最小距离的光滑化作权，指数的倒数在全域二范数有只依赖 $n$ 的界。


平移是平坦直积因子，$X$ 在共同平移后只多一个平行向量场，故 $\nabla X$ 不变。在总重心为零时，各小簇坐标下 $X$ 的分量至多为 $C(1+D_z)$，一阶导数有界，给出所需估计。小簇的中心化系数作为标号根的函数只依赖有界的坐标差，故拉回标量形式不丢失界。特别无需在标号根上求逆度量。由 (PC7) 和 (PC4) 有 (CI3)。上述子列论证给统一估计，因衰减率可在开始时按给定导数阶数统一固定，若任一界失败，取比值趋于无穷的列便与子列估计矛盾。

由此立即有中心化空间上任意最高次曲率多项式的绝对可积性。确当 $D_z$ 大时，在距离小于 $D_z/(2n)$ 的边上取连通分量，至少两组。直积模型在中心化后仍有一条平坦复重心差方向，故曲率的 $d$ 次形式在该模型为零。误差在重心零的标号空间上为 $O((1+D_z)^C e^{-cD_z})$，重心为零时直径控制所有坐标。标号映射在非碰撞处为有限次保向覆盖，碰撞集体积为零，故绝对可积性也在原空间成立。


##### 三　有高斯因子的旋转积分

对正数 $\tau$ 及实形式参数 $y$，令
$$
 \begin{gathered}
   \mathcal C_\tau=C-\mathrm i\tau\nabla X,\qquad
   \Theta_n(\tau,y)=
      e^{\omega/(2\pi)-\tau H}\det f(y\mathcal C_\tau),\\
   Z_n(\tau,y)=\int_{\mathcal M_n}[\Theta_n]_{2n},\qquad Z_0=1 .
 \end{gathered}
$$
对 $y$ 总按形式级数逐系数处理。由 (CI3) 和分簇引理，当 $\tau>0$ 时各积分绝对收敛。精确地有
$$
         Z_n(\tau,y)=
       \frac{e^{-\tau(2\pi n+\pi n^2)}}{n!\tau^n}
                         \prod_{j=1}^n f(y j\tau).                    \tag{CI4}
$$

为不引入对非紧空间适用性的额外假设，直接作如下变形。设 $\mathcal D=d-2\pi\tau\iota_X$，则 $\mathcal D\Theta_n=0$。对指数因子由 $\iota_X\omega=-dH$。对曲率项，协变 Bianchi 恒等式和
$\nabla(\nabla X)=-\iota_X\mathcal F$
给出协变版本的闭性。后式确由旋转保持联络得到，在向量场上将 Lie 导数写为 $\nabla_X-\nabla X$，与任一 $\nabla_Y$ 交换，所得必须为 $\nabla_{[X,Y]}$。取迹、行列式时联络交换子消失，可逐个迹多项式应用该结论。

令 $\alpha=\mathsf g(X,\cdot)$，在被积式中乘 $\exp(s\mathcal D\alpha)$，$s\ge0$。因 $\mathcal D^2\alpha=0$，对 $s$ 求导为 $\mathcal D(\alpha\exp(s\mathcal D\alpha)\Theta_n)$。最高次只有外微分贡献，故积分不变。用 $H$ 的光滑截断验证：$\mathcal D\alpha=d\alpha-2\pi\tau|X|^2$，$X,d\alpha,dH$ 在上述标架至多多项式增长，故所有截断误差由高斯尾控制。


令 $s\to\infty$。由 (PC7)–(PC8)，$|X|^2=2H+O_n(1)$，且唯一零点为全部根在原点的多项式。该点外任一固定小邻域的补集的贡献趋零。取该点的酉正规坐标，旋转的一阶权为 $1,\ldots,n$，因为首一系数各具有对应次数。零点处 $H=2\pi n+\pi n^2$，$\nabla X$ 的复特征值为 $\mathrm i j$。缩小坐标至 $s^{-1/2}$ 倍，只有 $s\,d\alpha$ 保留正次微分形式，$\Theta_n$ 只取其零次值。每个复平面的积分为
$$
      \int_{\mathbb R^2} 2j\, e^{-2\pi\tau j^2(x^2+y^2)}\,dx\,dy
                     =\frac1{\tau j}.
$$
在足够小的固定邻域 $|X|^2$ 与到原点的距离平方可比，缩放极限由高斯函数支配。相乘即得 (CI4)。

##### 四　对数恰好扣除远离的簇

令
$$
   B_n(\tau,y)=[z^n]\log\left(1+\sum_{l\ge1}z^l Z_l(\tau,y)\right).
$$
用标号根，在 $\mathbb C^n$ 上取顶次形式
$$
 \Omega_n=\sum_{\pi}(-1)^{|\pi|-1}(|\pi|-1)!
        \bigwedge_{I\in\pi}\sigma_I^*[\Theta_{|I|}]_{2|I|} .           \tag{CI5}
$$
遍历所有集合分拆，$\sigma_I$ 只取 $I$ 中的根，楔积的顺序无关。因 $\sigma_I$ 的覆盖度是 $|I|!$，展开对数可得 $\int_{\mathbb C^n}\Omega_n=n! B_n$。这个等式在所有 $\tau>0$ 下成立。


在 $z_j=a+\xi_j$，$\sum_j\xi_j=0$ 的线性坐标中，(CI5) 每项都提出同一重心因子
$$
        \frac n2\, e^{-\tau\pi n|a|^2/2}
                   \,d\Re a\wedge d\Im a\ f(y\tau) .
$$
确每个分拆乘积空间的共同平移方向都有平坦度量 $\pi n|da|^2$，其正交补由零总重心给出。对应联络平凡，旋转权一。$H$ 的重心项亦相同。令余下的形式之和为 $\Omega_n^0$，则
$$
     n!\,\tau B_n(\tau,y)
             = f(y\tau)\int_{\sum\xi_j=0}\Omega_n^0(\tau,y).          \tag{CI6}
$$

对 $0\le\tau\le1$，$\Omega_n^0$ 的每个给定 $y$ 系数在大直径处有
$C(1+D_z)^C e^{-cD_z}$ 的一致界。为证，按第二节选出一个跨距至少 $D_z/(2n)$ 的二分 $A\sqcup B$。对每个标号子集 $I$，若它跨两组，则把其顶次形式换成 $I\cap A$ 与 $I\cap B$ 的相应顶次形式之积，空集贡献一。由分簇引理、直积下行列式乘法及高斯差估计，各次替换代价均在上述界内。这里可先在 $a=0$ 处比较含共同重心两个微分的全顶次系数，再除以 $(n/2) f(y\tau)$，这对形式变量逐阶有一致界。

全部替换后的 (CI5) 恰为零。确将每个子集的顶次形式写成其系数 $w_I$ 乘标准体积元。引入可交换的平方零变量 $s_i$，则 (CI5) 的系数是
$$
       [s_1\cdots s_n]\log\left(\sum_{I}w_I\prod_{i\in I}s_i\right).
$$
替换使括号内分解为 $A$ 和 $B$ 两个不交变量多项式之积，对数没有上述混合项。这证明所需界，也证明 (CI6) 右端可在积分下取 $\tau=0$。


特别
$$
     [y^{n-1}]\lim_{\tau\downarrow0}\tau B_n(\tau,y)
               =\int_{\mathcal M_n^0}[\det f(C)]_{2n-2}.              \tag{CI7}
$$
确 $\tau=0$ 时每一单位 $y$ 次数必须由一个二次曲率形式提供。在 $|\pi|>1$ 的乘积中最多有 $n-|\pi|$ 个这样的因子，因每个组都有自己的平坦重心。故 (CI7) 仅留整组一项，指数中的 $\omega$ 在中心化部分亦只取常数一。中心化标号覆盖仍有度数 $n!$，抵消 (CI6) 的组合因子。

##### 五　系数计算

由 (CI4)，固定 $z^n y^{n-1}$ 系数时，$\tau B_n$ 的每一项在 $\tau$ 上已有净幂零，故 $e^{-\tau(2\pi j+\pi j^2)}$ 可换成一。所求数为
$$
 [z^n u^{n-1}]\log\left(\sum_{m\ge0}\frac{z^m}{m!}
                                              \prod_{j=1}^m f(ju)\right).
$$
以下给出形式幂级数的直接计算，亦可绕开各个 Chern 多项式的分别枚举。令
$$
 L(z,u)=\sum_{m\ge0}\frac{z^m}{m! u^m}\prod_{j=1}^m f(ju),\quad
 P=u\log L,\quad \vartheta=z\partial_z .
$$
于是 $u\partial_z L=f(u(\vartheta+1))L$。共轭即得
$$
     \partial_z P=f(u(\vartheta+1)+\vartheta P)\,1 .                  \tag{CI8}
$$
右侧的 $\vartheta P$ 是乘法，按算子幂作用在常数一上。由 $P(0,u)=0$，按 $z$ 次数递推得 $P$ 仅含 $u$ 的非负幂。确求第 $m+1$ 项只用至第 $m$ 项，给定 $z^m$ 时乘法至多用 $m$ 次，其余次数每次都带 $u$，故逐系数有限。


置 $P_0=P(z,0)$，则 $W=zP_0'$ 满足 $W=z f(W)$，且所求数为 $[z^n]P_0$。用形式留数换元 $z=w/f(w)$ 得
$$
   [z^n] W
    =\operatorname{Res}_{w=0} f(w)^n w^{-n}
                           (1-w f'(w)/f(w))\,dw
    =\frac1n [w^{n-1}] f(w)^n .
$$
留数换元可对单项式微分验证，除 $dz/z$ 外均为全微分。再除以 $n$ 得 (CI1)。

这一计算还给出边界校验。$n=2$ 时中心化空间总高斯曲率为 $2\pi\int c_1=\pi$，等于从光滑碰撞点到锥角 $\pi$ 的角度损失。$n=3$ 时 $\int c_2=1/3$ 而 $\int c_1^2=1$，可见只用无碰撞平坦商的覆盖度不足以决定这些积分。

#### 多涡旋的聚焦、对称散射及反演

##### 一　全体非平移轨道的变分指数

本章只讨论 (PC6) 度量的无势测地流。对完整测地线 $\gamma$，记 $\operatorname{ind}\gamma$ 为紧支变分的指标，即指标型负定子空间的维数上确界。若 $n\ge2$，则
$$
   \boxed{\qquad n-1\le\operatorname{ind}\gamma<\infty\qquad}           \tag{FO1}
$$
对所有非整体平移的轨道成立。整体平移的指标为零。

证明先由 (PC10) 的直积分解去掉平移因子，剩余速度 $T$ 非零。记 $d=n-1$。在中心化部分沿轨道取实平行标架，并用 $\mathfrak R$ 表示实曲率，号约定为在正曲率球面 $\langle\mathfrak R(W,T)T,W\rangle>0$（独立的 $T,W$）。实 Jacobi 算子记为 $A(t)W=\mathfrak R(W,T)T$。两端均有
$$
                         \|A(t)\|\le C e^{-c|t|} .                    \tag{FO2}
$$
确由 (PC12) 的散射分组，速度在每端指数接近各组的平移速度，度量与曲率亦指数接近直积，且各组内部形状趋于固定点。直积曲率作用于各自平移时为零。无须排除同速组的内部重根。

令 $B=\int_\mathbb R A(t)\,dt$，积分在平行标架中取。对每个非零实平行向量 $W$，有
$$
                 \langle BW,W\rangle+\langle BJW,JW\rangle>0 .        \tag{FO3}
$$
确由 Kähler 对称性，上式被积函数恰与 $T,W$ 所张复方向的双截曲率分子相差正因子。具体对实曲率复线性延拓，展开
$\langle\mathfrak R(T-\mathrm i JT,T+\mathrm i JT)(W-\mathrm i JW),W+\mathrm i JW\rangle$
得到 $4\langle\mathfrak R(T,JT)JW,W\rangle$，再用第一 Bianchi 恒等式及与 $J$ 交换，即为两个实截曲率分子之和的四倍。用 (HC1) 及 $\nabla J=0$ 得 (FO3)。


若 $B$ 的非正谱空间维数大于 $d$，它与其 $J$ 像有非平凡交，矛盾。故 $B$ 至少有 $d$ 个正特征值。取相应平行场乘 $\chi(t/R)$，其中 $\chi$ 光滑紧支且在零附近为一。指标型
$$
        I(W,W)=\int_\mathbb R
          \left(|\nabla_T W|^2-\langle A W,W\rangle\right)dt
$$
在这些截断场上趋于 $-B$ 的限制，因为导数平方的总量为 $O(R^{-1})$。上式由固定端点能量的二次微分、交换两个协变导数及分部得到。于是有下界。

对上界，选 $R$ 足够大。在 $W(\pm R)=0$ 的子空间上，两尾的曲率项不超过相应导数平方积分的一半，因
$|W(t)|^2\le(|t|-R)\int_{|u|\ge R}|\nabla_TW(u)|^2du$
及 (FO2)。在中间紧区间再强制 $W$ 在足够密的有限网格上为零，同一估计保证剩余各段非负。有限余维子空间上非负即得指标有限。若整体平移，$A$ 恒零。证明同时表明每条非平移完整轨道在包含某个固定紧段的每个有限段上至少有 $n-1$ 个负变分方向，全程为最短线的轨道只能是整体平移。

##### 二　对称多边形的全部尺度

令 $m\ge2,\ 0\le l< m,\ n=m+l$。在中心化空间里看
$$
     P(z)=z^l(z^m-u),\qquad
       u=\sigma^m e^{\mathrm i m\theta},\qquad \theta\bmod 2\pi/m .
$$
这是转角 $2\pi/m$ 的不动点集，故全测地。确在首一系数中只允许次数权为 $m$ 的一项，初值和初速均被该旋转保持时由测地线唯一性得全程保持。其余连续旋转给出径向度量。$m$ 个单核构成正多边形，中心另有 $l$ 度核，$l=0$ 表示无中心核。在原点全部重合，$u$ 是光滑复坐标。


写线元为 $\eta(\sigma)(d\sigma^2+\sigma^2 d\theta^2)$。设
$$
   r=\int_0^\sigma\sqrt{\eta(s)}\,ds,\quad
   f(r)=\sigma\sqrt{\eta(\sigma)},\qquad
   D_0(y)=1/f'(f^{-1}(y)).
$$
原点处 $\eta(\sigma)=m^2\sigma^{2m-2}a_0(\sigma^{2m})$，$a_0$ 光滑且 $a_0(0)>0$，故 $f(r)=mr+O(r^3)$ 且为局部光滑奇函数。无穷远由指数分簇，$\eta(\sigma)=\pi m+O(e^{-c\sigma})$，各固定阶导数亦有相应余项。旋转曲面的高斯曲率满足
$$
             K=-f''/f>0,\qquad
             1< f'(r)< m,\quad
             f'(0)=m,\quad f'(\infty)=1.                              \tag{FO4}
$$
第一式由线元 $dr^2+f(r)^2d\theta^2$ 的 Christoffel 符号直接算出，正性由全测地和 (HC1)。因此 $D_0$ 严格递增且在 $(0,\infty)$ 导数严格正，端值 $1/m,1$。还有
$$
 0<\frac{\sigma\eta'}{\eta}=2(f'-1)<2(m-1),\qquad
 \frac{d^2}{d(\log\sigma)^2}\log\eta=-2K f^2<0 .
$$
总高斯曲率为 $2\pi(1-1/m)$，于 $m=2,l=0$ 重得 (CI1) 的校验。


##### 三　散射角、时间差与反问题

令轨道为单位速，$\ell=f^2|\dot\theta|>0$ 为角动量绝对值，$\Theta$ 为连续提升时角度总变幅。由 (PC17) 的能量积分及 (FO4) 有
$$
  \begin{split}
    \Theta(\ell)&=2\int_0^{\pi/2}D_0(\ell/\sin\alpha)\,d\alpha,\\
    \Theta'(\ell)&=2\int_\ell^\infty
                  \frac{D_0'(y)}{\sqrt{y^2-\ell^2}}\,dy>0,\qquad
             \Theta:(0,\infty)\longrightarrow(\pi/m,\pi)
                    \ \text{为光滑微分同胚}.                            \tag{FO5}
  \end{split}
$$
在 $\ell=0$ 处，穿过 $u=0$ 的光滑直径给 $\Theta(0+)=\pi/m$。在 $\ell\to\infty$ 处 $\Theta\to\pi$。微分可由 $D_0'$ 在无穷远的指数界执行；亦可改变量 $y=\sqrt{x^2+\ell^2}$。因 $D_0$ 在零附近为光滑偶函数，有
$$
      \Theta'(0+)=2\int_0^\infty D_0'(y)y^{-1}\,dy \ \in(0,\infty).
$$
特别 (PC17) 的二体结论可加强为 $\pi/2<\Theta<\pi$，偏折 $\pi-\Theta$ 从直角严格减至零。多边形的结论是对连续提升角；如果只观察未标号的出射方向，还须模去 $2\pi/m$，多个提升可能对应同一方向。


记 $\Delta(\ell)$ 为 (PC16) 所定义的带符号时间差。则
$$
 \begin{split}
 \Delta(\ell)
    &=2\int_\ell^\infty (D_0(y)-1)\frac{y}{\sqrt{y^2-\ell^2}}\,dy
      =-\int_\ell^\infty s\,\Theta'(s)\,ds,\qquad
 \Delta'(\ell)=\ell\,\Theta'(\ell)>0 .                                \tag{FO6}
 \end{split}
$$
确 $\mathcal K=\pi m\sigma^2+O(1)=f^2+O(1)$，故对截断面 $\mathcal K=R^2$，以 $f=R$ 替代只差 $O(1/R)$ 的时间。径向速度绝对值为 $\sqrt{1-\ell^2/f^2}$。取 $y=f$，常数一对应时间为 $2\sqrt{R^2-\ell^2}$，即得首式。再取 $x=\sqrt{y^2-\ell^2}$，积分成为 $2\int_0^\infty(D_0(\sqrt{x^2+\ell^2})-1)\,dx$。微分并用 (FO5) 即得其余各式。两端由有界性及指数衰减控制。

只要给出全部角动量上的提升角，就能唯一恢复该对称面上的相对度量。设
$$
       S(x)=\frac{\pi-\Theta(\sqrt x)}{\sqrt x}\quad(x>0).
$$
则
$$
 \begin{split}
   \int_u^\infty \frac{S(x)}{\sqrt{x-u}}\,dx
           &=\pi\int_u^\infty \frac{1-D_0(\sqrt y)}{y}\,dy,\\
   r(v)&=\int_0^v D_0(s)\,ds,\qquad
   \sigma(v)=\frac v{\sqrt{\pi m}}
       \exp\left(\int_v^\infty\frac{1-D_0(s)}s\,ds\right),\qquad
   \eta(\sigma(v))=\frac{v^2}{\sigma(v)^2}.                           \tag{FO7}
 \end{split}
$$
反演中取 $u,v>0$，零端取相应极限。确 (FO5) 中以 $y=(\ell/\sin\alpha)^2$ 替换即得
$S(x)=\int_x^\infty(1-D_0(\sqrt y))/(y\sqrt{y-x})\,dy$。
用非负性换序，中间积分为 $\int_u^y((y-x)(x-u))^{-1/2}dx=\pi$。第一式求导即得 $D_0$，由 $v=f(r)$ 和 $d\log\sigma=D_0(v)\,dv/v$ 得其余式，积分常数由无穷远质量确定。由 (FO6) 可等价使用时间差及无限角动量的角度归一。


##### 四　对称面内的精确指标

每条非静止完整轨道在上述对称面内的变分指数恰为一。确 $K>0$，沿平行单位法向取足够长的截断常量，指标型为负。取旋转 Killing 场的有向法向分量，它是解 $j''+Kj=0$ 的标量 Jacobi 场，至多差一个符号为 $f(r)\dot r$。当 $\ell>0$ 时只在唯一转向点简单过零。零角动量时穿过光滑原点，旋转场在此简单过零，亦无其他零。令该时刻为 $t_0$。任一光滑紧支法向变分 $w$ 若满足 $w(t_0)=0$，在两侧分部得
$$
            \int (|w'|^2-Kw^2)=\int j^2 |(w/j)'|^2\ge0 .
$$
内端的 $j'w^2/j$ 界为 $O(|t-t_0|)$，故无边界项。切向指标型非负，遂有上界一。特别对二核，此即含重心的完整指标。对 $m+l>2$，由 (FO1) 可知限制在此对称面会遗漏至少 $m+l-2$ 个负方向。这里的方向数按指标差理解，亦可沿全测地面分切向和法向，因为其第二基本形式为零且切向三元曲率作用仍为切向。

### 第十卷　构型统计、度量极限与局部状态方程

#### 平面临界涡旋气体的热力学极限

##### 一　由平面度量定义的系综

这里在临界耦合，取严格静态简并流形上的经典构型体积。只把零点限制在观察区域内，场和水平切场始终解在**全平面**。没有对边界施加场条件，也没有把每个涡旋换成不可重叠的圆盘。把单体平移的度量系数 $\pi$ 除掉。对互异的有标号根组 $X=(x_i)_{i=1}^n$ 写
$$
    w(X)=\det_{\mathbb C}(\mathsf g_X/\pi),\qquad
    Z_{\Omega,n}=\frac1{n!}\int_{\Omega^n}w(X)\,d^{2n}X,\qquad
    \Xi_\Omega(z)=\sum_{n\ge0}z^n Z_{\Omega,n} .                       \tag{TG1}
$$
度量取标号根坐标的拉回，碰撞零测，按拉回连续值取零。$w(\varnothing)=1$。动量积分、单核能与温度的常数可吸收到活度 $z$。

**定理。** 对边长 $L$ 的正方形 $Q_L$，令 $V=L^2$。对一切活度 $z>0$ 有
$$
   p(z)=\lim_{L\to\infty}V^{-1}\log\Xi_{Q_L}(z),
                    \qquad p\,e^{4\pi p}=z,\quad p>0 .                \tag{TG2}
$$
若 $n/V\to\rho$，则
$$
 \lim_{L\to\infty} V^{-1}\log Z_{Q_L,n}
   =s(\rho)=
   \begin{cases}
   \rho\left(1+\log\frac{1-4\pi\rho}{\rho}\right),&0<\rho<1/(4\pi),\\
   0,&\rho=0,\\
   -\infty,&\rho\ge1/(4\pi).
   \end{cases}                                                        \tag{TG3}
$$
特别 $z p'(z)=\rho(z)=p(z)/(1+4\pi p(z))$，用密度表示的无量纲压强为 $\rho/(1-4\pi\rho)$。临界密度以上的结论是熵率趋负无穷，有限平面盒中没有人为禁止的粒子数。类似极限适用于放大的有界 Jordan 可测正面积区域。


结论中的状态方程与紧曲面涡旋体积所给的形式相同。此处真正需要证明的是，全平面度量在只截取根位置的边界约定下，所有活度上都可以由弱高斯束缚恢复。一个障碍在于 (CI3) 的余项可以随粒子数按平方增长；另一个是 (CI1) 的分簇论证固定了度数，不能直接用于本极限。

##### 二　增点比较与保留大部分配分量

(A) **单调性。** 若 $X,Y$ 不交，则
$$
   0< w(X\cup Y)\le w(X)w(Y)\le1,\qquad
            (\mathsf g_{X\cup Y})_{XX}\le \mathsf g_X.                \tag{TG4}
$$
确增点时 $h_{X\cup Y}\ge h_X$，由临界标量方程对差用最大值原理，旧根处差光滑。因 (PC18) 两权递增，
$$
 \mathsf g_X(v,v)=\sup_W
    \left\{2\pi\Re\sum_i v_i\bar W(x_i)
              -\pi\sum_i |W(x_i)|^2-\mathfrak E_X(W)\right\}          \tag{TG5}
$$
在给新点速度零时只能减小。用正 Hermitian 阵的 Schur 补取行列式即得 (TG4)。特别 $\Xi$ 在不交区域的并上次乘，且 $1\le\Xi_\Omega(z)\le e^{z|\Omega|}$。

(B) **筛去低权插入。** 固定 $0<\delta<1$。碰撞集在每阶都为零测，筛选和下述场界只对互异根作。只保留如下组
$$
   w(X)\ge\delta\, w(X\setminus\{x_i\})\qquad(1\le i\le n),           \tag{TG6}
$$
所得配分量记为 $\Xi^\delta$。有
$$
  \Xi^\delta_\Omega(z)\le\Xi_\Omega(z)
              \le e^{\delta z|\Omega|}\Xi^\delta_\Omega(z).             \tag{TG7}
$$
确只要有一个不合格点就删掉它，反复直至合格。若余组为 $X'$，权至多为 $\delta^{|X|-|X'|} w(X')$。上界中对所有可能留下的子集求和，可以重复计数，二项组合与 $1/n!$ 给出指数因子。对可积非负位置活度 $z(x)$ 亦成立，用 $\int_\Omega z(x)$ 替代 $z|\Omega|$。


**关键引理。** 对满足 (TG6) 的任意有限组，不论点数与盒形如何，有只依赖 $\delta$ 的正数 $d$、常数 $C$ 使
$$
  \min_{i\ne j}|x_i-x_j|\ge d,\qquad
       h_X(x)\le C+2\log_+\frac1{\operatorname{dist}(x,X)} .           \tag{TG8}
$$
以下将空组按真空理解。设 $J=X\setminus\{x_i\}, A=\mathsf g_X/\pi$，$A[J]$ 表示主子阵。由 (TG4) 有 $\det A[J]\le w(J)$。结合 Schur 补得到
$$
   \delta\le\frac{w(X)}{w(J)}
       \le\frac{\det A}{\det A[J]}
       =\pi^{-1}\inf_{v_i=1}\mathsf g_X(v,v)
       \le\mathsf g_{ii}/\pi .
$$
这个比较只取单向不等式。删掉点后的度量一般与原度量相应的主子阵不同。若两点过近，给一对速度 $1,-1$，其余零，(TG4) 和 (PC9) 在碰撞处的极限给矛盾。由此可先固定 $0< d<1$。

取非负截断奇项 $s(x)$，支在半径 $d/4$ 内、近零等于 $-2\log|x|$。置
$$
 H_X=h_X-\sum_i s(x-x_i),\qquad
  \Delta s=-4\pi\delta_0+\nu,\qquad
  \Delta H_X=b_X-\sum_i\nu(x-x_i) .
$$
光滑密度 $\nu$ 可有号，积分为 $4\pi$，各平移支互不重叠，故 $|\Delta H_X|\le C_d$。若 $M=\sup H_X$ 可沿一列趋于无穷，把最大点移到原点。则在每个固定半径 $R$ 的盘上，$H_X\ge M-C_d' R^2$。确对非负函数 $M-H_X$ 扣去稍大盘上 Laplace 方程的零边界解，后者绝对值有 $CR^2$ 界，对所余调和函数加该界后应用 Harnack 不等式即可。故 $b_X$ 在任意固定盘上一致趋一。


给定任意整数 $m$，取固定 $R$ 足够大，则上述序列最终至少有 $m$ 个根在半径 $R+d$ 内。确由最大点处的圆均值公式，
$$
   \int_{|x|< R} b_X(x)\log(R/|x|)\,dx
       \le \sum_i\int_{|x|< R}\nu(x-x_i)\log(R/|x|)\,dx .
$$
左端最终大于 $c R^2$，右端每根的绝对贡献至多 $C_d(1+\log R)$，且只来自这些根。

现在让 $W$ 遍历 (TG5) 中
$\pi\sum|W(x_i)|^2+\mathfrak E_X(W)\le1$ 的光滑紧支测试。在含这 $m$ 根及其固定小盘的固定大盘上，$B(h)=e^h-1-h$ 和 $C(h)=h-b$ 同时趋于无穷，故 $\|\nabla W\|_2=o(1)$ 在该盘上一致成立。因此各小盘内均值与共同大盘均值相差 $o(1)$。还需控制**点值**。在每个根的固定小盘中
$B(h_X(x))\ge c_R e^M |x-x_i|^{-2}$。
对以该根为中心的任一小圆，$W$ 的圆均值与中心值的差在绝对值上至多
$$
       C\int_{|x-x_i|< d'}\frac{|\partial_z W(x)|}{|x-x_i|}\,dx
                    \le C_R e^{-M/2} .
$$
第一步为共轭 Cauchy 积分公式，也可将圆均值按半径微分后积分，$d'>0$ 取奇项未截断的小半径。故 $m$ 个点值之间的差也是 $o(1)$。特别 $\max_{i\ \mathrm{在该组内}}|W(x_i)|\le(\pi m)^{-1/2}+o(1)$。在 (TG5) 中按标量倍数优化得这些点的 $\mathsf g_{ii}/\pi\le 1/m+o(1)$。取 $m>1/\delta$ 与 Schur 补矛盾。由此得 (TG8)。若只用无权二范数的梯度界，此处的点值比较在二维不能成立。


##### 三　与粒子数无关的分块下界

**引理。** 设 $X=\bigcup_\alpha X_\alpha$，每个 $X_\alpha$ 满足 (TG6)，不同组相距至少 $R$。则有 $R_0,C,c>0$，仅依赖 $\delta$，使对所有 $R\ge R_0$ 有
$$
     w(X)\ge \exp(-C e^{-cR}|X|)\prod_\alpha w(X_\alpha),\qquad
       0\le H(X)-\tfrac\pi2\sum_i |x_i|^2\le C |X|.                  \tag{TG9}
$$
此处 $|X|$ 表点数，$H$ 取 (CI3) 的旋转矩。每组可含任意多个核，组数也不限制。

**场比较。** 由 (TG8)，在每个小根盘之外 $F$ 有一致正下界，并在根盘中与到根的距离平方可比。各阶局部空间导数亦有界，由减去对数的方程和内估计得到。对 $s_\alpha(x)=\operatorname{dist}(x,X_\alpha)\ge d/8$，
$$
    h_\alpha(x)\le C e^{-c s_\alpha(x)} .
$$
确外域 $b_\alpha/h_\alpha$ 有一致正下界，以所有根处起算的指数和比较，再用 $d$ 分离性作壳求和。在内部用原上界即可得到全域 $b_\alpha\le C e^{-c s_\alpha}$。

令 $\widetilde h=\sum_\alpha h_\alpha$，$\widetilde F=\prod_\alpha F_\alpha$。在每点，除最近组外，至其余各组的距离至少 $R/2$，其对应模亏的总和为 $O(e^{-c'R})$，仍由全组的 $d$ 分离性可见。故 $\widetilde F$ 有与各自 $F_\alpha$ 同样的正下界及根盘二次比较，且
$$
    0\le q=\sum b_\alpha-(1-\widetilde F)\le C e^{-c' R}.
$$


$\widetilde L=-\Delta+\widetilde F$ 有一致正隙。事实上盘外有质量，盘内由梯度及邻接圆环上的二范数控制，逐盘相加即得。其逆有一致的 $L^\infty\to L^\infty$ 界。将右端按单位盘分块，乘到该盘距离的小指数权，共轭后吸收一阶小扰动并用局部 $H^2$ 估计，按各盘指数加和即得。解
$$
      \widetilde L u=q+\widetilde F(e^{-u}-1+u)
$$
在小球内压缩给 $\|u\|_\infty\le C e^{-c' R}$，正逆给 $u\ge0$，截断逼近或在无穷远趋零的连续函数中压缩得正确尾界。$\widetilde h+u$ 由临界方程唯一性正是 $h_X$。故 (TG8) 的场界在并组上仍成立，$F_X$ 与每个 $F_\alpha$ 在 $s_\alpha\le R/3$ 处有 $1+O(e^{-cR})$ 的相对比较。此后允许减小 $c$。由 $h_X\le C b_X$ 在小根盘外、根内对数一致可积及 $\int b_X=4\pi |X|$，有 $\int h_X\le C |X|$，由 (PC7) 给 (TG9) 第二式。

**度量比较。** 对任一满足上述间距和场界的组，(TG5) 给
$$
             c_\delta I\le\mathsf g_X\le\pi I .
$$
上界由非负的 $\mathfrak E$ 得到。下界取 $W$ 在各小根盘核心等于 $v_i$，在盘内固定圆环截断至零。因两权在这些圆环一致有界，测试的能量至多 $C\sum |v_i|^2$，优化共同倍数即可。需要的误差估计是
$$
        \left\|\mathsf g_X-\bigoplus_\alpha\mathsf g_{X_\alpha}
                                \right\|_{\rm op}\le C e^{-cR}.       \tag{TG10}
$$


为证 (TG10)，对点 $i$ 取单位根速度，(PC5) 的 $\eta_i$ 在该根有简单极点 $1/(z_{\rm sp}-x_i)$，这里 $z_{\rm sp}$ 是复空间变量。在其余各根光滑，根外 $( -\Delta+F_X)\eta_i=0$。扣掉一个支在小根盘且近根为一的截断乘此极部，剩余项有一致的以 $x_i$ 为中心的指数权 $H^2$ 界。确右端仅在固定小盘中，含 $F_X$ 乘极点的项有一致二范数，扣除后无极点分布，正隙与带权估计适用。各单组中对应的 $\eta_i^\alpha$ 同理。特别 (PC6) 给度量的 Gram 列可取为普通复函数对
$$
  (\sqrt{F_X}\,\eta_i,\, 2\partial_{\bar z_{\rm sp}}\eta_i),
$$
取根外经典导数，两分量在 $x_i$ 的小指数权下二范数有界。用模代替 $\phi$ 的相位是同一组上所有列的共同酉变换。

若 $i\in X_\alpha$，$\eta_i-\eta_i^\alpha$ 无极部，对 $-\Delta+F_X$ 的右端是 $(F_\alpha-F_X)\eta_i^\alpha$。在 $|x-x_i|\le R/3$ 由相对场比较，外侧由列尾，故此右端在稍小指数权下有 $C e^{-cR}$ 的二范数。对两列之差应用相同的带权估计，对平方根因子在内侧用相对比较、外侧再用列尾，得 Gram 列之差在更小指数权下亦为 $O(e^{-cR})$。组内 Gram 误差于是至多 $C e^{-cR} e^{-c|x_i-x_j|}$，跨组列的内积由 $|x_i-x_j|\ge R$ 也满足同样界。行列和给 (TG10)。用度量下界共轭，行列式之比至少为 $(1-Ce^{-cR})^{|X|}$，这就证明了 (TG9)。


##### 四　由软束缚核对硬窗口

对给定边长 $L$，写 $p_L(z)=L^{-2}\log\Xi_{Q_L}(z)$。将大正方形铺以边长 $L$ 的小正方形，边角余块用 $p\le z$ 的理想气体上界。由 (TG4)，$\limsup_{l\to\infty}p_l(z)\le p_L(z)$。因此极限存在并等于 $\inf_L p_L(z)$。此外
$$
     0\le p_L(z+u)-p_L(z)\le u,\quad z,u\ge0,
$$
由对活度分色、用 (TG4) 去掉额外颜色的所有相互作用而得。故 $p_L\to p$ 在有界活度区间上一致。

取 $H$ 为 (CI4) 所用的完整旋转矩，定义
$$
  \mathcal X_\tau(z)=\sum_{n\ge0}\frac{z^n}{n!}
                   \int_{(\mathbb R^2)^n} e^{-\tau H(X)} w(X)\,d^{2n}X .
$$
我们证明
$$
      \lim_{\tau\downarrow0}\tau\log\mathcal X_\tau(z)
              =\int_{\mathbb R^2}p(z e^{-\pi |y|^2/2})\,dy
              =2\int_0^z p(u)\frac{du}{u} .                          \tag{TG11}
$$
上界用 $H\ge\pi\sum |x_i|^2/2$。在 $y=\sqrt\tau x$ 的固定大正方形内，以物理边长 $L$ 的盒分割，每盒用活度 $z e^{-\pi |y|^2/2}$ 的上确界，再用 (TG4) 分盒相乘。外部及不足一盒的余部用活度积分控制对数。先令 $\tau\downarrow0$ 作 Riemann 和，余部在固定方形内趋零。再令 $L\to\infty$，最后令方形趋于平面，由高斯可积界得到上界。


下界在相同固定大方形内以物理间距 $L+R$ 放边长 $L$ 的小盒，盒外无根。先固定 $\delta$，$R\ge R_0(\delta)$，仅允许每盒内部满足 (TG6)。由 (TG9)，留在盒内的活度可用
$$
          z\inf_{\rm 盒} e^{-\pi |y|^2/2}\,
                    \exp(-C e^{-cR}-C\tau)
$$
作下界，然后对各盒独立求和。无标号组合因子由多项式系数与 $1/n!$ 抵消。对每盒用 (TG7)，再取 $\tau\downarrow0$。下极限至少为
$$
  \frac{L^2}{(L+R)^2}\int_{\rm 方形}
               \big[p_L(v(y))-\delta v(y)\big]\,dy,\qquad
  v(y)=z e^{-\pi |y|^2/2-Ce^{-cR}} .
$$
依次取 $L\to\infty,\ R\to\infty,\ \delta\downarrow0$，最后方形扩遍平面即给下界。此顺序不要求 $\delta$ 趋零时的间距下界仍统一。对通常的有界窗口作同一上下逼近，因边界面积为零，也得到任意有界 Jordan 可测窗口放大时的同一单位面积压强。对放大窗口内非负有界 Riemann 可积宏观活度 $z(y)$，同理得到更一般的公式
$$
 \lim_{L\to\infty}\frac1{L^2}
   \log\left[\sum_{n\ge0}\frac1{n!}
        \int_{(L\Omega)^n}w(X)\prod_i z(x_i/L)\,d^{2n}X\right]
                           =\int_\Omega p(z(y))\,dy .                \tag{TG12}
$$

另一方面，由 (CI4) 取 $f=1$，$\omega$ 的体积元在有标号根上为 $\det\mathsf g$ 乘普通体积，故
$$
       \mathcal X_\tau(z)=\sum_{n\ge0}
               \frac{(2z/\tau)^n}{n!}e^{-\tau(2\pi n+\pi n^2)} .
$$


这里 $2^n$ 来自 $\pi^n$ 与 $(2\pi)^n$ 的换算。在 $r=\tau n$ 的固定有界区间上，由 $\log n!= n\log n-n+O(\log(n+2))$，各项取对数乘 $\tau$ 后一致趋近
$$
        r(1+\log(2z/r))-\pi r^2 .
$$
右端在零点连续取值零，$r$ 足够大后原项之比一致小于 $1/2$，尾部不贡献最大值。故 (TG11) 左侧为上式最大值 $r_*+\pi r_*^2$，其中 $r_*e^{2\pi r_*}=2z$。两边对 $\log z$ 微分，$p$ 已连续，得 $2p(z)=r_*$，即 (TG2)。这里始终在正实活度上作比较，并未从低活度幂级数作未经证明的解析延拓。

##### 五　固定粒子数与密度分布

对任意 $z>0$ 有上界 $Z_{\Omega,n}\le z^{-n}\Xi_\Omega(z)$，故单位面积对数的上极限不超过
$$
                 \inf_{z>0}(p(z)-\rho\log z).
$$
以 $p>0$ 参数化 $\log z=\log p+4\pi p$，立即得 (TG3) 右端，包括恰等于 $1/(4\pi)$ 时仍为 $-\infty$。

为证匹配下界，在 $0\le\rho<1/(4\pi)$ 时任选 $\rho<\rho'<1/(4\pi)$，以唯一满足 $z p'(z)=\rho'$ 的活度取大盒系综。对粒子数 $M$ 有
$$
     \lim_{V\to\infty}V^{-1}\log\mathbb E_z e^{tM}
                         =p(ze^t)-p(z).
$$
取正负小 $t$，指数 Markov 不等式给 $M/V$ 在 $\rho'$ 任一固定邻域外的概率指数小。故存在 $m/V\to\rho'$，使 $V^{-1}\log Z_{\Omega,m}\to s(\rho')$，取逐渐缩小的邻域中最大的一项及对角列即可，对所有足够大体积可选。


由 (TG4) 直接积分删除最后一个根，
$Z_{\Omega,j+1}\le V Z_{\Omega,j}/(j+1)$。
故对指定的 $n/V\to\rho$，
$$
   \liminf V^{-1}\log Z_{\Omega,n}
             \ge s(\rho')+\int_\rho^{\rho'} \log u\,du .
$$
令 $\rho'\downarrow\rho$，包括 $\rho=0$ 处由 $\log$ 可积给出所需下界。此步骤避免由压强可微性直接断言每个指定整数的局部概率。

此外活度固定时粒子数密度有速度 $V$ 的大偏差原理，率函数为
$$
         I_z(\rho)=p(z)-s(\rho)-\rho\log z,\qquad \rho\ge0 .          \tag{TG13}
$$
负轴取正无穷。下界对任意开集中的一个有限成本密度取整，用 (TG3)。上界先限制到紧集，取最大项再取密度收敛子列，项数仅线性增长。去掉紧截断用任意正 $t$ 的上述指数矩。这给出真实平面窗口的热力学极限及所有正活度，不涉及非临界动力学的热化假设。

#### 大度极限的磁通障碍与 Samols 距离

##### 一　原子、奇异极限与密度上限

本章允许磁通数发散。以下 $L$ 表放大倍数，$-\Delta+F$ 始终写全。对 $n=n(L)$ 枚单位根（允许重合）定义
$$
  \mu_L=L^{-2}\sum_i\delta_{x_i/L},\quad
  U_L(y)=L^{-2}h_X(Ly),\quad
  \nu_L(y)=\frac{1}{4\pi}(1-e^{-L^2 U_L(y)}).
$$
于是
$$
    -\Delta U_L=4\pi(\mu_L-\nu_L),\qquad
    \int\nu_L=\mu_L(\mathbb R^2)=n/L^2.                               \tag{BL1}
$$
密度与它定义的测度共用符号。令 $W_2$ 为 (PC10a) 的等总质量距离，平方不除总质量。令 $\lambda_*=1/(4\pi)$。

**定理。** 设根在放缩坐标中属于固定紧集，$\mu_L$ 弱收敛到非负有限测度 $\mu$。则 $U_L$ 在全平面一范数中收敛到 $U$，$\nu_L$ 弱收敛且二阶矩收敛到 $\mathscr B\mu$。后者由下面唯一的障碍问题确定
$$
 \begin{gathered}
    U\ge0,\quad U\in L^1,\quad -\Delta U=4\pi(\mu-\nu),\\
   0\le\nu\le\lambda_*,\qquad \nu=\lambda_*\ \text{几乎处处于 }\{U>0\},
                \qquad \mathscr B\mu=\nu .                           \tag{BL2}
 \end{gathered}
$$
这是向常密度上限的部分扫出。$U,\nu$ 支在有界集，$\int\nu=\int d\mu$；若 $\mu$ 已在密度上限内，则 $U=0,\ \nu=\mu$。例如质量 $m$ 的单点源被扫成半径 $2\sqrt m$ 的均匀圆盘。对同样多的根组成的第二列 $X'_L$，极限为 $\mu'$，有
$$
  \boxed{\quad
   \lim_{L\to\infty}\frac{d_{\mathsf g}(X_L,X'_L)}{L^2}
                   =\sqrt\pi\,W_2(\mathscr B\mu,\mathscr B\mu') .
    \quad}                                                           \tag{BL3}
$$
它包括微观标号位移的最优匹配代价远大于磁通输运代价的情形。即使两个初始经验测度的极限不同，在相同的扫出测度上，距离也会在此标度下消失。


##### 二　场的极限及统一误差

由 (PC4) 和 $\int b=4\pi n$ 得 $\int U_L$ 一致有界。还可直接控制尾。设 $h_m$ 是原点重数 $m$ 的径向解。由 $1-e^{-h}$ 凹性，
$$
               h_X(x)\le\frac1n\sum_i h_n(x-x_i).                    \tag{BL4}
$$
右端为有正确点源的上解，相减后奇项消掉，可用最大值原理。径向 $b_n$ 递减，积分 $4\pi n$，故在距原点 $3\sqrt n$ 以外至多 $4/9$。比较正质量方程得 $h_n\le C e^{-c(r-3\sqrt n)}$ 在该外域成立。空组情形单列为零。由此在放缩坐标中超出某固定圆盘，$U_L$ 和 $\nu_L$ 连同任意固定矩的尾都趋零。

局部 $\Delta U_L$ 的总变差有界，故可取 $L^1_{\rm loc}$ 收敛子列。具体在较大盘上减去右端截断后的对数势，所余为调和函数，由局部一范数控制。对数核截去半径 $\epsilon$ 内的奇性，误差在一范数中至多 $C\epsilon^2(1+|\log\epsilon|)$，而截断后的连续卷积可取局部一致极限。再取几乎处处收敛子列及密度的弱星极限，在 $U>0$ 的点处 $\nu_L\to\lambda_*$，从而得到 (BL2)。若有两个解，差 $w$ 的 Laplace 为有界函数，故局部在 $W^{2,p}$，$1< p<\infty$。在 $w>0$ 处 $\Delta w=4\pi(\nu_1-\nu_2)\ge0$。用正部的凸光滑逼近得到 $\Delta w_+\ge0$。非负可积次调和函数为零，互换两解即得唯一性。故全列收敛。用原子近似任意紧支有限测度即得一般存在性。


这里还得到一个连续性结论。在总质量一致有界、支集在固定紧集内的测度族上，(BL2) 的输出对输入的弱收敛连续，势用 $L^1$ 拓扑，密度用弱拓扑及二阶矩收敛。确由 (BL4) 的逼近可为所有输出取共同支集，$\int U$ 亦一致有界；重复紧性论证，几乎处处 $U>0$ 时沿抽出的子列各势最终亦严格为正。单点例由旋转不变性或直接令
$$
    U(y)=2m\log(2\sqrt m/|y|)+|y|^2/4-m\quad (|y|\le2\sqrt m)
$$
且外部为零求得，边界一阶导数消失。

**同一离散输入的误差。** 记 $(U^*,\nu^*)$ 为直接把 $\mu_L$ 送入 (BL2) 的输出，则对 $L\ge2$ 且 $n/L^2\le M$ 有下式，常数允许依赖 $M$ 及共同紧支集
$$
  0\le w=U_L-U^*\le C L^{-2}\log L,\qquad
     \|\nabla w\|_2\le C/L,\qquad
     \left|\int \varphi(\nu_L-\nu^*)\right|
                              \le C L^{-1}\|\nabla\varphi\|_2 .      \tag{BL5}
$$
最后一式对光滑紧支测试成立。确 $\Delta w=4\pi(\nu_L-\nu^*)$ 有界，且在 $w<0$ 处非正，故负部为零。取固定大盘使盘外 $w=U_L$ 且有 (BL4) 的指数尾。在 $w>\delta$ 的区域内，$\Delta w\ge-e^{-L^2\delta}$。取 $\delta=3L^{-2}\log L$，用大盘上零边界常右端的二次上障碍加 $\delta$ 即得第一界，固定范围内较小 $L$ 可增大常数。分部给
$$
     \int |\nabla w|^2=4\pi\int w(\nu^*-\nu_L)
        \le\int_{\text{盘内}} w e^{-L^2w}\le C/L^2 .
$$
由尾及外域内估计，分部无边界项。最后用 Cauchy 不等式即可。


##### 三　距离下界和光滑输入的消失方向

令 $m=\mu(\mathbb R^2)=\mu'(\mathbb R^2)$。$m=0$ 时 (PC10) 直接给 (BL3)。以下取 $m>0$。调用 (PC10a) 的输运下界和根匹配上界，按长度及质量缩放可得
$$
  \sqrt\pi\,W_2(\nu_L,\nu'_L)\le L^{-2}d_{\mathsf g}(X_L,X'_L)
                            \le\sqrt\pi\,W_2(\mu_L,\mu'_L).           \tag{BL6}
$$
对紧支输入和上节的输出，右、左距离均收敛至对应极限距离。这里和以后，若 $n/L^2$ 随 $L$ 变化，先同时除以该质量，再将距离乘以质量的平方根。所需的输运连续性可直接由先截去二阶矩小尾、再将紧区域划分为边界零测的小格来证明。每格中共同的质量就近配对，剩余总量趋零。一般密度上限内由 (BL6) 已得结论。

难点在上界。我们证明对任意一列 $X_L$ 及任意另一列 $Y_L$，若二者的放缩根都在共同固定紧集内且经验极限分别为 $\mu$ 和 $\mathscr B\mu$，则
$$
                    d_{\mathsf g}(X_L,Y_L)=o(L^2).                   \tag{BL7}
$$
先取 $\mu=\rho(y)\,dy$ 为光滑紧支，记 $(U,\nu)$ 如 (BL2)。有 $U\in C^{1,1}$。给出所需正则性的简证。首先 $\Delta U$ 有界，故 $U$ 在每个有界集 $C^{1,\alpha}$，$0<\alpha<1$。对于小向量 $a$，以 $U$ 的两侧平移平均加上
$C |a|^2(R^2-|y|^2)$
为固定大盘中的比较函数，其中 $R$ 是盘半径。它非负且负 Laplace 至少为 $4\pi\rho-1$，因为 $\rho$ 的二阶差分有界于 $C'|a|^2$。当 $U$ 大于该函数时有 $-\Delta U=4\pi\rho-1$，故由最大值原理 $U$ 处处不大于它。于是空间二阶差分有一致下界 $-C''|a|^2$。配合 $\Delta U$ 的上界，各向二阶分布导数一致有界，可先磨光验证。这给出所需正则性。


令
$$
      \rho_t=(1-t)\rho+t\nu,\qquad
      v_t=-\frac{\nabla U}{4\pi((1-t)\rho+t\lambda_*)},
                       \qquad 0< t<1 .
$$
则 $\rho_t$ 的障碍输出为 $((1-t)U,\nu)$，且
$$
       \partial_t\rho_t+\operatorname{div}(\rho_t v_t)=0,\qquad
                      \rho_t v_t=-\nabla U/(4\pi).                    \tag{BL8}
$$
因为在 $U=0$ 处 $\nabla U=0$，而在正集内 $\nu=\lambda_*$。在 $\epsilon\le t\le1-\epsilon$ 上 $v_t$ 有界且空间一致 Lipschitz。于是它的双 Lipschitz 流从 $\rho_\epsilon$ 输运到 $\rho_t$。例如对任一终端光滑测试，沿光滑近似速度反向输运，测试梯度由共同 Lipschitz 界及区间长度控制。将此测试代入 (BL8) 再取一致逼近极限，就得到所需的推前公式。

在 $t=\epsilon$ 选 $n$ 个紧支标号点 $y_i(\epsilon)$，经验测度趋于 $\rho_\epsilon$，且彼此距离至少 $d/L$，$d>0$ 与 $L$ 无关。这里 $\rho_\epsilon$ 是有界密度，故可先在覆盖支集的固定方形内取边长趋零且乘 $L$ 趋无穷的格。按 $n\int_{\rm 格}\rho_\epsilon/m$ 分配整数点数，每格舍入误差至多一，总和为 $n$。格内可在同一更细的 $d/L$ 方网取足量点，取 $d$ 足够小即可。令 $y_i(t)$ 随该速度场演化，$x_i(t)=L y_i(t)$。物理根的间距仍有正下界，各固定 $t$ 上经验测度趋于 $\rho_t$。我们将证明
$$
       L^{-2}\,\mathsf g_{X(t)}\big((v_t(y_i)),(v_t(y_i))\big)
                             \longrightarrow0 .                       \tag{BL9}
$$
这里用的是宏观速度列，根的实际速度为其 $L$ 倍。由 (TG5)，左端一致有界，故 (BL9) 一经证明便可对 $t$ 积分，得到这段轨道的长度为 $o(L^2)$。


##### 四　饱和区中的测试函数

固定上述 $t$，记 $O=\{U>0\}$。在 $O$ 的任意紧子集上，$h_{X(t)}(Ly)\ge c L^2$（充分大 $L$）。这是 $U_L\to(1-t)U$ 的局部一范数收敛和 $\Delta U_L\le1$ 的推论。对每个点用固定小半径的圆盘均值给下界，误差至多半径平方的常数倍，均值收敛对盘心一致，点源处取正无穷。在放缩前的任一固定小根盘中，若对应根落在这种紧集，还可在此界上加 $-2\log |x-x_i|$ 并将 $c$ 略减。确根盘半径取小于最小间距的一半，减去奇部后 $\Delta h=b\le1$，从盘边向内用二次下障碍即可。

按 (TG5) 的齐次对偶式，考虑一切满足
$$
          \mathfrak E_{X(t)}(W_L)+\pi\sum_i |W_L(x_i)|^2\le L^2       \tag{BL10}
$$
的光滑紧支测试。记 $W^L(y)=W_L(Ly)$。对 $O$ 内固定紧子集的稍大邻域，(PC18) 两个权的下界分别为 $e^{cL^2}$ 及 $c L^2$，故
$$
         \|\nabla W^L\|_2\le C,\qquad
              \|\partial_z W^L\|_2\le C L e^{-c' L^2}.                \tag{BL11}
$$
二维梯度平方积分不随放缩改变。且对上述紧子集内的每个根，$W^L(y_i)$ 和以 $y_i$ 为中心的半径 $d_0/L$ 小圆盘均值相差至多 $C L e^{-c'L^2}$，$d_0$ 充分小使这些盘不交。证明正是 (TG8) 后的带权圆平均估计，此处用刚得的奇部下界。


把每个经验原子 $L^{-2}\delta_{y_i}$ 均匀涂在该小盘上，记所得密度为 $\theta_L$。它一致有界且弱星收敛到 $\rho_t$。在 $O$ 内每个紧包含的固定开圆盘中，它的积分最终有正下界，因 $\rho_t\ge t\lambda_*$ 于 $O$。由 (BL10) 及小盘均值估计，$W^L$ 在这些圆盘中有一致 $L^2$ 界。详细地，以半径略小的盘中各标号的涂抹密度作为权，其总质量有正下界且一致有界。对应的 $W^L$ 加权平均由点值二范数与均值误差控制。这一加权平均与固定盘上普通平均之差，由 Poincaré 不等式和 (BL11) 控制。于是可沿子列取 $W^L\to W$ 于 $L^2_{\rm loc}(O)$，且 $\partial_z W=0$。

对任意紧支于 $O$ 内的连续复速度 $a$ 有
$$
   L^{-2}\sum_i a(y_i)\overline{W_L(x_i)}
                      \longrightarrow\int a\,\rho_t\,\bar W .        \tag{BL12}
$$
先换为小盘均值，再将连续权移进小盘，用 $L^2$ 界及一致连续性控制，最后用上述强收敛与 $\theta_L$ 的弱星收敛。现在取
$a=\chi(U/\eta)v_t$，其中 $\chi$ 在一以下为零、二以上为一，光滑且在零一之间。由 (BL8)，以复数表示实向量时
$$
     a\,\rho_t=-\frac1{2\pi}\partial_{\bar z}
                 \left(\int_0^U\chi(s/\eta)\,ds\right).
$$
故 (BL12) 右侧为零，因括号在 $O$ 内紧支且 $\partial_{\bar z}\bar W=0$。另一方面 $U$ 非负且一阶连续，在其零集上梯度为零，故 $\|a-v_t\|_\infty\to0$ 当 $\eta\downarrow0$。由 (BL10) 的点值界，(BL12) 左侧换成 $v_t$ 后仍趋零。


由于上述子列可从任意测试列中抽出，此趋零在 (BL10) 的测试上取上确界仍成立。由 (TG5) 按共同倍数优化，正是 (BL9)。若 $O$ 空，速度恒零，结论直接成立。

利用 (BL6) 的上界，将实际的 $X_L,Y_L$ 分别接到所构造轨道的首尾。归一化后代价上极限至多
$$
          \sqrt\pi\,[W_2(\mu,\rho_\epsilon)+W_2(\nu,\rho_{1-\epsilon})].
$$
令 $\epsilon\downarrow0$ 得光滑输入的 (BL7)。一般输入先以共同紧支的光滑同质量测度 $\mu^j$ 逼近 $\mu$。由第二节 $\mathscr B\mu^j\to\mathscr B\mu$。每个 $j$ 取相同数目根的两组近似列，以 (BL6) 将两端分别接到它们，再用已证的 (BL7) 并令 $j\to\infty$。这就完成 (BL7)。最后对两个输入都这样替换，将两个扫出输出用 (BL6) 上界连接，再配合下界，即得 (BL3)。

例如总质量 $m$ 的重根列和逼近其均匀饱和圆盘的分散列，归一化极限距离为零，而只按零点配对的代价趋于 $\sqrt{2\pi}\,m$（含度量因子 $\sqrt\pi$）。这说明仅用根的最优匹配不足以求得大度极限。


##### 五　非扩张、紧窗距离极限与最短轨道

首先，对任一对紧支等质量测度有
$$
         W_2(\mathscr B\mu,\mathscr B\mu')\le W_2(\mu,\mu').           \tag{BL13}
$$
只需取相同数目的原子逼近，再用 (BL3)、(BL6)。$\mathscr B$ 在满足密度上限的集合上为恒等，故是到这个集合的非扩张回缩，常数一可达。若只需二阶矩有限，先同时截断质量并将截出的各自尾部质量移至原点，再由 (BL13) 作完备延拓即可。完备性也可由取距离可和的子列、逐段拼合近最优配对，使各随机变量在二范数中 Cauchy 得到。密度上界经弱极限保持。对已满足上界的输入，可用去尾后把少量质量均匀放在远处一固定宽环带的空余容量中作紧支逼近；半径取截尾半径的两倍，附加二阶成本由原二阶尾控制。

固定非空紧集 $K\subset\mathbb R^2$、$n/L^2\to m>0$，仅取根位于 $L K$ 的构型，并以原空间的距离除以 $L^2$（不限制路径）。这些紧度量空间的 Gromov–Hausdorff 极限是
$$
   \left(\{\mathscr B\mu:\operatorname{supp}\mu\subset K,\
                  \mu(\mathbb R^2)=m\},\ \sqrt\pi W_2\right).          \tag{BL14}
$$
确赋给每组根其总质量调整到 $m$ 的经验测度的扫出像。若距离误差不一致趋零，取一对反例列，由紧性抽出经验极限，与 (BL3) 和连续性冲突。若像非渐近稠密，则取目标中的反例收敛子列，再以相同个数的根在 $K$ 上逼近极限输入，亦矛盾。这给出了距离误差和稠密误差同时趋零的比较映射。


对 (BL3) 的两端点，在完整空间中任取常速最短线 $X_L(t)$，$0\le t\le1$。记沿途的放缩磁通为 $\nu_L(t)$，总质量调到 $m$ 后记为 $\widehat\nu_L(t)$。则
$$
  \widehat\nu_L(t)\ \longrightarrow\
         ((1-t)x+t y)_\#\pi_*,\qquad
          \text{在 } W_2 \text{ 中对 } t\in[0,1]\text{ 一致},          \tag{BL15}
$$
其中 $\pi_*$ 是 $\mathscr B\mu,\mathscr B\mu'$ 的唯一最优平方配对。中间构型无需另加支集限制。特别地，端点都满足密度上限时，最优直线插值仍满足同样上限。

为了说明这里所用的平方配对事实，紧支上的最优配对可由弱紧性取得。其支集内任取有限个 $(x_i,y_i)$，有
$\sum_i y_i\cdot(x_{i+1}-x_i)\le0$，指标循环。否则在足够小的邻域上各取同质量的正子测度，再将它们的边缘按循环重配便可严格减小成本，邻域相交时把共同质量先取充分小即可。固定一对 $(x_0,y_0)$，对从该对出发的所有有限链取
$$
        \sup\left\{\sum_{j=0}^{r-1} y_j\cdot(x_{j+1}-x_j)
                                     +y_r\cdot(x-x_r)\right\}.
$$
在 $x=x_0$ 处由循环不等式有界，故这是有限 Lipschitz 凸函数，链末追加 $(x,y)$ 表明支集上的 $y$ 属于它在 $x$ 的次微分。分别在两坐标方向用一维凸函数单侧导数及 Fubini 定理，几乎处处次微分至多单点。首边缘有密度，故最优计划集中在一个图上。将两个最优计划平均仍最优，遂得唯一性。


现把时刻 $0,t$ 及 $t,1$ 的最优平方配对沿公共边缘拼合，记三重测度的三个坐标为 $A,B,C$。对一般有限二阶矩边缘，最优配对由紧性与成本下半连续性取得。拼合可先把公共边缘分成小格，在各格内用两段的归一化乘积，再令格径趋零取弱极限。记 $d=W_2(\mathscr B\mu,\mathscr B\mu')$。由 (BL6) 左侧和最短线常速性，
$$
      \|B-A\|_2\le t(d+o(1)),\qquad
      \|C-B\|_2\le(1-t)(d+o(1)),\qquad \|C-A\|_2\ge d-o(1),
$$
所有误差与 $t$ 无关。因此
$$
    \|B-((1-t)A+t C)\|_2^2
      =(1-t)\|B-A\|_2^2+t\|C-B\|_2^2-t(1-t)\|C-A\|_2^2=o(1).
$$
任取时间子列，两端耦合的边缘有一致可积的二阶尾，其弱极限必为最优配对，故为 $\pi_*$，且在乘积空间的平方距离中收敛。这就证明 (BL15)。

若记 $\mathscr N_L$ 为沿轨道 (PC10b) 第二式中两项含速度梯度的能量之和，按时间积分，则
$$
                          L^{-4}\mathscr N_L\to0 .                    \tag{BL16}
$$
事实上该式第一项沿时积分至少是 $\pi L^4 W_2(\nu_L(0),\nu_L(1))^2$，由 (PC10b) 后的连续性方程证明。总和为 $d_{\mathsf g}^2$，首项已经达到极限。这是对最短线的结论，不对任意有相同两端点的驻定轨道作此断言。

#### 临界度量的宏观体积、磁通偏差与路径选择

##### 一　局部熵的变分原理

取有界非空 Jordan 可测开集 $\Omega\subset\mathbb R^2$，$K=\overline\Omega$，$a=|\Omega|$，令 $L\to\infty$。继续使用 (TG1) 的平面截取约定。给定正活度 $z$，按 $z^n w(X)/n!$ 在所有 $n$ 上归一化为概率，或给定 $n/L^2\to m$，按同一密度在该固定 $n$ 上归一化。后者本章始终要求
$0< m< a/(4\pi)$。
相应的经验测度 $\mu_L$ 仍是 (BL1) 中每根质量 $L^{-2}$ 的测度。对 $K$ 上有限非负测度取弱拓扑。置
$$
       \mathfrak s(\mu)=
        \begin{cases}
           \int_\Omega s(\rho(y))\,dy,& d\mu=\rho\,dy,\\
           -\infty,&\text{其他},
        \end{cases}
$$
其中 $s$ 按 (TG3)，允许积分为负无穷。则有速度 $L^2$ 的大偏差原理，两个系综的好率函数分别为
$$
 \begin{split}
        J_z(\mu)&=a p(z)-\mu(K)\log z-\mathfrak s(\mu),\\
        J_m^c(\mu)&=a s(m/a)-\mathfrak s(\mu)
                           \quad(\mu(K)=m).                           \tag{LD1}
 \end{split}
$$
第二式在质量不对时取正无穷。特别，有限代价排除了奇异质量及正面积上恰等于或超过 $\lambda_*=1/(4\pi)$ 的密度。任一系综均有唯一的零代价分布，为相应的均匀密度。


**证明。** 对 $u\in C(K)$，(TG12) 给
$$
  \lim_{L\to\infty}L^{-2}\log
     \mathbb E_z\exp(L^2\langle u,\mu_L\rangle)
                  =\int_\Omega[p(ze^u)-p(z)] .                        \tag{LD2}
$$
对偶上确界恰为 $J_z$。确有密度时，逐点对 $u$ 取最优用 (TG3)。为交换上确界与积分，在有限区间中用逐渐加密的有限网，逐点选最大者，再用连续函数在 $L^1(dy+d\mu)$ 中的稠密性逼近，并截回同一区间。因 $p(ze^u)$ 的导数至多 $\lambda_*$，误差趋零。网格可嵌套，包含零且最终覆盖全实轴的稠密集，单调收敛也覆盖无穷代价。有奇异部分时，取一块正质量的零面积紧集，$u$ 在其上取大常数，在面积任意小的开邻域外取零，且截在零与该常数之间，便得到正无穷的上确界。于是 $J_z$ 下半连续，有限水平集在总质量有界的测度空间中紧。由指数 Markov 不等式，对每个点及任意严格小于其代价的实数，在某一弱邻域得到相应指数上界。有限覆盖给紧集上界，总质量的指数紧性由常数测试得出。对固定粒子数再用 (TG3)，确切地说，先限制闭集到质量在 $[m-\delta,m+\delta]$ 内，除以粒子数恰为 $n$ 的概率，再令 $\delta\downarrow0$，即得 (LD1) 第二式上界。


若目标密度 $\rho$ 连续且值域紧含于 $(0,\lambda_*)$，则有连续函数 $u$ 使 $ze^u p'(ze^u)=\rho$，因为该密度关于对数活度连续严格递增且值域恰为此区间。在活度 $ze^u$ 下，(LD2) 对任一测试及其对数矩参数在零点可微，期望尺度的极限导数为目标积分。对有限个测试用正负指数估计，得任一弱邻域的概率趋一。限制 $\langle u,\mu_L\rangle$ 也在预给误差内，再换回常活度，就给目标的下界。对任意有限代价密度，先与取值在开区间内的常密度作凸组合，由凸性及下半连续性，代价在组合参数趋零时收敛。再用有界连续密度作一范数逼近并截回紧区间，代价也收敛。这样得到第一种系综的全部下界。

固定 $n$ 的下界不能只把刚得的开集下界除以总粒子数概率。设 $\mu$ 质量为 $m$，代价有限，$G$ 是其一个开邻域。把它与有稍高总质量的开区间常密度作小凸组合，得到 $\mu'$，总质量 $m'>m$，仍在 $G$ 中，且 $\mathfrak s(\mu')\to\mathfrak s(\mu)$。用一个定义 $G$ 内基本邻域的有限测试族，取 $m'-m$ 足够小。对 $\mu'$ 的充分小邻域中任一经验测度，若其根数为 $k$，则对足够大的 $L$ 有 $k\ge n$，且任意删掉 $k-n$ 个根后仍在 $G$ 中。确各测试积分改变量至多为测试上确界乘 $(k-n)/L^2$。对这些经验测度按 (TG4) 积分，得到
$$
       Z_{L\Omega,k}(\text{该邻域})
            \le Z_{L\Omega,n}(G)\,\frac{n!}{k!}(aL^2)^{k-n}.
$$


以活度一的下界作用于该邻域，取粒子数区间内的最大项，再缩小邻域。项数只按 $L^2$ 增长，故
$$
  \liminf L^{-2}\log Z_{L\Omega,n}(G)
         \ge\mathfrak s(\mu')+\int_m^{m'}\log(r/a)\,dr .
$$
令 $m'\downarrow m$，再由 (TG3) 归一化即得第二种下界。最后 $s''(\rho)=-1/(\rho(1-4\pi\rho)^2)<0$，从而 (LD1) 的零点唯一。

##### 二　零点、磁通与一族距离观测

将 $\mu_L,\nu_L$ 视作全平面上的测度，使用弱收敛加二阶矩收敛的拓扑。两个系综下 $(\mu_L,\nu_L)$ 均有同速度的大偏差原理，率函数为
$$
   \mathcal J(\mu,\nu)=
     \begin{cases}
       J(\mu),&\mu=\nu,\ \operatorname{supp}\mu\subset K,\\
       +\infty,&\text{其他},
     \end{cases}                                                      \tag{LD3}
$$
$J$ 取相应的 (LD1)。特别，对任意 $\epsilon>0$ 有
$$
    \limsup L^{-2}\log\mathbb P\{W_2(\mu_L,\nu_L)\ge\epsilon\}
                          =-\infty.                                  \tag{LD4}
$$
这不与 (BL7) 的大压缩例子冲突，那里经验测度的极限本就具有无穷热力学代价。

为证，限制总质量在固定有界区间上，输入都在固定紧集内。(BL1)–(BL2) 及其连续性说明 $\nu_L$ 与 $\mathscr B\mu_L$ 在上述拓扑下一致接近，否则取反例收敛子列。取 $W_2$ 亦成立，质量趋零时由 (BL4) 的共同尾界及紧盘内的质量趋零直接成立。


对任一闭集，若经验输入列的配对输出在该集合内，任何极限输入都经 $\mu\mapsto(\mu,\mathscr B\mu)$ 进入其中，故由紧性对极限输入的任意闭邻域使用 (LD1) 的上界再缩小邻域即可。下界在任何进入开集的输入附近直接用同一连续性。去质量限制用指数紧性。有限代价输入必满足密度上限，其扫出像为自身，得 (LD3)。同理，在每个固定质量上界下，任何满足 (LD4) 事件的输入极限都不可能有有限代价。用同一紧集论证即得 (LD4)。

固定粒子数，另给有限组参照构型 $Y_{j,L}$，各含 $n$ 个根，放缩位置留在固定紧集，经验测度趋于 $\lambda_j$。由 (BL3) 和上述紧集论证，向量
$$
           D_L=(L^{-2}d_{\mathsf g}(X,Y_{j,L}))_j
$$
的率函数为
$$
 I(D)=\inf\left\{J_m^c(\rho\,dy):
       \sqrt\pi\,W_2(\rho\,dy,\mathscr B\lambda_j)=D_j\quad
                          \text{对每个 }j\right\}.                     \tag{LD5}
$$
空集下确界为正无穷。参照构型不必在有限代价类内，例如可全部重合。这一结论对同度的两个独立随机构型也成立，只需对两边密度作约束并将两个代价相加。确独立抽样的开集下界在矩形上相乘，闭集上界由各点乘积邻域及紧覆盖给出。


##### 三　宏观距离球

在 $L\Omega$ 的 $n$ 根构型中，以单个 $Y_L$ 为中心、半径 $rL^2$ 作球，仍用完整空间的距离。记 $\mathcal V_L(r)$ 为该截取球的 (TG1) 未归一化构型体积。$\nu_*=\mathscr B\lambda$ 取自中心的经验极限。置
$$
     r_*=\inf_{\mathfrak s(\rho\,dy)>-\infty,\
                   \int_\Omega\rho=m}
                        \sqrt\pi W_2(\rho\,dy,\nu_*),
$$
这里及以下密度只支在 $K$ 上。对每个 $r>r_*$ 有
$$
   \lim L^{-2}\log\mathcal V_L(r)
         =\max_{\sqrt\pi W_2(\rho\,dy,\nu_*)\le r,\ \int\rho=m}
                      \int_\Omega s(\rho)\,dy .                       \tag{LD6}
$$
开球与闭球同式。若 $r< r_*$，上极限为负无穷。临界处也有相同的负无穷结论。

令 $C$ 为支在 $K$、质量 $m$、密度介于 $0$ 与 $\lambda_*$ 的测度集。它弱紧且等于有限代价类的闭包，因为混合任意小正比例的均匀密度即可进入有限代价类。故 $r_*$ 为在 $C$ 上取得的最小距离乘 $\sqrt\pi$，且 $r_*=0$ 当且仅当 $\nu_*$ 支在 $K$。

假设 $r_*>0$ 且有有限代价最小者 $\rho\,dy$。其到 $\nu_*$ 的最优计划支集有一对 $x\ne y$ 且 $x\in\Omega$，因为首边缘不给边界质量。沿 $x$ 向 $y$ 移一小段，取该处小盘 $B\Subset\Omega$ 和 $(x,y)$ 的邻域 $U\times V'$，使 $U\cap B=\varnothing$，并使对一切 $u\in U,v\in V',z\in B$ 都有 $|z-v|<|u-v|$。由于 $\rho<\lambda_*$ 几乎处处，$c=\int_B(\lambda_*-\rho)>0$。在该邻域的计划中取质量 $0< q< c$ 的一块正子计划，第二边缘记作 $\beta$。删去此块，换入
$$
   \frac{\mathbf1_B(\lambda_*-\rho)\,dy}{c}\otimes\beta .
$$
第二边缘不变，首边缘仍在 $C$，平方成本严格下降，矛盾。因此闭临界球没有有限代价输入，LD5 上界给开闭两球的未归一化体积对数除 $L^2$ 都趋于 $-\infty$。若 $r_*=0$，半径零的闭球至多单个无标号构型，$m>0$ 使 $n$ 最终为正，TG1 给体积零。此时不能仅凭 LD5 上界作同一推断。该补强只针对精确的固定半径。

确 $W_2^2$ 在一个输入固定时对另一个输入凸，混合配对即得。有限代价的严格内点存在，故任一有限代价边界点与该内点混合就得到严格内点。由熵的凹性和上半连续性，混合时熵可趋于原值。于是开球下界与闭球上界一致，再用 (TG3) 即得 (LD6)。极大者唯一，由严格凹性。若以在球内为条件，经验测度及放缩磁通在该最大熵密度的任何固定弱邻域外的概率均指数小。确去掉指定邻域的闭集由紧性和唯一性产生严格代价差。因而半径超过典型距离
$\sqrt\pi W_2((m/a)\mathbf1_\Omega\,dy,\nu_*)$
时全体积率已经达到。低于该距离且高于 $r_*$ 时，最大熵分布必在距离边界上，否则与均匀密度混合便可改善。


最后取两个独立的固定粒子数构型，分别截取于 $L\Omega_0,L\Omega_1$，且 $0< m<\lambda_*\min|\Omega_j|$。在两端之间取任一可测选定的常速最短路径，观察 (BL15) 中的总质量 $m$ 的磁通路径。它在一致 $W_2$ 拓扑中有速度 $L^2$ 的大偏差原理。率函数为
$$
  \mathcal I(\nu_\bullet)=
  \begin{cases}
    J^c_{m,0}(\nu_0)+J^c_{m,1}(\nu_1),
         & \text{两项有限，且路径为两端间的最优直线插值},\\
    +\infty,&\text{其他}.
  \end{cases}                                                        \tag{LD7}
$$
其中 $J^c_{m,j}$ 用各自的区域。为见可测选择存在，在每个固定 $L,n$，端点限于相应紧闭包。在全局系数坐标标记起点初速，最短线初速与两端组成的图是紧的。确初速长度等于端点距离，有共同界，且终点和长度方程是闭条件。把包含所有初速的闭立方体逐次二分，每层按预定次序取与该端点对的可行初速集相交的第一个子盒。每个闭盒的相交条件为紧集投影，极限即给 Borel 选择。

由 (BL15)，任何收敛的经验端点序列对应的路径都趋于扫出后两端间的最优插值。插值随端点连续，由最优配对的紧性和唯一性证明。故与 (LD3) 相同的紧集论证给路径原理。有限代价端点不变于扫出，且插值的两端就是原端点，因而无须再对原像取极小。这证明 (LD7)，也说明路径选择的非唯一性对该尺度无影响。它给的是最短线的统计，没有对给定初速度的任意散射解作概率假设。

#### 从临界慢势到局部状态方程

##### 一　微观胞问题与宏观密度

本章仍在自对偶平面。密度 $r$ 用单位面积的**根数**计，磁感应为 $B=b/2$，$b=1-|\phi|^2$。为避免与此处的 $b$ 混淆，将三角参考原胞面积写为 $b_\triangle=\sqrt3/2$。设
$$
     e(r)=\min_{\mathbb P}\mathbb E_{\mathbb P}[b(0)^2/8],
    \qquad \mathbb E_{\mathbb P}[b(0)]=4\pi r,\quad
                              0\le r\le\lambda_*=\frac1{4\pi}.       \tag{LE1}
$$
密度一般按平均磁通定义，在正常态用饱和值，并不计恒零截面的孤立根。这里取平稳自对偶场律，允许正常态，亦允许混合。可在局部光滑模规范的场空间上取律。因 $0\le b\le1$ 和自对偶方程，局部正则界和紧性同 (L21) 的证明，平稳性及期望约束在极限下保持。真空和正常态的混合实现全部约束值，故最小值存在。$e$ 凸且下半连续，并由
$$
       2\pi^2 r^2\le e(r)\le\pi r/2
$$
及端点取等可知在闭区间上连续。还可由 (L21) 得 $e(r)\ge c_*r$，取外场参数 $\nu\downarrow0$。在某个 $r_0>0$ 以下，(L21)–(L22) 给出
$$
 \begin{gathered}
  e(r)=r(c_*+\widehat\Phi(a)),\quad
      a=(b_\triangle r)^{-1/2},\qquad
  e'(r)=c_*+\widehat\mu(a),\\
  P(r):=r e'(r)-e(r)=-\widehat\Phi'(a)/(2 b_\triangle a),
                       \qquad e''(r)>0 \quad (0< r< r_0).               \tag{LE2}
 \end{gathered}
$$
$e'(0)=c_*,\ P(0)=0$。这里 $P$ 是零温慢势压强，与 (TG2) 的构型体积压强不同。由 (J26)–(J29) 及 (L12) 的端点版本，$e''(r)$ 在零处趋零，$P$ 在任一 $[0,r_1]\subset[0,r_0)$ 上 Lipschitz。具体 $\widehat\Phi,\widehat\Phi',\widehat\Phi''$ 至多为 $C\sqrt a e^{-a}$，$P$ 在真空端比每个正幂都小。


**定理。** 对 $n/L^2\to m>0$，置
$$
            \mathcal E_L(X)=\frac1{8L^2}\int_{\mathbb R^2}b_X^2 .
$$
在宏观磁通 $\nu_L$ 的弱收敛拓扑中，若 $\nu_L\to\nu$ 且质量不遗失，则
$$
        \liminf\mathcal E_L(X_L)\ge\mathcal E(\nu)
                                   :=\int_{\mathbb R^2} e(\nu(y))\,dy. \tag{LE3}
$$
对任意紧支、质量为 $m$、$0\le\nu\le\lambda_*$ 的目标，存在达到等号的恢复列，它的根和磁通经验测度同时收敛到 $\nu$。若给定闭方形 $K$ 且目标支在 $K$ 内，可将根全部限制到 $LK$。对能量本身收敛至 $\mathcal E(\nu)$ 的任意取等列（仅下极限取等时须限制到实现该值的子列），在几乎每个 $y$ 满足 $0<\nu(y)< r_0$ 处，微观局部平移统计的所有子列极限条件律都集中在 (LE2) 指定的三角晶格上，允许方向混合。在真空与饱和处分别为真空和正常态。下面说明这种条件律的精确定义。

**下界。** 在任意有界宏观区域内用 $dy$ 作基测度，将 $y$ 连同以 $Ly$ 为中心观察的物理场取联合测度。由上述局部紧性及对角法抽出局部弱极限，记为 $dy\,\mathbb P_y$。可用场空间上可数稠密的连续函数族先取在 $y$ 上的弱星极限，再以正性和常数归一恢复点态概率律。对物理平移 $v$，将光滑紧支宏观测试平移 $v/L$ 的误差趋零，故几乎处处 $\mathbb P_y$ 平稳，先取有理平移再用连续性。由 (BL1) 其 $b(0)/(4\pi)$ 期望为 $\nu(y)$，其慢势密度期望至少 $e(\nu(y))$。扩大紧窗即得 (LE3)。取等时该非负差几乎处处为零，由 (L22) 的等号分类得所称局部统计。此断言针对每个极限各自几乎处处，不推出整个变化密度区域有同一晶向。


##### 二　从平稳场取有限根模板

证明恢复时不能预设高密度下的全部平稳极小者有统一正隙。先证如下命题。对任一平稳自对偶场律，可在平面上一系列扩大的正方形中读出局部根数密度、平均 $b$ 及平均 $b^2/8$；经共同子列，每个非正常样本（略去零测集）有一对常量 $r_s,e_s$，使缩放后的棋盘各固定小格平均分别趋于 $r_s,4\pi r_s,e_s$。正常样本另取 $r_s=\lambda_*, e_s=1/8$，其根数不在这个断言内。全体的 $r_s,e_s$ 的期望就是原来的磁通密度均值 $\mathbb E b/(4\pi)$ 及慢势密度均值。

对两个有界观测量 $b,b^2/8$ 这是 (L26) 前的二范数平移平均论证。对每个有理矩形同时取子列，使得几乎处处收敛到各自平移不变投影，形状与平移不影响极限。特别对任一固定紧集内的连续测试成立。现在只取非正常事件，其上 $h=-\log|\phi|^2$ 局部为可积对数奇项加光滑余项。零集局部有限，且 $h(0)$ 几乎必有限，由平稳性和 Fubini 定理即可。记放大倍数为 $R$。由平稳性 $R^{-2}h(Ry)\to0$ 在样本与有界 $y$ 区域的乘积测度中依测度成立，无须期望有限。再取子列可令几乎每个样本在每个有界区域内都依测度趋零。


对这些样本还有强局部一范数收敛。确由 $\Delta h\le1$，在每个固定大盘内 $R^{-2} h(Ry)$ 的平均至多为 $R^{-2}h(0)$ 加常数乘盘半径平方。其 Laplace 的正部有统一质量上界，用稍大盘的截断函数分部即可控制负部总质量。因此有 (BL1) 后的局部一范数紧性，依测度极限为零就给强收敛。对方程取分布极限得局部根计数测度在标度 $R^{-2}$ 下趋于 $r_s\,dy$，这同时给出所有边界零测的格及其内部计数。

令 $Q$ 是单位正方形。取这些样本在 $RQ$ 内的全部根 $X_R$，用它们在**全平面**上的有限度临界解。非正常样本有
$$
     b_{X_R}\le b_{\rm sample},\qquad
     \int_{(RQ)^c} b_{X_R}=o(R^2),\qquad
       \frac1{8R^2}\int b_{X_R}^2\to e_s .                           \tag{LE4}
$$
第一式由最大值原理。已选根处对数奇项相消，遗漏的根处样本的 $h$ 趋正无穷，在无穷远处有限度解趋零。第二式用 (BL2)，因 $r_s\mathbf1_Q\le\lambda_*$，扫出不变，边界零测。此结论也适于 $r_s=0$。再由 $\int b_{X_R}=4\pi\#X_R$，盒内两者差的一范数为 $o(R^2)$。平方函数在 $[0,1]$ 上 Lipschitz，即得第三式。若样本恰为正常态，直接在盒内选取逼近 $\lambda_*\mathbf1_Q$ 的规则网格，第二式仍由 (BL2) 给出。盒内 $b\le1$ 及积分收敛使之在平均一范数中趋一，故第三式亦成立。


##### 三　拼接与精确粒子数

若在不交方盒 $Q_i$ 中各取一组 $X_i$，令 $X=\bigcup_i X_i$。增点只会增大 $b$，故
$$
      \int b_X^2\le\sum_i\int b_{X_i}^2+
                                  2\sum_i\int_{Q_i^c} b_{X_i}.        \tag{LE5}
$$
确将 $b_X$ 与逐盒放入的 $b_{X_i}\mathbf1_{Q_i}$ 之和比较，差非负且其一范数正是漏出的总量。此式不需要盒之间留出空带。

对 (LE1) 在给定 $r$ 的极小律，样本数对 $(r_s,e_s)$ 有界，期望为 $(r,e(r))$。对任意容许误差，取有限个上述良好样本的有理凸组合，使这两个平均同时逼近期望。在同一充分大的固定 $R$ 取 (LE4) 的有限模板，漏出面积比及两种平均误差都足够小。按有理比例将它们拼成一块可重复的大方盒，可将公分母增至完全平方数。在放大的宏观方格中以这些大方盒铺满，外层不足一块的边带留空。先令 $L$ 趋无穷，大方盒尺寸相对 $L$ 趋零。由 (LE5) 得常密度的能量上界，经验根测度按这些平均数收敛。

一般紧支密度先在包含支集的正方形内用有限方格的平均值逼近。一范数收敛及 $e$ 的一致连续性给能量积分收敛。对各格作上段构造，再用 (LE5) 对全部小模板一次比较。按误差对角取列得经验测度趋于目标，能量上极限不超过所需积分。点数与 $n$ 相差 $o(L^2)$。多点时删除，少点时在盒内任意补上。每次单点变动的 $b$ 增减都有固定符号且总变化 $4\pi$，故平方积分代价至多 $8\pi$。这些校正不影响极限。最后由 (BL2) 得磁通收敛。此证涵盖所有密度，只有低密度部分用到了 (LE2) 的显式分类。


##### 四　度量最小化的时间步

下面的离散演化没有盒边界。对固定正步长 $\tau$，在整个 $\mathcal M_n$ 上递推
$$
     X_L^{j+1}\in\operatorname*{argmin}_X
        \left\{\mathcal E_L(X)+
                   \frac{d_{\mathsf g}(X,X_L^j)^2}{2\tau L^4}\right\}.
                                                                        \tag{LE6}
$$
相当于对未放缩的临界慢势用物理步长 $\tau L^2$。允许每步全局极小化有多解。取起始根经验测度趋于有界支集密度 $\rho^0$，支集放缩后统一有界，$0\le\rho^0\le r_1< r_0$，质量 $m$。则对任一固定步数，根与磁通经验测度均在弱收敛并二阶矩收敛的意义下趋于**同一**递推
$$
   \rho^{j+1}=\operatorname*{argmin}_{0\le\rho\le\lambda_*,\ \int\rho=m}
        \left\{ \int e(\rho)+
                 \frac{\pi W_2(\rho,\rho^j)^2}{2\tau}\right\},
         \qquad \|\rho^{j+1}\|_\infty\le\|\rho^j\|_\infty .            \tag{LE7}
$$
每个正步能量、度量代价均单独收敛，每步的微观极限亦有 (LE3) 的三角分类。只要求起点有指定宏观极限，不要求起点的微观能量收敛至最小值。

先证 (LE7) 的性质。取二阶矩有限的输入 $\sigma$，$M=\|\sigma\|_\infty\le r_1$。同一密度试探给代价有界，故极小化列二阶矩有界，弱紧，极限密度仍有相同的先验上限 $\lambda_*$。成本下半连续由配对紧性，凸能量积分的下半连续由有限方格 Jensen 不等式再在各有界窗内细分即得。


若极小者在正面积上超过 $M$，选 $M< r< r_0$ 使 $A=\{\rho>r\}$ 有正面积，则 $\rho(A)>\sigma(A)$。从 $\sigma$ 到 $\rho$ 的最优配对必有正质量从 $A^c$ 进入 $A$。将这部分的一个固定小比例改成原地不动。终点密度移入 $A^c$ 的增量至多为该比例乘 $M$，从 $A$ 移出的量至多为该比例乘 $\rho$，故仍可行。为使能量比较没有阈值穿越，只取起点 $\rho\le r$、终点 $\rho\ge r+\delta$ 的正质量部分，并使终点减量后仍至少 $r+2\delta/3$、起点增量后至多 $r+\delta/3$。这样的 $\delta>0$ 由可数并取得，比例可用 $\lambda_*$ 统一选取。由凸性能量不增，平方成本严格减少，矛盾。故极小者均受 $M$ 控制，进而由该区间上 $e$ 的严格凸性和平方配对成本对边缘的凸性得唯一。

有限 $L$ 的极小者存在，因为固定 $n$ 的距离球紧且慢势连续。假定前一步的两种经验测度已经二阶矩收敛。新步用不动试探及 $0\le\mathcal E_L\le\pi n/(2L^2)$，由 (BL6) 得磁通二阶矩有界。提取磁通弱极限，用 (LE3) 和平方成本下半连续即得 (LE7) 的下界。此处 (BL6) 左端逐个构型成立，无须统一有界的放缩根支集。上界先用任意紧支竞争密度及 (LE3) 的恢复列，再用 (BL6) 右端和上一步的根测度收敛。一般竞争者由紧支竞争者在两项上逼近。确截断半径 $R$ 外的质量，均匀铺在 $R$ 至 $2R$ 的空出环带中，代价在二阶矩尺度上由二阶尾控制，能量变化至多常数乘尾质量。


于是磁通弱极限是唯一极小者，能量和度量代价分开达到下界。磁通平方配对成本也收敛。由前一步二阶尾一致可积及配对成本收敛，新步同样有二阶矩收敛。具体取弱收敛的最优配对子列，其极限已最优，故 $|x-y|^2$ 一致可积。合并 $|x|^2$ 的同一性质即可控制 $|y|^2$。

还须把磁通极限传回根。对每个 $L$ 有
$$
      \int |y|^2d\mu_L\le\int |y|^2\nu_L(y)\,dy                       \tag{LE8}
$$
由 (PC7) 的二阶矩式。故根测度弱紧。即使没有统一支集，$\int U_L$ 仍一致有界，局部一范数紧性同 (BL2)，极限有 $\nu=\lambda_*$ 于势的正集。现 $\nu\le r_1<\lambda_*$，故势极限必为零。分布方程给出根测度有同一弱极限，(LE8) 和矩的下半连续性进一步夹出二阶矩收敛。归纳完成。初步的磁通极限由 (BL2) 给出。这一步也解释了为何稀薄范围内无需为 (LE6) 添设任何人工盒壁或粒子间隔条件。

### 第十一卷　宏观扩散、对数前沿及次阶剖面

#### 三角胞状态方程所决定的非线性扩散

##### 一　极限的次序

保持 (LE6) 的初值与 $\|\rho^0\|_\infty\le r_1< r_0$，先在每个固定宏观步长 $\tau>0$ 下令 $L\to\infty$，再令 $\tau\downarrow0$。对正时刻取右端格值，即 $(j-1)\tau< t\le j\tau$ 用 $\rho^j$。极限是全平面方程
$$
 \boxed{\qquad
      \partial_t\rho=\pi^{-1}\Delta P(\rho),\qquad
      P(r)=-\frac{\widehat\Phi'((b_\triangle r)^{-1/2})}
                   {2b_\triangle (b_\triangle r)^{-1/2}}\quad(0< r\le r_1),
                      \qquad P(0)=0 .
 \qquad}                                                              \tag{DD1}
$$
在 $0\le\rho\le r_1$、质量 $m$、局部时间二阶矩有界、$P(\rho)\in L^2_{\rm loc}([0,\infty);H^1)$ 及以给定初值弱连续的分布解类中，解唯一。宏观步函数在每个有界时间区间上于 $W_2$ 及 $L^1$ 一致收敛。原构型的根与磁通测度在此先后极限下于 $W_2$ 一致收敛，比较时先调回质量 $m$。每个正时刻有 (LE3) 的三角局部统计。结论也适用于两参数按足够慢的对角取列，具体在末节说明。

强一范数收敛只指宏观步函数。事实上在正的稀薄区，按 (LE3) 的局部统计，微观磁通密度 $b/(4\pi)$ 的局部方差为 $8e(r)/(4\pi)^2-r^2>0$，严格性来自非恒定三角胞。以有界区域内密度的平方作测试即可排除该处的微观强一范数收敛。

这里的第一步是全局度量最小化。并未交换两个极限，也没有把 (DD1) 当成未离散的多涡旋常微分方程、带惯性场方程或 (H1) 在相同时间上的直接极限。与 (CB1) 相比，(DD1) 允许每一步重新选择晶格取向和局部标号，保存的是密度。


##### 二　每一步的弱方程与作用量

记 $d_j=W_2(\rho^j,\rho^{j-1})$，$\pi_j$ 为从新密度（坐标 $x$）到旧密度（坐标 $y$）的最优计划，$E_j=\int e(\rho^j)$。由极小化和不动竞争，
$$
        E_j+\frac{\pi}{2\tau}d_j^2\le E_{j-1},\qquad
             \sum_{j\ge1}d_j^2/\tau\le 2E_0/\pi .                    \tag{DD2}
$$
对光滑紧支向量场 $\xi$，用 $x\mapsto x+s\xi(x)$ 改变新密度。因真密度与上限间有固定正裕量，$s$ 足够小时仍在 (LE2) 范围。Jacobian 换元给内能导数 $-\int P(\rho^j)\operatorname{div}\xi$，平方距离用推送原配对作上界，正负变化都可用。故
$$
    \int P(\rho^j)\operatorname{div}\xi
           =\frac{\pi}{\tau}\int(x-y)\cdot\xi(x)\,d\pi_j(x,y),\qquad
    \|\nabla P(\rho^j)\|_2\le\frac{\pi\sqrt{r_1}}{\tau}d_j .           \tag{DD3}
$$
后一式由 Cauchy 不等式。由此还有
$$
    \sum_j\tau\int\frac{|\nabla P(\rho^j)|^2}{\rho^j}
                        \le 2\pi E_0 .                              \tag{DD4}
$$
具体对右边取 $L^2(\rho^j)$ 的对偶界即得，真空处商取零，分布梯度在那里为零。对光滑标量 $\varphi$，取 $\xi=\nabla\varphi$，对 $\varphi(y)$ 在 $x$ 处展开，得到
$$
 \left|\int\varphi(\rho^j-\rho^{j-1})
       -\frac{\tau}{\pi}\int(\Delta\varphi)P(\rho^j)\right|
                      \le\tfrac12\|D^2\varphi\|_\infty d_j^2 .        \tag{DD5}
$$


由 (DD2) 和三角不等式，记步函数为 $\rho_\tau$，则
$$
     W_2(\rho_\tau(s),\rho_\tau(t))\le C\sqrt{|s-t|+\tau}.             \tag{DD6}
$$
因此二阶矩在固定时间区间上有界。用截断逼近 $\xi=2x$，由 (DD3) 还得到精确式
$$
  M_j-M_{j-1}=\frac{4\tau}{\pi}\int P(\rho^j)-d_j^2,\qquad
                   M_j=\int |x|^2\rho^j .                            \tag{DD7}
$$
紧支截断的导数可一致有界，$P(\rho^j)\le C\rho^j$，故无边界贡献。

##### 三　真空附近的紧性和唯一性

对给定 $T$，由测度弱紧性及 (DD6) 对每个趋零步长列可取子列，在 $[0,T]$ 上一致弱收敛到弱连续的 $0\le\rho\le r_1$，质量为 $m$。例如先取有理时刻和可数稠密紧支测试，再用 (DD6) 的 Lipschitz 测试估计及二阶矩界。还有
$$
       \rho_\tau\longrightarrow\rho
              \quad\text{于 } L^1([0,T]\times\mathbb R^2).           \tag{DD8}
$$
确因 (DD3) 的时间平方和，对空间平移 $v$，$P(\rho_\tau)(x+v)-P(\rho_\tau)(x)$ 的时空二范数至多 $C|v|$。在 $[0,r_1]$ 上 $P$ 连续严格递增，逆一致连续。在有界时空窗内，先取任意小正阈值，在压力差低于阈值处用逆的连续性，在其余集用 Chebyshev 不等式，即得密度差的一范数一致趋零。二阶矩控制尾部。因此空间磨光误差一致趋零，而固定磨光尺度由一致弱收敛在紧集一致收敛，给出 (DD8)。不需要在零密度处对 $P'$ 取正下界。


由 (DD8) 和 $P$ 在所用区间的 Lipschitz 性，有现成的压力强一范数收敛。用 (DD2) 在 (DD5) 中求和得 (DD1)，并有初值。弱下半连续性给压力的 $L^2_t H^1$ 界。用 $\varphi=|x|^2$ 的紧支截断在极限方程中测试，得
$$
          M(t)=M(0)+\frac4\pi\int_0^t\!\!\int P(\rho) .               \tag{DD9}
$$
与 (DD7) 比较给二阶矩在全时间区间上一致收敛，故由任取收敛时间子列的判据及二阶矩连续性，收敛提升为一致 $W_2$ 收敛。

设两个解的密度差为 $w$，压力差为 $q$。记 $u=(1-\Delta)^{-1}w$。二者时间导数在 $L^2_t H^{-1}$ 意义下按原方程配对，得
$$
     \frac{\pi}{2}\frac d{dt}\|w\|_{H^{-1}}^2
            =\int q u-\int q w\le C\|w\|_{H^{-1}}^2 .
$$
确 $|q|^2\le\operatorname{Lip}(P)\,qw$，可用 Young 不等式，且 $\|u\|_2\le\|w\|_{H^{-1}}$。平方范数微分可先对时间磨光再取极限。由初值唯一，收敛对全列成立。

##### 四　时间连续性与准确耗散

有能量恒等式
$$
  E(t)+\frac1\pi\int_0^t\!\!\int
               \frac{|\nabla P(\rho)|^2}{\rho}
     =E(0),\qquad E(t)=\int e(\rho(t)).                               \tag{DD10}
$$
为证，先令 $f_\delta(0)=f_\delta'(0)=0$，
$$
            f_\delta'(r)=\int_0^r\frac{P'(s)}{s+\delta}\,ds .
$$
则 $f_\delta'$ 为 $P$ 的 Lipschitz 函数，$f_\delta'(\rho)\in L^2_t H^1$ 且梯度为 $\nabla P/(\rho+\delta)$。


这里详细交代时间链式法则。以 $F_\delta(t)=\int f_\delta(\rho(t))$，由凸性，$F_\delta(t+h)-F_\delta(t)$ 夹在密度差分别与两端 $f_\delta'$ 的配对之间。取正光滑时间测试，除以 $h>0$ 后积分。差商在内区间于 $L^2_tH^{-1}$ 趋向 $\partial_t\rho$，由时间平移连续性两端对偶因子均于 $L^2_tH^1$ 趋向 $f_\delta'(\rho)$。故 $F_\delta$ 有绝对连续代表，导数为
$-\pi^{-1}\int|\nabla P|^2/(\rho+\delta)$。

代表在每个给定时刻等于原积分。确由弱下半连续性，原积分至多为代表值。反向取趋于该时刻 $t$ 的一般时刻 $s$，使 $\sqrt{|s-t|}\|f_\delta'(\rho(s))\|_{H^1}$ 有界，可在单侧小环区间用平均值选取。由时间导数平方可积性，$\|\rho(t)-\rho(s)\|_{H^{-1}}=o(\sqrt{|t-s|})$。用 $s$ 处的支撑线不等式即可，端点亦同。令 $\delta\downarrow0$，$f_\delta(r)\uparrow e(r)-c_* r$，梯度被积项单调收敛，得到 (DD10)。真空上按零定义，由该恒等式或 Sobolev 函数常值集的梯度性质均可看出。

因此 $E(t)$ 连续。离散步函数的能量单调不增，由 (DD8) 及 $e$ 的 Lipschitz 性在时间一范数中收敛到它，故在 $[0,T]$ 上一致收敛。确可在稍长区间上取收敛稠密网，再用单调性夹逼，零点用共同初值。


对任意 $t_\tau\to t$，$\rho_\tau(t_\tau)$ 弱收敛且能量趋于 $E(t)$，这给强一范数收敛。确取它和 $\rho(t)$ 的平均密度，利用能量弱下半连续性，凸性差
$$
    \int\left\{\frac{e(\rho_\tau)+e(\rho)}2-
                      e((\rho_\tau+\rho)/2)\right\}
$$
趋零。当两密度相差至少任意固定 $\delta>0$，严格凸性在紧密度区间上给被积量严格正下界。再用二阶矩控制尾部即得。对极限解的两个相邻时刻同样成立，这就给出一致 $L^1$ 收敛。

##### 五　每个微观时间步是否损失一半耗散

(DD2) 中出现 $1/2$，直接取下极限并不能保证量化到全部耗散。事实上有
$$
    \lim_{\tau\downarrow0}\sum_{j=1}^{\lceil T/\tau\rceil}
              \frac{d_j^2}{\tau}
           =\frac{1}{\pi^2}\int_0^T\!\!\int\frac{|\nabla P(\rho)|^2}{\rho}.
                                                                         \tag{DD11}
$$
为证，以同一上步输入，在每个区间内还对 $0< s\le\tau$ 解一次步长为 $s$ 的 (LE7)，记输出为 $\rho_{j,s}$，移动距离为 $d_j(s)$。若 $F_j(s)$ 表示最小值，则
$$
       E_{j-1}-E_j
            =\frac{\pi d_j^2}{2\tau}
                +\frac\pi2\int_0^\tau\frac{d_j(s)^2}{s^2}\,ds .       \tag{DD12}
$$
确对任意两个正步长，将最优者互为试探，得 $d_j(s)$ 单调不减且 $F_j$ 在内区间局部 Lipschitz，几乎处处导数为 $-\pi d_j(s)^2/(2s^2)$。$s\downarrow0$ 时不动试探给 $d_j(s)\to0$，由能量下半连续性得 $F_j(s)\to E_{j-1}$。积分即得。


记 $\widetilde\rho_\tau((j-1)\tau+s)=\rho_{j,s}$。在 $s>0$ 它弱连续，由相邻步长的极小化、紧性和极小者唯一性即得。能量与距离亦各自连续，因其和连续且均下半连续。在 $s\downarrow0$ 的端点同样成立。因此它可测，亦可由严格凸性一并得到局部一范数连续性。由 $d_j(s)\le d_j(\tau)$ 它和原步函数的 $W_2$ 差一致趋零。其能量夹在 $E_j,E_{j-1}$ 之间，由 (DD10) 后的严格凸性论证，亦在 $L^1$ 中一致收敛。

(DD3)–(DD4) 对中间步长也成立。对 $\widetilde\rho_\tau$ 和 $\rho_\tau$ 分别应用，利用
$$
   \int_0^T\!\!\int\frac{|\nabla P(u)|^2}{u}
       =\sup_{\xi}\int_0^T\!\!\int
                    (-2P(u)\operatorname{div}\xi-u|\xi|^2)
$$
的下半连续性，得 (DD12) 求和后右端两个项的下极限各至少为 (DD10) 耗散的一半。上式测试为光滑时空紧支向量场，由平方配方及有限测度 $u\,dx\,dt$ 下二范数稠密性即得。左边恰收敛到全部耗散，所以两项均收敛，(DD11) 得证。这个论证没有用对所有实二平面的曲率号或全局测地凸性。

##### 六　返回临界涡旋

对每个固定 $\tau$，在任意有界时间窗只有有限个 (LE6) 的步，由 (LE7) 可同时取 $L\to\infty$。故 (DD11) 还给出
$$
 \lim_{\tau\downarrow0}\lim_{L\to\infty}
       \sum_{j=1}^{\lceil T/\tau\rceil}
        \frac{d_{\mathsf g}(X_L^j,X_L^{j-1})^2}{\tau L^4}
       =\frac1\pi\int_0^T\!\!\int
                            \frac{|\nabla P(\rho)|^2}{\rho}.           \tag{DD13}
$$


对任意选定的步长序列 $\tau_k\downarrow0$，可逐项取阈值 $L_k$ 使 $L\ge L_k$ 时到第 $k$ 个宏观时间单位为止，各步根与磁通的归一化距离误差、正步能量误差以及作用量各前缀和误差至多 $1/k$。这里比较的是每个固定 $k$ 与其 (LE7) 离散值，微观极小者可任意选取，因若某步某种选法不一致，可取反例子列，与 (LE7) 的归纳矛盾。故沿上述对角线仍有 (DD1) 和 (DD13)。对任意 $t_k\to t>0$，正步时能量收敛到 $E(t)$，同时放缩磁通收敛到 $\rho(t)$，由 (LE3) 仍给几乎处处的低场三角局部统计。在零密度点为真空。这一对角线陈述没有给出两个参数之间的显式相对速率。

#### 真空边缘、对数扩散和次阶半径

##### 一　结论

在 (DD1) 的宏观时间 $t$ 内取任意紧支初值 $0\le \rho^0\le r_1$，质量 $m>0$。本章取 $r_1$ 足够小，仍为固定正数。无需径向或连通支集。记
$$
   a(u)=(b_\triangle u)^{-1/2},\quad
   S(t)=\log t+\tfrac12\log\log t,\qquad
   R_m=\sqrt{b_\triangle m/\pi}.
$$
$\operatorname{supp}\rho$ 指测度支集。则存在常数 $C$ 使对所有充分大 $t$ 有
$$
 \begin{split}
  B(0,R_m S(t)-C)&\ \subset\ \operatorname{supp}\rho(t)
                    \ \subset\ B(0,R_m S(t)+C),\\
       a(\|\rho(t)\|_\infty)&= S(t)+O(1),\\
  \left\| S(t)^2 \rho(t,S(t)\,\cdot)-
        b_\triangle^{-1}\mathbf1_{\{|\cdot|< R_m\}}\right\|_1
                                      &\le C/S(t).                    \tag{FR1}
 \end{split}
$$
可任取固定空间原点，常数允许依赖初值。特别有限传播指每一有界时间窗内支集有界，不要求支集半径在初始时刻为 Lipschitz 函数，并有对数量级的扩张。这里先取 (DD1) 的极限再取长时间，不给单个有限度构型的最大根半径作同样断言。

##### 二　压强变量

为免混淆，置
$$
     A(u)=P(u)/\pi,\quad
     v(u)=(e'(u)-c_*)/\pi,\quad
     D(v)=A'(u)=u v'(u),\quad u=U(v).
$$
这里 $U$ 为速度势 $v$ 的反函数。则 $\rho_t=\Delta A(\rho)$，$\nabla A(u)=u\nabla v$，正密度内的速度势方程为
$$
                  v_t=|\nabla v|^2+D(v)\Delta v .
$$


在 $u\downarrow0$ 时，有常数 $c_0>0$ 使
$$
   v=c_0 a^{3/2}e^{-a}(1+O(1/a)),\qquad
   \frac{D(v)}v=\frac a2-\frac34+O(1/a),\qquad
            \frac d{da}\left(\frac{D(v)}v\right)=\tfrac12+O(1/a).
                                                                         \tag{FR2}
$$
确由 (LE2)，$v=(\widehat\Phi-a\widehat\Phi'/2)/\pi$。由 (EA4)、(EA16)，$\widehat\Phi$ 及至三阶导数等于三倍最近邻
$$
     (A'_1-D'_1)K_0(a)+A_1 aK_1(a)/2
$$
的相应项加严格指数余量。这里 $A_1,D_1$ 沿用 (J1) 的两体尾系数。可在 (EA4) 中固定大格距作基点，对 $aI$ 的常数斜率微分，先用归一化的统一有限阶界再取自对偶端点。因 $K_1/K_0=1+1/(2a)+O(a^{-2})$ 及两函数的微分递推，$\partial_a\log v=-1+3/(2a)+O(a^{-2})$，再微分为 $O(a^{-2})$。所用的比值二项展开亦由对 $K_0(a)=\int_0^\infty e^{-a\cosh r}dr$ 及其负导数作 $s=\sqrt{2a(\cosh r-1)}$ 换元，对共同权 $(1+s^2/(4a))^{-1/2}$ 展开到一次并用高斯矩控制余项得到。由于 $D/v=-(a/2)\partial_a\log v$，即得 (FR2)。固定 $r_1$ 足够小，使 $D(v)/v$ 在 $0< v\le v(2r_1)$ 上严格递减、$D(v)>0$，并使 $2r_1< r_0$。


##### 三　比较与粗支集界

给出比较原理的细节，因为零密度处没有严格抛物性。两个解之差 $w$ 满足 $w_t=\Delta(q w)$，差商 $q$ 可测且在 $[0,C]$。一方为下解、一方为上解时用 $\le$。对有界非负、质量在有限时间有界、$L^1$ 连续的解及下述上解，若初始 $w\le0$ 则此序保持。对一解和它关于某直线的反射之差，在该线一侧的初始序也保持。

确在终时取光滑紧支非负测试 $\psi$，用光滑 $0<\epsilon_j\le q_j\le C+1$ 逼近，使
$\int |w|^2(q-q_j)^2/q_j\to0$
于所取时间段。可先加 $\epsilon_j\downarrow0$ 后在有限测度 $|w|^2\,dx\,dt$ 中足够精确地磨光。反射时取偶系数及测试的奇延拓。解倒向问题 $\varphi_t+q_j\Delta\varphi=0$，$\varphi(T)=\psi$，则 $\varphi$ 在全平面或指定半平面非负（后一情形为奇函数），且
$$
     \|\varphi\|_\infty\le\|\psi\|_\infty,\qquad
     \int q_j|\Delta\varphi|^2\le\tfrac12\int|\nabla\psi|^2 .
$$
例如反转时间，用常系数 $\lambda=C+1$ 的热方程迭代，把 $(q_j-\lambda)\Delta\varphi$ 当右端。零初值热方程从右端到 $\Delta\varphi$ 的时空二范数算子界至多 $1/\lambda$，由乘以 $-\Delta\varphi$ 得到。故每个 $j$ 均为严格压缩。高阶由微分迭代得出，系数的各阶导数可对固定 $j$ 取有界。相同乘子给显示的能量界，最大值原理亦可用负部测试和有界的 $\nabla q_j$ 证明。


对差方程用此测试，先取空间截断再以 $w,qw$ 的时空二范数界去掉，得终端配对不超过
$\int|w||q-q_j||\Delta\varphi|=o(1)$。半平面情形在全平面测试两个实际解的差，端点配对是半平面配对的两倍。因时间连续，这些序对每个固定时刻按几乎处处成立。

考虑速度势抛物线
$$
     v(t,x)=a_0(t)(1-|x|^2/R(t)^2)_+,\qquad
         R'=2a_0/R,\qquad a_0'=-4 a_0 D(a_0)/R^2 .                   \tag{FR3}
$$
此处 $a_0$ 是势的峰值，勿与 $a(u)$ 混同。在正集内，速度势方程左边减右边等于
$$
    (v/a_0)a_0'+4 a_0 D(v)/R^2\ge0 .
$$
故 $U(v)$ 为密度上解。跨自由边界没有奇异源，因为 $U(0)=0$，法向通量为 $U(v)\partial_n v$ 亦趋零。更具体地可先在 $v>\epsilon$ 上分部，有限时间内该等值圆的长度和速度一致有界，令 $\epsilon\downarrow0$ 时边界项均消失。径向梯度虽可无界，但 $U'$ 在有限势区间可积。取初峰 $v(2r_1)$，初始半径充分大使 $U(v)$ 覆盖初值。由比较这同时给出有限传播和最大密度上界。


由 (FR3)，$R^2 U(a_0)$ 恒定。令 $a=a(U(a_0))$，则 $R=C_0 a$，从而
$$
    \frac{dt}{da}=\frac{C_0^2 a}{2v(1/(b_\triangle a^2))}
                 \asymp a^{-1/2}e^a .
$$
积分后 $\log t=a-\tfrac12\log a+O(1)$，即 $a=S(t)+O(1)$。由此已有
$$
      a(\|\rho(t)\|_\infty)\ge S(t)-C,\qquad
             \operatorname{supp}\rho(t)\subset B(0,C_1 S(t)).        \tag{FR4}
$$
但 $C_1$ 可能远大于 $R_m$，不能用这一比较直接读出精确前沿。

##### 四　反射与径向覆盖

设初始支集包含于 $B(0,R_0)$。任取一条不交此球的直线，关于它作反射，外侧密度不大于其反射像，因初始外侧为零。于是对同一固定时刻的任意两个 Lebesgue 点，
$$
        |x|>|y|+2R_0\quad\Longrightarrow\quad \rho(t,x)\le\rho(t,y).
                                                                         \tag{FR5}
$$
确取两点的垂直平分线，它到原点的距离至少为 $(|x|-|y|)/2$，对小球平均后取极限即可。这也表明若最大支集半径为 $R_*(t)$ 且超过 $2R_0$，则半径 $R_*(t)-2R_0$ 的开球均在支集内。

令
$$
     g_t(r)=\operatorname*{ess\,sup}_{|x|>r}\rho(t,x),\qquad
     m_t=\int_{\mathbb R^2} g_t(|x|)\,dx .
$$
此非增覆盖几乎处处支配 $\rho$，由 Lebesgue 点的小半球平均即可，且 $g_t(|y|+2R_0)\le\rho(t,y)$ 几乎处处。因此
$$
                   m\le m_t\le m+C/S(t) .                            \tag{FR6}
$$
确比较 $2\pi r\,dr$ 与向外平移 $2R_0$ 的权，损失至多 $C(R_0^2+R_0 R_*(t))\|\rho(t)\|_\infty$，用 (FR4) 即得。


##### 五　保持质量的外部累积比较

现在构造另一种比较函数，仍取
$$
    v=a_0(t)(1-|x|^2/R(t)^2)_+,\quad R'=2a_0/R,\quad
          \pi R^2\int_0^1 U(a_0 z)\,dz=M .                           \tag{FR7}
$$
$M$ 为固定质量，后一式唯一确定 $a_0$，初始 $R$ 取大。这里没有要求此剖面逐点为上解。置 $\bar u=U(v)$。在其正集内
$$
  \bar u_t-\Delta A(\bar u)
       =U'(v)\,v\left[\frac{a_0'}{a_0}+
                            \frac{4a_0}{R^2}\frac{D(v)}v\right].
$$
方括号沿半径递增，且整平面积分的残差等于零，由 (FR7) 和边缘零通量得到。故每个外圆域上的残差积分非负。

令 $u$ 为质量同为 $M$ 的径向真解，令 $\xi=\pi |x|^2$，$W(t,\xi)=\int_\xi^\infty (u-\bar u)\,d\xi'$。若初始 $W\le0$，则始终 $W\le0$。确径向方程在面积坐标中为 $u_t=4\pi\partial_\xi(\xi\partial_\xi A(u))$，故在 $\xi>0$ 上有
$$
     W_t\le-4\pi \xi\partial_\xi(A(u)-A(\bar u))
                  =4\pi\xi \partial_\xi(q W_\xi),                    \tag{FR8}
$$
其中 $q\ge0$ 为原差商。以 $W_+/\xi$ 测试即得
$$
        \frac12\frac d{dt}\int_0^\infty\frac{W_+^2}{\xi}\,d\xi
                         \le-4\pi\int_0^\infty q|(\partial_\xi W_+)|^2d\xi .
$$


为严谨起见，先在 $\xi$ 的正紧区间作时间积分。因 $\nabla A(u)$ 时空局部平方可积，且剖面残差的绝对积分在有限时间上有界，$W_t$ 在这些区间是局部可积函数，空间 Lipschitz 界来自密度有界。径向方程的积分常数可在有限时间共同支集外取零，由 (FR3) 比较可得这种支集。故可用绝对连续链式法则，空间分部中的 $q W_\xi=-(A(u)-A(\bar u))$ 有正确的弱导数。再把零点截断去掉，因两质量相同，$|W|\le C\xi$，$q W_\xi$ 有界，在 $[\delta,2\delta]$ 上微分截断的总误差至多 $C\delta$。因此 (FR8) 给出所述比较，对每个时刻均成立。特别真解支集被 (FR7) 的半径控制。

##### 六　校准质量与时间

对 (FR7)，仍记 $a=a(U(a_0))$。当 $a$ 大时
$$
       \int_0^1 U(a_0 z)\,dz
                =\frac1{b_\triangle a^2}(1+O(1/a)).
$$
上界由单调性，下界因 (FR2) 给 $-d\log v/da\ge1/2$，将 $a_0$ 乘 $z$ 时 $a$ 最多增加 $2|\log z|$，对 $0< z<1$ 积分即可。于是
$$
  R=R_M a+O(1),\qquad R_M=\sqrt{b_\triangle M/\pi},
       \qquad \frac{dt}{dR}=\frac R{2a_0}
                          \asymp R^{-1/2} e^{R/R_M}.                  \tag{FR9}
$$
这些常数对在正紧区间内的 $M$ 一致。没有对含 $O(1)$ 的半径关系再作微分。


给定很大的终时 $T$，在 $t_0=T^\alpha$ 处重新出发，固定 $0<\alpha<1$ 足够小，使 (FR4) 给
$R_*(t_0)\le R_m\log T/4$。
从 $g_{t_0}$ 出发取质量 $M=m_{t_0}$ 的径向真解。这里 (DD1) 的构造也适用于任意有界紧支且在密度限内的初值，取逼近的初始根列即可。唯一性给径向性，比较给该解在以后支配原解。

将 (FR7) 的起始半径设为 $R_{\rm in}=R_m\log T/2$。其初始密度峰值至多 $2 M/(\pi R_{\rm in}^2)$，由 (FR9) 前的平均界得到。记 $S_0=R_*(t_0)$，非增的 $g_{t_0}$ 在任意半径 $r\le S_0$ 的圆内至少有质量 $M r^2/S_0^2$，比 (FR7) 该圆内的质量还大。更大的圆内已含其全部质量。因此外部比较的初始条件成立。到终时 $T$，有
$$
      R_*(T)\le R(T)\le R_M S(T)+O(1) .
$$
最后一个上界由 (FR9) 在半径末端一个单位区间上积分即得。若半径尚未超过 $R_{\rm in}+1$，则更加直接。因 (FR6) 有 $M=m+O(1/\log T)$，故上界中的 $R_M$ 可换为 $R_m$，只多有界误差。


反向由质量及 (FR4)，
$$
       R_*(T)\ge \sqrt{\frac m{\pi\|\rho(T)\|_\infty}}
                    =R_m a(\|\rho(T)\|_\infty)\ge R_m S(T)-C.
$$
结合 (FR5) 得支集和最大值两式。最后在 $S(T)$ 放缩后的固定极限盘内，密度超过 $1/b_\triangle$ 的部分至多为 $C/S(T)$，盘外可能的支集只有同阶面积且密度有界。两者质量相等，故一范数误差亦为此阶。这证明 (FR1)。

特别，$\tfrac12\log\log t$ 的系数来自临界两体尺度导数产生的 $a^{3/2}$ 前因子及 $dt/dR$ 中的一个长度幂。若只保留指数衰减率，主对数尺度仍可见，但不能从中读出次项。

#### 对数时间中的压强剖面和耗散

##### 一　剖面定理

在 (FR1) 的假设下，令
$$
 \begin{gathered}
   s=\log t,\quad S=s+\tfrac12\log s,\qquad u(s,y)=S^2\rho(t,Sy),\\
   p_s(r)=t S\,A(r/S^2),\quad p=p_s(u),\qquad
   u_0=b_\triangle^{-1}\mathbf1_{\{|y|< R_m\}},\\
       p_0(y)=\frac{(R_m^2-|y|^2)_+}{2b_\triangle},\qquad
                         B_0=\int |y|^2u_0\,dy=m R_m^2/2 .
 \end{gathered}
$$
此处 $p_s$ 下标表示参数，$p_0$ 单独表示目标剖面。即使已知密度一范数误差为 $O(1/S)$，也不能把它直接代入指数退化的压力函数。实际有
$$
      \|p-p_0\|_2\le C S^{-1/4},\qquad
      \frac t\pi(E(t)-c_*m)\longrightarrow B_0,                       \tag{PF1}
$$
并且
$$
 \int_s^{s+1}\!\!\int
           \frac{|\nabla p+yu|^2}{u}\,dy\,d\sigma=O(S(s)^{-1/2}) .    \tag{PF2}
$$
其中时间积分内用 $\sigma$ 处的变量，真空上取零。(PF2) 给出带密度权的速度场在单位对数时间窗内趋于线性扩张。具体写为
$$
 V(t,x)=-\nabla_x A(\rho)/\rho,\qquad
 -\nabla_y p/u=t V(t,Sy),\qquad
 D_s=\int u\,|t V(t,Sy)-y|^2.
$$
在共同移动坐标 $y$ 中真正的对数时间速度是 $(tV-S'y)/S$。所有商只在正密度上计算，再于真空延零。PF1 是每个充分大时刻的压强范数估计。PF2 是时间积分结论，未给每一时刻的速度梯度或界面法向速度。由此也有
$\int_s^{s+1}\int |\nabla p|^2/u\to B_0$。


##### 二　冻结时刻的自由能

记 $b=b_\triangle$，在本章不再指模亏。令
$$
 f_s(r)=\frac{t S^2}\pi\{e(r/S^2)-c_*r/S^2\},\qquad
 \mathcal F_s(w)=\int f_s(w)+\frac S2\left(\int |y|^2 w-B_0\right).
$$
于是
$$
  f_s'(r)=t v(r/S^2),\qquad r f_s'(r)-f_s(r)=S p_s(r).
$$
与 $u$ 质量相同的径向试探
$$
 u_*(y)= S^2 U\left(\frac S{2t}(R_s^2-|y|^2)_+\right)
$$
以质量条件定 $R_s$。有
$$
 \begin{split}
 R_s&=R_m+O(1/S),\qquad \|u_*-u_0\|_1=O(1/S),\\
 \sup u_*,\ \sup u&\le b^{-1}+C/S,\qquad
                 |p_s(u_*)-p_0|\le C/S .                             \tag{PF3}
 \end{split}
$$
确先将候选半径 $R$ 放在 $[R_m/2,2R_m]$。势峰 $S R^2/(2t)$ 对应的 $a$ 由 (FR2) 为 $S+O(1)$，因为 $S^{3/2}e^{-S}\asymp S/t$。由 (FR9) 前的均值证明，质量为 $\pi R^2/b+O(1/S)$，所以存在唯一合适的半径且有上述精度。最大值与质量给第一行其余部分，$u$ 用 (FR4)。径向上 $\partial_r p_s(u_*)=-r u_*$（这里 $r$ 是半径），由第一行积分得到末式。因 $f_s'(u_*)+S|y|^2/2$ 在正集内恒定，在外部不小于此值，故凸性给 $\mathcal F_s(w)\ge\mathcal F_s(u_*)$。


在这两个密度的共同值域内，
$$
  p_s'(r)\le C S,\qquad
  |f_s(r)-2 p_s(r)|\le C/S,\qquad
                r p_s'(r)\ge p_s(r).                                \tag{PF4}
$$
确 $a=a(r/S^2)\ge S-C$，$r>0$ 时 (FR2) 和 (LE2) 给
$$
     f_s/p_s=2S a^{-1}(1+O(1/a)),\qquad
     p_s'(r)=tD(v)/S,\qquad
     r p_s'/p_s\sim a/2 .
$$
在 $a\ge S-C$ 上 $p_s\le C e^{-(a-S)/2}$，故前述界一致，零点用连续性。由 $f_s''=S p_s'/r$，存在常数 $c>0$ 使
$$
    H(s):=\mathcal F_s(u)-\mathcal F_s(u_*)\ge
                              c\|p_s(u)-p_s(u_*)\|_2^2 .             \tag{PF5}
$$
确对两个标量 $x\ge y$，扣去 $y$ 处一阶项的余项为
$\int_y^x(x-v)f_s''(v)\,dv$。用 $(x-v)\ge(p_s(x)-p_s(v))/(CS)$ 及 $f_s''\ge c S p_s'$ 即得；相反次序同理。积分并使用极小者的变分不等式即得 (PF5)。


##### 三　极坐标输运的不等式

以下空间分部和 (PF6)–(PF9) 的微分式在有限耗散的几乎每个时刻理解，时间积分用 (DD1) 的连续代表。冻结变分只取 $0\le w\le S^2 r_1$ 的等质量密度。置 $D_s=\int|\nabla p+yu|^2/u$。本节证明
$$
                              H(s)\le C\sqrt{D_s}.                    \tag{PF6}
$$
关键是常数不带 $S$。仅用质量和最大值并不能保证这一点。

在放缩坐标中，记 $g$ 为 (FR6) 的径向覆盖，即 $g(r)=S^2g_t(Sr)$。由 (FR4)–(FR6)，几乎处处有
$$
   g(r+2R_0/S)\le u(r,\theta)\le g(r),
   \qquad \int g=m+O(1/S),\qquad \sup g\le b^{-1}+C/S .
$$
这里对 $g$ 积分用平面面积。由于 $g$ 非增、支于半径 $R_m+C/S$ 的盘，它与 $u_0$ 的一范数相差 $O(1/S)$，在半径 $3R_m/4$ 内逐点误差为 $O(1/S)$。后者的下界用若该处有缺量，则至 $R_m$ 的固定宽度环上至少有同样缺量。对 $u_*$ 同理。故几乎每条射线上
$$
  M(\theta)=\int_0^\infty u(r,\theta) r\,dr=m/(2\pi)+O(1/S),\quad
   u(r,\theta)=b^{-1}+O(1/S)\ \ (r< R_m/2).
$$
第一式的下界用向外平移 $g$ 的积分，误差同 (FR6)。

令 $\Theta(0)=0,\ \Theta'=2\pi M/m$，并在每条射线上作从 $u(r,\theta)r\,dr/M(\theta)$ 到 $2\pi u_*(r)r\,dr/m$ 的递增分位数配对，径向输出记为 $T(r,\theta)$。于是 $(r,\theta)\mapsto(T,\Theta)$ 推送 $u$ 至 $u_*$。在 $u>0$ 的几乎每点，
$$
  |T-r|+r|\Theta-\theta|\le C/S,\qquad
             J=T_r(T/r)\Theta'=u/u_*(T).                             \tag{PF7}
$$


确两个径向分布函数同 $\min(r^2/R_m^2,1)$ 相差 $O(1/S)$。在小半径处差为 $O(r^2/S)$，故 $(T-r)/r=O(1/S)$。半径离零有固定距离时由平方差和两端支集的上界得 $|T-r|\le C/S$，包括有一个半径超出 $R_m$ 的情形。角度界由积分直接得到。分位数方程在 $0< T< R_s$ 处微分给第二式。源测度无原子，落到端点的源质量为零。

用 $B=(T-r)e_r+r(\Theta-\theta)e_\theta$ 作平面向量场。由 (PF4)，$l\mapsto e^l f_s(u e^{-l})$ 在连接 $0$ 与 $\log J$ 的区间凸，零点导数为 $-S p_s(u)$。因而
$$
 \begin{split}
 \int[f_s(u_*)-f_s(u)]
   &\ge -S\int_{\{u>0\}}p\log J\\
   &\ge -S\int p\{(T_r-1)+(T/r-1)+(\Theta'-1)\}\\
   &\ge S\int\nabla p\cdot B .                                       \tag{PF8}
 \end{split}
$$
首式用 (PF7) 的条件推送，将目标真空处的比值延零，即
$$
 \int f_s(u_*)\,dy
 =\int_{\{u>0\}}u\frac{f_s(u_*(T))}{u_*(T)}\,dy
 =\int_{\{u>0\}}J f_s(u/J)\,dy .
$$
不需对 $T$ 作角向微分。次式用每个因子的 $\log z\le z-1$。严格地说可直接用两条点态不等式合成后的下界。$T$ 由累积质量定义，在源支集外延为端点值。每条射线上单调有界，分布径向导数的奇异部分若有也非负，乘 $-p$ 只能降低右边。对几乎每个时间 $p\in H^1$，沿几乎每条射线在正紧区间上有绝对连续代表，故可与单调函数作一维分部。$p$ 有界且紧支，原点由径向体积因子无边界项。角向只需用 $\Theta-\theta$ 周期且 Lipschitz。由此末式合法，尤其无需假设密度的正集有光滑边界。


另一方面，二次位能之差至少为 $S\int u y\cdot B$，因为 $T^2-r^2\ge2r(T-r)$。合并 (PF8) 后用 Cauchy 不等式，
$$
       H(s)\le -S\int(\nabla p+yu)\cdot B
          \le S\sqrt{D_s}\left(\int |B|^2 u\right)^{1/2}
          \le C\sqrt{D_s}.
$$
这就证明 (PF6)。

##### 四　时间积分

令 $B_s=\int |y|^2 u$，$F_s=\int f_s(u)=t(E(t)-c_*m)/\pi$，在以下时间微分中只用这两个标量。由 (DD9)–(DD10)，
$$
    F_s'= F_s-\int|\nabla p|^2/u,\qquad
        S B_s'=4\int p-2S' B_s .
$$
故
$$
 \frac d{ds}\mathcal F_s(u)=
      -D_s+F_s-2\int p+(1-S')B_s+\frac{S'}2(B_s-B_0)
                         =-D_s+O(1/S).                               \tag{PF9}
$$
最后用 (FR1)、(PF4) 以及 $S'=1+1/(2s)$。极小值的导数也是 $O(1/S)$。确对固定密度 $w$ 的参数导数为
$$
      \partial_s\mathcal F_s(w)
       =\int \{f_s(w)-2 S' p_s(w)\}
                         +\frac{S'}2\left(\int |y|^2w-B_0\right).
$$
在 $w=u_*$ 处用 (PF3)–(PF4) 即得。对极小值本身可在相邻两个时刻以彼此的极小者互试，相应差商被两条固定输入的差商夹住。$R_s$ 由连续严格的质量方程对 $s$ 连续，故该导数公式成立。


由 (PF6) 及 (PF9) 得 $H'\le -c H^2+C/S$。从某个充分大的固定时刻起，用 $C_1 S^{-1/2}$ 作上解。确其导数为 $-C_1 S'/(2S^{3/2})$，取 $C_1$ 足够大，即大于 $(-c C_1^2+C)/S$ 并控制初值。因此 $H=O(S^{-1/2})$。用 (PF5) 及 (PF3) 得第一条压强估计。由于共同支集有界，$F_s=2\int p+O(1/S)=2\int p_0+o(1)=B_0+o(1)$，其中最后一个等号也可由 $\nabla p_0=-yu_0$ 分部得到。这就证明 (PF1)。将 $H'=-D_s+O(1/S)$ 在单位对数时间窗积分即得 (PF2)。最后由三角不等式将 $\nabla p/\sqrt u$ 与 $-y\sqrt u$ 比较，$B_s\to B_0$ 即得该窗内的总耗散极限。

#### 圆盘内部的次阶密度

沿用 (PF1)–(PF4)。任意固定 $0<\epsilon< R_m/2$，在闭环
$\epsilon\le |y|\le R_m-\epsilon$ 上，以本质上确界计有
$$
 \begin{split}
     \|p-p_0\|_{\infty,\mathrm{环}}&=O_\epsilon(S^{-1/6}),\\
     a(\rho(t,S y))
       &= S+\log\left(\frac{2c_0}{R_m^2-|y|^2}\right)
                                        +O_\epsilon(S^{-1/6}),\\
     S\left(S^2\rho(t,S y)-\frac1{b_\triangle}\right)
       &=\frac2{b_\triangle}
               \log\left(\frac{R_m^2-|y|^2}{2c_0}\right)
                                        +O_\epsilon(S^{-1/6}).        \tag{PF10}
 \end{split}
$$
这些公式不向移动前沿延伸。密度的一阶极限在盘内是常量，次阶项随半径严格递减。

确因 $p_s$ 严格递增，(FR5) 对 $p$ 仍成立，半径间隔换成 $2R_0/S$。对任意环内 Lebesgue 点，记 $d=|p-p_0|$。若 $d$ 超过足够大倍的 $1/S$，当差为正时考察该点内侧的环带，差为负时考察外侧的环带。使半径差介于 $c_\epsilon d$ 和 $2c_\epsilon d$ 之间，由 $p$ 一致有界，$c_\epsilon$ 可预取充分小使环带留在正半径且 $p_0$ 的变化不超过 $d/2$，又由 $d$ 下界使最小间隔超过 $2R_0/S$。则整个环带几乎处处压强误差至少 $d/2$，面积至少 $c_\epsilon' d$。由 (PF1) 得 $d^3\le C_\epsilon S^{-1/2}$。小于此前阈值时同样有首式。


由 (LE2)，
$$
      A(r)=r v(r)\left(1-\frac{\widehat\Phi(a)}
                                          {\widehat\mu(a)}\right)
             = r v(r)(1+O(1/a)).
$$
故以 $a=a(\rho(t,S y))$，
$$
     p=\frac{c_0}{b_\triangle}
          \frac{S}{\sqrt{a\log t}}\ e^{S-a}(1+O(1/a)).
$$
在该固定环内，首式使 $p$ 有一致正下界。用 $a\ge S-C$ 先得 $a=S+O_\epsilon(1)$，故 $S/\sqrt{a\log t}=1+O_\epsilon((\log S)/S)$。再取对数并以 $p_0$ 替换 $p$ 即得第二式，对 $S^2/(b_\triangle a^2)$ 展开得到第三式。

常数还可写成
$$
       c_0=\frac{3A_1}{4\pi}\sqrt{\frac{\pi}{2}} .
$$
因为最近邻的 $aK_1(a)$ 项在 $\widehat\Phi$ 中系数为 $3A_1/2$，在 $-\frac{a}{2\pi}\widehat\Phi'$ 中给出的 $a^2 K_0(a)$ 系数为 $3A_1/(4\pi)$。如此，远处两体场尾、零温临界晶体状态方程和宏观密度次阶项使用的是同一单核磁尾常数。


**两个定量推论。** 首先 (FR1) 的一范数误差阶不能再提高。取一个到两端有固定正距离的子环，使 (PF10) 最后一行的极限绝对值一致为正。这是可行的，因为该极限在正半径处严格递减，至多有一条零圆。于是存在 $c>0$ 使对充分大 $t$，
$$
       \|u-u_0\|_1\ge c/S .                                          \tag{PF11}
$$

其次，给定实数 $d>\log(2c_0/R_m^2)$，定义密度超水平集
$$
   A_d(t)=\left\{y:\rho(t,S y)>
                        \frac1{b_\triangle(S+d)^2}\right\},\qquad
       R(d)=\sqrt{R_m^2-2c_0 e^{-d}} .
$$
则对某个 $C_d$ 及所有充分大 $t$，差零测集地有
$$
    B(0,R(d)-C_d S^{-1/6})
         \subset A_d(t)\subset B(0,R(d)+C_d S^{-1/6}).                \tag{PF12}
$$
确在固定的 $R(d)$ 邻域内，(PF10) 的第二式给出判别阈值的横截导数
$2R(d)/(R_m^2-R(d)^2)>0$，即该式的显式极限函数在阈值处的导数，故在这一环内得到两侧判别。用 (FR5) 分别从这两侧再向中心和外部传播，最多增加 $2R_0/S$ 的半径缓冲，吸收于常数即可。这给出每一个固定内部密度层的位置，未要求有限时刻的等值曲线光滑。


还有一个不要求在边界取极限的修正公式。对任意连续径向测试 $\varphi$，
$$
 \lim_{t\to\infty} S\int \varphi(|y|)(u-u_0)\,dy
   =\frac2{b_\triangle}\int_{|y|< R_m}
       (\varphi(|y|)-\varphi(R_m))
                \log\left(\frac{R_m^2-|y|^2}{2c_0}\right)\,dy.         \tag{PF13}
$$
由质量相等可先减去常数 $\varphi(R_m)$。在中心附近由 (FR5) 与半径 $R_m/2$ 周围的 (PF10) 下界、(PF3) 上界，$S(u-u_0)$ 一致有界。靠近边界的贡献则由 (FR1) 给出的总变差界乘测试函数的连续模控制，外侧更远处密度为零。内部取极限后，右端的对数奇性可积，故可让两截止趋于端点。

例如取 $\varphi(r)=r^2$，有
$$
    \int |x|^2\rho(t,x)\,dx
       =B_0 S^2-\frac{\pi R_m^4}{b_\triangle}
                    \left(\log\frac{R_m^2}{2c_0}-\frac12\right) S
                    +o(S).
$$
这是在 (PF13) 中以 $z=R_m^2-r^2$ 换元后计算 $\int_0^{R_m^2} z\log(z/(2c_0))\,dz$ 得到。固定初始重心位移不会改变该阶系数。


同理，任意 $p>0$ 的径向 $p$ 次矩以 $S^p$ 为主阶，次阶为 $S^{p-1}$ 乘 (PF13) 取 $\varphi(r)=r^p$ 的右侧。这一结论在 $p<1$ 时也成立。反过来，若已知质量、三角格面积常数及二阶矩的这两阶系数，则因 $\log(R_m^2/(2c_0))$ 对 $c_0$ 严格递减，可唯一确定 $c_0$，进而确定 $A_1$。这一反推仅在所述顺序极限模型内成立。


##### 加强定理一　耗散全尾和更高误差率

沿用 (PF1)–(PF13)，简写 $b=b_\triangle$，$I_s=\int|\nabla p|^2/u$。同一假设可得
$$
 H(s)+\int_s^\infty D_\sigma\,d\sigma=O(1/S),\qquad
 \|p-p_0\|_2=O(S^{-1/2}),\qquad
 |F_s-B_0|+\left|2\int p-B_0\right|=O(1/S).
 \tag{PF14}
$$
PF10 和 PF12 的 $S^{-1/6}$ 可随之换成 $S^{-1/3}$。关键在相减后估计自由能参数导数，保留平衡态的精确抵消。

记 $p_*=p_s(u_*)$，$B_*=\int |y|^2u_*=2\int p_*$，$F_*=\int f_s(u_*)$。最后的矩恒等式由 $\nabla p_*=-yu_*$ 分部得到。PF9 扣去极小值导数，令 $L_s(p_s(r))=f_s(r)-2p_s(r)$，$L_s(0)=0$，得
$$
 H'=-D_s+\int[L_s(p)-L_s(p_*)]+(1-S'/2)(B_s-B_*).
 \tag{PF15}
$$

第一步，$p-p_*$ 紧支且几乎每个时刻属于 $W^{1,1}(\mathbb R^2)$，于是
$$
 \|p-p_*\|_2\le C\|\nabla(p-p_*)\|_1
 \le C\sqrt{mD_s}+C\int |y||u-u_*|
 \le C(\sqrt{D_s}+1/S).
 \tag{PF16}
$$
第一不等式直接由两坐标轴分别积分 $\partial_1,\partial_2$ 的绝对值，各给函数绝对值的一个上界，乘积后用 Fubini。末式只用 FR1、PF3 和紧支集。这里先取梯度的一范数至关重要。

第二步，PF4 的正压强区间内
$$
 |L_s'(p_s(r))|=\left|\frac{S v}{D(v)}-2\right|
 \le \frac{C(1+|a-S|)}{S}
 \le \frac CS (1+\log(K/p_s(r)))
$$
由 FR2、$a\ge S-C$ 和 $p_s(r)\le K e^{-(a-S)/2}$，其中 $K$ 同时取大于全部压强。对 $q>0$，无论 $p\ge q$ 或 $p< q$，区间两端间的对数权均值至多为其在 $[0,q]$ 上的均值。因此
$$
 |L_s(p)-L_s(q)|\le \frac CS|p-q|(2+\log(K/q)).
$$
在 $r=|y|< R_s$ 令 $z=1-r^2/R_s^2$。FR9 前的估计给峰势乘 $\zeta$ 后 $a\le S+C+2|\log\zeta|$。取 $\zeta\in[z/2,z]$ 即有
$$
 p_*(r)=\frac{R_s^2}2\int_0^z S^2 U\left(\frac{SR_s^2}{2t}\zeta\right)\,d\zeta
 \ \ge\ c\frac{z}{(1+|\log z|)^2}.
$$
故 $\log(K/p_*)$ 在该盘内的二范数一致有界。盘外 $p_*=0$，$p$ 非零的区域面积为 $O(1/S)$，直接用 PF4 的 $|L_s(p)|\le C/S$。由 Cauchy 和 (PF16) 得
$$
 \int|L_s(p)-L_s(p_*)|
 \le C\left(\frac{\sqrt{D_s}}{S}+\frac1{S^2}\right).
 \tag{PF17}
$$

第三步，$|F_s-F_*|\le 2\|p-p_*\|_1+\int|L_s(p)-L_s(p_*)|\le C(\sqrt{D_s}+1/S)$。PF6 给 $H\le C\sqrt{D_s}$，故
$$
 |B_s-B_*|=\frac2S|H-(F_s-F_*)|
 \le C\left(\frac{\sqrt{D_s}}S+\frac1{S^2}\right).
$$
代入 (PF15) 并用 Young 不等式得
$$
 H'\le-\tfrac12 D_s+C/S^2\le-cH^2+C/S^2.
$$
取 $K$ 充分大使 $cK^2-C\ge K\sup S'$ 并控制初值，$K/S$ 为上解，得到 $H\le C/S$。再从 $s$ 积到任意 $s'>s$，用 $H(s')\ge0$ 及 $\int_s^\infty S(\sigma)^{-2}\,d\sigma\le 1/S(s)$ 给全尾耗散界。PF5、PF3 即给 (PF14) 的压强二范数，并由 (PF16) 得 $\int_s^\infty\|p-p_0\|_2^2\,d\sigma\le C/S(s)$。在 PF10 的环面积论证中代入更高的二范数率，得到上述内环与固定层半径改进。

最后，$F_s'=F_s-I_s$ 给
$$
 F_s'+F_s=B_s+2\int L_s(p)-D_s=B_0+O(1/S)-D_s.
$$
在 $[s/2,s]$ 用积分因子，$F_{s/2}$ 有界，尾耗散为 $O(1/S)$，得 $F_s-B_0=O(1/S)$。PF4 给压强质量同阶。单位窗 $I_s$ 积分与 $B_0$ 之差也为 $O(1/S)$。这完成 (PF14)。

##### 加强定理二　任意方向测试与边缘测度

PF13 可去掉径向条件，但要保留重心的一次谐波。仍记 $R=R_m$，令 $n(\theta)=(\cos\theta,\sin\theta)$，$Q=\int x\rho^0(x)\,dx$，$M_h=\int_{|y|< R} h(y)\,dy=2m(\log(R^2/(2c_0))-1)$。记 $h(y)=2b^{-1}\log((R^2-|y|^2)/(2c_0))$ 于开盘内，$d\eta_s=S(u-u_0)\,dy$。对任意连续测试 $\psi$ 有
$$
 \lim_{s\to\infty}\int\psi\,d\eta_s
 =\int_{|y|< R}\psi(y)h(y)\,dy+
 \int_0^{2\pi}\psi(Rn(\theta))
 \left[-\frac{M_h}{2\pi}+\frac{Q\cdot n(\theta)}{\pi R}\right]d\theta.
 \tag{PF18}
$$
由总变差界及共同紧支，每条序列可取弱星收敛子列。PF10 和中心界固定了开盘内的极限，盘外由 FR1 排除，剩余一份有限实符号测度 $\zeta$ 支于圆周。其总质量为 $-M_h$。每个有限时间段用 FR3 的共同支集截断调和多项式 $(x_1+i x_2)^k$，DD1 使其积分守恒。因 $u_0$ 径向，对 $k\ge1$ 有
$$
 \int(y_1+i y_2)^k\,d\eta_s
 =S^{1-k}\int(x_1+i x_2)^k\rho^0(x)\,dx.
$$
$h$ 亦径向，故 $\int e^{i\theta}\,d\zeta=(Q_1+iQ_2)/R$，更高正频率为零，负频率取共轭。三角多项式一致稠密给 (PF18) 中唯一的角测度，全列即收敛。对径向测试恢复 PF13。对 $\psi(y)=y_j$ 恰得 $Q_j$，可检验平移系数和符号。将径向公式直接用于非径向测试而不补一次谐波，在初始重心非零时会违反该恒等式。弱星公式不主张实际自由边界存在逐角二阶位移。


**全尾阶的尖锐性检验。** 当 $Q\ne0$，$\int yu=Q/S$，$\int\nabla p=0$。由 Cauchy 和质量约束得 $D_s\ge |Q|^2/(mS^2)$。又把 $u$ 平移至重心为零，内能不改，位能减少 $|Q|^2/(2mS)$，故 $H(s)\ge |Q|^2/(2mS)$。因 $1\le S'\le2$，$\int_s^\infty D_\sigma\,d\sigma\ge |Q|^2/(2m S(s))$。所以 (PF14) 中的相对自由能及耗散全尾在允许任取固定原点时均不能一致改为更小阶。这里没有给压强二范数率的尖锐性结论。

## 参考文献

[V1]、[V2]、[V3] 分别为《球面能量与磁涡旋》系列中下列三份固定文本。本文对这些输入的使用限于上述命题及其证明中相应参数无关的部分。原证明链中的条件性前提随所用命题保留。

- [V1　第一卷　有限能量与任意绕数](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/spherical-energy-and-magnetic-vortices/V01/paper.md)

- [V2　第二卷　磁场与增量极小者](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/spherical-energy-and-magnetic-vortices/V02/paper.md)

- [V3　第三卷　稀薄磁涡旋的精确结晶](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/spherical-energy-and-magnetic-vortices/V03/paper.md)

- M. Czubak 与 R. L. Jerrard（2012），[Topological defects in the abelian Higgs model](https://arxiv.org/abs/1210.2669v1)，Remark 1.2。
- I. M. Sigal 与 T. Tzaneteas（2011），[Abrikosov vortex lattices at weak magnetic fields](https://arxiv.org/abs/1110.5987v1)，第 5 页。
