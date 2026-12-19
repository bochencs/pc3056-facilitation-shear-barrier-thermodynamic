# Particle audit of PC-3056, §§1–5

19 December 2026 UTC. Reviewed the problem record and PROOF.md as of 13:31:57 UTC, SHA-256 e61acad8c3e1e246f3b7ecd16bb4ff1bb1ab9814a558cd7d8a5f03fa8487a6cc. This review covers the mathematics. It does not certify simulation runs.

I found no error in the rectangle identity, comparison theorem, noise disintegration or positive-lag correlation expansion. The causal interpretation has a genuine qualification. In (6) the first event is *single*. The receptor hazard at a given complete configuration is unchanged, so the fraction varies because there are fewer first single edges at exactly those states where they can help. That is a genuine change in the specified observable, with strictly ordered events. An observer asking for a change in transmission **conditional on exactly the same earlier event** could legitimately ask for a second test. Below is a proof of that stronger fact. It keeps the precursor intensity and distribution identical and shows a strict difference at positive physical lag for the causal response of a later marked receptor jump. It additionally gives a strict change of a removed fraction under an explicitly fixed coupling.

## 1. Fixed-precursor strengthening

Use the same soft-sphere geometry and a finite positive inverse temperature. Write $P_t^\rho=e^{t L_\rho}$ and $K=(L_\rho-L_0)/\rho$ as in §5. Choose the tagged particle $j$ and the small ball $B$ from the strict example in §5. At the observation tick use the event that $j$ jumps **from outside to inside** $B$, allowing a partner. Its conditional probability at that tick is the bounded function
$$
 h(x)=\frac{\mathbf1_{\{x_j\notin B\}}}{N}
       \int \mathbf1_{\{x_j+u\in B\}}a_j(x,u)\,\nu(du).
$$
An additional displacement lower bound, e.g. $0.07$, works in the example. By intensity matching this function is common to all interventions, with positive equilibrium mean $D$. Its mixed difference on the example rectangle is strictly nonzero. In fact at its four corners $N h$ agrees with the drift of the indicator used there. All four current positions are outside $B$. Consequently $\langle h,Kh\rangle>0$ by (2). Put $g=Kh$. Then
$$
 0<\|g\|^2=\langle h,Kg\rangle
   =\tfrac14\sum_{k<l}\int_{kl}
      \Delta_{kl}h\,\Delta_{kl}g,\qquad
 \Delta_{kl}h=h_A-h_B-h_C+h_D .
$$
There are rectangles of positive measure with both mixed differences nonzero. Take one of their two indices $i$ distinct from $j$. At least one of the opposite $i$ edges has $\Delta_i g=g(x^i)-g(x)\ne0$. Reversing the other displacement preserves the rectangle measure, so the set of such oriented precursor edges has positive measure for $\pi(dx)a_i(x,d)\nu(dd)$, since $k_{kl}\le a_i$.

These are nearby edges. If the other index is $j$, eligibility gives the midpoint bound $R$. If it is not $j$, a nonzero mixed difference of $h$ requires that at least one $i$ endpoint lie within pair interaction range of $x_j$ or some $x_j+u$ in the mark support. Otherwise both corresponding $i$ differences of $h$ vanish. Thus a common sufficient distance of the precursor midpoint to $x_j$ is $R'=\max(R,r_{\rm cut}+3d_{\max}/2)$ with $r_{\rm cut}$ the maximum pair range and $d_{\max}$ the maximum displacement norm. The radius is independent of system size for bounded diameters. One can impose a strictly positive minimum precursor length by taking one of the countable cuts $|d|\ge1/m$ with positive remaining measure.

Fix $0<r<1$ and compare $0\le\rho\le r$. At an equilibrium proposal tick flag a witnessed *single* precursor of site $i\ne j$ with the common rate density
$$
 c_i(x,d)=a_i(x,d)-rK_i(x,d)\ge (1-r)a_i(x,d),
$$
thinning the factual single edges of density $a_i-\rho K_i$ independently. This is allowed simultaneously for every $\rho\le r$. Impose the above local distance and length tests. The flagged edge measure
$$
             dm_i=\pi(dx)c_i(x,d)\nu(dd)/N
$$
is independent of $\rho$ and symmetric under edge reversal. In the veto arm suppress just that edge. Let both arms run for a fresh independent interval of length $t$ with their prescribed dynamics, then examine the marked receptor event at the next tick. For a fixed flag the **signed change in probability caused by the precursor** is exactly
$$
              A_\rho(t;x,d)=\Delta_i P_t^\rho h(x).
