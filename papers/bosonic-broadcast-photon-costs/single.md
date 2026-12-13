# 单端计数、谱主序与尾界

[返回正文](paper.md) · [附录目录](README.md)

## 2　按末端总数的谱比较

设 $n\ge2$，$d_{n,q}=\binom{n+q-1}{q}$。令 $Y_0,\ldots,Y_{n-1}$ 为独立均值为 $v$、支撑从 0 起的几何变量，$v=0$ 时恒为 0。再取独立同分布的 $X_i$，与上述变量独立，满足

$$
 \Pr(X=0)=1-\frac\eta{1+v},\qquad
 \Pr(X=k)=\frac{\eta}{(1+v)^2}\left(\frac v{1+v}\right)^{k-1}\quad(k\ge1).
$$

$X$ 的对数矩母函数为 $L$，均值 $\eta$，方差 $\eta(1+2v-\eta)$。引入

$$
 B_h=Y_0+\sum_{i=1}^h X_i,\qquad T=\sum_{i=1}^{n-1}Y_i,\qquad
 Q_h=B_h+T,\qquad Z_n(h)=\log d_{n,Q_h}-\log d_{n,T}. \tag{5}
$$

按同一组随机变量构造时，$Z_n(h)$ 对输入总数 $h$ 逐样本不减。

任取单位方向 $u\in\mathbb C^n$，写
$|h,u\rangle=(\sum_i u_i a_i^\dagger)^h|0\rangle/\sqrt{h!}$。
输出在 $u$ 与其正交补的计数正是 $B_h,T$。旋转到 $u=e_1$ 只用了相同热环境对被动变换的不变性。单模数态 $h$ 的计数母函数为
$[1+v(1-z)]^{-1}(1+\eta(z-1)/[1+v(1-z)])^h$。
例如，把输入相干态作均匀相位平均，其光子数权重为 Poisson 分布。输出为随机相位位移热态，高斯位移积分给强度 $x$ 时的计数母函数 $[1+v(1-z)]^{-1}\exp(\eta x(z-1)/[1+v(1-z)])$。乘 $e^x$ 后比较 $x^h/h!$ 的系数即得。其余模式接收独立真空输入。给定 $q=b+t$，该方向码输出块在“$u$ 内 $b$，其余 $t$”子空间上为标量，特征值

$$
 \lambda_{h,b,t}=\frac{\Pr(B_h=b,T=t)}{d_{n-1,t}},\qquad
 \text{重数 }d_{n-1,t}. \tag{6}
$$

**所用主序的精确范围。** 对任意支撑在输入总数 $h$ 的归一化态，输出总数 $q$ 的未归一化块的谱被 (6) 主序。这里逐 $q$ 比较，允许该 $h$ 子空间中的任意纠缠。热衰减等于透射率 $\eta/(1+v)$ 的纯损耗后接增益 $1+v$ 的量子极限放大器，可直接复合两段的 Weyl 特征函数。第一段后总数 $s$ 为参数 $(h,\eta/(1+v))$ 的二项变量，各 $s$ 正交分块。第二段从 $s$ 到 $q\ge s$ 的条件映射正比于

$$
 \omega\longmapsto
 \sum_{|\mathbf a|=q-s}
 \frac{(a^\dagger)^{\mathbf a}\omega a^{\mathbf a}}{\mathbf a!}.
$$

该映射的迹系数是 $(1-z)^{-n-s}$ 中 $z^{q-s}$ 的系数，与 $s$ 块中选何态无关。转移概率再乘 $(1+v)^{-n-s}(v/(1+v))^{q-s}$，由放大器的逐模双模压缩数态展开得到。按 [Lieb–Solovej, Theorem 4.2](https://arxiv.org/abs/1506.07633) 的对称幂克隆主序，每个 $s$ 的比较谱由集中在 $u$ 的 $s$ 光子态给出。$s=0$ 或 $q=s$ 的情形直接成立。在共同总数 $q$ 上，各比较谱的特征值正比于 $\binom bs$，均可按首模式占据 $b$ 递减排列。Ky Fan 前缀和的次可加性遂给出混合所有 $s$ 后的主序。方向输入恰实现所有这些比较块。这里没有用跨多个独立分组的共同排序。

## 3　单端成本的尾界

采用正文第 3 节截断后的分块测试，取固定的任意大 L。每一端在每一块 $q\le C_0 n$ 的秩之和至多 $n^p d_{n,q}$。除去比例 $O(n^{-L})$ 的标签，各块都满足秩至多 $n^{p+L+2}d_{n,q}e^{-nr_j}$。对这样的标签记拉回 h 扇区的范数为 $u_j(h)$。取
$c_q=e^{nr_j}n^{-p-2L-5}/d_{n,q}$，用主序比较超过 $c_q$ 的正部之迹。其余贡献不超过逐块秩乘 $c_q$，总和为 $O(n^{-L})$。由 (6) 和 $d_{n,t}/d_{n-1,t}=1+t/(n-1)$，当特征值超过 $c_q$ 时 $Z_n(h)\ge nr_j-C\log n$。由此

$$
 u_j(h)\le\Pr\{Z_n(h)\ge nr_j-C\log n\}+O(n^{-L}).
$$

下证 $(E_j+s\sigma_j)u_j(h)\le h/n+o(s)$，一致于 h。由 (5) 的单调性和指数矩，在 $h/n<E_j-Ks$ 取足够大的固定 K，上界为 $O(n^{-3})$。确实只需在右端点取整，用宽 $O(\sqrt{n\log n})$ 的计数窗口，尾率可由 Chernoff 界取得；在窗口内用 Stirling，得分距门限的负偏差主项为 $-nKsG'_j(E_j)$，足以压过窗口误差。固定 $0<\delta<\sigma_j$，再考察区间右端 $h/n=E_j+(\sigma_j-\delta)s+O(1/n)$。窗口内

$$
 Z_n(h)=nr_j+nG_j'(E_j)(\sigma_j-\delta)s+
 \ell_{v+\eta E_j}(B_h-\mathbb EB_h)
 +(\ell_{v+\eta E_j}-\ell_v)(T-\mathbb ET)+O(\log n).
$$

这里省去端点下标，真空删除 T 项。线性随机项方差为 $n(G_j'(E_j)\sigma_j)^2+O(ns)$。取窗口外误差 $O(n^{-3})$，Berry–Esseen 的分布误差为 $O(n^{-1/2})$，小于正态左尾 $n^{-(1-\delta/\sigma_j)^2/2+o(1)}$。因而漏失概率远大于 s，靠单调性覆盖从 $E_j-Ks$ 到该右端的所有 h。更大的 h 用 $u_j\le1$ 只多付 $\delta s$。最后让 $\delta$ 趋零。
