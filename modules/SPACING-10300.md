# Almost all small rational steps of each ellipse have isolated lengths at a power scale

We use the ellipse formulas of [the inclusion paper, §2](ELLIPSES-10300.md). Normalize the larger semiaxis to one and fix any eccentricity \(0\le e<1\). Write \(J(v)=vA(v,e)\) for the length per link on an elliptic caustic and \(P\) for the perimeter. At \(e=0\) this means \(J(v)=2\sin(\pi v)\). The circle has just this branch and the perimeter multiples.

**Spacing theorem.** There are \(v_*>0\) and \(D>0\), depending on the ellipse, with the following property. Let \(T\) tend to infinity. For integers \(p,q\) with
\[
             T\le q\le2T,\qquad T^{-1/100}\le v=p/q\le v_* ,
\]
consider the property that a length \(L'\) of the augmented unmarked set of the ellipse satisfies
\[
                         0< |qJ(v)-L'|<T^{-D}.                  \tag{1}
\]
The number of **distinct ratios** \(v\) for which (1) holds is \(O(T^{2-1/20})\). The integers need not be relatively prime. The theorem is unchanged by a fixed rescaling if \(D\) is increased.

The estimate is for each fixed eccentricity, without a metric exception in that parameter. We give a determinant argument and analyze the possible straight lines separately. The main counting input is the uniform smooth parametrization theorem. The argument does not require a polynomially bounded structure at the exponentially flat separatrix.

## 1. Action curves

We use the o-minimal structure \(\mathbb R_{\rm an,exp}\) of restricted real analytic functions and the exponential, with real parameters. See [Pila and Wilkie, §1 and Theorem 2.3](https://www.math.ens.psl.eu/~zchatzid/papiers/o-min-21/Pila-WIlkie.pdf) and [Binyamini and Novikov, p. 2](https://arxiv.org/pdf/2009.02082). We use two consequences.

* The numbers of connected components of fibers of a fixed definable family are uniformly bounded. In particular this holds for subsets of a line. Dimension does not increase under a definable map.
* For fixed \(l\), any definable family of subsets of a fixed bounded box of dimension at most \(d\) admits covers of each member by a uniformly bounded number of \(C^l\) maps of \((0,1)^d\) with uniformly bounded derivatives through order \(l\). This is the family version of the Yomdin–Gromov parametrization theorem.

All the action functions used below are definable. Away from the upper endpoint this follows by analytic parametrization on compact sets, including \(v=0\) and the lower endpoint of the hyperbolic branch. Near the upper endpoint use the analytic-logarithmic formulas and analytic tails in [§2 of the inclusion paper](ELLIPSES-10300.md), then invert the monotone label. Write \(H(t)=H(t,e)\) for the hyperbolic branch when \(e>0\).

At zero,
\[
                        J(v)=Pv-Cv^3+O(v^5),\qquad C>0.        \tag{2}
\]
The function \(J\) satisfies no nonzero polynomial equation in \(v,J(v)\) on any open interval of \(0<v<1/2\). For \(e>0\) use (6) of the inclusion paper. There \(J\) differs from its limiting affine function by an exponentially small remainder. It is not identically affine by (2). If a polynomial relation held, substitute the affine function plus the remainder, cancel the lowest power of the remainder on a sequence where it is nonzero, and approach \(1/2\). A nonzero polynomial in \(v\) would then be exponentially small, which is impossible. For \(e=0\), continue the sine formula along the imaginary axis, where the largest power of the sine in a polynomial relation has exponentially dominant growth.

For later use we record the signs and endpoint behavior of the second derivatives. For \(e>0\) and the variables in (2)–(4) of the inclusion paper, abbreviate \(K=K(\sqrt m)\), \(E=\mathbf E(\sqrt m)\), \(E_\phi=\mathbf E(\phi,\sqrt m)\). Then
\[
 \begin{split}
             J'(v)&=4eE/\sqrt m,& J''(v)&=-2eK/(m^{3/2}v_m)<0,\\
             H'(t)&=4e(E-(1-m)K),& H''(t)&=2eK/t_m>0.           \tag{3}
 \end{split}
\]
Here \(v_m,t_m\) are positive by the complementary integrals. To verify the first line, differentiate the formula for \(J\) at fixed \(v\). Terms containing \(\phi_m\) cancel by \(\cos\phi=(e/\sqrt m)\sqrt{1-m\sin^2\phi}\), and the remaining derivative is \(e m^{-3/2}(F(\phi,\sqrt m)-2vK)=0\). Use \(\partial_m E=(E-K)/(2m)\). For the second line, put \(Z=E_\phi-2tE\). The derivative at fixed \(t\) of the expression for \(H\) is \(-eZ/m\). Differentiating \(2tK=F(\phi,\sqrt m)\) gives \(4m(1-m)K t_m=Z\). In this identity the endpoint derivative cancels the last term in
\[
     2m\,\partial_m F(\phi,\sqrt m)
      =\frac{E_\phi}{1-m}-F(\phi,\sqrt m)
        -\frac{m\sin\phi\cos\phi}{(1-m)\sqrt{1-m\sin^2\phi}} .
\]
Here the partial derivative keeps \(\phi\) fixed. The identity follows by differentiation under the integral and integration of a total derivative. The complete version follows at \(\phi=\pi/2\). These formulas give the second line of (3) and extend to the lower endpoint by the threshold expansion.

For a function \(Y(x)\) write
\[
     U_Y=Y^3Y'',\qquad \mathcal D_Y=Y^2\frac{d}{dx},\qquad
     I_Y=\frac{(\mathcal D_Y U_Y)^2}{(-U_Y)^3},\qquad
     Q_Y=\frac{U_Y \mathcal D_Y^2 U_Y}{(\mathcal D_Y U_Y)^2}.     \tag{4}
\]
We use the ratios only where their denominators are nonzero. For
\[
        z=cx+d>0,\quad u=\frac{ax+b_1}{cx+d},\quad
        \Delta=ad-b_1c,\quad Y=zJ(u)
\]
the three quantities \(U_Y,\mathcal D_Y U_Y,\mathcal D_Y^2 U_Y\) equal their counterparts for \(J\) at \(u\) times \(\Delta^2,\Delta^3,\Delta^4\), respectively. Indeed \(Y''=\Delta^2 J''(u)/z^3\) and \(u'=\Delta/z^2\). Thus \(I_Y=I_J(u)\), \(Q_Y=Q_J(u)\) when defined.

As \(x\downarrow0\), (2) gives
\[
    -U_J\asymp x^4,\quad -\mathcal D_J U_J\asymp x^5,\qquad
    I_J=c_1 x^{-2}(1+O(x^2)),\qquad Q_J\longrightarrow 5/4,     \tag{5}
\]
with \(c_1>0\). The convergent expansion implies \(I'_J\le-1\) on a sufficiently short initial interval. For \(e=0\) the first ratio \(I_J\) is bounded on every closed interval away from zero up to and including \(1/2\).

For \(e>0\), at the other end,
\[
                             Q_J\longrightarrow 1.             \tag{6}
\]
Here are derivative details. Put \(d_*=1-m\) and \(A_*>0\) equal to the limit of the first integral on the right of (4) of the inclusion paper at \(m=1\). Then \(v=1/2-(A_*+O(d_*))/(2K)\) with analytic numerator. Set \(L=d_*\partial_{d_*}\). The convergent expansions in [DLMF §19.12](https://dlmf.nist.gov/19.12) give \(LK=-1/2+O(d_*K)\) and \(L^jK=O_j(d_*K)\) for fixed \(j\ge2\). Consequently
\[
    Lv=-\frac{A_*}{4K^2}(1+O(d_* K)),\qquad
    J''(v)=-\frac{8e}{A_*}d_* K^3(1+O(d_* K)).
\]
The relative errors keep the same bound under one or two applications of \(L\), by the same convergent formulas. Also \(J(v)=2+O(K^{-1})\) with \(LJ=O(K^{-2})\), from (3). Thus \(L\log(-U_J)=1+O(K^{-1})\), with an \(L\)-derivative of size \(O(K^{-2})\). The operator \(\mathcal D_J=(J^2/Lv)L\) has coefficient of order \(K^2\) with \(L\)-derivative \(O(K)\). This gives
\[
 |\mathcal D_J\log(-U_J)|\asymp K^2,\quad
 |\mathcal D_J^2\log(-U_J)|=O(K^3),\qquad
 Q_J=1+\frac{\mathcal D_J^2\log(-U_J)}
                   {(\mathcal D_J\log(-U_J))^2},
\]
as required.

Choose \(v_*\) small, depending only on the fixed ellipse, so that the following hold. On \(0<x\le2v_*\), \(J'\) is bounded below by a positive constant and \(-J''\asymp x\). For \(0<x\le v_*\), equality of \(I_J(x),Q_J(x)\) with \(I_J(u),Q_J(u)\) up to errors smaller than a sufficiently small fixed constant forces \(u\) into the initial interval where \(I'_J\le-1\). In fact (6) separates \(Q_J\) at the upper end when \(e>0\), and boundedness of \(I_J\) separates the remaining compact set by (5). For a circle use boundedness of \(I_J\) alone.

## 2. Competitor height and the perimeter

We first discard all pairs in the theorem with
\[
                  \operatorname{dist}(qJ(p/q),P\mathbb Z)
                                            \le T^{-1/4}.      \tag{7}
\]
There are \(O(T^{2-1/16})\) such pairs. Fix \(q\) and put \(f(p)=qJ(p/q)/P\) as a function of a real variable. On the relevant interval \(|f'|\le C\) and \(c T^{-1-1/100}\le -f''\le C/T\). Put \(N=\lfloor T^{1/16}\rfloor\). Among integers satisfying (7), those with no other such integer at distance at most \(N\) number \(O(T/N+1)\). At each remaining integer the slope \(f'(p)\) differs from a rational with denominator at most \(N\) by \(O(T^{-1/4}+N/T)\), by a first-order expansion to the neighboring integer. There are \(O(N^2)\) possible rationals. For each, the derivative lower bound on the variation of \(f'\) permits at most \(O(1+T^{1+1/100-1/4})\) integers. The total is \(O(T^{1-1/16})\) per \(q\), proving the count.

For the remaining pairs, with \(D>1\), perimeter multiples do not compete. Write a competing length as \(q'J_2(u)\), \(u=p'/q'\), using the following three possibilities.
* \(J_2=J\) on \(0<u<1/2\), allowing the major diameter separately below.
* \(J_2=H\) on its libration interval for \(e>0\).
* \(J_2\) is the constant \(2\) or \(2b\), with \(p'=0\) for either diameter.

Here \(q'>0\). In the last two cases \(q'\le C T\). In the first, \(p'\le CT\) because \(A\) is bounded below, and (2) gives
\[
                 \tfrac12 T^{-1/4}<p'P-q'J(u)
                                      \le C (p')^3/(q')^2.
\]
Thus \(q'\le C T^{13/8}\). In all cases the four integers in
\[
                       [p:q:p':q']\in\mathbb P^3              \tag{8}
\]
have absolute value at most \(H_*=T^{7/4}\) for all large \(T\). We need count each projective point only once, since it fixes \(v=p/q\).

## 3. A determinant estimate for two successive restrictions

We use affine charts in projective space, dividing by a coordinate of largest absolute value. The resulting three coordinates have a common integer denominator at most \(H_*\). Allow the approximating points to lie in the slightly larger chart box \([-2,2]^3\). A homogeneous monomial of degree \(n\) in the chart has denominator dividing the \(n\)-th power of the chosen common denominator.

We detail a determinant estimate used twice below. Let \(d=1\) or \(2\), and let \(M\) distinct homogeneous monomials have the same degree \(n\). Take rational points as above within \(T^{-A}\) of one member of a definable family of dimension at most \(d\), for a large exponent \(A\). Cover that member by the maps of §1 with \(l=M\). Divide each parameter cube into cubes of side \(T^{-\epsilon/d}\), with \(\epsilon=1/100\). For any \(M\) of the points assigned to the same small cube the determinant of their monomial values has magnitude
\[
                 O_n\big(T^{-(\epsilon/d) S_d(M)}+T^{-A}\big),   \tag{9}
\]
where \(S_d(M)\) is the sum of the \(M\) smallest degrees of distinct monomials in \(d\) variables. To see this, first replace the rational points by their nearby parametrized points, at cost \(O_n(T^{-A})\). Taylor expand the vector of monomials composed with the parametrization about one parameter in the small cube. Each Taylor multiindex contributes a fixed vector times a scalar of that order. Repeated vectors give zero determinant. Taking the expansion through degree \(M-1\) with remainder of order \(M\) gives the stated bound also for terms with one or more remainders. The constants can depend on the fixed family and \(n\).

The determinant, if nonzero, is at least \(H_*^{-n M}\). Thus when
\[
           (\epsilon/d) S_d(M)>(7/4)nM,\qquad A>(7/4)nM,         \tag{10}
\]
each cube yields a polynomial vanishing on all its assigned rational points, in the span of the chosen monomials. Its coefficients can be integers bounded by \(T^{C_n}\). Clear denominators in each row and use minors of a maximal independent collection of rows. This works also when there are fewer than \(M\) points. The total number of such polynomials is \(O_n(T^\epsilon)\).

For the first restriction use the surface in (8) with real coordinates
\[
      [x:1:u\sigma:\sigma],\qquad
      \sigma=\frac{J(x)}{J_2(u)},\qquad
               0\le x\le 2v_* .                               \tag{11}
\]
Use the allowed \(u\)'s, including a single value for each diameter. It is definable of dimension at most two. A point satisfying (1) is within \(O(T^{-D})\) of this surface in the appropriate chart. One can keep \(u,\sigma=q'/q\) fixed and vary \(x\) from \(v\), since \(J'\) is bounded below and \(v\in[T^{-1/100},v_*]\). All chart comparisons permit a fixed constant since the original affine representative has second coordinate one. Use all monomials of degree \(n_1\) in the four projective coordinates. There are \(\binom{n_1+3}{3}\) and \(S_2(M)\gg M^{3/2}\). Hence (10) holds for a sufficiently large fixed \(n_1\) followed by sufficiently large \(D\).

Factor each resulting polynomial over \(\mathbb Q\) and retain all its nonconstant irreducible factors \(P_1\), homogeneous with primitive integer coefficients. There are \(O(T^\epsilon)\) of them, with coefficients still at most \(T^{C}\) for a fixed \(C\). Indeed for bounded degrees the maximum coefficient norm of a product is bounded below by a positive constant times the product of the norms. Normalize each factor to norm one and use compactness and the absence of zero divisors. Gauss's lemma now gives the assertion.

### Proximity to definable curves

Fix one factor \(P_1\) of degree \(h\le n_1\). Write
\[
   P_1(x,1,u Z,Z)=\sum_{i+j\le h} c_{ij}(u)x^i Z^j,\qquad
   G(x,u)=\sum_{i+j\le h} c_{ij}(u)J_2(u)^{h-j}x^iJ(x)^j .
\]
The polynomials \(c_{ij}\) have integral coefficients and degree at most \(h\). At a point (8) on \(P_1=0\) satisfying (1), substituting \(x=v\) gives
\[
                          |G(v,u)|\le T^{-D+C_1},              \tag{12}
\]
where \(C_1\) depends only on the fixed degrees and earlier height constants. In fact \(J(v)\) differs from \((q'/q)J_2(u)\) by at most \(T^{-D}/q\), and both are bounded. If at least one coefficient \(c_{ij}(u)\) is nonzero, its magnitude at the rational \(u\) is at least \(H_*^{-h}\). Since \(J_2(u)\ge c/H_*\), the largest coefficient of \(G\) in this displayed basis has magnitude at least \(T^{-C_2}\) for a fixed \(C_2\).

The functions \(x^iJ(x)^j\) in this finite list are linearly independent by §1. For every such combination with maximum coefficient norm one, at every \(x\in[0,2v_*]\) some derivative of order \(0\le j\le N_0\) has magnitude at least \(\eta_0>0\), with \(N_0,\eta_0\) independent of the combination. Otherwise compactness and analyticity would give a nontrivial combination vanishing to infinite order. Uniform continuity gives a fixed interval about each point where that chosen derivative retains magnitude at least \(\eta_0/2\). We can take \(N_0\ge1\). Consequently an interval where the normalized combination has magnitude at most \(\tau\) has length at most \(C \tau^{1/N_0}\) for small \(\tau\). Apply equally spaced divided differences on the fixed interval, shortening it to the sublevel interval as needed. The case \(j=0\) excludes small values outright.

Suppose some coefficient is nonzero. Normalize \(G\) at \(u\) by the maximum coefficient norm. Its value at \(v\) is at most \(T^{-D+C_1+C_2}\). It cannot be a constant function of \(x\) for large \(D,T\), since a normalized constant in this basis is \(1\) or \(-1\). Moving from \(v\) in the direction of decreasing absolute value until the first zero, critical point, or endpoint, we stay in the same sublevel. If already at such a point take that point itself. Thus \(v\) lies within
\[
                        C T^{(-D+C_1+C_2)/N_0}                 \tag{13}
\]
of an \(x\) which is an endpoint, a zero of \(G\), or a zero of \(\partial_x G\), with \(u\) fixed.

For use in (11), take the following parameter set in \(x,u\).
* When \(G(\cdot,u)\) is nonconstant, take those endpoints, zeros and critical points.
* When all \(c_{ij}(u)\) vanish, take the entire interval in \(x\).

This is a definable family with \(P_1\) as parameter, of dimension at most one in each fiber. In the first case each fixed \(u\) has finitely many \(x\)'s by analyticity on a neighborhood of the compact interval. In the second there are finitely many \(u\)'s, since not every \(c_{ij}\) is the zero polynomial when \(P_1\ne0\). Indeed the substitution \((x,1,uZ,Z)\) ranges over an open subset of an affine chart. The corresponding portions of (11) therefore have dimension at most one.

For any prescribed fixed \(A_2\), by increasing \(D\) in (13) we get distance less than \(T^{-A_2}\) from our rational points on \(P_1\) to this family in the chosen chart. To check scaling, \(\sigma=J(x)/J_2(u)\) differs from \(q'/q\) by at most a constant times \(H_*\) times the bound in (13) plus \(O(H_* T^{-D})\). Changing to the chart of a largest coordinate of the original point preserves this estimate up to a constant. The chart may be enlarged as above. All exponents from the first restriction are fixed before \(A_2,D\) are chosen.

### The second restriction

Use degree \(n_2>n_1\) homogeneous monomials independent modulo \(P_1\) and spanning the degree \(n_2\) quotient. Their number is
\[
        M=\binom{n_2+3}{3}-\binom{n_2-h+3}{3}\gg n_2^2 .
\]
By (9)–(10) with \(d=1\), \(S_1(M)=M(M-1)/2\), a sufficiently large fixed \(n_2\) works, then a sufficiently large \(A_2\). This produces \(O(T^\epsilon)\) polynomials \(P_2\) per \(P_1\), each with rational coefficients and not divisible by \(P_1\). Hence the rational points in question lie on \(O(T^{2\epsilon})\) intersections of coprime projective hypersurfaces of bounded degree. Coprimality persists over \(\mathbb C\), since any common irreducible factor over the algebraic closure would give a common factor over \(\mathbb Q\) by adjoining its conjugates. By the projective Bézout bound the complex curve components have bounded number and degree. Isolated points, if included in the intersections, would also contribute only a bounded number. The choices of \(n_1,n_2,A_2\) and the exponents in (13) impose only a fixed lower bound on \(D\).

## 4. Nonlinear components

We give the elementary projective determinant estimate needed here. For each pair \(P_1,P_2\) the real intersection in a fixed chart box belongs to a definable family of dimension at most one. One may restrict the coefficient family to pairs for which the real dimension is at most one, a definable condition by cell decomposition. The parametrizations of §1 therefore apply uniformly to the whole real intersection.

Fix a complex irreducible component \(C_*\) which is not a line. Among the four homogeneous coordinates, choose three whose restrictions to \(C_*\) are linearly independent. The corresponding projection has a plane curve for its image closure, not a line. Indeed independence rules out image dimension zero and every linear relation. The degree \(n\) homogeneous monomials of these three coordinates span a space of dimension at least \(2n+1\) on \(C_*\). The only relations come from multiples of the irreducible plane equation, of degree at least two, giving the assertion by the dimension count in three variables. Take \(M=2n+1\) monomials independent over \(\mathbb C\) on \(C_*\).

Subdivide the one-dimensional parameter intervals for the intersection into lengths at most \(T^{-7/4-\epsilon}\). On each piece the determinant at \(M\) rational points of \(C_*\) is bounded by
\[
          O_n(T^{-(7/4+\epsilon)M(M-1)/2})=o(H_*^{-n M}),
\]
as in (9), this time with no approximation error. Thus one polynomial in the chosen span vanishes on the rational points of this piece and is not identically zero on \(C_*\). Bézout gives \(O(1)\) points there. This argument handles components defined over nonreal fields as well. The total contribution per pair of hypersurfaces is \(O(T^{7/4+\epsilon})\).

## 5. Lines

A projective line on which \(x=p/q\) is constant accounts for at most one ratio. Otherwise, in the chart \(q\ne0\), write
\[
            p'/q=ax+b_1,\quad q'/q=z=cx+d,\quad
            u=(ax+b_1)/z,\qquad F(x)=J(x)-zJ_2(u).
\]
The coefficients may be taken real if the line contains two distinct real points. A line with fewer such points is harmless. For a diameter take \(J_2\) constant, ignoring \(u\). For the other branches use the positive domain \(z>0\), \(u\) in the allowed interval. At the points of (1), \(|F(x)|<T^{-D}\).

There is a fixed \(C_3>0\), independent of the line, such that at each of these points
\[
                  \max_{0\le j\le4}|F^{(j)}(x)|\ge T^{-C_3}.    \tag{14}
\]
For diameters, for \(\Delta=0\), or for \(J_2=H\), one has \(F''\le J''\le-cx\), by (3) and the transformation in §1. For \(J_2=J\) and \(\Delta\ne0\) suppose all four derivatives and the value differ from zero by less than \(T^{-C_3}\). Then \(Y=zJ(u)\) and \(J(x)\) have four-jets that close. The denominator quantities \(|U_J|,|\mathcal D_J U_J|\) at \(x\) have lower bounds \(c T^{-4/100},c T^{-5/100}\) by (5), and the jets are uniformly bounded there. Thus by (4), choosing \(C_3\) large enough gives
\[
                |I_J(x)-I_J(u)|+|Q_J(x)-Q_J(u)|<T^{-5}.
\]
In detail the two denominator quantities for \(Y\) remain at least half as large, and the derivatives of the rational formulas (4) on the segment of the jets are bounded by a fixed power of \(T\). The ratios for \(Y\) equal the ratios for \(J\) at \(u\) exactly. The choice of \(v_*\) in §1 now gives \(|x-u|\le T^{-5}\). Since both are rational of denominators at most \(H_*\), they are equal. Then \(q'\ne q\) would imply \(|F(x)|\ge J(x)/q\), again impossible. And \(q'=q,\ u=x\) would give exact equality of the lengths, excluded in (1). This proves (14).

For each derivative order \(0\le j\le4\) the set in the allowed domain where \(|F^{(j)}|\ge T^{-C_3}\) has a bounded number of components uniformly over the coefficients of the line and \(T\). This follows from definability. On each such interval for \(j\ge1\), the portion where \(|F|\le T^{-D}\) is covered by \(O(1)\) intervals of length \(O(T^{(C_3-D)/j})\). Use Rolle's theorem at the two boundary levels, then the mean value theorem for divided differences on each component. The case \(j=0\) contributes nothing for \(D>C_3\). Taking \(D>C_3+20\), each short interval contains at most one distinct ratio of the permitted denominators. Thus the line contribution is \(O(1)\) per line.

Combining §§2–5 yields
\[
                    O(T^{2-1/16}+T^{7/4+3\epsilon})
                                       =O(T^{2-1/20}),
\]
which proves the spacing theorem.

## 6. A supply of nearby rational steps

Fix positive integers \(r,\mu\). For a large parameter \(K\) put \(T=K^{10000}\). Suppose
\[
                K^{-1/100}\le w\le w_*,\qquad
                r w_* /(2\pi\mu)<v_* .
\]
In every subinterval of this range of length \(K^{-100}\) there is a reduced rational step \(w'=2\pi p/q\) with \(T\le q\le2T\) such that
\[
 \operatorname{dist}\left(\mu q J\left(\frac{rp}{\mu q}\right),
   \Lambda(E)\setminus
      \left\{\mu q J\left(\frac{rp}{\mu q}\right)\right\}\right)
                                             \ge T^{-D'}       \tag{15}
\]
for a fixed \(D'\).

Indeed the number of reduced steps in the interval is at least \(c T^2 K^{-100}\). For completeness, if the corresponding interval of ratios has length \(h\), Möbius inversion over common divisors gives
\[
           \frac32 h T^2 \sum_{n\ge1}\frac{\mu_{\rm M}(n)}{n^2}
                                          +O(T\log T)
\]
with \(\mu_{\rm M}\) the Möbius function. Sum the integer counts for \(q/n\) between \(T/n\) and \(2T/n\), with error \(O(T/n+1)\) for each divisor. The positive constant is given by the convergent Euler product. The scaled ratios \(rp/(\mu q)\) are distinct, and for large \(T\) lie in \([(\mu T)^{-1/100},v_*]\). The spacing theorem applied with \(\mu T\) permits only \(O(T^{2-1/20})\) bad ratios. Since \(K^{-100}=T^{-1/100}\), this proves (15), after absorbing fixed constants by increasing \(D'\).