$$
It is independent of the coupling of future noise. Boundedness of the generators on $L^\infty$ gives uniformly on these edges
$$
 A_\rho-A_0=\rho t\Delta_i g+O(t^2).
$$
Consequently the following inequality is strict for all sufficiently small $t>0$ and every fixed $\rho>0$ in the comparison:
$$
 \sum_i\int (A_\rho-A_0)^2\,dm_i
       =\rho^2 t^2\sum_i\int(\Delta_i g)^2\,dm_i+O(t^3)>0 .
$$
This directly tests changed transmission without changing either precursor incidence or the one-tick receptor propensity. Both trials use the same complete pre-precursor state. At fixed finite parameters the left-hand side is real analytic in $t$ and positive except at most a discrete set of positive lags, by the bounded generator expansion. This last observation supplies lags in any open interval, although no uniform size of the effect at long times follows.


### A strict fraction under a specified noise convention

Given the states just after the first tick, couple the binary target outcomes at the lagged tick by one uniform quantile with probabilities $P_t^\rho h$ of the respective starting states. This is an exact maximal Bernoulli coupling. If full histories are desired, sample each conditional path law given that outcome. This is a coupling of outcome quantiles and is distinct from sharing all intermediate primary labels and acceptance coins. The preceding squared causal contrast works with either convention.

Use only an additional **symmetric, preassigned** subset $S$ of the witnessed edges. On unflagged edges make the two arms identical. Stationarity of the factual arm yields $D=\pi h$ for all $\rho$, so the removed fraction is
$$
 F^+_\rho(t;S)=\frac{1}{2D}\sum_i\int_S |A_\rho(t;x,d)|\,dm_i.
$$
The factor of two follows by edge reversal. The following construction of $S$ uses only known functions of current coordinates and the initial proposed mark.

* If a positive measure has both $\Delta_i h\ne0$ and $\Delta_i g\ne0$, choose a positive-measure subset where $\Delta_i h\,\Delta_i g$ has one strict sign, optionally bounding both factors away from zero. On this subset the derivative at $0+$ of $|A_\rho|-|A_0|$ is $\rho\,\mathrm{sign}(\Delta_i h)\Delta_i g$, of one strict sign.
* Otherwise take edges with $\Delta_i h=0$ and $\Delta_i g\ne0$. Here the derivative at $0+$ of the same difference is
$$
          |\Delta_i L_0 h+\rho\Delta_i g|-|\Delta_i L_0h| .
$$
For each such edge this vanishes at at most one positive $\rho$. Thus one of $\rho=r/2,r$ gives a nonzero value on a set of positive measure. Choose the positive or negative part of that set with positive measure.

Each condition is symmetric under reversal. Uniform derivative bounds justify integrating the right derivatives. Hence for one fixed $\rho$ and one fixed class of precursors the removed fraction differs strictly at all sufficiently short positive lags. If a criterion independent of any calibrated propensity filter is desired, the squared causal contrast above already works on the entire local ensemble. The filtered construction is an existence result about an observable and does not assert a change in the unfiltered absolute fraction under every coupling.

## 2. Detailed checks of the manuscript

