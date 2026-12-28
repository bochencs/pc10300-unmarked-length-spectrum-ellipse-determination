# Inclusion in the unmarked length set of an ellipse

This paper concerns [PC-10300](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10300) and [PC-13455](https://openrsi.foundation/openrsi-physics/#commons/p/PC-13455).

## 1. Statement

Let \(\mathcal L(B)\) be the set of reflected periodic lengths of a planar billiard \(B\), including iterates. Adjoin the positive integer multiples of its perimeter to get \(\Lambda(B)\). Retain no labels or multiplicities. Let \(E\) be an ellipse of eccentricity \(0\le e<1\).

**Theorem.** Fix any such ellipse, including a circle. Let \(B\) be any bounded convex domain with \(C^3\) boundary containing no line segment. If
\[
                           \mathcal L(B)\subset\Lambda(E),       \tag{1}
\]
then \(B\) is smooth with positive curvature. Its billiard admits a whole grazing annulus foliated by individually invariant essential circles. On each dyadic band of sufficiently small positive rotation numbers, the map is conjugate to an integrable twist by local canonical coordinates as specified in §8.

**Weaker data.** The conclusion still holds if (1) is required only for reflected trajectories of sufficiently small positive rotation number. When \(B\) has positive curvature it suffices to know that its **maximal lengths** \(M_B(p,q)\) for all reduced rationals \(0<p/q<\epsilon\), for some \(\epsilon>0\), each belong to \(\Lambda(E)\). No winding or count is supplied on the reference side.

**Corollary using the phase-foliation theorem.** Under the same hypotheses \(B\) is congruent to \(rE\) for some positive integer \(r\). All such dilations satisfy (1). In particular \(\Lambda(B)=\Lambda(E)\) forces congruence with \(E\).

For this last classification we use [Continuous Phase Foliations Create Analytic Caustic Collars, Theorem 1.1](https://github.com/openai/math/tree/main/preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026), a September 2026 preprint, and thereby its [physical collar companion](https://github.com/openai/math/tree/main/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026). The theorem above is independent of both. The only uses of the two earlier papers of this project are the reduction from zero curvature and the reduction from finite regularity in §4. For a smooth, positively curved \(B\) neither reduction is required.

[Koval, Theorem 3 and Appendix A](https://link.springer.com/article/10.1007/s00222-025-01397-y) obtains local determination with high norm control and a conditional global result via a conjecture on rational caustics with bounded numerators. Here no closeness or derivative bound on \(B\) is given. The unmarked set permits collisions from other windings, librating trajectories and perimeter multiples. We show that very close distinct values are sparse among small rotations for each fixed ellipse. An iteration measures actions to second order on this supply of separated rational steps. A double pole with a nonnegative coefficient recovers the missing resonances. The resulting exact conjugacy gives a full foliation.

## 2. Ellipse lengths and dependence on eccentricity

Normalize the larger semiaxis to one. For a circle use \(vA(v,0)=2\sin(\pi v)\), with the half-turn included, and \(A(0,0)=2\pi\). This follows from the constant impact step. In the rest of §2 take \(e>0\). Put \(b=\sqrt{1-e^2}\) and \(P(e)=4\mathbf E(e)\). Use Legendre integrals \(F(\phi,k),\mathbf E(\phi,k)\) with modulus \(k\) and complete integrals \(K(k),\mathbf E(k)\). We record the formulas of [Sieber, (14)–(18), (21)–(25)](https://arxiv.org/pdf/chao-dyn/9611006) and [Koval, (2.13)–(2.17)](https://arxiv.org/pdf/2111.12171). The parameter in the next formulas is \(m=k^2\), with the reciprocal modulus used in the hyperbolic case.

A trajectory tangent to a confocal ellipse with \(p\) turns and \(q\) links has length \(pA(v,e)\), where \(v=p/q\in(0,1/2)\). In terms of \(e^2<m<1\),
\[
 \sin\phi=\frac{\sqrt{1-e^2/m}}{b},\qquad
 2v=\frac{F(\phi,\sqrt m)}{K(\sqrt m)},\qquad
 vA(v,e)=2\sin\phi-\frac{2e}{\sqrt m}\mathbf E(\phi,\sqrt m)
                +\frac{4ev}{\sqrt m}\mathbf E(\sqrt m).       \tag{2}
\]
At \(v=0\) put \(A=P\), and at \(v=1/2\) put \(A=4\). Thus \(pA\) at these endpoints gives the perimeter multiples and the iterated major diameter.

A hyperbolic caustic gives length \(qH(t,e)\) with even \(q\), \(t=j/q\in(\arccos(e)/\pi,1/2)\). In terms of \(0<m<1\),
\[
 \sin\phi=\frac b{\sqrt{1-e^2m}},\qquad
 2t=\frac{F(\phi,\sqrt m)}{K(\sqrt m)},\qquad
 H(t,e)=2\sin\phi-2e\mathbf E(\phi,\sqrt m)
                            +4et\mathbf E(\sqrt m).           \tag{3}
\]
The endpoints give \(2b\) and \(2\), including both iterated diameters. We also list \(2bq\) separately for every even \(q\). These formulas exhaust the values. At the degenerate caustic a nonaxial ray through a focus is asymptotic to the major axis and is not periodic. Indeed in the eccentric anomaly \(u\) with boundary point \((\cos u,b\sin u)\), the two endpoints of a chord through \((f,0)\) have half-angle tangents with product \(-(1-f)/(1+f)\), by the chord equation. Alternating \(f=e,-e\) multiplies the tangent after two links by a fixed positive factor different from one. The two foci alternate by the reflection property. No coprimality is needed in these lists.

The following uniform assertions hold for \(e\) in any compact interval \(J\subset(0,1)\). Each function in (2) and (3) is analytic in \(e\) at a fixed label, with analytic extension across the lower threshold in (3). All fixed-order \(e\)-derivatives are jointly continuous in label and eccentricity, including the indicated endpoints. The lengths per turn in (2) and per link in (3) are bounded above and bounded away from zero.

To check these assertions, the complementary integral identity [Sieber, (15)](https://arxiv.org/pdf/chao-dyn/9611006) gives
\[
 \begin{split}
   (1-2v)K(\sqrt m)&=\int_0^e\frac{dy}{\sqrt{(1-y^2)(m-y^2)}},\\
   (1-2t)K(\sqrt m)&=F(\arcsin e,\sqrt m).
 \end{split}                                                   \tag{4}
\]
The first right side decreases strictly in \(m\). In the second line, the ratio of the right side to \(K\) has strictly negative derivative in \(m\). Indeed \(\partial_m\log(1-m\sin^2 u)^{-1/2}\) is strictly increasing in \(u\in(0,\pi/2)\), so its weighted mean on the shorter initial interval is smaller. This also applies at \(m=0\), where \(t_m=eb/(4\pi)\). At \(v=0\) use the local variable \(z=\sqrt{m-e^2}\) in (2). The step is odd analytic with positive linear coefficient in \(z\), and \(vA\) is odd analytic. Thus \(A\) is analytic in \(v^2\) near zero. Its expansion is
\[
       A(v,e)=P(e)-C(e)v^2+O(v^4),\qquad
       C(e)=\frac1{24}\left(\int_{\partial E}\kappa^{2/3}ds\right)^3.  \tag{5}
\]
For example the coefficient follows by setting \(v=1/q\) in the leading arc-minus-chord term derived in §4 below.

At the upper endpoint set \(d=1-m\) and \(\delta=1-2v\) or \(1-2t\). Both equations have the form \(\delta K=I(e,d)\) with \(I\) positive analytic near \(J\times\{0\}\). By [DLMF (19.12.1)–(19.12.2)](https://dlmf.nist.gov/19.12), the complete integrals have convergent analytic-logarithmic expansions there,
\[
 K=\log(4/\sqrt d)+O(d|\log d|),\qquad
 \mathbf E=1+O(d|\log d|).
\]
Thus \(d\le C_J\exp(-c_J/\delta)\). Differentiation at fixed label in the variable \(\log d\) is harmless. The derivative of \(\delta K-I\) in that variable is \(-\delta/2+o(\delta)\), and each fixed higher partial derivative is bounded. Induction gives polynomial bounds in \(\delta^{-1}\) for all fixed \(e\)-derivatives of \(\log d\). The corresponding derivatives of \(d\) are exponentially small. In (2) and (3) the missing tail of the second integral is \(d\) times an analytic function of \(e,d\). Indeed \(\cos\phi\) equals \(\sqrt d\) times such a function, and \(u=\pi/2-\sqrt d\,y\) gives a bounded integral with analytic endpoint and integrand after extracting \(d\). Consequently
\[
  vA=2-2e+4ev+O_J(\exp(-c'_J/\delta)),\qquad
  H=2-2e+4et+O_J(\exp(-c'_J/\delta))                         \tag{6}
\]
with analogous estimates after any fixed number of \(e\)-derivatives, allowing a smaller \(c'_J>0\).

For a lower bound, on \([0,\phi]\) one has
\(\cos u\ge a_*\sqrt{1-m\sin^2u}\), with equality at \(\phi\), where \(a_*=e/\sqrt m\) in (2) and \(a_*=e\) in (3). This follows by squaring. Hence \(A\ge4e\) and \(H\ge4et\). The upper bounds follow by continuity. We will also use \(A\le P\), true on rational labels by summing the oriented arc lengths and elsewhere by continuity.

## 3. Separated steps near each small rotation

Write \(J_e(v)=vA(v,e)\). We use the [spacing theorem and its consequence in §6](SPACING-10300.md). For fixed positive integers \(r,\mu\), there are \(w_*>0\), \(D'>0\) such that the following holds for every sufficiently large \(K\). Put \(T=K^{10000}\). Every interval of length \(K^{-100}\) in \([K^{-1/100},w_*]\) contains a reduced rational step \(w=2\pi p/q\), with \(T\le q\le 2T\), for which
\[
        L=\mu q J_e(rp/(\mu q)),\qquad
       \operatorname{dist}\big(L,\Lambda(E)\setminus\{L\}\big)
                                                   \ge T^{-D'}. \tag{7}
\]
We call these steps separated. The proof counts nearby collisions by a projective determinant argument and uses differential invariants of the action curve to treat possible linear components. It permits arbitrarily close collisions at individual exceptional labels. Sections 6–7 will require only (7) on the indicated supply of steps.

## 4. The input on a comparison table

Write \(P_0=P(E)\), \(c_0=(2\pi)^{-1}\int_{\partial E}\kappa^{2/3}ds\) and \(P_B,c_B\) for the corresponding quantities of \(B\). By [the flat-point theorem](PROOF-13455.md), (1) forces positive curvature on \(B\). Its proof only uses the one-turn maxima, their doubles and the two-turn reflected lengths of its §4, all at rotation number tending to zero. Thus from this point we assume positive curvature and use only the weaker membership condition on the maximal lengths.

Let \(M_B(p,q)\) be the maximal perimeter of a \(q\)-link polygon winding \(p\) times with each forward arclength increment in \([0,P_B]\). Fix \(p\) and let \(q\) tend to infinity through integers coprime to \(p\). The maximum is attained at a reflected polygon. Indeed a zero step allows insertion of another vertex splitting a genuine chord, and a full-perimeter step adjacent to a genuine step allows a small transfer to that step, strictly increasing the sum by the triangle inequality. Interior stationarity is reflection. The equally spaced trial has arc-minus-chord sum \(O_p(q^{-2})\). Thus all steps of a maximizer are small, and the adjacent arclength increments \(d,d'\) satisfy \(d'=d+O(d^2)\) by the incidence angles. Summing the logarithmic ratio bound over the fixed total arc proves comparability of all increments with \(1/q\).

Use the lifted angle \(x\), of period \(2\pi\), satisfying \(dx=\kappa^{2/3}ds/c_B\). For \(X=x+w\) put
\[
                S(x,X)=\text{forward arc from }x\text{ to }X
                                       -\text{chord length}.
\]
Then
\[
           S(x,x+w)=c_B^3w^3/24+o(w^4).                         \tag{8}
\]
For \(C^3\) this is [the regularity paper, (4)](REGULARITY-10300.md), using the vanishing first two moments of its linear kernel. For a smooth table it follows directly from the cubic arc-minus-chord formula and antisymmetry upon signing both lengths. The cubic coefficient is independent of \(x\), so the quartic coefficient is zero. The smooth remainder is \(O(w^5)\). By convexity of the cube and the uniform \(x\)-grid trial, we obtain, for \(s=2\pi p/q\),
\[
               pP_B-M_B(p,q)=q c_B^3 s^3(1/24+o_p(s)).          \tag{9}
\]
For the reference ellipse all fixed-turn maxima at large \(q\) lie on the elliptic branch in (2) by their small incidence angles. This proves (5).

The only finite positive limit points of distinct lengths of \(E\) are \(nP_0\), \(n\in\mathbb N\). Indeed §2 bounds the counts of librations and both diameters at bounded length. On the elliptic branch the numerator stays bounded and an unbounded denominator forces the label to zero. Every multiple is attained as a limit by (5). Equation (9) with \(p=1\) and membership of the maxima therefore imply \(P_B=rP_0\) for a positive integer \(r\). For any fixed \(p\), at all sufficiently large coprime \(q\), membership in the reference set necessarily realizes \(M_B(p,q)\) as the elliptic value with numerator \(rp\) and some denominator \(q'\to\infty\). Compare (5) and (9) to get
\[
               q'=\mu q+o_p(1),\qquad \mu=(r c_0/c_B)^{3/2}.
\]
Consecutive \(q\)'s at \(p=1\) force \(\mu\in\mathbb N\). Therefore
\[
             M_B(p,q)=rpA(rp/(\mu q),e)                        \tag{10}
\]
eventually at every fixed \(p\) along the coprime denominators. The threshold can depend on \(p\).

Since \(A\) is analytic in the square of its label at zero, (10) gives the common all-orders expansion in the [regularity theorem, (1)](REGULARITY-10300.md). It applies directly to this \(C^3\) table and proves smoothness. We used finiteness of the values at bounded count on the ellipse. Its families of periodic rays cause no finiteness assumption on the number of rays.

For the remainder of the proof put
\[
         g(w)=\frac{wP_B}{2\pi}
               -\frac{rw}{2\pi}A\left(\frac{rw}{2\pi\mu},e\right).
                                                                  \tag{11}
\]
This is odd analytic at zero, \(g(w)=c_B^3 w^3/24+O(w^5)\), and \(g''(w)\asymp w\) for small positive \(w\). For \(w=2\pi p/q\) small enough, \(pP_B-qg(w)\) is a reference length with labels \((rp,\mu q)\). At any separated step of §3, a maximal polygon of \(B\) with the original labels \((p,q)\) and mean defect differing from \(g(w)\) by strictly less than \(T^{-D'}/q\) must then have mean defect exactly \(g(w)\).

## 5. Generating functions and preparation to finite order

Use cylinder coordinates \((x,t)\). The generating function \(S\) means that a transition \((x,t)\mapsto(X,T)\) satisfies
\[
                          t=-S_1(x,X),\qquad T=S_2(x,X).
\]
For (8), \(t=(ds/dx)(1-\cos\alpha)\), where \(\alpha\) is the outgoing angle from the positive tangent. At the other endpoint there is the same relation with the reflected outgoing angle. In particular small positive \(t\) parametrizes the full grazing end. The twist is positive because \(-S_{12}\asymp w>0\). Periodic configurations are critical points of the sum of \(S\), and the total action with \(p\) turns is \(pP_B\) minus total length.

Here are the exact coordinate changes we will use. Let \(\chi(x,t)\) be periodic in \(x\), and let \(\psi_\lambda=(\rho_\lambda,\sigma_\lambda)\) be the time-\(\lambda\) flow of \((\chi_t,-\chi_x)\). All uses have \(0\le\lambda\le1\) on a band with room for the flows. Then
\[
  \psi_\lambda^*(t\,dx)=t\,dx+dJ_\lambda,\qquad
  J_\lambda=\int_0^\lambda(t\chi_t-\chi)\circ\psi_u\,du .
\]
Use old coordinates equal to \(\psi_\lambda\) of new coordinates. For prescribed \(x,X\), solve
\[
 \begin{split}
 \sigma_\lambda(x,t)&=-S_1(\rho_\lambda(x,t),\rho_\lambda(X,T)),\\
 \sigma_\lambda(X,T)&= S_2(\rho_\lambda(x,t),\rho_\lambda(X,T)).
 \end{split}                                                     \tag{12}
\]
The local existence and bounds for this system are given at each use below. The new generating function is
\[
 S_\lambda(x,X)=S(\rho_\lambda(x,t),\rho_\lambda(X,T))
                                      +J_\lambda(x,t)-J_\lambda(X,T).
\]
Differentiating in \(x,X\) gives \(dS_\lambda=-t\,dx+T\,dX\). When varying \(\lambda\) at fixed endpoints the terms from varying \(t,T\) cancel by the same identity. Since \(\chi\) is constant on its own flow,
\[
                 \partial_\lambda S_\lambda
                               =\chi(X,T)-\chi(x,t).              \tag{13}
\]
All periodic action sums are preserved by telescoping, with no additive constant. The flows lift with degree one and the endpoint momenta agree at each critical vertex, so the integers \(p,q\) are preserved. We always use the lifts with small positive old and new steps.

We write \(S(x,x+w)=g(w)+f(x,w)\) also after a coordinate change. A finite number of such changes can arrange that \(f\) vanishes to any prescribed order at \(w=0\), smoothly up to the boundary in \(x,w\). Here are details of the induction. At the start \(f=O(w^5)\). Suppose
\[
                   f=w^a F(x)+O(w^{a+1}),\qquad a\ge5.
\]
We claim that \(F\) has zero mean. At \(w=2\pi/q\), consider the total action on
\[
             x_i=x+iw+y_i,\qquad y_{i+q}=y_i,\qquad \sum_i y_i=0 .
\]
Choose an actual one-turn maximizing polygon and express it in the current coordinates. Before any change it has steps comparable to \(w\) by §4, and each preceding finite change displaces the angles by \(O(w^2)\) in either direction as proved below. Hence it has a representation of the displayed form with comparable steps. At \(y=0\) the residual gradient per vertex is \(O(w^a)\), since the \(f_w\) terms are differenced across one step. Along the line segment from the grid to this polygon, all steps stay comparable to \(w\), and the Hessian on mean-zero variations \(z\) is bounded below by \(c' w\sum_i|z_{i+1}-z_i|^2\). Indeed the \(g\) contribution has this bound. With \(\Delta z_i=z_{i+1}-z_i\), the error is bounded by
\[
 C\left(w^a\|z\|_2^2+w^{a-1}\|z\|_2\|\Delta z\|_2
                                      +w^{a-2}\|\Delta z\|_2^2\right).
\]
Use \(\|z\|_2\le Cq\|\Delta z\|_2\). Thus the least eigenvalue is at least \(c'' w^3\). The endpoint is stationary, so it has no larger action than the grid by convexity along the segment. Minimizing the quadratic lower bound gives an action difference at most \(O(qw^{2a-3})\). By (10) and preservation of the periodic action, the maximizing polygon has mean defect exactly \(g(w)\). Dividing the resulting grid estimate by \(w^a\) and taking the limit of the uniform-grid averages proves \(\langle F\rangle=0\), since convergence of these averages is uniform in \(x\).

Choose a periodic primitive \(h'=-F\) and put
\[
                   \chi(x,g'(w))=w^{a-1}h(x).
\]
The inverse of \(g'\) here is the positive branch. In a band \(w=\delta W\) with \(W\) bounded above and away from zero, use \(t=\delta^2 u,\ T=\delta^2 U\). The quantity \(\delta^{1-a}\chi(x,\delta^2u)\) is smooth to \(\delta=0\) on compact positive \(u\)-intervals by (11). The vector field in \(x,u\) is \(O(\delta^{a-3})\) in every fixed smooth norm. Thus the scaled flows are the identity up to this order. The old step divided by \(\delta\) differs from \(W\) by \(O(\delta^{a-4})\), uniformly on product sets of the two scaled momenta. Dividing (12) by \(\delta^2\) now gives a smooth system at \(\delta=0\), with identity matrix in the two unknowns at zero. The implicit function theorem gives a smooth solution with \(u,U\) tending to \(c_B^3 W^2/8\). In particular \(U-u=O(\delta)\). The two angular flow displacements therefore differ by \(O(\delta^{a-2})\) in unscaled angle since both the initial angles and the scaled momenta differ by \(O(\delta)\). Equation (12) then gives
\[
                    t,T=g'(w)+O(w^{a-1}).
\]
In (13), replacing both momenta by \(g'(w)\) costs \(O(w^{2a-4})\), since \(\chi_t=O(w^{a-3})\). We obtain
\[
             S_{\lambda=1}(x,x+w)-S(x,x+w)
                 = w^{a-1}(h(x+w)-h(x))+O(w^{2a-4}),
\]
where the left side denotes the time-one change in function value. This cancels the order \(a\) term. Smoothness to zero follows by taking \(W=1,\delta=w\) in the smooth systems just described. The argument also shows the finite composite embedding into the original cylinder is the identity up to \(O(\delta^2)\) in scaled coordinates with all fixed derivatives. This proves the induction.

### 5.1. Tracking actual maximizing polygons

Only the maximal values near zero will be used from now on. To measure a transformed action by these values we need one actual maximizing orbit in a specified band, uniformly even when \(p\) grows.

Let \(x_i\) be the lifted \(x\)-coordinates of an original maximizing polygon, repeated with \(x_{i+q}=x_i+2\pi p\), and write \(w=2\pi p/q\). For all integers \(i,m\),
\[
                   |x_{i+m}-x_i-mw|\le 2\pi.                  \tag{14}
\]
Indeed the polygon and any shift \(x_{i+m}-2\pi n\) are pointwise ordered. If they cross strictly across an edge, sorting them into pointwise minimum and maximum gives two admissible polygons with larger total length, impossible. The chord function has strictly positive mixed endpoint derivative, the product of incidence sines times the two endpoint speeds divided by chord length, giving this strict inequality upon integrating over the crossed rectangle. All steps stay admissible since both starting sequences have increments in \((0,2\pi)\). In the absence of strict crossings the sorted polygons are also maximizing. At a tie they satisfy the same stationarity equation at their shared vertex. The derivative in that vertex of the two adjacent chord lengths is strictly increasing in each neighboring coordinate by the same mixed derivative. Hence both neighbors must coincide too, and so the two sorted polygons are identical. This proves the ordering. Averaging \(x_{i+m}-x_i\) over \(i\bmod q\) gives \(mw\), proving (14) by comparison with the two adjacent integer multiples of \(2\pi\).

As \(w\downarrow0\), every step is \(w+O(w^{3/2})\). To see this, a block of \(\lceil4\pi/w\rceil\) consecutive steps has sum bounded above and below by positive constants, by (14). In each such block there is a step at most \(Cw\). Propagating the short-step logarithmic bound in §4 over a bounded arc shows all steps are \(O(w)\), using the preceding block for each given vertex. The logarithmic bound holds also in the smooth \(x\)-coordinate. Applied across each whole block it now gives the lower bound \(cw\) as well. In the Euler equation for (8) with smooth remainder \(O(w^5)\), the leading derivative is \(c_B^3 w_i^2/8\) at a step \(w_i\). Thus adjacent steps differ by \(O(w^3)\). Averaging on blocks of length \(\lfloor w^{-3/2}\rfloor\) in (14) gives the assertion. Repetitions of the same period are allowed.

After the finite preparation, all maximizing polygons of mean step in \([\delta/2,3\delta]\) therefore admit inverse images with steps in \([\delta/3,4\delta]\) and \(t\asymp\delta^2\), for small \(\delta\). The inverse flows are \(O(\delta^2)\) from the identity in scaled coordinates. At each change the transformed transition is the solution of (12) by local uniqueness there, since its scaled momenta tend uniformly to the indicated leading values. Equation (14) remains valid with the bound enlarged to \(2\pi+1\) as long as the total angular displacement of the coordinate changes is less than \(1/2\).

We will repeatedly use the following elementary observation. In a transformed band with \(g''\asymp\delta\), suppose an orbit has all its steps in the band, block discrepancy bounded by \(2\pi+1\), and \(\|f\|_{C^1}\le C K^{1-b_*}\). Assume \(\delta^{-1}\le K\) and \(b_*>4\). The Euler equation gives
\[
  |w_{i+1}-w_i|\le C K^{2-b_*},\qquad
  |w_i-w|\le C K^{1-b_*/2}.                                  \tag{15}
\]
For the second estimate average the first over blocks of length \(\lfloor K^{b_*/2-1}\rfloor\) and use the discrepancy bound. This estimate does not require the coordinate changes to preserve the original ordering.

## 6. One step of the iteration

Fix integers
\[
   b_*>10^7(D'+100),\qquad H_*=b_*^2,\quad R=H_*+8b_*,\quad D_0=20R .
\]
For a small \(\delta>0\), work on the step interval \(I_0=[\delta/2,3\delta]\). Set
\[
    K_0=\delta^{-D_0},\qquad K_{n+1}=K_n^{1+10/b_*}.
\]
At each step put \(K=K_n\) and remove a margin of \(K^{-1/2}\) from each end of \(I_n\) to form \(I_{n+1}\). These intervals all contain \([3\delta/4,5\delta/2]\) for small enough \(\delta\). Below we may spend a fixed fraction of the margin for each of finitely many operations. All neighborhoods of width \(C_R/K\) or \(O(K^{10-b_*})\) lie well within such a fraction.

On \(\mathbb T\times I_n\) in variables \(x,w\), the inductive bounds are
\[
                     \|f\|_\infty\le K^{-b_*},\qquad
                     \|f\|_{C^R}\le K^{H_*}.                   \tag{16}
\]
They hold initially by taking the preparation order larger than \(D_0 b_*+R+10\) and then choosing \(\delta\) sufficiently small. Throughout the iteration constants can depend on the original table, \(g\) and the fixed exponents, and are independent of \(n,\delta\). With, for instance, one tenth of the margin removed, Taylor interpolation at scale \(K^{-1}\) gives
\[
                   \|f\|_{C^j}\le C_R K^{j-b_*},
                                       \qquad 0\le j\le R.       \tag{17}
\]
Indeed on the rescaled unit ball the Taylor polynomial of degree \(R-1\) has supremum at most \(C_R(K^{-b_*}+K^{H_*-R})\). Its coefficients satisfy the same bound by equivalence of norms. The derivative of order \(R\) already satisfies the estimate by (16).

For tracking orbits, take \(J_0=[\delta/3,4\delta]\) and, for \(n\ge1\), let \(J_n\) be \(I_{n-1}\) with \(0.95K_{n-1}^{-1/2}\) removed from each end. We maintain (17) on \(J_n\supset I_n\) as well. The preparation gives it on \(J_0\). At later steps (16) will be proved with \(0.9\) of the preceding margin removed, so the same interpolation gives (17) on \(J_n\). Each original maximal polygon with \(w\in I_n\) has a transformed orbit with steps in \(J_n\) and the discrepancy bound of §5.1. This holds initially there, and §7 verifies its preservation. In particular (15) holds on these orbits.

### 6.1. Second-order measurement at nearby rational steps

Put \(M=10000,\ T=K^M\). Take any of the separated rational steps \(w=2\pi p/q\) of §3 with \(T\le q\le2T\) and two tenths of the margin removed from \(I_n\). Express a transformed maximizing polygon as \(x_l=x+lw+y_l\) with mean-zero \(y\). By (15),
\[
                     \|y\|_2\le Cq^{3/2} K^{1-b_*/2}<1/K.
\]
At this fixed phase \(x\) it is a critical point of the transverse action on the mean-zero space. On the ball \(\|y\|_2\le1/K\) the unperturbed Hessian bound is \(c\delta q^{-2}\), and the perturbation has norm \(O(K^{2-b_*})\) by (17). The residual at the uniform grid has Euclidean norm \(O(\sqrt q\,K^{1-b_*})\). Thus the polygon realizes the unique transverse minimum in the ball, with
\[
   \|y\|_2\le C\sqrt q\,K^{2M+3-b_*},\qquad
   |\text{mean action change from the grid}|\le C K^{2M+4-2b_*}.
\]
All constants are independent of the numerator. Its mean differs from \(g(w)\) by at most \(K^{-b_*}+CK^{2M+4-2b_*}<T^{-D'}/q\). Hence the separation at this step and the assumed membership of the maximal length force this mean to equal \(g(w)\). A single phase suffices.

To second order this gives, writing \(f_k(w)\) for the Fourier coefficients in \(x\),
\[
     2g''(w) f_0(w)=
       \sum_{0<|k|\le K}
       \frac{|ik f_k(w)+(e^{-ikw}-1)f'_k(w)|^2}{|e^{ikw}-1|^2}
                              +O(K^{10M-3b_*}).                \tag{18}
\]
Here are details of the error and normalization. The \(C^0\) tail from \(|k|>K\) is \(O(K^{H_*+1-R})\) by (16), which bounds its effect on any mean. For the truncated action, use the constant and linear terms at the grid and the quadratic term of \(g\) there. The Hessian of the truncated \(f\) has norm \(O(K^{2-b_*})\), by (17) and the \(C^2\) tail bound \(O(K^{H_*+3-R})\). On configurations of the size just proved, the mean Taylor error is at most
\[
 C\left(K^{2-b_*}+\|y\|_2\right)\|y\|_2^2/q+CK^{H_*+1-R}
                                                \le C K^{10M-3b_*}.
\]
This bound applies both at the true minimum and at the minimum of the quadratic model, by the same inverse Hessian and residual bounds for the latter. Testing each model at the other's minimum therefore gives the stated precision.

The grid average of the truncated perturbation is \(f_0\) because \(q>2K\). On mean-zero vectors the quadratic Hessian is \(g''(w)\Delta^*\Delta\), with \((\Delta y)_i=y_{i+1}-y_i\). The linear term has coefficient \(ik f_k+(e^{-ikw}-1)f'_k\) at the grid vector \((\exp(\mathrm i k(x+lw)))_{0\le l<q}\). The retained nonzero modes have no constant component. The vectors are orthogonal for the normalized discrete scalar product, since \(p,q\) are coprime and \(q>2K\). Their Hessian eigenvalues are \(g''(w)|e^{ikw}-1|^2\). Subtracting half the inverse-Hessian quadratic form from the grid value proves (18).

Take now any \(w_0\) inside three tenths of the margin. By §3 there are \(b_*\) separated rational steps \(w_i=w_0+h_i\) inside the previous region with
\[
                   2i K^{-100}\le h_i\le (2i+1)K^{-100},
                              \qquad 1\le i\le b_*.
\]
Indeed \(w_0\ge\delta/2\gg K^{-1/100}\), and the fixed upper bound of §3 applies for small \(\delta\). Interpolation of a \(C^{b_*}\) function at these nodes to \(w_0\) has weights with bounded sum of absolute values, depending on \(b_*\), since the rescaled nodes are bounded and separated. Its error is bounded by \(C_{b_*} K^{-100b_*}\) times the supremum of the derivative of order \(b_*\).

First, on each separated probe, every denominator in (18) before squaring has magnitude at least \(c/q\), so by (17) and \(g''\asymp\delta\) we get \(|f_0(w_i)|\le C K^{2M+5-2b_*}\). Interpolation using (17) now yields
\[
                          |f_0(w_0)|\le C K^{3M-2b_*}.         \tag{19}
\]

Next suppose \(w_0\) is a root of \(\exp(ik w_0)=1\) for at least one \(0<|k|\le K\). Its reduced denominator is at most \(K\). Multiply (18) at \(w_i\) by \(h_i^2\). For each nonresonant \(k\) the divisor before squaring is at least \(c/K\) at \(w_0\), hence at \(w_i\) as well. Their total contribution after multiplication is \(O(K^{5-2b_*}h_i^2)\). For each resonant \(k\), the term after multiplication is
\[
                  |f_k(w_0)|^2+O(K^{1-2b_*}|h_i|).
\]
Indeed \(ik h_i/(\exp(ik h_i)-1)=1+O(K|h_i|)\), and both the variation of \(f_k\) and the term with \(h_i f'_k\) are \(O(K^{1-b_*}|h_i|)\). Consequently the values of
\[
                     2(w-w_0)^2 g''(w) f_0(w)
\]
at the probe nodes equal the same nonnegative sum
\(\sum_{0<|k|\le K,\ \exp(ik w_0)=1}|f_k(w_0)|^2\)
up to \(O(K^{-2b_*-95})\). The derivative of order \(b_*\) of the displayed function is bounded by (17) and smoothness of \(g\). Interpolating to \(w_0\) gives zero there, up to the stated error, for that sum. In particular
\[
                |f_k(w_0)|\le C K^{-b_*-40}
                \quad(0<|k|\le K,\ \exp(ik w_0)=1).            \tag{20}
\]
This is the step that avoids any requirement of isolation at \(w_0\) itself. The singular term of the measured second variation is a sum of squares.

### 6.2. Division at the low frequencies

Discard the zeroth mode using (19). Discard the modes \(|k|>K\), at \(C^0\) cost \(O_R(K^{H_*+1-R})\) by integration by parts. Smooth the coefficients \(0<|k|\le K\) in \(w\) by convolution with a real smooth kernel supported in \([-1/K,1/K]\) with integral one and moments of orders \(1,\ldots,R-1\) zero. Use rescalings of a fixed kernel, obtainable by multiplying a positive bump by a polynomial and solving the moment system with its positive definite Gram matrix. The results \(a_k\) differ from \(f_k\) by \(O_R(K^{H_*-R})\) each and satisfy
\[
                     |a_k^{(j)}|\le C_j K^{j-b_*}
\]
for every fixed \(j\) by differentiating the kernel. Use at most four tenths of the margin so far.

For each \(k\) subtract
\[
                    \sum_{\xi} a_k(\xi)\,\omega(K(w-\xi))
\]
from \(a_k\), where \(\xi\) runs over the roots of \(\exp(ik\xi)=1\) in the preceding interval and \(\omega\) is a real smooth bump supported in \((-1,1)\) with \(\omega(0)=1\). The supports are disjoint for each \(k\), and (20) bounds every subtracted value by \(C K^{-b_*-40}\). The resulting \(\widetilde a_k\) have the same derivative bounds and vanish at every root in the interior. Use now the interval with half the margin removed. On it the smooth quotient satisfies
\[
   \left|\partial_w^j\frac{\widetilde a_k(w)}{\exp(ikw)-1}\right|
                                  \le C_j K^{j+1-b_*}.         \tag{21}
\]
Within \(1/K\) of a root, divide the numerator first by \(w-\xi\) using the integral of its derivative. The factor \((w-\xi)/(\exp(ik(w-\xi))-1)\) and its \(l\)-th derivative are bounded by \(C_l |k|^{l-1}\). Outside these intervals the \(l\)-th derivative of the reciprocal divisor is bounded by \(C_l K^{l+1}/|k|\) using the distance to the nearest root. This proves (21).

Define a real Hamiltonian by
\[
      \chi(x,g'(w))=-\sum_{0<|k|\le K}
                \frac{\widetilde a_k(w)e^{ikx}}{\exp(ikw)-1}.   \tag{22}
\]
Reality follows by conjugation of opposite modes. The accumulated error in the difference equation, using (19)–(21), is
\[
 \| f(x,w)+\chi(x+w,g'(w))-\chi(x,g'(w))\|_\infty
                                          \le C K^{-b_*-39}.   \tag{23}
\]
On the corresponding momentum interval,
\[
                    \|\chi\|_{C^j(x,t)}\le C_j K^{j+4-b_*},
                                          \qquad j\le R+2.     \tag{24}
\]
Indeed summing (21) with angular derivatives costs at most \(C_j K^{j+2-b_*}\). In converting to \(t\), the inverse \(w=(g')^{-1}(t)\) has \(l\)-th derivative \(O_l(\delta^{1-2l})\) by scaling. Thus the additional factor is at most \(C_j\delta^{-2j}\le C_j K\) in this range of orders.

## 7. Control of the new generating function

Use the Hamiltonian (22) in (12)–(13), first on the interval with eight tenths of the margin removed. The inverse image of a step margin \(K^{-1/2}/10\) under \(t\mapsto w\) has momentum width at least \(c\delta K^{-1/2}\). By (24) the vector field has \(C^j\) norm at most \(C_j K^{j+5-b_*}\) for \(j\le R+1\). Thus the flow for \(0\le\lambda\le1\) stays within the domain needed for \(t,T\) near \(g'(w)\). Its displacement has \(C^0\) norm \(O(K^{5-b_*})\) and \(C^2\) norm \(O(K^{7-b_*})\), by the first two variational equations. The \(j\)-th derivatives of the flow itself are bounded by \(C_j K^{j-1}\) for \(1\le j\le R\). For the latter estimate differentiate the flow equation successively. The linear coefficient is uniformly small. Each remaining term with \(l\) factors has exponent bounded by
\[
               (l-1)+\sum_{i=1}^l(j_i-1)=j-1,
                  \qquad j_1+\cdots+j_l=j.
\]
This proves the claim by integration for bounded times.

In (12) move the terms \(\sigma_\lambda(x,t)-t,\sigma_\lambda(X,T)-T\) to the right. On the ball \(|t-g'(w)|,|T-g'(w)|\le K^{6-b_*}\) the new right side differs from \((g'(w),g'(w))\) by \(O(K^{5-b_*}+K^{1-b_*})\), using (17) and the angular displacements. Its derivative in \(t,T\) has norm \(o(1)\), uniformly small for \(K_0\) large, since the flow is close to the identity in \(C^1\) and \(D^2S\) is bounded. Thus there is a unique smooth solution in the ball for every \(\lambda\). The resulting old steps lie in \(I_n\).

For derivatives of the right side in all variables, the bound \(C_j K^{j-1}\) holds for \(1\le j\le R-1\), by (17) for \(DS\) and by the same composition rule as for the flow. Implicit differentiation gives
\[
               \|\nabla^j(t,T)\|_\infty\le C_j K^{j-1},
                                      \qquad 1\le j\le R-1 .
\]
Indeed the inverse linearization has norm at most two, and each other term has the same exponent bound. Since \((-t,T)\) is the gradient of the new generating function in the two endpoints, the derivatives of orders one through \(R\) of its difference from \(g\) are bounded by \(C_R K^{R-2}\).

In (13) replacing \(t,T\) by \(g'(w)\) costs at most \(C K^{11-2b_*}\) by (24) and the ball bound. Integrating in \(\lambda\) and applying (23) proves the low bound for the new remainder \(f_{\rm new}\). In particular on \(I_{n+1}\),
\[
 \begin{split}
      \|f_{\rm new}\|_\infty
           &\le C (K^{11-2b_*}+K^{-b_*-39})\le (K^{1+10/b_*})^{-b_*},\\
      \|f_{\rm new}\|_{C^R}
           &\le C_R K^{R-2}\le (K^{1+10/b_*})^{H_*}.
 \end{split}
\]
All constants can be absorbed by the single initial choice of small \(\delta\). This proves (16) at the next step. The generating functions describe graphs of positive twists on their interiors, since their mixed second derivative differs from \(-g''\) by \(o(\delta)\) there by interpolation on any reserved margin. For full precision, the same two estimates just proved hold with nine tenths of the margin removed. This supplies room for interpolation on the entire \(I_{n+1}\). At the initial step the prepared vanishing gives this twist directly.

For the orbit induction, take any original maximizing polygon with \(w\in I_{n+1}\). By the induction hypothesis it is represented at step \(n\), with all steps differing from \(w\) by \(O(K^{1-b_*/2})\) by (15). Its momenta differ from \(g'\) at its individual steps by \(O(K^{1-b_*})\). Thus the inverse flow at every vertex is defined with room to spare, and the new angular steps change by \(O(K^{5-b_*})\). In particular they lie in \(J_{n+1}\). At the new steps the momenta are within \(O(K^{5-b_*})\) of the corresponding \(g'\), so these transitions are the solutions of (12) by uniqueness in the ball just used. At shared vertices the momenta agree, and the transformations lift with degree one. This produces the next representation of the same polygon with unchanged winding and action. The sum of all angular displacements, including the preparation, is \(O(\delta^2)+O(K_0^{5-b_*})<1/2\) for small \(\delta\), so the discrepancy bound holds throughout. This completes the induction used in §6.1.

## 8. A whole annulus

Fix \(\delta\), and use the common interior band \(w\in[9\delta/10,21\delta/10]\). Denote by \(\Phi_n\) the composition into the original billiard cylinder, starting with the preparation and appending the first \(n\) time-one flows on the right. All compositions are defined on this band of \(t=g'(w)\) and a neighborhood. Indeed the tail momentum displacements at and after step \(n\) sum to \(O(K_n^{5-b_*})\), smaller than the available momentum margins. In the coordinates \((x,t/\delta^2)\), the \(n\)-th flow displacement has \(C^2\) norm \(O(\delta^{-2}K_n^{7-b_*})\). Their sum is \(o(\delta^2)\) as \(\delta\downarrow0\). The first derivative bounds multiply to a bounded product and the second derivative bounds for the compositions stay bounded by the chain rule. Thus the compositions converge in \(C^1\), by summing the changes in value and first derivative, to a map \(\Phi\). It preserves area by passage to the limit and is \(C^1\)-close to the identity by \(O(\delta^2)\) in these scaled coordinates, including the preparation. On a lifted strip this gives injectivity by the mean value inequality, hence also injectivity on the cylinder by equivariance. It is an embedding on the closed band.

For \(x,X=x+w\) with \(w\in[\delta,2\delta]\), the corresponding generated \(t,T\) at step \(n\) converge uniformly to \(g'(w)\) by (17). Passing to the limit in their conjugated transitions proves
\[
       \mathcal B\big(\Phi(x,g'(w))\big)
                              =\Phi(x+w,g'(w)),               \tag{25}
\]
where \(\mathcal B\) is the original billiard map. For each such \(w\) the image is a graph over the original angle, since its first coordinate has derivative in \(x\) close to one. These invariant graphs vary continuously with \(w\).

Use the overlapping bands from a geometric sequence \(\delta_j=\delta_0(2/3)^j\). Graphs at the same irrational step, meaning \(w/(2\pi)\) irrational, agree on overlaps. If they intersect then the orbit of a common point is dense on both by (25). If disjoint then they are strictly ordered. The lift of the angle map on the upper graph is strictly larger at every angle than that on the lower graph by the billiard twist. Conjugating the lower by its increasing circle coordinate in (25) makes its lift translation by \(w\). The other lift in that same coordinate then advances by at least \(w+\epsilon\) for some \(\epsilon>0\), by compactness. This contradicts its translation number \(w\). Equality on rational overlaps follows by continuity. Distinct steps always have disjoint graphs since a common orbit would have two translation numbers. The lifts in these arguments are the small positive ones, fixed in (25).

Consequently the graph height \(t(x,w)\) over the original angle is continuous on \(0<w<2\delta_0\), and at every fixed \(x\) it is strictly increasing by the twist or by the scaled closeness on each band. It tends uniformly to zero by \(g'(w)\asymp w^2\) and the scaled estimate. Restrict, for example, to \(0<w<\delta_0\). The map \((x,w)\mapsto(x,t(x,w))\) is a homeomorphism onto the open annulus below the graph at \(\delta_0\), by strict monotonicity and continuity. The annulus is invariant, contains the whole sufficiently small grazing end, and its leaves are individually invariant essential simple closed curves. This proves the theorem.

## 9. Recovering the reference scale and shape

The phase-foliation theorem cited in §1 applies to §8 and shows \(B\) is an ellipse, possibly round. Write \(a_B\) for its larger semiaxis and \(e_B\) for its eccentricity. Set \(J_e(v)=vA(v,e)\) for the normalized ellipse and \(J_0(v)=2\sin(\pi v)\). By (10) at \(p=1\) and analyticity through zero,
\[
                 a_B J_{e_B}(v)=\mu J_e(rv/\mu)               \tag{26}
\]
on a neighborhood of zero. Both sides continue analytically along the positive axis up to the first of their respective half-turn endpoints, with no finite restriction for the circular formula.

For each \(e>0\), the function \(J_e\) has no real analytic extension through \(1/2\). Indeed (6) makes its difference from the affine function \(2-2e+4ev\) smaller than all powers there. Analytic extension would force exact agreement with that affine function and hence, by continuation, agreement near zero, contrary to (5). Thus if one eccentricity is positive both are positive and (26) forces \(\mu=r\). If both vanish, compare the linear and cubic coefficients in (26) for the sine functions to get \(\mu=r\) as well. Taking \(v\uparrow1/2\) in (26) gives \(a_B=r\). The coefficient of \(v\) at zero now gives \(P(e_B)=P(e)\), and \(P\) is strictly decreasing. Thus \(B\) is congruent to \(rE\).

Conversely every reflected length of \(rE\) is a positive integer multiple of a reflected length of \(E\), so (1) holds. If the augmented sets agree, their smallest positive accumulation points agree. These are the perimeters by §4, so \(r=1\). Undoing the initial common change of units gives the stated classification.

The proof leaves the general inverse problem for arbitrary source tables and the comparison with boundary segments open. The [Hausdorff-local result and global near-circle result](PROOF-10300.md) and [residual-source global theorem](GENERIC-10300.md) do not require the spacing theorem or the external foliation classification.
