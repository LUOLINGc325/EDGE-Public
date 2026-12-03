# 条纹序与超导共存的复算

在本目录运行下列命令。数值脚本使用 Node.js，运行时无需联网，结果写入标准输出。

## 微观候选模型

```sh
node reproduction/verify-ground-state.mjs
node reproduction/verify-thermal.mjs
node reproduction/verify-coulomb.mjs
```

三份脚本分别检查零温参数、有限温度相选择和库仑排斥下的电荷谱。浮点诊断的末位可能随运行环境而变化。

[论文使用的有限温度图](thermal-selection.svg)可以用 [绘图脚本](reproduction/plot-thermal.mjs)复算。该脚本需要 [D3 3.5.17 源文件](https://github.com/d3/d3/blob/v3.5.17/d3.js)，并核对下载文件的 SHA-256。图形路径的末位数字可能随运行环境而变化。

```sh
node reproduction/plot-thermal.mjs /path/to/d3.js thermal-selection-rebuilt.svg
```

## 铜氧化物观测判据

```sh
node continuations/material-observables/round-2/verify.mjs
node continuations/material-observables/round-3/verify.mjs
node continuations/material-observables/round-3/phase-verify.mjs
```

对应输出为[电荷谱与临界分量](continuations/material-observables/round-2/results.json)、[配对响应](continuations/material-observables/round-3/results.json)和[空间相位](continuations/material-observables/round-3/phase-results.json)。

## 电荷散射与凝聚份额

```sh
node continuations/pairing-and-scattering/verify.mjs
node continuations/pairing-and-scattering/window-verify.mjs
```

对应输出为[凝聚界的有限体积检查](continuations/pairing-and-scattering/results.json)和[有限动量窗口检查](continuations/pairing-and-scattering/window-results.json)。
