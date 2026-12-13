# 标量热模拟与秩收束

[返回正文](paper.md) · [附录目录](README.md)

仍沿 [椭球优化](fisher.md)，$P^+$ 和 $T_m$ 取自 [扰动与测试](tilt.md)。下文区分组扰动输出与用于谱转移的标量模拟输出。

## 1　把指定方向的信道换成共同标量信道

写每端载荷上的标量参数为 $(\eta_j'/(1-\delta),v_j')$。B 热取
$\eta_B'=\eta_B+s A_f,\ v_B'=v_B+s B_Z$，B 零热同透射且 $v_B'=0$。C 取
$\eta_C'=\eta_C+s A_1,\ v_C'=v_C+s B_1$。记各端真实组扰动的中心透射（载荷缩放前）为 $\eta_{j0}'$，B 即原 $\eta_B$。组扰动除 e 外透射都等于该标量透射。热 B 的 f 模噪声可另变，且所有方向组噪声与标量噪声相差 $O(s)$，差异只在一或两模。

比较组扰动与

$$
 \widetilde\rho_{j,m,Y}=D(\beta_{j,Y})
 \mathcal T_{\eta_j'/(1-\delta),v_j'}(\tau_{m,Y})D(\beta_{j,Y})^\dagger,
 \qquad
 \beta_{j,Y}=(\sqrt{\eta_{j0}'}-\sqrt{\eta_j'})
              \langle e,\mu_Y\rangle\,e/\sqrt{1-\delta}.             \tag{R1}
$$

该位移只依共同后验而与私字无关，$\|\beta_{j,Y}\|\le O(s\sqrt n)=O(\sqrt{\log n})$。将输入 e 模先扣去行均振幅，比较两个通道后再恢复各自振幅，差异恰为 (R1)。共享已扣振幅的输入与其余载荷允许纠缠。中心两透射的分束角之差 $O(s)$，因有效透射在 $(0,1)$ 的紧区间。单模环境热噪声差 $O(s)$，换作同一热环境的迹距代价 $O(s)$，在有限温度紧集成立，零热均取真空。其余同透射的 f 模只付环境差，未放大到 n 模。

对于分束作用在一模及热环境，以同一纯化比较，发生元 $i(a^\dagger b-a b^\dagger)$ 的平方范数由
$(2r+1)\langle N_e\rangle+r$ 给出，其中 r 是比较环境均数，交叉矩因其热且独立为零。故分束角改变的迹距代价至多 $Cs\sqrt{1+\langle N_e\rangle}$。对去行振幅的输入和标签平均，利用 计数支撑 (S3) 得

$$
 Cs\sqrt{1+O(n\epsilon_0)}=o(1).
$$

因此两端各自组扰动与 (R1) 在 $(m,Y)$ 平均迹距 $o(1)$，共有的 $P^+,T_m$ 测试在标量加位移上也高接受。这里只按正确私测试逐字平均，测试族不必作为 POVM 操作。

## 2　无输入光子截止的 B 平滑最小熵

置 $\widetilde\rho_{B,m}=\mathbb E(\widetilde\rho_{B,m,Y}\mid m)$、$\widetilde\rho_B=M^{-1}\sum_m\widetilde\rho_{B,m}$。热信道位移协变，把 (R1) 的位移转到输入，故每个 $\widetilde\rho_{B,m}$ 是**同一**标量热信道施加在某一般输入后的输出。这些变换后的输入可能跨所有光子数，故改用 [谱界 (26)](overlap.md) 的无输入截止版本（[证明第 2 节](details.md)）。它对所有有限秩输出投影与输入子空间成立，取 $D=1$、$\tau=(\log n)^{-2}$，有

