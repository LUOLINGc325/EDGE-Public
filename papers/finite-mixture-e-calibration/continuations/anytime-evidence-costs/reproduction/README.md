# 复核说明

主稿 SHA-256 为 0b6f2ae37506fe490c564f2acd0f292b98d5aedb53557e9f3daf87247a21b2ad。正文是解析证明。脚本提供有限代数检查，不作为上下界或极限的证据。

在本目录执行 `python check.py`，使用 Python 3.12、NumPy 和 SciPy。检查三种二维精度矩阵下式 (1) 的差分、四种方差膨胀下式 (11) 的简化，以及三组幂次与五个参数点的八点概率、得分交叉项和剩余方差。预期输出

```
Gaussian centered likelihood identity and stable constant OK
Eight-point normalization, score orthogonality and residual variance OK
```

非高斯极限用第 8 节比较上下界，再按第 9 节对式 (12) 取尺度极限。检查脚本未尝试从短时域数值推断慢增长渐近式。
