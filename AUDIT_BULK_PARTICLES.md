# Independent checks on the bulk construction for PC-3056

19 December 2026 UTC. I first worked from the proposed generator and checked the primary source and the finite-length precedents independently. The comparison here is for thermal slip dynamics. I do not infer values for an atomistic liquid.

## 1. An extra comparison of the two functions at every lag

There is a short way to handle **all** the hard models, with an extension to every soft rule with $0\le\epsilon<1$. It also ties the measured response directly to the bulk probe. Put
$$
 G(t)=e^{\epsilon t}C_u(t),\qquad
 \alpha=\frac r{3(1-\epsilon)},\quad
 a_*=\max(1,\alpha),\quad b_*=\min(1,\alpha).
$$
Then
$$
                G(t)^{(4-r)a_*}\ \le\ C_w(t)\ \le\ G(t)^{b_*}.             \tag{A}
$$
In particular $C_u(t)^{4-r}\le C_w(t)\le C_u(t)^{r/3}$ for every hard process. This gives the upper and lower comparisons at the correct leading scale with no factor $1/q$. Hard $r=3$ gives equality.

To see this, the first $r$ parents are in the same active layer as $x$. Every other parent is in a separate, independent layer under equilibrium. This uses the fact that the probe does not feed back into any pair clock. Let $U_j=\int_0^t u_{x-e_j}(s)\,ds$, $X=\exp[-(1-\epsilon)\sum_{j\le r} U_j/r]$,
$A=\mathbb E X^\alpha$, $B=\mathbb E e^{-U_1/3}$. Then $G=\mathbb E X$ and $C_w=AB^{3-r}$. Also $B\ge A$ by pointwise monotonicity and translation invariance. Concavity, convexity and $0\le X\le1$ give $G^{a_*}\le A\le G^{b_*}$, proving (A). For $r=1$ the stronger upper bound $G^{3b_*}$ holds since $A=B$. A noteworthy exact identity is $C_w=G^3$ for $r=1,\epsilon=2/3$.

For the proposed matched veto it follows that the **same** response determines a pair of pointwise bounds on shear at all lags. Insert
$$
 G(t)=\frac{2e^{\epsilon t}}p\int_t^\infty F(v)\,dv
$$
in (A) and then use (5). This is an exact theoretical relation. The exponential amplification in the reconstruction with $\epsilon>0$ can make it a poor practical estimator at long lags.

## 2. Microscopic checks

For $u=0,1$ the sum of the single-move probability for $s$ and the double-move probability is $b(u)/2$ at every tick, and likewise for $t$. Averaging over $u$ gives $pq$, while averaging only each individual branch gives $pq\,\mathbb E c$ and $pq(1-\mathbb E c)$. Detailed balance is local since the rates depend only on the independent ancestors and the pre-tick active bit. The energy assigns equal weight to the two orientations at fixed active bit. Reversibility applies separately to the pair and probe clocks. Matching is for each named slip and its signed displacement at a fixed state. The law of the full vector of simultaneous displacements at the same event can vary, as the text indicates.

The signs have individual drifts $-b(u)s,-b(u)t$. Their sum therefore has drift $-p(s+t)$ since that sum vanishes at $u=0$. Its variance is $4q$. Independent local pair inversion and probe inversion kill every cross term in (5), including between different sites at any lag. Thus sums over any fixed nonempty finite box do not require a correction for spatial correlations. The normalized variance weight of the slow probe tends to one. The same formulas need not hold for the structural autocorrelation on a finite torus with a feedback loop. The infinite-volume convention in the text is material.


## 3. The veto and lag normalization

At a pair tick from $u=0$, the probability of a reversal of the named $s$ alone given permission is $q/2$, and that of the pair when permission is absent is also $q/2$. Tying the named reversal marks first leaves conditional probability $b/(2-b)$ for a $t$-only reversal on the other subbranch. This is a correct coupling of each tick separately, with no dependence on $r,\epsilon$ in the record of the named reversal. Subsequent ticks use shared Bernoulli refreshes. A mismatch can be created only on the permitted single-reversal branch. The directed graph ensures it persists until the first allowed refresh and never returns. Veto-induced flips cannot arise at the designated test. Signs of the probe themselves may disagree at this time, so sharing a **flip coin**, rather than a final sign, matters.

