# \#599 零边际投影、共享模数与素数间隔 168

[候选证明](paper.md) · [离线阅读版](paper.html) · [中文导读](guide.zh.md) · [式 (5.8) 勘误](erratum.md) · [复算入口](reproduce.py) · [验证范围](verification.json)

这份多模型协作研究稿提出相邻素数间隔下极限 $H_1\le168$ 的候选证明。它没有指定无穷次出现的间隔，也没有解决孪生素数猜想。

**验证范围**　这份书面稿没有全文 Lean 验证或外部同行确认。完整证明链仍待独立验真，尤其是第 4 节的分布估计、第 5.5 节的六阶迹界以及第 7 至 9 节的配对论证。有限计算只核对文中列出的对象。

**式 (5.8)**　正文已注明首行要求 $A\ne0$，次行要求 $AB\ne0$。频率允许为零。勘误另列零参数公式及证明。

## 复算

使用小端 x86-64 Linux、Python 3.12、[依赖清单](data/requirements.txt) 和支持 C++20 的 GCC。由本目录执行以下命令。

```sh
sha256sum -c MANIFEST.sha256
python3 -B reproduce.py
python3 -B reproduce.py --full --workers 4
```

第一种复算使用随文保存的 43 行数据，核对主项、Gram 矩阵、下逼近、分布参数与结算。全量复算重建定点矩及各表，另核对各项上界。程序在临时目录运行，整数实现见 `integer/`，输入见 `data/`。第 10 节的正性余量以十的负十五次方为单位，应为 14790209668。

## 补充核算

[式 (5.40) 的另一种证明](checks/parameters.md)以线性比较求得两族最小指数差。以下三个程序分别核对参数、有限域恒等式及勘误的零参数公式。

```sh
python3 -B checks/parameters.py
python3 -B checks/finite_checks.py
python3 -B checks/zero_parameters.py
```
