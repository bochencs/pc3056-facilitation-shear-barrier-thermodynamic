# A coupled elastic field and a barrier for every shear wavelength

## 1. Statement

We extend [the three-dimensional slip construction](BULK.md) to interacting continuous shear coordinates. The equilibrium includes both an elastic solid with cross-cell couplings and a bistable pair at every cell. The update of a shear coordinate depends on nearby plastic activity and its full elastic environment. The slip mobility may depend back on the resolved elastic stress. This removes the need for passive independent probes in the barrier comparison. We give a nonlocal compatibility example below.

Retain the notation $s,t,u,r,g,a,c,p,q,J,\beta,\epsilon$ of §§1–2 in that construction. Replace the sign probe by a real shear coordinate $w_x$ at each site. Let $A$ be a fixed real self-adjoint stiffness operator on $\ell^2(\mathbb Z^3)$, with
$$
                   0<m I\le A\le M I,\qquad M<\infty .                 \tag{1}
$$
The constants are independent of temperature. Use the centered Gaussian equilibrium for $w$ with covariance $\beta^{-1}A^{-1}$, independent of the slip pairs. This specifies the infinite-volume law by its finite-dimensional distributions. The formal energy is
$$
             \sum_x J u_x+\frac12\langle w,A w\rangle.
$$
Only conditional energies and $L^2$ linear functionals are used. No infinite sample energy is assigned.

Take $B\ge0$ and $\nu=e^{-\beta B}$. At rate $\nu g_x$ refresh $w_x$ from its exact conditional Gaussian given all the other shear coordinates. The mean and variance are
$$
      w_x-\frac{(Aw)_x}{A_{xx}},\qquad \frac{1}{\beta A_{xx}}.          \tag{2}
$$
The conditional mean uses only the other coordinates. As a random variable it can be correlated with $w_x$. To verify (2), the residual $(Aw)_x/A_{xx}$ has zero covariance with all other coordinates and the variance shown. All row sums here are $L^2$ limits, well defined by (1). For all interventions choose the same measurable versions of these sums of other coordinates, with a common convention on any exceptional configurations. The jump size is almost surely nonzero. The mean depends on the stresses from the other cells. For example $A=mI+\kappa(-\Delta_{\rm lattice})$ with $\kappa>0$ gives coupling to all six neighbors.

Use (3) of the bulk construction for the pair rates, optionally multiplying all three by a fixed measurable $h_x(w)$ with
$$
          0<h_-\le h_x(w)\le h_+<\infty.                              \tag{3}
$$
The constants do not vary with temperature or location. Enlarge the comparison interval if necessary so that $h_-\le1\le h_+$, including the value one for an omitted factor. The functions may vary with temperature. For instance $h_x=1+\alpha (Aw)_x^2/(\beta^{-1}A_{xx}+(Aw)_x^2)$ with $\alpha>0$ makes a larger squared stress increase the slip rate. One may also multiply the shear refresh rate by $k_x(u,w_{\ne x})$ bounded between the same positive constants. This second factor does not use the coordinate being refreshed.

Keep these choices fixed between interventions. The individual rate of either named slip is still $h_x(w)b(u_x)/2$ in **every** state. The entire conditional intensity measure of each shear displacement in (2) is identical between interventions. The feedback factors are invariant across each edge they multiply, hence detailed balance is preserved. At common $\epsilon$, even the mean stationary rates of the three kinds of pair moves stay fixed across $r$ by equilibrium independence. The temporal laws of the marks need not agree.

For **every** nonzero finitely supported real vector $v$, including vectors varying with temperature, use the linear shear observable $Y_v=\sum_x v_x w_x$, or the combined signal $Y_v+\sum_x v_x(s_x+t_x)$. Let $\tau$ be an integral time or the first crossing of any fixed level in $(0,1)$ of the corresponding normalized equilibrium autocorrelation. Then uniformly in the coefficients and their support,

* For $\epsilon=0$,
$$
                    \log\tau=\frac{(\beta J)^2}{2r\log2}+o(\beta^2).
                                                                         \tag{4}
$$
* For $-\log\epsilon=\beta D+o(\beta)$ with $D\ge0$ finite,
$$
                 \log\tau=\beta[J+\max(B,D)]+o(\beta).                \tag{5}
$$
* For $-\log\epsilon/\beta^2\to L_*$ the limit in (13) of the bulk proof holds without change.

