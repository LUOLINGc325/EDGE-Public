# 涡旋排及壁层常数的有限计算

在本目录下使用支持有符号 128 位整数和负数算术右移的 GCC，以及保留断言的 Python 3。三个程序均无需网络。

```sh
g++ -std=c++20 -O2 -fsanitize=undefined -fno-sanitize-recover=all DB-check.cpp -o db-check
./db-check
python3 DY-check.py
python3 EW-check.py
```

DB 检查第七卷 DB4 的区间盒，首行应为 `share 49`，末行应为 `1 4 -1 63023`。DY 给出第四卷 DY7 使用的严格区间。EW 在同目录载入 DY，检查后续壁层常数。EW 成功时无须输出文字，以全部断言通过并正常退出为准。

这些有限检验只对应所列计算。理论论证见[第四卷](../../V04/paper.md)、[第七卷](../../V07/paper.md)和[第十二卷](../paper.md)。
