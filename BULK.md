# From a local veto to bulk shear relaxation at identical individual jump intensities

## 1. Result

Here is a three-dimensional lattice of thermal slips for [PC-3056](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3056). It supplies the changing-barrier counterpart to the [particle comparison](PROOF.md). It is an effective model with local elastic loading and directed kinetic constraints. It is not a derivation of these constraints for a molecular liquid.

At every full configuration the intervention preserves the rate of **each named slip reversing**, including its entire signed displacement, counting a slip whether it moves alone or in a joint event. It preserves the whole Gibbs measure. The intervention changes which neighboring activity permits two elementary reversals to occur separately. In one comparison even the stationary mean rates of the separate and simultaneous moves agree. The law of the complete system transition at a given state can of course change.

Let the local elastic cost be $J>0$, the inverse temperature $\beta$, and put $q=(1+\exp(\beta J))^{-1}$. Let $\tau$ denote either the integral of the normalized shear autocorrelation or its first crossing time at **any** fixed fraction in $(0,1)$. For the thermodynamic system we obtain

* With $r\in\{1,2,3\}$ facilitating coordinate directions, without spontaneous release of the constraint,
$$
             \log\tau=\frac{(\beta J)^2}{2r\log 2}+o(\beta^2).          \tag{1}
$$
* If spontaneous release is allowed with probability $\epsilon$ satisfying $-\log\epsilon=\beta D+o(\beta)$ for $0\le D<\infty$, the same observable has
$$
                    \log\tau=\beta(J+D)+o(\beta).                    \tag{2}
$$
This includes free release, $\epsilon=1$. The per-slip activation barriers still agree at **each state**, even for temperature-dependent choices of the joint rule. The case $\epsilon=0$ in (1) uses a temperature-independent rule for choosing permissions. More generally the leading $\beta^2$ crossover is given in §7.

The intervention has an operational measurement. A time-zero local precursor record can be matched between the dynamics, including the complete initial state, the designated slip and its displacement. A later shear event in a neighboring cell has a calculable causal fraction $F(t)$ removed on vetoing that first event. For $r=3,\epsilon=0$ the **entire** bulk shear autocorrelation is recovered by integrating this fraction over lag, with one known microscopic contribution. The mean lag of the normalized fraction gives the integrated time of the slow component. For different $r$ the same initial fraction and the same total area can coexist with different leading $\beta^2$ scales. Thus a single short-time fraction can miss the dominant effect.