* Midpoints are unchanged under displacement reversal. The other particle remains counted at either endpoint on eligible rectangles. All other terms in the counts are unchanged, so both counts stay fixed at all four corners. The single-edge density lost is $\rho K_i$, and the two half-rates for the unordered pair restore it for each tagged displacement. This preserves marginal marked hazards at each configuration. It does not preserve the energy actually paid by a simultaneous transition, nor all waiting-time laws along tagged paths.
* Symmetrizing the edge combination gives half of the mixed square inside the integral, hence the factor $\rho/4$ exactly. Retaining only singles gives the lower bound because $K_i\le a_i$. Inverting after a positive shift is justified without a spectral gap. The gap-free conclusion for normalized integrated autocorrelations includes infinite values. Complex modes require modulus squares or separate real and imaginary observables.
* For (5), the norm in the high spectral subspace is bounded by the square root of the energy divided by $w$. For example $F_\rho(e^{-b(u-\delta)})$ is bounded from above in the limit using $F_0(e^{-b(u-2\delta)})$ and then $C_0(e^{b(u-3\delta)})$. The ratio error vanishes when $\log(1/(1-\rho))=o(b)$. Applying the reverse inequality to the lower bound yields the other side. The strict-crossing caveat is needed, and no pointwise semigroup order follows directly from the form sandwich.
* At the second tick the marginal probability measure for moving $j$ is $a_j(x,u)\nu(du)/N$ even when it is a secondary particle. Drawing a common mark and acceptance coin thus gives exactly the positive part in (6). There is no additional factor from partner choices. The denominator is common. With symmetric tests the two signed parts integrate equally by edge reversal.
* For the example with scaled separation $z<1.25$ the potential in the code is proportional, after setting $v=z/1.25$, to $v^{-12}-28+48v^2-21v^4$. Its second derivative is $156v^{-14}+96-252v^2>0$ below the cutoff. Its first derivative is zero there at $v=1$, hence strictly negative on the open range. The proposed collinear displacements give strict inequalities retained on neighborhoods. The strict claim needs $\beta>0$ and tests admitting those lengths. At $\beta=0$ the individual hazard is constant and (6) vanishes.
* The minorization uses finitely many particles and moving each once away from all current neighbors. Pair terms unchanged by that displacement cancel before bounding acceptance. The final path construction can be padded using arbitrarily small proposals in a separated target neighborhood, and a final sweep there has a density lower bound on a common smaller product box. Singular collision states may be removed as a stationary null set. This supplies the finite-system finiteness needed for the comparison, with no uniform mixing assumption.
* For the lagged covariance, $Kf=0$ for the additive $f$ by (2) or directly by mark matching. Of all third-order noncommuting products only $L_0 K L_0$ remains in the difference of inner products. Its coefficient is positive for the example since the entry probability into the tiny ball changes upon retreating the neighbor, while the other two corners have zero entry probability. The untagged example also works when remote sites are placed outside reach. This proves a genuine strictly lagged covariance difference, separately from any claim about individual triggering.

The construction answers the intervention test for a specific family of dynamics. It does not rule out other propagation changes modifying the leading barrier. Any claim about persistent macroscopic relaxation events under a *particular* shared history protocol still needs separate evidence.


## Addendum, independent check of §6

Reviewed at 13:37 UTC against SHA-256 af9328f9daa7a54da7efa6cc4799631d8faf90361bca8f31c77c24f21f4b0371. The manuscript's oriented flags avoid the subset selection and the quantile coupling in my optional strengthening above. They directly give a strictly changing **signed** causal fraction with the entire precursor law held fixed. I verified (8)–(10).

* A reserved accepted tick with the trial uniform above $r$ always yields a single, since the conditional joint threshold is at most $\rho\le r$. The incidence density on that slice is $(1-r)a_i/(N n_i)$ per partner and proposal pair. Thinning gives (8), with $[-\mathcal D h]_+/2\le1$ and $n_i k_{i\ell}/a_i\le1$. This requires sampling the auxiliary marks even at $\rho=0$ for this experiment. A proposed $u$ at fixed direction and length is an externally chosen target probe. Randomizing it by $\nu$ restores the ordinary final tick law.
* Under primary reversal $(\mathcal D h,\nabla_i v)\mapsto(-\mathcal D h,-\nabla_i v)$. Averaging gives $-\mathcal D h\nabla_i v/2$. Under auxiliary reversal the second factor becomes $v_D-v_C$, and $(v_B-v_A)-(v_D-v_C)=-\mathcal D v$. This gives the positive $1/4$ in (9). Counting just one primary per unordered pair matches the polarization of (2) exactly. The two ticks supply $1/N^2$, and division by $\pi h/N$ removes one $1/N$. The derivative difference is therefore the coefficient in (10) times $\rho\|Kh\|^2$, with no commutator. One intervening tick gives exactly that difference divided by $N$.
* In the example the separations before the trial $u$ are $1.27,1.35,1.35,1.43$. After the trial they are $1.20,1.28,1.28,1.36$. The farthest endpoint from the opposite midpoint is $1.39<1.45$. The example works at every effective pair diameter strictly between $1.20/1.25$ and $1.27/1.25$ at positive inverse temperature. Keeping the target mark fixed under both auxiliary reversals is essential and is specified in §6.
* The oriented flags deliberately break first-edge reversal in the vetoed arm. Hence a nonzero net contrast is compatible with §4. Positivity at time zero and a strictly positive derivative of the difference imply the stated comparison for all short positive lags. Entirety gives isolated possible zeros of the difference, without fixing its sign at all lags. At exactly one intervening tick the strict positive **difference** is automatic. Positivity of each signed fraction separately there is not needed or asserted.

The signed contrast provides an exact answer to the conditional transmission concern. Equation (6) separately counts removed and induced events; neither representation infers the other from unpaired aggregate data.


