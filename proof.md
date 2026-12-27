# Can a cosmic string loop radiate arbitrarily little?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. The positive lower bound problem of Casper and Allen [1] in the non-self-intersecting setting. Partial results for review.

## 1. Why the class matters

For a free closed Nambu–Goto loop, use the leading weak-gravity radiative efficiency $\Gamma=P/(G\mu^2)$ in its center-of-mass frame. We ask if there exists a constant $c>0$, independent of geometry and number of features, such that $\Gamma\ge c$ whenever the spatial loop is injective at every time.

The familiar benchmark near $39.00245$ is achieved by a specific loop and proved optimal in a restricted class [2]. The present question asks only for **some** positive floor. We give arguments for three facts:

* Every individual loop radiates. There is a uniform positive floor if both traveling profiles have diameters bounded below, even without spatial injectivity.
* Allowing strings to pass freely through themselves changes what one can hope to prove: analytic profiles with separated tangent images can have total power tending exponentially to zero. We prove actual spatial intersections for this family.
* Even among embedded loops, no universal finite harmonic truncation suffices to prove a positive floor. High first harmonics and small **total** power are different issues.

A sequence challenging the proposed floor must therefore reconcile a collapsing traveling profile with all-time injectivity. We do not know if this is possible at vanishing power. The estimates below concern a prescribed periodic motion before radiation reaction, with no stochastic population average.

\newpage

## 2. Loop and power conventions

Set invariant length and light speed to one. Let $A,B:\mathbb R/\mathbb Z\to\mathbb R^3$ be continuous, piecewise $C^2$ on finitely many closed pieces with one-sided derivatives and $|A'|=|B'|=1$ almost everywhere. Set
$$
       X(t,\sigma)=\tfrac12\big(A(t+\sigma)+B(t-\sigma)\big).
$$
The separate periodicities give zero mean velocity. The spatial requirement is injectivity in $\sigma$ modulo one for **every** $t$. Kinks are allowed. Instantaneous failure of regularity is not itself a double point.

Following [3, Eqs. (40), (45)–(47)], define for observation direction $\omega\in S^2$ and integer $j>0$
$$
 I_C(j,\omega)=\int_0^1 C'(s)
      \exp\!\left(2\pi i j(s-\omega\cdot C(s))\right)\,ds,\qquad C=A,B .
$$
In oriented orthonormal transverse coordinates let $a,b$ be the two-component projections of $I_A,I_B$. Write
$$
 F=a_1 b_1-a_2 b_2,\qquad H=a_1b_2+a_2b_1 .
$$
Use ordinary area, not probability measure, on the sphere:
$$
 \Gamma=8\pi\sum_{j\ge1} j^2
      \int_{S^2} (|F|^2+|H|^2)\,d\omega .
$$
The series is nonnegative and may take the value $+\infty$. A translation of either profile changes its integral by a unit phase. We use exactly these formulas also as a mathematical functional on periodic 1-Lipschitz profiles, where speed may drop below one. This larger class is useful for compactness.

\newpage

## 3. From a dark harmonic to a line measure

For a periodic Lipschitz profile $C$ and $\lambda=2\pi j$ define a scalar measure and a vector measure by pushforward:
$$
   \rho=C_\#(e^{i\lambda s}ds),\qquad
   J=C_\#(e^{i\lambda s}C'(s)ds).
$$
They are finite and supported on the trace of $C$. In distributions $\operatorname{div}J=i\lambda\rho$, by integration by parts around the parameter circle. In particular their roles are not interchangeable.

**Harmonic test.** If the two scalar measures for $A,B$ are both nonzero, the integrated power at $j$ is positive.

Here is the reduction to one profile. The identity
$$
    F+iH=(a_1+i a_2)(b_1+i b_2)
$$
holds over the complex numbers. Each helicity factor is real analytic in direction in a local analytic frame, by compact support in the integral. In global notation, for $P_\omega=I-\omega\omega^T$ and $R_\omega v=\omega\times v$, the vanishing of the first factor is exactly
$$
                 (P_\omega-i R_\omega) I_A(j,\omega)=0 .
$$
Indeed in a positive frame with $\omega$ last, the three components are the factor, $-i$ times the factor, and zero. This global vector is real analytic on the sphere.