$$
 \operatorname{Tr}Q \mathcal T_{\eta_B'/(1-\delta),v_B'}(\rho)>\tau
 \quad\Longrightarrow\quad
 \log\operatorname{rank}Q\ge ng(v_B')-O(\sqrt{n\log\log n}).
                                                                         \tag{R2}
$$

理由是正的平均见证 $>\tau$ 给一个单位向量上期望 $>\tau$。误差不使用 $n^{-A}$ 阈值，后者会产生与目标同阶的开销。

取 $\Delta_n=\sqrt n(\log n)^{1/3}=o(ns)$，对每个新字剪掉特征值 $>a_n=\exp[-ng(v_B')+\Delta_n]$ 的谱。此高谱秩至多 $a_n^{-1}$，其质量由 (R2) 至多 $(\log n)^{-2}$（若 $a_n\ge1$ 本即空）。因此统一有次归一 $\hat\rho_m\le\widetilde\rho_{B,m}$、$\hat\rho_m\le a_n I$，失质量 $o(1)$。令 $K_n=D_n^5n^6$、$e'_B=M^{-1}\sum_m(1-\operatorname{Tr}T_m\widetilde\rho_{B,m})=o(1)$。对任意秩 L 的 Q，拆 $Q\sqrt{\hat\rho_m}=QT_m\sqrt{\hat\rho_m}+Q(I-T_m)\sqrt{\hat\rho_m}$。前项平均平方 $\le a_n LK_n/M$，后项 $\le e'_B$。于是

$$
 \operatorname{Tr}Q\widetilde\rho_B
                 \le o(1)+(\sqrt{e'_B}+\sqrt{a_n L K_n/M})^2.
$$

取 $\widetilde\rho_B$ 的高谱阈值 $n^2 a_n K_n/M$ 并用其秩上界。剩余本征值不超过
$\exp[-n(r_B+g(v_B'))+o(ns)]$，保质量 $1-o(1)$，给谱尾引理所需的共同平滑输入。

B 行按 Y 的上述模拟系综有 $\chi(Y:B)=o(n)$。先异频测量的载荷输入 Holevo 信息至多 $2ng(\delta w)$。额外位移可从输入标量热环境传入，环境信号振幅 $\beta_{B,Y}/\sqrt{1-\eta_B'/(1-\delta)}$，平方均值 $O(\log n)$。条件给 Y 时载荷和该环境是乘积，平均 Holevo 由输出数据处理及输入两边的熵次可加性界于两者的 Holevo 之和。正热环境相对原 Gibbs 的平均相对熵是 $O(\log n)$，真空环境的相干混合熵至多 $ng(O(\log n)/n)=O(\log^2 n)$。两种皆 $o(n)$。模拟系综能量由原载荷 $h=O(n)$ 和 (R1) 的位移界仍为 $O(n)$。

## 3　C 的实际后扰动总数与共用秩

写 $\rho_{C,\mathrm{grp}}$ 为组扰动后的 C 行均态。其全数律在载荷各组输入总数条件下，方差 $O(n)$。载荷未条件时总数服从 $\operatorname{Bin}(h,1-\delta)$，故其原比例透射部分为 $n\eta_Cw+O_p(\sqrt n)$，不要求 e 与总数独立。把组相对原透射的 $s A_i/(1-\delta)$ 乘各组的输入数，其斜率由 计数支撑 的 L¹ 比例收敛给
$ns(d A_0+x A_1)+o_p(ns)$。中心热变动只占一个模式，其余的温增给 $ns B_1+O(s)$。于是全数

$$
 \frac qn=v_C+\eta_C w+s(B_1+d A_0+x A_1)+o_p(s).                    \tag{R3}
$$

取新确定截止高于其主值 $o(s)$ 且保概率 $1-o(1)$。例如用组比例的 $O_{L^1}(\epsilon_0)$ 和 $O(n)$ 方差，增加 $O(s(\sqrt{\epsilon_0}+(\log n)^{-1/4}))$ 即可。把 $P^+$ 限于该截止得到 $P_{\rm cut}^+$。两投影均按 q 分块，原 $P^+$ 的接受趋 1，故截止后同样高接受于组扰动态，由 (R1) 的平均迹距也高接受于模拟输出。利用每个块的原秩预算和放大因子 $D_n=e^{o(ns)}$，以及 $\log d_{n,q}\le ng(q/n)$、$O(n)$ 个保留块，

$$
 \log\operatorname{rank}P_{\rm cut}^+
 \le n[g(v_C+\eta_C w+s(B_1+d A_0+x A_1)+o(s))-r_C]+o(ns).         \tag{R4}
$$

## 4　匹配的谱转移

同一个抽头 Y 给 B、C 的两个标量模拟。由严格退化，扰动标量 B→C 的模拟器透射 $\eta_C'/\eta_B'$，输出热噪声 $v_C'-(\eta_C'/\eta_B')v_B'>0$。载荷缩放因子 $1-\delta$ 在该比率中取消。参数保持在严格热开域的固定紧集。经位移协变，C 模拟态等于 B 模拟态先过该模拟器，再平移

$$
 \beta_{C,Y}-\sqrt{\eta_C'/\eta_B'}\,\beta_{B,Y},
$$

仍至多 $O(\sqrt{\log n})$。§2 已给平滑最小熵 $n(r_B+g(v_B'))-o(ns)$、$\chi=o(n)$ 和平均能量。§3 给真正指定扰动后共用有限秩测试 $P_{\rm cut}^+$ 的高接受率。因此 [位移传秩(3)](translation.md) 此时可用，得到

$$
 \log\operatorname{rank}P_{\rm cut}^+
             \ge n g(v_C'+\eta_C' x_B')-o(ns),
 \qquad g(v_B'+\eta_B' x_B')=r_B+g(v_B').
$$

这一步使用已经构造的扩展测试，未把任意位移下的原测试当作高接受。与 (R4) 比较即为 [椭球优化§3](fisher.md) 的两个待比较量。
