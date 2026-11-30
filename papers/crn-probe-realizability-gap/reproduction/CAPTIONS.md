# Scientific figure captions

## Figure R1. Exact activity-entropy resource boundary

Files: `resource_frontier.pdf` and `resource_frontier.png`.

The active-channel affinity ratio is $K=3$, the number of intermediates is
$d=2$, and the required true spectral relaxation rate is $\gamma=1$.
Total stationary mass is one; entropy uses natural logarithms and $k_{\rm B}=1$.
Both axes are normalized by $\gamma$, so their numerical values do not depend
on the chosen unit of time. The contrast transition is $r_c=5/3$.

**(a)** At $r=1.30$, the solid segment is the attained Pareto frontier of
positive-rate designs. It is parameterized by
$x=S/\gamma\in[d/(d+2),1/q)$, where
$q=(K-1)(r+1)/[2(K-r)]$, with
$\mathcal A/\gamma=[d-1+\chi+(1+2/d)x]/(d+2)$ and
$\sigma/\gamma=\xi-\zeta x$. Here
$\chi=4r/(1+r)^2$,
$\xi=2a\log K(K-r)(Kr-1)/[(K+1)(K-1)(r+1)]$,
$\zeta=a\log K(K-1)(r+1)/[2(K+1)]$, and
$a=2/[(d+2)(1+r)]$.
The filled left endpoint is attained. The hollow right endpoint would require
$\beta=0$ and is excluded from the strictly positive design class; the line
ending at that marker denotes the limiting segment, not attainment of that point.

**(b)** At $r=2.20$, the Pareto boundary of the **closure of the feasible budget
region** is the single hollow point
$(\mathcal A/\gamma,\sigma/\gamma)
=([d+\chi qd/(d+2)]/(d+2),\omega d/(d+2))$,
where $\omega=a\log K(r-1)/2$.
The point itself is not attained, and the actual strictly positive cost set
has no Pareto-minimal point. Gray filled points are feasible positive-rate
examples with $x=d/(d+2)$, $dt/\gamma=d/(d+2)$ and
$\kappa/\gamma=qd/(d+2)+\delta$, for
$\delta\in\{0.025,0.07,0.16,0.30,0.50\}$.
Their dashed connection is only a path approaching the excluded closure optimum;
it is not an additional Pareto frontier. No simulation or optimizer is used in
this figure: it directly evaluates the proved formulas.

## Figure R2. Boundary mixing of explicit positive-rate constructions

Files: `boundary_mixing.pdf` and `boundary_mixing.png`.

Every plotted ordinate is the stored `construction_t_mix` in
`results/boundary_mixing_diagnostics.json`, computed by locating the
$\sup_x\|P_t(x,\cdot)-\pi\|_{\rm TV}=1/4$ crossing using
`scipy.linalg.expm` for the actual constructed generator. Total stationary mass
and physical total activity are both one; $K=3$ and $\varepsilon=K-r$.
The vertical axis $\mathcal A\,t_{\rm mix}(1/4)$ is dimensionless.
Markers show computed values; joining lines are visual guides.
These data are construction times, not optimized mixing times over all
realizations. Finite checks do not constitute a universal proof of optimality
or of the asymptotic theorem.

**(a)** Three fixed profiles are shown. The interior singleton is the path
$A-C-B$ with profile $(0,1/3,1)$ and reference passive conductances $(2/3,1/3)$.
The interior plateau has profile $(0,1/2,1/2,1)$, edges
$AC_1,C_1B,AC_2,C_2B,C_1C_2$ and reference conductances $(1,1,1,1,3)$.
The anchored example has profile $(0,0,0,1,1,1)$ on vertices $0,\ldots,5$,
with $A=0$, $B=5$, edges $(0,1),(1,2),(3,4),(4,5),(0,5)$ and reference
conductances $(1,2,3,1,1)$. Each is evaluated at
$\varepsilon\in\{1/2,1/4,1/8,1/16,1/32,1/128,1/512\}$.
Strict-gradient conductances are scaled by
$\varepsilon/[2(r-1)\mathsf C]$, where
$\mathsf C=\sum_{j\sim B}c_{Bj}(1-\theta_j)$ is the reference boundary
conductance; equal-profile conductances remain at their reference values.
Before activity normalization the active multipliers are
$\alpha=1$ and $\beta=\varepsilon/[2(Kr-1)]$.
The actual generators and physical rates are then divided by their total
activity. Interior-component constructions slow as the endpoint is approached,
whereas the chosen anchored construction has bounded mixing time in this range.
The three examples have different state spaces; this is a comparison of the
two structural behaviors, not an optimum-to-optimum comparison between graphs.

**(b)** Two independent paths $A-C_i-B$ have intermediate profiles
$\theta_1=\varepsilon^p/8$ and $\theta_2=1-\varepsilon^p/4$, with
$p\in\{0,1,2\}$ and
$\varepsilon\in\{1/4,1/16,1/64,1/256,1/1024,1/4096\}$.
Let $W=\sum_i\theta_i(1-\theta_i)$ and
$L=\min\{1,\varepsilon/[2(r-1)W]\}$.
Before normalization, the passive rates are
$p_i=L(1-\theta_i)$, $q_i=L\theta_i$ and the active multipliers are
$\alpha=1$, $\beta=[\varepsilon-(r-1)LW]/(Kr-1)>0$.
All physical rates are again rescaled to total activity one.
The fixed interior profile ($p=0$) and profiles converging to the boundary
($p=1,2$) display the predicted crossover associated with
$\max\{1,W/\varepsilon\}$. The plotted values are the measured construction
times rather than the upper or lower bounds used in the proof.

## Reproduction and scope

Run `python code/verify_resource_frontier.py`,
`python code/verify_boundary_mixing.py`, then `python code/build_figures.py`
from this continuation directory (or invoke the scripts by absolute path).
The figure builder preserves the diagnostic files and reads the mixing data
without fitting or altering values. Output hashes and the exact input hash are
recorded in `results/figure_manifest.json`. Visual review is recorded separately
in `results/figure_visual_check.md`.