If the power vanishes, both polarizations vanish everywhere by continuity in local frames. Either the first global vector vanishes identically or the other does on a nonempty open set and hence everywhere. It remains to show that vanishing for one profile forces $\rho=0$ for that profile.

\newpage

## 4. Why a single helicity suffices

For this one profile use the outgoing fundamental solution
$$
 K(x)=\frac{e^{i\lambda|x|}}{4\pi|x|},\quad
 V=K*J,\qquad
 U=V+\lambda^{-2}\nabla\operatorname{div}V
                  -\lambda^{-1}\nabla\times V .
$$
Here $(-\Delta-\lambda^2)K=\delta_0$ (the radial equation off zero and unit inward flux at zero). Crucially,
$$
              \operatorname{div}V=i\lambda K*\rho .
$$
Consequently $U$ is locally integrable: only $K$ and its **first** derivatives against finite measures are needed, with singularities bounded locally by constants times $|x|^{-1}$ and $|x|^{-2}$. There is no hidden distribution supported on the curve in this representation.

Each component solves the Helmholtz equation off the trace. At $x=r\omega$ and large $r$ the leading term of $V$ is $e^{i\lambda r} I_C(j,\omega)/(4\pi r)$. Derivatives contribute $i\lambda\omega$ per derivative in this leading term. This follows by expanding $|x-y|$ with $y$ in a fixed compact set; the errors in the field and its first two derivatives are uniformly $O(r^{-2})$ at fixed $j,C$. Thus
$$
 U(r\omega)=\frac{e^{i\lambda r}}{4\pi r}
            (P_\omega-i R_\omega)I_C(j,\omega)+O(r^{-2}).
$$
The hypothesis from §3 kills the entire outgoing coefficient. The absence of a volume region bounded by the source will allow us to conclude more than vanishing of an exterior field.

\newpage

## 5. Recovering the scalar source

Here are details of the uniqueness step. For each component expand in spherical harmonics outside a ball containing the trace. The coefficient of degree $\ell$ solves
$$
 w''+2w'/r+\big(\lambda^2-\ell(\ell+1)/r^2\big)w=0 .
$$
Its two basis solutions have leading terms nonzero constants times $e^{\pm i\lambda r}/r$ respectively. For instance start with $e^{\pm i\lambda r}/r$ and successively apply $d/dr-\ell/r$ to raise degree $\ell$ to $\ell+1$, as substitution verifies. No nonzero combination is $O(r^{-2})$. Hence all coefficients vanish, and by completeness $U$ vanishes outside the ball.

The complement of a compact Lipschitz curve in three-space is connected. From any point off the curve the set of points whose joining segment meets it is contained in a countable union of Lipschitz images of bounded two-dimensional parameter rectangles (extend rays through the curve). Such images have zero volume by covering with small squares. Thus two points off the curve admit a common intermediate point with both segments avoiding it.

The kernels make $U$ real analytic off the trace, so $U$ vanishes there. The trace has volume zero and $U$ is locally integrable; therefore $U=0$ distributionally. But
$$
 \operatorname{div}U
   =\lambda^{-2}(\Delta+\lambda^2)\operatorname{div}V
   =-\lambda^{-2}\operatorname{div}J=-i\rho/\lambda .
$$
This proves the harmonic test. No simplicity of the profile, positivity of a complex source, or noncancellation of repeated arcs was assumed. In particular it is the scalar phase measure, rather than the ordinary Fourier series of the tangent, that the test uses.

\newpage

## 6. A short list of phases on a level

Consider one nonconstant 1-Lipschitz profile $C$ of diameter $d>0$. Project onto a unit direction along a diameter. The scalar coordinate $z$ has range of length exactly $d$. There exists an interior level $y$ at which the fiber consists of $1\le N\le\lfloor1/d\rfloor$ points $s_i$, with $z$ differentiable and $z'(s_i)\ne0$.

To see this, disregard the image of the nondifferentiability set, null by almost everywhere differentiability and the Lipschitz bound. The image of the zero derivative set is null too. For fixed $\epsilon>0$ group those points according to whether
$$
          |z(s+h)-z(s)|\le\epsilon |h|\quad (|h|\le1/q)
