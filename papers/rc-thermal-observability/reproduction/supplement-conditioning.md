# Supplement S1: ill-conditioning near a symmetric observable-tree limit

This supplement supplies a closed proof of the conditioning statement in Section 9 of the frozen manuscript *Topology determines thermal observability in calibrated passive RC networks*. It does not alter the manuscript's hypotheses, exact identifiability theorem, or main contribution.

## Statement

Consider three unit capacitors, observed node \(p=1\), and the tree with resistor edges \(01,12,13\). Their conductances are \(1,1,h\), where \(h=1+\varepsilon\) and \(\varepsilon>0\). All three bath temperatures are unknown. Let \(A_\varepsilon\) be the linear map from the ordered temperature vector \((T_{01},T_{12},T_{13})\) to the normalized scalar spectra
\[
 \bigl(\Phi_T(0),\Phi_T(1),\Phi_T(\sqrt2)\bigr)/(2k_B).
\]
Here the angular frequencies are \(0,1,\sqrt2\), so their squared frequencies are \(0,1,2\). Every \(A_\varepsilon\) is invertible, but its Euclidean condition number satisfies
\[
 \lim_{\varepsilon\downarrow0}\kappa_2(A_\varepsilon)=+\infty.
\]
Thus exact recovery on observable trees has no uniform conditioning bound, even within this fixed topology and these fixed sampling frequencies.

## Proof

The grounded conductance matrix is
\[
 G_\varepsilon=
 \begin{pmatrix}
 h+2&-1&-h\\
 -1&1&0\\
 -h&0&h
 \end{pmatrix}.
\]
For \(x\ne0\), its quadratic form is
\[
 x^\mathsf TG_\varepsilon x=x_1^2+(x_1-x_2)^2+h(x_1-x_3)^2>0.
\]
The determinant of the observability matrix is
\[
 \det[e_1,G_\varepsilon e_1,G_\varepsilon^2e_1]=h(h-1)=\varepsilon(1+\varepsilon)>0.
\]
Consequently the graph satisfies the frozen theorem's positive-conductance and port-cyclicity assumptions for every \(\varepsilon>0\).

Write \(s\) for the Laplace variable. Direct determinant and adjugate calculations give
\[
 d_h(s)=\det(sI+G_\varepsilon)
       =s^3+(2h+3)s^2+(4h+1)s+h,
\]
and, in edge order \(01,12,13\),
\[
 q_{01}(s)=(s+1)(s+h),\qquad
 q_{12}(s)=s(s+h),\qquad
 q_{13}(s)=s(s+1).
\]
The edge conductance multiplies each squared transfer. Thus, at squared frequency \(t\ge0\), the row of the normalized temperature-to-spectrum map is
\[
 \frac{\big((1+t)(h^2+t),\ t(h^2+t),\ ht(1+t)\big)}{D_h(t)},
 \quad
 D_h(t)=[h-(2h+3)t]^2+t[(4h+1)-t]^2.
\]
For the three selected values,
\[
 D_h(0)=h^2,\quad
 D_h(1)=D_1=17h^2+6h+9,\quad
 D_h(2)=D_2=41h^2+20h+38,
\]
which are positive for \(h\ge1\). In particular,
\[
 A_\varepsilon=
 \begin{pmatrix}
 1&0&0\\
 \frac{2(h^2+1)}{D_1}&\frac{h^2+1}{D_1}&\frac{2h}{D_1}\\
 \frac{3(h^2+2)}{D_2}&\frac{2(h^2+2)}{D_2}&\frac{6h}{D_2}
 \end{pmatrix}.
\]
Expanding along its first row,
\[
 \det A_\varepsilon
 =\frac{2h(h^2-1)}{D_1D_2}>0
 \quad(\varepsilon>0).
\]
This directly proves invertibility without appealing to a numerical rank threshold.

Set \(\theta=(0,1,-1)^\mathsf T\), whose Euclidean norm is \(\sqrt2\). The explicit rows yield
\[
 A_\varepsilon\theta
 =\left(0,\frac{(h-1)^2}{D_1},
              \frac{2(h-1)(h-2)}{D_2}\right)^\mathsf T.
\]
This vector is nonzero for \(\varepsilon>0\) and tends to zero as \(\varepsilon\downarrow0\), since \(D_1\to32\) and \(D_2\to99\). The first row of \(A_\varepsilon\) is \((1,0,0)\), so
\[
 \|A_\varepsilon\|_2\ge1.
\]
Applying its inverse to \(A_\varepsilon\theta\) gives
\[
 \sqrt2=\|\theta\|_2
 \le \|A_\varepsilon^{-1}\|_2\,\|A_\varepsilon\theta\|_2.
\]
It follows that
\[
 \kappa_2(A_\varepsilon)
 =\|A_\varepsilon\|_2\|A_\varepsilon^{-1}\|_2
 \ge \frac{\sqrt2}{\|A_\varepsilon\theta\|_2}
 \longrightarrow+\infty .
\]
This proves the assertion. At \(\varepsilon=0\), the two leaf transfers coincide and \(\theta\) is exactly invisible; this endpoint is outside the cyclic class. \(\square\)

## Scope

The norm is the Euclidean operator norm in the displayed temperature and spectral coordinates. The unnormalized spectrum map is \(2k_B A_\varepsilon\) and has the same condition number: positive homogeneity of the norm and \((cA)^{-1}=c^{-1}A^{-1}\) give \(\kappa_2(cA)=\kappa_2(A)\) for every \(c>0\). The conclusion is a failure of a uniform inverse bound, not a claim that any fixed \(\varepsilon>0\) loses uniqueness. No convergence rate, noisy estimation theorem, unknown-hardware inference, or uniform statistical sample bound is asserted. The singular limiting hardware is used only to prove ill-conditioning of the neighboring observable networks.

The proof uses the parent paper's scalar spectrum convention and elementary finite-dimensional matrix algebra. It makes the qualitative conditioning boundary explicit; no separate general theorem on statistical estimation is claimed.
