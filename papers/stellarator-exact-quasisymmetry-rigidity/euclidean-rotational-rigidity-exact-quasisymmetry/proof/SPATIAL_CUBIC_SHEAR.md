# 所有退化实剖面的三阶正则端点排除

**命题。** 在三构形支配的普通相位上，取一般复无穷远赋值，设两个构形比留数代数独立、另一应变特征分量为单位，且归一化的 $p/z,\tau'/z^2$ 正则。若 $m=h_{03}=0$，三阶接触对每个固定实数 $\chi=2h_{12}-2Ak_1-4$ 都不相容。以下代数排除对每个固定复 $\chi$ 均成立。

由[纵向应变降维定理](SPATIAL_VERTICAL_STRAIN.md)，三构形支配时，物理应变平方和 $J_{\mathrm{phys}}=(w-p)^2+(z+m-\tau)^2$ 在 $\mathbb C(z,w)$ 上代数。由 $J_{\mathrm{norm}}=\epsilon^2J_{\mathrm{phys}}$、$x=\sigma\epsilon z$、$\sigma^2=-1$，三阶强迫是 $(\epsilon/(\sigma x))(\epsilon^2/J_{\mathrm{norm}})=-1/(zJ_{\mathrm{phys}})$ 的非零留数。在 $\mathbb C(z,w)$ 上，一般赋值的留数域为 $\mathbb C(w/z)$。有限代数扩张的留数仍在此域上代数。因此在 $x=1$ 的射影图中，强迫 $s\ne0$ 在 $\mathbb C(W)$ 上代数。下文独立证明这一条强迫条件与三阶端点场不相容。只对抽象端点方程、允许 $s$ 自由依赖 $W,L$ 时，需要另外的论证。原接触阶分类已将退化正则情形归至三阶。

## 从径向行确定关于 L 的次数

写 $U=W+1$，令 $B=\beta-r-2(L+1)$，以 $D=\delta B$ 为角坐标，$t=\chi s$。$\delta$ 是射影弧长导子。消去旧二阶角坐标的代换为
$$
 d_{\rm old}=D+2r\beta+2(W-L)\beta+\delta r+2\delta L .
$$
这是首项系数为一的多项式代换。三条原行给
$$
 \begin{split}
 \delta W&=U(2L-W+1),\qquad \delta L=-L(2U+B),\qquad
 \delta s=-2(r+W-L)s,\\
 \delta r&=-2r^2+(-3W+8L-1)r/2+(LU-B)/2\\
 &\hspace{6mm}-sL(3W+2L+B+4)/16+t(-W^2+4L+1)/16 .
 \end{split}
$$
其余两式写作 $\delta D=G$ 和 $R=0$。脚本从原物理行重建 $G,R$。

取包含 $s$ 的 $\mathbb C(W)$ 有限代数扩张 $K$。特征零让 $d/dW$ 唯一延拓到 $K$。由 $\delta s=s_W\delta W$，
$$
 a=1-U s_W/s,\qquad
 r=aL-\{U+(W-1)a\}/2 .
$$
$L$ 在 $K$ 上超越。把这个 $r$ 沿流求导，与径向行相比，得到
$$
 [8+(s-16a)L]B=P(L),\qquad P\in K[L],\quad\deg P\le2 .
$$
括号的常数系数为八。若 $B$ 有有限极点，只能是非零 $L_0\in K$ 处的一阶极点。写 $y=L-L_0$、$B=b/y+O(1)$。由 $\delta y=-L_0 b/y+O(1)$ 得 $D=L_0b^2/y^3+O(y^{-2})$，进而 $\delta D=3L_0^2b^3/y^5+O(y^{-4})$。原 $G$ 关于 $B$ 至多二次，关于 $D$ 至多一次，且 $D$ 的系数不含 $B$。它在此处至多有三阶极点。因此 $B\in K[L]$。

若 $B=bL^2+O(L)$、$b\ne0$，则 $D=-2b^2L^4+O(L^3)$、$\delta D=8b^3L^6+O(L^5)$。给 $W,s,t$ 权零，给 $L,r,B,D$ 权 $1,1,2,4$，原 $G$ 的每个单项式权至多五。由此 $B=cL+e$，且 $D=kL^2+O(L)$。以上两次极点比较容许 $s-16a=0$。

## L 无穷远处的四变量恒等式

令 $\nu=2U\,d/dW$。若 $f\in K[L]$ 的 $L^n$ 系数为 $f_n$，且更高系数全为零，则 $\delta f$ 的 $L^{n+1}$ 系数为 $\nu f_n-ncf_n$。取原场和余量的最高 $L$ 次，得到
$$
\begin{aligned}
 \nu a&=-2a^2+ac+4a-cs/16-s/8,\\
 \nu c&=c^2+k,\\
 \nu k&=12ac-4ak-2c^2+2ck-cs/2-8c+ks/8+6k,\\
 \nu s&=2(1-a)s .
\end{aligned}
$$
第三行的 $L^4$ 系数必须为零，它等于
$$
\begin{aligned}
 Q={}&-12a^2c+4a^2k-4ac^2+acs/2-44ac-aks/8+4ak-72a\\
 &-c^3-20c^2+cks/16+9ck+5cs/4+12c-k^2+ks/8-6k+9s/2 .
\end{aligned}
$$
公式逐项从原场取得，$\chi$ 已消去。令 $P=a-s/16$。则 $\nu P=(c+4-2a)P$。把 $\nu^j Q/j!$ 中的 $a$ 写成 $P+s/16$，乘以正的有理常数，得到整系数本原多项式 $Q_j$。附带的有理多项式系数 $A_0,\dots,A_5$ 在 $\mathbb Q[k,P,c,s]$ 中满足
$$
                   \sum_{j=0}^5 A_j Q_j=P^5 .