$$
holds, for successively larger integers $q$. The full sets satisfying the display are closed and increasing. On intervals of length at most $1/q$ the image of each such subset has diameter at most $\epsilon$ times the interval length. Hence their union has image of measure at most $\epsilon$; let $\epsilon$ decrease to zero.

At remaining levels each preimage is isolated by the nonzero derivative, hence there are finitely many by compactness. Count crossings of polygonal interpolations on finer uniform partitions. Outside the countably many vertex levels each actual preimage contributes at least one crossing for all sufficiently fine partitions, by its local change of sign. The integrated polygonal count is the sum of absolute increments, at most one. Fatou's lemma bounds the integral of the actual count by one, proving the selection claim. We may also avoid the level of the parameter seam.

\newpage

## 7. A common harmonic

For the level selected in §6 define a positive probability measure $\nu_C$ on the parameter circle by placing weights proportional to $1/|z'(s_i)|$ at its preimages. For every $j$ with $\rho=0$ in §3,
$$
                 \int e^{2\pi i j s}\,d\nu_C(s)=0 .
$$
Indeed integrate $e^{2\pi i j s}$ over $|z(s)-y|<\eta$ and divide by $2\eta$. The integral vanishes before taking the limit. For small $\eta$ all contributing points lie in disjoint neighborhoods of the preimages. There, differentiability sandwiches each contributing set between intervals of radii $\eta/(|z'|+\epsilon)$ and $\eta/(|z'|-\epsilon)$ centered at the corresponding preimage. Passing to the limit gives the assertion with the stated positive weights.

Choose levels separately for $A$ and $B$ and convolve their probabilities modulo one. The result has at most
$$
          M=\lfloor 1/d_A\rfloor\lfloor 1/d_B\rfloor
$$
atoms. Its first $M$ positive Fourier coefficients cannot all vanish. Otherwise the $M+1$ functions $e^{2\pi i l s}$, $0\le l\le M$, would be orthonormal for a measure supported on at most $M$ points.

Some $1\le j\le M$ thus has both individual coefficients nonzero. By the preceding implication both scalar sources at this frequency are nonzero, and §3 proves strict radiation at $j$.

This is a simultaneous test. Showing that each profile has a low active harmonic separately would not ensure overlap. The product of the two cardinalities is consequential, as illustrated by the family below.

\newpage

## 8. A uniform floor under one size condition

For every $\delta>0$ for which the class is nonempty there is $c(\delta)>0$ such that
$$
  d_A,d_B\ge\delta\quad\Longrightarrow\quad
  \Gamma\ge\sum_{j=1}^{\lfloor1/\delta\rfloor^2}\Gamma_j
                      \ge c(\delta),
$$
where $\Gamma_j$ denotes the $j$th contribution. The profiles may be any 1-Lipschitz periodic curves. Translate their starting points to the origin. This diameter-constrained class is compact in uniform norm by Arzelà–Ascoli.

For fixed $j$ the integral in §2 is continuous uniformly in direction. In fact, for two such curves at uniform distance $\eta$, changing the exponential costs at most $\lambda\eta$. Integrate by parts in the remaining derivative difference against the unchanged exponential. Its derivative has magnitude at most $2\lambda$ almost everywhere and the endpoint term cancels. Thus the change is at most $3\lambda\eta$. Each $\Gamma_j$ is continuous. The finite sum is positive throughout this compact class by §7 and so has a positive minimum.

In particular a sequence with $\Gamma\to0$ must have $\min(d_A,d_B)\to0$. This does not say that the spatial loop itself shrinks. The small profile can have unit arclength and wind many times.

A turning bound also suffices for unit-speed profiles. If the total variation of a tangent in Euclidean norm is at most $V$, split its parameter into $N=\lfloor2V\rfloor+1$ equal intervals. One has internal variation less than $1/2$, so its projection on an interior unit tangent increases at rate at least $1/2$ almost everywhere. Its diameter is at least $1/(2N)$. Apply this separately to both profiles.

\newpage

## 9. Effective, though expensive, compactness

Here is one way to turn §8 into a terminating search for a rational lower bound for rational $\delta$. It need not be computationally practical.