The numerator for a forced channel is $pq\mathbb E[c_x(0)e^{-\int_0^t c_x(v)\,dv}]/4$. The denominator is $q/2$, since the forced ordinary pair clock preserves Gibbs. Reversibility exchanges the endpoints of the time integral. The derivative is also justified by differentiating the bounded stationary path integral from its left endpoint, requiring no reversibility for that step. This gives (6) and the sign in (7). If the target chooses its channel uniformly while the precursor is held fixed, one would instead lose a factor three. The text uses a specified channel or chooses the precursor correspondingly, as required. Equations (7)–(8) follow by integration by parts with the exponential bound at fixed $q$. An area computed by repeating separate forced-tick experiments is not a causal attribution partition of a single history.

## 4. CFM exponents and the corner state

I consulted [Chleboun, Faggionato and Martinelli, arXiv:1404.7257](https://arxiv.org/pdf/1404.7257), [local digest](papers19.log). Their Theorem 1 and Eq. (2.7) provide the required infinite-lattice gap asymptotics, explicitly covering $r=1$ as well as $r=3$. Theorem 4.1 uses maximal boundary, $L=2^n$ with $n\le\theta/r$, and Eq. (4.1) gives exactly the upper estimate (11). Its displayed probability lower bound $q/2$ alone would be insufficient for arbitrary fixed correlation heights. Definition 4.3 and Remark 4.4 give the stronger facts that the corner is active and the lone corner state is included. The same information is stated in §7.2.1. The deterministic map only removes vacancies, corresponding to deletion of active bits in the present convention. A direct predecessor at distance one precludes corner survival under the first simultaneous erasure stage.

For the indicated $n$, $qV=q2^{nr}\le\theta^{-r}$. Therefore $\mathbb E|I-u_x|^2\le q^2 V=o(q)$ with $I=\mathbf1_{A_*}$. Centering can only reduce this error. The infinite hard form is at most the maximal-boundary form, since all outside facilitations are already permitted. Division by the variance $(1+o(1))q$ costs $O(\beta)$ in log. Applying $1-e^{-t z}\le tz$ to the centered indicator then using the triangle inequality for the square-root form transfers the result at $t_-$ to the bit exactly as in §6. The union bound on absence of three parent refreshes at that time is valid even though their processes may be dependent. The killed operator estimate in §5 follows from the stated variance bound. No spectral gap of the full system of slips is needed.


## 5. Holding the corner active and the soft crossover

The flux estimate (12) survives several choices that could otherwise cause a problem. Equation (4.3) of CFM erases **all** vacancies of gap one simultaneously, so an active $y$ implies the test with a fixed active corner $x=y+e_1$ fails even when $y$ itself is erased at that first stage. All bits in the box are weakly upstream of $x$. The actual corner is never a predecessor of an off-corner bit in that box. Changes of a prescribed off-corner bit can be compared with maximal-boundary permission at the same stationary time, and the independent weight $q$ of the artificial state is paid exactly once. Reversibility counts exit flux with the full Dirichlet form, without a factor two. Changes at the artificial site itself have no bearing on this test.

It is important to exclude **erasures** as well as births from the unconditional clock. Suppressing only unassisted births would not justify a hard-path barrier, since repeated unassisted erasures behind a moving pair could circumvent the pebble bound. The mean count $2\epsilon pq|\Lambda|t$ in §7 includes both directions and resolves this. The side exponent $\lfloor\sqrt\theta\rfloor$ gives $\log B_n\le-(\log 2+o(1))\theta^{3/2}$, so that term still tends to zero after dividing by $q$ and multiplying by any fixed exponential $e^{C\beta}$. The second box for the crossover costs only $O(\beta)$ in log volume. The separate treatment of the zero minimum and the $D=0$ bounds are valid. The difference between $D$ for the normalized bit and $D+J$ for shear and probe follows from no unconditional refresh versus no unconditional bit change close to the probe.

## 6. Precedents and scope

I read [issue #605](https://github.com/OpenRSI-Foundation/physics-commons/issues/605), its [pinned proof](https://github.com/DTitovAI/physics-commons-research/blob/d19f9b47c2251590b63ed67fd11be5a303bb8067/pc-3056-facilitated-shear/proof.md), and [review #2029](https://github.com/OpenRSI-Foundation/physics-commons/issues/2029). The first treats a fixed finite chain, includes a two-slip observable, matches the joint law of named intensities under the stationary measure, and attributes events within a particular last-enabling window. The review resolves more of the slow profile, including the sensitivity to the half-height definition when half of the weight relaxes on a faster scale. The present model matches the named rates statewise, takes infinite volume before cooling, and has probe variance weight tending to one. None of the finite-length prefactor or half-height arguments is needed to transfer the estimates here. The cited East gap and bottleneck are appropriately credited.

I found no gap in §§1–8 as read. The positive construction relies on a particular local thermal slip definition and coupled-event diagnostic. It addresses the model alternative in the question. No stationary temporal law of complete event vectors is matched, and none should be claimed.