$$
校验只做精确多项式乘加。六个系数的单项式数依次为 $386,240,162,109,74,14$。在任一端点函数域，左边为零，故 $a=s/16$。此外，用九个余量消去 $c,k$，所得 $\mathbb Q[P,s]$ 理想的约化基为 $P^4s,P^5,P^3s^3$。

## 原第三行的四个系数完成排除

置 $h=(W-1)/2$、$y=L-h$，从而 $U=2(h+1)$，$r=ay-U/2$。写 $B=v-2U+cy$。比较 $\delta r$ 两种表达的 $y^0,y^1,y^2$ 系数，乘十六后依次为
$$
\begin{aligned}
 0={}&\Delta v+4h^2(s+t+8)+3hs-32,\\
 0={}&\Delta c+(s-16a)v-112ah-64a+6hs+16h+3s-4t+16,\\
 0={}&(s-16a)c+32a^2-64a+32(h+1)a_h+2s,\qquad
 \Delta=8+h(s-16a).
\end{aligned}
$$
此时 $a=s/16$，故 $\Delta=8$。动力学给 $(h+1)s_h/s=1-s/16$，即 $(h+1)(16/s-1)$ 的导数为零。$\mathbb C(h)$ 的有限代数函数域的常数域仍为 $\mathbb C$。因此存在 $\lambda\in\mathbb C$ 使
$$
 s=\frac{16(h+1)}{h+1+\lambda},\quad t=\chi s,\quad
 c=\frac{(h+1)(s-16)+4t}{8},\quad
 v=\frac{32-4h^2(s+t+8)-3hs}{8}.
$$
这也涵盖常数 $s=16$。因 $\delta h=Uy$、$\delta y=-(h+y)(v+cy)-Uy$，在 $L=h$ 处 $r=-U/2$、$B=v-2U$、$D=-hcv$。此处只是对 $K[L]$ 中的多项式作代换。令 $d_\lambda=h+1+\lambda$，对原物理第三行的这个值有精确等式
$$
 d_\lambda^4 R\big|_{L=h}=512h(h+1)^3 F(h,\lambda,\chi),\qquad
 F\in\mathbb Q[h,\lambda,\chi],\quad\deg_h F=7 .
$$
$h$ 在 $\mathbb C$ 上超越，所以 $d_\lambda,h,h+1$ 对每个常数 $\lambda$ 都是函数域中的单位。实际端点要求 $F$ 的全部系数同时为零。下面四条有理系数恒等式给出矛盾。
$$
\begin{aligned}
 [h^7]F &=(2\chi+3)^3/8,\\
 [h^0]F\big|_{\chi=-3/2}&=3(2\lambda+3)(\lambda+1)^3/256,\\
 [h^3]F\big|_{\chi=-3/2,\lambda=-1}&=27/32,\\
 [h^1]F\big|_{\chi=-3/2,\lambda=-3/2}&=-569/1024 .
\end{aligned}
$$
前两式强制 $\chi=-3/2$ 且 $\lambda=-1$ 或 $-3/2$，后两式分别排除。归一化方程有理，两种特征符号均包含在这个论证中。

## 两个原坐标截面的独立核对

取 $(W,L)=(2,1)$ 和 $(3,1)$，对应 $h=1/2,1$。分母 $h+1+\lambda$ 至多在其中一处为零，$h+1$ 在两处均非零。在另一处，$s\ne0$ 且有理函数 $a,c,v$ 及其导数全正则。$r,B,D,d_{\rm old}$ 都由上述多项式或规则微分取得，故可代入。先对整个原系统取前九个余量，再代入构形值。在 $t=\chi s$ 暂作独立变元时，两次仿射消元的特征零约化基如下。表内 $b=\beta$、$d=d_{\rm old}$。

| $(W,L)$ | 约化基 |
| --- | --- |
| $(2,1)$ | $9s-8t,\ 360d+205t+3168,\ 120b-55t-408,\ 360r-65t+216,\ t^2$ |
| $(3,1)$ | $9s-8t,\ 27d+31t+144,\ 108b-61t-360,\ 108r-25t+72,\ t^2$ |

两个基都强制 $s=0$。相容候选至少正则地到达其中一个截面，这也给出独立矛盾。前一节的单个物理行恒等式已在整个 $\mathbb C(h)$ 上完成证明。

## 复算

在 `proofs/` 目录运行下列命令。默认入口从物理行重建坐标、核验加权界、逐项检查压缩文件中的有理多项式恒等式，再核验四个末阶系数。两个可选参数调用已安装的 Singular，通过有理多项式理想的双向包含检验消元与两个截面。设置 `MSOLVE` 为可执行文件路径时，也可用 msolve 重复原有的有序基计算。

```sh
python spatial_cubic_shear.py
python spatial_cubic_shear.py --eliminate --sections
```

最小复算文件为 [spatial_cubic_shear.py](../reproduction/proofs/spatial_cubic_shear.py) 和 [spatial_cubic_shear_identity.json.gz](../reproduction/proofs/cubic-shear/index.json)。这一排除与[非退化正则端点](SPATIAL_REGULAR_CONTACT.md)及[快极点排除](SPATIAL_VERTICAL_STRAIN.md)合并，说明每个固定实剖面的变曲率普通相位都满足一个非零的曲率、剪切与挠率多项式关系。