The construction uses [the original finite slip comparison, #448](https://github.com/OpenRSI-Foundation/physics-commons/issues/448), [the fixed-length rate-law comparison, #605](https://github.com/OpenRSI-Foundation/physics-commons/issues/605), its [review #2029](https://github.com/OpenRSI-Foundation/physics-commons/issues/2029) and the rigorous East-like results of [Chleboun, Faggionato and Martinelli](https://arxiv.org/abs/1404.7257). The East-like gap exponent and their bottleneck are prior theorems. Our uses of them concern a local physical encoding with pointwise matching, the bulk observable selected here, and a causal response identity. The thermodynamic limit precedes cooling throughout.

## 2. Three local shear variables

Use $\mathbb Z^3$ and its positive Cartesian steps $e_j$. Cell $x$ contains two neighboring slips $s_x,t_x\in\{-1,1\}$ and a shear probe $w_x\in\{-1,1\}$. The elastic energy in a cell is
$$
       \frac J4(s_x+t_x)^2=J u_x,\qquad u_x=(1+s_xt_x)/2 .
$$
Thus opposed slips cancel the local load. The unit load variable $u_x$ records the squared net strain divided by four. The $w$ wells are degenerate. The Gibbs law is independent over cells, with $u_x$ Bernoulli of parameter $q$, $s_x$ and $w_x$ independent uniform signs and $t_x=(2u_x-1)s_x$. Write $p=1-q$. We specify a kinetic rule for how the local squared load unlocks motion in a neighbor. Elastic interactions in the energy are within cells. There is no imposed long-range elastic kernel.

Let
$$
 g_x=\frac13\sum_{j=1}^3 u_{x-e_j},\quad
 a_x=\frac1r\sum_{j=1}^r u_{x-e_j},\quad
 c_x=\epsilon+(1-\epsilon)a_x,\qquad
 b(0)=q,\quad b(1)=p .
$$
At each cell run two independent rate-one Poisson clocks, independently between cells. All coins are fresh.

**Pair clock.** With probability $c_x$ allow separate motion. Refresh $u_x$ to an independent Bernoulli of parameter $q$. If it changes, choose one of $s_x,t_x$ uniformly and reverse that one. If it stays the same, leave both unchanged. On the remaining branch of probability $1-c_x$, reverse **both** slips with probability $b(u_x)/2$, leaving both unchanged otherwise.

**Probe clock.** Choose a uniform channel $j\in\{1,2,3\}$. If $u_{x-e_j}=1$, refresh $w_x$ to a uniform sign. Equivalently, reverse it on a fair coin in that case. We use the latter convention for coupling probe flips. Its flip rate is $g_x/2$. The three channels always have this rule, even when the permission at a pair clock uses fewer directions.

The pair transition rates for $s$ alone, $t$ alone and both are respectively
$$
       c_x b(u_x)/2,\quad c_x b(u_x)/2,\quad (1-c_x)b(u_x)/2.         \tag{3}
$$
Their sums relevant to $s$ and $t$ separately are each $b(u_x)/2$, pointwise independent of $r,\epsilon$. Thus a tagged slip reverses by the same amount at the same rate in the same surroundings. At the probe even the three individual marked channel rates agree pointwise. Single moves have detailed balance by $p q=q p$, since the permission uses only other cells. Double moves keep $u_x$ and the energy unchanged. Probe moves obey detailed balance since the gates are independent of $w_x$. Each clock kernel therefore preserves the Gibbs law by itself. In particular all single-time joint distributions of the labeled hazards and of any activation barriers defined from them agree. The stationary rates of the three event types in (3) are $pq\,\mathbb E c_x,\ pq\,\mathbb E c_x,\ pq(1-\mathbb E c_x)$ since $c_x$ is independent of $u_x$. For all choices of $r$ at a common $\epsilon$ these rates are also the same.

The process exists by the bounded-rate nearest-neighbor graphical construction. For a finite time interval the chance that a given site looks back along a prescribed chain of $n$ ordered rings is at most $t^n/n!$ and the number of chains grows at most exponentially. This also justifies passage from finite boxes to the stationary reversible bulk process for local observations, with no feedback from a downstream site into its own permission history. The equilibrium generator is understood through its reversible Dirichlet form. The active bits evolve autonomously by Bernoulli heat-bath updates with rates $c_x$. For $\epsilon=0$ these are independent $r$-dimensional layers. Identifying an active bit with a vacancy in the East convention, their form is between $1/r$ and one times the East-like form with permission from **any** negative neighbor in that layer.

## 3. The measured correlations

Let $C_u(t)$ be the equilibrium autocorrelation of $u_x-q$ divided by $pq$. Let $C_w$ be that of $w_x$, already of variance one. Write $\mathbb E$ for the equilibrium expectation. Then
$$
 C_u(t)=\mathbb E\exp\left(-\int_0^t c_x(v)\,dv\right),\qquad
 C_w(t)=\mathbb E\exp\left(-\int_0^t g_x(v)\,dv\right).                \tag{4}
$$
The first is the probability that there has been no allowed refresh of $u_x$, including attempts that would redraw the old value. Its permission history is independent of the initial bit at $x$ and its clock randomness. The first refresh loses all memory of that bit. The probe formula follows by the same argument, conditional on the autonomous active bits. In particular $C_u=C_w$ for $\epsilon=0,\ r=3$.

Use the shear signal $S_x=s_x+t_x+w_x$. The sum of the first two signs is an exact eigenfunction with eigenvalue $-p$ by (3), since its value vanishes when $u_x=0$. Its variance is $4q$. All the cross correlations between that sum and $w$ vanish by the sign symmetries, as do cross correlations at different cells. One can reverse the pair of signs in any one cell, or reverse its probe alone, without affecting the generator or Gibbs measure. It follows that the correlation of **any nonzero finite linear combination** of the $S_x$, in particular the total shear in a box of any size in the bulk system, is
$$
             C_S(t)=\frac{4q e^{-pt}+C_w(t)}{1+4q}.                 \tag{5}
$$
The slow component has weight tending to one. Its leading times are observable without normalization by the variance of a rare excitation.

## 4. A strictly earlier veto and its entire lag curve

Force one ordinary pair tick at $x$ from the stationary law at time zero. Use a separate probe tick at $x+e_j$ in the specified channel $j$ after an interval $t$. In the interval run the unmodified Poisson clocks of the chosen dynamics. This is a two-tick experiment with no conditioning on the outcome at the target. The factual pair clock leaves the equilibrium law unchanged. The factual probability of a probe reversal is $q/2$ at every $t$.

Flag a reversal of the designated $s_x$ **from $u_x=0$**, including one with a partner. Start a second copy at precisely the same full initial state. Veto the entire flagged update, including the partner if present. Otherwise make the same first update. The intervention under comparison is the permission law. This event veto is only the diagnostic used in each such dynamics.

The first record of initial state and the $s_x$ mark can be matched exactly under all permissions. Indeed at a fixed state its reversal probability is $b(u_x)/2$ on **either** permission branch. Sample the same $s_x$ reversal indicator on both, independently of the permission coin. If the indicator is one, execute the single or the simultaneous move according to the permission. If the indicator is zero and permission is present, reverse the other slip with conditional probability $b(u_x)/(2-b(u_x))$. If the indicator is zero without permission, leave the pair unchanged. These rules reproduce (3). Which companion moves is precisely what the intervention is meant to change. The experiment does not condition on its identity.

After time zero use shared clocks, permissions and Bernoulli refreshes for the active bits and the same probe flip coins. Until the first allowed refresh at $x$, the two active bits there differ exactly if the first flag was permitted to move alone. Then the factual value is one and the vetoed value zero. A simultaneous first move does not affect the bit. On refresh the two values coalesce forever, since all predecessors of $x$ follow identical histories in the two arms by orientation. The target tests a **flip** at its tick, regardless of the current probe sign. It cannot occur only in the vetoed arm. This is the full counterfactual comparison for the designated target channel, including intervening dynamics. It does not assert pathwise monotonicity for all downstream sites.

Let $F(t)$ be the probability of a factual target lost under the veto, divided by the factual target probability. The induced fraction is zero, so this is also the signed fractional rate change. The flag has probability $pq/2$, the permission conditional on the upstream history has probability $c_x(0)$, and a surviving mismatch produces the target on a fair coin. Thus
$$
 \begin{split}
       F(t)&=\frac p2\,\mathbb E\left[c_x(0)
                       \exp\left(-\int_0^t c_x(v)\,dv\right)\right]\\
            &=-\frac p2 C_u'(t).                                      \tag{6}
 \end{split}
$$
For the second identity differentiate (4) using bounded rates and replace the final permission by the initial one using equilibrium time reversal. At zero take the right derivative. This calculation conditions on the complete initial state before averaging. It holds for each target direction. One may also choose the target channel uniformly before both experiments and flag its corresponding predecessor.

At fixed $q>0$ the gap estimate below ensures $C_u(t)\to0$ exponentially. In particular
$$
 F(0)=\frac p2[\epsilon+(1-\epsilon)q],\qquad
 \int_0^\infty F(t)\,dt=\frac p2,\qquad
 \frac{\int_0^\infty tF(t)\,dt}{\int_0^\infty F(t)\,dt}
                 =\int_0^\infty C_u(t)\,dt .                          \tag{7}
$$
The total area has units of time in the unit-rate convention. It integrates separate experiments, not mutually exclusive causal labels on a single history. For $r=3,\epsilon=0$ equations (4)–(6) give
$$
      C_S(t)=\frac{4q e^{-pt}+(2/p)\int_t^\infty F(v)\,dv}{1+4q}.       \tag{8}
$$
The equality refers to the true equilibrium response and the specified mark coupling. It does not claim that short observations suffice to estimate the tail. In fact §6 implies that for $\epsilon=0$ the probability density $2F/p$ has a lag with logarithm concentrated on the same leading scale as (1). The initial values and areas coincide across $r$, even as this concentration scale changes.

## 5. Gap and gate estimates

We state the two ingredients needed for upper bounds. In all expressions $\log$ is natural unless subscripted. The equilibrium gap $\lambda$ refers to the autonomous $u$ process only. For the ordinary $r$-dimensional East-like process let $\lambda_r^{\rm E}$ be the infinite-volume gap with permission whenever at least one predecessor is active. In the zero-is-active convention this is [Chleboun, Faggionato and Martinelli, Eq. (2.7) and Theorem 1](https://arxiv.org/pdf/1404.7257#page=7). With $\theta=\log_2(1/q)$ the result used is
$$
     \log_2 (1/\lambda_r^{\rm E})=\frac{\theta^2}{2r}+o(\theta^2).
$$
The layer gaps tensorize for local functions and then on the form domain. The unconstrained heat bath has gap one. The comparison of permissions in §2 gives
$$
    \lambda\ge \epsilon+(1-\epsilon)\lambda_r^{\rm E}/r,\qquad
    C_u(t)\le e^{-\lambda t}.                                         \tag{9}
$$
In particular $\lambda\le1$ by testing with one bit.

The probe survival in (4) also admits a simple gap bound, even when its gate is different. For a real $L^2$ test $f$ with mean $\bar f$, $0\le g_x\le1$ and $\mathbb E g_x=q$ give
$$
 q\bar f^2\le 2\mathbb E(g_x f^2)+2\operatorname{Var}(f),\qquad
 q\|f\|_2^2\le 2\mathbb E(g_x f^2)+3\operatorname{Var}(f).
$$
Writing $L$ for the bit generator, the form of $-L+g_x$ is therefore at least $q\lambda/3$ times the squared norm. By the bounded-potential Feynman–Kac formula,
$$
     C_w(t)=\langle 1,e^{t(L-g_x)}1\rangle
                     \le e^{-q\lambda t/3}.                            \tag{10}
$$
The factor $q$ is immaterial at the $\beta^2$ scale. It is important in (2). Equations (5), (9), (10) give the claimed upper bounds both for integrals and fixed crossings.

## 6. Thermodynamic lower bound for hard permissions

Here one needs overlap with the physical observables. A gap lower bound on a global relaxation time by itself does not suffice.

Take a box $\Lambda$ of side $2^n$ in one $r$-dimensional layer with upper corner $x$, all coordinates increasing in the direction of influence. Use $n\le\theta/r$. We use the set $A_*$ in [Chleboun, Faggionato and Martinelli, Theorem 4.1, Definition 4.3 and Remark 4.4](https://arxiv.org/pdf/1404.7257#page=19). In our convention it has three useful properties.

1. It implies $u_x=1$ and contains the configuration with only $x$ active. The defining erasure procedure can remove active bits but never creates one, and membership means that the single active upper corner survives.
2. No direct predecessor of the corner inside the layer can be active on $A_*$, since then the corner would be erased at distance one in the first stage. We use $n\ge1$.
3. Under the maximal facilitating boundary its indicator has Dirichlet energy bounded by
$$
    B_n=2^{-n\theta+r\binom n2-n\log_2 n+O_r(\theta)}.                  \tag{11}
$$
The finite-box reference allows every boundary facilitation from outside. Under hard permissions the infinite-volume form of this cylinder indicator is bounded by the same quantity because the allowed rates can only decrease. Here and below $B_n$ can denote the actual reference energy with the displayed upper estimate.

Set $n=\lfloor\theta/r-\log_2\theta\rfloor$ for sufficiently small $q$. Then $q|\Lambda|\to0$. With $X=u_x-q$ and $Y=\mathbf1_{A_*}-\Pr(A_*)$, the first property and independence give
$$
      \|X-Y\|_2^2\le q\,[1-(1-q)^{|\Lambda|-1}]=o(q),\qquad
      \|X\|_2^2=pq.
$$
By the spectral inequality $1-e^{-z}\le z$, $\langle Y,(I-e^{tL})Y\rangle\le t B_n$. For every fixed $0<\delta<1/(2r)$ put
$$
                  t_-=2^{(1/(2r)-\delta)\theta^2}.
$$
Equation (11) yields $t_- B_n=o(q)$. The operator $I-e^{tL}$ is a positive contraction. Its square root applied to $X$ at $t_-$ has norm $o(\sqrt q)$ by the triangle inequality. Thus $C_u(t_-)\to1$. By (4) this means that any given bit has had an allowed refresh by then with probability $o(1)$.

There are only three predecessors of a probe. By a union bound, with probability $1-o(1)$ all start inactive and none refreshes by $t_-$. On this event $g_x$ is identically zero on that interval. Hence $C_w(t_-)\to1$ and $C_S(t_-)\to1$, also for layers with $r<3$. The upper bounds give decay to zero at $t_+=2^{(1/(2r)+\delta)\theta^2}$. All three correlations are nonnegative and nonincreasing, by reversibility or (4)–(5). The integral up to $t_-$ alone is at least $t_-(1-o(1))$. Combining with the upper integral estimates proves (1), its counterpart for the normalized bit, and the lag statement after (8).

## 7. Spontaneous release and the crossover

At soft permissions it is possible to refresh an inactive bit many times without activating it. Therefore $C_u$ need not describe the probe. We estimate directly the first time an upstream bit becomes active, with the extra factor of $q$ for an actual spontaneous birth.

For a prescribed bit $y$, place the preceding box with upper corner $x=y+e_1$ in its own layer. In evaluating the indicator of $A_*$ **hold the corner artificially active**, using the actual process everywhere else. This is a test on configurations. It does not alter any clock. The test fails initially with probability at most $q(|\Lambda|-1)$. Whenever $u_y=1$ it must fail by the second property in §6. Only changes inside the box off the corner matter.

Split refresh clocks into an independent unconditional part of rate $\epsilon$ and a constrained part of rate $(1-\epsilon)a_z$ at site $z$. The mean number of actual bit changes from unconditional refreshes in the box by time $t$ is bounded by $2\epsilon pq|\Lambda|t$. For a constrained change, every rate off the corner is dominated by the maximal-boundary East-like rate with the artificial corner. The corner is downstream of all sites it could otherwise affect in the box. At each time all other bits have their stationary product distribution. The mean constrained flux of exits of the test is at most $B_n/q$. Indeed, in the maximal-boundary Dirichlet energy the flux out of $A_*$ equals the energy by detailed balance. Restrict the exiting site to noncorner sites and the starting corner to one. Integrating its independent Bernoulli weight supplies exactly the extra factor $q$. It follows that
$$
 \Pr\{\exists s\in[0,t]:u_y(s)=1\}
       \ \le\ q|\Lambda|+2\epsilon pq|\Lambda|t + t B_n/q.             \tag{12}
$$
Here the holding construction also works if $y$ is one of the three predecessors in (4) outside the probe's own $r$-dimensional layer. Use the layer of $y$ to bound its activation. There is no assumption of independence over time.

For (2) choose $n=\lfloor\sqrt\theta\rfloor$. Then $\log|\Lambda|=o(\beta)$ and $\log B_n/\beta\to-\infty$. At $t=\exp[\beta(J+D-\delta)]$ the right side of (12) tends to zero for every $\delta>0$. A union bound over the three predecessors in (4) forces $C_w(t)\to1$, hence $C_S(t)\to1$. Equations (9)–(10) give the upper bound with $\lambda\ge\epsilon$. This proves (2) for both time definitions. In contrast, $\log\int C_u(t)\,dt=\beta D+o(\beta)$ in this regime. For $D>0$ use (12) for the permission neighbors up to $t=\exp[\beta(D-\delta)]$ and exclude the unconditional clock of the observed site, of probability at most $\epsilon t$. For $D=0$ use $C_u(t)\ge e^{-t}$. The matching upper bound follows from (9).

More generally suppose
$$
       -\log\epsilon/\beta^2\longrightarrow L_*\in[0,\infty]
$$
with $+\infty$ allowed for hard permissions. Then for $S,w$ and the normalized $u$ correlations, at every fixed crossing and for the integral,
$$
        \lim_{\beta\to\infty}\frac{\log\tau}{\beta^2}
           =\min\left\{L_*,\,\frac{J^2}{2r\log 2}\right\}.            \tag{13}
$$
Use the larger box of §6 in (12). The first term vanishes and the volume is only exponential in $\beta$. The other two terms vanish for log times strictly below the stated positive minimum, as does $\epsilon t$. Thus the relevant correlations still approach one there. The upper bounds follow from (9) and (10). At a zero minimum, the lower bound at order $\beta^2$ follows already from rates bounded above and (4)–(5). The statements hold with no simultaneous limit of finite sample dimensions and temperature.

## 8. What can be distinguished

The local equilibrium measure here has no intercell static correlation at all. In particular there is no growing length of amorphous static order. A box of typical equilibrium spacing $\ell=q^{-1/r}$ in a facilitating layer contains order one active site. Equation (1) reads
$$
             \log\tau = \frac{r}{2\log2}(\log\ell)^2
                             +o((\log\ell)^2).
$$
This is a spacing of mobility permissions, not a static correlation length extracted from connected shear correlations. The same three-dimensional equilibrium and individual hazard functions admit (1) and (2), and the hard systems even agree on the stationary rates of the joint transitions in (3). The lag-resolved veto distinguishes restrictions that their single-time statistics cannot separate. In the continuum comparison of [the companion analysis](PROOF.md), a uniform fraction of ordinary isolated moves is retained and the whole structural Dirichlet form is comparable. Here the hard rule removes the independent motions in blocked configurations, so such a comparison fails on functions of the relative bit. Neither experiment licenses an inference about the dominant mechanism in all molecular liquids.