## Addendum, §7 and a strict integrated bound

Checked at 13:45 UTC against SHA-256 04af5460f5a6821375f2f4e8bac1d23185da93827e60430c66f332cc4eaaef53. I found the normalization and inversion argument correct. In fact the resolvent argument gives a quantitative lower bound on the integrated change.

* Restriction to $|e|\ge b$ preserves reversal of either edge. Moving each term of $\mathcal D g$ to the starting corner in the polarized form gives four identical copies after multiplication by $\mathcal D f$, since the latter changes sign under either single reversal and is invariant under both. Thus the $1/4$ cancels in the formula for $v$. Only $f_i$ contributes on pair $\{i,j\}$, and $|\mathcal D f_i|\le4$. An open set around the stated pair and trial moves has one nonzero corner of $f_i$, yielding $\langle f,K_b f\rangle>0$ and $v\ne0$.
* Under simultaneous inversion of all coordinates and replacement $(d,e)\mapsto(-d,-e)$, eligibility, counts, corner energies, marks with the length restriction, and the reference measure are invariant. All four values of $f_i$ reverse sign, so $v$ is odd. By the same map $m$ is even, and the whole generator commutes with inversion. The oriented first flag need not itself be inversion invariant, since (9) has already reduced its signed effect to the linear test against $v$.
* On the first tick the common reserve and an extra acceptance coin with probability $(n_i k_{ij}/a_i)[-\mathcal D f_i]_+/4$ restricted to partner $j$ and qualifying auxiliary mark implement the stated flag. On the target tick one must use the pre-update state and a fresh auxiliary draw, even if the realized $j$ move was already paired. Given $e$, the expected score over the new marks is $1/2+\sum_i\int k_{ij}\mathcal D f_i\,d\nu(d)/(8a_j)$. Integrating against the marginal qualifying jump probability $a_j\,d\nu(e)/N$ gives $h/N$. The ratio $h/m$ is the conditional probability given qualification and state with the actual qualifying mark averaged out. No division at a zero-rate mark occurs.
* The first factor is $(1-r)/(4N^2)$ before dividing by the target rate. The oriented rectangle identity gives $\langle v,P_t^\rho h\rangle$. The denominator is $\pi m/(2N)$, and the odd part of $h$ is $v/8$. This yields $(1-r)/(16N\pi m)$ exactly. The norm $\|P_{t/2}^\rho v\|^2$ is positive at every finite time. Its derivative is strictly negative, since $A_\rho=-L_\rho\ge(1-\rho)A_0\ge(1-\rho)K_b$ and $v$ is nonzero and orthogonal to $\ker K_b$. Here $A_0\ge K$ follows by taking $\rho\uparrow1$ in the form comparison. The spectral theorem justifies strict decay without a mixing-rate estimate.


For a quantitative strengthening put $d=\langle f,K_b f\rangle>0$ and $H_\rho(a)=\langle v,(aI+A_\rho)^{-1}v\rangle>0$. Use $v=K_b f$ and Cauchy–Schwarz for the positive form of $K_b$ to obtain
$$
 \partial_\rho H_\rho(a)=\langle G_\rho v,K G_\rho v\rangle
       \ \ge\ \frac{\langle f,K_b G_\rho v\rangle^2}{d}
       \ =\ \frac{H_\rho(a)^2}{d}.
$$
The sign of the derivative uses $A_\rho=A_0-\rho K$. Also $H_0(a)^2\le d\langle G_0 v,A_0 G_0 v\rangle\le d H_0(a)$, so $H_0(a)\le d$. Integrating the reciprocal inequality yields
$$
 \frac{H_\rho(a)}{H_0(a)}
       \ge \frac{1}{1-\rho H_0(a)/d}>1,\qquad 0<\rho<1 .
$$
This proves (13) with a quantitative lower bound valid at each chosen mean lag. Moreover $a\downarrow0$ is allowed even without a separate minorization, because $H_0(a)\le d$ and $H_\rho(a)\le H_0(a)/(1-\rho)$. Thus the integrated equilibrium time of this very observable satisfies the strict inequalities
$$
  1<\frac{1}{1-\rho\|v\|^2\tau_0(v)/d}
    \ \le\ \frac{\tau_\rho(v)}{\tau_0(v)}
    \ \le\ \frac1{1-\rho}.
$$
It **does** become strictly longer while retaining the leading barrier. There is no uniform lower bound on the fractional increase as thermodynamic parameters vary. The sign of the difference at every fixed deterministic lag between the two dynamics does not follow, consistent with the text.