All three statements also hold for the inverse **full system** spectral gap. In particular the lower estimates are on shear observables occupying essentially all their normalized variance, with an upper estimate for every mode in $L^2$. Choosing $v$ constant on an increasing cube or a real Fourier weight there requires no change of the timescale estimates.

## 2. The reversible dynamics and its global lower gap bound

The theorem can be formulated directly in infinite volume, including for nonlocal (1). At fixed parameters each elementary single-site rate kernel defines a bounded reversible nonnegative form on equilibrium $L^2$ by one half the integral of the squared change against the stationary rate. Use the sum on the domain where it is finite. This is a closed Markov form. A sequence Cauchy in its form norm has an $L^2$ limit, and Fatou on the countable sum of the continuous individual forms proves convergence in the form norm. Bounded cylinder functions have finite energy and are dense. Normal contraction decreases the form, and constants have zero energy. This defines the stationary conservative symmetric Markov semigroup used here. For finite-range choices one also has the usual bounded-local-rate construction when the factors are local. For general nonlocal couplings the semigroup definition suffices and no finite propagation assumption is used in the estimates.

Write $\lambda$ for the gap of the independent active-bit dynamics in (9) of the bulk proof. We prove that the full form on the orthogonal complement of constants is bounded below by
$$
                 C q\,\min(\nu,\lambda)\,\|\cdot\|_2^2                \tag{6}
$$
with a positive constant depending only on $m,M,h_-,h_+$. One may set the two feedback factors to one by comparison of forms. Restore the factor $h_-$ at the end.

First use the independent sign variables $s_x$ conditional on $u,w$. Expand in their orthogonal characters $\prod_{x\in I}s_x$ for finite $I$. Each character space times arbitrary functions of $u,w$ is invariant. At a site $x\in I$, when $u_x$ changes, uniformly selecting which of the two slips to reverse averages the new sign character to zero. On the double flip branch the character changes sign. Together the site generator is multiplication by $-b(u_x)$ on this space. Thus every nonempty $I$ costs at least $q$ in the form. For the other character, the pair process is exactly the bit process, and the shear refresh has its gated rate.

Next decompose the Gaussian space into its orthogonal chaoses. For clarity, the first chaos has the Euclidean realization
$$
        v\longmapsto \sqrt\beta\,\langle A^{1/2}v,w\rangle .
$$
Let $Q_x$ denote projection in this representation onto the span of linear observables of all coordinates except $x$. Its orthogonal complement is the one-dimensional span of $A^{1/2}\delta_x$, by (2). Conditional expectation on all the other coordinates acts on the chaos of degree $k\ge1$ by $Q_x^{\otimes k}$ on the symmetric tensor power. Indeed, choose the first orthonormal Gaussian coordinate in the residual direction and complete it to a basis from the remaining span. In the product Hermite basis conditioning removes precisely the factors of positive degree in the first coordinate. This argument also gives the tensor description by finite-dimensional approximation, since polynomials of finitely many Gaussian coordinates are dense.

The bit dynamics acts only on $u$. The chaos of degree zero costs at least $\lambda$ after centering. In every positive degree the shear contribution obeys
$$
          I-Q_x^{\otimes k}\ \ge\ (I-Q_x)\otimes I^{\otimes(k-1)}
$$
as forms on the symmetric subspace, by comparison on the full tensor product. Write a chaos coefficient in that larger space as $(A^{-1/2}\otimes I)z(u)$, where $z_x(u)$ takes values in the Hilbert space of the remaining factors. Its squared norm integrated over $u$ is at most $m^{-1}\sum_x\mathbb E\|z_x\|^2$. Its bit energy is at least $\lambda M^{-1}\sum_x\operatorname{Var}(z_x)$. The shear energy is at least
$$
            \nu\sum_x\frac{\mathbb E[g_x\|z_x\|^2]}{A_{xx}}
              \ \ge\ \frac{\nu}{M}\sum_x\mathbb E[g_x\|z_x\|^2].
$$
Here the evaluation of the first tensor coordinate against $A^{1/2}\delta_x$ cancels the inverse square root. For each $x$,
$$
     q\,\mathbb E\|z_x\|^2
          \le 3\operatorname{Var}(z_x)+2\mathbb E[g_x\|z_x\|^2]
