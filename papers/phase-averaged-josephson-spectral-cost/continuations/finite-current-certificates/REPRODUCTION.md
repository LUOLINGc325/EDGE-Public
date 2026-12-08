# 数据与复算

- [resource_frontier.png](figures/resource_frontier.png)
- [exact_certificates.json](reproduction/exact_certificates.json)
- [finite_design_certify.py](reproduction/finite_design_certify.py)
- [finite_design_lp.py](reproduction/finite_design_lp.py)
- [finite_design_lp_certified_r1o24_t0.json](reproduction/finite_design_lp_certified_r1o24_t0.json)
- [finite_design_lp_certified_r1o24_t0001.json](reproduction/finite_design_lp_certified_r1o24_t0001.json)
- [finite_design_lp_certified_r79o2000_t0.json](reproduction/finite_design_lp_certified_r79o2000_t0.json)
- [finite_design_phase_n10_t0.json](reproduction/finite_design_phase_n10_t0.json)
- [finite_design_phase_n24_t0.json](reproduction/finite_design_phase_n24_t0.json)
- [finite_design_phase_n24_t0001.json](reproduction/finite_design_phase_n24_t0001.json)
- [finite_design_published_N78_exact_reference.json](reproduction/finite_design_published_N78_exact_reference.json)
- [finite_design_r00395_t0.json](reproduction/finite_design_r00395_t0.json)
- [finite_design_reference.py](reproduction/finite_design_reference.py)
- [finite_design_t0.json](reproduction/finite_design_t0.json)
- [finite_design_t0001.json](reproduction/finite_design_t0001.json)
- [finite_design_verify_lp.py](reproduction/finite_design_verify_lp.py)
- [finite_parameter_bounds.json](reproduction/finite_parameter_bounds.json)
- [verify_resource_bounds.py](reproduction/verify_resource_bounds.py)

从本文目录运行下列命令可重算整数区间证书。

```sh
cd reproduction
python3 finite_design_verify_lp.py finite_design_t0.json --r 1/24
python3 finite_design_verify_lp.py finite_design_r00395_t0.json --r 79/2000
python3 finite_design_verify_lp.py finite_design_t0001.json --r 1/24 --time-radius 1/1000000 --manufacturing-phase-radius 1/200000000
python3 finite_design_certify.py --n 24 --t 0 --attack 1/200000
python3 finite_design_certify.py --n 10 --t 0 --attack 1/50
python3 finite_design_certify.py --n 24 --t 1/1000 --attack 3/1000000
python3 finite_design_reference.py
```
