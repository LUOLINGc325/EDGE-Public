# 模拟环境允许真空的条件位移传秩

[返回正文](paper.md) · [附录目录](README.md)

本附录取 $v_B/\eta_B=v_C/\eta_C=b_0$，沿用[正文](paper.md)的行记号。$T=\log(\eta_B/\eta_C)$，$\eta_t=\eta_B e^{-t}$，$a_t=\eta_t(x+b_0)$，$s=\sqrt{\log n/n}$。

本附件把 [位移传秩](translation.md) 扩至任意 $0\le r_n\le R$，模拟器透射 $\lambda_n$ 留在 $(0,1)$ 的固定紧集。原其它假设保持：均态能量 $O(n)$、$\chi=o(n)$、平滑最小熵 $nr_0-o(ns_n)$、位移 $\sup_Y\|\beta_Y\|\le O(\sqrt{\log n})$、共用有限秩投影在 $O(n)$ 总数截止内对条件位移后的模拟平均态接收趋 1。则秩下界仍为

$$
 \log\operatorname{rank}P\ge
 n g(\lambda_n g^{-1}(r_0)+(1-\lambda_n)r_n)-o(ns_n).                \tag{S}
$$

先把 $r_n<n^{-4}$ 的环境补到 $n^{-4}$。两 n 模环境与真空总迹距 $O(n^{-3})$，所以不影响高接受。右边 g 每模差至多 $g(O(n^{-4}))$，用递减导数或凹性即可。故以下可假定各 n 正热，而不取其正下界。

原谱平滑、返回均态、像投影逼近 共用参考熵上界与环境量子程序小秩展开均照条件位移传秩附录 §§2–3。其常数对给定 $\lambda_n$ 紧集及 $r_n\in[0,R]$ 一致：高数尾用固定负指数的热总数生成函数，压缩参数有一致上界，环境程序的相干振幅平方仍为 $O(\log n)$，Poisson 截断的共同维数仍 $\exp(O(\log^2 n))$。温和返回和能量连续性给返回系综 $\pi(dY)\rho_Y$ 的 $\widehat\chi=o(n)$，不涉及正温下的谱下界。只须修改位移熵漂移一段。

令 $T=-\log\lambda_n$、$I=[T/3,2T/3]$。在时间 t，将 $\Phi_t(\rho_Y)$ 位移 $u e^{(T-t)/2}\beta_Y$，$u\in[0,1]$，使每条固定 u 的链仍按同一环境 $r_n$ 演化。I 初点的额外位移可从热环境输入传入，位移的平方均值 $O(\log n)$。即使 $r_n$ 极小，这个环境的标签 Holevo 也至多

$$
 n\big[g(r_n+O(\log n)/n)-g(r_n)\big]
                    \le n g(O(\log n)/n)=O(\log^2 n).
$$

条件环境熵恰 $ng(r_n)$，均态的最大熵只需能量。输入的条件乘积、次可加性与数据处理故给 $\sup_u\chi(T/3,u)=o(n)$。沿 t 的熵率差为
$-\partial_t\chi=n(G_1+r_nG_0)\ge nG_1$。$G_j=\int z^j G(z)dz$，$G(z)=\mathbb E_\pi N_{\rho_{t,u,Y}}(z)-N_{\bar\rho_{t,u}}(z)\ge0$。故 $\int_I\int_0^1 G_1(t,u)\,du\,dt=o(1)$。

用条件位移传秩附录 [微分与连续性§3](translation-calculus.md) 的有界共同分数先在每个 z 作模式与标签 Cauchy–Schwarz，再积分 z。其固定 z 的熵位移导数贡献绝对值 $\le 2 b_* \sqrt{nG(z)}$，$b_*=\sup_Y\|e^{(T-t)/2}\beta_Y\|=O(\sqrt{\log n})$。对 $z\ge\varepsilon$ 的积分可用 $G_1$ 控制 $\int_\varepsilon^1\sqrt{G(z)}dz\le\sqrt{G_1\log(1/\varepsilon)}$。小 z 不需要 $\int_0^1 G$ 一致有界。环境位移界在 I 给 $N(z)\le C/z$，故

$$
 \int_0^\varepsilon\sqrt{G(z)}\,dz\le C\sqrt\varepsilon .
$$

先固定 $\varepsilon$，对 u,t 以 $G_1$ 的积分界作 Cauchy–Schwarz，然后让 $n\to\infty$ 和 $\varepsilon\downarrow0$。得到中间 I 内某个时刻的对应有位移与无位移均态熵差 $o(\sqrt{n\log n})$。再由同一个热半群前后两次 EPnI 合成，仍有条件位移传秩附录所需的 $n\phi_T(S(\widehat\sigma)/n)-o(ns_n)$ 熵下界。正则化对每个 n 的正温如原附录，n 一致估计只用本附件的 $C/z$ 和加权时间积分。结合原 像投影逼近 熵上界完成 (S)。不要求把该秩传递加强到固定常数成功。