For integers $N\ge4$ enumerate closed polygons with vertices at times $l/N$ on the lattice $N^{-3}\mathbb Z^3$ in $[-2,2]^3$, starting at zero, speed at most $1+4/N^2$ and diameter at least $\delta-4/N$. These conditions are decidable by squared distances, using the largest vertex distance for diameter. Include every pair. Rounding endpoint samples of any admissible pair gives listed polygons at uniform error at most $2/N$, by the Lipschitz bound and linear interpolation.

Use any fixed enumeration of a dense set of rational directions, for instance by stereographic projection. Test the first $N$ directions and the harmonics of §8. For each pair seek one witness at which the Euclidean norm of $(F,H)$ is certified positive with room for both input error and angular variation. Use absolute evaluation tolerance $1/N$ on the norm. Integrals along affine pieces are elementary, treating zero phase slope by its constant limit; rigorous trigonometric enclosures suffice.

For precise allowances use the global tensor
$$
 T_\omega=a\otimes b+b\otimes a-(a\cdot b)P_\omega ,
$$
now writing $a,b$ as projected three-vectors, with bilinear dot product. Its Frobenius norm divided by $\sqrt 2$ equals the tested norm by inspection in a transverse frame. This avoids frame singularities when moving away from the selected direction.

\newpage

## 10. Allowances and termination

All curves just used have speed at most two and norm at most one by periodicity and the origin anchor. For a profile change of size $\eta$ and a direction change of chord length $r$, the change in each projected integral is at most
$$
              5\lambda\eta+(2\lambda+4)r .
$$
Indeed the §8 integration by parts now costs $3\lambda\eta$, changing the phase through the profile costs $2\lambda\eta$, changing it through the direction costs $2\lambda r$, and the projection costs $4r$. The projector difference has Frobenius norm at most $2r$. Expanding the tensor difference in §9, using $|a|,|b|\le2$, bounds the norm change by ten times the displayed estimate plus $6r$, hence by $100\lambda(\eta+r)$.

Accept a pair if one evaluated norm exceeds $(2100j+2)/N$. With $\eta=2/N$, $r\le1/N$ and $\lambda<7j$, the true norm then exceeds $1/N$ on a spherical cap of area $\pi/N^2$. If every listed pair passes, $\Gamma>N^{-4}$ for all admissible inputs, by §2 and the rounding property.

If arbitrarily large $N$ have failing pairs, take a uniformly convergent subsequence. The limits have speed at most one and diameters at least $\delta$. By §8 some permitted harmonic has positive norm on an open set of directions. A fixed enumerated direction in it is eventually tested. Continuity and vanishing tolerances then contradict failure. This proves termination without a complexity prediction. No implementation of the exhaustive search is needed for the estimates in this note.

\newpage

## 11. The obstruction to a fixed cutoff

Let $C$ be the unit-period triangular wave on the vertical axis, starting at zero, traveling at speed one up to time $1/2$ and back down to time one. Take
$$
 A(s)=C(ms)/m,\qquad
 B(s)=\frac{1}{2\pi}(\cos 2\pi s,\sin 2\pi s,0)
$$
for any positive integer $m$. These are admissible even with spatial injectivity: the horizontal projection of the loop at each time is a simple circle traversed once. But the first $m-1$ harmonics all vanish.

Indeed for **any** base profile $C$, with $C_m(s)=C(ms)/m$, splitting the integral into $m$ pieces and summing the roots of unity gives
$$
 I_{C_m}(j,\omega)=
 \begin{cases}
 0 & m\nmid j,\\
 I_C(j/m,\omega) & m\mid j .
 \end{cases}
$$
The prefactor $1/m$ from the substitution is canceled in the second case by the number of repetitions. Thus for the general embedded question increasing the cutoff to any single finite number cannot suffice.

For $m=1$ this is the Allen–Casper–Ottewill loop [2]. In the class with one up-and-down traversal and the other profile in its perpendicular plane, [2, §IV] proves the optimum
$$
            16\int_0^{2\pi}\frac{1-\cos x}{x}\,dx
                =39.00245428\ldots .
$$
This is an upper bound on the embedded infimum, not a consequence of our compactness estimate. For $m>1$ we assert a gap in the spectrum here, not a particular small value of the total power.

\newpage

