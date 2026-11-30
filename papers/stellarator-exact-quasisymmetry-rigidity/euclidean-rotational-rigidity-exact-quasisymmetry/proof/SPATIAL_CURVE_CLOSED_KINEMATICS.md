# 前述几何除子及剪切运动学确可产生闭合的非平面嵌入轴

对任意整数 $N\ge3$，以 $\delta=e/d>0$ 为充分小的参数。设
$$
 a=d+e\cos\theta,\quad v=e\sin\theta,\quad z=a^2,\quad w=-(a+d)v,\quad
 X=\omega(1+\alpha a/d)\partial_\theta,\quad
 \omega=e^2/(1+\alpha\delta^2/2),\quad 16\omega^2(d^2-e^2)=1 .
$$
后一等式唯一取正 $d^3=(1+\alpha\delta^2/2)/(4\delta^2\sqrt{1-\delta^2})$。置
$$
 A=d^2(d^2-e^2)+\omega e^2,\quad
 \tau=m+d^2+e^2/2+\omega+\omega\alpha(a/d-1).
$$
有理恒等式 $Xw=A+w^2+z^2+2z(m-\tau)$ 由 [运动学核验](../reproduction/proofs/spatial_curve_quartic_example.py) 复算。全部相位属于实圆锥有理函数域；由于 $\tau$ 对 $a$ 非恒仿射，$p=-\omega(1+\alpha a/d)v/a$ 又恢复 $v$，完整域即为此有理函数域，覆盖次数为四。零纤维是两强 $p$ 点，$zJ\to-1/16, zT_0\to\omega e^2/2\ne0$。每个有限点 $w$ 有界；两个无穷点为二重极，$J,T_0$ 均有界。$w/z\to\pm i$，$p=O(\sqrt z)$。

令 $\mu=(m+d^2+e^2/2+\omega)/\omega$，$U=1+\alpha(1+\delta\cos\theta)$。对 $\theta$ 的 Frenet 标架生成元与缩放位移分别为
$$
 \Omega=U^{-1}(\mu+\alpha\delta\cos\theta,0,2\sqrt{1-\delta^2}/(1+\delta\cos\theta)),
 \qquad (\omega\gamma)_\theta=U^{-1}Fe_1 .
$$
在单周期旋转角 $\beta$ 处于 $0<\beta<\pi$ 的邻域选择解析分支。因为 $\partial_\mu\Omega=e_1/U$，右平移变分给
$$
 (\partial_\mu F(2\pi))F(2\pi)^{-1}
  =[\int_0^{2\pi}Fe_1/U\,d\theta]_\times .
$$
将其投影至单周旋轴，等于 $\partial_\mu\beta$；可由轴角表达的对角元或单位四元数标量部微分直接得到。在 $\delta=0$，$\beta=2\pi\sqrt{\mu^2+4}/(1+\alpha)$。当 $\mu=0,\alpha=2N-1$ 时 $\beta=2\pi/N, \beta_\mu=0, \beta_\alpha=-4\pi/(1+\alpha)^2, \beta_{\mu\mu}=\pi/(1+\alpha)>0$。因此实解析隐函数定理给 $\alpha(\delta),\mu(\delta)$，使 $\beta=2\pi/N$ 且一周轴向位移 $\beta_\mu=0$。每一周的欧氏变换是纯旋转，其 $N$ 次幂为恒等变换，故标架和位置精确闭合。缩放曲线在固定的 $N$ 周参数圆上依 $C^1$ 收敛到单覆盖圆，嵌入性在该拓扑下开。对小的 $\delta>0$，曲率非恒且挠率对 $\cos\theta$ 的系数非零，故为真正的非平面闭轴。[四次相曲线的净位移](SPATIAL_CURVE_QUARTIC_PERIOD.md) 的物理第一、二行及净位移的联立排除说明此族没有满足完整平衡者。
