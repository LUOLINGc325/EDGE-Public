# Local ideal at the comparable zero chart

For the separate local ideal I in the Gamma nonzero, B=0, r=1, x->0 chart, polynomial division in p=cP gives term counts 40,112,168,240,330,440,572 at orders 4,6,7,8,9,10,11. Let a=k_1, c=x_1, d=E_1, and y=d+1/8. Set
$$
 H=8y-a,\qquad U=c+12y-3a^2/4,\qquad V=p-65c/36+25y/3.
$$
The candidate K=(U,V,aH,H^2+a^2) contains I by exact polynomial reduction. Its quotient has dimension four and contains the relation c^2=0. At the only support point of K, the four rows of orders 4,6,7,8 span K modulo its maximal ideal times K. Relative to the four generators displayed, their primitive numerical rows are
$$
 (-24,0,86,33),\ (168,288,-322,-99),\
 (7000,12384,-2430,1395),\ (15800,28224,-5430,3195).
$$
Their determinant is -1990656000. Hence I and K agree locally at this rational point by Nakayama's lemma. Direct computations modulo 1009 and 65521 gave the same quotient length four. The ordinary Macaulay span modulo 1009 first contained c^2 at weight 16 among the tested increasing bounds (weights 1,1,1,2). At weight 15 the 1955-by-2160 matrix had rank 1772 and missed c^2. At weight 16 the 2742-by-2685 matrix had rank 2348 and contained c^2.


The equality established here is local at the specified rational point. The exclusion for actual phase curves follows from [the zero-Euler divisor argument](comparable-zero-euler.md).