$$
by the same mean/variance argument as (10) of the bulk proof. This proves (6) with $C=\min(1,h_-)\, m/(3M)$. The Hilbert-valued Poincaré bound follows by expansion in an orthonormal basis. All the decompositions can be summed by nonnegativity of the individual channel forms. In particular the estimate is independent of the chaos order.

For completeness, the bit bound applies to the maximal finite-energy domain of the sum, as well as the closure of the local bit form. Both self-adjoint generators agree with the finite-range update formula on bounded local functions. Indeed only finitely many terms contribute when one argument in the bilinear form is local. For a function on $k_0$ bits the $n$th generator power has $L^2$ norm at most
$$
        \|f\|_\infty\,2^n\prod_{j=0}^{n-1}(k_0+3j)
              \le C(k_0)\|f\|_\infty\,12^n n! .
$$
Expand in strings of sites. Every nonzero new term chooses a site in the current support and adds at most three parents. The last inequality follows since eventually $k_0+3j\le6(j+1)$. The spectral theorem with the Taylor remainder for a nonpositive real exponent gives the same semigroup on these functions for $0<t<1/12$ in either realization. Density and the semigroup law give equality for all times. This also identifies the bit dynamics with the reversible local process used in the bulk proof.

## 3. A nearly conserved observable at every shear wavelength

For the matching lower bound fix the boxes of §7 of [the bulk proof](BULK.md). For every bit $y$ let $P_y(u)$ be the indicator of the bottleneck test which holds the upper corner $y+e_1$ artificially active. For actual equilibrium states,
$$
 \Pr(P_y=0)\le q|\Lambda|,\qquad P_y=1\ \Longrightarrow\ u_y=0,\qquad
 \mathcal E_{\rm bit}(P_y)
           \le B_n/q+2\epsilon pq|\Lambda| .                           \tag{7}
$$
Indeed the last expression bounds the flux out of the test in the stationary bit process, by exactly the off-corner computation of (12) there. Use $R_x=\prod_{j=1}^3 P_{x-e_j}$. Then $R_x g_x=0$, $\Pr(R_x=0)\le3q|\Lambda|$, and its energy is at most three times the bound in (7). For indicators the squared change of the product is at most the sum of squared changes. No independence between the three boxes is needed.

Put $Z_v=\sum_x v_x R_x w_x$. Using (1) and the independence at one equilibrium time gives
$$
 \|Y_v\|^2\ge\frac{\|v\|_{\ell^2}^2}{\beta M},\qquad
 \frac{\|Y_v-Z_v\|^2}{\|Y_v\|^2}
                    \le3(M/m)q|\Lambda| .                             \tag{8}
$$
At a refresh of $w_x$ the observable $Z_v$ does not change, since any positive rate requires $R_x=0$. For a bit change, first bound feedback by $h_+$ and then apply the Gaussian covariance upper bound to the vector $(v_x\Delta R_x)_x$. This gives
$$
       \frac{\mathcal E(Z_v)}{\|Y_v\|^2}
          \le 3 h_+(M/m)\left(B_n/q+2\epsilon pq|\Lambda|\right).      \tag{9}
$$
There is also a second, independent test. The observable $Y_v$ itself is unaffected by bit changes. Its energy is bounded by $h_+\nu q\sum_x v_x^2/(\beta A_{xx})$. Thus
$$
            \mathcal E(Y_v)/\|Y_v\|^2\le h_+ (M/m)\nu q .              \tag{10}
$$
All these variables are in the form domain since each has finite support, finite second moment and only bounded rates.

For the equilibrium semigroup $P_t$ the correlation loss from one is $\|(I-P_t)^{1/2}Y_v\|^2/\|Y_v\|^2$. Replacing $Y_v$ inside this norm by $Z_v$ costs at most the error norm of (8), and the squared norm for the replacement is bounded by $t\mathcal E(Z_v)$. Use $n=\lfloor\theta/r-\log_2\theta\rfloor$ as in §6 of the bulk proof to obtain convergence to one below the claimed positive $\beta^2$ scale. For the Arrhenius regime use $n=\lfloor\sqrt\theta\rfloor$ to get the same conclusion below exponent $J+D$. Independently (10) gives the lower exponent $J+B$. For a zero limit at order $\beta^2$, (10) already suffices. The matching upper bounds follow from (6) and (9) of the bulk proof by exponential decay. As before this proves the claims for integrals and every fixed crossing. Since any integral time is bounded by the reciprocal gap, (6) is also sharp at these logarithmic scales for the full generator.

