# Stationary comparable characteristic poles at infinite shear

On the generic curvature fibre, let w and M have the same pole order, let σ²=−1 and L/M tend to σ, and suppose J=L²+M² has a pole of relative order 0<s<2 in w. The stationary alternative of the characteristic residue calculation has t=w/(σM) tending to −2. It cannot occur for any constant physical profiles.

## Local variables and elimination

Write δ=X/(σM), n=L−σM, E=1/M, N=n/M, H=1/(Mn), G=t+2. Thus NH=E². With v(E)=1 the other weights are v(N)=2−s and v(H)=s. Along the residue divisor,
$$
k=δ\log M=-2,\qquad u=δ\log n=4,\qquad v_0=δk=0,\qquad
δ\log z=-6,\quad δ\log E=2,\quad δ\log N=6,\quad δ\log H=-2.
$$
Here and below z denotes a transcendental residue whenever evaluated on the generic curvature fibre. A function in the algebraic residue field with zero derivative under δ is constant. This follows by differentiating the minimal polynomial in characteristic zero over the one-variable field with δz=−6z.

The physical chart solves δu and δv₀ using two curl rows. Write C for its remaining normalized physical curl row. On E=N=H=0 the exact solution for every t is (k,u,v₀)=(−2,8/(t+4),0). At t=−2 three constant pivots of the seven rows δʲC/j! for 0≤j≤6 allow formal elimination of k,u,v₀ over the residue function field. The four remaining rows are a vector R(G,E,N,H;z) of power series, with R(G,0,0,0)=0. Any actual divisor branch satisfies all four series after substitution. Use NH=E² to reduce every monomial.

The accompanying script derives the Taylor coefficients directly from the physical chart. Define
$$
P=Ak_1-2Am-h_{12}+41/16,\qquad Q=64Ak_1h_{03}-128Amh_{03}+123h_{03}-16h_{13}.
$$
For arbitrary P, the first E-column is identically zero as a function of t. For P=0 the first H-column is also identically zero. For P≠0 the N and H columns together vanish in the direction
$$
 N/H=-3Pt(t+4)^2/[608z(t+2)].
$$
These identities hold before any truncation in t+2. The program checks the scalar curl equation and the three linear transport equations for their explicit rational first-order solutions over the field of rational functions of t. Since the three eliminated rows are invertible at t=−2, these transport solutions give the stated identities for the projected rows on the entire formal neighbourhood as well.

At G=0 the linear N-column vanishes and the first component of the linear H-column equals −4σP/z. Denote by a the coefficient of GN and by c_V the coefficient of the monomial V, all at the origin. For every P the first component of a is 304σ/3, and the determinant of the first two components of a and c_(N²) is 29184σ.

## Slower growth of n/M

For s>1 put x=E/N, so E=Nx and H=Nx² with both N and x small. R is divisible by N. After division, its first component has nonzero G derivative a₁ at the origin. Solve it formally for G=g(x,N). At N=0 all remaining rows vanish on this graph. For P≠0 this follows from the complete first variation above, since the equation
$$
608z(t+2)+3P x²t(t+4)^2=0
$$
determines its unique root t=−2 at x=0. For P=0 the unique solution is G=0. Thus the other rows on the graph can be divided by N once more. At x=N=0 the second residual after this last division is, up to a nonzero factor, the determinant of a and c_(N²), which is nonzero. This excludes all s>1, including arbitrarily close approaches to the first-variation graph.

Suppose s≤1 and P≠0. The linear H term is the uniquely least term among terms with nonzero coefficient. At s=1 the competing E and N linear terms have zero coefficients at G=0, and every pure G term vanishes. This excludes the case.

## Zero first profile

Set P=0 for the rest. At homogeneous degree two in (G,E,N,H) the exact support after NH=E² is GN,N²,EH,E²,EN. At degree three denote the GH² coefficient by b and the H³ coefficient by c_(H³). Write [v,w] for the first-two-row determinant. The original rows yield
$$
\begin{aligned}
 [a,c_{N²}]&=29184σ,& [a,c_{E²}]&=-140467σ/(18z),&
 [a,c_{EN}]&=0,\\
 [a,c_{EH}]&=1387σQ/z²,&[c_{EH},b]&=9855Q/(131072z^4),&
 [b,c_{H³}]&=-114825σ/(134217728z^5).
