# 两端的 Fisher 椭球与成本系数

[返回正文](paper.md) · [附录目录](README.md)

## 3　一阶比较和 Fisher 椭球

前两步为[物理扰动](tilt.md)和[标量模拟](reduction.md)。以下先令每端的扰动成本小于一，再改变球半径。$a_j=v_j+\eta_jx$。

每端用参数 $t=\eta/(1+v)$ 表示未扰动的量子极限纯损耗分量。记组参数斜率为

$$
 \eta_i'=\eta+s A_i,\qquad v_i'=v+s B_i,\qquad
 t_i'=t+s c_i+O(s^2),\qquad A_i=(1+v)c_i+t B_i .
$$

B 热时，中心保持不动，卫星 f 用 $(A_f,B_f)$，余组用 $(A_f,B_Z)$，故两组透射完全相同。B 零热时，中心仍不动，整补空间只改 $A_f$。C 中心用 $(A_0,B_0)$，补空间用 $(A_1,B_1)$。两端的标量参数选择见 [标量模拟](reduction.md)，B 为 $(\eta_B+sA_f,v_B+sB_Z)$、C 为 $(\eta_C+sA_1,v_C+sB_1)$。B 零热取 $B_Z=0$。令 $x'_B$ 由
$g(v_B'+\eta_B'x'_B)=r_B+g(v_B')$ 定义。严格热模拟对应的 C 低谱端秩下界为 $n g(v_C'+\eta_C'x'_B)-o(ns)$，总数截止的秩上界为

$$
 n\big[g(v_C+\eta_Cw+s(B_1+d A_0+x A_1)+o(s))-r_C\big]+o(ns).
$$

B 热时令 $R_B=\ell_{v_B}/\ell_{a_B}$，B 零热时直接删带 $B_Z$ 的项。对上述两式线性化，得到每对固定允许扰动的界

$$
 \liminf\frac{w-E}{s}
 \ \ge\ \alpha\frac{(R_B-1)B_Z-x A_f}{\eta_B}
        +\frac{(\alpha-1)(B_1+x A_1)-d A_0}{\eta_C}.                 \tag{4}
$$

两端允许独立选 Fisher 开球。B 热成本为

$$
 I_B=\frac{x c_f^2}{t(1-t)}+
             \frac{x t B_f^2+B_Z^2}{v_B(1+v_B)}<1 .
$$

余模 $c_Z=(A_f-tB_Z)/(1+v_B)$ 实现相同透射，余模输入比例零，故其损耗斜率不另付成本。B 零热仅 $I_B=x A_f^2/[\eta_B(1-\eta_B)]<1$。C 成本为

$$
 I_C=\frac{d c_0^2+x c_1^2}{t(1-t)}
    +\frac{d t B_0^2+(1+x t)B_1^2}{v_C(1+v_C)}<1 .
$$

严格退化时 $v_C>0$。取等且 $v_C=0$ 时令 $B_0=B_1=0$ 并删去整个热项。各参数在原信道处固定切向，严格退化使小扰动后的标量模拟仍合法。

分别取两个开椭球上线性目标的上确界。恒等式
$(1+v)^2t(1-t)+t v(1+v)=\eta(1+2v-\eta)$ 给 B 目标范数 $\sigma_B$，对 C 给

$$
 \frac1{\eta_C^2}\Big(\eta_C(1+2v_C-\eta_C)
              [d+(\alpha-1)^2x]+(\alpha-1)^2 v_C(1+v_C)\Big)=T_{\rm C}^2
$$

为其平方。故两个单位球给出 $U$。半径改为 $\sqrt{2\beta_j}$ 后各项按半径线性缩放。只先取固定的严格内点，随后才取上确界。证明不要求在 Fisher 边界处保高成功。