The pair contribution to the combined signal has squared norm $4q\|v\|_{\ell^2}^2$, at most $4\beta M q$ times the squared shear norm. This tends to zero independent of the size of the probe. Contractivity gives the same early-time lower bounds after adding it, and (6) still applies. This proves (4)–(5) and the stated crossover uniformly. A mode with a very small projection on an unobserved sector cannot upset the integral estimate because the gap bound is global.

## 4. An elastic compatibility example

For a nonlocal example let $D_j h(x)=h(x+e_j)-h(x)$. Treat $w$ as a plastic shear along axis one. For finitely supported test strains minimize over compatible scalar displacements in the energy
$$
      \frac m2\|w\|_2^2+
          \frac\kappa2\inf_h\sum_{j=1}^3
                           \|D_jh-\mathbf1_{j=1}w\|_2^2 .
$$
In Fourier variables put $d_j=e^{ik_j}-1$. Projecting out the displacement direction gives the multiplier
$$
      A(k)=m+\kappa\left(1-\frac{|d_1|^2}{\sum_j|d_j|^2}\right) .
$$
The infimum uses the closure of the gradient range, justified by first removing a neighborhood of zero frequency and then shrinking it. The value at a single frequency is immaterial on the infinite lattice. For $\kappa>0$ this satisfies (1) with $M=m+\kappa$. It cannot have finite range, since the symbol has different limits at zero along the first and second axes, whereas a finite stencil has a continuous symbol. A local strain change therefore modifies conditional forces at arbitrarily distant sites. Bounded positive stress feedback in (3) is allowed also for this example. The uniform positive term $m$ is a real assumption. No gap claim for the unpinned zero-stiffness limit follows.

## 5. A causal measurement with actual continuous jumps

For the unit feedback factors, the active process is autonomous. The marked shear refresh in channel $j$ has a rate-$\nu$ clock, a uniform channel choice and acceptance given by the predecessor bit. At a forced tick in that channel an actual jump occurs with probability one if enabled and zero otherwise. For the bit paths use the common clocks of the bulk proof. Even for general nonlocal stiffness, the terminal law of the bits given the initial state depends only on the initial bits, as shown by the reducing property below. The remaining terminal variables can be sampled in each arm conditional on its post-tick initial state and terminal bits. This gives the prescribed endpoint laws with a common initial state. The two arms therefore give the same removed fraction (6) of the bulk proof, with no induced jumps, for the event of nonzero shear displacement. The fair probe coin drops out of both probabilities. The coupled elastic field can have different coordinates across the arms when the event occurs.

There is also a finite-amplitude version for the signed effect. For a finite-range field the graphical construction permits conditioning on the upstream schedule. The initial Gaussian law is then preserved by each enabled refresh, also at a bounded local clock insertion. For a general stiffness satisfying (1) the following semigroup argument suffices. In the unweighted dynamics the subspace of functions of $u$ alone is reducing. Indeed conditional averaging over $w$ and over the independent signs commutes with the bit evolution and kills all the shear-refresh increments in the integrated form. Consequently, starting with a density depending only on $u$, the evolving density is independent of $w$ relative to the equilibrium product. After a forced first tick or veto, for the marginals of $u,w$ the changed density depends only on $u$, since the first operation uses no $w$ and both signs are immaterial to their subsequent dynamics. This argument uses only single-time marginals.

It follows that, in each arm, an enabled terminal shear displacement at site $x$ has the same Gaussian law of variance $2/(\beta A_{xx})$ by (2). For any fixed positive threshold on its absolute size, the same probability factor therefore multiplies the enabled rates in both arms. It cancels in the **signed** fractional contrast. Thus the signed contrast for this displacement test still equals (6) of the bulk proof. There can be both removed and induced threshold crossings under a particular coupling, and equation (8) of the bulk proof for exact reconstruction of the stress curve is specific to its sign probes. Even without such a reconstruction the response lag scale for hard permissions agrees with the shear relaxation scale in (4).

With feedback the conditional independence used for this last response calculation need not hold. The barrier theorem with feedback rests entirely on the form comparisons. It remains a statement about a thermal elastoplastic model with explicit directed constraints. There is no inference that those constraints or stiffness law are present in an atomistic melt.