## 12. Two analytic profiles with disjoint directions

We now drop spatial injectivity and construct loops under the pass-through convention. Use the sign $e=\pm1$ and angular parameter $\theta$ to set
$$
 p_e=1-\tfrac e2\cos 2\theta,\qquad z_e=\cos 2\theta+\tfrac e4,
 \qquad v_e=p_e(\cos\theta,\sin\theta,z_e).
$$
The first two components integrate to zero over one turn by half-period antisymmetry. The last is $\pi$-periodic and has zero mean, since the mean of $\cos^2 2\theta$ is $1/2$. Put $g_e=\sqrt{1+z_e^2}$. The two lengths
$$
        L=\int_0^{2\pi}p_e g_e\,d\theta
$$
agree by a quarter turn, which changes the sign of the slope under sign interchange. Also $2\pi\le L\le2\pi\sqrt{41}/4<11$.

Define
$$
 s_e(\theta)=L^{-1}\int_0^\theta p_e g_e\,du,\qquad
 C_e(s_e(\theta))=L^{-1}\int_0^\theta v_e\,du ,
$$
with integrands evaluated at $u$. These are real analytic, closed unit-speed profiles since $p_e\ge1/2$. Their horizontal projections are strictly convex simple curves: the velocity angle increases strictly once around, so every linear functional in the plane has a unique maximizing parameter and every point has a supporting normal. In particular each base profile is injective modulo one.

The direction curves cannot coincide at any point. At matching azimuth their vertical slopes differ by exactly $1/2$. The next step makes the separation quantitative for use in a uniform tail bound.

\newpage

## 13. Separation and an analytic strip

Let $D$ be the distance between any two unit tangents, one from each base. Their horizontal norms are at least $4/\sqrt{41}>3/5$. The distance between their horizontal unit directions is at most $5D/3$, by the cosine rule. Since the angular function $\cos 2\theta$ is the quadratic form with matrix $\operatorname{diag}(1,-1)$ on the unit circle, its difference is at most $10D/3$. The slope difference is at most $15D/4$, by subtracting the two vertical-to-horizontal ratios and using the maximum absolute slope $5/4$. Thus
$$
                 \tfrac12\le (10/3+15/4)D,\qquad D>1/15 .
$$
For each $\omega$ at least one **whole** tangent image has distance at least $1/30$ from $\omega$. Use that sign below, suppressing the index. In the angle variable the phase is
$$
 \phi=s-\omega\cdot C(s),\qquad
 L\phi'=p\big(g-\omega\cdot(\cos\theta,\sin\theta,z)\big).
$$
On the real axis $L\phi'=pg(1-\omega\cdot C'(s))\ge1/3600$ by the chord distance bound.

Continue to $|\operatorname{Im}\theta|\le y=1/1000$. The sines and cosines of both angles $\theta,2\theta$ have modulus bounded by $b=101/100$, since $e^{2y}\le1/(1-2y)<b$. We have $|z|\le b+1/4$, $|\operatorname{Im} z|\le2by$ by vertical integration. Thus $\operatorname{Re}(1+z^2)>(99/100)^2$, and the positive square root continues with $99/100<|g|<2$.

\newpage

## 14. Uniform exponential decay on the separated side

