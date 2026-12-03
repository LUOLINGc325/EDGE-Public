# 复现图 1 与有限证书

从本项目目录运行下列命令可重算谱界和有限相位响应证书。

```sh
node reproduction/spectral-certificate.mjs
node reproduction/finite-response-certificate.mjs
```

[有限样品说明](finite-sample/README.md)列有模拟参数、相互独立的链种子、采样流程和图表的取样规则。

```sh
cd finite-sample
python3 plot.py
```

绘图使用 Python 和 Matplotlib，从随附的三批数据生成图 1。若需重新模拟单个参数点，可按有限样品说明编译 C++20 程序。随机种子使用 64 位整数，读取 JSON 时应保持整数精度。
