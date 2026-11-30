# 快特征首面与有理理想计算

[快特征分析](../spatial_fast_characteristic/SPATIAL_FAST_CHARACTERISTIC_SHEAR.md)用于建立 $J$ 关于 $z$ 的代数性。此后，等阶除子论证可在紧留数曲线上应用。

## 四个多重面

由 $\gamma_a=\mu-1,\ \gamma_q=\mu-\beta/2,\ \gamma_g=\beta,\ \gamma_b=(4\mu+\beta-3)/6$，下面的首阶交会均需考虑。$\mathrm i$ 的相位变换完成后，多项式系数属于有理数域。

| 面 | $(\mu,\beta)$ | 所需结论 |
|---|---|---|
| $qab$ | $(5/2,2)$ | 九阶约束对 $q_2b_6\ne0$ 无解 |
| $qgb$ | $(9/2,3)$ | 九阶约束对 $q_2b_6\ne0$ 无解 |
| $gab$ | $(2,1)$ | 原行和留数曲线排除 $g_1\ne0$，包含 $b_6=0$ |
| $qga$ | $(3,2)$ 且 $\Lambda=0$ | 零 Euler 第一积分用十二阶的七条原行与整系数恒等式。非零 Euler 第一积分用紧曲线的除子和斜率方程。 |

以各面原行生成有理约束。第一个 $F_4$ 在 $c$ 上为二次，首项系数是非零常数。$F_6$ 有常数主元。消去后其余行在 $c$ 上至多一次。$qab,qgb$ 以保留非零主项后的标准基计算排除，$gab$ 使用原行与留数曲线。[含异常系数的 $gab$ 面](fast-gab.md)

## 为什么须核反向包含

Singular 4.3.2 的 `finalTest_std_comm` 将输入生成元对返回基约简，并对返回基调用 `verifyGB`。因此该终检确认 $I\subseteq J$ 与返回多项式确为其自身理想的标准基。即使随后另外确认 $J=K$，仍须核对 $K\subseteq I$。对 $J=(1)$，原生成元自动约简为零。简单例子是 $\mathbb Q[x]$ 中的 $(px-1)$，其中 $p$ 为素数。模 $p$ 时它成为单位理想，而在特征零中仍有根 $1/p$。这说明有限个模数的单位结果本身不能充当反向成员证书。[固定版本 Singular 源程序](https://github.com/Singular/Singular/blob/Release-4-3-2/Singular/LIB/modstd.lib#L442-L456)

确定性核验可直接在 $\mathbb Q$ 中求原输入的标准基、给出把 1 或指定幂写成原生成元线性组合的证书，也可使用低次结式按每个失效主元分支处理。

还有一个把有限域计算提升到特征零的充分条件。令 $A=\mathbb Z_{(p)}$，已有 $A[x_1,\ldots,x_m]$ 中实际生成的理想 $I$。若能在 $I$ 内给出每个 $x_i$ 的一个纯幂作为首单项且首系数为 $A$ 的单位，那么用这些关系下降首项即可将商作为有限 $A$-模生成。在这项条件建立后，有限域上的商长 $d$ 由 Nakayama 引理给出 $\dim_\mathbb Q ((A[x]/I)\otimes\mathbb Q)\le d$。当 $d=0$ 时这证明原理想在 $\mathbb Q$ 中为单位。若 $I_\mathbb Q\subseteq K$ 且可独立核验 $\dim\mathbb Q[x]/K=d$，维数夹逼证明 $I_\mathbb Q=K$。所用纯幂须从原生成元在局部整环中实际导出。

## 各首面的证书

[配套多项式数据](../../reproduction/relative-poles/README.md)给出四个面的两条速度与一个末行，可按变量顺序读取相应分子与分母。各消元保留该面的非零因子和全部有效剖面。[零 Euler 第一积分的整数恒等式](../../reproduction/relative-poles/qga_unit_identity.py) · [非零 Euler 第一积分的除子](fast-qga-euler-divisor.md) · [大斜率零点](qga-nonzero-euler-large-slope.md)