\end{aligned}
$$
Every component of c_(EH) is divisible by Q. The components of b contain only z⁻², those of c_(H³) contain only z⁻² and z⁻³, and those of c_(E²) contain only z⁰ and z⁻¹.

For s=1, N/E has nonzero residue h=Cz^(−2/3) by the displayed residue transport. If v(G)<1 then GN is the unique least term. Otherwise divide by E² and take the determinant with a. This gives
$$
 29184σh²+1387σQ/(z²h)-140467σ/(18z)=0.
$$
The last term has exponent −1, while the other two have exponent −4/3. This contradicts transcendence of z.

For 0<s<1 set d=min(2−s,2s). Among terms depending on G the only possible lowest-order contributions arise from G(aN+bH²). Indeed the first E and H columns vanish identically in G, the first N-column starts at G, and the H²-column starts at G. EH and E² have weights greater than d. All terms of larger G degree with these same monomials are strictly higher. The candidates independent of G at the first competing order are EH,E²,H³. Monomials EH^k with k≥2 and H^k with k≥4 have weight strictly above the lesser of E² and H³, apart from H^k where k≥4 and s is small, which is still above H³. Products involving N beyond these candidates are strictly higher than E² after reducing NH.

For 0<s<1/2 the leading comparison is bGH² against c_(H³)H³. Their determinant is nonzero. For 1/2<s<1 a nonzero Q would make EH the least G-independent term. For s>2/3 compare with aGN, and for s<2/3 compare with bGH². Each indicated determinant with c_(EH) is nonzero. At s=2/3, N/H² has residue S=Cz^(−5/3). The determinant of aS+b with c_(EH) has distinct powers z^(−11/3) and z⁻⁴ when Q≠0. Thus throughout this open interval Q must vanish.

With Q=0, if s>2/3 compare aGN with c_(E²)E². If s<2/3 compare bGH² with c_(H³)H³. Their respective determinants are nonzero. At s=2/3 the competing vectors are aS+b and c_(E²)S+c_(H³). Their determinant contains the unique power z^(−13/3) from S²[a,c_(E²)] with coefficient −140467σC²/18. All other powers lie in {−14/3,−11/3,−5}. This excludes s=2/3 as well. These determinant arguments include all orders of G and G identically zero: each single vector is nonzero, and when both terms have equal order their vectors are independent.

At s=1/2 and Q=0 the same b,H³ determinant suffices. Assume Q≠0. Now v(G)≥v(H), since otherwise GH² is uniquely least. Set H=ε, G=εg, E=ε²y, N=ε³y². The degree-three physical compatibility condition reads
$$
 b g+c_{EH}y+c_{H³}=0.
$$
Its first two components have invertible coefficient matrix. Their unique solution, which satisfies the other two components, is
$$
 y_0=σq/z,\qquad g_0=σm²-3h_{03}-σ/(48z),\qquad q=-7655/(672768Q).
$$
After division by ε³ the implicit function theorem gives g=g₀+O(ε) and y=y₀+O(ε), also on ramified arcs. Hence at degree four the only new variables are the first corrections to g,y and the three freely eliminated angular corrections. The two successive residual pivots are −15/(2048z²) and −7655/(65536qz²). In the two remaining physical equations the z⁻⁴ coefficients are respectively 3843145/4133486592 and 19215725/3100114944; every other term has higher z power. Neither equation can hold identically on a generic curvature fibre.

The program `spatial_stationary_characteristic_shear.py` uses only the product physical chart and its dependencies. It regenerates the fourth-order chart, verifies the complete first variations symbolically in t, all listed determinants and supports, and the two fourth-order coefficients. Run it with the same PYTHONPATH as `spatial_characteristic_shear_chart.py`.