The strip bounds give $|g'|<3$ and $|g''|<10$ using
$$
        g'=zz'/g,\qquad g''=(z')^2/g^3+zz''/g .
$$
The parenthesis in $L\phi'$ in §13 and its first two derivatives are bounded respectively by $6,8,17$ by the triangle inequality. With $|p|\le1+b/2$, $|p'|\le b$, $|p''|\le2b$, this gives $|L\phi'''|<60$.

Taylor expansion along a vertical segment, keeping the real quadratic term separate, gives
$$
     \operatorname{Im}\phi(x+iy)
        \ge \frac{y}{L}(1/3600-10y^2)>
              \frac{1}{50\,000\,000}.
$$
Here even $L<13$ suffices. Since $\phi(\theta+2\pi)=\phi(\theta)+1$, vertical side integrals cancel for integer harmonics. Moving the contour of
$$
 I_C(j,\omega)=\frac1L\int_0^{2\pi}
                 v(\theta)e^{2\pi i j\phi(\theta)}\,d\theta
$$
up by $iy$ is legitimate. The complex Euclidean norm of $v$ is less than $8$ by bounding the sum of component moduli. Hence on the separated side
$$
       |I_C(j,\omega)|\le8\exp(-2\pi j/50\,000\,000) .
$$
On either side we always have $|I_C|\le1$ by the original integral. The choice of which profile receives the stronger estimate may depend on direction. No division into a fixed list of beaming angles is required.

\newpage

## 15. All harmonics, including the first active one

Take $m$ odd, $n=m+2$, and
$$
            A(s)=C_+(ms)/m,\qquad B(s)=C_-(ns)/n .
$$
These profiles have unit speed and no common tangent direction. Consequently there are no cusps. The spatial parameter does not just multiply cover a shorter string for all times: a common shift preserving the position for all times would force the separate profile increments to be constant, hence zero by periodic averaging. Injectivity of the bases would require both $m$ and $n$ times the shift to be integers, hence the shift integral.

By §11 only $j=mn l$ can radiate, since $m,n$ are coprime. The first such harmonic really does radiate: for each base, every scalar phase measure at a positive integer frequency is nonzero by its injectivity. For a repeated profile the scalar measure at a multiple of the repetition count is the corresponding base measure pushed forward by the spatial scaling, by the same split as in §11. Apply §3.

At $j=mn l$ the integrals use base frequencies $nl$ and $ml$. Each of $|F|,|H|$ is at most $|a||b|$. Section 14 bounds one factor exponentially. With $r=\exp(-4\pi m/50\,000\,000)$ this proves
$$
  \Gamma\le64\pi^2\,8^2(mn)^2
                \sum_{l=1}^\infty l^2 r^l
      =64\pi^2\,8^2(mn)^2\frac{r(1+r)}{(1-r)^3}.
$$
In particular $\Gamma\to0$ exponentially. At $m=10^9+1$ use $r<2^{-200}$ and $\pi<22/7$ to get $\Gamma<2^{-60}$. This is a mathematical example, with no assertion that such repetition counts arise from a string network.

\newpage

## 16. The small-power examples do cross

A double point exists precisely if for some $0<h<1$ and phases $u,v$,
$$
             A(u+h)-A(u)=B(v+h)-B(v).
$$
Indeed take $t+\sigma=u,\ t-\sigma=v+h$ and compare $\sigma$ with $\sigma+h$. Phases can be lifted to solve these two real equations. This test involves **all** times, not just a snapshot.

Take $h=1/2$. Because both repetition counts are odd, we need to compare half-period chords of the bases scaled by $1/m$ and $1/n$. The speed in the angle parametrization is $\pi$-periodic, so the angle increment for such a chord is $\pi$. All these chords are horizontal by §12. Differentiating the chord with respect to the initial angle gives horizontal velocity
$$
             -2p_e(\theta)(\cos\theta,\sin\theta)/L .
$$
It follows as in §12 that each chord locus is a strictly convex oval. It is centrally symmetric about zero by reversal after a half turn; it has a continuous positive radial function.

Integrating from $-\pi/2$ to $\pi/2$ and from $0$ to $\pi$ gives the positive horizontal axis radii of these ovals before scaling:
$$
        \frac{2-e/3}{L}\quad\text{and}\quad\frac{2+e/3}{L}.
$$
For $m>5$ we have $5/m<7/n$ and $7/m>5/n$. The two scaled radial functions are ordered oppositely at the two axes, so they agree somewhere. This proves a spatial double point and excludes the family of §15 from the question. No claim about the subsequent fragmentation of those loops is needed.

\newpage

## 17. Independent checks

**geometry.py** integrates the three components of the two base velocities symbolically, including the two axial chords, and checks the transverse projection, helicity and sum formulas. Signs of the axial differences matter: a tangency at a shared endpoint would not by itself give the same argument for unequal scale factors.

**tail.py** uses rational inequalities for the tangent distance, strip continuation, derivatives and final sum. For the explicit pair the first active index is
$$
             (10^9+1)(10^9+3)=1000000004000000003 .
$$
There is no approximation of the power by a partial sum. With the conservative geometric ratio $2^{-200}$ the upper bound divided by $2^{-60}$ is less than $0.030$. The negative controls include even counts, an excessive claimed separation, an insufficient contour displacement and an overstrong gain.

**intervals.py** checks the displaced phase by a different estimate. For $D=L\phi'$ it bounds $|\operatorname{Im}D'(x+it)|$ on the whole rectangle $0\le x\le2\pi$, $0\le t\le y$. It does this before choosing the direction, summing the absolute imaginary parts of the derivatives of $pg$ and the three velocity components. Complex balls on 4096 real subintervals give a common upper bound $M<0.079$. Then
$$
     \operatorname{Im}\phi(x+iy)
       \ge y(1/3600-My/2)/L ,
$$
which suffices using $L<11$. The same program checks the benchmark in §11 by the alternating integrated cosine series. The two consecutive partial sums of orders 62 and 63 enclose the answer since the absolute terms decrease there and thereafter.

The programs do not verify the uniqueness or compactness arguments; these need expert review.

\newpage

## 18. What the estimates leave open

The size dependence of the cutoff in §8 cannot be substantially reduced on the larger pass-through class. Indeed the base diameters are fixed and nonzero, so §15 has minimum profile diameter of order $1/m$ and first active harmonic of order $m^2$. A universal cutoff of order $o(\delta^{-2})$ would miss all radiation in some of those examples.

The embedded problem has a different geometric constraint. It is enough to understand sequences with $\min(d_A,d_B)\to0$: any sequence with vanishing power must eventually enter every such size regime. Each small profile still has arclength one. In §11 small diameter and high first harmonic coexist with injectivity because the other profile alone separates the points in projection. In §15 both profiles shrink, but §16 detects a prohibited chord equality even though their tangent images stay strictly apart.

One route to a negative answer would be a family of admissible pairs with two certified properties: all chords of equal parameter duration strictly unmatched, and a bound on the full radiative sum tending to zero. A positive answer could instead control the higher modes forced by the geometric separation when low frequencies are ineffective. Proving that each individual pair has some nonzero radiation, even with an explicit index bound as in §7, does not supply that control.

The pass-through calculation is a statement about a prescribed trajectory, not power from a loop after reconnection, nor an attribution of such a convention to every version of the conjecture. The alternative physical settings are why the spatial injectivity quantifier is explicit.

\newpage

## 19. Sources and status

[1] P. Casper and B. Allen, [Gravitational radiation from realistic cosmic string loops](https://arxiv.org/abs/gr-qc/9505018v1), [Phys. Rev. D 52, 4337](https://doi.org/10.1103/PhysRevD.52.4337) (1995). The abstract reports calculations for 11,625 stable child loops and distinguishes the positive-floor conjecture from the proposed value. We specify the non-self-intersecting setting of those results. We use the abstract for these statements; the accessible preprint file contains the title page and figures.

[2] B. Allen, P. Casper and A. Ottewill, [Analytic results for the gravitational radiation from a class of cosmic string loops](https://arxiv.org/abs/gr-qc/9405037v1), [Phys. Rev. D 50, 3703](https://doi.org/10.1103/PhysRevD.50.3703) (1994), §I, Eq. (1.3), §IV. See also the explicit pass-through convention in §I.

[3] J. J. Blanco-Pillado and K. D. Olum, [Stochastic gravitational wave background from smoothed cosmic string loops](https://arxiv.org/abs/1709.02693v2) (2017), §§V.B, V.D, VI.A. We use the harmonic convention including ordinary solid angle, and do not use a power-law fit.

[4] J. M. Wachter et al., [Numerical gravitational backreaction on cosmic string loops from simulation](https://arxiv.org/abs/2411.10366v2) (2025 revision), Fig. 6 and accompanying text. The reported sample stays above the conjectured lower bound.

[5] J. M. Wachter, K. D. Olum and J. J. Blanco-Pillado, [More accurate gravitational wave backgrounds from cosmic strings](https://arxiv.org/abs/2411.16590v2) (March 2026 revision), p. 7, footnote 5, still describes the benchmark as a conjectured minimum.

[6] M. Anderson, [Gravitational waveforms from the evaporating ACO cosmic string loop](https://arxiv.org/abs/0903.4943v1) (2009), p. 4, discusses the missing general optimality proof.

