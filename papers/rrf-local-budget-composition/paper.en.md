# Exact fixed-clock network composition and lossless convexification of dynamical families

## 摘要

We give a finite necessary-and-sufficient test for robust composition in finite-dimensional rate-and-roughness friction networks with arbitrary prescribed positive material ratios, clocks, and direct coefficients. Stability is required for every finite positive local spectrum and every symmetric positive-grounded stiffness strictly above the scalar budgets. For any finite number of sites, this property is equivalent to the corresponding universal property for every two-site sublist. It is also equivalent to testing each weak material's budget-attainment multiplier against every other material at that one frequency. Each ordered test reduces to evaluation at the unique positive root of a cubic. Equality in these algebraic tests is admissible, and failure has a strict two-site physical counterexample for every prescribed positive direct-coefficient pair.

The central step rules out a full-frequency mismatch hidden from both budget frequencies when two weak materials have different ratios. Global contact-branch monotonicity turns the mismatch set into a single interval of clock ratios. A strict equal-height, equal-slope curvature comparison forces the interval's extreme boundaries to occur at budget frequencies. The curvature comparison is proved by two rational corrections that cancel between the compared contacts, together with three explicit integer-polynomial positivity certificates covering the full physical domain. These are exact algebraic certificates, with no numerical sampling premise.

We also characterize when testing a prescribed pure dynamical family certifies all its finite probability mixtures for every stable real rational feedback plant. For an arbitrary compact family of actual strictly proper stable kernels, with joint continuity including DC and a stable weighted global bound, universal completeness holds exactly when every frequency value set has a convex filled hull. Failure admits a finite strictly proper Hurwitz plant that stabilizes the entire pure family and strictly destabilizes a positive two-mode mixture. Independent scalar channels satisfy the corresponding multichannel statement. Separate open-family results give complete first-order amplitude conditions and second-order resonant classifications, including exact positive-damping windows for power laws and the unrestricted positive damping at exponent one.

All statements concern the specified finite-dimensional linear models. The network criterion quantifies over every admissible stiffness for a material sublist; it is not a criterion obtained by inspecting the two-by-two principal submatrices of one chosen network. Arbitrary full-block matrix uncertainty, a uniform decay margin over all admissible systems, and nonlinear or empirical earthquake prediction are outside the conclusions.

## 精确命题

**Complete fixed-clock network classification (Part M).** Fix any finite nonempty list of parameters $A_i,R_i,\rho_i>0$. At site $i$, allow arbitrary finite spectra with $p_{ij}>0$, $\sum_jp_{ij}=1$, and
$$
r_{ij}=R_ix_{ij}(1+x_{ij}),\qquad
C_{ij}=\rho_iR_ix_{ij},\qquad x_{ij}>0.
$$
The characteristic matrix of the specified finite realization is
$$
F(s)=K+\operatorname{diag}\left[
A_is-A_i\sum_jp_{ij}\frac{C_{ij}s}{s+r_{ij}}
\right].
$$
The physical stiffness $K$ is real symmetric, has nonpositive off-diagonal entries and strictly positive row sums, and satisfies
$$
K-\operatorname{diag}B\succ0,\qquad
B_i=A_ib_i,\qquad
b_i=\frac{R_i}{4}(\rho_i-1)_+^2.
$$
For a sublist $S$, let $\mathcal C_S$ mean internal Hurwitz stability for every permitted spectrum and every permitted stiffness on that sublist, with its parameters fixed.

For a pure mode define
$$
u_i(x,W)=\frac{C_iW}{r_i^2+W},\qquad
d_i(x,W)=1-\frac{C_ir_i}{r_i^2+W},
$$
and the all-mode multiplier interval
$$
I_i(W)=\{\gamma:u_i(x,W)-\gamma d_i(x,W)\le b_i
\text{ for every }x>0\}.
$$
For each weak site, meaning $\rho_i>1$, put
$$
h_i=\frac{\rho_i-1}{2},\qquad
\Gamma_i=R_ih_i(1+h_i),\qquad
W_i=R_i^2h_i^3(1+h_i).
$$
Then the following are equivalent:

1. $\mathcal C_{\{1,\ldots,n\}}$.
2. $\mathcal C_{\{i,j\}}$ for every pair of distinct sites.
3. $\bigcap_i I_i(W)\ne\varnothing$ for every $W>0$.
4. $\Gamma_i\in I_j(W_i)$ for every weak $i$ and every $j\ne i$.

For each ordered pair in condition 4, put $\lambda=b_j+\Gamma_i>0$ and
$$
\begin{aligned}
a_4&=\lambda R_j^2,&
a_3&=(2\lambda-\rho_j\Gamma_i)R_j^2,\\
a_2&=(\lambda-\rho_j\Gamma_i)R_j^2,&
a_1&=-\rho_jR_jW_i,&
a_0&=\lambda W_i.
\end{aligned}
$$
There is exactly one positive root $\xi$ of
$$
4a_4\xi^3+3a_3\xi^2+2a_2\xi+a_1=0.
$$
The ordered test is equivalent to the finite algebraic inequality
$$
a_0-3a_4\xi^4-2a_3\xi^3-a_2\xi^2\ge0.
$$
Thus at most $n_{\rm weak}(n-1)$ unique-positive-cubic-root tests decide the property. The criteria do not contain the direct coefficients $A_i$: for each fixed material-ratio and clock list, either every positive direct-coefficient vector has the universal property or none does. If a test fails, the specified pair has a pure-mode, strictly positive-grounded, strict-budget realization with a right-half-plane eigenvalue for every prescribed positive pair of direct coefficients. The strict witness extends to the full list, and can be made connected. The empty collection of tests covers lists with no weak sites and the single-site case.

**Compact dynamical families (K1–K3).** Let $X$ be any nonempty compact parameter space and let $h_x$ be actual real rational strictly proper kernels with specified Hurwitz realizations. Assume joint continuity on $X$ times every compact subset of the closed right half-plane, including zero, and a stable proper real rational weight $W_0$ such that $W_0(i\omega)\ne0$ for $\omega>0$ and
$$
\sup_{x\in X,\ \Re s\ge0}|W_0(s)h_x(s)|<\infty.
$$
For $K_\omega=\{h_x(i\omega):x\in X\}$, let $\widehat K_\omega$ be $K_\omega$ together with all bounded complementary components. Universal pure-mode completeness for every stable proper real rational plant is equivalent to convexity of $\widehat K_\omega$ at every positive frequency, or equivalently
$$
\partial\operatorname{conv}K_\omega\subseteq K_\omega
\qquad(\omega>0).
$$
Every failure has a finite real strictly proper Hurwitz-plant strict two-mode witness. Independent scalar channels satisfy the multichannel counterpart. A finite family is universally complete exactly when its transfer functions are all identical. The noncompact endpoint family in I1 retains its separate hypotheses.

**Retained specializations (G, H, I, J and L).** The first-order classification is
$$
(1/a)''\ge0,\qquad (r^2/a)''\ge0,
$$
under Part G's own positivity, regularity and endpoint assumptions. For the second-order kernels
$$
h_r(s)=\frac{a(r)}{s^2+2\zeta rs+r^2},
\qquad \zeta>0,
$$
Part I gives its distinct $C^2$ amplitude-law criterion and complete power-law damping windows for $0<\alpha<2$. At $\alpha=1$, every $\zeta>0$ is admissible. Part J gives the sharp material-ratio classification when compatibility is required for every positive clock vector. Part H retains its exact fixed-parameter two-site feasibility elimination and the strict physical budget-mismatch converse. Part L retains the weak–nonweak one-frequency reduction and its sharp explicit clock threshold, including $\rho_{\rm s}=1$ and equality, together with its complete contact-coordinate derivation.

### Relation to the closest methods

The RRF constitutive source [1] identifies stability with multiple state variables as a direction requiring further analysis. Our exact robust-composition property is a specified finite-dimensional linear problem motivated by that direction; it is not identified with all stability questions for the nonlinear constitutive law.

Boundary and zero-exclusion arguments are classical. In particular, [3, Theorem 2.1] transfers stability from a subfamily covering the value-set boundary. Part K uses that mechanism through a positive DC anchor and continuity of convex frequency value sets. Its additional converse preserves an entire prescribed compact pure family while constructing a finite strictly proper stable plant that destabilizes a two-mode mixture. The construction uses conformal avoidance and stability-preserving approximation techniques credited in [10]–[12]. No new general boundary-crossing principle is claimed.

The network separation and common-multiplier mechanisms of [8]–[9] are also prior tools. The new fixed-clock classification requires the global endpoint reduction and the equal-contact curvature comparison in Part M. These supply an exact finite algebraic decision for arbitrary fixed RRF material lists while preserving all prescribed positive direct coefficients. The result is not inferred from the all-clock quantifier in J, nor from pairwise tests on one selected stiffness matrix. The exact polynomial certificates prove a constrained analytic inequality; their size is not counted as a separate scientific conclusion.

Recent network criteria [19] include a sufficient test at a phase-crossover frequency and a stronger frequency-wise Davis–Wielandt condition for the specified congestion-control models. Critical-frequency testing is therefore not itself a new principle. Part M proves necessity as well as sufficiency for its stated RRF class, over all finite positive spectra and physical strict-budget interconnections, with strict witnesses retaining prescribed direct coefficients. It does not subsume the TCP models of [19].

The converse IQC, negative-imaginary and gain/phase results [13]–[17] concern their stated uncertainty classes, multipliers and realizability conditions. Our pure-family statements compare a prescribed class with its own finite constant-weight convexification; they do not settle general SRG-region realizability or arbitrary coupled full-block MIMO uncertainty. The recent two-block aging-law analysis [18] has a different local friction law and a different stability property.

These comparisons delimit the proved models and inspected prior results. They are not exhaustive priority certification.

## 正文

### Part M. Complete fixed-clock composition for arbitrary finite arrays

#### M.1. The complete classification

Fix a finite list $(A_i,R_i,\rho_i)_{i=1}^n$ with $n\ge1$ and every parameter strictly positive. The amplitudes $A_i$, clocks $R_i$, and material ratios $\rho_i$ are all prescribed. At site $i$, an allowed finite probability spectrum has $p_{i\ell}>0$, $\sum_\ell p_{i\ell}=1$, and $x_{i\ell}>0$, with
$$
r_{i\ell}=R_ix_{i\ell}(1+x_{i\ell}),\qquad
C_{i\ell}=\rho_iR_ix_{i\ell}.
$$
The characteristic matrix is
$$
F_{\mathrm{net}}(s)=K+\operatorname{diag}\left[
A_is-A_i\sum_\ell p_{i\ell}\frac{C_{i\ell}s}{s+r_{i\ell}}
\right].
\tag{M.1}
$$
A physical stiffness is real symmetric, has nonpositive off-diagonal entries and strictly positive row sums, and satisfies
$$
K-\operatorname{diag}(B_i)\succ0,\qquad
B_i=A_ib_i,\qquad b_i=\frac{R_i}{4}(\rho_i-1)_+^2.
\tag{M.2}
$$
For a sublist $S$, let $\mathcal C_S$ mean internal Hurwitz stability for every allowed finite spectrum and every physical stiffness on that same sublist satisfying (M.2). In particular, $\mathcal C_{\{i,j\}}$ quantifies over all physical two-site stiffnesses and all spectra at the original prescribed parameters.

Use $W=\omega^2>0$. For a pure mode, write
$$
u_i(x,W)=\frac{C_iW}{r_i^2+W},\qquad
d_i(x,W)=1-\frac{C_ir_i}{r_i^2+W},
$$
$$
I_i(W)=\{\gamma\in\mathbb R:
u_i(x,W)-\gamma d_i(x,W)\le b_i
\text{ for every }x>0\}.
\tag{M.3}
$$
Part E shows that these are nonempty closed intervals, written $[P_i(W),Q_i(W)]$ with an infinite upper endpoint allowed. A site is weak when $\rho_i>1$ and nonweak when $0<\rho_i\le1$. For each weak site define
$$
h_i=\frac{\rho_i-1}{2},\qquad
\Gamma_i=R_ih_i(1+h_i),\qquad
W_i^*=R_i^2h_i^3(1+h_i),
$$
$$
\tau_i=\frac{\Gamma_i}{\sqrt{W_i^*}}
=\sqrt{\frac{1+h_i}{h_i}}>1.
\tag{M.4}
$$
The budget-attainment and common-ratio identities in Parts H and J are
$$
I_i(W_i^*)=\{\Gamma_i\},\qquad
\tau_i\sqrt W\in I_i(W)\quad(W>0).
\tag{M.5}
$$

For a weak site $i$ and any site $j$, put $W=W_i^*$, $\Gamma=\Gamma_i$, and $\lambda=b_j+\Gamma>0$. Define
$$
F_{ij}(x)=
\lambda\{R_j^2x^2(1+x)^2+W\}
-\rho_jR_jx\{W+\Gamma R_jx(1+x)\}
=\sum_{\ell=0}^4a_\ell x^\ell,
\tag{M.6}
$$
where
$$
\begin{aligned}
a_4&=\lambda R_j^2,&
a_3&=(2\lambda-\rho_j\Gamma)R_j^2,\\
a_2&=(\lambda-\rho_j\Gamma)R_j^2,&
a_1&=-\rho_jR_jW,&
a_0&=\lambda W.
\end{aligned}
\tag{M.7}
$$
The cubic
$$
4a_4\xi^3+3a_3\xi^2+2a_2\xi+a_1=0
\tag{M.8}
$$
has exactly one positive root, denoted $\xi_{ij}$; its existence and uniqueness are proved below.

**Theorem M1 (complete composition at fixed amplitudes, clocks, and ratios).** For every finite prescribed list above, the following five statements are equivalent.

1. $\mathcal C_{\{1,\ldots,n\}}$ holds.
2. $\mathcal C_{\{i,j\}}$ holds for every $1\le i<j\le n$.
3. There is a common multiplier at every frequency:
   $$
   \bigcap_{i=1}^n I_i(W)\ne\varnothing
   \qquad\text{for every }W>0.
   \tag{M.9}
   $$
4. Every weak-site budget test passes:
   $$
   \Gamma_i\in I_j(W_i^*)
   \qquad\text{for every }i\text{ with }\rho_i>1
   \text{ and every }j.
   \tag{M.10}
   $$
5. The finite set of algebraic tests
   $$
   F_{ij}(\xi_{ij})\ge0
   \tag{M.11}
   $$
   passes for all indices in (M.10).

Self-tests $i=j$ are automatic and may be omitted. Thus at most $n_{\mathrm w}(n-1)$ unique-positive-root cubic tests are needed, where $n_{\mathrm w}$ is the number of weak sites. Inequality (M.11) is nonstrict: equality belongs to the stable classification under the strict stiffness budget (M.2).

If the equivalent conditions fail, there is a weak site $i$ and a second site $j$ for which the budget test fails strictly. For the original prescribed $A_i,A_j$, pure local modes and a physical two-site stiffness with a strict budget gap give a strictly right-half-plane eigenvalue. The witness extends to the entire prescribed list, and the full network can be chosen connected. Consequently the truth of universal composition depends on the prescribed $(R_i,\rho_i)$ and is independent of the particular positive values of $A_i$.

The new ingredient is the budget-frequency detection theorem for two different weak ratios. Sections M.2–M.5 prove the local curvature inequality needed for that theorem. Sections M.6–M.8 establish the global contact geometry and turn the local inequality into the required full-frequency statement. Section M.9 completes the equivalences and the finite algebraic test. The weak–nonweak implication is Theorem L1.

#### M.2. Complete coordinates for a positive weak-material contact

Primes on endpoint functions denote derivatives with respect to $W$. Derivatives of $C(r)$ and of the convex contact function $G(r)$ are with respect to $r$.

Consider one weak material and put $\rho=1+2h$, $h>0$, $b=Rh^2$. Regard $C(r)=\rho Rx$ as a function of $r=Rx(1+x)$. The multiplier inequality is
$$
F(r;W,\gamma)=(b+\gamma)(r^2+W)-C(r)(W+\gamma r)\ge0.
$$
For $W,\gamma>0$,
$$
G(r)=\frac{F(r;W,\gamma)}{(b+\gamma)(W+\gamma r)}
=\frac{r^2+W}{W+\gamma r}-\frac{C(r)}{b+\gamma},
$$
$$
G''(r)=\frac{2W(W+\gamma^2)}{(W+\gamma r)^3}
-\frac{C''(r)}{b+\gamma}>0.
\tag{M.12}
$$
Here $C''(r)=-2\rho/[R(1+2x)^3]<0$. A positive contact solving $F=F_r=0$ is therefore the unique global minimum of $G$, and is an all-mode multiplier contact.

Normalize a contact frequency to $W=1$ and write $\gamma=t>1$. All rates, clocks, budgets and multipliers in this normalization have been divided by the original $\sqrt W$. Define
$$
\mathcal A=1+r^2,\qquad \mathcal D=1+tr,\qquad
N=tr^2+2r-t,
$$
$$
M=1-r^2+2tr,\qquad
J=tr^3+3r^2-3tr-1,\qquad
H=1+3r^2+2tr^3.
\tag{M.13}
$$
At an actual contact,
$$
(b+t)\mathcal A=C\mathcal D,\qquad
2r(b+t)=C'\mathcal D+tC.
$$
The elasticity
$$
\theta=\frac{rC'}C=\frac{1+x}{1+2x}\in(1/2,1)
$$
therefore satisfies
$$
\theta=\frac{rN}{\mathcal A\mathcal D},\qquad
M=\mathcal A\mathcal D-rN,\quad
J=2rN-\mathcal A\mathcal D,\quad
H=\mathcal A\mathcal D+rN.
\tag{M.14}
$$
In particular $M,J,N>0$, and elimination gives
$$
x=\frac MJ,\qquad R=\frac{J^2}{MN}.
$$
Introduce
$$
e=\frac{1-\theta}{1+\theta}
=\frac MH=\frac{x}{2+3x},\qquad
\nu=1-e,\qquad \mu=1-3e.
$$
The identities
$$
\nu=\frac{2rN}{H},\qquad
\mu=\frac{2J}{H},\qquad
H-r^2M=\mathcal A^2
$$
give
$$
0<e<\frac13,\qquad er^2<1,\qquad
x=\frac{2e}{\mu},\qquad
R=\frac{r\mu^2}{2e\nu},
$$
$$
t=\frac{(1+3e)r^2-\nu}{2r(1-er^2)}.
\tag{M.15}
$$

To recover the weak parameter, substitute these formulas into the first contact equation. The result is
$$
r\mu^2\mathcal A h^2-4er\mu\mathcal D h
+2e\nu t\mathcal A-2er\mu\mathcal D=0.
\tag{M.16}
$$
Its two roots are
$$
h_\alpha=\frac{\alpha(\nu+2\alpha r)}
{r(1+\alpha r)\mu},
\qquad \alpha=+\sqrt e\ \text{or}\ -\sqrt e.
\tag{M.17}
$$
For a direct verification, their sum and product are
$$
h_++h_-=\frac{4e\mathcal D}{\mu\mathcal A},\qquad
h_+h_-=
\frac{2e(\nu t\mathcal A-r\mu\mathcal D)}
{r\mu^2\mathcal A}.
$$
These are the coefficients of (M.16) divided by its positive leading coefficient. Thus every actual contact, including a repeated-root contact, is covered by one of the two signed square roots.

Set $z=\alpha r$. The complete reconstruction is
$$
R=\frac{r\mu^2}{2e\nu},\qquad
x=\frac{2e}{\mu},\qquad
h=\frac{\alpha(\nu+2z)}{r(1+z)\mu}
=\frac{e(\nu+2z)}{z(1+z)\mu},
$$
$$
b=\frac{(\nu+2z)^2}{2r\nu(1+z)^2}.
\tag{M.18}
$$
Its physical domain is
$$
r>0,\quad 0<e<1/3,\quad |z|<1,\quad
\alpha(\nu+2z)>0,\quad
t=\frac{(1+3e)r^2-\nu}{2r(1-z^2)}>1.
\tag{M.19}
$$
Conversely, these conditions and (M.18) give positive physical parameters satisfying both contact equations. By (M.12) they give a global all-mode contact. The algebraic coordinates therefore cover precisely the contacts needed below.

Write
$$
\Delta=\nu-2z^2.
$$
Direct substitution gives
$$
d=\frac{\Delta(1-z)}{\nu(1+z)(1+r^2)},\qquad
r-t=\frac{(1+r^2)\Delta}{2r(1-z^2)}.
\tag{M.20}
$$
At a nonbudget contact, $d>0$ identifies the lower endpoint $P$, and $d<0$ the upper endpoint $Q$. Hence
$$
P:\ r>t,\ \Delta>0,\qquad
Q:\ r<t,\ \Delta<0.
\tag{M.21}
$$
Equality is the budget contact, where $r=t$ and $x=h$. The full endpoints need not be differentiable across that junction.

Away from a budget contact, $F_\gamma=(1+r^2)d\ne0$, and $F_{rr}>0$ follows from (M.12). The implicit-function theorem makes the local endpoint analytic. Its slope, with the physical material fixed, is
$$
k=\gamma'(1)=-\frac{F_W}{F_\gamma}
=\frac{C-b-t}{1+r^2-Cr}
=\frac{\rho r\mu}{2(1-z)^2}>0,
$$
$$
k-\frac t2=
\frac{\nu(1+r^2)(1+3z)}
{4r(1-z^2)(1-z)}.
\tag{M.22}
$$
The cancellation used in the slope formula is made only when $\Delta\ne0$.

For $\alpha>0$, one has $z>0$ and $k>t/2$; call this the high branch. For $\alpha<0$, the weak-material condition forces
$$
-1<z<-\nu/2<-1/3,
$$
and $0<k<t/2$; call this the low branch. High and low refer to the slope, and each branch can represent a $P$ or a $Q$ contact. Two contacts with the same $(t,k)$ must be on the same branch.

#### M.3. Curvature with the physical material held fixed

The second derivative used below is a derivative of an endpoint for one fixed physical material. To compute it, let $\Gamma(W)$ be a nonbudget endpoint curve with $R_{\mathrm{phys}}$ and $h$ fixed. At each nearby frequency use
$$
r(W)=\frac{r_{\mathrm{phys}}(W)}{\sqrt W},\qquad
t(W)=\frac{\Gamma(W)}{\sqrt W},\qquad
\mathcal R(W)=\frac{R_{\mathrm{phys}}}{\sqrt W}.
$$
A dot denotes $d/d\log W$. Put
$$
p=\frac{\dot\alpha}{\alpha},\qquad v=\frac{\dot r}{r},
\qquad
E=2z^2+2\nu z+\nu,
$$
$$
Z=2(1+3e)z^2+4(1+e)z+1+3e^2,
\qquad
V=2(1+3e^2)z^2+\nu^2(1+3e).
\tag{M.23}
$$
Both $E$ and $V$ are positive; for $E$ one may use
$$
E=2(z+\nu/2)^2+\nu-\nu^2/2>0.
$$

The normalized clock equation $\mathcal R=r\mu^2/(2e\nu)$ and $\dot{\mathcal R}/\mathcal R=-1/2$ give
$$
v-\frac{2(1+e)}{\nu\mu}p=-\frac12.
\tag{M.24}
$$
To differentiate the fixed $h$ relation, use $\dot e=2ep$ and $\dot z=z(p+v)$ in (M.18). Logarithmic derivatives of signed nonzero factors can be taken with absolute values. Collecting terms yields
$$
0=p+\frac{-2ep+2z(p+v)}{\nu+2z}
-v-\frac{z(p+v)}{1+z}+\frac{6e}{\mu}p
=\frac{Zp-\mu Ev}{\mu(\nu+2z)(1+z)}.
$$
Thus $Zp-\mu Ev=0$. The exact identity
$$
2(1+e)E-\nu Z=V>0
\tag{M.25}
$$
shows that this equation and (M.24) form a nonsingular linear system, even when $Z=0$. Solving gives
$$
\frac{\dot\alpha}{\alpha}=\frac{\nu\mu E}{2V},
\qquad
\frac{\dot r}{r}=\frac{\nu Z}{2V}.
\tag{M.26}
$$

The normalized physical slope is
$$
\widehat k(W)=\sqrt W\,\Gamma'(W)
=\frac{\rho r\mu}{2(1-z)^2}.
$$
Since $\rho=1+2h$ is fixed, differentiating and using (M.26) gives
$$
\frac{\dot{\widehat k}}{\widehat k}
=\frac{\nu[(1+z)Z+2(z-3e)E]}{2V(1-z)}.
\tag{M.27}
$$
On the other hand,
$$
\dot{\widehat k}
=\frac{\widehat k}{2}+W^{3/2}\Gamma''(W).
$$
Define
$$
S=4\left[
2z^3+2(1-2e)z^2+
\nu(3e^2-2e+2)z-e\nu(2-3e)
\right].
$$
The polynomial identity
$$
\nu[(1+z)Z+2(z-3e)E]-V(1-z)=S
$$
therefore proves, at $W=1$,
$$
\boxed{\frac{\Gamma''(1)}k=\frac{S}{2V(1-z)}.}
\tag{M.28}
$$
The subtraction of $1/2$ in passing from (M.27) to (M.28) is required by the frequency normalization.

For subsequent use, define
$$
T=(1+3e)z^2-e\nu,\qquad
K_c=\mu z^2+(1+e)z+2e\nu,\qquad
q=\frac{2k}{t}.
$$
Then
$$
t=\frac{T}{2\alpha z(1-z^2)},\qquad
q=\frac{2zK_c}{(1-z)T},\qquad
t^{-2}=\frac{4ez^2(1-z^2)^2}{T^2}.
\tag{M.29}
$$
Because $\alpha z=er>0$ and $t>1$, one has $T>0$. The low branch has $0<q<1$; the high branch has $q>1$.

#### M.4. An exact comparison at equal height and slope

**Theorem M2 (strict weak–weak curvature comparison).** Suppose two actual weak materials have positive nonbudget contacts at the common normalized frequency $W=1$, and
$$
P_i(1)=Q_j(1)=t>1,\qquad
P_i'(1)=Q_j'(1)=k.
\tag{M.30}
$$
Then
$$
P_i''(1)>Q_j''(1).
\tag{M.31}
$$
Write
$$
f=\frac{S}{2V(1-z)}=\frac{\gamma''(1)}k.
$$
Introduce rational reference functions
$$
f_0(q)=\frac{q(q-2)(q^2-8q+28)}{4(q+2)^2},
\qquad
\eta_0(q)=\frac{-q^2+12q-4}{(q-2)^2}.
\tag{M.32}
$$
These are functions of $q$ alone. Formally substituting
$$
z_0=\frac{q-2}{q+2},\qquad e_0=1-2z_0^2
$$
into the budget-side formulas gives $f_0$ and $\eta_0$, but the argument does not require these formal parameters to describe a physical material.

On the low branch use
$$
g_L=f+\frac{1}{64t^2},\qquad
g_{L,0}(q)=f_0(q)+\frac{\eta_0(q)}{64}.
$$
On the high branch use
$$
g_H=f+\frac{q^2}{24t^2},\qquad
g_{H,0}(q)=f_0(q)+\frac{q^2\eta_0(q)}{24}.
\tag{M.33}
$$
We shall prove
$$
\frac{g_L-g_{L,0}(q)}{\Delta}>0,
\qquad
\frac{g_H-g_{H,0}(q)}{\Delta}>0
\tag{M.34}
$$
on domains covering the respective contacts in (M.30).

First define the following integer polynomials:
$$
a=zK_c,\qquad d_c=(1-z)T,\qquad
p_c=a+d_c,\qquad m_c=a-d_c,
$$
$$
B_0=-a^2+6ad_c-d_c^2,\qquad
R_0=a^2-4ad_c+7d_c^2,
$$
$$
\mathscr D=2V(1-z)^2T^2p_c^2m_c^2.
\tag{M.35}
$$
The symbol $d_c$ here denotes a polynomial and is distinct from the coefficient $d$ in (M.3) and (M.20). Since $q=2a/d_c$,
$$
f_0(2a/d_c)=\frac{am_cR_0}{d_c^2p_c^2},
\qquad
\eta_0(2a/d_c)=\frac{B_0}{m_c^2}.
$$
Consequently
$$
N_f=S(1-z)T^2p_c^2m_c^2-2Va m_c^3R_0
=\mathscr D\,[f-f_0(q)],
$$
$$
N_\eta=
2V(1-z)^2p_c^2
\left[4ez^2(1-z^2)^2m_c^2-T^2B_0\right]
=\mathscr D\,[t^{-2}-\eta_0(q)].
\tag{M.36}
$$

There are integer polynomials $P_L(e,z)$ and $P_H(e,z)$ determined by the exact divisibilities
$$
64N_f+N_\eta=2\Delta P_L,
$$
$$
6d_c^2N_f+a^2N_\eta
=2(1-z)^2\Delta P_H.
\tag{M.37}
$$
These identities, constructed from the displayed low-degree polynomials, define the two quotients completely. Integer polynomial division and multiplication back verify the identities. Their degrees and complete coefficient certificates are specified in M.5. From (M.33)–(M.37),
$$
\frac{g_L-g_{L,0}(q)}{\Delta}
=\frac{P_L(e,z)}{32\mathscr D},
\qquad
\frac{g_H-g_{H,0}(q)}{\Delta}
=\frac{P_H(e,z)}{3T^2\mathscr D}.
\tag{M.38}
$$

We next establish all domain restrictions and denominator signs used in these expressions. Low contacts have $0<q<1$. In a high pair, the actual $Q$ contact supplies the stronger bound
$$
q>4+2\sqrt3>7.
\tag{M.39}
$$
To prove it, fix $e\in(0,1/3)$ and let $z_b=\sqrt{\nu/2}$. A high $Q$ contact has $z>z_b$. The identity
$$
zK_c-(1+z)T=e(1+3z)(\nu-2z^2)
$$
gives $q(e,z_b)=2(1+z_b)/(1-z_b)$. For $\delta_Q=2z^2-\nu$, exact differentiation gives
$$
\frac{\partial q}{\partial z}
=
\frac{\nu}{(1-z)^2T^2}
\left[
(1+3e)\delta_Q^2+
2(1+e)(\nu+3ez)\delta_Q+
\mu(1+e)(\nu+2ez)
\right].
\tag{M.40}
$$
For $z_b\le z<1$ the last term is positive and the other terms are nonnegative; also $T\ge\nu(1+e)/2>0$. Thus $q$ increases strictly on that interval. Since $z_b>1/\sqrt3$, (M.39) follows. The other contact in the pair has the same $q$. This argument imposes no such bound on an unpaired high $P$ contact.

On every contact used in the comparison, $d_c=(1-z)T>0$. Thus
$$
a=qd_c/2>0,\qquad
p_c=(q+2)d_c/2>0,\qquad
m_c=(q-2)d_c/2\ne0.
$$
Together with $V>0$ this proves
$$
\mathscr D>0.
\tag{M.41}
$$
There is no zero denominator at $q=2$: that value lies outside both domains used in the proof.

A second physical restriction is
$$
r>1,\qquad e<z^2.
\tag{M.42}
$$
Indeed, (M.13)–(M.15) give $J>0$. If $0<r\le1$, the coefficient $r(r^2-3)$ of $t$ in $J$ is negative, so $t>1$ would imply
$$
J(r,t)<J(r,1)=(r-1)(r^2+4r+1)\le0.
$$
Hence $r>1$, and $z^2=er^2>e$. The small-$z$ part of the high-branch certificate will retain this physical restriction.

#### M.5. Three positive-coefficient certificates and the proof of Theorem M2

The sign proof for (M.38) uses three rational substitutions with positive denominators. They cover every physical contact in the comparison, including the seam between the two high-branch regions.

**Low branch.** The full enlarged domain
$$
0<e<1/3,\qquad -1<z<-(1-e)/2
$$
is parameterized by
$$
e=\frac{X}{3(1+X)},\qquad
z=-\frac{3+2X+6Y+6XY}{6(1+X)(1+Y)},
\qquad X,Y>0.
\tag{M.43}
$$
Indeed, with $w=-z$, the inverse is
$$
X=\frac{3e}{1-3e},\qquad
Y=\frac{w-\nu/2}{1-w}.
$$
The polynomial $P_L$ has total degree $26$ and $z$-degree $20$. Define
$$
\mathcal L(X,Y)
=[6(1+X)]^{26}(1+Y)^{20}P_L(e,z)
\tag{M.44}
$$
after (M.43). Its integer expansion has 557 nonzero coefficients, all strictly positive. Its constant coefficient is $1749129048716378112$. Therefore $P_L>0$ throughout the domain covering the low branch.

**High branch with $5/9\le z<1$.** The enlarged rectangle $0<e<1/3$, $5/9\le z<1$ is parameterized by
$$
e=\frac{X}{3(1+X)},\qquad
z=\frac{5+9Y}{9(1+Y)},\qquad X>0,\quad Y\ge0.
\tag{M.45}
$$
The inverse has $Y=(9z-5)/[9(1-z)]$, so $Y=0$ includes exactly the seam $z=5/9$. The degrees of $P_H$ in $e,z$ are $18,24$. Define
$$
\mathcal H_1(X,Y)
=[3(1+X)]^{18}[9(1+Y)]^{24}P_H(e,z).
\tag{M.46}
$$
It has 475 nonzero integer coefficients, all strictly positive, including the constant coefficient
$$
60620300608553701171875000000.
$$
It follows that $P_H>0$ for this whole rectangle, including the seam.

**High branch with $0<z<5/9$.** By (M.39) and (M.42), the actual contacts satisfy $q>7$ and $e<z^2$. Put
$$
B(z)=7-3z-19z^2+15z^3
=(1-z)(7+4z-15z^2).
$$
The identity
$$
2zK_c-7(1-z)T
=-(7-3z)e^2+B(z)e-z^2(5-9z)
\tag{M.47}
$$
and $d_c>0$ show that $q>7$ implies
$$
e>\ell(z):=\frac{z^2(5-9z)}{B(z)}.
$$
Every sign used here is explicit. Since $z^2<25/81<1/3$,
$$
B(z)>(1-z)(2+4z)>0,
$$
and
$$
B(z)-(5-9z)=2+z(2-3z)(3-5z)>2.
$$
Thus
$$
0<\ell(z)<e<z^2<1/3.
\tag{M.48}
$$
It suffices to prove positivity on this enlarged domain, parameterized by
$$
z=\frac{5Y}{9(1+Y)},\qquad
e=z^2\frac{5-9z+B(z)X}{B(z)(1+X)}
=\frac{\ell(z)+z^2X}{1+X},
\qquad X,Y>0.
\tag{M.49}
$$
The inverse is $Y=9z/(5-9z)$ and $X=(e-\ell)/(z^2-e)$, proving full coverage.

The polynomial construction is performed in two stages. First,
$$
P_H(\eta z^2,z)=z^{16}\mathcal R(\eta,z).
\tag{M.50}
$$
All exponents on the left are at least $16$ in $z$, and the minimum is exactly $16$. The degrees of $\mathcal R$ in $\eta,z$ are $18,26$. Define
$$
\mathcal R_1(X,z)
=[B(z)(1+X)]^{18}
\mathcal R\left(
\frac{5-9z+B(z)X}{B(z)(1+X)},z
\right),
$$
$$
\mathcal H_2(X,Y)
=[9(1+Y)]^{80}
\mathcal R_1\left(X,\frac{5Y}{9(1+Y)}\right).
\tag{M.51}
$$
The intermediate polynomial $\mathcal R_1$ has $z$-degree $80$. The final polynomial $\mathcal H_2$ has 1539 nonzero integer coefficients, all strictly positive. All factors in (M.50)–(M.51) are strictly positive on (M.49); consequently $P_H>0$ on every actual small-$z$ contact in the pair.

Here is the complete size and sign information for the exact expansions:

| Polynomial | Nonzero terms | Positive terms | Negative terms | Degree in first variable | Degree in second variable |
|---|---:|---:|---:|---:|---:|
| $P_L(e,z)$ | 206 | 105 | 101 | 14 | 20 |
| $P_H(e,z)$ | 301 | 161 | 140 | 18 | 24 |
| $\mathcal L(X,Y)$ | 557 | 557 | 0 | 26 | 20 |
| $\mathcal H_1(X,Y)$ | 475 | 475 | 0 | 18 | 24 |
| $\mathcal H_2(X,Y)$ | 1539 | 1539 | 0 | 18 | 80 |

The minimum nonzero coefficients of the three positive polynomials are, respectively,
$$
641235181318963200,\qquad
60620300608553701171875000000,
$$
$$
196849068036506074508404055052664570289398116804383497380339397778357364481396310016.
\tag{M.52}
$$
These are finite integer coefficient certificates, rather than signs inferred from parameter samples. The [exact algebraic certificate](reproduction/fixed-clock-certificate.js) reconstructs the polynomials directly from (M.23), (M.28)–(M.29), and (M.35)–(M.37), performs exact divisions and multiplication-back checks, applies (M.43)–(M.51), and verifies every nonzero coefficient. The [complete coefficient tables](reproduction/curvature-coefficients.json) list the three positive expansions. All omitted coefficients are zero. Section M.10 specifies the finite expansion rules, so the certificate is determined by the displayed formulas without relying on a material search or numerical optimization.

**Proof of Theorem M2.** The two contacts have the same $q=2k/t$ and lie on the same signed branch. On the low branch, (M.38), (M.41), and $P_L>0$ give
$$
g_L(P)>g_{L,0}(q)>g_L(Q),
$$
because $\Delta_P>0>\Delta_Q$. The common term $1/(64t^2)$ cancels, proving $f_P>f_Q$.

On the high branch, the actual $Q$ contact first gives $q>7$, which applies to both contacts. The two high-branch blocks cover all $0<z<1$ and give
$$
g_H(P)>g_{H,0}(q)>g_H(Q).
$$
The common term $q^2/(24t^2)$ cancels, again proving $f_P>f_Q$. Finally $k>0$ is common, so
$$
P_i''(1)-Q_j''(1)=k(f_P-f_Q)>0.
$$
This proves (M.31). No derivative of the correction along a material curve is taken: only its equal values at common $(t,k)$ are used. Both contacts remain nonbudget throughout this argument. $\square$

#### M.6. Global contact curves at fixed multiplier height

The local comparison must be connected to a global description of all contact branches. Fix $t>1$ and use (M.13)–(M.19), with $e=M/H$ and $\alpha=\pm\sqrt e$. Define
$$
\mathcal Q=(1+3e)z^4+(1+3e^2)z^2+e\nu>0,
\qquad
\Lambda=1-2e+3e^2+2z.
$$
Differentiation of the height formula in (M.29), with $t$ fixed, uses
$$
2eT_e-T=-\mu(e+z^2),\qquad
T_z z(1-z^2)-T(1-3z^2)=\mathcal Q.
$$
It gives
$$
\left.\frac{de}{dz}\right|_t
=\frac{2e\mathcal Q}{\mu(e+z^2)z(1-z^2)}.
$$
Since $r=z/\alpha$, the identity
$$
\mathcal Q-\mu(e+z^2)(1-z^2)=2(e+z^2)^2
$$
then yields
$$
\left.\frac{dr}{dz}\right|_t
=-\frac{2(e+z^2)}{\alpha\mu(1-z^2)},
\qquad
\left.\frac{de}{dr}\right|_t
=-\frac{e\mathcal Q}{r(e+z^2)^2}<0.
\tag{M.53}
$$

For the material parameter in (M.18),
$$
h_e=\frac{\Lambda}{z(1+z)\mu^2},\qquad
h_z=-\frac{eE}{z^2(1+z)^2\mu}.
$$
The exact factorization
$$
2\Lambda\mathcal Q-E\mu^2(e+z^2)(1-z)
=(1+3z)(e+z^2)V
$$
therefore gives
$$
\left.\frac{dh}{dz}\right|_t
=\frac{e(1+3z)V}{z^2(1+z)^2\mu^3(1-z)},
$$
$$
\boxed{
\left.\frac{dh}{dr}\right|_t
=-\frac{e\alpha(1+3z)V}
{2z^2(1+z)\mu^2(e+z^2)}<0.
}
\tag{M.54}
$$
The sign is strict on both branches: on the high branch $\alpha$ and $1+3z$ are positive, while on the physical low branch they are both negative.

Differentiating $\log R=\log r+2\log\mu-\log e-\log\nu-\log2$ and using
$$
\nu\mu(e+z^2)^2+(1+e)\mathcal Q=(e+z^2)V
$$
gives
$$
\left.\frac{d\log R}{dz}\right|_t
=-\frac{2V}{z\nu\mu^2(1-z^2)},
\qquad
\boxed{
\left.\frac{d\log R}{dr}\right|_t
=\frac{V}{r\nu\mu(e+z^2)}>0.
}
\tag{M.55}
$$
The strict material and clock monotonicities will supply both global existence and global uniqueness.

**Theorem M3 (complete fixed-height contact curves).** Fix $t>1$. Let $r_0(t)$ be the unique positive root of $J(r,t)=0$, and put
$$
r_{\max}(t)=t+\sqrt{1+t^2}.
$$
Then
$$
1<r_0(t)<\min(t,\sqrt3),\qquad
M>0,\ J>0
\ \Longleftrightarrow\
r_0(t)<r<r_{\max}(t).
\tag{M.56}
$$
On that interval, $e$ decreases strictly from $1/3$ to zero and $R$ increases strictly from zero to infinity. The high material branch $h_+(r,t)$ is positive throughout and decreases strictly from infinity to zero. There is a unique $r_-(t)\in(t,r_{\max}(t))$ such that the low material branch is positive exactly on $(r_0(t),r_-(t))$; on that interval $h_-$ decreases strictly from infinity to zero.

Consequently, for every $h>0,t>1$, there is exactly one high contact and one low contact. Denote their clocks by
$$
\mathcal R_+(h,t),\qquad \mathcal R_-(h,t).
\tag{M.57}
$$
Both functions are positive and real analytic on $(0,\infty)\times(1,\infty)$.

**Proof.** We already showed $J<0$ for $0<r\le1$. For $r>1$,
$$
J_r=3[t(r^2-1)+2r]>0.
$$
Moreover,
$$
J(1,t)=2-2t<0,\quad
J(t,t)=t^4-1>0,\quad
J(\sqrt3,t)=8>0.
$$
These prove the root assertions. The inequality $M>0$ is exactly $r<r_{\max}$.

The identity $H-r^2M=(1+r^2)^2$ gives $|z|<1$. Equation (M.53) makes $e$ strictly decreasing. Its limits are $1/3$ at $J=0$ and zero at $M=0$. Equation (M.55) makes $R$ strictly increasing, and (M.18) gives limits zero and infinity.

For $h_+$, positivity is automatic, and (M.54) gives strict decrease. At $r_0$, $\mu\to0$ while the other factors in (M.18) have finite nonzero limits, so $h_+\to\infty$. At $r_{\max}$, $\alpha\to0$, so $h_+\to0$.

For the low branch, put $w=r\sqrt e=-z>0$. Apply the first identity of (M.53) for $dr/dz$ to the positive sign at the same $r,e$; it shows that $w$ strictly decreases with $r$. Meanwhile $\nu$ increases. Low-branch positivity is exactly $w>\nu/2$. At the left endpoint,
$$
w=r_0/\sqrt3>1/\sqrt3>\nu/2=1/3;
$$
at the right endpoint, $w\to0$ and $\nu/2\to1/2$. There is exactly one crossing $r_-(t)$. The low formula for $h$ has limits infinity and zero on its positive interval, and (M.54) gives strict decrease.

At $r=t$, direct substitution gives
$$
e=\frac1{1+2t^2},\qquad
h_+(t,t)=h_-(t,t)=\frac1{t^2-1}>0.
\tag{M.58}
$$
Thus $r_-(t)>t$. Every positive target $h$ is reached once on each branch. The derivative in (M.54) is nonzero, so the implicit-function theorem gives analytic local inverses. Uniqueness makes these inverses global, including the meeting height (M.58). $\square$

For $h>0$, write
$$
\tau(h)=\sqrt{\frac{1+h}{h}},\qquad
\mathcal R_*(h)=\frac1{h^{3/2}\sqrt{1+h}}.
\tag{M.59}
$$
At $t=\tau(h)$, both clocks in (M.57) equal $\mathcal R_*(h)$. The exact difference
$$
h_+(r,t)-h_-(r,t)
=\frac{2\sqrt e\,(\nu-2er^2)}{r\mu(1-er^2)}
$$
has the sign of $r-t$. By Theorem M3 and (M.58), $t<\tau(h)$ gives $r>t$ on both contacts, while $t>\tau(h)$ gives $r<t$. Strict decrease of the two material curves and strict increase of $R$ give
$$
\begin{array}{lll}
t<\tau(h):&
\mathcal R_-(h,t)<\mathcal R_+(h,t),&
\text{both contacts are }P\text{ contacts},\\
t>\tau(h):&
\mathcal R_+(h,t)<\mathcal R_-(h,t),&
\text{both contacts are }Q\text{ contacts}.
\end{array}
\tag{M.60}
$$

Dividing the fixed-$t$ derivatives of $\log R$ and $h$ gives
$$
\frac{\partial\log\mathcal R_\pm}{\partial h}
=-\frac{2z(1+z)\mu}{e\nu(1+3z)}<0,
$$
$$
0<-h\frac{\partial\log\mathcal R_\pm}{\partial h}
=\frac{2(\nu+2z)}{\nu(1+3z)}<2.
\tag{M.61}
$$
The upper bound follows from
$$
\frac{\nu+2z}{\nu(1+3z)}-1
=-\frac{\mu z}{\nu(1+3z)}<0
$$
on either branch. In particular, for $0<h_1<h_2$,
$$
1<\frac{\mathcal R_\pm(h_1,t)}{\mathcal R_\pm(h_2,t)}
<(h_2/h_1)^2.
\tag{M.62}
$$

#### M.7. The exact forbidden-clock interval

For fixed $h>0,t>1$, define
$$
\Psi_{h,t}(R)
=\sup_{x>0}\{u_{R,h}(x,1)-t\,d_{R,h}(x,1)-Rh^2\}.
\tag{M.63}
$$
The height $t$ is outside the multiplier interval exactly when $\Psi_{h,t}(R)>0$.

**Theorem M4 (one forbidden interval at each height).** If $t=\tau(h)$, the height is admissible for every $R>0$. If $t<\tau(h)$, then
$$
t<P_{R,h}(1)
\ \Longleftrightarrow\
\mathcal R_-(h,t)<R<\mathcal R_+(h,t).
\tag{M.64}
$$
If $t>\tau(h)$, then
$$
t>Q_{R,h}(1)
\ \Longleftrightarrow\
\mathcal R_+(h,t)<R<\mathcal R_-(h,t).
\tag{M.65}
$$
The boundary clocks are admissible. When $t\ne\tau(h)$, the budget clock $\mathcal R_*(h)$ is strictly inside the forbidden interval.

**Proof.** At each clock,
$$
u-td-Rh^2=-t-Rh^2+\frac{C(1+tr)}{1+r^2}.
\tag{M.66}
$$
The last term is positive for interior modes and tends to zero as $x\to0$ or $x\to\infty$. Thus the supremum is attained at an interior mode. The convergence at the mode ends is uniform on compact positive clock intervals, so $\Psi_{h,t}$ is continuous.

For small clocks, $r=Rx(1+x)\ge Rx^2$ implies $C\le(1+2h)\sqrt{Rr}$. Since both $\sqrt r/(1+r^2)$ and $r^{3/2}/(1+r^2)$ are at most one,
$$
\Psi_{h,t}(R)\le
-t-Rh^2+(1+2h)(1+t)\sqrt R<0
$$
for sufficiently small $R$. For large clocks, $C/r<1+2h$ gives
$$
\Psi_{h,t}(R)\le
-Rh^2+(1+2h)/2+2ht<0
$$
eventually.

Every zero of $\Psi$ is an interior contact satisfying $F=F_r=0$. Complete coverage and Theorem M3 show that its only possible clocks are $\mathcal R_+$ and $\mathcal R_-$. Conversely, (M.12) makes each of these contacts globally admissible with equality, so both clocks are zeros.

If $t\ne\tau(h)$, the two clocks are distinct by (M.60). At $R=\mathcal R_*(h)$, the budget frequency equals one, and (M.5) gives the singleton interval $\{\tau(h)\}$. Thus $\Psi_{h,t}(\mathcal R_*)>0$. Continuity, negativity at both clock ends, and exactly two zeros show that the positive set is exactly the open interval between those zeros and contains $\mathcal R_*$.

Finally, $\tau(h)$ is admissible for every clock by (M.5). When $t<\tau(h)$, the only possible failure is $t<P$; when $t>\tau(h)$, the only possible failure is $t>Q$. This proves (M.64)–(M.65) and the assertion at equality. $\square$

Theorem M4 supplies the complete global interval, including both clock limits. It is stronger than the existence of a locally parameterized contact.

#### M.8. Budget-frequency detection for two weak materials

**Theorem M5 (two weak materials).** For any two prescribed weak materials, the following are equivalent:
$$
I_1(W)\cap I_2(W)\ne\varnothing\quad\text{for every }W>0,
$$
$$
\Gamma_1\in I_2(W_1^*),\qquad
\Gamma_2\in I_1(W_2^*).
\tag{M.67}
$$
Thus any full-frequency mismatch is detected at at least one of the two budget-attainment frequencies.

**Proof.** Necessity follows from the singleton identities (M.5). If $h_1=h_2$, both intervals contain the same $\tau(h_1)\sqrt W$, and both budget tests pass automatically. Assume henceforth, after relabeling, that
$$
0<h_1<h_2,\qquad
\tau_1=\tau(h_1)>\tau_2=\tau(h_2)>1.
$$
Only the gap $P_1(W)>Q_2(W)$ is possible, because
$$
P_2(W)\le\tau_2\sqrt W<\tau_1\sqrt W\le Q_1(W).
$$

Put $\kappa=R_1/R_2$ and define, for $\tau_2\le t\le\tau_1$,
$$
a(t)=\frac{\mathcal R_-(h_1,t)}{\mathcal R_-(h_2,t)},
\qquad
b(t)=\frac{\mathcal R_+(h_1,t)}{\mathcal R_+(h_2,t)}.
\tag{M.68}
$$
These functions are analytic in a neighborhood of the closed height interval. Let
$$
A_{\min}=\min_{[\tau_2,\tau_1]}a,\qquad
B_{\max}=\max_{[\tau_2,\tau_1]}b,
$$
$$
A_{\mathrm{end}}=\min\{a(\tau_2),a(\tau_1)\},\qquad
B_{\mathrm{end}}=\max\{b(\tau_2),b(\tau_1)\}.
\tag{M.69}
$$

First identify the entire mismatch set. Frequency scaling gives
$$
I_{R,h}(W)=\sqrt W\,I_{R/\sqrt W,h}(1).
\tag{M.70}
$$
A gap exists at some frequency exactly when there are $\tau_2<t<\tau_1$ and $\lambda=R_2/\sqrt W>0$ such that
$$
\mathcal R_-(h_1,t)<\kappa\lambda<\mathcal R_+(h_1,t),
$$
$$
\mathcal R_+(h_2,t)<\lambda<\mathcal R_-(h_2,t).
$$
These are precisely the two forbidden-clock intervals in Theorem M4. Their intersection in $\lambda$ is nonempty exactly when
$$
a(t)<\kappa<b(t).
\tag{M.71}
$$
Every interval $(a(t),b(t))$, including the two endpoint-height intervals, contains the same strict interior point
$$
\kappa_0=\frac{\mathcal R_*(h_1)}{\mathcal R_*(h_2)}
=(h_2/h_1)^{3/2}\sqrt{\frac{1+h_2}{1+h_1}}.
\tag{M.72}
$$
For interior $t$, Theorem M4 places each material's own budget clock strictly inside its forbidden-clock interval. At an endpoint height, one pair of contact clocks coincides at that material's budget clock, while the other material's budget clock is still strictly inside its nondegenerate forbidden interval. These observations prove $a(t)<\kappa_0<b(t)$ throughout the closed height interval. Together with (M.62), they also give
$$
1<a(t)<b(t)<(h_2/h_1)^2.
$$

The union of the intervals (M.71) for $\tau_2<t<\tau_1$ is therefore connected and open. Continuity up to both endpoints identifies its infimum and supremum, even if an extremum is attained at an excluded endpoint height. Hence
$$
\{\kappa:\text{a full-frequency mismatch occurs}\}
=(A_{\min},B_{\max}).
\tag{M.73}
$$
At material 2's budget frequency, the normalized clock is $\mathcal R_*(h_2)$ and the height is $\tau_2$. Failure of its cross-test is exactly
$$
\kappa\in(a(\tau_2),b(\tau_2)).
$$
The other budget frequency similarly gives $(a(\tau_1),b(\tau_1))$. Both intervals contain $\kappa_0$, so
$$
\{\kappa:\text{at least one budget test fails}\}
=(A_{\mathrm{end}},B_{\mathrm{end}}).
\tag{M.74}
$$

It remains to prove that the extrema in (M.69) occur at the endpoints. This is the step where Theorem M2 enters. For one signed branch, let
$$
\ell_\sigma(h,t)=\log\mathcal R_\sigma(h,t),\qquad \sigma\in\{-,+\}.
$$
At a nonbudget contact of a fixed physical material, use its local endpoint $\gamma(W)$ and define at the current normalization
$$
t=\frac{\gamma(W)}{\sqrt W},\qquad
k=\sqrt W\,\gamma'(W),\qquad
c=W^{3/2}\gamma''(W),\qquad v=2k-t.
$$
Differentiation with respect to $\log W$ gives
$$
\dot t=v/2,\qquad \dot k=k/2+c,\qquad
\frac{d}{d\log W}\log(R_{\mathrm{phys}}/\sqrt W)=-1/2.
$$
The high branch has $v>0$ and the low branch $v<0$, so $t$ is a local parameter. Uniqueness in Theorem M3 identifies the normalized clock with $\mathcal R_\sigma(h,t)$, yielding
$$
\frac{\partial\ell_\sigma}{\partial t}=-\frac1{2k-t},
\qquad
\frac{dk}{dt}=\frac{k+2c}{2k-t}.
\tag{M.75}
$$

At any interior stationary point of either ratio in (M.68), the first identity forces $k_1=k_2=k$. Material 1 is a $P$ contact and material 2 a $Q$ contact by (M.60). Both are nonbudget because $\tau_2<t<\tau_1$. Differentiating once more, and using the second identity in (M.75), gives
$$
\frac{d^2}{dt^2}
\log\frac{\mathcal R_\sigma(h_1,t)}
{\mathcal R_\sigma(h_2,t)}
=
\frac{4(c_1-c_2)}{(2k-t)^3}
\quad\text{at a stationary point}.
\tag{M.76}
$$
Theorem M2 gives $c_1>c_2$. Thus every interior stationary point of $\log a$ has negative second derivative and cannot be a local minimum. Compactness forces the global minimum of $a$ to occur at an endpoint. Every interior stationary point of $\log b$ has positive second derivative and cannot be a local maximum, so the global maximum of $b$ also occurs at an endpoint. Therefore
$$
A_{\min}=A_{\mathrm{end}},\qquad
B_{\max}=B_{\mathrm{end}}.
\tag{M.77}
$$
Equations (M.73)–(M.74) prove the desired equivalence.

No derivative of the full $P$ or $Q$ endpoint is used at a budget junction. The contact-clock branches are analytic there by Theorem M3, while the curvature argument is restricted to interior heights. The strict/open failure sets in (M.73)–(M.74) also show directly that equality in either endpoint clock bound is included on the admissible side. $\square$

#### M.9. Completion of the fixed-parameter classification

We first justify the finite algebraic test for any receiving material, whether weak or nonweak.

**Lemma M6 (one positive cubic root).** For every weak-site test in (M.6), the derivative $F_{ij}'$ has exactly one positive root $\xi_{ij}$, and that root is simple. The function $F_{ij}$ decreases up to $\xi_{ij}$ and increases thereafter. Therefore
$$
\Gamma_i\in I_j(W_i^*)
\ \Longleftrightarrow\
F_{ij}(\xi_{ij})\ge0.
\tag{M.78}
$$

**Proof.** We have $a_4>0$, $a_1<0$, and $a_0>0$. Also
$$
a_3=a_2+\lambda R_j^2.
$$
Thus $a_3<0$ implies $a_2<0$, and $a_2\ge0$ implies $a_3>0$. The descending coefficient sequence of the cubic derivative,
$$
4a_4,\quad 3a_3,\quad 2a_2,\quad a_1,
$$
has exactly one sign change after zero entries are removed. Descartes' rule of signs gives exactly one positive root counted with multiplicity: existence also follows from the negative value at zero and positive leading coefficient. The root is therefore simple. The signs on either side are negative and positive, giving the asserted unique global minimum on $x>0$.

Multiplying the multiplier inequality by the positive quantity $r_j^2+W_i^*$ gives exactly $F_{ij}(x)\ge0$. This holds for every $x>0$ precisely when the unique minimum is nonnegative. $\square$

The test value can equivalently be evaluated after eliminating the linear coefficient with (M.8):
$$
F_{ij}(\xi_{ij})
=a_0-3a_4\xi_{ij}^4-2a_3\xi_{ij}^3-a_2\xi_{ij}^2.
\tag{M.79}
$$
The root is specified uniquely by an explicit cubic; no selection among several positive roots or frequency sampling is needed.

**Proof of Theorem M1.** Suppose first that the full list is universally stable. Any two-site failure could be embedded as a block of a full stiffness, with all remaining sites given independent scalar stiffnesses above their budgets and stable pure spectra. The resulting matrix is physical and has a strict diagonal budget gap. Thus full-list stability implies every two-site property, proving statement 1 implies statement 2.

If statement 2 holds but a test in (M.10) fails, Theorem H2 supplies a strictly unstable physical two-site pure-spectrum system at the original prescribed amplitudes, contradicting statement 2. Self-tests are the singleton identity (M.5). Hence statement 2 implies statement 4.

Assume statement 4 and fix $W>0$. Two weak materials with different ratios have intersecting intervals by Theorem M5. If their ratios are equal, the common point in (M.5) suffices. A weak–nonweak pair has intersecting intervals by Theorem L1. Two nonweak intervals are upward half-lines and intersect. Thus all intervals are pairwise intersecting. The finite interval intersection property gives
$$
\max_iP_i(W)\le\min_iQ_i(W),
$$
and a common multiplier exists. This proves statement 4 implies statement 3. The common-multiplier sufficiency theorem in Part E then proves statement 3 implies statement 1, for every finite spectrum and the strict budget (M.2). Finally Lemma M6 proves the equivalence of statements 4 and 5.

If the conditions fail, some cross-budget test is strictly violated. Theorem H2 gives a strict two-site pure-spectrum instability for the prescribed positive $A_i,A_j$, with positive groundings and a strict budget gap. Add all other sites as stable grounded scalar nodes, retaining their prescribed parameters. To obtain a connected network, add sufficiently small positive joining springs along a tree connecting the components. Their Laplacian preserves row sums and has nonpositive off-diagonal entries; the strict budget gap persists. The already strictly unstable finite-dimensional realization retains a right-half-plane eigenvalue for sufficiently small joins. All amplitudes, clocks, and material ratios remain the prescribed ones. $\square$

The endpoint and degenerate cases are included in the theorem:

- If $\rho_j=1$, then $d_j(x,W)>0$ for every finite $x,W>0$, since $C_j/r_j=1/(1+x)<1$. It is covered by Theorem L1 and by the same quartic/cubic test without a limiting argument.
- If there are no weak sites, the budget-test family is empty and all local intervals are upward half-lines. The common-multiplier condition and universal stability hold.
- If all weak sites have the same ratio, their intervals contain the common multiplier $\tau\sqrt W$. Only cross-tests against nonweak sites can impose a restriction, recovering Theorem L6 with its full finite-array quantifiers.
- If $n=1$, the pairwise condition is vacuous and the scalar budget theorem gives stability. A weak site's self-test has $\xi_{ii}=h_i$ and $F_{ii}(\xi_{ii})=0$; a nonweak site has no test.
- Equality in a cross-test is admissible. The proof uses closed multiplier intervals and a strict stiffness budget, and does not replace either condition by a numerical tolerance.

Theorem M5 resolves the budget-detection question in L.45. In particular, for this RRF family, physically grounded universal two-site safety at one prescribed positive amplitude pair already forces full-frequency interval compatibility. Theorem M1 then supplies pairwise completeness for every finite prescribed parameter list.

#### M.10. Algebraic appendix: finite construction of the certificates

This appendix specifies the integer expansions used in M.5. For a bivariate polynomial, represent its nonzero coefficients by a finite map $(i,j)\mapsto c_{ij}\in\mathbb Z$. Addition combines coefficients at the same exponent, and multiplication uses the finite convolution
$$
(PQ)_{ij}=\sum_{\substack{a+c=i\\b+d=j}}P_{ab}Q_{cd}.
\tag{M.A1}
$$
All powers below are nonnegative integer powers. The low-degree input polynomials are exactly those in (M.23), (M.28)–(M.29), and (M.35)–(M.36). Obtain $P_L$ and $P_H$ by the two exact divisions in (M.37); multiplication by their divisors must reproduce the inputs with every coefficient equal.

Write
$$
P_L(e,z)=\sum c^L_{ij}e^iz^j,\qquad
P_H(e,z)=\sum c^H_{ij}e^iz^j.
$$
Then the first two positive expansions are given by the explicit finite sums
$$
\begin{aligned}
\mathcal L(X,Y)
={}&\sum c^L_{ij}(2X)^i
[-(3+2X+6Y+6XY)]^j\\
&\quad{}\times[6(1+X)]^{26-i-j}(1+Y)^{20-j},
\end{aligned}
\tag{M.A2}
$$
$$
\mathcal H_1(X,Y)
=\sum c^H_{ij}X^i[3(1+X)]^{18-i}
(5+9Y)^j[9(1+Y)]^{24-j}.
\tag{M.A3}
$$
The degree bounds in M.5 ensure every displayed exponent is nonnegative.

For the third expansion,
$$
\mathcal R_1(X,z)
=\sum c^H_{ij}z^{2i+j-16}
[5-9z+B(z)X]^i[B(z)(1+X)]^{18-i}.
\tag{M.A4}
$$
Every exponent $2i+j-16$ occurring here is nonnegative. Expand this finite sum as
$$
\mathcal R_1(X,z)=\sum d_{ab}X^az^b;
$$
its $z$-degree is $80$. Then
$$
\mathcal H_2(X,Y)
=\sum d_{ab}X^a(5Y)^b[9(1+Y)]^{80-b}.
\tag{M.A5}
$$
Equations (M.A1)–(M.A5), together with the two exact divisions, determine every coefficient in the positive-certificate table. Binomial expansions and integer convolution suffice; no root approximation is involved.

For identification, order nonzero coefficients by descending first exponent, then descending second exponent, and encode each as the ASCII row $i,j:c_{ij}$ followed by a newline. The SHA-256 values of these coefficient strings are:

| Polynomial | SHA-256 of its canonical coefficient string |
|---|---|
| $P_L$ | d5fb31a47f94f9c2bd3bce57a7ad6d1856abff64301bba0bf47efa229d15702e |
| $P_H$ | 4a7904b12b04857d33906ca4928dc266300681829ffee786d255555073a6c7c5 |
| $\mathcal L$ | 0d5e167104f1e5020784f4e2cdec2bdd420ac80333c92cea9cc9728a880cb41d |
| $\mathcal H_1$ | 1c9b2d65ae756a34eb7477d9332f2621731cf1a5b1ebe7b5d2ea722d1dc53b41 |
| $\mathcal H_2$ | fd181c866769d8c0cbb718c6d3b460d504e3bdeeef0fbc2c26b45ef7a56743a8 |

The hashes identify the expansions; the sign proof uses the individual integer coefficients and the positive domain substitutions. The supplementary program verifies 28 assertions for the local certificate, including the exact divisions, the domain identities, all three positive expansions, their degrees, the seam constant, and the coefficient hashes. It also verifies 11 polynomial identities supporting the fixed-material curvature calculation and the global derivatives in M.6. The domain coverage, branch ranges, interval union, and extremum arguments are the analytic proofs above.

### Part K. Compact dynamical families without Jordan parameterization

The compact theorem uses the boundary and zero-exclusion mechanism of [3], including its Theorem 2.1. The contribution asserted here is the exact family-level equivalence under the hypotheses below and its finite real-rational two-mode converse; the boundary mechanism itself, conformal synthesis and rational approximation are credited to the sources discussed in Parts G and I. The DC compactness assumption distinguishes this result from the open-family endpoint treatment in Part I.

#### K.1. Family, realizations, and the geometric invariant

Let $X$ be a nonempty compact topological space. Every $x\in X$ is an admissible actual pure mode. Neither connectedness, local connectedness, manifold structure, nor any assumption on $H_1(X)$ is imposed.

For each $x$, let $h_x(s)$ be a scalar real rational strictly proper transfer function with a specified finite Hurwitz realization. Assume:

1. The map $(x,s)\mapsto h_x(s)$ is jointly continuous on $X$ times every compact subset of the closed right half-plane, **including $s=0$**.
2. There exists a stable proper real rational weight $W$ with
   $$
   W(i\omega)\ne0\quad(\omega>0),\qquad
   M=\sup_{x\in X,\ \Re s\ge0}|W(s)h_x(s)|<\infty.
   \tag{K.1}
   $$
   A different weight for each failing frequency suffices for the converse.

The dimension of the specified realization may depend on $x$. No continuity of state-space realizations across the entire infinite family is required. A fixed finite selection always has its given parallel realization.

For $\omega>0$, define
$$
K_\omega=\{h_x(i\omega):x\in X\},\qquad
C_\omega=\operatorname{conv}K_\omega.
\tag{K.2}
$$
The set $K_\omega$ is nonempty and compact.

For any nonempty compact planar set $K$, let $U_\infty(K)$ be the unique unbounded connected component of $\mathbb C\setminus K$, and put
$$
\widehat K=\mathbb C\setminus U_\infty(K).
\tag{K.3}
$$
Thus $\widehat K$ consists of $K$ together with every bounded complementary component. It is a compact filled set. It is often called the filled or polynomial hull in one complex variable, but no polynomial approximation theorem is needed for this terminology here.

A finite mixture is
$$
h_\mu(s)=\sum_{j=1}^{m}p_jh_{x_j}(s),
\qquad p_j>0,\quad \sum_jp_j=1,
\tag{K.4}
$$
with the specified parallel realization.

Call the family universally complete when, for every stable proper real rational scalar plant $P$ with a specified finite Hurwitz realization, internal Hurwitz stability of every pure positive-feedback interconnection $1-Ph_x$ implies internal Hurwitz stability for every finite mixture.

#### K.2. The compact-family classification

**Theorem K1.** Under the assumptions of Section K.1, the following are equivalent:

1. The family is universally complete.
2. For every $\omega>0$, the filled hull $\widehat K_\omega$ is convex.
3. For every $\omega>0$,
   $$
   \partial C_\omega\subseteq K_\omega.
   \tag{K.5}
   $$

Every failure has two actual pure modes, strictly positive weights summing to one, and a finite real rational **strictly proper** plant with a specified Hurwitz realization, such that every pure closed loop is internally Hurwitz and the selected two-mode mixture has a strictly right-half-plane internal eigenvalue.

The sufficiency direction does not need the weight assumption (K.1). Neither direction needs the original horizontal uniform-decay assumption
$\sup_x|h_x(\sigma+i\omega)|\to0$ as $\sigma\to\infty$.
No interval assumption on the DC pure value set is needed.

The lack of parameter connectedness is intentional. For example, a finite family of distinct transfers generally has a nonconvex filled value set; the converse then constructs a suitable stable plant. A continuum already containing all its finite mixtures trivially has convex raw frequency value sets and falls within the sufficient side.

##### K.2.1. Elementary planar facts

For a nonempty compact $K$,
$$
K\subseteq\widehat K\subseteq\operatorname{conv}K,
\qquad
\partial\widehat K\subseteq K.
\tag{K.6}
$$
The second inclusion in the first statement follows because every point outside the compact convex hull can be joined to infinity in its complement. For the boundary inclusion, a point outside $K$ lies in an open component of $\mathbb C\setminus K$, which is either wholly inside $\widehat K$ or wholly outside it. It cannot be a boundary point of $\widehat K$.

Consequently, if $\widehat K$ is convex, then it equals $\operatorname{conv}K$, and its boundary is contained in $K$.

Conversely, suppose $\partial C\subseteq K$, where $C=\operatorname{conv}K$. If $C$ has empty planar interior, then $\partial C=C$, so $K=C=\widehat K$. If $C$ has nonempty interior, a point of $C\setminus K$ cannot be joined to infinity in $\mathbb C\setminus K$, because any such path must cross $\partial C\subseteq K$. It lies in a bounded complementary component. Thus $C\subseteq\widehat K$, which combined with (K.6) gives $\widehat K=C$. This proves the equivalence of items 2 and 3.

If $\widehat K$ is nonconvex, choose $a,b\in\widehat K$ such that their line segment contains a point outside $\widehat K$. A connected component of the open gap along that segment has two endpoints in $\partial\widehat K\subseteq K$. Choosing a nonzero point in the open gap yields
$$
w=(1-t)z_1+t z_2\in U_\infty(K),
\quad z_1,z_2\in K,\quad 0<t<1,\quad w\ne0.
\tag{K.7}
$$
This is a two-point assertion for the filled set. It does not invoke a connected-set version of Carathéodory or Fenchel–Eggleston, and it needs no connectedness of $K$ or $X$.

##### K.2.2. Convex-set continuation lemma

Let $F_\omega$, $0\le\omega\le T$, be nonempty compact convex subsets of the plane, continuous in the Hausdorff metric. Suppose $0\notin F_0$. If $0\in F_T$, there is a first frequency $\omega_*>0$ with $0\in F_{\omega_*}$, and
$$
0\in\partial F_{\omega_*}.
\tag{K.8}
$$
Indeed, the set of frequencies at which $0\in F_\omega$ is closed, since the distance from zero to $F_\omega$ is continuous. A first frequency exists. If zero were an interior point of $F_{\omega_*}$, a closed disk of some positive radius about zero would lie in that convex set. Hausdorff continuity of compact convex sets then keeps zero inside all sufficiently nearby sets, including some preceding ones.

For a direct justification of the last step, write
$s_F(u)=\max_{z\in F}\Re(\overline u z)$ for $|u|=1$. Hausdorff distance at most $\delta$ changes every support value by at most $\delta$. A disk of radius $r$ about zero in $F$ gives $s_F(u)\ge r$ for every unit $u$. If $d_H(F,G)<r$, then $s_G(u)>0$ for every unit $u$, and the separating-hyperplane theorem rules out $0\notin G$. If $F_{\omega_*}$ has empty interior, every point of it is already a boundary point. This covers all degeneracies.

##### K.2.3. Sufficiency, including DC and internal states

Fix a stable proper real plant $P$, and assume every pure closed loop is internally Hurwitz. The finite-state characteristic identity gives
$$
g_x(s)=1-P(s)h_x(s)\ne0
\quad(x\in X,\ \Re s\ge0).
\tag{K.9}
$$
For every fixed $x$, the real-valued function $g_x(\sigma)$, $\sigma\ge0$, is continuous and nonzero. Since $h_x$ is strictly proper and $P$ is proper,
$$
g_x(\sigma)\longrightarrow1\quad(\sigma\to\infty).
$$
Therefore $g_x(0)>0$. Joint continuity at DC and compactness of $X$ give
$$
\min_{x\in X}g_x(0)>0.
\tag{K.10}
$$
This positive DC anchor uses no connectedness of the parameter space and no interval property of $\{h_x(0)\}$.

Set, now including $\omega=0$,
$$
F_\omega=\operatorname{conv}\{g_x(i\omega):x\in X\}
       =1-P(i\omega)C_\omega.
\tag{K.11}
$$
Joint continuity and compactness of $X$ imply that $\omega\mapsto(x\mapsto g_x(i\omega))$ is continuous in the supremum norm on each finite interval $[0,T]$: at a fixed frequency, continuity neighborhoods in $X$ have a finite subcover, which gives one frequency neighborhood working for all $x$. The value sets are therefore Hausdorff continuous. Taking convex hulls does not increase Hausdorff distance: replace each point in a finite convex combination by a nearby point of the other set. Thus $F_\omega$ is a continuous family of compact convex sets.

Equation (K.10) puts $F_0$ strictly on the positive real axis. If zero belonged to $F_T$ for any $T>0$, the continuation lemma would give a first contact at the boundary. At that contact $P(i\omega_*)\ne0$, since otherwise $F_{\omega_*}=\{1\}$. The affine map in (K.11) is therefore invertible and
$$
\partial F_{\omega_*}
=1-P(i\omega_*)\partial C_{\omega_*}
\subseteq \{g_x(i\omega_*):x\in X\}.
$$
The zero boundary point would be a zero of an actual pure return difference, contradicting (K.9). We conclude
$$
0\notin F_\omega\qquad(\omega\ge0).
\tag{K.12}
$$
Reality gives the corresponding negative-frequency exclusion.

Every finite mixture return difference belongs to $F_\omega$ on the imaginary axis. To conclude stability, fix its finite support and continuously move its weights from one pure vertex to the target vector. Retain the unused component realizations at zero weight as decoupled Hurwitz states. The full closed-loop state matrix has fixed finite size and depends continuously on the weights. At the initial vertex it is Hurwitz. At every intermediate weight vector, (K.12) excludes imaginary-axis eigenvalues. The finite matrix path is bounded and compact, so no eigenvalue escapes through infinity. The endpoint is internally Hurwitz.

For completeness, because $P$ and every finite memory realization are Hurwitz and the memory has no direct feedthrough, the feedback is well posed. Its characteristic determinant equals the product of the component characteristic determinants and the scalar return difference, first away from component poles by a block determinant identity and then identically as a rational/polynomial identity. All component poles lie in the strict left half-plane. Thus return-difference zero exclusion in the closed right half-plane is exactly the needed internal stability condition. Stable hidden states are retained.

##### K.2.4. Necessity: actual-frequency realization of any failure

Suppose $\widehat K_{\omega_0}$ is nonconvex. By (K.7), select actual $x_1,x_2$, $0<t<1$, and
$$
w=(1-t)h_{x_1}(i\omega_0)+t h_{x_2}(i\omega_0)
 \in U_\infty(K_{\omega_0}),\qquad w\ne0.
\tag{K.13}
$$
Write $K=K_{\omega_0}$. The reciprocal forbidden set
$$
\mathcal F=\{1/z:z\in K,\ z\ne0\}
\tag{K.14}
$$
is closed in the finite plane. Inversion maps a path from $w$ to infinity in $U_\infty(K)$, avoiding the point zero if necessary, to a path from $1/w$ to zero in $\mathbb C\setminus\mathcal F$. Removing one point from a planar open connected set does not destroy path connectivity.

A simple polygonal subarc of that path has a bounded simply connected neighborhood $U$, with
$$
0,1/w\in U,\qquad \overline U\cap\mathcal F=\varnothing.
\tag{K.15}
$$
One obtains it by taking sufficiently thin strips and endpoint disks around a simple finite polygonal path, keeping nonadjacent strips disjoint, and rounding corners. No Jordan property of $K$ is involved.

Choose a Riemann map $\phi:\mathbb D\to U$ with $\phi(0)=0$; rotate its argument so that
$$
\phi(t_0)=1/w,\qquad 0<t_0<1.
$$
Choose $t_0<q<1$. If $p_N$ is a Taylor truncation of $\phi$, set
$$
\widetilde p_N(\zeta)=p_N(\zeta)
+\frac{1/w-p_N(t_0)}{t_0}\zeta,\qquad
Q(z)=\widetilde p_N\!\left(\frac q{1+z}\right),
\qquad z_0=q/t_0-1>0.
\tag{K.16}
$$
For large finite $N$, uniform convergence on a slightly larger disk and derivative convergence near $t_0$ give
$$
Q(z_0)=1/w,\qquad Q'(z_0)\ne0,
$$
and
$$
|1-Q(z)h|\ge\eta>0
\quad(\Re z\ge0,\ h\in K).
\tag{K.17}
$$
Here the image of the closed right half-plane, including infinity, is compact and remains in the avoidance neighborhood. The rational function $Q$ is strictly proper, with its only possible pole at $-1$.

Put $c=W(i\omega_0)\ne0$ and
$$
P_\varepsilon(s)=W(s)\left[
 \frac{Q((s-i\omega_0)/\varepsilon)}c+
 \frac{Q^\#((s+i\omega_0)/\varepsilon)}{\overline c}
\right],
\qquad Q^\#(z)=\overline{Q(\overline z)}.
\tag{K.18}
$$
This is a real strictly proper rational plant. Its poles are poles of $W$ or $-\varepsilon\pm i\omega_0$. A common real Hurwitz denominator is the denominator of $W$ times
$\big((s+\varepsilon)^2+\omega_0^2\big)^N$.
Its real companion realization is a specified finite Hurwitz realization, including any canceled stable modes.

Let $B_Q=\sup_{\Re z\ge0}|Q(z)|$, and choose $K_Q<\infty$ so that
$$
|Q(z)|\le K_Q/(1+|z|)\qquad(\Re z\ge0).
$$
Fix $0<\delta<\omega_0/2$. Outside the two disks $|s\mp i\omega_0|<\delta$, (K.1) gives
$$
|P_\varepsilon(s)h_x(s)|
\le\frac{2MK_Q\varepsilon}{|c|\delta}.
\tag{K.19}
$$
This is below $1/2$ for sufficiently small $\varepsilon$, uniformly over the entire closed right half-plane and all actual pure parameters.

In the positive-frequency disk, compactness and joint continuity give
$$
e(\delta)=
\sup_{\substack{x\in X,\ \Re s\ge0\\|s-i\omega_0|\le\delta}}
\left|\frac{W(s)}c h_x(s)-h_x(i\omega_0)\right|
\longrightarrow0.
\tag{K.20}
$$
The main-band error against $Q((s-i\omega_0)/\varepsilon)h_x(i\omega_0)$ is at most $B_Qe(\delta)$, and the opposite band is at most
$$
\frac{MK_Q\varepsilon}{|c|(2\omega_0-\delta)}.
\tag{K.21}
$$
Choose $\delta$ first and then $\varepsilon$ so that each is below $\eta/4$, while (K.19) is below $1/2$. Equation (K.17) excludes pure zeros in the first disk; real coefficients exclude them in the conjugate disk. This establishes **all-frequency, all-parameter** pure internal stability.

For the fixed two-mode mixture from (K.13), locally uniformly in $\Re z>0$,
$$
1-P_\varepsilon(i\omega_0+\varepsilon z)
 h_\mu(i\omega_0+\varepsilon z)
\longrightarrow1-wQ(z).
\tag{K.22}
$$
The limiting function has a simple zero at $z_0>0$. Choose a small closed disk around $z_0$ wholly inside the strict right half-plane, containing no other zero. Rouché's theorem produces an actual zero there for all sufficiently small positive $\varepsilon$. Its image $s=i\omega_0+\varepsilon z$ is strictly in the right half-plane. The characteristic identity already described turns it into a genuine internal eigenvalue. This completes the two-mode dynamical converse and Theorem K1.

The frozen-frequency set alone has not been mistaken for a dynamical realization: equations (K.19)–(K.22) are the moving-family and strict-instability steps.

#### K.3. Independent multichannel version

Suppose a specified finite Hurwitz proper real rational plant is interconnected with finitely many independent scalar uncertainty channels of the compact type above. Assume every completely pure tuple is internally Hurwitz. If every channel satisfies (K.5) at every positive frequency, every finite mixed tuple is internally Hurwitz.

To fill one channel, keep all other finite realizations fixed. The normalized return determinant is affine in the selected scalar response:
$$
g_x(s)=\alpha(s)+\beta(s)h_x(s).
\tag{K.23}
$$
For example it is obtained by expanding $\det(I-P(s)H(s))$ in the column belonging to that diagonal uncertainty. The coefficients $\alpha,\beta$ have possible poles only at the fixed plant and other-channel Hurwitz poles. The complete $g_x$ may also have poles of the selected $h_x$, all strictly in the left half-plane. It is real rational, continuous on the closed right half-plane, and
$$
g_x(\sigma)\to1\quad(\sigma\to\infty)
\tag{K.24}
$$
for every fixed $x$, because every memory channel is strictly proper and the plant is proper.

At the relevant induction stage, all interconnections with an actual pure $x$ in the selected channel are already stable. Therefore $g_x(\sigma)\ne0$ for every $\sigma\ge0$, and the real-axis argument gives $g_x(0)>0$. Compactness gives a positive minimum over $x$.

Set
$$
F_\omega=\alpha(i\omega)+\beta(i\omega)C_\omega.
$$
This is Hausdorff continuous on finite frequency intervals and has the positive DC anchor. If $\beta(i\omega)\ne0$, its boundary is contained in the actual pure determinant values by (K.5). If $\beta(i\omega)=0$, it is the singleton $\{\alpha(i\omega)\}$, which is itself the pure determinant value, so a zero again contradicts pure stability. The first-contact argument excludes all imaginary-axis zeros of every finite mixture in that channel. A fixed-support finite-state weight homotopy completes the filling step.

Induction over channels proves the assertion: at each stage the prior step has established stability for every mixture in the earlier channels and every pure choice in the remaining ones. Scalar necessity embeds diagonally and gives the corresponding universal multichannel converse.

No step assumes that deleting the selected channel is stable, or that $\alpha$ is zero-free in the right half-plane. In particular, (K.24) concerns the actual pure determinant $g_x$, and its positive DC sign is justified from actual pure stability. There are no omitted parameter endpoints in this compact theorem.

#### K.4. What homology and equality of frequency sets imply

For a parameter loop $\ell:S^1\to X$, pure stability and an appropriate horizontal homotopy can force the winding of $x\mapsto1-Ph_x$ along $\ell$ to vanish. A nonzero evaluation winding is therefore a useful pointwise obstruction. Under the original I.2 horizontal-decay condition, one can define a winding-detected hull by adjoining to $K_\omega$ those complementary components detected by a nonzero winding of some parameter loop. Covering the convex hull by that winding hull gives a sufficient condition.

That sufficient mechanism is not needed for Theorem K1. It is not a necessary parameter-space test: the same transfer family can be presented by a parameterization that retraces a loop, or by an interval with identical transfer functions at its endpoints. Parameter homology can then lose a loop that remains present in the actual family after quotienting identical transfers. Universal completeness itself is invariant under such presentations.

**Corollary K2 (all-frequency value-set invariance).** Let two families satisfy the compact hypotheses of Section K.1 and have
$$
\{h_x(i\omega):x\in X\}
=\{\widetilde h_y(i\omega):y\in Y\}
\quad\text{for every }\omega>0.
$$
Then either both are universally complete or neither is.

This follows immediately from Theorem K1. Hence a pair with identical value sets at **every** positive frequency but different universal completeness cannot exist inside this class. Equal value sets at one selected frequency are a different, much weaker statement.

Theorem K1 does not establish a general realizability theorem for SRG regions or unrelated uncertainty classes. It is a theorem about a prescribed compact family of actual stable real rational kernels and its own finite constant-weight mixtures.

**Corollary K3 (finite collections).** A nonempty finite collection of stable real rational strictly proper kernels, with specified Hurwitz realizations, is universally complete if and only if all its transfer functions are identical. If they are not all identical, a finite real strictly proper Hurwitz plant stabilizes every kernel in the collection while a positive two-kernel mixture has a strict right-half-plane internal eigenvalue.

Indeed, a finite collection satisfies the compact hypotheses, with the discrete parameter topology and the weight $W=1$. The complement of any finite planar set is connected, so its filled hull is the set itself; a finite convex set is a singleton. If two rational functions differ, their difference cannot vanish at every $i\omega$, $\omega>0$, because its nonzero numerator polynomial has only finitely many roots. Thus the frequency value set is nonsingleton somewhere, and Theorem K1 supplies the stated strict witness. Conversely, mixtures of identical transfer functions have the same return difference. The specified parallel realization can only add stable component modes, so internal stability is preserved. This is a direct consequence of K1, not a separate synthesis method.

#### K.5. A retraced single-frequency circle with strict mixed instability

This example shows precisely why a Jordan image at a single frequency cannot replace a Jordan parameterization in the original parameter-winding proof. It does **not** contradict the all-frequency filled-hull classification.

Let
$$
b=10,\qquad \delta=\frac1{10},\qquad
t\in[\delta,b],\qquad
A_t=\left(\frac{101^6}{(1+t^2)^5}-1\right)^{1/2},
$$
$$
q_t(s)=\frac{(s+t)^5(s+A_t)}{(s+10)^6},
\qquad h_t(s)=1-q_t(s).
\tag{K.25}
$$
Every $A_t$ is positive, $A_t\ge t$, and $A_b=b$. These claims follow from
$(1+t^2)^6\le101^6$.
The family is real rational, strictly proper in $h_t$, and has the fixed Hurwitz denominator $(s+10)^6$. It is jointly continuous on the compact parameter interval times the closed right half-plane locally, and uniformly bounded there; $W=1$ is available. Use the fixed-denominator companion realization, retaining stable hidden modes when $h_b=0$.

To present it as a closed parameter family, set
$$
t(\theta)=\frac1{10}+\frac{99}{20}(1+\cos\theta),
\qquad \theta\in\mathbb R/(2\pi\mathbb Z).
\tag{K.26}
$$
It traverses the interval and returns along the same path.

At $\omega=1$,
$$
|q_t(i)|^2=\frac{(1+t^2)^5(1+A_t^2)}{101^6}=1.
$$
A continuous argument is
$$
\phi(t)=5\arctan(1/t)+\arctan(1/A_t)-6\arctan(1/10),
$$
with $\phi(10)=0$ and
$$
A_t'=-\frac{5t(1+A_t^2)}{A_t(1+t^2)},\qquad
\phi'(t)=\frac5{1+t^2}\left(\frac t{A_t}-1\right)<0
\quad(t<10).
\tag{K.27}
$$
At $t=\delta$, writing $A=A_\delta$,
$$
A^2=101\cdot10^{10}-1,\qquad
\phi(\delta)=\frac{5\pi}{2}-11\arctan(1/10)+\arctan(1/A)>2\pi.
\tag{K.28}
$$
For the last inequality, $\arctan(1/10)<1/10$ and $\pi>3$ suffice. Thus $q_t(i)$ covers the entire unit circle and
$$
K_1=\{z:|z-1|=1\},\qquad
\widehat K_1=\{z:|z-1|\le1\}.
\tag{K.29}
$$
The completed $\theta$-trajectory retraces itself, so its winding about the center is zero.

##### K.5.1. All pure loops are stable for $P=1$

For the stable proper constant plant $P=1$, each pure return difference is exactly $q_t$. Its characteristic numerator before cancellation has roots $-t$ of multiplicity five and $-A_t$. Any cancellations remove only stable factors; in particular, $q_b=1$ has no transfer-function zeros. Every pure finite closed loop is therefore internally Hurwitz over the entire frequency domain.

Consider the equal mixture of $t=\delta$ and $t=b$, for which $q_b=1$ and $h_b=0$. Its cleared return numerator, apart from a positive scalar, is
$$
p(s)=(s+10)^6+(s+1/10)^5(s+A)
     =\sum_{k=0}^6 a_k s^k.
\tag{K.30}
$$
The coefficients are
$$
\begin{aligned}
a_6&=2,\\
a_5&=A+\frac{121}{2},\\
a_4&=\frac A2+\frac{15001}{10},\\
a_3&=\frac A{10}+\frac{2000001}{100},\\
a_2&=\frac A{100}+\frac{300000001}{2000},\\
a_1&=\frac A{2000}+\frac{60000000001}{100000},\\
a_0&=10^6+\frac A{100000}.
\end{aligned}
\tag{K.31}
$$
Exact squaring gives $10^6<A<1{,}010{,}000$. Its third Hurwitz determinant is
$$
\Delta_3
=a_5a_4a_3-a_5^2a_2-2a_3^2+2a_5a_1.
\tag{K.32}
$$
Use the strict rational bounds
$$
\begin{gathered}
a_5<1010061,\quad a_4<506501,\quad a_3<121001,\\
a_5>10^6,\quad a_2>160000,\quad a_1<600506.
\end{gathered}
$$
Discarding the negative term $-2a_3^2$ gives
$$
\Delta_3<
1010061\cdot506501\cdot121001
-(10^6)^2\cdot160000
+2\cdot1010061\cdot600506
=-98095049613830707<-9\cdot10^{16}.
\tag{K.33}
$$
This proves a **strict** right-half-plane zero, not merely a failure of the strict Hurwitz test. Indeed, if every root of a real polynomial with positive leading coefficient were in the closed left half-plane, then every $p(s+\eta)$, $\eta>0$, would be Hurwitz. Its Hurwitz determinants would be positive. Their limits as $\eta\downarrow0$ would make the corresponding determinants of $p$ nonnegative. Equation (K.33) contradicts that necessary closed-half-plane condition.

##### K.5.2. An explicit strictly proper stable plant

A strictly proper plant can be specified without an unspecified limiting parameter. Put
$$
B=10^{20},\qquad P_B(s)=\frac B{s+B}.
\tag{K.34}
$$
For all $t\in[\delta,b]$ and $\Re s\ge0$,
$$
1-P_Bh_t
=q_t\left[1+\frac{s(1/q_t-1)}{s+B}\right].
\tag{K.35}
$$
Let $D=(s+10)^6$, $N_t=(s+t)^5(s+A_t)$, and write
$D-N_t=\sum_{k=0}^5d_k(t)s^k$.
Since $A_t\ge t\ge\delta$, on the closed right half-plane
$$
|s+A_t|\ge|s+t|,\qquad |s+t|\ge |s|,\qquad |s+t|\ge t.
$$
Consequently
$$
\left|\frac{s^{k+1}}{(s+t)^5(s+A_t)}\right|
\le\delta^{k-5},\qquad 0\le k\le5.
$$
Using $A_t<1{,}010{,}000$, $t\le10$, the following are uniform upper bounds for $|d_k|$, in ascending order $k=0,\ldots,5$:
$$
(101001000000,\ 50500700000,\ 10100200000,\
1010030000,\ 50502500,\ 1010110).
$$
They give
$$
\sup_{t,\Re s\ge0}|s(1/q_t-1)|
\le C=10615308709035110<2\cdot10^{16}.
\tag{K.36}
$$
Since $|s+B|\ge B$, the perturbation in brackets in (K.35) has magnitude less than $1/5000$. Every $q_t$ is nonzero in the closed right half-plane. This proves all pure loops are internally Hurwitz for the explicit finite stable strictly proper plant $P_B$.

For the same equal mixture, clearing the return denominator gives, up to a positive factor,
$$
p_\varepsilon(s)=p(s)+\varepsilon s(s+10)^6,
\qquad \varepsilon=\frac2B.
\tag{K.37}
$$
This is degree seven. Write its coefficients as $b_7,\ldots,b_0$, and consider the fourth Hurwitz determinant
$$
\Delta_4(\varepsilon)=
\det\begin{pmatrix}
b_6&b_4&b_2&b_0\\
b_7&b_5&b_3&b_1\\
0&b_6&b_4&b_2\\
0&b_7&b_5&b_3
\end{pmatrix}.
\tag{K.38}
$$
At $\varepsilon=0$, expansion in the first column gives
$\Delta_4(0)=2\Delta_3$.
Every matrix entry changes by at most $2\cdot10^{-14}$, and all old and new entries have absolute value below $M_0=1{,}100{,}000$.
Expanding the determinant into its 24 signed products and telescoping each four-factor product gives
$$
|\Delta_4(\varepsilon)-\Delta_4(0)|
\le96 M_0^3(2\cdot10^{-14})
=2555520<3\cdot10^6.
\tag{K.39}
$$
Combining with the exact bound in (K.33),
$$
\Delta_4(\varepsilon)<-196190099225105894<0.
\tag{K.40}
$$
The same polynomial-shift argument proves a strictly right-half-plane zero. All denominator poles of the plant and both specified memories are stable, so it is an actual internal eigenvalue of the finite parallel realization.

One selected mode is the actual zero transfer $h_b$, with its six stable hidden states retained. If two nonzero transfer modes are desired, replace $b$ in the selected pair by a sufficiently close smaller $t$: strict mixed instability persists by continuity, while the already established pure stability holds for the entire interval. The displayed exact arithmetic certificate uses the endpoint $b$.

##### K.5.3. Exact scope of this circle example

At $\omega=1$, the pure image is a Jordan circle, its filled hull is convex, and the parameter trajectory has zero winding. Nevertheless a positive two-mode mixture is strictly unstable for a plant stabilizing every pure mode.

This refutes an attempted **single-frequency parameter-winding proof** that substitutes “the image is a Jordan curve” for “the parameterization is a Jordan embedding.” It does not refute “all filled hulls are convex at every frequency implies universal completeness.” Theorem K1 proves that implication under the compact hypotheses, which this family satisfies.

In fact, at general $\omega>0$, direct differentiation gives
$$
\frac{d}{dt}\log|q_t(i\omega)|
=
\frac{5t(1-\omega^2)(A_t^2-t^2)}
{(t^2+\omega^2)(1+t^2)(A_t^2+\omega^2)}.
\tag{K.41}
$$
For $\omega\ne1$, the modulus is strictly monotone on the parameter interior. The frequency image is then an arc rather than the multiply covered circle of (K.29). There is no assertion here that its filled hull remains convex. By Theorem K1 and the verified dynamical failure, convexity must fail at some other frequency.

#### K.6. Scope boundaries

The compactness and DC continuity assumption is doing real work. The original open family $(0,\infty)$ may have a valid zero completion on every nonzero-frequency compact set while failing compact continuity at $s=0$. Then the positive minimum in (K.10) is not supplied by the present argument. Theorem K1 is not asserted for that setting. The Jordan/winding proof in Part I remains applicable under its separate hypotheses.

A second available anchor would be uniform imaginary-axis high-frequency decay, together with appropriate separate DC exclusion, but no additional theorem for that setting is claimed here.

The all-frequency classification concerns pointwise internal Hurwitz stability of every specified finite realization. It supplies neither a uniform stability margin for arbitrary parameter families nor a uniform counterexample plant-order bound. It is not a numerical frequency-grid criterion.

### Part L. Fixed-clock mixed-material compatibility and pairwise completeness for a common weak ratio

#### L.1. Model, quantifiers, and the mixed-pair theorem

This part resolves the fixed-clock compatibility problem for one weak material and one nonweak material. The resulting criterion is independent of the prescribed positive direct coefficients and requires only the weak material's budget-attainment frequency. It also gives pairwise completeness for any finite array whose weak sites have one common material ratio. The clocks of those weak sites may differ.

Fix $A_i,R_i,\rho_i>0$ at every site. A finite local probability spectrum has $x_{ij}>0$, $p_{ij}>0$, and $\sum_jp_{ij}=1$. Its matrix characteristic function is
$$
F_{\rm net}(s)=K+\operatorname{diag}\left[
A_is-A_i\sum_jp_{ij}\frac{C_{ij}s}{s+r_{ij}}
\right],
\qquad
r_{ij}=R_ix_{ij}(1+x_{ij}),\quad
C_{ij}=\rho_iR_ix_{ij}.
\tag{L.1}
$$
A physical stiffness $K$ is real symmetric, has nonpositive off-diagonal entries and strictly positive row sums, and satisfies
$$
K-\operatorname{diag}(B_i)\succ0,
\qquad
B_i=A_ib_i,\qquad
b_i=\frac{R_i}{4}(\rho_i-1)_+^2.
\tag{L.2}
$$
For a fixed sublist of these same $(A_i,R_i,\rho_i)$, write $\mathcal C_S$ for internal Hurwitz stability of every allowed finite spectrum and every physical stiffness satisfying (L.2). This property quantifies over all allowed stiffnesses on the sublist; it does not mean stability of principal submatrices of a selected network.

Throughout this part, write $W=\omega^2>0$ and regard the multiplier intervals as functions of $W$. For a pure mode,
$$
u_i(x,W)=\frac{C_iW}{r_i^2+W},
\qquad
d_i(x,W)=1-\frac{C_ir_i}{r_i^2+W},
$$
$$
I_i(W)=
\{\gamma\in\mathbb R:
u_i(x,W)-\gamma d_i(x,W)\le b_i
\ \hbox{for every }x>0\}
=[P_i(W),Q_i(W)].
\tag{L.3}
$$
The definitions and nonemptiness of these intervals are those of Part E. A nonweak material, $0<\rho_i\le1$, has $d_i>0$ and $Q_i=+\infty$.

For a weak material, $\rho_i>1$, put
$$
h_i=\frac{\rho_i-1}{2},\qquad
b_i=R_ih_i^2,\qquad
r_i^*=R_ih_i(1+h_i),
$$
$$
W_i^*=b_ir_i^*=R_i^2h_i^3(1+h_i),
\qquad
t_i=\frac{r_i^*}{\sqrt{W_i^*}}
=\sqrt{\frac{1+h_i}{h_i}}>1.
\tag{L.4}
$$
The budget-attainment identity of H2 and the common-ratio certificate of J.2 give
$$
I_i(W_i^*)=\{r_i^*\},
\qquad
t_i\sqrt W\in I_i(W)\quad(W>0).
\tag{L.5}
$$

**Theorem L1 (fixed-clock weak–nonweak compatibility).** Fix one weak material $(R_{\rm w},\rho_{\rm w})$ with $\rho_{\rm w}>1$, one nonweak material $(R_{\rm s},\rho_{\rm s})$ with $0<\rho_{\rm s}\le1$, and any prescribed $A_{\rm w},A_{\rm s}>0$. The following are equivalent:

1. $I_{\rm w}(W)\cap I_{\rm s}(W)\ne\varnothing$ for every $W>0$.
2. The nonweak material passes the weak material's budget-frequency test:
   $$
   P_{\rm s}(W_{\rm w}^*)\le r_{\rm w}^*.
   \tag{L.6}
   $$
3. The prescribed two-site sublist satisfies $\mathcal C_{\{{\rm w},{\rm s}\}}$.

If (L.6) holds, the conclusion holds for every prescribed positive amplitude pair. If it fails, then for every such pair there are pure local modes and a positive-grounded stiffness strictly above the budgets whose finite realization has a strictly right-half-plane eigenvalue.

The proof occupies L.2–L.4. Section L.5 converts (L.6) into a test at one uniquely specified positive cubic root and into an exact upper threshold for the nonweak clock. No amplitude is selected or rescaled in either implication.

#### L.2. Convex contact geometry and the global branch location

First consider one weak material and suppress its index. Regard $C$ as a function of $r$, where $r=Rx(1+x)$ and $C=(1+2h)Rx$. Then
$$
\delta(r)=b+r-C(r)=R(x-h)^2\ge0.
$$
For $W,\gamma>0$, the multiplier inequality is equivalent to
$$
F(r;W,\gamma)
=(b+\gamma)(r^2+W)-C(r)(W+\gamma r)\ge0.
$$
An exact identity is
$$
F=(W+\gamma r)\delta+(r-\gamma)(br-W).
\tag{L.7}
$$
Define
$$
G(r)=\frac{F(r;W,\gamma)}
{(b+\gamma)(W+\gamma r)}
=\frac{r^2+W}{W+\gamma r}-\frac{C(r)}{b+\gamma}.
$$
Since $C''(r)<0$,
$$
G''(r)=
\frac{2W(W+\gamma^2)}{(W+\gamma r)^3}
-\frac{C''(r)}{b+\gamma}>0.
\tag{L.8}
$$
A finite positive endpoint therefore has at most one positive contact mode. A contact satisfying $F=F_r=0$ is the global minimum of $G$.

**Lemma L2 (global contact position).** Suppose $\gamma>0$ is an admissible multiplier endpoint with a positive contact mode, and $W\ne W^*$. Then
$$
W<W^*\ \Longrightarrow\
\gamma<r^*,\quad r_{\rm contact}<r^*,
\quad x_{\rm contact}<h,
\tag{L.9}
$$
$$
W>W^*\ \Longrightarrow\
\gamma>r^*,\quad r_{\rm contact}>r^*,
\quad x_{\rm contact}>h.
\tag{L.10}
$$

**Proof.** At $r=r^*$, both $\delta$ and $\delta'$ vanish. Hence
$$
F(r^*)=(r^*-\gamma)(W^*-W)\ge0.
\tag{L.11}
$$
Equality $\gamma=r^*$ is impossible when $W\ne W^*$: it would give an interior zero of the nonnegative function $F$ with $F_r(r^*)=W^*-W\ne0$. This proves the strict ordering of $\gamma$.

If $W<W^*$, put $d_0=W^*-W>0$ and $g_0=r^*-\gamma>0$. Then
$$
F(r^*)=g_0d_0,\qquad F_r(r^*)=d_0+bg_0.
$$
The sign of $G'(r^*)$ is the sign of
$$
\begin{aligned}
&F_r(r^*)(W+\gamma r^*)-\gamma F(r^*)\\
&\qquad=d_0(W+\gamma^2)+bg_0(W+\gamma r^*)>0.
\end{aligned}
\tag{L.12}
$$
Strict convexity and the vanishing derivative at the contact force that contact to lie to the left of $r^*$.

If $W>W^*$, put $d_0=W-W^*>0$ and $g_0=\gamma-r^*>0$. The same numerator becomes
$$
-(d_0+bg_0)(W+\gamma r^*)-\gamma g_0d_0<0.
\tag{L.13}
$$
The contact lies to the right of $r^*$. Finally, $r=Rx(1+x)$ is strictly increasing in $x$. $\square$

We record the existence and regularity facts needed for the upper endpoint $Q$. Negative-$d$ modes exist exactly when
$$
0<W<W_D,\qquad
W_D=R^2\max_{0<x<2h}x^2(1+x)(2h-x).
\tag{L.14}
$$
Moreover, $W_D>W^*$. The function under the maximum has value $h^3(1+h)$ at $x=h$ and has strictly positive derivative there.

For $W\in(0,W_D)\setminus\{W^*\}$, the negative-$d$ modes form a bounded set separated from zero and infinity. At its boundary, $d=0$ and the scalar budget theorem, including its equality condition, gives $u<b$. Thus $(u-b)/d\to+\infty$ from the negative-$d$ side. The infimum defining $Q$ is attained at an interior positive mode. Equation (L.8) makes this contact unique. At it,
$$
F_\gamma=(r^2+W)d\ne0,\qquad F_{rr}>0,
$$
so the implicit-function theorem gives an analytic endpoint on each of $(0,W^*)$ and $(W^*,W_D)$.

The upper endpoint is continuous at $W^*$. On the left,
$$
t_{\rm w}\sqrt W\le Q(W)<r^*
$$
gives a direct squeeze. On the right, the common-ratio certificate gives the required lower limit. For an upper limit, fix a mode $x>h$ sufficiently close to $h$ at $W^*$. It has $d<0$, and its ratio $(u-b)/d$ tends to $r^*$ as $x\downarrow h$. Continuity of that fixed-mode ratio in $W$ gives the upper limit after $x\downarrow h$. For $W\ge W_D$, $Q=+\infty$ by definition.

Equation (L.7) also gives another exact positive multiplier:
$$
F\bigm|_{\gamma=W/b}
=\gamma(b+r)\delta+b(r-\gamma)^2\ge0.
\tag{L.15}
$$
No extension of the material classification is needed from this additional certificate.

#### L.3. Endpoint slope separation

Endpoint derivatives below are with respect to $W$. At a positive contact, normalize the current frequency to $W=1$. Thus
$$
t=\frac{\gamma(W)}{\sqrt W},\qquad
k=\sqrt W\,\gamma'(W),\qquad
q=\frac{2k}{t}=\frac{2W\gamma'(W)}{\gamma(W)}.
\tag{L.16}
$$
Every finite contact of $Q$ has $t>1$ by (L.5). For weak lower endpoints we use the same coordinates only when $t>1$. The complete derivation in L.9 supplies a signed parameter $\alpha$, unrelated to the direct coefficients $A_i$, and the quantities
$$
e=\alpha^2=\frac{x}{2+3x}\in(0,1/3),
\quad \nu=1-e,\quad\mu=1-3e,\quad z=\alpha r,
\quad |z|<1.
$$
For weak materials, it gives
$$
\frac hx-1=\frac{\nu-2z^2}{2z(1+z)},
\qquad
Q\text{ contact}\iff z^2>\nu/2,
\qquad
P\text{ contact}\iff z^2<\nu/2,
\tag{L.17}
$$
away from a budget contact. The slope satisfies
$$
k>0,\qquad
k-\frac t2=
\frac{\nu(1+r^2)(1+3z)}
{4r(1-z^2)(1-z)}.
\tag{L.18}
$$
Positive weak materials have either $z>0$, or $z<-\nu/2<-1/3$. We call these the high and low branches, respectively. Lemma L2 and (L.17) determine their global locations:

| Finite weak contact with $t>1$ | $W<W^*$ | $W>W^*$ |
|---|---|---|
| $P$ | high branch, $z>0$, $q>1$ | low branch, $z<0$, $0<q<1$ |
| $Q$ | low branch, $z<0$, $0<q<1$ | high branch, $z>0$, $q>1$ |

The table concerns actual finite positive contacts. It makes no assertion about negative endpoints or infinite endpoints.

**Lemma L3 (uniform low-branch bound for a weak upper endpoint).** On the low branch of $Q$,
$$
0<q<4-2\sqrt3<\frac35.
\tag{L.19}
$$

**Proof.** Set $w=-z$. Then $0<e<1/3$ and $\sqrt{\nu/2}<w<1$. The contact formulas give
$$
q(w,e)=
\frac{2w\bigl((1+e)w-\mu w^2-2e\nu\bigr)}
{(1+w)\bigl((1+3e)w^2-e\nu\bigr)}.
\tag{L.20}
$$
Its denominator is positive. Write its numerator and denominator as $n(w)$ and $D(w)$. Exact differentiation yields
$$
n'D-nD'=4\nu\,\mathcal H_0(w,e),
$$
$$
\begin{aligned}
\mathcal H_0
={}&-(1+3e)w^4+3e(1+e)w^3
+2e\nu w^2-e(1+e)w+e^2\nu\\
={}&(w^2-\nu/2)\,\mathcal B(w,e)
+\frac{\mu(1+e)}4(2ew-\nu),
\end{aligned}
$$
$$
\mathcal B(w,e)=-(1+3e)w^2+3e(1+e)w-\nu^2/2.
\tag{L.21}
$$
The quadratic has discriminant
$$
\operatorname{disc}_w\mathcal B
=(3e-1)(3e^3+5e^2+8e+2)<0.
\tag{L.22}
$$
Its leading coefficient is negative, so $\mathcal B<0$. Also $w^2-\nu/2>0$ and
$$
2ew-\nu<2e-\nu=3e-1<0.
$$
Therefore $\mathcal H_0<0$, and $q$ decreases strictly in $w$ at fixed $e$. At $w_0=\sqrt{\nu/2}$,
$$
q(w_0,e)=\frac{2(1-w_0)}{1+w_0}.
$$
Since $w_0>1/\sqrt3$,
$$
q(w,e)<\frac{2(\sqrt3-1)}{\sqrt3+1}
=4-2\sqrt3<3/5.
$$
The last inequality follows from $3>289/100$. $\square$

For a nonweak material, put
$$
a=2-\rho\ge1,\qquad c=1-\rho\ge0,\qquad
g(x)=(1+x)(1+x-\rho)=x^2+ax+c.
$$
Since $d>0$ and $b=0$,
$$
P(W)=\max_{x>0}
\frac{\rho RxW}{R^2x^2g(x)+W}.
\tag{L.23}
$$
The expression tends to zero at both parameter ends and is positive in the interior. Differentiation shows that its unique maximizing mode solves
$$
W=R^2x^2(g+xg')
=R^2x^2(3x^2+2ax+c).
\tag{L.24}
$$
The right-hand side increases strictly from zero to infinity for $x>0$, including $c=0$. Consequently the contact and the endpoint are analytic in $W$. The envelope derivative gives
$$
q_{\rm s}:=\frac{2WP'(W)}{P(W)}
=\frac{2g}{2g+xg'}<1.
\tag{L.25}
$$

**Lemma L4 (nonweak slope at the relevant height).** If $P(W)/\sqrt W>1$, then
$$
\frac35<q_{\rm s}<1.
\tag{L.26}
$$

**Proof.** For an arbitrary mode, put $c_0=\rho/(1+x)<1$ and $z_0=\sqrt W/r>0$. Then
$$
\frac{u}{\sqrt W\,d}
=\frac{c_0z_0}{z_0^2+1-c_0}
\le\frac{c_0}{2\sqrt{1-c_0}}
\le\frac1{2\sqrt{x(1+x)}}.
\tag{L.27}
$$
The second inequality uses $c_0\le1/(1+x)$ and the increase of $c_0/(2\sqrt{1-c_0})$. At a contact with $P(W)/\sqrt W>1$, it follows that
$$
x(1+x)<1/4,\qquad x<(\sqrt2-1)/2<1/2.
$$
Hence
$$
10g-3(2g+xg')
=-2x^2+ax+4c
\ge x(1-2x)>0.
\tag{L.28}
$$
Together with (L.25), this proves the claim. The proof includes $\rho=1$. $\square$

#### L.4. Proof of Theorem L1

Since $I_{\rm s}=[P_{\rm s},+\infty)$, interval mismatch is equivalent to
$$
P_{\rm s}(W)>Q_{\rm w}(W).
\tag{L.29}
$$
At $W_{\rm w}^*$, the weak interval is the singleton $\{r_{\rm w}^*\}$, so assertion 1 of Theorem L1 implies assertion 2.

Assume assertion 2. On $0<W<W_D$, define
$$
\chi(W)=\frac{P_{\rm s}(W)}{Q_{\rm w}(W)}.
$$
Both endpoints are positive. The ratio is continuous, analytic on either side of $W_{\rm w}^*$, and satisfies $\chi(W_{\rm w}^*)\le1$. Wherever $\chi>1$,
$$
\frac{P_{\rm s}(W)}{\sqrt W}
>
\frac{Q_{\rm w}(W)}{\sqrt W}
\ge t_{\rm w}>1,
$$
so Lemma L4 applies.

On any connected component of $\{\chi>1\}$ lying to the left of $W_{\rm w}^*$, the upper weak endpoint is on its low branch. Lemmas L3 and L4 give
$$
\frac{d}{dW}\log\chi
=\frac{q_{\rm s}-q_{\rm w}}{2W}
>
\frac{3/5-(4-2\sqrt3)}{2W}>0.
\tag{L.30}
$$
The ratio increases strictly on that component. It cannot return to $1$ at its right endpoint, and it cannot approach a value at most $1$ if that endpoint is $W_{\rm w}^*$. Thus no such component exists.

On any component to the right of $W_{\rm w}^*$, the upper weak endpoint is on its high branch. Therefore
$$
q_{\rm s}<1<q_{\rm w},
\qquad
\frac{d}{dW}\log\chi<0.
\tag{L.31}
$$
A function strictly decreasing throughout the component cannot start from the left endpoint value $1$, or from the budget-point value at most $1$, and remain greater than $1$. These components are also impossible. For $W\ge W_D$, $Q_{\rm w}=+\infty$, so mismatch is already excluded.

This proves assertion 1. The argument differentiates only on the open set where $\chi>1$. It requires neither differentiability at the budget point nor asymptotic assumptions at $W=0$ or $W=W_D$.

The common-multiplier sufficiency theorem in E.2 now proves assertion 3 for every prescribed positive amplitude pair and every allowed finite spectrum. Conversely, failure of assertion 2 means
$$
r_{\rm w}^*\notin I_{\rm s}(W_{\rm w}^*).
$$
Theorem H2 supplies a strict positive-grounded two-site counterexample for each prescribed positive amplitude pair. Thus assertion 3 implies assertion 2 and the strict failure statement follows. $\square$

#### L.5. Finite algebraic test and the exact nonweak clock threshold

Write
$$
\Gamma=r_{\rm w}^*>0,\qquad W=W_{\rm w}^*>0,
\qquad a=2-\rho_{\rm s}\ge1,\quad c=1-\rho_{\rm s}\ge0.
$$
Condition (L.6) is equivalent to nonnegativity on $x>0$ of
$$
F_{\rm s}(x)=
\Gamma R_{\rm s}^2(x^4+ax^3+cx^2)
-\rho_{\rm s}R_{\rm s}Wx+\Gamma W.
\tag{L.32}
$$
This quartic is strictly convex on the positive half-axis:
$$
F_{\rm s}''(x)=
\Gamma R_{\rm s}^2(12x^2+6ax+2c)>0.
$$
Its derivative is negative at zero and tends to infinity. Its unique positive minimizer $\xi$ is therefore characterized by the cubic equation
$$
\Gamma R_{\rm s}^2
(4\xi^3+3a\xi^2+2c\xi)
=\rho_{\rm s}R_{\rm s}W.
\tag{L.33}
$$
Substitution of this equation gives
$$
F_{\rm s}(\xi)=
\Gamma\left[
W-R_{\rm s}^2\xi^2(3\xi^2+2a\xi+c)
\right].
$$
Thus Theorem L1 has the exact finite algebraic test
$$
\boxed{
W\ge R_{\rm s}^2\xi^2(3\xi^2+2a\xi+c),
\qquad
\xi\text{ is the unique positive root of (L.33)}.
}
\tag{L.34}
$$
Equality is included in the stable side. The specification of one unique algebraic root is part of the criterion; a floating-point root estimate alone is not an exact certificate.

For a clock threshold, define for $0<\rho\le1$
$$
H_\rho(x)=3x^2+2(2-\rho)x+1-\rho,
$$
$$
D_\rho(x)=4x^2+3(2-\rho)x+2(1-\rho),
\qquad
T_\rho(x)=\frac{\rho\sqrt{H_\rho(x)}}{D_\rho(x)}.
\tag{L.35}
$$
The unique contact in (L.24) satisfies
$$
\frac{\sqrt W}{R_{\rm s}}
=x\sqrt{H_{\rho_{\rm s}}(x)},
\qquad
\frac{P_{\rm s}(W)}{\sqrt W}=T_{\rho_{\rm s}}(x).
\tag{L.36}
$$
The first expression is strictly increasing in $x$. The second is strictly decreasing, as the exact derivative identity
$$
\begin{aligned}
H_\rho'D_\rho-2H_\rho D_\rho'
={}&-24x^3-24ax^2\\
&-(6a^2+4c)x-2ac<0
\qquad(x>0)
\end{aligned}
\tag{L.37}
$$
shows, where $a=2-\rho$ and $c=1-\rho$. The endpoint limits are
$$
T_\rho(0+)=m(\rho)=
\begin{cases}
\rho/(2\sqrt{1-\rho}),&0<\rho<1,\\
+\infty,&\rho=1,
\end{cases}
\qquad
T_\rho(\infty)=0.
\tag{L.38}
$$

**Theorem L5 (sharp nonweak clock threshold).** Fix the weak material and write $\omega_{\rm w}^*=\sqrt{W_{\rm w}^*}$.

If $m(\rho_{\rm s})\le t_{\rm w}$, every $R_{\rm s}>0$ satisfies the equivalent conditions of Theorem L1.

If $m(\rho_{\rm s})>t_{\rm w}$, there is a unique $x^\dagger>0$ satisfying
$$
\rho_{\rm s}^2H_{\rho_{\rm s}}(x^\dagger)
=t_{\rm w}^2D_{\rho_{\rm s}}(x^\dagger)^2.
\tag{L.39}
$$
In that case the equivalent conditions of Theorem L1 hold exactly when
$$
\boxed{
R_{\rm s}\le R_{\rm s}^{\max}
:=
\frac{\omega_{\rm w}^*}
{x^\dagger\sqrt{H_{\rho_{\rm s}}(x^\dagger)}}.
}
\tag{L.40}
$$
Equality is stable under the strict budget hypothesis. Every larger clock admits the strict physical failure of H2 for every prescribed positive amplitude pair.

**Proof.** The function $T_{\rho_{\rm s}}$ decreases strictly between the limits in (L.38). If its upper limit is at most $t_{\rm w}$, every positive contact passes (L.6). Otherwise there is exactly one positive solution of $T_{\rho_{\rm s}}=t_{\rm w}$. Both sides are positive, so squaring this equation gives (L.39) without a sign ambiguity. Its unique positive solution is the specified $x^\dagger$; any formal root at zero when $\rho_{\rm s}=1$ is outside the domain.

At the fixed frequency $\omega_{\rm w}^*$, (L.36) shows that increasing $R_{\rm s}$ decreases the contact $x$. Thus
$$
P_{\rm s}(W_{\rm w}^*)/\omega_{\rm w}^*
\le t_{\rm w}
\iff x\ge x^\dagger
\iff R_{\rm s}\le R_{\rm s}^{\max}.
$$
Theorem L1 gives the stability and strict failure conclusions, including the equality case. $\square$

Dividing (L.40) by $R_{\rm w}$ gives a threshold for the clock ratio; the numerator becomes $h_{\rm w}^{3/2}\sqrt{1+h_{\rm w}}$. The branch $m(\rho_{\rm s})\le t_{\rm w}$ agrees with the all-clock mixed-material threshold of Part J, while (L.40) resolves the remaining fixed-clock cases.

#### L.6. Any finite number of sites with a common weak ratio

**Theorem L6 (pairwise completeness for a common weak ratio).** Fix a finite positive list $(A_i,R_i,\rho_i)$. Suppose every weak site has one common ratio $\rho_{\rm w}>1$. Their clocks may differ, and the list may contain any number of nonweak sites with $0<\rho_j\le1$. Then the following are equivalent:

1. $\mathcal C_{\{1,\ldots,n\}}$ holds.
2. $\mathcal C_{\{i,j\}}$ holds for every two-site sublist.
3. For every weak site $i$ and nonweak site $j$,
   $$
   P_j(W_i^*)\le r_i^*.
   \tag{L.41}
   $$
4. Every such pair passes the cubic-root test (L.34), equivalently the clock threshold in Theorem L5.

All direct coefficients retain their prescribed values. If the list has no weak site, the tests are empty and the whole list is stable. In particular, the theorem applies without an additional material restriction whenever there is at most one weak site.

**Proof.** Assertion 2 implies assertion 3 by the contrapositive of H2. Assertions 3 and 4 are equivalent by L.5.

Assume assertion 3 and fix $W>0$. Every weak–nonweak interval pair intersects by Theorem L1. Every pair of nonweak intervals intersects because both are half-lines unbounded to the right. Every pair of weak intervals intersects because both contain the common value $t(\rho_{\rm w})\sqrt W$.

A finite family of real closed intervals with pairwise nonempty intersections has a nonempty common intersection: its largest lower endpoint does not exceed its smallest upper endpoint. The common-multiplier sufficiency theorem in E.2 now gives assertion 1.

Finally, failure of a two-site property can be appended to stable individually grounded sites by a block-diagonal assembly. This preserves the fixed material list, positive grounding and strict budget domination, while preserving the non-Hurwitz realization. Therefore assertion 1 implies assertion 2. If connectedness is imposed in addition, assertion 3 fails whenever a pair fails; H2 then gives a strictly unstable pair, to which sufficiently small positive connecting springs may be added. $\square$

The theorem concerns all finite positive spectra and all allowed stiffnesses on each sublist. The pairwise hypothesis is therefore stronger than a check at a common selected frequency or at the principal submatrices of a selected network.

#### L.7. Exact fixed-clock certificates at a nonweak ratio of one

Take
$$
(R_{\rm w},\rho_{\rm w})=(1,5),\qquad
h_{\rm w}=2,\quad b_{\rm w}=4,\quad
\Gamma=r_{\rm w}^*=6,\quad W_{\rm w}^*=24.
\tag{L.42}
$$
For the nonweak material $(R_{\rm s},\rho_{\rm s})=(64,1)$, the quartic in (L.32) is $F_{\rm s}(x)=6f(x)$, where
$$
f(x)=4096x^4+4096x^3-256x+24.
$$
It has the exact positivity certificate
$$
\boxed{
19f(x)=
19(8x-1)^2(64x^2+80x)
+(152x-21)^2+15>0
\qquad(x>0).
}
\tag{L.43}
$$
Thus this fixed pair is safe for every prescribed positive amplitude pair, every finite positive spectrum and every physical stiffness strictly above the budgets. Its clocks differ, and it does not satisfy the ordered-material hypothesis of D.3, since
$$
(R_{\rm w}-R_{\rm s})(\rho_{\rm w}-\rho_{\rm s})<0.
$$
The nonweak value $\rho_{\rm s}=1$ also lies outside the mixed all-clock safe class of Part J.

Now change only the nonweak clock to $R_{\rm s}=80$. At the same weak budget frequency, choose its pure mode $x=1/8$. Exact evaluation gives
$$
r_{\rm s}=45/4,\qquad C_{\rm s}=10,\qquad
u_{\rm s}=1280/803,\qquad d_{\rm s}=203/803,
$$
$$
u_{\rm s}-6d_{\rm s}=\frac{62}{803}>0.
\tag{L.44}
$$
Theorem H2 therefore supplies a weak pure mode and a strictly unstable positive-grounded two-site network for every prescribed positive amplitude pair. The unique threshold in Theorem L5 lies strictly between $64$ and $80$. Both inequalities are exact: (L.43) is strict on the entire positive mode axis, and (L.44) is a strict rational violation.

#### L.8. The distinct-weak question resolved in Part M

Theorem L1 resolves the weak–nonweak case of the budget-frequency reduction. The distinct-weak case requires an additional curvature comparison, supplied in Part M, which proves the implication
$$
\begin{gathered}
I_i(W)\cap I_j(W)=\varnothing
\quad\hbox{for some }W>0\\
\Longrightarrow\
r_i^*\notin I_j(W_i^*)
\quad\hbox{or}\quad
r_j^*\notin I_i(W_j^*)
\end{gathered}
\tag{L.45}
$$
for $\rho_i,\rho_j>1$ with $\rho_i\ne\rho_j$.

Lemma L2 controls the contact branches globally. If $P_i>Q_j$, the common-ratio certificates require $t_i>t_j$. Between the two budget frequencies, however, the relevant endpoints can lie on the same low branch or the same high branch. The strict slope separation used for a nonweak endpoint is then unavailable, and the two weak slopes can agree. No comparison at such an equal-slope contact is assumed here.

This part alone does not establish general fixed-clock pairwise completeness for distinct weak ratios. Part M supplies the missing curvature comparison and global clock-boundary argument, proving that completeness for arbitrary finite lists. All stability claims concern individual finite realizations; no uniform decay gap over unbounded spectra or clocks is asserted.

#### L.9. Algebraic appendix: complete coverage of the weak-material contacts

This appendix derives the contact coordinates and slopes used in L.3 directly from the RRF law. In particular, the two signed square-root branches cover every actual positive contact relevant to that argument.

Normalize a contact frequency to $W=1$ and write $\gamma=t>1$. The normalized physical quantities are still denoted by $R,b,r,C$; thus the physical values of $R,b,r,\gamma$ have been divided by the original $\sqrt W$. For a weak material,
$$
r=Rx(1+x),\qquad C=(1+2h)Rx,\qquad b=Rh^2,
\qquad R,h,x>0.
\tag{L.A1}
$$
At a contact,
$$
(b+t)(1+r^2)=C(1+tr),\qquad
2r(b+t)=C'(1+tr)+tC.
\tag{L.A2}
$$
Introduce
$$
\mathcal A=1+r^2,\qquad \mathcal D=1+tr,
\qquad N=tr^2+2r-t,
$$
$$
M=1-r^2+2tr,\qquad
J=tr^3+3r^2-3tr-1,\qquad
\mathcal H=1+3r^2+2tr^3.
\tag{L.A3}
$$
The elasticity of the RRF curve is
$$
\theta=\frac{rC'}{C}
=\frac{1+x}{1+2x}\in(1/2,1).
$$
Eliminating $b+t$ from (L.A2) gives
$$
\theta=\frac{rN}{\mathcal A\mathcal D},
\qquad
M=\mathcal A\mathcal D-rN,\quad
J=2rN-\mathcal A\mathcal D,\quad
\mathcal H=\mathcal A\mathcal D+rN.
\tag{L.A4}
$$
Hence $M,J,N$ are positive. Solving for the actual mode and clock yields
$$
x=\frac{1-\theta}{2\theta-1}=\frac MJ,
\qquad
R=\frac{J^2}{MN}.
\tag{L.A5}
$$
Define
$$
e=\frac{1-\theta}{1+\theta}
=\frac M{\mathcal H}
=\frac{x}{2+3x}\in(0,1/3),
\qquad
\nu=1-e,\qquad\mu=1-3e.
$$
The identities
$$
\nu=\frac{2rN}{\mathcal H},
\qquad
\mu=\frac{2J}{\mathcal H},
\qquad
\mathcal H-r^2M=\mathcal A^2
\tag{L.A6}
$$
give
$$
er^2<1,\qquad
x=\frac{2e}{\mu},\qquad
R=\frac{r\mu^2}{2e\nu},
$$
$$
t=\frac{(1+3e)r^2-\nu}{2r(1-er^2)}.
\tag{L.A7}
$$

It remains to recover the positive weak parameter $h$. Substituting $Rx=r\mu/\nu$ and $R=r\mu^2/(2e\nu)$ into the first contact equation gives the quadratic
$$
r\mu^2\mathcal A\,h^2
-4er\mu\mathcal D\,h
+2e\nu t\mathcal A-2er\mu\mathcal D=0.
\tag{L.A8}
$$
Its two roots are exactly
$$
h_\alpha=
\frac{\alpha(\nu+2\alpha r)}
{r(1+\alpha r)\mu},
\qquad
\alpha\in\{+\sqrt e,-\sqrt e\}.
\tag{L.A9}
$$
Indeed, using (L.A7) and
$$
\frac{1+e}{1-er^2}=\frac{2\mathcal D}{\mathcal A},
$$
their sum and product are
$$
h_{+\sqrt e}+h_{-\sqrt e}
=\frac{4e\mathcal D}{\mu\mathcal A},
\qquad
h_{+\sqrt e}h_{-\sqrt e}
=\frac{2e(\nu t\mathcal A-r\mu\mathcal D)}
{r\mu^2\mathcal A},
$$
which are precisely the coefficients of (L.A8) after division by its leading coefficient.
The leading quadratic coefficient is positive. Thus every actual $h>0$ in a contact must equal one of the two values in (L.A9), including a repeated-root contact.

Set $z=\alpha r$. We have $|z|<1$, so the denominator in (L.A9) is positive. Positivity of $h$ is exactly
$$
\alpha(\nu+2z)>0.
\tag{L.A10}
$$
For $\alpha>0$, this condition holds automatically and $z>0$. For $\alpha<0$, it requires
$$
z<-\nu/2<-1/3.
$$
This proves coverage of the high and low branches without assuming their existence from a continuation argument. The two choices can represent the same material at a repeated root; that redundancy does not omit an actual contact.

The recovered quantities are
$$
R=\frac{r\mu^2}{2e\nu},\qquad
x=\frac{2e}{\mu},\qquad
h=\frac{\alpha(\nu+2z)}{r(1+z)\mu},
\qquad \rho=1+2h,
$$
$$
b=\frac{(\nu+2z)^2}{2r\nu(1+z)^2}.
\tag{L.A11}
$$
Conversely, suppose $r>0$, $0<e<1/3$, $\alpha=\pm\sqrt e$, $|z|<1$, (L.A10) holds, and the value of $t$ in (L.A7) exceeds one. Equations (L.A11) give positive physical parameters and directly satisfy both contact equations (L.A2). The strict convexity in (L.8) then makes this contact a global all-mode multiplier contact. Thus the algebraic description is also sufficient on its stated domain.

Direct substitution gives
$$
d=
\frac{(\nu-2z^2)(1-z)}
{\nu(1+z)(1+r^2)},
\qquad
r-t=
\frac{(1+r^2)(\nu-2z^2)}
{2r(1-z^2)},
$$
$$
\frac hx-1=\frac{\nu-2z^2}{2z(1+z)}.
\tag{L.A12}
$$
All denominators in the first two expressions are positive. At a nonbudget contact, $d>0$ identifies a lower endpoint $P$, since reducing $\gamma$ immediately violates the constraint at that mode; $d<0$ identifies an upper endpoint $Q$, since increasing $\gamma$ does so. This proves (L.17), and also shows that the signs of $d$ and $r-t$ agree. A zero value in (L.A12) gives $r=t$ and $x=h$, hence the budget contact.

Finally hold the physical material fixed and differentiate its endpoint with respect to the normalized $W$. Since $F_r=0$ at contact,
$$
k=\gamma'(1)=-\frac{F_W}{F_\gamma}
=\frac{C-b-t}{1+r^2-Cr}.
\tag{L.A13}
$$
This formula is used only away from a budget contact, where its denominator is nonzero. Substituting (L.A11) and cancelling the common nonzero factor $\nu-2z^2$ yields
$$
k=\frac{\rho r\mu}{2(1-z)^2}>0,
$$
$$
k-\frac t2=
\frac{\nu(1+r^2)(1+3z)}
{4r(1-z^2)(1-z)}.
\tag{L.A14}
$$
The sign classification in (L.18) follows from (L.A10). Combining (L.A7) and (L.A14), and setting $z=-w$ on the low branch, gives exactly (L.20).

For completeness, under an original contact frequency $W_0>0$, define the normalized endpoint by $\widetilde\gamma(v)=\gamma(W_0v)/\sqrt{W_0}$. Then
$$
\widetilde\gamma'(1)=\sqrt{W_0}\,\gamma'(W_0),
\qquad
\frac{2\widetilde\gamma'(1)}{\widetilde\gamma(1)}
=\frac{2W_0\gamma'(W_0)}{\gamma(W_0)}.
$$
Thus the slope used throughout L.3–L.4 is invariant under the normalization. The branch formulas have finite one-sided limits at budget contacts, but neither the appendix nor the proof of Theorem L1 assumes differentiability of the full endpoint across that junction.

### Reading guide to Parts I–J and the foundational results

The dynamic question addressed in Part I concerns a prescribed family of dynamical responses and its finite probability mixtures. A geometric separation at one frequency must be realized by one real finite stable plant while every member of the original pure family remains stable at every frequency. Part I states explicit hypotheses under which this realization is possible. Its resonant application is not a positive first-order spectral representation: underdamped members have complex poles, and overdamped partial fractions need not have positive coefficients.

The following Part I gives the Jordan-family theory and its exact resonant classification. Part J gives the physical all-clock classification. Parts G and H state the first-order and fixed-clock two-site results used for comparison and for the mechanical realization chain. The longer model derivations, related background and exact certificates are retained afterwards in Parts A–F. Their established results remain in force, and their theorem labels and equation tags are retained.

Zero exclusion and boundary winding are classical [3]. Analytic avoidance, conformal interpolation and stable rational approximation are also established methods [10]–[12]. Converse IQC theory [14] constructs destabilizing systems from failure of complementary quadratic constraints, including frequency-weighted settings; converse negative-imaginary theory [15] treats NI/SNI uncertainty classes with specified gain restrictions. These works preclude claiming stable dynamical converse constructions as a new general idea. I1 addresses a different quantified relation: a fixed Jordan-parameterized pure family versus its own finite constant-weight mixtures. Its hypotheses and actual-family stability obligation must be checked independently.

Recent IQC/SRG converse results [16] formulate region-based necessity with explicit realizability assumptions and establish additional disk-family cases. The present theorem neither resolves general SRG realizability nor substitutes geometric convexity for those papers' assumptions. It proves a family-specific equivalence and verifies its analytic hypotheses for relaxation and resonant kernels. The symmetric-SRG work [17] likewise distinguishes matrix equivalences from its stated sufficient dynamical extension. The targeted comparison found no inspected theorem that directly supplies I1 or the full I4 damping window under the present quantifiers; this is not an exhaustive priority claim.

The physical contribution of Part J is a complete property under the explicit universal clock quantifier. Prior two-response separation [8,9] and the fixed-amplitude realization of H2 supply tools; the new step in J is the exact intersection over all clocks and its resulting material-ratio classification. Recent two-degree-of-freedom fault analysis [18] studies concrete weak/strong stability boundaries. J instead imposes all clocks, all finite spectra, all positive-grounded networks and prescribed $A$. Theorem J1 does not infer nonlinear earthquake behavior or by itself solve the fixed-clock arbitrary-network classification; Part M supplies the latter classification.

### Part I. Universal convexification of Jordan response families and exact damping windows for resonant modes

#### I.1. Scope and a common realization principle

Parts A and G concern first-order relaxation kernels. We now allow stable resonant kernels and first isolate the analytic ingredients of the realization argument. The uncertainty remains a finite positive probability mixture. Stability always means internal Hurwitz stability of the specified finite-dimensional realization; it is not a uniform decay claim over an infinite parameter family.

The boundary and zero-exclusion argument belongs to the classical framework of [3]. Conformal avoidance, interpolation, and stable rational approximation belong to the framework of [10]--[12]. The statements below specify additional hypotheses under which a failure of convexity can be converted into a real finite-dimensional counterexample for an entire pure family. The subsequent oscillator calculation verifies those hypotheses and gives an explicit local classification. A comprehensive priority comparison for this abstract formulation and the oscillator classification has not been completed.

Fix a family of scalar, real, strictly proper rational transfer functions $h_x(s)$. Each comes with a specified finite Hurwitz realization. Two parameter conventions are permitted.

1. **Compact-circle family.** The parameter space $X$ is a topological circle, every point is an admissible pure mode, and $h_x(s)$ is jointly continuous in $x$ and $s$ on $X$ times every compact subset of the closed right half-plane.
2. **Open family completed at zero.** The parameter space is $X=(0,\infty)$. Its two ends are joined to a single point $\infty_X$, and the resulting space $\widehat X$ is a circle. On every compact subset of $\{\Re s\ge0\}\setminus\{0\}$, the functions extend jointly continuously to $\widehat X$, with
   $$
   h_{\infty_X}(s)=0. \tag{I.1}
   $$
   Equivalently, both parameter-end limits are zero locally uniformly in that region. The added point is not an admissible pure mode.

The following conditions are imposed in either convention.

- For every $\omega>0$, the completed map
  $$
  x\longmapsto h_x(i\omega)
  $$
  is one-to-one on its parameter circle. Its image $\Gamma_\omega$ is therefore a Jordan curve. Write $D_\omega$ for the curve together with its bounded complementary component.
- For every fixed $\omega>0$,
  $$
  \sup_{x\in X}|h_x(\sigma+i\omega)|\longrightarrow0
  \quad\text{as }\sigma\longrightarrow\infty. \tag{I.2}
  $$
- The actual zero-frequency image $\{h_x(0):x\in X\}$ is an interval in $\mathbb R$. Continuity of the real-valued zero-frequency map on the connected actual parameter space is sufficient.
- There is a stable proper real rational function $W$ such that
  $$
  W(i\omega)\ne0\quad(\omega>0),\qquad
  M:=\sup_{\Re s\ge0,\ x\in X}|W(s)h_x(s)|<\infty. \tag{I.3}
  $$
  A different such weight for each candidate failing frequency would also suffice for the converse.

A finite mixture has the specified parallel realization
$$
h_\mu(s)=\sum_{j=1}^{m}p_jh_{x_j}(s),\qquad
p_j>0,\qquad\sum_{j=1}^{m}p_j=1. \tag{I.4}
$$
Any zero weights used during a homotopy leave the corresponding finite Hurwitz modes as decoupled states.

**Theorem I1 (universal convexification).** Under these assumptions, the following are equivalent.

(a) For every proper real rational transfer function $P$ with a specified Hurwitz realization, internal Hurwitz stability of the positive-feedback interconnection $1-Ph_x$ for every actual pure parameter $x$ implies internal Hurwitz stability of $1-Ph_\mu$ for every finite mixture (I.4).

(b) The set $D_\omega$ is convex for every $\omega>0$.

If (b) fails, there are two actual pure modes, positive weights, and a strictly proper real rational $P$ with a specified finite Hurwitz realization such that every pure interconnection is internally Hurwitz but the selected two-mode mixture has a strictly right-half-plane eigenvalue. At a smooth negative-curvature failure, the two weights can both be $1/2$.

No Jordan hypothesis is required for the shifted curves $x\mapsto h_x(\sigma+i\omega)$ with $\sigma>0$. Their continuity, the pure zero exclusion, and (I.2) are enough.

##### Proof of sufficiency

Fix $P$ as in (a) and suppose all actual pure interconnections are internally Hurwitz. Since both component realizations are Hurwitz and the memory is strictly proper, this implies
$$
1-P(s)h_x(s)\ne0\qquad(\Re s\ge0,\ x\in X). \tag{I.5}
$$
The finite-state determinant identity justifying this use of the return difference is discussed below.

Fix $\omega>0$. For $\sigma>0$, let
$$
L_\sigma(x)=1-P(\sigma+i\omega)h_x(\sigma+i\omega).
$$
This is a continuous nonzero loop on the completed parameter circle. In the open-family convention its value at the added point is $1$, so no omitted pure parameter is used in asserting nonvanishing. By (I.2) and properness of $P$, the loop tends uniformly to the constant $1$ as $\sigma\to\infty$. Homotopy invariance therefore gives
$$
\operatorname{wind}(L_\sigma,0)=0\qquad(\sigma>0). \tag{I.6}
$$

Suppose a mixture has a zero at $i\omega$. Then $P(i\omega)\ne0$ and
$$
z_0:=1/P(i\omega)=h_\mu(i\omega)\in
\operatorname{conv}\Gamma_\omega=D_\omega.
$$
If $z_0$ is on the boundary, it is an actual pure value, except possibly the added value $0$ in the open-family convention. The latter is impossible because $1/P(i\omega)\ne0$. An actual boundary value contradicts (I.5).

If $z_0$ is in the interior, the Jordan loop
$1-P(i\omega)\Gamma_\omega$ has winding number $1$ or $-1$ about zero. The joint continuity assumption gives uniform convergence of $L_\sigma$ to that nonzero boundary loop as $\sigma\downarrow0$. Its nonzero winding number consequently persists for all sufficiently small positive $\sigma$, contradicting (I.6).

At zero frequency, $h_\mu(0)$ lies between finitely many actual pure values. The interval hypothesis supplies an actual pure parameter with exactly the same value. A mixture zero at $s=0$ would therefore be a pure zero.

To finish, keep the mixture's finite support and move its weights continuously from one pure vertex to the desired probability vector. The full state matrix is continuous along this path and has fixed finite size; the unused modes at the vertex are stable decoupled states. No eigenvalue can cross the imaginary axis, and none can escape to infinity along a continuous finite matrix path. The endpoint is internally Hurwitz.

##### A planar avoidance lemma

Let $\Gamma$ be a Jordan curve, let $D$ be its closed bounded side, and let
$w\notin D$, $w\ne0$. Put
$$
\mathcal F=\{1/z:z\in\Gamma,\ z\ne0\}.
$$
Then $0$ and $1/w$ lie in one component of
$\mathbb C\setminus\mathcal F$.

Indeed, the exterior of $\Gamma$ on the Riemann sphere contains $w$ and infinity. A path joining them can be chosen to avoid the finite point $0$ when necessary. Inversion takes that path to a finite path from $1/w$ to $0$ disjoint from $\mathcal F$. The set $\mathcal F$ is closed in the finite plane: when $\Gamma$ passes through zero, its reciprocal tends to infinity there.

A simple polygonal subarc of this path has a bounded simply connected neighborhood $U$ whose closure stays in the same complementary component and which contains both endpoints. For completeness, choose a non-self-intersecting polygonal arc in the open component, use its positive distance from the closed forbidden set, and take sufficiently thin strips and endpoint disks. The widths can be chosen so that nonadjacent strips are disjoint; rounding their finitely many corners produces a Jordan neighborhood. Thus
$$
0,\ 1/w\in U,\qquad \overline U\cap\mathcal F=\varnothing. \tag{I.7}
$$
The entire complementary component need not itself be simply connected in the finite plane.

##### Proof of the converse: finite rational avoidance

Suppose $D_\omega$ is not convex. A line segment between points of $D_\omega$ then contains a nonempty open gap outside $D_\omega$. The endpoints of a bounded component of that gap are boundary points. They provide a two-point positive combination
$$
w=(1-t)h_{x_1}(i\omega)+t h_{x_2}(i\omega)
\notin D_\omega,\qquad 0<t<1,\quad w\ne0. \tag{I.8}
$$
If a boundary point is the omitted zero endpoint of an open family, approximate it by actual pure values; the strict exterior condition persists. A nonzero exterior combination can be chosen because the exterior gap is open.

Use (I.7) and a Riemann map $\phi:\mathbb D\to U$, normalized by
$\phi(0)=0$. A rotation of its argument ensures
$$
\phi(t_0)=1/w,\qquad 0<t_0<1.
$$
Choose $t_0<q<1$. Let $p_N$ be a Taylor polynomial of $\phi$ about zero and set
$$
\widetilde p_N(\zeta)=p_N(\zeta)+
\frac{1/w-p_N(t_0)}{t_0}\,\zeta. \tag{I.9}
$$
Taylor convergence on a slightly larger closed disk implies uniform convergence of both the values on $|\zeta|\le q$ and the derivatives near $t_0$. Hence, for all sufficiently large $N$,
$$
\begin{gathered}
\widetilde p_N(0)=0,\qquad
\widetilde p_N(t_0)=1/w,\qquad
\widetilde p_N'(t_0)\ne0,\\
\widetilde p_N(\{|\zeta|\le q\})\cap\mathcal F=\varnothing.
\end{gathered}
$$
Define
$$
Q(z)=\widetilde p_N\!\left(\frac q{1+z}\right),\qquad
z_0=q/t_0-1>0. \tag{I.10}
$$
The function $Q$ is rational and strictly proper, with its only possible pole at $-1$. It satisfies
$$
Q(z_0)=1/w,\qquad Q'(z_0)\ne0.
$$
Its closed right-half-plane image, including the value at infinity, is compact and avoids $\mathcal F$. The completed pure curve is also compact. Therefore
$$
|1-Q(z)h_x(i\omega)|\ge\eta>0
\quad(\Re z\ge0,\ x\in\widehat X). \tag{I.11}
$$

##### Realification and control of the moving response family

Let $Q^\#(z)=\overline{Q(\bar z)}$, let $c=W(i\omega)\ne0$, and define
$$
P_\varepsilon(s)=W(s)
\left\{
\frac{Q((s-i\omega)/\varepsilon)}c+
\frac{Q^\#((s+i\omega)/\varepsilon)}{\bar c}
\right\}. \tag{I.12}
$$
This function has real coefficients and is strictly proper. All its poles are poles of $W$ or points $-\varepsilon\pm i\omega$. A common real Hurwitz denominator is obtained by multiplying the denominator of $W$ by
$$
\bigl((s+\varepsilon)^2+\omega^2\bigr)^N.
$$
A real companion realization with this denominator is a specified finite Hurwitz realization; cancellations do not require discarding hidden states.

Let $B_Q=\sup_{\Re z\ge0}|Q(z)|<\infty$. Strict properness also gives a finite constant $K_Q$ with
$$
|Q(z)|\le K_Q/(1+|z|)\qquad(\Re z\ge0).
$$
Choose $0<\delta<\omega/2$. Outside the two disks
$|s-i\omega|<\delta$ and $|s+i\omega|<\delta$, (I.3) yields
$$
|P_\varepsilon(s)h_x(s)|
\le \frac{2MK_Q\varepsilon}{|c|\delta}
\quad(\Re s\ge0). \tag{I.13}
$$
This is less than $1/2$ once $\varepsilon$ is small enough.

In the positive-frequency disk, uniform continuity and continuity of $W$ give
$$
e(\delta):=
\sup_{\substack{\Re s\ge0,\ |s-i\omega|\le\delta\\x\in X}}
\left|\frac{W(s)}c h_x(s)-h_x(i\omega)\right|
\longrightarrow0
\quad(\delta\downarrow0). \tag{I.14}
$$
The difference between the main band of
$P_\varepsilon h_x$ and
$Q((s-i\omega)/\varepsilon)h_x(i\omega)$ is at most
$B_Q e(\delta)$. The opposite band is at most
$$
\frac{MK_Q\varepsilon}{|c|(2\omega-\delta)}. \tag{I.15}
$$
First choose $\delta$ so that $B_Qe(\delta)<\eta/4$, then choose $\varepsilon$ so that (I.13) is less than $1/2$ and (I.15) is less than $\eta/4$. Equation (I.11) excludes pure zeros in the positive-frequency disk. Real coefficients give the conjugate exclusion in the other disk. Thus all pure return differences have no zero in the entire closed right half-plane.

For the fixed mixture (I.8), uniformly on compact subsets of $\Re z>0$,
$$
1-P_\varepsilon(i\omega+\varepsilon z)
h_\mu(i\omega+\varepsilon z)
\longrightarrow1-wQ(z). \tag{I.16}
$$
The limiting function has a simple zero at $z_0>0$. Choose a small closed circle about $z_0$ inside $\Re z>0$ containing no other zero. Rouché's theorem produces an actual zero inside that circle for all sufficiently small $\varepsilon$. Its image
$s=i\omega+\varepsilon z$ has strictly positive real part.

##### Internal-state conclusion

For any specified Hurwitz realizations of $P$ and a finite mixture, the memory has no direct feedthrough. The interconnection is therefore well posed, and its characteristic determinant is the product of the component characteristic determinants and the scalar return difference. This follows from the block determinant identity first away from the component poles and then as an identity of rational functions and polynomials.

All component poles lie strictly in the left half-plane. Consequently, pure return-difference zero exclusion on the closed right half-plane is exactly the required pure internal stability, and the mixed right-half-plane zero in (I.16) is a genuine internal eigenvalue. This completes the proof of Theorem I1.

#### I.2. Several independent channels and the omitted-endpoint distinction

The preceding theorem has a direct multichannel form, but an omitted endpoint needs additional care. Suppose a finite stable proper real rational plant is interconnected with finitely many independent strictly proper uncertainty channels of the preceding types. Assume every completely pure tuple is internally Hurwitz.

For a compact-circle family, all boundary values are actual tested pure values. For an open family completed at zero, impose in addition
$$
0\notin
\left\{\sum_{j=1}^m p_jh_{x_j}(i\omega):
p_j>0,\ \sum_jp_j=1,\ x_j\in X\right\}
\quad(\omega>0). \tag{I.17}
$$
A supporting line through zero that puts all actual pure values strictly on one side is sufficient.

**Corollary I2.** If every $D_\omega$ for every channel is convex, then every finite mixed tuple is internally Hurwitz. Conversely, if a channel fails the convexity condition, a scalar counterexample from Theorem I1 can be embedded diagonally to disprove a universal multichannel implication.

To prove sufficiency, fill one channel at a time. Keep all other finite realizations fixed and write the return determinant as
$$
g_x(s)=\alpha(s)+\beta(s)h_x(s). \tag{I.18}
$$
Affineness follows by expanding the determinant in the column belonging to that diagonal uncertainty. The rational functions $\alpha,\beta$ have only the fixed component poles in the left half-plane,
$$
\alpha(s)\to1,\qquad \beta(s)=O(1)
\quad(s\to\infty,\ \Re s\ge0),
$$
because the other uncertainty channels are strictly proper and the plant is proper.

For a compact-circle family, $g_x(\sigma+i\omega)$ is a nonzero closed loop for every $\sigma>0$, directly from the pure stability hypothesis. For an open family, the added endpoint has value $\alpha(s)$. This value cannot vanish in the open right half-plane. Otherwise the locally uniform convergence
$g_x\to\alpha$ at a parameter end, together with $\alpha\not\equiv0$, would produce a pure right-half-plane zero by Rouché's theorem. The latter nonidentity follows from $\alpha(\infty)=1$.

In either convention the unnormalized loop $g_x(\sigma+i\omega)$ has zero winding number: it is nonzero, and by (I.2) it converges uniformly to $1$ as $\sigma\to\infty$. At $s=i\omega$, a mixed zero with $\beta\ne0$ would place $-\alpha/\beta$ in $D_\omega$. An actual boundary point contradicts pure stability, and an interior point gives a nonzero winding number for the nearby shifted loop. In the open-family convention the only extra boundary possibility is
$\alpha(i\omega)=0$ and mixed value zero, which (I.17) excludes. If $\beta=0$, a mixed zero would already be a pure zero. At zero frequency, the interval argument from Theorem I1 applies to (I.18).

A finite-support weight homotopy now preserves internal stability in the channel being filled. Induction over the channels proves the corollary. This proof does not assume that deleting a channel leaves an internally Hurwitz system. It also explains why (I.17) must not be silently dropped for a general open Jordan family: zero may be a missing point in the middle of a straight boundary segment and may then be a convex combination of actual boundary values.

#### I.3. Resonant kernels satisfy the analytic hypotheses

Fix $\zeta>0$ and a function
$$
a\in C^2(0,\infty),\qquad
a(r)>0,\qquad
a(0+)=0,\qquad
a(r)/r^2\longrightarrow0\quad(r\to\infty).
\tag{I.19}
$$
Consider
$$
h_r(s)=\frac{a(r)}{s^2+2\zeta rs+r^2},\qquad r>0. \tag{I.20}
$$
Its two poles are strictly in the left half-plane for every $r>0$. The specified two-state companion realization, or any larger specified Hurwitz realization of the same transfer, is admissible.

Let $s=\sigma+i\omega$ with $\sigma\ge0$ and $\omega>0$, and put
$D_r(s)=s^2+2\zeta rs+r^2$. Direct differentiation gives
$$
\frac{\partial}{\partial r}\arg D_r(s)
=
-\frac{2\omega\{\zeta r^2+2r\sigma+\zeta|s|^2\}}
{|D_r(s)|^2}<0. \tag{I.21}
$$
At a nonzero imaginary frequency the argument of $h_r(i\omega)$ therefore increases strictly from $-\pi$ to $0$. The endpoint conditions in (I.19) make both ends tend to zero. Strictly monotone argument rules out any repeated nonzero value, so the completed curve is Jordan. Furthermore,
$$
\Im h_r(i\omega)<0\qquad(r,\omega>0). \tag{I.22}
$$
Thus (I.17) holds for every finite positive mixture.

Here is the uniform estimate needed for the realization direction. With
$t=|s|$ and $c_\zeta=\min(1,\zeta)>0$,
$$
\begin{aligned}
|D_r(s)|^2
={}&(t^2-r^2)^2+4\zeta^2r^2t^2\\
&+4r^2\sigma^2+4\zeta r\sigma(t^2+r^2)\\
\ge{}&c_\zeta^2(t^2+r^2)^2.
\end{aligned} \tag{I.23}
$$
For any $d>0$, use the stable proper real weight
$$
W_d(s)=\frac{s^2}{(s+d)^2}.
$$
Since $|s+d|^2\ge t^2+d^2$,
$$
\begin{aligned}
|W_d(s)h_r(s)|
&\le\frac{a(r)}{c_\zeta}
\frac{t^2}{(t^2+d^2)(t^2+r^2)}\\
&\le\frac{a(r)}{c_\zeta(d+r)^2}.
\end{aligned} \tag{I.24}
$$
The last rational function of $t^2$ attains its maximum at $t^2=dr$; alternatively, the inequality follows after subtraction from
$(t^2-dr)^2\ge0$. The right-hand side has a finite supremum over $r$, because it tends to zero at both parameter ends.

This estimate permits $a(r)/r^2$ to be unbounded as $r\downarrow0$. No finite zero-frequency gain bound is being added.

For clarity, the remaining uniform assumptions can be checked without differentiating $a$. On every compact set of $s\ne0$ in the closed right half-plane, (I.23) makes the two parameter-end limits uniform. On compact parameter intervals, ordinary continuity suffices. These observations give joint continuity on the completed parameter circle and local uniform continuity near each $i\omega$.

Also, for large $t$,
$$
\sup_r |h_r(s)|
\le c_\zeta^{-1}\sup_r\frac{a(r)}{t^2+r^2}\longrightarrow0.
$$
To see this, first choose a large $R$ so that $a(r)/r^2$ is small for $r\ge R$, then use boundedness of $a$ on $0<r\le R$ and let $t\to\infty$. This verifies (I.2). Finally,
$$
h_r(0)=a(r)/r^2
$$
is a continuous positive real function, so its actual image is an interval.

#### I.4. Exact local amplitude-law classification

For a fixed $r>0$ write
$$
E=\frac{ra'(r)}{a(r)},\qquad
F=\frac{r^2a''(r)}{a(r)},\qquad
\beta=E-1,\qquad
T=2E^2-2E-F,\qquad z=\zeta^2.
$$
Define
$$
\Pi_r(y)=c_0+c_1y+c_2y^2+c_3y^3, \tag{I.25}
$$
where
$$
\begin{aligned}
c_0&=T-4\beta+2=2E^2-6E+6-F,\\
c_1&=(4z-1)T-6\beta+6,\\
c_2&=(4z-1)T+8\beta(1-z)+6,\\
c_3&=T+2\beta+2=2E^2-F.
\end{aligned} \tag{I.26}
$$

**Theorem I3 (resonant amplitude laws).** Under (I.19), universal pure-mode completeness for (I.20), over all specified internally Hurwitz proper real rational scalar plants, holds if and only if
$$
\Pi_r(y)\ge0\qquad\text{for every }r>0,\ y>0. \tag{I.27}
$$
The same criterion applies channel by channel in Corollary I2. If it fails, a finite strictly proper real rational Hurwitz plant makes every pure oscillator stable while an equal-weight mixture of two positive finite oscillator rates has a strictly right-half-plane internal root.

##### Curvature calculation

Fix $\omega>0$, let $\gamma(r)=h_r(i\omega)$ and $y=\omega^2/r^2$. One obtains
$$
\Im\{\overline{\gamma'(r)}\gamma''(r)\}
=
\frac{2\zeta\omega\,a(r)^2r^4}
{\bigl((r^2-\omega^2)^2+4\zeta^2r^2\omega^2\bigr)^3}
\,\Pi_r(y). \tag{I.28}
$$
All factors outside $\Pi_r$ are strictly positive.

Here is a derivation retaining the intermediate algebra. Set
$$
u=\frac{r^2-\omega^2}{2\zeta r\omega},\qquad
q=\frac{a(r)}{2\zeta r\omega}.
$$
Then $\gamma=q/(u+i)$ and
$$
u'=\frac{r^2+\omega^2}{2\zeta\omega r^2}>0,\qquad
\frac{u''}{u'}=-\frac{2\omega^2}{r(r^2+\omega^2)}.
$$
For a positive function $q(u)$ the imaginary part of
$\overline{\gamma_u}\gamma_{uu}$ is
$$
\frac{(2q_u^2-qq_{uu})(1+u^2)-4uqq_u+2q^2}
{(1+u^2)^3}. \tag{I.29}
$$
Put $B=(a/r)'/(a/r)=\beta/r$ and
$C=(a/r)''/(a/r)=(F-2\beta)/r^2$. The numerator of (I.29), divided by $q^2$ and multiplied by $(u')^2$, is
$$
\left(2B^2-C+B\frac{u''}{u'}\right)(1+u^2)
-4uBu'+2(u')^2.
$$
Multiplying this expression by
$4\zeta^2r^4\omega^2(r^2+\omega^2)$ gives
$$
\begin{aligned}
&\{T(1+y)-2\beta y\}\{(1-y)^2+4zy\}\,r^6\\
&\quad-4\beta(1-y)(1+y)^2r^6
+2(1+y)^3r^6\\
&=r^6\Pi_r(y).
\end{aligned} \tag{I.30}
$$
Since reparameterization multiplies the signed-curvature numerator by
$(u')^3$, substitution yields (I.28).

##### Convexity, including the closing point at zero

It remains to justify that nonnegative curvature on the open arc is sufficient despite the possibly nonsmooth point at zero. By (I.21), the polar angle $\theta(r)$ of $\gamma(r)$ increases strictly from $-\pi$ to $0$. In particular,
$$
\Im\{\gamma'(r)/\gamma(r)\}=\theta'(r)>0,
$$
so the curve is regular. A continuous tangent-angle lift is
$$
\tau(r)=\theta(r)+\arg\{\gamma'(r)/\gamma(r)\}\in(-\pi,\pi).
$$
If (I.28) is nonnegative, then
$\tau'=\Im(\overline{\gamma'}\gamma'')/|\gamma'|^2\ge0$.
The tangent angle has endpoint limits, with
$$
\tau(0+)\in[-\pi,0],\qquad
\tau(\infty)\in[0,\pi].
$$
The remaining turn at the closing point is
$2\pi-(\tau(\infty)-\tau(0+))\ge0$.

For an explicit supporting-line argument, start at any regular point with tangent angle $\tau_0$ and traverse the closed curve once. With the above nonnegative closing turn, its cyclic tangent-angle lift is nondecreasing from $\tau_0$ to $\tau_0+2\pi$. The signed distance from the initial oriented tangent line has derivative proportional to
$\sin(\tau-\tau_0)$ on each regular piece. It is therefore first nondecreasing and then nonincreasing; it starts and ends at zero. It is nonnegative along the entire curve. The same conclusion holds across the closing point by continuity. Thus every regular tangent is a global supporting line. Zero is itself supported by the real axis, since all other points lie strictly below it. The closed Jordan curve is consequently the boundary of its convex hull, and its closed interior is convex.

Conversely, every regular arc on the positively oriented boundary of a convex set has nonnegative signed curvature. Therefore (I.27) is equivalent to convexity at every positive frequency. Theorem I1 and (I.22) now prove the asserted scalar and multichannel implications.

If (I.27) fails, (I.28) is negative at a finite positive $r,\omega$. For all sufficiently small $\varepsilon>0$, the midpoint
$$
\frac12\gamma(r-\varepsilon)+\frac12\gamma(r+\varepsilon)
$$
lies strictly on the exterior side of the local boundary. This follows from its second-order expansion and the strictly negative normal component of $\gamma''$; a tangential displacement of order $\varepsilon^2$ changes the boundary's normal position only at higher order. Both rates are positive and finite. Applying the realization construction to this midpoint gives the equal-weight counterexample.

##### Eliminating the frequency-ratio variable

Condition (I.27) is equivalent to a finite local algebraic test at every $r$. For real coefficients $c_j$, a cubic
$c_0+c_1y+c_2y^2+c_3y^3$ is nonnegative on $[0,\infty)$ precisely as follows.

First require $c_0\ge0$. If $c_3<0$, the condition fails. If $c_3=0$, require
$$
c_2\ge0,\qquad
\left(c_1\ge0\ \text{or}\ c_1^2\le4c_0c_2\right). \tag{I.31}
$$
This includes the linear and constant degeneracies.

If $c_3>0$, set
$$
\Delta=c_2^2-3c_3c_1.
$$
When $\Delta\le0$, the derivative is nonnegative everywhere, so $c_0\ge0$ is sufficient. When $\Delta>0$, its possible positive local minimum is at
$$
y_+=\frac{-c_2+\sqrt\Delta}{3c_3}.
$$
There is no additional condition if $y_+\le0$. Otherwise require
$$
c_0+c_1y_++c_2y_+^2+c_3y_+^3\ge0. \tag{I.32}
$$
The only other possible minimum on $[0,\infty)$ is its endpoint, already checked. If desired, (I.32) has the polynomial form
$$
Q\ge0,\qquad Q^2\ge4\Delta^3,\qquad
Q=2c_2^3-9c_3c_2c_1+27c_3^2c_0. \tag{I.33}
$$
These statements follow by solving the quadratic derivative and evaluating the cubic at its positive local minimum. Nonnegativity on $y>0$ is equivalent to that on $y\ge0$ by continuity. Thus (I.31)--(I.33), with (I.26), are finite checks involving only $a(r),a'(r),a''(r)$ and $\zeta$; no frequency sweep remains in the local law test.

##### Critical damping

At $\zeta=1$,
$$
\Pi_r(y)=(1+y)^2(c_0+c_3y).
$$
Because
$$
c_0=\frac{a(r)}r\left(\frac{r^3}{a(r)}\right)'',
\qquad
c_3=a(r)r^2\left(\frac1{a(r)}\right)'',
$$
Theorem I3 reduces to
$$
\left(\frac1a\right)''\ge0,\qquad
\left(\frac{r^3}{a}\right)''\ge0. \tag{I.34}
$$
This is the exact law for repeated-pole kernels $a(r)/(s+r)^2$, rather than a direct application of the first-order criterion.

#### I.5. Complete damping windows for power-law amplitudes

Let
$$
a(r)=r^\alpha,\qquad 0<\alpha<2,\qquad
\beta=\alpha-1\in(-1,1),\qquad z=\zeta^2.
$$
The amplitude hypotheses (I.19) hold. Write $r=\omega e^t$ and
$v=\tanh t=(r^2-\omega^2)/(r^2+\omega^2)$. Then
$$
h_r(i\omega)
=
\frac{\omega^{\alpha-2}e^{\beta t}}
{2(\sinh t+i\zeta)}.
$$
Equations (I.25)--(I.30) give the identity
$$
\Pi_r(y)=(1+y)^3C_{\beta,z}\!\left(\frac{1-y}{1+y}\right), \tag{I.35}
$$
where
$$
C_{\beta,z}(v)=
2+\beta^2z+\beta^2(1-z)v^2
+\beta(z-4)v+\beta(1-z)v^3. \tag{I.36}
$$
As $r/\omega$ varies, $v$ ranges over $(-1,1)$. Thus the universal dynamic property is equivalent to nonnegativity of this cubic on that interval. The identity
$C_{-\beta,z}(-v)=C_{\beta,z}(v)$ reduces the classification to
$b=|\beta|$.

**Theorem I4 (exact damping window).** If $\alpha=1$, every $\zeta>0$ has universal pure-mode completeness. If $0<b=|\alpha-1|<1$, define
$$
F_b(v)=3bv^3-3v^2-b(b^2+2)v+2b^2+1. \tag{I.37}
$$
It has exactly one root $v_{\rm lo}\in(0,1)$, exactly one root
$v_{\rm hi}\in(-1,-b)$, and a third root in $(1,\infty)$. Put
$$
Z_b(v)=1-\frac{b^2+2-3bv}{b(1-v^2)(b+v)}, \tag{I.38}
$$
$$
z_-(b)=\max\{0,Z_b(v_{\rm lo})\},\qquad
z_+(b)=Z_b(v_{\rm hi}). \tag{I.39}
$$
Then universal pure-mode completeness holds exactly when
$$
z_-(b)\le\zeta^2\le z_+(b),\qquad \zeta>0. \tag{I.40}
$$
Both algebraic endpoints are included, and
$$
z_-(b)<1<z_+(b)<\infty.
$$
Moreover,
$$
z_-(b)>0
\quad\Longleftrightarrow\quad
b^2>\frac{5\sqrt{10}-14}{2}. \tag{I.41}
$$

##### Proof of the entire window

When $\beta=0$, (I.36) equals $2$. More explicitly,
$$
h_r(i\omega)=\frac1{r-\omega^2/r+2i\zeta\omega}.
$$
The real expression $r-\omega^2/r$ ranges over $\mathbb R$, and the completed response curve is the circle
$$
\left|h+\frac{i}{4\zeta\omega}\right|=\frac1{4\zeta\omega}.
$$
It bounds a convex disk for every positive damping ratio.

Now let $0<b<1$. Write
$$
C_{b,z}(v)=N_0(v)+zb(1-v^2)(b+v),\qquad
N_0(v)=2+b^2v^2-4bv+bv^3.
$$
The useful identity is
$$
N_0(v)=-b(1-v^2)(b+v)+(b^2+2-3bv). \tag{I.42}
$$
For $-1<v<1$,
$$
b^2+2-3bv>(1-b)(2-b)>0.
$$
For $v>-b$, nonnegative curvature is therefore equivalent to
$z\ge Z_b(v)$; for $v<-b$, it is equivalent to $z\le Z_b(v)$.
At $v=-b$, the coefficient of $z$ vanishes and
$N_0(-b)=2+4b^2>0$, so there is no missing condition.

Differentiation of (I.38) shows that its stationary points away from $-b$ are exactly the roots of $F_b$. To check the algebra, if
$A=b^2+2$ and $D(v)=(1-v^2)(b+v)$, then
$$
(-3b)D(v)-(A-3bv)D'(v)=-2F_b(v).
$$
The signs
$$
\begin{aligned}
F_b(-1)&=-(b+2)(1-b^2)<0,\\
F_b(-b)&=(1-b^2)(2b^2+1)>0,\\
F_b(0)&=2b^2+1>0,\\
F_b(1)&=(b-2)(1-b^2)<0
\end{aligned}
$$
and the positive leading coefficient exhibit roots in the three disjoint intervals specified in the theorem. A cubic can have no additional roots, so each is unique.

On $(-b,1)$, $Z_b(v)\to-\infty$ at both ends; its unique stationary point is therefore the global maximum $Z_b(v_{\rm lo})$. On $(-1,-b)$, $Z_b(v)\to+\infty$ at both ends; its unique stationary point is the global minimum $Z_b(v_{\rm hi})$. Intersecting the resulting lower and upper bounds with $z>0$ gives (I.39)--(I.40).

Since the numerator in (I.38) is strictly positive, $Z_b<1$ on $(-b,1)$ and $Z_b>1$ on $(-1,-b)$. The stationary points are interior, so both bounds are finite and the interval includes $z=1$. At an endpoint of (I.40) the curve may have zero curvature, but remains convex; strict curvature is not required for Theorem I1. This proves the complete window, including its boundaries.

##### Proof of the positive lower threshold

A positive lower bound is needed exactly when $N_0$ is negative somewhere in $(-1,1)$. For $v<0$,
$$
N_0(v)=2+b^2v^2+b(-v)(4-v^2)>0.
$$
For $0\le v\le1$,
$$
N_0'(v)=b(3v^2+2bv-4).
$$
If $b\le1/2$, this derivative is nonpositive throughout the interval, and the minimum is
$N_0(1)=(1-b)(2-b)>0$. If $b>1/2$, there is exactly one interior minimum, at
$$
v_*=\frac{-b+\sqrt{b^2+12}}3\in(0,1).
$$
The simultaneous equations $N_0(v_*)=N_0'(v_*)=0$ give
$$
b=\frac{4-3v_*^2}{2v_*},\qquad
3v_*^4+8v_*^2-8=0.
$$
Consequently,
$$
v_*^2=\frac{2\sqrt{10}-4}{3},\qquad
b^2=\frac{5\sqrt{10}-14}{2}.
$$
There is only one crossing. Indeed, at every fixed $v\in(0,1]$,
$$
\frac{\partial N_0(v)}{\partial b}
=v(2bv-4+v^2)<0\qquad(0<b<1).
$$
The minimum is thus strictly decreasing at an interior zero. Its sign before and after the displayed crossing establishes (I.41).

##### Exact failure examples and interpretation

For $\alpha=3/2$, $\zeta=10$, and $v=-3/4$, direct substitution gives
$$
C_{1/2,100}(-3/4)=-\frac{261}{128}<0. \tag{I.43}
$$
The rate-frequency ratio is $r/\omega=1/\sqrt7$. The same amplitude exponent at $\zeta=1$ satisfies the classification. Thus increasing the damping ratio can destroy the universal sufficiency of pure-mode testing.

For $\alpha=199/100$, $\zeta=1/10$, and $v=9/10$,
$$
C_{99/100,1/100}(9/10)
=-\frac{4485391}{100000000}<0. \tag{I.44}
$$
Here $r/\omega=\sqrt{19}$. This displays failure at small positive damping near the upper amplitude endpoint.

Each strict negative value gives nearby equal-weight pure modes and a real finite Hurwitz plant with strict mixed instability, by Theorem I3. These are not merely failures of a sufficient inequality.

The interpretation is about a universally quantified certification principle. The construction may choose a different feedback plant for a different damping ratio. It does not show that increasing viscous damping in one fixed physical device necessarily destabilizes that same device.

#### I.6. Scope, dependencies, and reproducibility

The proof covers arbitrary finite positive mixtures and arbitrary specified internally stable proper real rational plants. The multichannel statement has the explicit endpoint condition (I.17); the oscillator family satisfies it by (I.22). The feedback counterexample is finite, real, and internally realized, but no uniform bound on its order or on the approximation effort in (I.9) has been proved.

The oscillator classification is a local differential-algebraic law test. For power amplitudes, it becomes the exact algebraic window (I.40). This is distinct from a finite sampling certificate for the pure closed-loop family of a given plant; no such sampling claim is made. No common decay margin over the noncompact family, nonlinear oscillator conclusion, or positive-grounded spring realization for every failed law is asserted.

The curvature expansion (I.30), the transformation (I.35), and the rational values (I.43)--(I.44) are finite polynomial or rational identities and can be checked by exact integer arithmetic. They are not frequency-grid evidence for the universal statements. The analytic estimates, supporting-line argument, winding argument, and realization proof above supply the corresponding continuous-parameter conclusions.

### Part J. Sharp composition over arbitrary clocks with fixed amplitudes and material ratios

#### J.1. Quantifiers and statement

Fix a finite number of sites $n\ge1$, positive direct-effect coefficients $A_i>0$, and positive material ratios $\rho_i>0$. The vector $A$ is prescribed throughout this part.

For each clock $R_i>0$, an allowed finite local probability spectrum consists of $x_{ij}>0$, $p_{ij}>0$, and $\sum_jp_{ij}=1$. Put

$$
r_{ij}=R_i x_{ij}(1+x_{ij}),\qquad
C_{ij}=\rho_iR_i x_{ij},
$$

and consider

$$
F(s)=K+\operatorname{diag}\left[
A_i s-A_i\sum_jp_{ij}\frac{C_{ij}s}{s+r_{ij}}
\right].
\tag{J.1}
$$

A physical stiffness matrix $K$ is real symmetric, has nonpositive off-diagonal entries, and has strictly positive row sums. Its diagonal entries are the sums of its incident coupling springs and a strictly positive grounding spring. The sharp local budgets are

$$
B_i=\frac{A_iR_i}{4}(\rho_i-1)_+^2.
\tag{J.2}
$$

**Definition J1.** The fixed pair $(A,\rho)$ is uniformly composable over clocks if, for every $R\in(0,\infty)^n$, every allowed finite local spectrum, and every physical $K$ satisfying

$$
K-\operatorname{diag}(B_i)\succ0,
\tag{J.3}
$$

the finite memory realization of (J.1) is Hurwitz.

The universal quantifier over $R$ is part of this definition. The budgets change with $R$ according to (J.2), and the implication (J.3) is required for each resulting system. No coefficient $A_i$ is selected or rescaled in this property.

For $0<\rho<1$, define

$$
m(\rho)=\frac{\rho}{2\sqrt{1-\rho}},
\qquad m(1)=+\infty.
\tag{J.4}
$$

For $\rho>1$, define

$$
t(\rho)=\sqrt{\frac{\rho+1}{\rho-1}}.
\tag{J.5}
$$

**Theorem J1 (sharp classification over arbitrary clocks).** Let $A_i>0$ and $\rho_i>0$ be prescribed. Then $(A,\rho)$ is uniformly composable over clocks if and only if one of the following alternatives holds.

1. Every site satisfies $\rho_i\le1$.

2. At least one site satisfies $\rho_i>1$; all sites with $\rho_i>1$ have one common ratio $\rho_{\mathrm w}>1$; and every remaining site satisfies

$$
   m(\rho_i)\le t(\rho_{\mathrm w}).
   \tag{J.6}
$$

The condition on a remaining site in the second alternative is equivalently

$$
\boxed{
\rho_i\le
\rho_{\mathrm s}^{\max}(\rho_{\mathrm w})
:=
\frac{2\sqrt{\rho_{\mathrm w}+1}}
{\sqrt{\rho_{\mathrm w}+1}+\sqrt{2\rho_{\mathrm w}}}
<1.
}
\tag{J.7}
$$

If neither alternative holds, then, for the same prescribed vector $A$, there exist positive clocks, pure local modes, and a physical stiffness matrix satisfying (J.3) whose realization has an eigenvalue with strictly positive real part. Two sites suffice for the unstable component. The other sites may be appended as stable grounded components. If a connected network is required, sufficiently small positive connecting springs preserve the strict counterexample.

The criterion is independent of the prescribed positive values $A_i$. This independence is a conclusion with the clocks universally quantified; it is not a classification for one preassigned clock vector.

The proof has two distinct inputs from the preceding parts. The common-ratio multiplier C2 supplies the weak-site estimate. The critical-frequency realization in H2 turns a multiplier violation into a positive-grounded counterexample without changing $A$. Sections J.2 and J.4 repeat the exact identities and the relevant construction so that the quantifiers and the strictness of the conclusion can be checked directly.

#### J.2. Exact multiplier sets when the clock is unrestricted

For a pure mode, suppress the site index and write

$$
r=Rx(1+x),\qquad C=\rho Rx,\qquad
b=\frac{R}{4}(\rho-1)_+^2.
$$

At a positive frequency $\omega$, put

$$
u=\frac{C\omega^2}{r^2+\omega^2},\qquad
d=1-\frac{Cr}{r^2+\omega^2}.
\tag{J.8}
$$

The actual local dynamic response is $-Au+i\omega Ad$. Let

$$
I_{R,\rho}(\omega)
=
\{\gamma\in\mathbb R:
u(x,\omega)-\gamma d(x,\omega)\le b
\text{ for every }x>0\}.
\tag{J.9}
$$

**Proposition J2 (clock-uniform multiplier sets).** For every $\omega>0$,

$$
\boxed{
\bigcap_{R>0}I_{R,\rho}(\omega)
=
\begin{cases}
[m(\rho)\omega,\infty),&0<\rho<1,\\[1mm]
\varnothing,&\rho=1,\\[1mm]
\{t(\rho)\omega\},&\rho>1.
\end{cases}
}
\tag{J.10}
$$

The middle line concerns a multiplier common to every positive clock. It does not assert instability of an entirely rate-strengthening array.

##### Proof for $0<\rho\le1$

Set

$$
c=\frac Cr=\frac{\rho}{1+x}<\rho\le1,
\qquad z=\frac{\omega}{r}>0.
$$

Then $d>0$, $b=0$, and

$$
\frac{u}{\omega d}
=
\frac{cz}{z^2+1-c}.
\tag{J.11}
$$

The inequality $z^2+1-c\ge2z\sqrt{1-c}$ gives

$$
\frac{u}{\omega d}
\le
\frac{c}{2\sqrt{1-c}}.
\tag{J.12}
$$

For fixed $c$, equality is attained at $z=\sqrt{1-c}$. Arbitrary $c\in(0,\rho)$ and $z>0$ are realized by the positive finite parameters

$$
x=\frac{\rho}{c}-1,\qquad
r=\frac{\omega}{z},\qquad
R=\frac{r}{x(1+x)}.
\tag{J.13}
$$

The function $c\mapsto c/(2\sqrt{1-c})$ is continuous and strictly increasing on $(0,1)$. Hence

$$
\sup_{R>0,\ x>0}\frac{u}{\omega d}
=
\begin{cases}
m(\rho),&0<\rho<1,\\
+\infty,&\rho=1.
\end{cases}
$$

Because $d>0$, the multiplier inequality is equivalent to $\gamma\ge u/d$. This proves the first two lines of (J.10), including the finite endpoint.

##### Proof for $\rho>1$

The common-ratio estimate C2 is

$$
u-\omega t(\rho)d\le b
\qquad(R,x,\omega>0).
\tag{J.14}
$$

An exact certificate for this estimate is as follows. Put

$$
h=\frac{\rho-1}{2},\qquad t=t(\rho),\qquad
y=\frac{\omega}{Rx(1+x)},\qquad
Q=\rho\frac{y+t}{1+y^2}-t.
$$

Then

$$
\frac{u-\omega t d}{R}=xyQ-tx^2y
$$

and

$$
h^2-(xyQ-tx^2y)
=
(\sqrt{ty}\,x-h)^2
+
xy\left[(\rho-1)\sqrt{t/y}-Q\right].
\tag{J.15}
$$

With $v=\sqrt{ty}>0$, direct factorization gives

$$
\begin{aligned}
&(1+y^2)\left[(\rho-1)\sqrt{t/y}-Q\right]\\
&\quad=
\frac{(v-1)^2
\left[(t^2-1)v^3+2t^2(v^2+v+1)\right]}
{tv(t^2-1)}
\ge0.
\end{aligned}
\tag{J.16}
$$

Thus $t(\rho)\omega$ belongs to every interval in the intersection.

To prove uniqueness, choose

$$
R=\frac{\omega}{h^{3/2}\sqrt{1+h}}.
\tag{J.17}
$$

At $x=h$, the sharp scalar budget is attained at the specified frequency:

$$
r^*=Rh(1+h)=t(\rho)\omega,\qquad
\omega^2=R^2h^3(1+h),\qquad
d(h)=0,\quad u(h)=b.
$$

At this fixed frequency,

$$
d'(h)=-\frac1{1+h},\qquad
(u-b)'(h)=-Rh.
$$

Consequently,

$$
\lim_{x\to h}\frac{u-b}{d}
=
Rh(1+h)=r^*,
\tag{J.18}
$$

with $d>0$ immediately to the left and $d<0$ immediately to the right. The inequalities on these two sides force $\gamma\ge r^*$ and $\gamma\le r^*$, respectively. Therefore

$$
I_{R,\rho}(\omega)=\{r^*\}
=\{t(\rho)\omega\},
$$

which proves the final line of (J.10). $\square$

#### J.3. Sufficiency in Theorem J1

Suppose first that every $\rho_i\le1$. For $\Re s\ge0$,

$$
\begin{aligned}
\operatorname{Re}
\left[
1-\sum_jp_{ij}\frac{C_{ij}}{s+r_{ij}}
\right]
&\ge
1-\sum_jp_{ij}\frac{C_{ij}}{r_{ij}}\\
&=
1-\rho_i\sum_j\frac{p_{ij}}{1+x_{ij}}>0.
\end{aligned}
\tag{J.19}
$$

If $s\ne0$ and $F(s)v=0$, divide by $s$ and take the real part of the scalar product with $v$. The stiffness contribution is nonnegative because $K\succ0$ and $\Re(1/s)\ge0$, while the local contribution in (J.19) is strictly positive. This is impossible. Also $F(0)=K\succ0$. All local memory poles are negative, so the finite memory realization is Hurwitz.

Now assume the second alternative. At each positive frequency choose

$$
\gamma(\omega)=t(\rho_{\mathrm w})\omega.
\tag{J.20}
$$

For every weak site, (J.14) gives $u_i-\gamma d_i\le b_i$. For every remaining site, (J.12) and (J.6) give

$$
u_i-\gamma d_i\le0=b_i.
$$

These inequalities are affine in the local probability distribution and therefore hold for every allowed finite spectrum.

If $F(i\omega)v=0$ with $v\ne0$, its real and imaginary scalar identities are

$$
v^*Kv=\sum_i A_i u_i|v_i|^2,\qquad
\sum_i A_i d_i|v_i|^2=0.
$$

Consequently,

$$
v^*Kv
=
\sum_i A_i(u_i-\gamma d_i)|v_i|^2
\le
\sum_i B_i|v_i|^2,
$$

contrary to (J.3). A zero root is excluded by $F(0)=K\succ0$.

For the Hurwitz conclusion, move each of the finitely many $x_{ij}$ continuously to a sufficiently large positive value, keeping $A,\rho,R,p,K$ fixed. The budgets remain fixed, so imaginary-axis exclusion holds along the entire path. At the endpoint,

$$
\rho_i\sum_j\frac{p_{ij}}{1+x_{ij}}<1
$$

at every site, and the dissipativity argument (J.19) applies. The finite realization has fixed dimension and continuous coefficients on this compact parameter path. Its eigenvalues cannot cross the imaginary axis. Thus the original realization is Hurwitz.

#### J.4. Strict physical realization at fixed $A$

The following restates the critical-frequency mechanism of H2 in the form needed for necessity.

**Lemma J3 (critical-frequency mismatch, with prescribed amplitudes).** Suppose site $a$ has $\rho_a>1$ and budget-attainment frequency $\omega_*>0$, with

$$
I_a(\omega_*)=\{\gamma_a^*\}.
$$

If a pure mode of another site $j$ satisfies

$$
u_j-b_j-\gamma_a^*d_j>0,
\tag{J.21}
$$

then for every prescribed $A_a,A_j>0$, there are pure modes and a two-site physical stiffness strictly above the budgets with a strictly right-half-plane eigenvalue.

##### Proof

A violating mode cannot have $d_j=0$, since the sharp scalar budget would give $u_j\le b_j$. Move the pure mode of site $a$ a small distance from its maximizing mode to the side on which $D_a=A_ad_a$ has the opposite sign from $D_j$. By (J.18),

$$
\frac{u_a-b_a}{d_a}\longrightarrow\gamma_a^*,
\qquad |D_a|\longrightarrow0.
$$

Relabel the positive and negative dissipations as

$$
D_1=p>0,\qquad D_2=-q<0,
$$

and put

$$
e_1=\frac{U_1-B_1}{p},\qquad
e_2=\frac{U_2-B_2}{q}.
$$

The strict inequality (J.21) ensures, for a sufficiently small displacement,

$$
E=e_1+e_2>0.
\tag{J.22}
$$

At any negative-$d$ site, an individual positive multiplier gives $u-b<0$; hence $e_2<0$. Equation (J.22) then gives $e_1>0$. Define

$$
L=\frac{\omega_*^2-e_1e_2}{E}>0.
$$

For $a_0>L$, set

$$
K(a_0)=
\begin{pmatrix}
U_1+pa_0&-\sqrt{pq}\sqrt{a_0^2+\omega_*^2}\\
-\sqrt{pq}\sqrt{a_0^2+\omega_*^2}&U_2+qa_0
\end{pmatrix}.
\tag{J.23}
$$

At $s=i\omega_*$, its two diagonal entries after adding the local dynamics are $p(a_0+i\omega_*)$ and $q(a_0-i\omega_*)$. Therefore its characteristic determinant is zero. Moreover,

$$
\det\!\left(K(a_0)-\operatorname{diag}(B_1,B_2)\right)
=
pqE(a_0-L)>0.
\tag{J.24}
$$

Its first budget minor is $p(a_0+e_1)>0$, so the budget difference is positive definite.

Choose a bounded open interval of $a_0$ strictly above the limiting value of $L$. As the critical site's $|D_a|\to0$, the coupling in (J.23) tends to zero, that site's diagonal tends to its strictly positive budget $B_a$, and the other diagonal tends to a strictly positive number. Thus both grounding constants are positive for all sufficiently small mode displacements and every $a_0$ in a smaller such interval.

Write the pure local dynamics as

$$
\phi_i(s)=A_i s-\frac{A_iC_i s}{s+r_i}.
$$

At a marginal point, the characteristic derivative $P_s(i\omega_*)$ is affine in $a_0$, with coefficient $q\phi_1'(i\omega_*)+p\phi_2'(i\omega_*)$. Its real part is strictly positive:

$$
\begin{aligned}
&q\operatorname{Re}\phi_1'(i\omega_*)
+p\operatorname{Re}\phi_2'(i\omega_*)\\
&\quad=
2\omega_*^2
\left[
\frac{qA_1C_1r_1}{(r_1^2+\omega_*^2)^2}
+
\frac{pA_2C_2r_2}{(r_2^2+\omega_*^2)^2}
\right]>0.
\end{aligned}
\tag{J.25}
$$

Here the terms $qD_1+pD_2$ cancel. Hence $a_0$ can be chosen in the open feasible interval so that $P_s(i\omega_*)\ne0$.

The two diagonal stiffness derivatives of the determinant are

$$
q(a_0-i\omega_*),\qquad p(a_0+i\omega_*).
$$

They are linearly independent over $\mathbb R$, since $a_0,p,q,\omega_*>0$. Choose real diagonal perturbations $h_1,h_2$ satisfying

$$
q(a_0-i\omega_*)h_1+p(a_0+i\omega_*)h_2
=
-P_s(i\omega_*).
$$

For the perturbed stiffness $K+\varepsilon\operatorname{diag}(h_1,h_2)$, the simple root then satisfies $s'(0)=1$. For sufficiently small $\varepsilon>0$, it lies in the open right half-plane. Positive grounding and strict budget domination are preserved because both are open conditions.

The amplitudes $A_a,A_j$ remain fixed throughout the construction. $\square$

#### J.5. Necessity and finite counterexamples

Suppose first that two weak sites have distinct ratios,

$$
\rho_i>1,\qquad \rho_j>1,\qquad \rho_i\ne\rho_j.
$$

Let $h_\ell=(\rho_\ell-1)/2$, and choose

$$
R_\ell=\frac1{h_\ell^{3/2}\sqrt{1+h_\ell}},
\qquad \ell=i,j.
\tag{J.26}
$$

Both budget-attainment frequencies are then $1$, and Proposition J2 gives

$$
I_i(1)=\{t(\rho_i)\},\qquad
I_j(1)=\{t(\rho_j)\}.
$$

These singleton values differ. The critical multiplier of one site is therefore violated by a pure mode of the other. Lemma J3 gives a strictly unstable physical two-site network for the prescribed $A_i,A_j$.

Now suppose all weak sites have one common ratio $\rho_{\mathrm w}>1$, but a site $s$ with $\rho_s\le1$ violates (J.6). Then

$$
m(\rho_s)>t(\rho_{\mathrm w}),
$$

with $m(1)=+\infty$. Choose

$$
0<c<\rho_s,\qquad c<1,\qquad
\frac{c}{2\sqrt{1-c}}>t(\rho_{\mathrm w}).
\tag{J.27}
$$

Such an interior $c$ exists by continuity and strict monotonicity. Define

$$
x_s=\frac{\rho_s}{c}-1>0,\qquad
r_s=\frac1{\sqrt{1-c}},\qquad
R_s=\frac{r_s}{x_s(1+x_s)}.
\tag{J.28}
$$

All these parameters are finite and positive. At frequency $1$,

$$
d_s=\frac{2(1-c)}{2-c}>0,\qquad
u_s=\frac{c\sqrt{1-c}}{2-c},
$$

so

$$
\frac{u_s}{d_s}
=
\frac{c}{2\sqrt{1-c}}
>
t(\rho_{\mathrm w}).
\tag{J.29}
$$

Since $b_s=0$, this is a strict violation of the multiplier $t(\rho_{\mathrm w})$. Choose a weak site's clock according to (J.26), so that its budget-attainment frequency is $1$. Lemma J3 applies again, with both amplitudes prescribed.

In either case, choose sufficiently large pure modes at the remaining sites and ground them independently strictly above their budgets. The block-diagonal assembly preserves the unstable pair and strict budget domination. If connectivity is required, add sufficiently small positive coupling springs between the components. The grounding constants remain positive, the budget difference remains positive definite, and the unstable eigenvalue persists.

This proves the necessity and strict-counterexample assertions of Theorem J1. $\square$

#### J.6. Threshold endpoint, consequences, and scope

Solving (J.6) for a nonweak ratio gives

$$
\begin{aligned}
\frac{\rho_s}{2\sqrt{1-\rho_s}}\le t
&\iff
\rho_s\le2t(\sqrt{t^2+1}-t)\\
&\iff
\rho_s\le\frac{2t}{t+\sqrt{t^2+1}},
\end{aligned}
$$

which yields (J.7) upon substituting $t=t(\rho_{\mathrm w})$.

The threshold is inclusive. At equality, every allowed finite pure mode has $c=\rho_s/(1+x)<\rho_s$, so (J.12) still supplies the required bound. For every ratio strictly above the threshold, (J.27) chooses an interior $c<\rho_s$, and (J.28) realizes the violation with finite positive parameters. No inadmissible mode $x=0$ is used in necessity.

Several consequences follow directly.

- Distinct weak ratios cannot be combined uniformly over arbitrary clocks, even when every $A_i$ is prescribed.
- A site with $\rho=1$ is harmless in an entirely nonweak array, but is not uniformly safe over arbitrary clocks beside a weak site.
- The exact permissible nonweak ratio depends on the common weak ratio. In particular,

$$
  \lim_{\rho_{\mathrm w}\to\infty}
  \rho_{\mathrm s}^{\max}(\rho_{\mathrm w})
  =
  \frac2{1+\sqrt2}
  =
  2(\sqrt2-1).
$$

  Thus $\rho_s\le2(\sqrt2-1)$ is sufficient uniformly over every possible common weak ratio. Every larger $\rho_s<1$ fails for some common weak ratio and some clocks.

These statements concern Hurwitz stability of each allowed finite realization. They assert neither a common decay rate over unbounded clock ranges nor a uniform positive spectral gap at the threshold.

##### An explicit mismatch above the threshold

Take $\rho_{\mathrm w}=5$, so $t(\rho_{\mathrm w})=\sqrt{3/2}$. For a nonweak site with $\rho_s=9/10$, take

$$
c=\frac89,\qquad
x_s=\frac1{80},\qquad
r_s=3,\qquad
R_s=\frac{6400}{27}.
$$

At frequency $1$,

$$
d_s=\frac15,\qquad
u_s=\frac4{15},\qquad
\frac{u_s}{d_s}=\frac43>\sqrt{\frac32}.
$$

A weak site with $h=2$ and $R_{\mathrm w}=1/(2\sqrt6)$ attains its budget at the same frequency. The violation is

$$
u_s-\sqrt{\frac32}\,d_s
=
\frac{4-3\sqrt{3/2}}{15}>0.
$$

Lemma J3 therefore gives a strict physical counterexample for every prescribed positive amplitude pair. This example illustrates the exact mechanism; it is not used to infer the general theorem from numerical evidence.

##### Distinction from fixed-clock composition

Theorem J1 classifies the property quantified over every positive clock vector. It does not prove that failure of the full-frequency multiplier intersection for one fixed $(R,\rho)$ list is always detected at an individual budget-attainment frequency. Part M establishes that additional fixed-clock reduction; it is not a consequence of J1's all-clock quantifier. Theorem J1 alone does not supply the finite budget-frequency classification of a preassigned $R,\rho,A$ list.

The fixed-clock two-site criterion of H1 and the critical-frequency obstruction of H2 retain their separate statements and hypotheses. The new conclusion here is the exact arbitrary-clock classification, including the sharp mixed weak/nonweak threshold and fixed-$A$ strict physical necessity.

### Part G. Exact amplitude-law classification of universal pure-mode completeness

#### G.1. Scope and main theorem

Let $a:(0,\infty)\to(0,\infty)$ be $C^2$ and satisfy
$$
a(0+)=0,\qquad a(r)/r\longrightarrow0\quad(r\to\infty).
\tag{G.1}
$$
No monotonicity, concavity or elasticity bound is assumed in this Part. The uncertainty is the original normalized family
$$
h_\mu(s)=\sum_{j=1}^m p_j\frac{a(r_j)}{s+r_j},
\qquad m<\infty,\quad r_j,p_j>0,\quad\sum_jp_j=1.
\tag{G.2}
$$
Call a law universally pure-mode complete if, for every proper real rational plant with a specified Hurwitz realization, every positive fixed channel amplitude, and every choice of fixed finite stable memory responses in its other channels, internal Hurwitz stability for every pure rate in the selected channel implies internal Hurwitz stability for every finite probability spectrum there. A scalar plant is included. For a list of independently uncertain channels, each law must satisfy the stated condition; the property then holds by successive filling.

**Theorem G1 (dynamic classification).** Under (G.1), the following statements are equivalent:

1. The law is universally pure-mode complete.
2. At every $\omega>0$, the pure curve $\gamma_\omega(r)=a(r)/(r+i\omega)$, closed by its common endpoint $0$, bounds a convex Jordan domain.
3. At every $r>0$,
$$
\boxed{\left(\frac{r^2}{a(r)}\right)''\ge0,\qquad
       \left(\frac1{a(r)}\right)''\ge0.}
\tag{G.3}
$$

If (G.3) fails, there is a real, strictly proper, finite-dimensional rational plant with a specified Hurwitz realization such that every pure $r>0$ feedback is internally Hurwitz, but one positive two-rate mixture has a strictly right-half-plane eigenvalue. The amplitude law and its probability normalization are unchanged. Any prescribed positive scalar amplitude $\rho$ is accommodated by replacing the constructed plant $P$ with $P/\rho$.

The counterexample conclusion concerns general stable plants. It does not assert that every failing law has a positive-grounded mechanical-spring realization. Neither direction provides a uniform decay margin, a uniform bound on the counterexample plant order, or a finite test for all continuous pure-rate combinations.

The two differential expressions in (G.3) are the imaginary-axis curvature quantities already isolated in A.7. The new assertion is their equivalence to a dynamic property quantified over every stable plant, including an actual finite real-rational witness for each failure. The proof uses classical winding, conformal mapping, rational approximation and root-continuity tools, with their role in robust control compared below.

#### G.2. Jordan geometry and exact convexity

For any $s=\sigma+i\omega$ with $\sigma\ge0$ and $\omega>0$, the argument
$$
\arg \frac{a(r)}{s+r}=-\arctan\frac{\omega}{\sigma+r}
$$
strictly increases with $r$. The response is nonzero for finite $r$, and (G.1) gives zero at both ends. Parameterizing $r\in[0,\infty]$ and identifying the two endpoints therefore gives a continuous injective map from a circle to the plane: a Jordan curve. Let $D_\omega$ denote its bounded interior for $\sigma=0$, and let $K_\omega=\overline{D_\omega}$.

Each direction between $-\pi/2$ and $0$ meets the nonzero boundary exactly once. Consequently its bounded closed region is the radial filling
$$
K_\omega=\{0\}\cup\{\theta\gamma_\omega(r):r>0,\ 0<\theta\le1\}.
\tag{G.4}
$$
One way to verify this description is to use polar coordinates in the open fourth quadrant. The boundary radius is a continuous positive function of the argument with zero limits at the two endpoint directions; its subgraph is precisely the bounded component.

Put $G_\omega(r)=(r^2+\omega^2)/a(r)$. For a finite spectrum set
$$
q_j=p_j/G_\omega(r_j),\quad Q=\sum_jq_j,\quad
\pi_j=q_j/Q,\quad r_0=\sum_j\pi_jr_j.
$$
Then
$$
h_\mu(i\omega)=Q(r_0-i\omega),\qquad
Q^{-1}=\sum_j\pi_jG_\omega(r_j).
\tag{G.5}
$$
If $G_\omega$ is convex, Jensen's inequality puts every such response in $K_\omega$:
$$
h_\mu(i\omega)=
\frac{G_\omega(r_0)}{\sum_j\pi_jG_\omega(r_j)}
\,\gamma_\omega(r_0).
\tag{G.6}
$$
Convex combinations involving $0$ also lie in $K_\omega$: scale the remaining normalized combination and use (G.4). Conversely every point in (G.4) is a convex combination of a pure point and $0$. Hence $K_\omega$ is exactly the convex hull of the completed pure curve.

If $G_\omega''(r_0)<0$, choose sufficiently small $u>0$ and $r_\pm=r_0\pm u>0$ so that
$$
B=\tfrac12[G_\omega(r_-)+G_\omega(r_+)]<G_\omega(r_0).
$$
The actual positive probabilities
$$
p_\pm=\frac{G_\omega(r_\pm)}
 {G_\omega(r_-)+G_\omega(r_+)}
\tag{G.7}
$$
sum to one, and their response satisfies
$$
w=p_-\gamma_\omega(r_-)+p_+\gamma_\omega(r_+)
=\frac{r_0-i\omega}{B}
=\frac{G_\omega(r_0)}B\,\gamma_\omega(r_0)\notin K_\omega.
\tag{G.8}
$$
Thus $K_\omega$ is not convex. For $C^2$ functions, convexity is equivalent to nonnegative second derivative, so this proves the equivalence between curve convexity and $G_\omega''\ge0$. Finally
$$
G_\omega''=
\left(\frac{r^2}{a(r)}\right)''
+\omega^2\left(\frac1{a(r)}\right)''
\tag{G.9}
$$
is nonnegative for every positive $\omega$ exactly when both coefficients are nonnegative. This proves $2\Longleftrightarrow3$ of Theorem G1.

Boundary straight segments cause no gap: the Jordan boundary is still the entire pure curve, so every nonzero boundary point is a pure response. In fact, under (G.3) an affine interval of $G_\omega$ cannot occur. It would force both $r^2/a$ and $1/a$ to be affine on the interval. Writing $1/a=\alpha r+\beta$ would then make $\alpha r^3+\beta r^2$ affine there, impossible for a positive $1/a$. This extra strict-convexity observation is not needed in the stability proof.

#### G.3. Sufficiency using only the imaginary-axis geometry

Use the internally stable realization and characteristic identity from A.4.3. Fix all other spectra. The determinant of $I-PH$ is affine in the selected response:
$$
\Delta(s)=\alpha(s)+\beta(s)h(s).
\tag{G.10}
$$
The fixed positive amplitude is absorbed in $\beta$. Both coefficients are rational and analytic on a neighborhood of the closed right half-plane; any denominator poles come from the specified Hurwitz plant and the finite stable memories. At fixed imaginary part,
$$
\alpha(s+T)\to1,\qquad \beta(s+T)=O(1)
\quad(T\to\infty).
\tag{G.11}
$$
Other fixed memory responses vanish there, and the plant is proper.

Assume every pure rate yields an internally Hurwitz closed loop. Thus
$$
f_r(s)=\alpha(s)+\beta(s)\frac{a(r)}{s+r}
$$
has no zero on the closed right half-plane for any finite $r>0$.

**Step 1: winding in the strict right half-plane.** The function $\alpha$ has no strictly right-half-plane zero. Indeed $f_r\to\alpha$ uniformly on every compact subset of that half-plane as $r\to\infty$, and $\alpha$ is not identically zero by (G.11). A zero of $\alpha$ would, by Rouché's theorem on a small surrounding disk, force a zero of $f_r$ for a sufficiently large finite rate.

Fix $s=\sigma+i\omega$, $\sigma>0,\omega>0$. The closed curve $r\mapsto f_r(s)$ includes its common endpoint $\alpha(s)\ne0$ and avoids zero. Move $s$ horizontally to $s+T$. Every pure determinant and every endpoint remains nonzero. The completed curves depend continuously on the homotopy parameter, including the rate endpoints; this follows from the endpoint limits in (G.1), uniformly when $s$ varies in a compact horizontal segment.

Moreover
$$
\sup_{r>0}\left|\frac{a(r)}{s+T+r}\right|\to0.
\tag{G.12}
$$
For a proof, split at a large $L$: on $r>L$ use $a(r)/r<\varepsilon$, and on $r\le L$ use boundedness of $a$ after continuous extension by $a(0)=0$ and the growing real denominator. Equations (G.11)–(G.12) show that the determinant loop tends uniformly to the constant $1$. Its winding about zero is therefore zero for every such $s$. This argument does not assume convexity of the response curve at any $\sigma>0$.

**Step 2: nonzero imaginary-axis exclusion for mixtures.** Suppose
$$
\alpha(i\omega)+\beta(i\omega)h_\mu(i\omega)=0.
$$
If $\beta(i\omega)=0$, also $\alpha(i\omega)=0$, contradicting pure stability. Otherwise put $w(s)=-\alpha(s)/\beta(s)$. By G.2, $h_\mu(i\omega)\in K_\omega$. It is nonzero, since its real part is strictly positive. If it is a boundary point, it equals a pure response and contradicts the premise. If it is interior, its distance from the boundary is positive. As $\sigma\downarrow0$, $w(\sigma+i\omega)\to w(i\omega)$ and the completed curves converge uniformly, since
$$
\gamma_{\sigma+i\omega}(r)-\gamma_{i\omega}(r)
=-\frac{\sigma a(r)}
{(r+\sigma+i\omega)(r+i\omega)}
\tag{G.13}
$$
has a bounded coefficient of $\sigma$ uniformly over $r>0$. Boundedness follows by splitting small and large $r$, using (G.1) and $\omega>0$. Thus the winding of the pure curve about the target remains the nonzero Jordan interior winding for sufficiently small $\sigma>0$. Multiplication by the nonzero complex number $\beta(s)$ and translation by $\alpha(s)$ turn it into the determinant loop, contradicting Step 1.

**Step 3: zero frequency and root continuation.** At $s=0$, each finite average of the continuous function $a(r)/r$ is attained at some rate between the smallest and largest support rates, by the intermediate value theorem. Thus a mixed zero-frequency root would already be a pure one. To connect a target finite spectrum to a pure spectrum, interpolate their probability weights on the fixed finite union of supports. Zero weights may be retained as decoupled stable memory states. The real closed-loop state matrix has fixed dimension and continuous entries. Every point on the path has no imaginary-axis root by Steps 2 and 3. Starting with a Hurwitz pure member, eigenvalue continuity therefore gives a Hurwitz endpoint. The eigenvalues cannot escape through infinity on this compact finite-dimensional path.

This proves single-channel filling. Repeating the argument fills all independently uncertain channels whose laws satisfy (G.3). The other channels' fixed memories remain stable rational functions, even if the feedback obtained by deleting the chosen channel is not strictly stable. Such deleted-loop stability is neither assumed nor needed: Step 1 established only the necessary strict-half-plane property of $\alpha$. This proves sufficiency without a circular stability hypothesis.

#### G.4. Necessity: a finite real stable plant for every geometric failure

Suppose (G.3) fails. Equation (G.9) supplies $\omega>0$ and $r_0>0$ with $G_\omega''(r_0)<0$. Fix the two finite rates, positive probabilities and response $w$ in (G.7)–(G.8).

**Step 1: the reciprocal avoidance domain.** Invert the completed Jordan curve on the Riemann sphere. Its image is
$$
\Gamma_\omega=
\left\{\frac{r+i\omega}{a(r)}:r>0\right\}\cup\{\infty\}.
\tag{G.14}
$$
Let $\Omega$ be its complementary domain containing $0$. It is a proper simply connected plane domain: the inverse image of the unbounded complementary domain of the original Jordan curve, with infinity sent to zero. Since $w$ lies outside $K_\omega$, $q_*=1/w$ belongs to $\Omega$. By the classical Riemann mapping theorem there is a conformal bijection
$$
\phi:\mathbb D\to\Omega,\qquad \phi(0)=0.
$$
Rotate the disk parameter so that $\phi(t)=q_*$ for some real $0<t<1$. Choose $t<q<1$ and put
$$
\psi(z)=\frac q{1+z},\qquad z_0=\frac qt-1>0.
\tag{G.15}
$$
For $\Re z\ge0$, $|\psi(z)|\le q$, and $\psi(z_0)=t$.

**Step 2: finite rational approximation with exact interpolation.** Let
$$
p_N(\zeta)=\sum_{k=1}^N c_k\zeta^k,\qquad
d_N=\frac{q_*-p_N(t)}t,\qquad
\widetilde p_N(\zeta)=p_N(\zeta)+d_N\zeta.
\tag{G.16}
$$
Here $p_N$ is the Taylor truncation of $\phi$. There is no constant term. On $|\zeta|\le q$, the truncations and the correction converge uniformly to $\phi$; derivatives converge in a neighborhood of $t$. Define
$$
Q(z)=\widetilde p_N\!\left(\frac q{1+z}\right).
\tag{G.17}
$$
It is a finite-order complex rational strictly proper function with its only possible pole at $-1$, and $Q(z_0)=1/w$.

The compact sets $\phi(\{|\zeta|\le q\})\subset\Omega$ and $\gamma_\omega((0,\infty))\cup\{0\}$ satisfy
$$
\eta_0=\min_{\substack{|\zeta|\le q\\
h\in\gamma_\omega((0,\infty))\cup\{0\}}}
|1-\phi(\zeta)h|>0.
\tag{G.18}
$$
For $h\ne0$, a zero would place $\phi(\zeta)$ on $\Gamma_\omega$; for $h=0$ the expression is $1$. Compactness makes the pointwise nonvanishing uniform. Since the completed response curve is bounded, choose $N$ large enough to retain a margin
$$
|1-Q(z)\gamma_\omega(r)|\ge\eta>0
\quad(\Re z\ge0,\ r>0).
\tag{G.19}
$$
The same choice, enlarged if necessary, ensures $Q'(z_0)\ne0$, because $\phi'(t)\ne0$ and $\psi'(z_0)\ne0$. Thus $1-wQ$ has a simple zero at $z_0>0$.

This is a finite rational function, not an unrealized nonrational conformal map. Conformal obstacle-avoidance synthesis and interpolation-preserving rational approximation are classical robust-control tools [10–12]; the remaining task is to realize this frozen-frequency separation while uniformly controlling the actual moving family $a(r)/(s+r)$.

**Step 3: realification and high-pass factor.** Fix $d>0$ and set
$$
R(s)=\frac{s}{s+d},\quad c=R(i\omega)\ne0,\quad
Q^*(z)=\overline{Q(\overline z)}.
$$
For $\varepsilon>0$ define
$$
P_\varepsilon(s)=R(s)\left[
\frac1c Q\!\left(\frac{s-i\omega}{\varepsilon}\right)
+\frac1{\overline c}Q^*\!\left(\frac{s+i\omega}{\varepsilon}\right)
\right].
\tag{G.20}
$$
This rational function has real coefficients and is strictly proper. If $Q$ has degree at most $N$ in $(1+z)^{-1}$, a real common denominator is
$$
(s+d)\big[(s+\varepsilon)^2+\omega^2\big]^N.
\tag{G.21}
$$
All its roots have negative real part. A real controllable-canonical realization with that denominator has a Hurwitz state matrix; possible pole cancellations only leave stable hidden states. This supplies a specified internally stable finite realization rather than merely a stable reduced transfer function.

**Step 4: a uniform low-frequency and high-frequency estimate.** Write $\sigma=\Re s\ge0$. Direct expansion gives
$$
\begin{aligned}
&|(s+d)(s+r)|^2-(d+r)^2|s|^2\\
&\quad=(|s|^2-dr)^2
+2\sigma(d+r)(|s|^2+dr)+4dr\sigma^2\ge0.
\end{aligned}
\tag{G.22}
$$
Consequently
$$
\left|R(s)\frac{a(r)}{s+r}\right|
\le\frac{a(r)}{d+r},\qquad
M_d=\sup_{r>0}\frac{a(r)}{d+r}<\infty.
\tag{G.23}
$$
The finiteness follows from both endpoints in (G.1) and continuity. This bound removes the potential divergence of $a(r)/r$ at small rates; simply omitting the high-pass factor would not justify the following all-rate exclusion.

Since $Q$ is strictly proper, there is a constant $C$ with
$$
|Q(z)|,\ |Q^*(z)|\le C/|z|
\quad(\Re z\ge0,\ |z|\ge1).
$$
Choose $0<\delta<\omega/2$. Outside the two disks $|s\mp i\omega|<\delta$, and for $\varepsilon<\delta$, (G.23) gives
$$
|P_\varepsilon(s)h_r(s)|
\le\frac{2M_d C\varepsilon}{|c|\delta}.
\tag{G.24}
$$
A sufficiently small $\varepsilon$ makes this less than one. This covers the whole complement in the closed right half-plane, including $s=0$ and arbitrarily large $|s|$.

Inside the positive-frequency disk, write $z=(s-i\omega)/\varepsilon$, so $\Re z\ge0$. Uniformly over all rates,
$$
\frac{R(s)}c h_r(s)\longrightarrow\gamma_\omega(r)
\quad\text{as }\delta\downarrow0.
\tag{G.25}
$$
For an explicit justification, the imaginary part of $s$ is at least $\omega/2$. Splitting $r$ into a fixed compact interval and its tail bounds $h_r$ uniformly and bounds
$$
\frac{a(r)}{(s+r)(r+i\omega)}
$$
uniformly. The resolvent difference is therefore at most a constant times $|s-i\omega|$. The factor $R(s)/c$ also tends uniformly to one. Moreover $Q$ is bounded on the closed right half-plane, while
$$
Q^*((s+i\omega)/\varepsilon)=O(\varepsilon/\omega)
\tag{G.26}
$$
uniformly in this disk. Equations (G.23), (G.25) and (G.26) bound the difference between $P_\varepsilon(s)h_r(s)$ and $Q(z)\gamma_\omega(r)$. First choose $\delta$ to make its first error smaller than $\eta/4$, then $\varepsilon$ to make the opposite-frequency error smaller than $\eta/4$ and satisfy (G.24). By (G.19),
$$
|1-P_\varepsilon(s)h_r(s)|\ge\eta/2>0.
$$
The negative-frequency disk follows by conjugation. Thus every finite positive pure rate is zero-free on the entire closed right half-plane. The internal characteristic identity from A.4.3 proves that all those actual finite closed loops are internally Hurwitz.

**Step 5: strict instability of the fixed two-rate mixture.** In a compact neighborhood of $z_0$,
$$
P_\varepsilon(i\omega+\varepsilon z)\to Q(z),\qquad
h_\mu(i\omega+\varepsilon z)\to w.
\tag{G.27}
$$
Both convergences are locally uniform. Hence the mixed-loop characteristic factor tends to $1-wQ(z)$, which has a simple zero at $z_0>0$. Choose a small disk about $z_0$ wholly in $\Re z>0$, with no zero on its boundary. Rouché's theorem gives a zero $z_\varepsilon$ of the actual mixed factor for sufficiently small $\varepsilon>0$. Then
$$
s_\varepsilon=i\omega+\varepsilon z_\varepsilon,\qquad
\Re s_\varepsilon>0.
\tag{G.28}
$$
Real coefficients supply its conjugate. The stable plant and memory denominators cannot cancel a right-half-plane characteristic zero. Therefore this is strict internal instability of a genuine finite system. This proves necessity and completes Theorem G1.

#### G.5. A nonconcave law that is universally complete

Consider
$$
a(r)=\sqrt r\,\exp\!\left[\frac3{10}\cos(\log r)\right].
\tag{G.29}
$$
This law is positive and real analytic on $(0,\infty)$ and satisfies (G.1). Its elasticity is
$$
E=\frac{ra'}a=\frac12-\frac3{10}\sin(\log r)
\in[1/5,4/5].
$$
Let $x=(3/10)\sin(\log r)$, $y=(3/10)\cos(\log r)$ and $F=r^2a''/a$. Then $F=E^2-E-y$, and
$$
2E^2-F=\frac34-2x+x^2+y,\qquad
2(1-E)^2-F=\frac34+2x+x^2+y.
$$
Their minimum is at least
$$
\frac34-\frac{3\sqrt5}{10}>0,
\tag{G.30}
$$
by Cauchy–Schwarz and $x^2\ge0$. These are exactly the two normalized inequalities in (G.3). Yet at $\log r=\pi+2k\pi$, $F=1/20>0$, so $a''(r)>0$. The new class therefore strictly contains the old concave class, even within the original monotone sublinear-elasticity class.

For the original elasticity range $0\le E\le1$, the exact criterion can also be written
$$
\frac{r^2a''}{a}\le2\min\{E^2,(1-E)^2\}.
\tag{G.31}
$$
The example is a consequence of the complete classification, not an independent claim that every nonconcave mechanical law is benign.

#### G.6. Increment and comparison

A.7 already contained the imaginary-axis curvature identity. A.2 classified full-right-half-plane geometry, and A.4 gave concavity as a sufficient dynamic condition. Those correct results remain in force. Theorem G1 settles a different, previously unproved equivalence: exactly which amplitude laws preserve arbitrary-plant robust stability under probability convexification.

Boundary-family reduction, winding and zero exclusion are classical [3]. Conformal obstacle avoidance and rational interpolation are also established [10–12]. Frequency-dependent forbidden sets and interpolation approaches are treated in [11], while [13] gives necessity and sufficiency for different specified gain/phase uncertainty classes. None of these mechanisms is claimed as newly invented here. The additional mathematical content is the exact classification for this tied rate-amplitude family, together with the all-rate, all-frequency, internally stable real-rational failure construction above. The converse maintains the original normalization and uses just two uncertain rates, although the realizing plant can have higher order.

The fixed-domain approximation in Step 2 alone would not establish this result. Steps 3–5 account for reality, finite stable realization, moving frequency responses, the potentially unbounded low-frequency memory gain, and a strict mixed instability. These obligations are essential to the dynamic conclusion.

### Part H. Fixed direct coefficients and positive-grounded two-site composition

#### H.1. What follows from the old theorem and what does not

Fix the material list and a positive direct-coefficient vector $A$. If couplings are allowed to be arbitrary real symmetric matrices with $K-\operatorname{diag}B\succ0$, the Part E common-multiplier condition is already necessary as well as sufficient for this fixed $A$. Indeed take the old witness with coefficients $A_i^{(0)}$ and set
$$
S=\operatorname{diag}\sqrt{A_i/A_i^{(0)}},\qquad K=SK^{(0)}S.
$$
The characteristic matrix and budget gap transform by the same positive diagonal congruence. Roots and positive definiteness are preserved. Nonpositive off-diagonal entries are also preserved, but positive row sums $K\mathbf1>0$ need not be. Thus this observation does not solve fixed-$A$ composition in the positive-grounded physical spring class, and is credited only as a direct corollary of Part E.

The following theorem removes the physical spring variables exactly for two fixed sites. It does not assume that every higher-dimensional failure reduces to two sites.

#### H.2. Explicit two-site criterion

Fix $A_i,R_i,\rho_i>0$, $i=1,2$, with budgets
$$
B_i=\frac{A_iR_i}{4}(\rho_i-1)_+^2.
$$
The allowed stiffnesses are
$$
K=\begin{pmatrix}g_1+c&-c\\-c&g_2+c\end{pmatrix},
\quad g_1,g_2>0,\ c\ge0,\quad
K-\operatorname{diag}(B_1,B_2)\succ0.
\tag{H.1}
$$
For pure rates specified by $x_i>0$ and a frequency $\omega>0$, put
$$
r_i=R_ix_i(1+x_i),\quad
U_i=\frac{A_i\rho_iR_ix_i\omega^2}{r_i^2+\omega^2},\quad
D_i=A_i\left(1-\frac{\rho_iR_ix_ir_i}{r_i^2+\omega^2}\right),
\quad \varepsilon_i=U_i-B_i.
\tag{H.2}
$$
When the $D_i$ have opposite signs, relabel so that $D_1=p>0$, $D_2=-q<0$, and define
$$
e_1=\varepsilon_1/p,\quad e_2=\varepsilon_2/q,\quad
E=e_1+e_2.
$$
If $E>0$, define
$$
L=\frac{\omega^2-e_1e_2}{E}.
\tag{H.3}
$$
The individual positive common-clock multiplier from B.4 gives $\varepsilon_2<0$ when $D_2<0$. Hence $e_2<0$; $E>0$ implies $e_1>0$ and $L>0$.

Call $(x_1,x_2,\omega)$ feasible if $D_1D_2<0$, $E>0$, and either $p=q$, or all of the following hold:
$$
m=\min(p,q),\quad M=\max(p,q),\quad \delta=M-m>0,
$$
$$
\Delta=U_*^2-m\delta\omega^2>0,\qquad
a_+=\frac{U_*+\sqrt{(M/m)\Delta}}{\delta}>L,
\tag{H.4}
$$
where $U_*$ belongs to the site with the smaller $|D_i|$.

**Theorem H1.** All allowed finite probability spectra at the two fixed sites are internally Hurwitz for every $K$ in (H.1) if and only if there is no feasible triple $(x_1,x_2,\omega)>0$. A feasible triple yields a positive-grounded, strict-budget, strictly unstable system with the same fixed $A_i,R_i,\rho_i$ and pure rates. This is an exact continuous criterion, not a finite sampling or complexity bound.

#### H.3. All possible Hopf matrices and the budget inequality

If $c=0$, the sharp scalar budgets imply stability. For $c>0$, a root vector at $i\omega$ has both components nonzero and satisfies
$$
D_1|v_1|^2+D_2|v_2|^2=0.
$$
If the two $D_i$ do not have opposite signs, the only remaining possibility is both zero. In that case the scalar budget gives $U_i\le B_i$, so $K-\operatorname{diag}U\succ0$ excludes a root. Thus every allowed Hopf point has opposite signs.

Write $a_i=K_{ii}-U_i$. The imaginary part of the characteristic determinant gives $-qa_1+pa_2=0$, so $a_1=pa$, $a_2=qa$ for a real parameter $a$. Its real part gives $c^2=pq(a^2+\omega^2)$. All matrices with that root are therefore
$$
K(a)=
\begin{pmatrix}
U_1+pa&-\sqrt{pq}\sqrt{a^2+\omega^2}\\
-\sqrt{pq}\sqrt{a^2+\omega^2}&U_2+qa
\end{pmatrix}.
\tag{H.5}
$$
The budget difference has diagonal entries $p(a+e_1)$, $q(a+e_2)$ and determinant
$$
pq(Ea+e_1e_2-\omega^2).
\tag{H.6}
$$
Its positive definiteness is equivalent to $E>0$ and $a>L$. For sufficiency,
$$
L+e_i=\frac{\omega^2+e_i^2}{E}>0.
$$
For necessity, if $E\le0$, positivity of both diagonal entries gives $a>\max(-e_1,-e_2)$. Assuming $e_1\ge e_2$, one obtains $Ea+e_1e_2\le-e_2^2\le0$, contradicting (H.6). With $E>0$, the determinant condition gives $a>L$. In particular $a>0$.

#### H.4. Exact elimination of the grounding restrictions

The two grounding terms are
$$
G_1(a)=U_1+pa-\sqrt{pq}\sqrt{a^2+\omega^2},\quad
G_2(a)=U_2+qa-\sqrt{pq}\sqrt{a^2+\omega^2}.
$$
If $p=q$, both tend to the strictly positive $U_i$ as $a\to\infty$, so some $a>L$ is admissible.

If $p\ne q$, the smaller-$|D|$ site's grounding function is
$$
G_*(a)=U_*+ma-\sqrt{mM}\sqrt{a^2+\omega^2}.
$$
On the positive half-axis it is strictly concave and its maximum is $U_*-\omega\sqrt{m(M-m)}$. It takes a positive value precisely when $\Delta>0$. Solving $G_*(a)=0$ gives the right endpoint of its positive interval as $a_+$ in (H.4). Existence of an admissible $a>L$ consequently requires $a_+>L$.

Conversely, if $\Delta>0$ and $a_+>L$, the budget gap at $a_+$ is strictly positive definite, so $K(a_+)\succ0$. At this endpoint the smaller-$|D|$ site has $K_{**}=c>0$. The positive determinant then forces the other diagonal entry to exceed $c$, so its grounding is strictly positive. Just to the left of $a_+$, both groundings are positive and $a>L$ still holds. No additional hidden inequality for the second grounding remains. This proves the exact feasibility conditions (H.4).

#### H.5. A strict instability direction without equal damping

A feasible triple gives an open interval of allowed $a$. Let
$$
f_i(s)=A_i s-\frac{C_i s}{s+r_i},\qquad C_i=A_i\rho_iR_ix_i>0.
$$
At $s=i\omega$, $f_1=-U_1+i\omega p$, $f_2=-U_2-i\omega q$. The derivative of the characteristic determinant with respect to $s$ is
$$
P_s=q(a-i\omega)f_1'(i\omega)
+p(a+i\omega)f_2'(i\omega).
\tag{H.7}
$$
It is affine in $a$. Its linear coefficient has strictly positive real part. Indeed
$$
\Re\left(\frac{f_1'(i\omega)}p+\frac{f_2'(i\omega)}q\right)
=2\omega^2\left[
\frac{C_1r_1}{p(r_1^2+\omega^2)^2}
+\frac{C_2r_2}{q(r_2^2+\omega^2)^2}
\right]>0.
\tag{H.8}
$$
The equality uses $D_1/p+D_2/q=0$, exactly the imaginary-part cancellation in the scalar Hopf derivative calculation. Thus $P_s$ cannot vanish identically on the feasible interval. Choose a feasible $a$ with $P_s\ne0$.

For independent variations of the two diagonal stiffnesses,
$$
P_{k_1}=q(a-i\omega),\qquad P_{k_2}=p(a+i\omega).
$$
These complex vectors are linearly independent over $\mathbb R$, since $a,\omega,p,q>0$. Choose real $h_1,h_2$ so that
$$
P_{k_1}h_1+P_{k_2}h_2=-P_s.
$$
The implicit-function theorem then gives a root branch with $s'(0)=1$. Small positive variation strictly destabilizes it. Positive grounding, positive coupling and the strict budget gap persist as open conditions. Unlike the original equal-$D$ construction, this argument does not assert that subtracting a scalar multiple of the identity always moves the root right.

#### H.6. From Hopf feasibility to the entire finite-spectrum classification

The RRF law is concave, so the original pure-mode completeness theorem in A.4 applies for every fixed $K$. Therefore any non-Hurwitz finite spectrum implies at least one non-Hurwitz pure-rate combination for that same $K$.

For a fixed pure combination, continuously increase its $x_i$ to finite values with $\rho_i/(1+x_i)<1$. The matrix $K$ and the independent budgets stay fixed, and the realization dimension is fixed. The terminal pure combination is Hurwitz: for $\Re s\ge0$, $s\ne0$, the Hermitian real part of
$$
\frac{M(s)}s=\frac Ks+
\operatorname{diag}\left[
A_i\left(1-\frac{\rho_iR_ix_i}{s+r_i}\right)
\right]
$$
is strictly positive definite. Here $\Re(1/s)\ge0$, and
$$
\Re\left(1-\frac{\rho_iR_ix_i}{s+r_i}\right)
\ge1-\frac{\rho_i}{1+x_i}>0.
$$
At zero, $M(0)=K\succ0$ excludes a root.

If the initial pure combination is non-Hurwitz, root continuity along this compact finite-dimensional parameter path yields a nonzero imaginary-axis root somewhere (or already at its start). All such Hopf configurations were enumerated in H.3–H.4. Thus absence of feasible triples guarantees every pure combination, and hence every finite spectrum, is Hurwitz. Conversely a feasible triple gives strict failure by H.5. This completes Theorem H1.

#### H.7. A fixed-$A$ failure criterion for any finite material list

The following criterion is sufficient for failure with any preassigned positive coefficients; it does not claim to characterize all higher-dimensional failures.

For a material with $\rho_i>1$, write
$$
h_i=(\rho_i-1)/2,\quad
\omega_i^*=R_i h_i^{3/2}\sqrt{1+h_i},\quad
\gamma_i^*=R_i h_i(1+h_i).
\tag{H.9}
$$
At the budget-attaining pure mode $x_i=h_i$ and frequency $\omega_i^*$,
$$
D_i=0,\qquad U_i=B_i.
$$
The local multiplier interval of E.1 is exactly
$$
I_i(\omega_i^*)=\{\gamma_i^*\}.
\tag{H.10}
$$
To prove this, differentiate at fixed $\omega_i^*$:
$$
d_i'(h_i)=-\frac1{1+h_i},\qquad
(u_i-b_i)'(h_i)=-R_i h_i.
$$
Thus $(U_i-B_i)/D_i\to\gamma_i^*$ from the two sign sides. Every legal multiplier must equal this limit; B.4 verifies that this multiplier is legal.

**Theorem H2.** If $\gamma_i^*\notin I_j(\omega_i^*)$ for some second material $j$, then for every fixed pair $A_i,A_j>0$ there is a positive-grounded two-site pure-spectrum system with a strict budget gap and strict instability. Consequently any universally composable fixed-$A$ finite list must satisfy $\gamma_i^*\in I_j(\omega_i^*)$ for all $i$ with $\rho_i>1$ and all $j$.

Choose a finite pure mode at $j$ that strictly violates the multiplier inequality. Its $D_j$ is nonzero: at $D_j=0$ the scalar budget prevents a violation. Choose the pure mode at $i$ on the opposite-sign side of $h_i$ and tending to it. If $D_j>0$, its slope exceeds $\gamma_i^*$; if $D_j<0$, its slope is smaller. In either case the $E$ in H.2 tends to a strictly positive number, and $L$ tends to a finite positive number. Fix a finite $a$ larger than this limit. Then
$$
c=\sqrt{|D_iD_j|}\sqrt{a^2+\omega_i^{*2}}\to0,
$$
while the two diagonal stiffnesses tend respectively to $B_i>0$ and $U_j+|D_j|a>0$. Hence for sufficiently close but distinct modes, both groundings and the budget gap are strict. Choose $a$ in the resulting open feasible interval to avoid the possible simple-root exception and use H.5. Additional sites can be stable grounded nodes; arbitrarily weak positive joining springs preserve all strict inequalities and strict instability if connectedness is required.

A convenient sufficient test follows. If both $\rho_i,\rho_j>1$ and
$$
(\gamma_i^*-\gamma_j^*)
(\omega_i^{*2}-\omega_j^{*2})<0,
\tag{H.11}
$$
then the mismatch occurs. Indeed for $j$ at its own mode $h_j$ but at frequency $\omega_i^*$,
$$
u_j-b_j=\gamma_j^*d_j,\qquad
d_j=\frac{\omega_i^{*2}-\omega_j^{*2}}
{(\gamma_j^*)^2+\omega_i^{*2}}.
$$
Thus $u_j-\gamma_i^*d_j-b_j>0$ exactly under (H.11).

#### H.8. Relation to the complete classification in Part M

Theorem H1 is a complete physical classification for two sites and fixed direct coefficients. Theorem H2 supplies a fixed-$A$ necessity test for arbitrary finite lists. Part M proves that failure of universal composition for a prescribed finite material list is witnessed by a two-site sublist and that failure of the full-frequency interval-intersection condition is detected at a weak site's budget-attainment frequency. These additional equivalences are not assumed in the proofs of H1 or H2.

The elementary congruence observation H.1 is not a new necessity method. The new two-site content is the exact grounding obstruction, its closed elimination and a strict instability perturbation valid without adjustable $A$. These supplement the general dynamic amplitude-law classification; they do not enlarge its general-plant converse into a mechanical-network converse.

### Foundational context: first-order models and friction

A measured relaxation response often has a positive spectral representation, while its individual amplitudes and rates are constrained by the constitutive model. We consider

$$
 h_i(s)=\sum_j p_{ij}\frac{a_i(r_{ij})}{s+r_{ij}},\qquad
 p_{ij}>0,\quad \sum_jp_{ij}=1,\quad r_{ij}>0,
$$

and the characteristic matrix

$$
 M(s)=K+\operatorname{diag}\{A_i s[1-\rho_i h_i(s)]\},
 \qquad K=K^T\succ0,\quad A_i,\rho_i>0.
$$

There are two different stability questions. The first asks whether an entire uncertain spectrum can be tested through pure spectra without changing `rho_i`. The second asks whether sharp scalar stiffness budgets can be combined as a diagonal matrix bound. They have different answers: pure-mode completeness holds for all concave laws in the class studied here, whereas scalar budgets can fail to compose even for those laws.

The roughness-dependent friction law of Norisugi and Noda [1] motivates both questions. Its multistate steady-sliding stability remains a distinct issue from its nonlinear earthquake simulations. In the normalized finite model derived below, its amplitude law is

$$
 a_R(r)=\frac{R}{2}\left(\sqrt{1+4r/R}-1\right).
$$

The aim is to identify the structural reason for spectral reduction and the exact limitation of local-to-network stiffness inference. The results apply to arbitrary finite mode counts. The one-mode robust test is a continuous parameter family, not a finite sampling algorithm. For a scalar mechanical site, pure-mode completeness actually holds for every positive amplitude law, so the two-site failure below is minimal in total site count; this does not assert minimal total state dimension.

The results retained in Parts A–F are organized into three linked statements. First, the residue-rate law determines a precise convex response boundary, and that boundary gives pure-mode, band and dictionary reductions with the original normalization, including feedback around an arbitrary internally stable proper real plant. The full right-half-plane geometry has an exact concavity characterization under the stated differential assumptions. Second, a smooth positive-spring counterexample shows that increasing sublinear amplitudes alone do not ensure pure-mode completeness; its entire continuous pure family is certified, not sampled. Third, for the friction specialization, the sharp scalar envelope has a necessary and sufficient universal composition criterion with an explicit two-node witness whenever it fails. The necessity quantifies over all positive direct coefficients; it does not claim necessity for one preassigned coefficient vector.

The geometric converse is not a converse network theorem for every nonconcave law. The counterexample proves that concavity cannot be omitted from the general network result without replacement. Likewise, the ordering-based stiffness repairs are sufficient certificates, not globally optimal margins. These distinctions are part of the statements.

### Foundational context: earlier related work

Positive spectral representations and their value geometry are classical. Grabovsky [2] treats Stieltjes interpolation and reconstruction through positive measures, including boundary rational representations. Here the probability condition is essential: after changing measure to `dnu=a(r)dmu`, it becomes the weighted constraint `integral a(r)^{-1}dnu=1`. The unrestricted Stieltjes cone does not by itself retain that constitutive normalization. Our geometric results identify the boundary of this particular normalized slice and its consequences for network stability.

Boundary reduction in robust stability is also classical. Yu and Huang [3] give general boundary theorems for complex polynomial families. We use the same zero-exclusion and winding principles, and do not claim those principles or the generic edge theorem as new. The work required here is the exact amplitude-law geometry, the handling of unbounded support and variable realization dimension, and the physically restricted counterexamples. The dictionary theorem keeps the closing edge joining the smallest and largest rate, as required by its cyclic polygon boundary.

Lanzon and Petersen [4] establish a necessary and sufficient stability condition for an interconnection satisfying negative-imaginary hypotheses, expressed through a zero-frequency loop-gain condition. Our stiffness question concerns a different specified family: a positive-grounded spring matrix coupled to normalized local fading-memory responses, with constitutively tied residues and rates. The common-frequency multiplier is a classical cancellation device. The exact claim here is a characterization of when the sharp scalar envelopes work uniformly for this family, together with a witness confined to a positive-grounded two-node spring network when the multiplier intervals separate.

Even closer to the multiplier argument, Jönsson, Kao and Fujioka [8] derive necessary and sufficient Popov-type criteria for symmetrically interconnected systems, and Kao, Jönsson and Fujioka [9] characterize robustness using frequency-response separation for normal interconnections. Their necessity argument already uses local frequency responses with cancelling imaginary parts. Accordingly, neither exact separation nor the two-response cancellation mechanism is claimed as a new general principle here. The distinct statement proved in Part E is its realization under strictly positive grounding, nonpositive off-diagonal spring entries and a strict gap above the exact constitutive scalar budgets, with the direct coefficients explicitly allowed to vary.

Pure distributions as worst cases have precedents in delay equations. Bernard and Crauste [5] study stability under fixed-mean delay distributions. Their uncertainty is an exponential delay transform with a moment constraint; ours is a rate-residue-tied resolvent mixture with a probability constraint and arbitrary heterogeneous finite networks. Scalar positive-memory stability and multistate friction stability also have a long history [6,7]. We include the scalar threshold proof as a foundation for the sharp envelopes and crossing arguments, rather than claiming the basic scalar root-count method as a new contribution.

### Foundational notation and realization scope

Section and theorem numbers inside a named Part are local to that Part. Displayed equation tags carry the Part prefix. An unqualified section reference inside a Part refers to that same Part.

All spectra in a realized system are finite. Zero weights may be deleted, and repeated rates may be combined. If a zero-weight memory state is retained for a fixed dictionary realization, it contributes only a stable factor `s+r`; it does not change right-half-plane or imaginary-axis roots. A system is Hurwitz when every eigenvalue of its finite real state matrix has strictly negative real part. The phrase “robust over a class” means that each finite member is Hurwitz, not that one common spectral gap exists.

A positive-grounded spring matrix has the form `K=D+L`, where `D` is a strictly positive diagonal matrix and `L` is the Laplacian of a graph with nonnegative spring weights. This is a subclass of real symmetric positive definite matrices. Our sufficiency theorems allow the latter class; the instability constructions remain in the former. For friction applications, all stiffnesses are multiplied by a common positive reference sliding speed. Distinct site speeds require a separately justified symmetrization.

The proofs use Schur complements, the intermediate value theorem, strict convexity, the argument principle, Rouché's theorem, root continuity, the analytic implicit-function theorem, and Routh–Hurwitz criteria. These are standard tools. Exact algebraic certificates below are reproducible finite calculations; they supplement the general proofs and do not replace them.

### Part A. Amplitude-law geometry and a smooth counterexample

We study positive finite relaxation spectra with a fixed rate-dependent amplitude law. Concavity of that law gives an exact convex response geometry throughout the nonreal closed right half-plane and preserves the original amplitude when reducing robust Hurwitz stability to pure modes. Constrained bands and discrete dictionaries have explicit two-mode boundary families. Within the monotone sublinear-elasticity class, concavity is equivalent to the full-half-plane convex geometry. A completely specified smooth, strictly increasing sublinear law in a positive-spring two-cell network shows that positivity and monotonicity alone do not preserve pure-mode completeness: every positive pure rate at the uncertain site is stable, while a two-rate mixture has exactly two unstable roots. Finite rational Bernstein and Routh certificates establish the noncompact all-rate claims and justify Gaussian smoothing.

#### A.1. Model and hypotheses

Fix a positive integer `n`, a real symmetric positive definite matrix `K`, and positive numbers `A_i,rho_i`. At site `i`, let `a_i:(0,infinity)->(0,infinity)` be a relaxation-amplitude law and let

$$
\mu_i=\sum_{j=1}^{m_i}p_{ij}\delta_{r_{ij}},\qquad
p_{ij}>0,\quad\sum_jp_{ij}=1,\quad r_{ij}>0.
$$

Define

$$
h_i(s)=\int\frac{a_i(r)}{s+r}\,d\mu_i(r),\qquad
M_\mu(s)=K+\operatorname{diag}\{A_i s[1-\rho_i h_i(s)]\}.
\tag{A.1.1}
$$

All laws and all `rho_i` are fixed when spectra are varied. A state-space realization is

$$
A_i\dot u_i=-(Ku)_i+\sum_jb_{ij}q_{ij},\qquad
\dot q_{ij}=-r_{ij}q_{ij}+r_{ij}\dot u_i,
\quad b_{ij}=A_i\rho_i p_{ij}a_i(r_{ij})/r_{ij}>0.
\tag{A.1.2}
$$

For its real matrix `J_mu`,

$$
\det(sI-J_\mu)=\det(A)^{-1}\prod_{i,j}(s+r_{ij})\det M_\mu(s).
\tag{A.1.3}
$$

Thus zeros of `det M_mu` in the closed right half-plane are precisely non-Hurwitz eigenvalues. There is no zero-frequency eigenvalue, since `M_mu(0)=K`.

Unless stated otherwise, an amplitude law is `C^2`, positive and nondecreasing, obeys

$$
0\le r a'(r)\le a(r),\qquad
\lim_{r\downarrow0}a(r)=0,
\qquad\lim_{r\to\infty}\frac{a(r)}r=0.
\tag{A.1.4}
$$

The differential inequalities mean that the amplitude grows with relaxation rate, but its logarithmic slope lies in `[0,1]`. A concave positive law with the endpoint conditions automatically has these inequalities. This class concerns linear, time-independent relaxation responses. No nonlinear earthquake-nucleation or full elastodynamic conclusion is part of this note.

#### A.2. A sharp structural characterization of full-right-half-plane response convexity

For one law `a` and `s=sigma+i omega`, with `sigma>=0, omega>0`, set

$$
G_s(r)=\frac{(\sigma+r)^2+\omega^2}{a(r)}.
$$

Direct differentiation gives the identity

$$
a(r)^3G_s''(r)
=2[a(r)-(\sigma+r)a'(r)]^2
 +2\omega^2a'(r)^2
 -[(\sigma+r)^2+\omega^2]a(r)a''(r).
\tag{A.2.1}
$$

##### Theorem 2.1 — Concavity gives strict response convexity

If `a''<=0`, then `G_s''>0` for every `r>0`, `sigma>=0`, `omega>0`.

Indeed all terms on the right of (A.2.1) are nonnegative. If `a'!=0`, the second term is positive; if `a'=0`, the first term is `2a^2>0`.

##### Theorem 2.2 — Converse within the elasticity class

Under (A.1.4), if `G_s` is convex for every nonreal `s` in the closed right half-plane, then `a` is concave. Equivalently, within this class, concavity is necessary and sufficient for the whole family of pure response curves to form their convex response boundaries throughout the nonreal closed right half-plane.

To prove necessity, suppose `a''(r_0)>0`. Monotonicity implies `a'(r_0)>0`: otherwise a positive derivative of `a'` at its interior zero would make `a'` negative immediately to the left. Let `E=a-ra'`. Since `E>=0` and `E'=-ra''`, one also has `E(r_0)>0`; equality would violate `E>=0` immediately to the right. Therefore

$$
\sigma_0=\frac{a(r_0)}{a'(r_0)}-r_0>0.
$$

At `sigma=sigma_0`, the first square in (A.2.1) vanishes. As `omega downarrow0`, its right side tends to

$$
-\left(\frac{a(r_0)}{a'(r_0)}\right)^2a(r_0)a''(r_0)<0.
$$

It is consequently negative for some strictly positive `omega`. Convexity fails at a strictly right-half-plane spectral parameter. Taking two nearby rates with the tilted weights in Section 3 exhibits a chord of pure response points outside the purported convex boundary.

**Scope of the converse.** This is a necessary-and-sufficient characterization of the stated *full-half-plane response geometry*. It does not prove that concavity is necessary for every conceivable network's pure-mode robust completeness. A different geometric condition, or another argument, can suffice for a particular network or a larger subclass.

#### A.3. Exact response body and positive finite two-mode implementation

Assume `a` is concave. Write

$$
q_j=\frac{p_j a(r_j)}{(\sigma+r_j)^2+\omega^2},\quad
Q=\sum_jq_j,\quad\pi_j=q_j/Q,\quad r_0=\sum_j\pi_jr_j.
$$

Then

$$
h_\mu(s)=Q(\sigma+r_0-i\omega),\qquad
Q^{-1}=\sum_j\pi_jG_s(r_j).
$$

Strict convexity gives the exact radial representation

$$
h_\mu(s)=\theta\frac{a(r_0)}{s+r_0},\qquad
\theta=\frac{G_s(r_0)}{\sum_j\pi_jG_s(r_j)}\in(0,1].
\tag{A.3.1}
$$

Equality `theta=1` holds exactly for a single support point.

Every `theta in (0,1)` is realized by two positive finite rates at the original amplitude law. Choose any `r_- in (0,r_0)` and vary `r_+>r_0`. Let

$$
\pi_-=(r_+-r_0)/(r_+-r_-),\quad
\pi_+=(r_0-r_-)/(r_+-r_-),\quad
B=\pi_-G_s(r_-)+\pi_+G_s(r_+).
$$

As `r_+ downarrow r_0`, `B -> G_s(r_0)`. As `r_+ -> infinity`, `B -> infinity`, because

$$
G_s(r)/r\sim r/a(r)\longrightarrow\infty.
$$

By continuity, select a finite `r_+` with `B=G_s(r_0)/theta`. The physical probabilities

$$
p_\pm=\pi_\pm G_s(r_\pm)/B
\tag{A.3.2}
$$

are positive and sum to one, and their response is exactly (A.3.1).

Writing `h=u-i v`, the closed response body is zero together with the points satisfying

$$
u,v>0,\quad r_0=\omega u/v-\sigma>0,\quad
\omega(u^2+v^2)\le v a(r_0).
\tag{A.3.3}
$$

Necessity follows from (A.3.1); sufficiency from (A.3.2). Mixing spectra proves convexity. The nonzero boundary is exactly

$$
\gamma_s(r)=a(r)/(s+r),\qquad0<r<\infty.
\tag{A.3.4}
$$

Its argument is strictly increasing with `r`, so it is injective. The endpoint conditions in (A.1.4) make both ends tend to zero. A nontrivial chord between distinct pure points lies in the strict interior by strict Jensen; a nontrivial segment from zero to a nonzero pure point also does. Thus the completed curve is a simple closed, strictly convex boundary.

For real `s=sigma>0`, the positive continuous function `a(r)/(sigma+r)` tends to zero at both ends and has a maximum. Its image is `(0,Hmax]`, so every mixed response at that `s` is already a pure response. Conjugation handles negative imaginary parts.

The construction preserves the response at one selected `s`. It does **not** preserve an entire transfer function, all eigenvalues, or root multiplicities. The selected two rates can depend on `s`.

#### A.4. Transferable robust stability reductions

##### Theorem 4.1 — Unrestricted pure-mode completeness

Let every uncertain amplitude law satisfy the concavity and endpoint hypotheses above. Arbitrary different laws and time scales are permitted at different sites. Then the following are equivalent:

1. Every finite positive spectrum at every uncertain site makes (A.1.2) Hurwitz.
2. Every choice of one positive rate at every uncertain site makes (A.1.2) Hurwitz.

Other sites may carry fixed finite spectra. This version includes the case where only one site is uncertain. If all `n` sites are uncertain, each pure realization has state dimension `2n`, independently of the unbounded state count allowed in the full class. The test still has continuous parameters; there is no finite-grid or polynomial-time claim.

###### Proof for strictly unstable roots

Allow mixed spectra one site at a time. At a chosen site, the determinant is affine in its response:

$$
\det M(s)=\alpha(s)+\beta(s)h(s).
\tag{A.4.1}
$$

Inductively assume that with the previously mixed sites fixed, all pure choices at the remaining sites have no strictly right-half-plane root. At nonreal `Re s>0`, the determinant is zero-free on the pure boundary (A.3.4). It is also zero-free at its zero-response endpoint. Otherwise the analytic determinant obtained by omitting that site's response would have a strictly unstable zero; uniform analytic convergence as `r -> infinity` and Rouche's theorem on a small right-half-plane disk would give such a zero for a sufficiently large finite pure rate. The limiting determinant is not identically zero because its leading behavior is `det(A)s^n`.

Move `s` horizontally to `s+T`. Every boundary determinant remains nonzero. Uniformly over all rates,

$$
\sup_{r>0}|a(r)/(s+T+r)|\longrightarrow0\quad(T\to\infty).
\tag{A.4.2}
$$

For completeness, split at a large `L`: for `r>=L`, use `a(r)/r<epsilon`; for `r<=L`, use `a(r)<=a(L)` and `Re(s+T)>=T`. Thus the normalized matrix becomes uniformly close to the identity. Its determinant loop has winding zero for large `T`, and hence at the original `s`. An affine function with a zero inside a simple convex boundary would have winding plus or minus one. If `beta=0`, the function is a nonzero constant. In either case it is zero-free throughout the response body. At real `s>0`, pure representability in Section 3 gives the same result immediately. Induction proves equivalence of existence of strictly unstable roots.

###### Imaginary-axis boundary, including degenerate roots

Assume every boundary-family model is Hurwitz. A hypothetical mixed-system root `s_0=i omega`, `omega!=0`, is processed site by site. If the local response is an interior point and `beta(s_0)!=0`, the target `-alpha(s)/beta(s)` stays inside the changing response body for `s=s_0+epsilon`, small `epsilon>0`. One can see this without a regularity assumption on the body: select a finite polygon of pure response points with the target strictly inside it at `s_0`; continuity of its vertices and the target preserves containment. This gives a finite-spectrum strictly unstable system, contradicting the already proved half-plane exclusion.

If `beta(s_0)=0`, the root forces `alpha(s_0)=0`; replacing this site by any pure spectrum preserves the same root. Repeating either reaches the previous contradiction or leaves a system pure at every uncertain site, with all other spectra fixed, carrying the imaginary-axis root. Zero frequency is excluded by `K>0`. No simple-root or transverse-crossing assumption is needed.

##### Theorem 4.2 — Prescribed bands and dictionaries

The same proof gives two exact constrained-support versions.

* For a prescribed closed rate band `[l_i,u_i]` with `0<l_i<=u_i<infinity` (a singleton is a fixed pure site), the full robust class is equivalent to the boundary family consisting of a single rate anywhere in the band **or** a mixture of the two band endpoints.
* For a fixed finite ordered dictionary `r_i1<...<r_im`, the full probability-simplex uncertainty is equivalent to mixtures on the cyclically adjacent pairs `(r_i1,r_i2),...,(r_i,m-1,r_im),(r_im,r_i1)`, including pure endpoints.

At a nonzero imaginary-axis root, any response already on the restricted hull boundary is first replaced by its corresponding boundary spectrum, preserving the determinant; only an interior response needs the cofactor perturbation argument. The reason is geometric: the restricted response hull is respectively a strictly convex arc capped by its endpoint chord, or an ordered convex polygon. The physical spectra parametrizing these edges are independent of `s`, so the same winding homotopy applies. The last-to-first dictionary edge is essential. One-point dictionaries are fixed; two-point dictionaries already equal their edge family. At real `s>0`, the continuous pure band or the piecewise linear chain of ordered dictionary responses covers the full scalar response interval.

These are identifications of the exact boundary families for this amplitude class, using classical boundary-filling reasoning. They do not assert that generic robust-control edge theorems are new.

##### Theorem 4.3 — Internally stable proper plants

###### Setting and theorem

Let
$$
P(s)=D_P+C_P(sI-A_P)^{-1}B_P
$$
be a real, proper, square `m`-input/`m`-output plant with a specified finite realization of state dimension `N`, and assume **`A_P` is Hurwitz**. Transfer stability alone would not exclude hidden unstable plant states. Close the positive feedback loop `v=H(s)y`, `y=P(s)v`, where
$$
H(s)=\operatorname{diag}\{\rho_i h_i(s)\},\qquad
h_i(s)=\sum_jp_{ij}\frac{a_i(r_{ij})}{s+r_{ij}},
\quad \rho_i,r_{ij},p_{ij}>0,\quad\sum_jp_{ij}=1.
\tag{A.GP.1}
$$

Fix a subset `S` of uncertain channels; all other channels retain fixed finite spectra. For `i in S`, assume `a_i` is positive, nondecreasing, concave and `C^2` on `(0,infinity)`, with `a_i(0+)=0` and `a_i(r)/r->0` as `r->infinity`. The laws, plant and all `rho_i` remain fixed.

**Theorem.** Internal Hurwitz stability of every allowed finite-spectrum feedback realization is equivalent to stability of every member of the following boundary family, with independent choices at the uncertain channels:

1. Unrestricted positive rates: one positive finite rate per uncertain channel.
2. Prescribed bands `0<l_i<=u_i<infinity`: a single rate in the band or a mixture of its endpoints.
3. Prescribed finite ordered dictionaries: mixtures on cyclically adjacent rate pairs, including the last-to-first pair and pure endpoints.

Singleton bands and dictionaries are fixed; a two-point dictionary already equals its edge family. Other channels remain fixed in every comparison. The unrestricted pure realizations have state dimension `N+|S|+sum_{i notin S} m_i`; this is not a claim about the dimension of the continuous parameter family or a uniform decay margin.

###### Proof

Assume every boundary-family feedback realization is internally Hurwitz.

**Internal realization and characteristic identity.** Write the diagonal memory realization as `H=C_H(sI-A_H)^{-1}B_H`, with `A_H=-diag(r_ij)`. It is strictly proper, so the feedback is well posed for any `D_P`; its state matrix is
$$
J_{\rm cl}=\begin{pmatrix}
A_P&B_PC_H\\ B_HC_P&A_H+B_HD_PC_H
\end{pmatrix}.
$$
Schur complementation and the determinant lemma give
$$
\det(sI-J_{\rm cl})
=\det(sI-A_P)\prod_{i,j}(s+r_{ij})\,\Delta(s),
\qquad \Delta(s)=\det[I-P(s)H(s)].
\tag{A.GP.2}
$$
This identity first holds away from the stable plant and memory poles and extends after clearing denominators. Both prefactors are nonzero on the closed right half-plane. Thus closed-loop non-Hurwitz eigenvalues are exactly zeros of `Delta` there, including multiplicities; hidden states introduce no missing instability. Zero-weight endpoint states, if retained, contribute stable factors only.

**Response geometry.** For `s=sigma+i omega`, `sigma>=0`, `omega>0`, put `G_s(r)=((sigma+r)^2+omega^2)/a(r)`. Direct differentiation gives
$$
a^3G_s''=2[a-(\sigma+r)a']^2+2\omega^2(a')^2
-[(\sigma+r)^2+\omega^2]aa''>0.
\tag{A.GP.3}
$$
For the tilted weights `q_j=p_j a(r_j)/|s+r_j|^2`, `pi_j=q_j/sum q`, and `r_0=sum pi_j r_j`, one obtains
$$
h(s)=\theta\frac{a(r_0)}{s+r_0},\qquad
\theta=\frac{G_s(r_0)}{\sum_j\pi_jG_s(r_j)}\in(0,1].
\tag{A.GP.4}
$$
Equality holds only at a single support point. Every `0<theta<1` is attainable with two positive finite rates: fix `r_-<r_0`, choose tilted two-point probabilities with mean `r_0`, and vary `r_+>r_0`. Their mean of `G_s` runs continuously from `G_s(r_0)` to infinity because `G_s(r)/r->infinity`; choose the required value and recover `p_j` proportional to `pi_j G_s(r_j)`.

Consequently the curve `a(r)/(s+r)`, completed by zero at both endpoints, is a strictly convex Jordan boundary. Its argument is strictly increasing with `r`. Restriction to a closed band gives its arc and endpoint chord; restriction to a dictionary gives the polygon with cyclic adjacent edges. All these boundary families have physical parametrizations independent of `s`. Genuine interior points admit a containing finite polygon of pure response points.

**Strict right-half-plane exclusion.** Allow mixed uncertain channels one at a time. With other responses fixed,
$$
\Delta(s)=\alpha(s)+\beta(s)h_i(s)
\tag{A.GP.5}
$$
is affine in the selected response. Inductively, every boundary choice has no right-half-plane zero. For unrestricted support, its additional zero-response endpoint is also zero-free there: otherwise uniform analytic convergence as a pure rate tends to infinity and Rouché's theorem would produce a right-half-plane zero for a finite boundary rate. The limiting function is not identically zero, since it tends to one on the positive real axis at infinity.

At a nonreal `Re s>0`, move `s` horizontally to `s+T`. Boundary determinants remain nonzero. Properness makes `P(s+T)` bounded, while
$$
\sup_{r>0}\left|\frac{a_i(r)}{s+T+r}\right|\longrightarrow0.
\tag{A.GP.6}
$$
To verify this limit, use `a_i(r)/r<epsilon` for large `r`, and boundedness of `a_i` on the remaining finite interval. Fixed finite memory responses also vanish. Hence the determinant boundary loop tends uniformly to one and has winding zero. A nonconstant affine map with a zero inside a convex Jordan boundary would instead have winding number of absolute value one; a constant nonzero map has no zero. Thus no interior response introduces a right-half-plane root. Degenerate boundary families are already the full local uncertainty. Induction fills all uncertain channels.

**The nonnegative real axis, including zero.** At a fixed real `s=sigma>=0`, the function `a_i(r)/(sigma+r)` is continuous. Any finite average is therefore attained at a pure rate between the smallest and largest support rates, also within a prescribed band. For a dictionary, its closed polygonal boundary maps to a connected real interval containing every vertex value, hence covers every finite average. At `sigma=0` specifically, concavity gives that `a_i(r)/r` is nonincreasing, so the dictionary's first/last edge suffices. Replacing uncertain channels successively preserves `Delta(sigma)` and yields a boundary-family zero, contradicting its Hurwitz assumption. Unlike the mechanical specialization, no assumption `P(0)=0` is needed.

**Nonzero imaginary roots.** Suppose a mixed system has `Delta(i omega)=0`. Process uncertain channels sequentially. If the selected response already lies on its allowed hull boundary, replace its spectrum by the corresponding boundary spectrum, preserving `Delta(i omega)`. Only an interior response requires the following branches. If `beta(i omega)!=0`, the target `-alpha(s)/beta(s)` remains inside its response body at `s=i omega+epsilon`, for sufficiently small positive `epsilon`: choose a finite polygon containing the original target strictly, and use continuity of its vertices and target. Its finite convex representation then produces a strictly unstable allowed spectrum, already excluded above. If `beta(i omega)=0`, also `alpha(i omega)=0`, and replacing that channel by any boundary member preserves the root. Repetition either yields the previous contradiction or an entirely boundary-family realization with the same imaginary root. Negative frequencies follow by reality. This proves the sufficient direction; necessity follows because every boundary model is an allowed spectrum. No simple-root assumption is used.

###### Mechanical specialization

For `K=K^T>0` and positive diagonal `A`, set
$$
P(s)=(K+sA)^{-1}sA=(sI+A^{-1}K)^{-1}sI.
\tag{A.GP.7}
$$
It has the internally stable realization `A_P=-A^{-1}K`, `B_P=-A^{-1}K`, `C_P=I`, `D_P=I`; stability follows by similarity of `A^{-1}K` to `A^{-1/2}KA^{-1/2}>0`. Moreover,
$$
K+sA-sA H(s)=(K+sA)[I-P(s)H(s)].
\tag{A.GP.8}
$$
Thus the positive relaxation network is a special case of the theorem. The extension uses classical affine boundary and zero-exclusion arguments; its constitutive content is the concave response geometry and the preservation of the prescribed amplitudes and spectral support restrictions.


#### A.5. Genuinely different amplitude laws covered by the theorem

All constants below are positive.

1. **Power growth:** `a(r)=c r^p`, `0<p<1`. Here `a''=c p(p-1)r^(p-2)<0`. The high-real-frequency bound is explicit:
   $$
   \sup_{r>0}\frac{c r^p}{\sigma+r}
   =c p^p(1-p)^{1-p}\sigma^{p-1},\quad\sigma>0.
   $$
2. **Saturating amplitudes:** `a(r)=c r/(r+d)`. Its second derivative is `-2cd/(r+d)^3<0`, and the high-rate amplitude tends to the finite value `c`.
3. **Logarithmic amplitudes:** `a(r)=c log(1+r/d)`, with second derivative `-c/(r+d)^2<0`. This is not a quadratic change of the RRF law.
4. **RRF inverse-quadratic amplitude:** `a(r)=R( sqrt(1+4r/R)-1 )/2`. It is the specific substitution `r=R x(1+x), a=Rx` used in the original friction model.
5. Positive finite sums of any of these laws retain concavity, positivity and the endpoint conditions. Different sites need not use the same sum or the same exponents.

These are mathematically distinct positive-relaxation response classes. A claim that a particular material obeys one of them needs independent physical evidence; none is inferred solely from this theorem.

#### A.6. Why positivity, monotonicity and sublinear elasticity alone are insufficient

##### 6.1 An explicit smooth rational law whose response curve is not convex

Consider

$$
a(r)=\frac{r}{1+r}+\frac{3r^3}{(1+r)^3}
=\frac{r(4r^2+2r+1)}{(1+r)^3}.
\tag{A.6.1}
$$

It satisfies

$$
a'=\frac{10r^2+2r+1}{(1+r)^4}>0,
\quad a-ra'=\frac{r^2(2r-1)^2}{(1+r)^4}\ge0,
\quad a''=-\frac{2(2r-1)(5r-1)}{(1+r)^5}.
$$

Thus all hypotheses (A.1.4) hold, but it is convex on `(1/5,1/2)`. At `r_0=1/3` and `s_0=1/225+i/100`,

$$
G_{s_0}''(r_0)=-3363011/25721250<0.
$$

For the rational neighboring rates `r_\pm=1/3 +/-1/100`, the exact Jensen discrepancy is

$$
\frac{G_{s_0}(r_-)+G_{s_0}(r_+)}2-G_{s_0}(1/3)
=-\frac{1977590591}{302742654926880}<0.
\tag{A.6.2}
$$

This is an explicit geometric counterexample, not by itself a network-instability counterexample. The latter is supplied next.

##### 6.2 A positive-spring network with every pure rate stable but a mixture unstable

Set

$$
K=\begin{pmatrix}709/50&-146/25\\-146/25&123/20\end{pmatrix},
\qquad A=\operatorname{diag}(1,227/50).
\tag{A.6.3}
$$

The intersite spring is `146/25`; the two grounding springs are `417/50` and `31/100`, all strictly positive. In particular `det K=265507/5000>0`.

The second site is fixed, with rate `r_2=47/250` and coefficient `c_2=15/4` in

$$
M_{22}(s)=k_2+A_2s-c_2s/(s+r_2).
$$

It can itself be embedded in a concave amplitude law, for example `rho_2=1` and

$$
a_2(r)=\frac{2c_2}{A_2}\frac{r}{r+r_2},
$$

whose value at the fixed rate gives `A_2 a_2(r_2)=c_2`.

Only the first site's spectrum is uncertain; `A_1=rho_1=1`. Let

$$
l=1/50,\quad h=47/100,\quad L=367/100,\quad H=339/50,
\quad m=Lh/H=17249/67800.
$$

Define the continuous piecewise amplitude

$$
a_0(r)=\begin{cases}
(L/l)r,&0<r\le l,\\
L,&l\le r\le m,\\
(H/h)r,&m\le r\le h,\\
H,&r\ge h.
\end{cases}
\tag{A.6.4}
$$

It is positive, nondecreasing, satisfies `r a_0'<=a_0` wherever differentiable, vanishes at zero and is sublinear at infinity. The plateau-to-rising-line corner makes it nonconcave. The following exact certificate establishes much more than stability at two endpoints:

> For **every positive real pure rate** `r` and every multiplier `q in [99999/100000,100001/100000]`, the first-site coefficient `q a_0(r)` gives a Hurwitz network.

Here and below a multiplier is allowed to vary independently at every rate. This is not a grid-sampled assertion.

For clarity, set `k_1=709/50`, `k_2=123/20`, `c=146/25`, and write

$$
d_1=k_1+r-q a_0(r),\quad
d_2=r_2+(k_2-c_2)/A_2,\quad
e_1=k_1r,\quad e_2=k_2r_2/A_2,\quad T=c^2/A_2.
$$

The monic pure characteristic polynomial is

$$
P_r(s)=s^4+B s^3+C s^2+D s+E,
$$

where

$$
B=d_1+d_2,\quad C=d_1d_2+e_1+e_2-T,
$$
$$
D=d_1e_2+d_2e_1-T(r+r_2),\quad
E=(k_1k_2-c^2)rr_2/A_2.
\tag{A.6.5}
$$

Equivalently, writing `g=q a_0(r)`, every coefficient is explicit:

$$
\begin{aligned}
B&=r-g+\frac{422692}{28375},\\
C&=\frac{422692}{28375}r-\frac{40669}{56750}g
  +\frac{4120473}{1418750},\\
D&=\frac{4120473}{1418750}r-\frac{5781}{22700}g
  +\frac{12478829}{5675000},\\
E&=\frac{12478829}{5675000}r.
\end{aligned}
$$

The exact inequalities certified in Appendix A are

$$
B,C,D,E/r>0,\qquad
\Delta_2=BC-D>0,\qquad
\Delta_3=BCD-D^2-B^2E>0.
\tag{A.6.6}
$$

The quartic Routh first column is `1,B,Delta_2/B,Delta_3/Delta_2,E`. For `r>0` the inequalities above make every entry positive and give the strict quartic Routh-Hurwitz conditions. Appendix A covers the entire rate axis by its four pieces, including its unbounded tail; it also covers the full multiplier interval. Thus it proves the quantified pure-family claim without asserting a uniform decay rate as `r downarrow0`.

Now take at site 1 the two rates `l,h` with weights `1/10,9/10`. At the unperturbed law (A.6.4), the monic characteristic polynomial is

$$
\begin{aligned}
P_{\rm mix}(s)={}&s^5+\frac{2024303}{227000}s^4
+\frac{599576383}{113500000}s^3
+\frac{10802470733}{5675000000}s^2\\
&+\frac{58438865123}{56750000000}s
+\frac{586504963}{28375000000}.
\end{aligned}
\tag{A.6.7}
$$

The first column of its Routh table, in descending powers, is

$$
1,\quad \frac{2024303}{227000},\quad
\frac{1164681053708229}{229758390500000},\quad
\frac{23512485425584120540241}{244798702955340725000000},
$$
$$
-\frac{84664516988026267866286357473657}{1334333547901898840658676750000000},\quad
\frac{586504963}{28375000000}.
\tag{A.6.8}
$$

Its signs are `+,+,+,+,-,+`, so there are exactly two strictly right-half-plane roots. All coefficients of (A.6.7) are positive, excluding positive real roots, so these form a nonreal conjugate pair.

The same root count is certified in Appendix B when the two endpoint amplitudes are independently multiplied by any `q_l,q_h in [99999/100000,100001/100000]`. In particular the instability is not an equality or a numerically unresolved near-zero crossing.

##### 6.3 An explicit C-infinity law with the same all-rate counterexample

The corners in (A.6.4) are not needed. Put

$$
f(t)=\log a_0(e^t),\qquad
\delta=10^{-6},\qquad
f_\delta(t)=\int_{\mathbb R}f(t+\delta z)\frac{e^{-z^2/2}}{\sqrt{2\pi}}\,dz,
\qquad a_\delta(r)=e^{f_\delta(\log r)}.
\tag{A.6.9}
$$

This is a fully specified smooth amplitude law, with no undetermined sufficiently-small parameter.

The piecewise-affine function `f` has slopes `1,0,1,0`; it is globally 1-Lipschitz. Therefore

$$
|f_\delta(t)-f(t)|\le\delta\mathbb E|Z|<\delta,
\qquad e^{-\delta}<a_\delta(r)/a_0(r)<e^\delta.
\tag{A.6.10}
$$

The elementary inequalities `e^delta<=1/(1-delta)` and `e^-delta>=1-delta` show that the relative multiplier in (A.6.10) lies strictly inside the interval certified in (A.6.6) and Appendix B.

Gaussian convolution is smooth. Its derivative is a positive weighted average of a function taking both values zero and one on sets of positive measure. Since the Gaussian density is everywhere positive,

$$
0<f_\delta'(t)<1\quad\text{for every finite }t.
$$

Consequently `a_delta'(r)>0` and `r a_delta'(r)<a_delta(r)` for every `r>0`. The endpoint limits in (A.1.4) already follow from (A.6.10). They can also be identified explicitly, so no unbounded-tail regularity is hidden in the smoothing. Set `t_l=log l`, `t_h=log h`, and `C=log(L/l)`. The piecewise function satisfies

$$
|f(t)-(t+C)|\le(t-t_l)_+,\qquad
|f(t)-\log H|\le(t_h-t)_+.
$$

For the first estimate, both sides vanish for `t<=t_l` and the difference has derivative in `[-1,0]` afterward. The second follows similarly from the constant upper branch and the 1-Lipschitz property. Hence for `t<t_l`, with `u=(t_l-t)/delta>0`,

$$
|f_\delta(t)-(t+C)|
\le\delta\mathbb E(Z-u)_+
=\delta\{\phi(u)-u[1-\Phi(u)]\}
\le\delta\phi(u)\longrightarrow0.
$$

For `t>t_h`, the same Gaussian-tail estimate, with `u=(t-t_h)/delta`, gives `|f_delta(t)-log H|<=delta phi(u)->0`. Thus

$$
\lim_{r\downarrow0}\frac{a_\delta(r)}r=L/l,
\qquad \lim_{r\to\infty}a_\delta(r)=H.
$$

Here `phi` and `Phi` are the standard normal density and distribution function. In particular `a_delta(0+)=0` and `a_delta(r)/r->0` at infinity.

It is also directly nonconcave. Let `t_l=log l,t_m=log m,t_h=log h`, and let `phi` denote the standard Gaussian density. At the middle corner,

$$
f_\delta''(t_m)
=\delta^{-1}\{\phi(0)-\phi((t_l-t_m)/\delta)-\phi((t_h-t_m)/\delta)\}.
$$

Both ratios `m/l` and `h/m=678/367` exceed `7/4>sqrt(e)`, so the distances `t_m-t_l` and `t_h-t_m` exceed `1/2`. The sum of the two Gaussian tail terms is therefore at most `2 phi(0) exp[-1/(8 delta^2)]<phi(0)/2`. Since `phi(0)>1/3`, it follows that `f_delta''(t_m)>1/(6delta)>1/4`. Since

$$
a_\delta''(r)=\frac{a_\delta(r)}{r^2}
\{f_\delta''(\log r)+f_\delta'(\log r)^2-f_\delta'(\log r)\},
$$

and `u^2-u>=-1/4`, one has `a_delta''(m)>0`.

Finally, apply the uniform relative-amplitude certificates: **every positive pure rate at site 1 remains Hurwitz for this C-infinity law, while the two-rate mixture remains strictly unstable**. The proof does not invoke a uniform Hurwitz spectral gap on the noncompact rate axis; it uses the rate-dependent normalized Routh inequalities on that entire axis. Site 2 remains a fixed positive relaxation.

This is an actual positive-spring network counterexample to dropping all geometric structure and retaining only positive amplitude, strict monotonicity, sublinear elasticity and the endpoint conditions. It does not establish that concavity is the unique necessary condition for pure-mode completeness in all networks.

#### A.7. A separate imaginary-axis geometric boundary

At `sigma=0`, formula (A.2.1) becomes

$$
a^3G_{i\omega}''=C_0(r)+\omega^2 C_1(r),
$$
$$
C_0=2(a-ra')^2-r^2aa'',\qquad C_1=2a'^2-aa''.
\tag{A.7.1}
$$

At any fixed `r`, nonnegative curvature for every `omega>0` is equivalent to `C_0>=0` and `C_1>=0`. Strict positivity for every `omega>0` follows when they are not simultaneously zero. Vanishing second derivatives at isolated points require separate treatment before equating this differential statement with strict convexity of the entire curve.

For the rational law (A.6.1), at `r=1/3`,

$$
C_0=-113/32768,\qquad C_1=49599/32768,
$$

so its imaginary-axis geometry also fails at small frequencies. Conditions (A.7.1) can be weaker than concavity. Their dynamic role does not follow from the full-half-plane argument. Part G proves that these imaginary-axis conditions exactly characterize universal pure-mode completeness for general internally stable proper real plants, using a separate zero-exclusion proof and an actual counterexample realization for every failure.

#### A.8. Exact-arithmetic reproducibility

The exact polynomial identities and certificates are independently reproducible with the accompanying Python/SymPy scripts. They are finite rational arithmetic certificates for the inequalities explicitly stated here, not substitutes for the proofs of convexity, spectral equivalence or smoothing. Those proofs are given above.

* [verify_structural_identities.py](reproduction/structural/verify_structural_identities.py) verifies (A.2.1), (A.7.1), the rational nonconvexity values, explicit quartic coefficients and rational smoothing bounds. Its results are in [STRUCTURAL_IDENTITY_CHECKS.json](reproduction/structural/STRUCTURAL_IDENTITY_CHECKS.json).
* [certify_piecewise_counterexample.py](reproduction/structural/certify_piecewise_counterexample.py) generates the unperturbed all-rate and mixed-root certificate.
* [certify_smoothing_box.py](reproduction/structural/certify_smoothing_box.py) generates the stronger all-rate multiplicative-uncertainty and two-endpoint mixed-root certificate used for (A.6.9).
* [PIECEWISE_COUNTEREXAMPLE_CERTIFICATE.json](reproduction/structural/PIECEWISE_COUNTEREXAMPLE_CERTIFICATE.json) and [SMOOTHING_BOX_CERTIFICATE.json](reproduction/structural/SMOOTHING_BOX_CERTIFICATE.json) retain every exact Bernstein coefficient, interval and polynomial.

#### Appendix A. Exact all-rate certificate and arithmetic convention

For a polynomial on a rectangle, substitute `r=L+(U-L)t` and `q=q_-+(q_+-q_-)u`, and write it as `sum c_kl t^k u^l`, with degrees `n,m`. Its tensor Bernstein coefficients are exactly

$$
b_{ij}=\sum_{k\le i,\ell\le j}c_{k\ell}
\frac{\binom{i}{k}}{\binom{n}{k}}
\frac{\binom{j}{\ell}}{\binom{m}{\ell}}.
\tag{A.A.1}
$$

The Bernstein basis is nonnegative and sums to one. A positive minimum of these rational coefficients proves strict positivity throughout the rectangle. Each line below gives the exact minimum of the coefficients obtained from (A.6.5)-(A.6.6) and (A.A.1); all individual coefficients are also retained in the JSON certificate.

Throughout this appendix `q` ranges over `[99999/100000,100001/100000]`. In the high-rate piece, use `r=h+t/(1-t)` and multiply each polynomial of `r`-degree `d` by `(1-t)^d`; the displayed intervals are then intervals of `t`. Positivity on `[0,1]` proves positivity for every finite `r>=h`, while also controlling the limiting leading coefficient. `E/r` is checked separately, so no positive margin at `r=0` is misreported for `E` itself.

| Piece | Inequality | Rate interval (or high-piece t interval) | Exact minimum Bernstein coefficient |
| --- | --- | --- | --- |
| low | b | [0, 1/50] | 25529776691/2270000000 |
| low | c | [0, 1/50] | 324698774477/567500000000 |
| low | d | [0, 1/50] | 300173851973/227000000000 |
| low | e_over_r | [0, 1/50] | 12478829/5675000 |
| low | delta2 | [0, 1/50] | 6586000594292405315607/1288225000000000000000 |
| low | delta3 | [0, 1/50] | 350281145162376918782758414842611/292427075000000000000000000000000 |
| plateau | b | [1/50, 17249/67800] | 25529776691/2270000000 |
| plateau | c | [1/50, 17249/67800] | 324698774477/567500000000 |
| plateau | d | [1/50, 17249/67800] | 300173851973/227000000000 |
| plateau | e_over_r | [1/50, 17249/67800] | 12478829/5675000 |
| plateau | delta2 | [1/50, 17249/67800] | 6586000594292405315607/1288225000000000000000 |
| plateau | delta3 | [1/50, 26741/542400] | 2766127368413391699879670266658061210609/11392438029379425000000000000000000000000 |
| plateau | delta3 | [26741/542400, 925/14464] | 12022234372804289952726379669025620771/210971074618137500000000000000000000000 |
| plateau | delta3 | [925/14464, 21317/271200] | 11639673348945238383249620291016243067/421942149236275000000000000000000000000 |
| plateau | delta3 | [21317/271200, 3721/27120] | 759492840718821206289938969539856301409/11392438029379425000000000000000000000000 |
| plateau | delta3 | [3721/27120, 17249/67800] | 23649390141655325294843032868709142733009/11392438029379425000000000000000000000000 |
| rise | b | [17249/67800, 47/100] | 9745753047/1135000000 |
| rise | c | [17249/67800, 47/100] | 781857280147703/192382500000000 |
| rise | d | [17249/67800, 47/100] | 208528505041/113500000000 |
| rise | e_over_r | [17249/67800, 47/100] | 12478829/5675000 |
| rise | delta2 | [17249/67800, 47/100] | 13364746104221657197823/322056250000000000000 |
| rise | delta3 | [17249/67800, 47/100] | 1627181715262793235730926375743/36553384375000000000000000000000 |
| high | b | [0, 1] | 1 |
| high | c | [0, 1] | 1432054113209/283750000000 |
| high | d | [0, 1] | 208528505041/113500000000 |
| high | e_over_r | [0, 1] | 12478829/5675000 |
| high | delta2 | [0, 1] | 422692/28375 |
| high | delta3 | [0, 1] | 1627181715262793235730926375743/36553384375000000000000000000000 |

#### Appendix B. Mixed-root certificate under the smoothing uncertainty

Write the monic mixed polynomial as `s^5+B s^4+C s^3+D s^2+E s+F`. Its coefficients are obtained exactly from

$$
[(s+k_1)(s+l)(s+h)-s\{q_l L(s+h)/10+9q_h H(s+l)/10\}](s^2+d_2s+e_2)
\quad-T(s+l)(s+h)(s+r_2).
$$

Let `Delta_j` be the leading principal minors of the Hurwitz matrix

$$
\begin{pmatrix}B&D&F&0\\1&C&E&0\\0&B&D&F\\0&1&C&E\end{pmatrix}.
$$

The following table proves `B,F,Delta_2,Delta_3,-Delta_4>0` for every independent pair `q_l,q_h` in the same multiplier interval. Formula (A.A.1), now applied to the two multiplier variables, is the exact arithmetic convention. The Routh first column is `1,B,Delta_2/B,Delta_3/Delta_2,Delta_4/Delta_3,F`; hence its signs remain `+,+,+,+,-,+` and it has exactly two right-half-plane roots.

| Polynomial | Exact minimum tensor Bernstein coefficient |
| --- | --- |
| leading_b | 202428831537/22700000000 |
| constant_f | 586504963/28375000000 |
| Delta2 | 11646613999792414694801451/257645000000000000000000 |
| Delta3 | 634684200593459439174552619315337429793/146213537500000000000000000000000000000 |
| minus_Delta4 | 9112159430150336698431186203218175330969013155312849/33190473012500000000000000000000000000000000000000000 |

### Part B. Friction normalization and the sharp scalar budget

#### B.1. Linearization and units

Take a steady sliding speed $V_*>0$, positive roughness amplitudes $y_j^*$,
and $S_*=(\sum_jk_j^2(y_j^*)^2)^{1/2}>0$. Linearizing the constitutive
equations (5), (11), and (21) of Norisugi–Noda, DOI
[10.1029/2025JB033580](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025JB033580),
gives, with $v=\delta V/V_*$,
$$
 \delta\tau(s)=\left[A-\sum_j\frac{b_jr_j}{s+r_j}\right]v(s),
$$
Indeed the linearized modal equation is
$(s+r_j)\delta y_j=-\alpha k_jy_j^*V_*v$, while
$\delta S=S_*^{-1}\sum_jk_j^2y_j^*\delta y_j$. Substituting the
modal response into the derivative $\delta\Phi=\sigma c\,\delta S$
gives the displayed coefficient because
$\alpha k_jV_*/r_j=1/(1+x_j)$.
where
$$
 x_j=\frac{\beta k_j}{\alpha V_*},\quad
 R=\frac{(\alpha V_*)^2}{\beta},\quad
 p_j=\frac{k_j^2(y_j^*)^2}{S_*^2},\quad
 C=\sigma cS_*,\quad \rho=C/A,
$$
$$
 r_j=R x_j(1+x_j),\qquad b_j=A\rho p_j/(1+x_j).
$$
For the unmodified logarithmic direct effect, $A=a\sigma$. For Eq. (27),
the linearized coefficient is $A=a\sigma V_c/(V_*+V_c)$. Adding a
quasi-dynamic radiation term $\eta\delta V$ replaces this coefficient
by $A+\eta V_*$ and changes $\rho=C/A$ accordingly.

With a static spring stress perturbation $-K_{\rm phys}\delta u$, the
scalar characteristic equation is
$$
 F_k(s)=k+A s-\sum_j\frac{b_jr_js}{s+r_j}=0,
 \qquad k=V_*K_{\rm phys}>0.\tag{B.S1}
$$
Thus the stiffness budgets below apply to the speed-multiplied stiffness
$k$; divide by $V_*$ to obtain physical spring stiffness. The matrix
version has symmetric stiffness in these units only when a common reference
sliding speed is used, or when a separately justified symmetrization has been
made. This appendix does not silently assume independent site speeds preserve
symmetry.

#### B.2. Exact scalar stability threshold for a fixed positive spectrum

Assume $A,k>0$ and finitely many $r_j,b_j>0$. Repeated rates can first
be combined. Multiply (B.S1) by $\prod_j(s+r_j)$ to get the characteristic
polynomial of the finite memory realization.

**Theorem S1.** If $\sum_jb_j\le A$, the system is Hurwitz for every
$k>0$. If $\sum_jb_j>A$, there is one $\omega_c>0$ satisfying
$$
 A=\sum_j\frac{b_jr_j^2}{r_j^2+\omega_c^2}.
$$
Define
$$
 k_c=\sum_j\frac{b_jr_j\omega_c^2}{r_j^2+\omega_c^2}>0.
$$
Then the system is Hurwitz exactly for $k>k_c$; at $k=k_c$ it has
a simple pair $\pm i\omega_c$, all other roots strictly negative; for
$0<k<k_c$ it has exactly two roots in the open right half-plane, counted
with multiplicity.

##### Proof

For $\sum b_j\le A$ and $\Re s\ge0$, $s\ne0$,
$$
 \Re\left[A-\sum_j\frac{b_jr_j}{s+r_j}\right]>0,
$$
because $\Re[r_j/(s+r_j)]<1$ at every nonzero point in that closed
half-plane. Also $\Re(k/s)\ge0$. Thus $F_k(s)/s\ne0$, and
$F_k(0)=k>0$.

When $\sum b_j>A$, the equation defining $\omega_c$ has a unique
positive solution by strict monotonicity. Direct calculation gives the exact
factorization
$$
 F_{k_c}(s)=(s^2+\omega_c^2)H(s),\qquad
 H(s)=\sum_j\frac{b_jr_j^2}{(r_j^2+\omega_c^2)(s+r_j)}.\tag{B.S2}
$$
The numerator of $H$ has only real negative zeros, one between each
successive pair of its negative poles: the derivative of $H$ is strictly
negative on every real interval between poles and its one-sided pole limits
have opposite signs. This establishes all roots at the critical stiffness.
Moreover
$$
 \Re F'_{k_c}(i\omega_c)=
 2\omega_c^2\sum_j\frac{b_jr_j^2}{(r_j^2+\omega_c^2)^2}>0,
$$
so the critical pair is simple and, under increasing $k$, its root
derivative $-1/F'_{k_c}(i\omega_c)$ has strictly negative real part.

No imaginary-axis crossing can occur at a different positive stiffness:
substituting $s=i\omega\ne0$ forces the same unique $\omega_c$ and
then $k=k_c$; a zero root requires $k=0$. Roots of this finite-degree
polynomial vary continuously with $k$, and its leading coefficient $A$
never vanishes. Therefore the right-half-plane root count is constant on
each interval $(0,k_c)$ and $(k_c,\infty)$. The simple crossing and
the strictly negative other roots at $k_c$ give counts two and zero,
respectively. This proves S1.

#### B.3. Spectrum-uniform sharp local budget

For spectra with $\sum_j b_j\le A$, define the nonnegative stability threshold $k_c=0$. Now impose the RRF relation $r_j=R x_j(1+x_j)$ and
$b_j=A\rho p_j/(1+x_j)$, with $x_j,p_j>0$ and $\sum p_j=1$.

**Theorem S2.** The exact supremum of $k_c$ over all such finite spectra is
$$
 B(A,R,\rho)=\frac{AR}{4}(\rho-1)_+^2.
$$
When $\rho>1$, this maximum is attained precisely by spectra supported
at the single location $x_*=(\rho-1)/2$. When $\rho\le1$, every
positive stiffness is stable for every spectrum.

##### Proof with an exact deficit identity

In the rate-weakening case define $\Omega=\omega_c/R$ and the positive
probability weights
$$
 \theta_j=\frac{b_jr_j^2}{A(r_j^2+\omega_c^2)},\qquad \sum_j\theta_j=1.
$$
Put
$$
 y_j=\frac{\Omega^2}{x_j^2(1+x_j)}.
$$
The normalization of $p$ and the formula for $k_c$ imply
$$
 \rho-1=E_\theta x+E_\theta y,\qquad
 \frac{k_c}{AR}=E_\theta(xy).\tag{B.S3}
$$
The function $x\mapsto\Omega^2/[x^2(1+x)]$ is strictly decreasing.
Consequently
$$
\begin{split}
 \frac{(\rho-1)^2}{4}-\frac{k_c}{AR}
 &=\frac{(E_\theta x-E_\theta y)^2}{4}
   +\frac12\sum_{j,l}\theta_j\theta_l(x_j-x_l)(y_l-y_j)\\
 &=\frac{(E_\theta x-E_\theta y)^2}{4}
 +\frac{\Omega^2}{2}\sum_{j,l}\theta_j\theta_l(x_j-x_l)^2
 \frac{x_j+x_l+x_j^2+x_jx_l+x_l^2}
 {x_j^2x_l^2(1+x_j)(1+x_l)}\ge0.\tag{B.S4}
\end{split}
$$
Equality forces every $x_j$ equal and then $x=y=(\rho-1)/2$.
Conversely a single mode at this location has
$k_c=r(b-A)=AR(\rho-1)^2/4$.
For $\rho\le1$, $\sum_jb_j/A=\rho\sum_jp_j/(1+x_j)<1$, so S1
applies. This proves S2 and its rigidity statement.

If a spectral interval $\ell\le x_j\le u$ is prescribed, the exact
budget becomes
$$
 AR\max\left\{0,\max_{x\in[\ell,u]}x(\rho-1-x)\right\}.\tag{B.S5}
$$
Indeed (B.S3) places $E_\theta x$ in the same interval, and
$E_\theta xy\le E_\theta x(\rho-1-E_\theta x)$. A maximizing
single mode attains the bound whenever it is positive; if $\ell\ge\rho-1$,
every allowed spectrum is rate non-weakening. Thus a measured wavelength
window improves the universal budget without fixing the number of modes.

#### B.4. Common-clock supporting inequality

For an arbitrary frequency $\omega>0$, define
$$
 U=\sum_j\frac{b_jr_j\omega^2}{r_j^2+\omega^2},\qquad
 D=A-\sum_j\frac{b_jr_j^2}{r_j^2+\omega^2}.
$$
Let $z>0$ be the unique solution to
$\Omega^2=z^3(1+z)$, $\Omega=\omega/R$, and put $c=z(1+z)$.
The pointwise polynomial identity
$$
\begin{split}
 &z[x^2(1+x)^2+\Omega^2]
       -[x\Omega^2+c x^2(1+x)]\\
 &\hspace{2em}=z(x-z)^2(x^2+xz+x+z^2+z)
\end{split}\tag{B.S6}
$$
yields
$$
 U-RcD\le AR z(\rho-1-z)\le \frac{AR}{4}(\rho-1)_+^2.\tag{B.S7}
$$
The multiplier $Rc$ depends only on the common $R$ and frequency,
not on $A$, $\rho$, or the local spectrum. Thus for a matrix
imaginary-axis eigenvector, the same multiplier can cancel the aggregate
imaginary part at every site with the same $R$. If the symmetric stiffness
matrix strictly dominates the diagonal of local budgets, (B.S7) excludes any
nonzero imaginary-axis eigenvalue. A complete Hurwitz conclusion additionally
requires the ordinary homotopy/root-count argument from a stable reference
and exclusion of zero eigenvalues; Part D supplies that network argument.

#### B.5. All-rational two-site counterexample for heterogeneous clocks

Use one mode at each site and $A_1=A_2=1$:
$$
 (R_1,x_1,\rho_1)=(9/2,1/3,33/20),\qquad
 (R_2,x_2,\rho_2)=(25/24,4/5,1313/500).
$$
Then
$$
 (r_1,b_1)=(2,99/80),\qquad(r_2,b_2)=(3/2,1313/900),
$$
and the exact individual robust budgets are
$$
 B_1=1521/3200,\qquad B_2=220323/320000.
$$
Set
$$
 c=\frac{40001}{40000},\quad
 K=\begin{pmatrix}
 59799/40000-1/1000&-c\\
 -c&200797/120000-1/1000
 \end{pmatrix}.\tag{B.C1}
$$
This is a network of one positive coupling spring $c$ and two strictly
positive grounding springs
$$
 g_1=9879/20000,\qquad g_2=40337/60000.
$$
Furthermore
$$
 (K-\operatorname{diag}B)_{11}=81493/80000>0,\qquad
 \det(K-\operatorname{diag}B)=161979323/76800000000>0.
$$
Therefore $K-\operatorname{diag}B$ is positive definite, and each
site is individually stiffer than its worst-spectrum scalar threshold.

Nonetheless the coupled characteristic polynomial is
$$
\begin{split}
 P(s)={}&s^4+\frac{40059}{20000}s^3
 +\frac{219960337}{40000000}s^2\\
 &+\frac{79838147}{40000000}s
 +\frac{179800421}{40000000}.
\end{split}\tag{B.C2}
$$
All coefficients are positive. For $P=s^4+a_3s^3+a_2s^2+a_1s+a_0$,
the relevant Hurwitz determinants are
$$
 \Delta_2=a_3a_2-a_1
 =7214628199883/800000000000>0,
$$
$$
 \Delta_3=a_3a_2a_1-a_1^2-a_3^2a_0
 =-1057368172166665199/32000000000000000000<0.
$$
The Routh first column has signs $+,+,+,-,+$, so there are exactly
two roots in the open right half-plane. This is an exact algebraic
instability certificate, not an inference from floating-point eigenvalues.

For context, adding $1/1000$ to both diagonals in (B.C1) gives the exact
Hopf polynomial
$$
 P_0(s)=\frac{(s^2+1)(8000000s^2+16039600s+36036099)}{8000000}.
$$
At $\omega=1$, the local imaginary coefficients are $D_1=1/100$
and $D_2=-1/100$, while the local real responses are $U_1=99/200$
and $U_2=101/150$. This explains the construction but is not needed
for the rational instability certificate.

This explicit example refutes universal composition of the *individual*
sharp local budgets when arbitrary heterogeneous clocks are permitted.
It does not by itself prove failure for every particular unequal pair of
clocks or every fixed choice of local material parameters; any such stronger
classification needs the corresponding quantified construction.

#### B.6. Exact reproducibility

[verify_local_exact.py](reproduction/verify_local_exact.py) verifies the frequency-domain polynomial identities,
the rational physical model parameters, positive grounding and matrix gap,
the characteristic polynomial, its exact Hopf comparison, and the two
Hurwitz determinant signs. Only exact rational and symbolic arithmetic is
used in the certificate output. All spectral/nucleation interpretations
remain confined to the stated finite-dimensional quasi-static linear model.

### Part C. Explicit RRF response geometry

The RRF amplitude law is the fourth example in Part A. Its concavity follows from
$$
 a_R'(r)=(1+4r/R)^{-1/2}>0,\qquad
 a_R''(r)=-2R^{-1}(1+4r/R)^{-3/2}<0.
$$
The change `r=R x(1+x)` is strictly increasing from `(0,infinity)` onto itself.
Thus all three robust boundary theorems in Part A apply in the roughness coordinate `x`, preserving the original `rho` and every prescribed band or ordered dictionary. The formulas below give an explicit algebraic description for this specialization. The normalized characteristic matrix and finite realization are those in Parts A and B.

#### C.2. Strict convexity certificate

Fix one site, write `R>0`, and let `s=sigma+i omega` with `sigma>=0`, `omega>0`. Put

$$
a=\sigma/R,\quad w=\omega/R,\quad q=x(1+x),\quad r=Rq,
\quad x(r)=\frac{\sqrt{1+4r/R}-1}{2}.
$$

Define

$$
G_s(r)=\frac{(\sigma+r)^2+\omega^2}{R x(r)}.
\tag{C.2.1}
$$

Differentiation through `q=x(1+x)` gives

$$
G_s''(r)=\frac{2N(a,w,x)}{R x^3(2x+1)^3},
$$

where

$$
N=(3x+1)(a^2+w^2)-2ax^3+3x^5+3x^4+x^3
$$

has the exact positive decomposition

$$
N=(3x+1)\left(a-\frac{x^3}{3x+1}\right)^2
 +(3x+1)w^2+\frac{x^3(2x+1)^3}{3x+1}>0.
\tag{C.2.2}
$$

Hence `G_s` is strictly convex on `(0,infinity)`. Formula (C.2.2) is a direct algebraic certificate; no numerical positivity assumption is used.

#### C.3. Exact radial compression and exact two-mode reconstruction

For a finite spectrum `mu`, define positive weights

$$
q_j=\frac{p_jR x_j}{|s+r_j|^2},\quad Q=\sum_jq_j,
\quad\pi_j=q_j/Q,\quad r_0=\sum_j\pi_jr_j,
\quad x_0=x(r_0).
$$

Then

$$
h_\mu(s)=Q(\sigma+r_0-i\omega),\qquad
Q^{-1}=\sum_j\pi_jG_s(r_j).
$$

Consequently

$$
h_\mu(s)=\theta\frac{R x_0}{s+R x_0(1+x_0)},\qquad
\theta=\frac{G_s(r_0)}{\sum_j\pi_jG_s(r_j)}\in(0,1].
\tag{C.3.1}
$$

Strict convexity implies `theta=1` precisely when all support points agree.

Conversely, fix any `r_0>0` and `theta in (0,1)`. Choose any `r_- in (0,r_0)`. For `r_+>r_0`, put

$$
\pi_- =\frac{r_+-r_0}{r_+-r_-},\qquad
\pi_+ =\frac{r_0-r_-}{r_+-r_-},\qquad
B(r_+)=\pi_-G_s(r_-)+\pi_+G_s(r_+).
$$

The function `B` is continuous. As `r_+ downarrow r_0`, `B -> G_s(r_0)`. As `r_+ -> infinity`, `B -> infinity`, because `G_s(r) ~ r^(3/2)/sqrt(R)` and `pi_+ ~ (r_0-r_-)/r_+`. The intermediate value theorem therefore gives a finite `r_+` with

$$
B(r_+)=G_s(r_0)/\theta.
$$

Set `x_\pm=x(r_\pm)` and

$$
p_\pm=\frac{\pi_\pm G_s(r_\pm)}{B(r_+)}.
\tag{C.3.2}
$$

Both probabilities are strictly positive and sum to one. Their response is exactly the right side of (C.3.1). `theta=1` uses the single support point `x_0`.

Thus a specified nonreal closed-right-half-plane response is always reproduced by at most two **positive, finite** modes at unchanged `R` and unchanged `rho`. Neither zero frequency states nor an infinite state are required in the resulting spectrum.

For real `s=sigma>0`, the response is real and belongs to

$$
\left(0,\frac{1}{1+2\sqrt{\sigma/R}}\right],
$$

and every value in this interval is already attained by one positive finite `x`; the maximum occurs at `x=sqrt(sigma/R)`. For `s=0`, the range is `(0,1)` and one mode again suffices. Negative imaginary part follows by conjugation.

#### C.4. Exact nonreal response body

Write `h=u-i v`, and put `z=u^2+v^2`. The closure of all finite-spectrum responses at the fixed `s` is

$$
\mathcal C_s=\{u-i v:u,v\ge0,\quad
wuv-wvz-w^2z^2-av^2\ge0\}.
\tag{C.4.1}
$$

Its only point with `u=0` or `v=0` is zero. Every nonzero point is an actual finite-spectrum response, realized by at most two finite modes.

To verify (C.4.1), for `u,v>0` set

$$
r_0/R=wu/v-a,\qquad y=wz/v.
$$

The inequality in (C.4.1) is exactly `y(1+y)<=r_0/R`. It implies `r_0>0`, and is equivalent to `y<=x(r_0)`. This is precisely `theta<=1` in (C.3.1), with `theta=y/x(r_0)`. Necessity follows from the Jensen argument; sufficiency follows from (C.3.2).

The set is convex because mixing finite spectra mixes responses, and taking the closure preserves convexity. Its nonzero boundary is exactly the pure-mode curve

$$
\gamma_s(x)=\frac{x}{a+x+x^2+iw},\quad0<x<\infty.
\tag{C.4.2}
$$

The ratio `v/u=w/(a+x+x^2)` is strictly decreasing, so the curve is injective. Its two endpoints both tend to zero as `x downarrow 0` and `x -> infinity`. Strict convexity of `G_s` shows that a nontrivial chord between two distinct curve points has strict inequality in (C.4.1), and a nontrivial segment between zero and a nonzero boundary point also does. Thus the compact response body is strictly convex and (C.4.2), completed by zero, is a simple closed boundary curve.

An independent curvature formula is

$$
\frac{d u}{dx}\frac{d^2v}{dx^2}
-\frac{d v}{dx}\frac{d^2u}{dx^2}
=-\frac{2wN(a,w,x)}{[(a+x+x^2)^2+w^2]^3}<0,
\tag{C.4.3}
$$

where `v` is positive in `h=u-i v` and `N` is (C.2.2).

### Part D. Clock classification and sufficient material certificates

Throughout, the finite network pencil is
$$
 F(s)=K+\operatorname{diag}\left(
 A_i s-\sum_j\frac{b_{ij}r_{ij}s}{s+r_{ij}}\right),
$$
with real symmetric $K$, $A_i,R_i,\rho_i>0$,
$r_{ij}=R_ix_{ij}(1+x_{ij})$,
$b_{ij}=A_i\rho_ip_{ij}/(1+x_{ij})$, and positive finite normalized
spectra. A positive-grounded spring network has $K$ equal to a positive
diagonal grounding plus a nonnegative weighted graph Laplacian. Let
$$
 B_i=\frac{A_iR_i}{4}(\rho_i-1)_+^2.
$$
All stiffnesses use the common-reference-speed normalization explained in
Part B.

#### D.1. Every unequal pair of fixed clocks admits strict composition failure

**Theorem C1.** Fix any two distinct positive clocks $R_1\ne R_2$.
There exist $A_1=A_2=1$, $\rho_1,\rho_2>1$, one strictly positive
roughness mode at each site, and a positive-grounded two-site spring matrix
$K$ such that
$$
 K-\operatorname{diag}(B_1,B_2)\succ0,
$$
but the corresponding finite memory system has a conjugate pair of roots in
the open right half-plane. Thus failure is strict instability, not just a
neutral boundary example.

##### Construction and proof

Relabel so that $R_1>R_2$, fix any $\omega>0$, and choose $z_i>0$
as the unique solution of
$$
 \omega^2=R_i^2z_i^3(1+z_i).
$$
Write
$$
 r_i=R_iz_i(1+z_i),\qquad q_i=R_iz_i^2=\omega^2/r_i,
 \qquad C_i=R_i(1+2z_i)^2/4.
$$
Because $R\mapsto z$ is strictly decreasing and
$r/\omega=\sqrt{(1+z)/z}$, one has $r_1>r_2>0$.

Choose $a>0$ and a small $\varepsilon>0$. Set
$$
 d_1=\varepsilon,\quad d_2=-\varepsilon,\qquad
 x_i=z_i,\quad \rho_i=(1-d_i)(1+2z_i),\quad A_i=1.
$$
For sufficiently small $\varepsilon$, both $\rho_i>1$. At frequency
$\omega$, the local real and imaginary coefficients are exactly
$$
 D_i=1-\frac{b_ir_i^2}{r_i^2+\omega^2}=d_i,
 \qquad U_i=\frac{b_ir_i\omega^2}{r_i^2+\omega^2}=(1-d_i)q_i.
$$
The local budget satisfies
$$
 U_i-B_i=r_id_i-C_id_i^2.\tag{D.C1.1}
$$
Let
$$
 c=\sqrt{a^2+\omega^2\varepsilon^2},\qquad
 K_0=\begin{pmatrix}U_1+a&-c\\-c&U_2+a\end{pmatrix}.
$$
At $s=i\omega$,
$$
 F_0(i\omega)=
 \begin{pmatrix}a+i\omega\varepsilon&-c\\-c&a-i\omega\varepsilon\end{pmatrix},
 \qquad\det F_0(i\omega)=0.\tag{D.C1.2}
$$
The grounding springs are $U_i+a-c$, positive for small
$\varepsilon$, since their limits are the positive $q_i$.
The first principal minor of $K_0-B$ tends to $a>0$, while
$$
\begin{split}
\det(K_0-B)
={}&a[(r_1-r_2)\varepsilon-(C_1+C_2)\varepsilon^2]\\
 &+(r_1\varepsilon-C_1\varepsilon^2)
   (-r_2\varepsilon-C_2\varepsilon^2)-\omega^2\varepsilon^2.
\end{split}\tag{D.C1.3}
$$
Its positive linear coefficient is $a(r_1-r_2)>0$. Therefore strict
matrix domination and positive grounding hold for all sufficiently small
positive $\varepsilon$.

It remains to prove a strict unstable crossing rather than assume it.
Define $f_i(s)=s-b_ir_is/(s+r_i)$, and set
$P(s,\delta)=\det(F_0(s)-\delta I)$. The poles are strictly negative
and do not affect analyticity near $i\omega$. At the constructed zero,
$$
 P_s(i\omega,0)
 =(a-i\omega\varepsilon)f_1'(i\omega)
 +(a+i\omega\varepsilon)f_2'(i\omega).\tag{D.C1.4}
$$
At $\varepsilon=0$, both individual modes are at their scalar Hopf
threshold. In particular
$$
 f_i'(i\omega)=\frac{2i\omega}{r_i+i\omega},\qquad
 \Re P_s(i\omega,0)
 =a\sum_{i=1}^2\frac{2\omega^2}{r_i^2+\omega^2}>0.
$$
The coefficients vary continuously in $\varepsilon$, so this strict
inequality persists for sufficiently small positive $\varepsilon$.
Thus the root is simple; this addresses the possible multiple-root issue.
The implicit-function theorem now provides an analytic root $s(\delta)$
for the stiffness matrix $K_\delta=K_0-\delta I$, with
$$
 s(0)=i\omega,\qquad
 s'(0)=\frac{2a}{P_s(i\omega,0)},\qquad\Re s'(0)>0.\tag{D.C1.5}
$$
Consequently $\Re s(\delta)>0$ for every sufficiently small
$\delta>0$. Real coefficients give its conjugate root as well.
Choose $\delta$ still smaller than both original positive grounding
constants and $\lambda_{\min}(K_0-B)$. Then $K_\delta$ retains
positive grounding and $K_\delta-B\succ0$, completing the proof.

##### Optional explicit smallness bounds

The preceding proof is constructive with an open small-parameter interval.
An explicit sufficient interval for $\varepsilon$ can be obtained without
any root approximation. Set
$$
 h_i=\frac{2\omega^2}{r_i^2+\omega^2},\qquad
 j_i=\frac{2\omega r_i}{r_i^2+\omega^2},
$$
$$
 L=a(C_1+C_2)+r_1r_2+\omega^2+|r_2C_1-r_1C_2|,
$$
$$
 T=a|h_2-h_1|+\omega|j_1-j_2|+\omega(j_1+j_2)>0.
$$
It is sufficient to take $\varepsilon>0$ smaller than
$$
 \min\left\{\frac12,\frac{z_1}{1+2z_1},
 \sqrt{\frac{a}{2C_1}},
 \frac{a(r_1-r_2)}{2L},
 \sqrt{\frac{a\min(q_1,q_2)}{2\omega^2}},
 \frac{a(h_1+h_2)}{2T}\right\}.\tag{D.C1.6}
$$
Indeed the determinant in (D.C1.3) is at least
$\varepsilon[a(r_1-r_2)-\varepsilon L]>0$, the first minor exceeds
$a/2$, and the grounding constants remain positive. Direct expansion of
(D.C1.4) gives
$$
 \Re P_s=a(h_1+h_2)+a\varepsilon(h_2-h_1)
       +\omega\varepsilon(j_1-j_2)
       -\omega\varepsilon^2(j_1+j_2)>a(h_1+h_2)/2.
$$
No small-δ numerical eigenvalue calculation is needed to establish (D.C1.5).

##### Extension to any finite nonconstant clock list

Select any unequal pair, construct the strict counterexample above, and
append the other sites as independently grounded stable sites. If connectivity
is required, add sufficiently small positive coupling springs to connect the
components. Strict positivity of the grounding, strict budget domination and
a strictly positive eigenvalue real part are all preserved under sufficiently
small finite-dimensional perturbations. Thus an arbitrary fixed clock list
has the universal local-budget composition property for all positive local
material coefficients and spectra only if all its clocks are equal. The
common-clock sufficient direction is proved by the shared multiplier in Part B and the homotopy argument below.

#### D.2. A second exact multiplier: common material ratio, arbitrary clocks

The clock-only universal classification does not say that unequal clocks
always destabilize a fixed material array. In fact there is another exact
mechanism preserving the original sharp local budgets.

**Lemma C2.** Fix $\rho>1$, and define
$$
 t_\rho=\sqrt{\frac{\rho+1}{\rho-1}}>1.
$$
For every $R,A>0$, every positive finite spectrum, and every
$\omega>0$,
$$
 U-\omega t_\rho D\le \frac{AR}{4}(\rho-1)^2.\tag{D.C2.1}
$$
The multiplier is independent of $R$.

##### Proof

It suffices to prove the bound for a single mode because the left side is
affine in the probability distribution. Write $x>0$,
$y=\omega/[Rx(1+x)]>0$, $t=t_\rho$, and
$$
 Q=\rho\frac{y+t}{1+y^2}-t.
$$
Then
$$
 \frac{U-\omega tD}{AR}=xyQ-tx^2y.
$$
Let $v=\sqrt{ty}>0$, so $y=v^2/t$ and
$\rho=(t^2+1)/(t^2-1)$. Exact factorization yields
$$
\begin{split}
 &(1+y^2)\left[(\rho-1)\sqrt{t/y}-Q\right]\\
 &\quad=\frac{(v-1)^2[(t^2-1)v^3+2t^2(v^2+v+1)]}
 {tv(t^2-1)}\ge0.
\end{split}\tag{D.C2.2}
$$
Therefore
$$
\begin{split}
 \frac{(\rho-1)^2}{4}-(xyQ-tx^2y)
 ={}&\left(\sqrt{ty}\,x-\frac{\rho-1}{2}\right)^2\\
 &+xy\left[(\rho-1)\sqrt{t/y}-Q\right]\ge0.
\end{split}\tag{D.C2.3}
$$
The common multiplier survives summation over the modes. This proves C2.

#### D.3. Ordered clocks and material ratios preserve sharp local budgets

At fixed frequency, let
$$
 \gamma_i^R(\omega)=R_iz_i(1+z_i),\qquad
 \omega^2=R_i^2z_i^3(1+z_i).
$$
This is the common-clock supporting multiplier, valid for the individual
site at all $\rho_i>0$. When $\rho_i>1$, also let
$$
 \gamma_i^\rho(\omega)=\omega
 \sqrt{\frac{\rho_i+1}{\rho_i-1}}.
$$
Every multiplier in the closed interval with these two endpoints satisfies
$U_i-\gamma D_i\le B_i$, because that expression is affine in
$\gamma$. When $\rho_i\le1$, one has $D_i>0$ and
$B_i=0$, and every $\gamma\in[\gamma_i^R,\infty)$ is valid.

**Theorem C3 (ordered-material composition).** Suppose
$$
 (R_i-R_j)(\rho_i-\rho_j)\ge0\quad\hbox{for every pair }i,j.\tag{D.C3.1}
$$
For every collection of allowed finite local spectra, the finite memory
system is Hurwitz whenever
$$
 K-\operatorname{diag}(B_i)\succ0.
$$
This includes common $R$, common $\rho$, and material arrays with
nondecreasing $\rho$ as the clock $R$ increases. It imposes no common
local spectrum, mode count, direct-effect coefficient or elastic eigenvector.

##### Existence of a common multiplier

For fixed $\omega>0$, $R\mapsto\gamma^R(\omega)$ is strictly
increasing. Also $\rho\mapsto\gamma^\rho(\omega)$ is strictly
decreasing on $(1,\infty)$. If $R_i<R_j$, the ordering assumption
gives $\rho_i\le\rho_j$, so the corresponding two endpoint pairs have
opposite orders. The intervals with these endpoints must intersect: neither
interval can lie strictly to one side of the other without violating one
of the endpoint inequalities. Equal clocks share the endpoint $\gamma^R$.
If $\rho_i\le1<\rho_j$, the ordering forces $R_i\le R_j$, and
the half-line $[\gamma_i^R,\infty)$ intersects the other interval at
least at $\gamma_j^R$. Two such half-lines also intersect.

Thus all finitely many closed intervals/half-lines pairwise intersect. For
intervals on the real line, their common intersection is nonempty: the largest
lower endpoint does not exceed the smallest upper endpoint. Choose a finite
positive $\gamma(\omega)$ in this intersection.

##### Spectral exclusion and homotopy

If $F(i\omega)v=0$ with $v\ne0$, taking the scalar product with
$v$ gives
$$
 v^*Kv=\sum_iU_i|v_i|^2,\qquad \sum_iD_i|v_i|^2=0.
$$
The common multiplier then implies
$$
 v^*Kv=\sum_i(U_i-\gamma D_i)|v_i|^2
 \le\sum_iB_i|v_i|^2,
$$
contradicting strict matrix domination. A zero-frequency eigenvalue is
excluded by $F(0)=K\succ0$.

For a rigorous stability conclusion, multiply every modal strength by
$\theta\in[0,1]$, leaving rates and $K,A$ fixed. At every site,
$U_i-\gamma D_i$ is increasing in its local strength $\rho_i$
for each fixed positive multiplier; thus the same final bounds also exclude
imaginary-axis roots along this homotopy. At $\theta=0$, the slip block
has spectrum of $-A^{-1}K$, strictly negative because it is similar to
$-A^{-1/2}KA^{-1/2}$, and the uncoupled memory poles are negative.
The finite-degree characteristic polynomial has fixed positive leading
coefficient, so no unstable root can appear without an imaginary-axis
crossing. This proves Hurwitz stability at $\theta=1$.

The theorem is a sufficient structural condition. It is not asserted that
every non-ordered *fixed* parameter array admits a counterexample; C1 allows
the material ratios to be chosen after the unequal clocks are fixed.

#### D.4. An explicit correction for arbitrary heterogeneous arrays

For arbitrary positive $R_i,\rho_i$, define the least pointwise
nondecreasing majorant with respect to *strictly ordered* clock values:
$$
 \widehat\rho_i=
 \max\bigl(\{\rho_i\}\cup\{\rho_j:R_j<R_i\}\bigr).
$$
No inflation among equal-clock sites is necessary. These corrected values
are co-ordered with $R_i$ and satisfy $\widehat\rho_i\ge\rho_i$.
By the monotonicity in strength used above, the explicit condition
$$
 K\succ\operatorname{diag}
 \left[\frac{A_iR_i}{4}(\widehat\rho_i-1)_+^2\right]\tag{D.C4.1}
$$
guarantees stability for every allowed finite spectrum even when the original
parameter array is not ordered. This improves the simpler common-envelope
choice $\widehat\rho_i=\max_j\rho_j$ whenever only some material
ratios violate the clock order.

This correction is minimal among pointwise majorants that enforce the
sufficient ordering property. It is **not** claimed globally optimal among
all possible robust-stability certificates. Part A's exact
boundary criterion may admit substantially less conservative matrices.

The original local budget is individually sharp. A coefficient reduction
uniform over all allowed material arrays is impossible, since the class includes
an independent scalar site whose actual material ratio attains the chosen
common envelope. This does not assert coordinatewise optimality of inflated
budgets for one prescribed heterogeneous array, and does not make the
ordering-based correction a necessary condition.

#### D.5. Exact clock reparameterization and a quantitative one-parameter correction

**Theorem C5.** For any reference clock $R_0>0$, define
$$
 c_i(R_0)=\max\{1,\sqrt{R_i/R_0}\},\qquad
 \widetilde B_i(R_0)=\frac{A_iR_0}{4}
       [\rho_i c_i(R_0)-1]_+^2.
$$
For arbitrary clock and material arrays, without the ordering assumption,
$$
 K\succ\operatorname{diag}\widetilde B_i(R_0)\tag{D.C5.1}
$$
guarantees stability for all finite positive spectra. Searching only
$R_0\in[\min_iR_i,\max_iR_i]$ suffices within this certificate family.

##### Exact transfer-preserving reparameterization

For a fixed original spectrum, preserve each physical relaxation pole
$r_{ij}$ and set
$$
 \bar x_{ij}=\phi(r_{ij}/R_0),\qquad
 \phi(t)=\frac{\sqrt{1+4t}-1}{2}>0.
$$
Thus $R_0\bar x_{ij}(1+\bar x_{ij})=r_{ij}$. Let
$$
 w_{ij}=\frac{1+\bar x_{ij}}{1+x_{ij}},\quad
 S_i=\sum_jp_{ij}w_{ij}>0,\quad
 \bar p_{ij}=p_{ij}w_{ij}/S_i,\quad
 \bar\rho_i=\rho_iS_i.
$$
These are finite positive spectra with normalized weights. Their modal
strengths satisfy the exact identity
$$
 \frac{A_i\bar\rho_i\bar p_{ij}}{1+\bar x_{ij}}
 =\frac{A_i\rho_ip_{ij}}{1+x_{ij}}=b_{ij}.
$$
Both $r_{ij}$ and $b_{ij}$ are therefore unchanged. This is an
identity of the complete transfer functions for all complex $s$ away
from their poles, not merely an imaginary-axis approximation.

##### Sharp normalization-factor bound

If $R_i\le R_0$, then $\bar x\le x$, so $w\le1$, with
supremum one approached as $r\downarrow0$. If $R_i>R_0$, then
$\bar x>x$, and
$$
 \frac{w^2}{R_i/R_0}
 =\frac{x(1+\bar x)}{\bar x(1+x)}<1.
$$
As $r\to\infty$, $w\to\sqrt{R_i/R_0}$. Hence
$$
 \sup_{r>0}w=c_i(R_0),\qquad
 \bar\rho_i\le\rho_ic_i(R_0).\tag{D.C5.2}
$$
The factor in (D.C5.2) is exact as a supremum over unrestricted mode locations.
All reparameterized sites have the common clock $R_0$. Applying the
common-clock budget certificate, and using the displayed upper bounds on
their material ratios, proves (D.C5.1).

For $R_0<\min_iR_i$, each budget equals
$$
 \widetilde B_i(R_0)
 =\frac{A_i}{4}(\rho_i\sqrt{R_i}-\sqrt{R_0})_+^2,
$$
which is nonincreasing as $R_0$ is raised to $\min_iR_i$. For
$R_0>\max_iR_i$, each budget is
$A_iR_0(\rho_i-1)_+^2/4$, nondecreasing with $R_0$. Thus reference
clocks outside the stated compact interval cannot improve any coordinate.

Two immediately usable choices are
$$
 \widetilde B_i(R_{\max})=\frac{A_iR_{\max}}4(\rho_i-1)_+^2,
$$
$$
 \widetilde B_i(R_{\min})=
 \frac{A_i}{4}(\rho_i\sqrt{R_i}-\sqrt{R_{\min}})_+^2.
$$
The latter retains each actual clock and exposes the cost of its separation
from the reference clock. For $\rho_i>1$ and $R_i\ge R_0$, set
$d_i=\sqrt{R_i}-\sqrt{R_0}\ge0$. The budget increase is exactly
$$
 \widetilde B_i(R_0)-B_i
 =\frac{A_i}{2}(\rho_i-1)\sqrt{R_i}\,d_i
  +\frac{A_i}{4}d_i^2.\tag{D.C5.3}
$$
For $R_i\le R_0$, it is
$A_i(R_0-R_i)(\rho_i-1)_+^2/4$.

The normalization factor is sharp, but this does **not** imply that the
resulting matrix-budget correction is the globally sharp robust-stability
margin. It is an explicit sufficient family obtained by an exact model
reparameterization. The two-site construction in C1 and Part A's
exact robust-boundary test provide different, complementary information.

### Part E. Exact universal composition criterion

#### E.1. Precise universal question

Fix a finite list of material pairs `(R_i,rho_i)`, all strictly positive.
Direct coefficients `A_i>0` are allowed to vary. At each site allow every finite
probability spectrum on positive RRF modes. Put

$$
 b_i=\frac{R_i}{4}(\rho_i-1)_+^2,\qquad B_i=A_i b_i.
$$

Call this material list **universally budget-composable** if, for every choice
of positive `A_i`, every such spectrum, and every positive-grounded spring
matrix `K=D+L` with positive diagonal `D` and nonnegative weighted graph
Laplacian `L`, the strict matrix inequality

$$
 K-\operatorname{diag}(B_i)\succ0
$$

implies Hurwitz stability of the finite memory realization. The conclusion
below is also sufficient for all real symmetric positive definite `K` with
that inequality. The quantifier over `A` is essential to the necessity claim;
no necessity for one preassigned amplitude vector is asserted in Part E. Part H separately resolves the physical two-site problem for a preassigned positive amplitude vector.

For frequency `omega>0` and one pure mode `x>0`, set

$$
 r_i(x)=R_i x(1+x),\quad
 u_i(x,\omega)=\frac{\rho_i R_i x\omega^2}{r_i(x)^2+\omega^2},\quad
 d_i(x,\omega)=1-\frac{\rho_i R_i x r_i(x)}{r_i(x)^2+\omega^2}.
$$

Thus the local dynamic impedance at `i omega` is
`-A_i u_i+i omega A_i d_i`. For a mixture, `u` and `d` are the probability
averages of these expressions. Define the closed interval

$$
 I_i(\omega)=\{\gamma\in\mathbb R:
 u_i(x,\omega)-\gamma d_i(x,\omega)\le b_i
 \text{ for every }x>0\}.\tag{E.EC1}
$$

It can be specified by the exact one-variable extrema

$$
 P_i(\omega)=\sup_{d_i>0}\frac{u_i-b_i}{d_i},\qquad
 Q_i(\omega)=\inf_{d_i<0}\frac{u_i-b_i}{d_i},\qquad
 I_i=[P_i,Q_i],\tag{E.EC2}
$$

where an empty negative-`d` set gives `Q_i=+infinity`. Values with `d_i=0`
satisfy `u_i<=b_i` by the sharp scalar budget theorem and place no additional
restriction. The positive-`d` set is nonempty because `d_i(x,omega)->1` as
`x->infinity`.

Each interval is nonempty and has a positive point. Indeed the common-clock
support identity at the individual site gives

$$
 \gamma_{R_i}(\omega)=R_i z_i(1+z_i)>0,\qquad
 \omega^2=R_i^2z_i^3(1+z_i),
$$

and `u_i-gamma_Ri d_i<=b_i` for every `x`. In particular
`P_i<=gamma_Ri<=Q_i`; `P_i` is finite and every finite `Q_i` is positive.
These extrema are an exact frequency-dependent criterion, not a finite grid
certificate or an asserted closed-form formula.

#### E.2. Complete composability criterion

**Theorem EC.** The material list is universally budget-composable if and only if

$$
 \bigcap_i I_i(\omega)\ne\varnothing
 \qquad\text{for every }\omega>0.\tag{E.EC3}
$$

If (E.EC3) fails, two materials in the list, each using a single positive finite
mode, already admit a strictly unstable positive-grounded two-node spring
network satisfying the strict diagonal-budget inequality. Other materials can
be appended as stable grounded nodes and, if connectedness is desired, joined
by sufficiently weak positive springs.

##### Sufficiency

The intersection in (E.EC3), when nonempty, contains a positive multiplier:
its upper endpoint is the minimum of finitely many strictly positive or
infinite `Q_i`, and its lower endpoint is finite. Choose any positive
`gamma` in the intersection at the frequency being considered. Averaging
(E.EC1) over each local spectrum gives

$$
 U_i-\gamma D_i\le B_i,
$$

where `U_i=A_i E u_i` and `D_i=A_i E d_i`. A hypothetical root vector of
`M(i omega)` satisfies

$$
 v^*Kv=\sum_i U_i|v_i|^2,\qquad
 \sum_iD_i|v_i|^2=0.
$$

Subtracting the common multiple of the second equality yields
`v*Kv<=sum_i B_i|v_i|^2`, contradicting the strict budget inequality.

This imaginary-axis exclusion persists when all memory amplitudes are
scaled by any `theta in [0,1]`. At that parameter,

$$
 U_{i,\theta}=\theta U_i,\quad
 D_{i,\theta}=(1-\theta)A_i+\theta D_i,
$$

so

$$
 U_{i,\theta}-\gamma D_{i,\theta}
 \le\theta B_i-\gamma(1-\theta)A_i\le B_i.
$$

At `theta=0` the mechanical matrix is `-A^{-1}K`, which is similar to a
negative definite symmetric matrix; all memory poles are negative. The
finite-degree characteristic polynomial has fixed nonzero leading
coefficient, and `M_theta(0)=K` at every parameter. Root continuity and the
absence of imaginary-axis crossings therefore imply Hurwitz stability at
`theta=1`. A continuous selection of `gamma(omega)` is unnecessary: each
frequency is excluded separately.

##### Necessity: a constructive positive-spring witness

If the finite collection of closed intervals in (E.EC3) has empty intersection,
there are distinct sites `i,j` with `P_i>Q_j`. By the definitions of supremum
and infimum, choose finite pure modes such that

$$
 d_i>0,\quad d_j<0,\qquad
 \frac{u_i-b_i}{d_i}>\frac{u_j-b_j}{d_j}.\tag{E.EC4}
$$

All displayed local quantities in the rest of the proof are evaluated at
these two modes and the failing frequency `omega`.
Choose any `d>0` and set

$$
 A_i=d/d_i>0,\qquad A_j=-d/d_j>0.
$$

Then `D_i=d`, `D_j=-d`. Set `U_l=A_l u_l`, `B_l=A_l b_l` and
`epsilon_l=U_l-B_l`. Equation (E.EC4) is exactly

$$
 \epsilon_i+\epsilon_j
 =d\left[\frac{u_i-b_i}{d_i}-\frac{u_j-b_j}{d_j}\right]>0.\tag{E.EC5}
$$

For a large positive parameter `a`, define

$$
 c_a=\sqrt{a^2+\omega^2d^2},\qquad
 K_a=\begin{pmatrix}U_i+a&-c_a\\-c_a&U_j+a\end{pmatrix}.\tag{E.EC6}
$$

The grounding springs are `U_l+a-c_a`, which tend to `U_l>0` as
`a->infinity`. Thus both are strictly positive for sufficiently large `a`.
The diagonal entries of `K_a-diag B` are `a+epsilon_l`, and its determinant is

$$
 a(\epsilon_i+\epsilon_j)+\epsilon_i\epsilon_j-\omega^2d^2>0
$$

for sufficiently large `a`, by (E.EC5). Hence the strict budget inequality
already holds at `K_a`.
At the target frequency the characteristic matrix has diagonal entries
`a+i omega d`, `a-i omega d`, and off-diagonal entries `-c_a`; its determinant
is zero.

To obtain strict instability, write the local scalar characteristic functions

$$
 F_l(s)=U_l+A_ls-\frac{c_l s}{s+r_l},\qquad c_l=A_l\rho_l R_lx_l>0.
$$

At `i omega`, `F_i=i omega d` and `F_j=-i omega d`.
The sum `F_i+F_j` is a positive-memory scalar characteristic function with
direct coefficient `A_i+A_j` and stiffness `U_i+U_j`. Its imaginary part
vanishes at the positive frequency `omega`, so the exact scalar theorem gives

$$
 \operatorname{Re}[F_i'(i\omega)+F_j'(i\omega)]
 =2\omega^2\sum_{l=i,j}\frac{c_l r_l}{(r_l^2+\omega^2)^2}>0.\tag{E.EC7}
$$

For the determinant at `K_a`, differentiation at the root gives

$$
 P_s(i\omega,0)
 =a(F_i'+F_j')+i\omega d(F_j'-F_i').\tag{E.EC8}
$$

Its real part is positive for sufficiently large `a` by (E.EC7), so this root
is simple. Now let `K_{a,delta}=K_a-delta I`. Its determinant has partial
derivative `P_delta(i omega,0)=-2a`. The analytic root branch therefore has

$$
 \frac{ds}{d\delta}(0)=\frac{2a}{P_s(i\omega,0)},\qquad
 \operatorname{Re}\frac{ds}{d\delta}(0)>0.\tag{E.EC9}
$$

For sufficiently small positive `delta`, the root lies strictly in the right
half-plane. Positive grounding and the strict budget inequality persist by
openness. This proves the required positive-spring counterexample using only
two pure local modes. Appending stable isolated nodes preserves it; adding
sufficiently weak positive inter-node springs preserves both strict
instability and the positive definite budget gap. The proof does not claim
that the root is the only unstable pair.

#### E.3. Relation to explicit sufficient conditions

The common-clock multiplier and the coordered `(R_i,rho_i)` interval
construction are explicit certificates of (E.EC3). They need not characterize
its entire feasible set. In particular, failure of coordering alone is not
asserted to imply instability for a fixed material list. The new criterion
separates the exact universal question from those convenient sufficient
conditions.

The criterion uses a common scalar frequency multiplier, the standard
imaginary-part cancellation, and interval separation. Those general methods
are classical. Any claim of incremental novelty must concern their exact
necessity within the specified positive-grounded spring class and their
specialization to the sharp RRF budgets, rather than claiming multiplier or
separation methods themselves are new.

### Part F. Spectral search and scalar envelope certificates

#### F.1. A bounded search region for all unstable and marginal roots

Let

$$
 M(s)=K+\operatorname{diag}\{A_i s[1-\rho_i h_i(s)]\},\qquad
 h_i(s)=\sum_j p_{ij}\frac{R_i x_{ij}}{s+R_i x_{ij}(1+x_{ij})}.
$$

Put $S=\max_i R_i(\rho_i-1)_+^2/4$. Every eigenvalue with
$\Re s\ge0$ obeys $\Re s<S$, unless the set of such eigenvalues
is empty. In particular, $\rho_i\le1$ for every site implies Hurwitz
stability for every finite spectrum and every positive definite K.

For $\sigma>0$,

$$
 \Re h_i(\sigma+i\omega)
 \le \sum_jp_{ij}\frac{R_i x_{ij}}{\sigma+R_i x_{ij}(1+x_{ij})}
 \le \frac1{1+2\sqrt{\sigma/R_i}}.
\tag{F.R1}
$$

The last maximum follows by differentiating
$x/(x^2+x+\sigma/R_i)$; it occurs at
$x=\sqrt{\sigma/R_i}$. If $\sigma\ge S>0$, each diagonal
coefficient in

$$
 \Re\{v^*M(s)v/s\}
 =\frac{\sigma}{|s|^2}v^*Kv+
 \sum_i A_i[1-\rho_i\Re h_i(s)]|v_i|^2
$$

is nonnegative, and the K term is strictly positive for $v\ne0$.
There is no root. When $S=0$, the same argument handles $\sigma>0$,
while at a nonzero imaginary parameter the finite positive supports give
$\rho_i\Re h_i(i\omega)<1$, excluding a root. At zero, $M(0)=K$.

The real-part bound is sharp as a uniform envelope over positive stiffnesses:
at one site with $\rho>1$, the pure mode
$x=(\rho-1)/2$ and stiffness $k\downarrow0$ have a positive root
tending to $R(\rho-1)^2/4$. It is a supremum, not an attained positive-K
boundary. This does not claim a joint sharp rectangular spectral region.

##### Nonreal frequency bound

For $\rho>1$, define

$$
 x_f(\rho)=\frac{3(\rho-2)+\sqrt{9\rho^2-4\rho+4}}8,
\qquad
 W(R,\rho)=R x_f\sqrt{(1+x_f)(\rho-1-x_f)}.
\tag{F.R2}
$$

Set $W(R,\rho)=0$ for $\rho\le1$, and
$W=\max_i W(R_i,\rho_i)$. Every nonreal closed-right-half-plane root
obeys $|\Im s|\le W$.

Indeed write $s=\sigma+i\omega$, $\omega\ne0$, and multiply
$M(s)v=0$ by $v^*/s$. Eliminating the real K term between the
imaginary and real parts gives the exact identity

$$
 \sum_i A_i|v_i|^2=
 \sum_{i,j}\frac{b_{ij}r_{ij}^2}{(\sigma+r_{ij})^2+\omega^2}|v_i|^2.
\tag{F.R3}
$$

If $|\omega|>W$, each sitewise coefficient on the right is strictly
less than A_i. To see this pointwise, an atom could reach A_i only if

$$
 \omega^2\le R_i^2 x^2(1+x)(\rho_i-1-x),\quad 0<x<\rho_i-1.
$$

The positive maximum of the right side occurs at (F.R2), since its derivative
has the sign of $2(\rho-1)+3(\rho-2)x-4x^2$. This contradicts (F.R3).
For a single site at the maximizing mode and its positive scalar critical
stiffness, equality in this frequency envelope is attained. Nonzero sigma
only decreases the right side of (F.R3).

##### A lower bound for a marginal frequency

If $M(i\omega)v=0$ with $\omega>0$, then

$$
 v^*Kv=\sum_i U_i|v_i|^2,
\quad U_i=\sum_j\frac{b_{ij}r_{ij}\omega^2}{r_{ij}^2+\omega^2}
 <\frac{A_i\rho_i\omega}{2}.
$$

Here $r\omega/(r^2+\omega^2)\le1/2$ and
$\sum_j b_{ij}<A_i\rho_i$. Consequently

$$
 \omega>\frac{2\lambda_{\min}(K)}{\max_i A_i\rho_i}.
\tag{F.R4}
$$

These are exact exclusion bounds for the stated finite linear system. They
are not earthquake growth-rate measurements or nonlinear rupture predictions.

#### F.2. An exact semialgebraic finite-spectrum feasibility certificate

Fix $s=\sigma+i\omega$, $\sigma\ge0$, $\omega>0$, and write
$h_i=a_i-i b_i$ and $d_i=a_i^2+b_i^2$. The companion response-domain
theorem is equivalent to the following local polynomial conditions:

$$
 a_i>0,\quad b_i>0,\quad
 R_i\omega a_i b_i-R_i\sigma b_i^2
 -R_i\omega b_i d_i-\omega^2 d_i^2\ge0.
\tag{F.R5}
$$

Every feasible local pair is realized by at most two finite positive modes,
with positive probabilities summing to one and with the original rho_i
unchanged. In particular, allowing a_i=b_i=0 would change the problem to a
closure and is not permitted in the exact finite-spectrum certificate.

A finite spectrum with a nonreal non-Hurwitz eigenvalue exists if and only if
there are variables satisfying (F.R5), $\sigma\ge0$, $\omega>0$, and

$$
 \Re\det\big[K+(\sigma+i\omega)
       \operatorname{diag}(A_i[1-\rho_i(a_i-i b_i)])\big]=0,
$$
$$
 \Im\det\big[K+(\sigma+i\omega)
       \operatorname{diag}(A_i[1-\rho_i(a_i-i b_i)])\big]=0.
\tag{F.R6}
$$

Necessity is evaluation of the actual transfer functions. For sufficiency,
realize each feasible response independently by its positive finite modes;
the characteristic matrix at this exact s is then unchanged and singular.
No statement about the other eigenvalues or algebraic multiplicity is needed.

The variables number $2n+2$, independently of the original number of
roughness states. The bounds in Section 1 can be included. For strictly
unstable roots impose $\sigma>0$; for the robust Hurwitz test retain
the non-strict condition and its exact finite-spectrum domain.

Positive real roots are handled separately. For $\sigma>0$, the exact
scalar range is
$0<a_i\le[1+2\sqrt{\sigma/R_i}]^{-1}$. Its radical-free description is

$$
 0<a_i<1,\qquad R_i(1-a_i)^2-4\sigma a_i^2\ge0.
\tag{F.R7}
$$

Each such value is realized by one finite positive mode. Thus the real-root
test is (F.R7) together with
$\det[K+\sigma\operatorname{diag}(A_i(1-\rho_i a_i))]=0$.
Zero frequency is excluded by positive definiteness of K.

For rational input data, these are finite systems of polynomial equalities
and inequalities, so real quantifier elimination gives an exact decision
procedure. This is a decidability and certificate statement; it is not a
polynomial-time claim, a floating-point grid test, or an assertion that a
large-network computation has been executed.

#### F.3. A general scalar envelope for positive amplitude laws

For a general positive amplitude law a(r), consider

$$
 k+As-\beta s\sum_j\frac{p_j a(r_j)}{s+r_j},
\quad A,\beta,k>0,\quad p_j>0,\quad\sum_jp_j=1.
$$

Suppose $B=\max(0,\sup_{r>0}[\beta a(r)-Ar])<\infty$. Then
every allowed finite spectrum is Hurwitz for every k>B. Conversely, any
k<B is defeated by a pure mode with beta a(r)-Ar>k. The exact robust scalar
budget is therefore B (endpoint attainment at k=B requires separate care).

For B>0 and omega>0 choose $t=A\omega^2/B$. The pointwise identity

$$
 (B+tA)(r^2+\omega^2)-(B+Ar)(\omega^2+tr)
 =B(r-A\omega^2/B)^2\ge0
\tag{F.R11}
$$

and $\beta a(r)\le B+Ar$ imply $U-tD\le B$ after averaging.
Thus no nonzero imaginary root occurs at k>B. Zero is excluded by k>0.
A homotopy reducing all positive modal strengths to zero establishes the
Hurwitz conclusion. If B=0, all modal gains beta a(r)/r<=A and the direct
positive-real proof applies. For k<B, the pure-mode quadratic has negative
damping coefficient and positive constant, hence an unstable pair or two
unstable real roots.

For example a(r)=r^p, 0<p<1, has
$$
 B=(1-p)\beta(\beta p/A)^{p/(1-p)}.
$$

This scalar budget fact does not require concavity of a. Accordingly, a
counterexample to a proposed multi-site concavity theorem cannot be inferred
from scalar mixing alone. General scalar stability and the positive-real
argument are used here as background tools; no new general scalar stability
method is claimed. Related rate-and-state stability results are discussed in [6,7].


#### F.4. Scalar pure-mode completeness without an amplitude shape assumption

Fix `A,beta,k>0` and any positive function `a:(0,infinity)->(0,infinity)`.
Continuity, concavity and endpoint assumptions are unnecessary in this scalar statement.
For each finite positive probability spectrum define

$$
 F(s)=k+As-\beta s\sum_jp_j\frac{a(r_j)}{s+r_j}.
$$

The following three conditions are equivalent:

1. Every such finite-spectrum realization is Hurwitz.
2. Every pure-rate realization is Hurwitz.
3. `beta a(r)<k+Ar` for every `r>0`.

For a pure rate, the pole-cleared characteristic polynomial is

$$
 As^2+[k+Ar-\beta a(r)]s+kr.
$$

A real quadratic with positive leading and constant coefficients is Hurwitz
exactly when its middle coefficient is positive. This proves equivalence of
conditions 2 and 3; condition 1 implies 2 by inclusion.

Assume condition 3. At any `omega>0`, put `t=A omega^2/k>0` and

$$
 U=\sum_j\frac{\beta p_j a(r_j)\omega^2}{r_j^2+\omega^2},\qquad
 D=A-\sum_j\frac{\beta p_j a(r_j)r_j}{r_j^2+\omega^2}.
$$

The identity

$$
 (k+tA)(r^2+\omega^2)
 -(k+Ar)(\omega^2+tr)
 =k\left(r-\frac{A\omega^2}{k}\right)^2\ge0
\tag{F.SC1}
$$

and the strict pointwise assumption give `U-tD<k`. Strictness survives
averaging because the spectrum is finite with positive weights, and each
factor `(omega^2+tr)/(r^2+omega^2)` is positive. An imaginary-axis root
would require `U=k,D=0`, which is impossible.

Scale `beta` to `theta beta`, `0<=theta<=1`. The same strict pointwise
assumption continues to hold. Zero roots are excluded by `F(0)=k>0`.
For each fixed finite spectrum, the pole-cleared polynomial has fixed degree
and fixed positive leading coefficient; its coefficients depend continuously
on `theta`. At `theta=0`, its roots are `-k/A` and the negative memory poles.
No root can enter the right half-plane without an imaginary-axis crossing,
so condition 1 follows.

This includes the strict stability case in which the supremum of
`beta a(r)-Ar` equals `k` but is never attained. Consequently the smooth
positive-spring failure in Part A is minimal in the total number of network
sites needed for pure-mode completeness to fail: two sites suffice and one
site cannot fail. This does not claim minimal total state dimension, or a new
general scalar root-count method.

## 参考文献

[1] R. Norisugi and H. Noda, “Multi-Scale Rate- and Roughness-Dependent Frictional Constitutive Law and Dynamic Earthquake Sequence Simulation,” *Journal of Geophysical Research: Solid Earth* 131 (2026), e2025JB033580. DOI: [10.1029/2025JB033580](https://doi.org/10.1029/2025JB033580). Constitutive equations (5), (11), (21), modified direct effect (27), and steady-sliding discussion in Section 3.3.2.

[2] Y. Grabovsky, “Reconstructing Stieltjes Functions from Their Approximate Values: A Search for a Needle in a Haystack,” *SIAM Journal on Applied Mathematics* 82(4) (2022), 1135–1166. DOI: [10.1137/21M1392279](https://doi.org/10.1137/21M1392279). Author manuscript: [Stieltjes.pdf](https://sites.temple.edu/yury/files/2023/06/Stieltjes.pdf), especially Sections 2.1–2.5.

[3] N.-C. Yu and L. Huang, “Boundary Theorems for the Robust Stability of Complex Polynomial Families,” *Science in China, Series A* 36(1) (1993). [Publisher document](https://www.sciengine.com/doi/pdf/f65622ce63a44ba6a1238b90e5c4a15d). This citation credits the general boundary and zero-exclusion mechanism.

[4] A. Lanzon and I. R. Petersen, “Stability Robustness of a Feedback Interconnection of Systems With Negative Imaginary Frequency Response,” *IEEE Transactions on Automatic Control* 53(4) (2008), 1042–1046. DOI: [10.1109/TAC.2008.919567](https://doi.org/10.1109/TAC.2008.919567).

[5] S. Bernard and F. Crauste, “Optimal linear stability condition for scalar differential equations with distributed delay,” *Discrete and Continuous Dynamical Systems — B* 20(7) (2015), 1855–1876. DOI: [10.3934/dcdsb.2015.20.1855](https://doi.org/10.3934/dcdsb.2015.20.1855).

[6] J. R. Rice and A. L. Ruina, “Stability of Steady Frictional Slipping,” *Journal of Applied Mechanics* 50(2) (1983), 343–349. DOI: [10.1115/1.3167042](https://doi.org/10.1115/1.3167042).

[7] J. C. Gu, J. R. Rice, A. L. Ruina and S. T. Tse, “Slip motion and stability of a single degree of freedom elastic system with rate and state dependent friction,” *Journal of the Mechanics and Physics of Solids* 32(3) (1984), 167–196. DOI: [10.1016/0022-5096(84)90007-3](https://doi.org/10.1016/0022-5096(84)90007-3).


[8] U. Jönsson, C.-Y. Kao and H. Fujioka, “A Popov criterion for networked systems,” *Systems & Control Letters* 56(9–10) (2007), 603–610. DOI: [10.1016/j.sysconle.2007.04.003](https://doi.org/10.1016/j.sysconle.2007.04.003).

[9] C.-Y. Kao, U. Jönsson and H. Fujioka, “Characterization of robust stability of a class of interconnected systems,” *Automatica* 45(1) (2009), 217–224. DOI: [10.1016/j.automatica.2008.06.021](https://doi.org/10.1016/j.automatica.2008.06.021). Author manuscript: [Aut_network.pdf](https://people.kth.se/~uj/Publications/papers/Aut_network.pdf).

[10] P. P. Khargonekar and A. Tannenbaum, “Non-Euclidean Metrics and the Robust Stabilization of Systems with Parameter Uncertainty,” *IEEE Transactions on Automatic Control* 30(10) (1985), 1005–1013. DOI: [10.1109/TAC.1985.1103805](https://doi.org/10.1109/TAC.1985.1103805). [Institutional full text](https://repository.gatech.edu/bitstreams/d3b18ebf-12ac-4d12-8c5e-682fde54a964/download), General Problem 2.8 and Theorem 2.14.

[11] A. Ringh, J. Karlsson and A. Lindquist, “On analytic interpolation with non-classical constraints for solving problems in robust control,” *2021 American Control Conference*, 2374–2381. DOI: [10.23919/ACC50511.2021.9483045](https://doi.org/10.23919/ACC50511.2021.9483045). [Author manuscript](https://arxiv.org/pdf/2010.14018); [official publication record](https://researchportal.hkust.edu.hk/en/publications/on-analytic-interpolation-with-non-classical-constraints-for-solv-2/).

[12] J. Karlsson and A. Lindquist, “Stability-Preserving Rational Approximation Subject to Interpolation Constraints,” *IEEE Transactions on Automatic Control* 53(7) (2008), 1724–1730. DOI: [10.1109/TAC.2008.929384](https://doi.org/10.1109/TAC.2008.929384). [Author institutional copy of the published version](https://people.kth.se/~alq/KLstability.pdf).

[13] A. Ringh, X. Mao, W. Chen, L. Qiu and S. Z. Khong, “Gain-Type and Phase-Type Multipliers for Feedback Robustness,” *IEEE Transactions on Automatic Control* 71(1) (2026), 291–306. DOI: [10.1109/TAC.2025.3590114](https://doi.org/10.1109/TAC.2025.3590114). [Institutional published full text](https://research.chalmers.se/publication/547810/file/547810_Fulltext.pdf).

[14] S. Z. Khong and C.-Y. Kao, “Converse Theorems for Integral Quadratic Constraints,” *IEEE Transactions on Automatic Control* 66(8) (2021), 3695–3701. DOI: [10.1109/TAC.2020.3024269](https://doi.org/10.1109/TAC.2020.3024269). [Author manuscript](https://arxiv.org/pdf/1905.10600).

[15] S. Z. Khong, D. Zhao and A. Lanzon, “Converse negative imaginary theorems,” *Automatica* 165 (2024), 111682. DOI: [10.1016/j.automatica.2024.111682](https://doi.org/10.1016/j.automatica.2024.111682). [Accepted author manuscript](https://pure.manchester.ac.uk/ws/portalfiles/portal/299932031/AUTOMATICA-_Khong-Zhao-Lanzon.pdf).

[16] S. van den Eijnden, C. Chen and S. Z. Khong, “On the IQC and SRG Frameworks: Equivalences and Converse Results,” arXiv:2611.04593v1 (2026-11-03), preprint. [Official record](https://arxiv.org/abs/2611.04593); [copy of the paper actually inspected](https://arxiv.cnoctave.top/pdf/2611.04593).

[17] D. Zhang, D. Zhao, P. Braun and J. Chen, “Symmetry Is Almost All You Need: Robust Stability with Uncertainty Induced by Symmetric SRG Regions,” arXiv:2604.12960v1 (2026-04-14), preprint. [Author manuscript](https://arxiv.org/pdf/2604.12960).

[18] K. Nishikiori, M. Ohtani and K. Hirahara, “Spontaneous segmentation of slow slip events on a homogeneous planar fault,” *Earth, Planets and Space* 78 (2026), article 189. DOI: [10.1186/s40623-026-02510-y](https://doi.org/10.1186/s40623-026-02510-y). [Publisher full text](https://link.springer.com/article/10.1186/s40623-026-02510-y).

[19] D. Zhang, I. Lestas and L. Qiu, “Local stability of congestion control protocols: A MIMO gain and phase perspective,” *Automatica* 179 (2025), article 112435. DOI: [10.1016/j.automatica.2025.112435](https://doi.org/10.1016/j.automatica.2025.112435). [Publisher record](https://www.sciencedirect.com/science/article/abs/pii/S0005109825003292); [Cambridge author manuscript](https://api.repository.cam.ac.uk/server/api/core/bitstreams/37887512-87cf-4587-a050-4089660f0687/content).

## 文献可得性与查新范围

The comparison is targeted, not an exhaustive priority certification. For the new dynamic classification, [10] was checked in its institutional full text, especially its fixed-domain analytic-interpolation formulation and Theorem 2.14; its DOI was cross-checked in a published bibliography because direct DOI retrieval failed. In [11], technical comparisons use the arXiv v1 author manuscript, particularly its assumptions and Theorems 4–5, while publication metadata was checked against the official institutional record. For [12], an author version and the institutional published copy were inspected, including interpolation-preserving approximation. For [13], the published institutional text was inspected for its gain/phase uncertainty classes and multiplier characterizations.

These works establish that conformal synthesis, frequency-dependent forbidden regions and interpolation-preserving rational approximation are prior techniques. The present proof does not claim ownership of them. The comparison found no directly encompassing law-by-law theorem with the exact normalized family, endpoint assumptions, pure-family premise and real-rational strict-failure conclusion of G1 in the inspected sources. This limited finding does not assert that no equivalent result exists elsewhere.

The earlier comparisons in Parts A–F retain their stated scope. In particular, the two-response cancellation mechanism of [9] is credited as prior work; the fixed-$A$ contribution in H1 is its constrained positive-grounding realization and exact spring elimination, not the generic cancellation principle.

For the extended comparison, [14] was inspected in the author manuscript for its uncertainty-class definitions, necessity arguments in Theorems 1–2 and frequency-weighted result in Theorem 4. The 2022 addendum was not read in full and is not used to claim a theorem-level exclusion. In [15], the accepted manuscript's setting and Theorems 6–7 were inspected; not every proof was independently rederived.

For [16], official metadata was retrievable through search, but the official full-text endpoint did not open. The inspected PDF was a mirror of the paper with matching title, authors and version. The comparison uses its realizability definition, Lemma 3 and Theorems 6–9; it does not claim complete verification of all equivalence proofs. It is cited as a preprint. For [17], the inspected scope was its abstract, introduction, contribution statements and problem definition, not all proofs. Neither source is treated as a published result or as having settled the present kernel classification.

For [18], publisher metadata, the introduction and Sections 4.2.1–4.2.2 were inspected. The comparison distinguishes that concrete two-block aging-law analysis from the all-clock, all-finite-spectrum RRF property in J. This targeted search, including recent converse and region-realizability literature, was current to 2026-12-09. Nonappearance of an identical result in the inspected sources is not proof of global priority.

For [19], publisher metadata and the Cambridge author manuscript were checked, including the model, Theorems 4 and 6, and the discussion of verification and conservatism. Its sufficient critical-frequency criterion is credited explicitly; the complete appendix proofs were not independently rederived.

