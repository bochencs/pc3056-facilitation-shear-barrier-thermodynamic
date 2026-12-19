# A propagation intervention with unchanged one-particle transition laws

## 1. What the experiment can identify

PC-3056 asks for a causal measure of facilitation and an intervention that tests its role in a structural relaxation barrier. [Pica Ciamarra, pp. 7–8](https://arxiv.org/pdf/2610.36071#page=7) emphasizes the confounding from a shared initial structure. [Damböck, #448](https://github.com/OpenRSI-Foundation/physics-commons/issues/448) introduced the shared-noise veto and demonstrated a barrier change on a finite network of plastic slips. [Titov, #605](https://github.com/OpenRSI-Foundation/physics-commons/issues/605) obtained a barrier change while preserving the equilibrium joint distribution of the individual slip intensities. A related comparison at fixed trap statistics is [Scalliet, Guiselin and Berthier](https://arxiv.org/abs/2106.01759).

Here we intervene directly on **particle dynamics in continuous space**. We give an exact case with a different outcome. In a many-body atomistic model one can change the fraction of strictly earlier jumps that are necessary for subsequent local jumps, keep the intensity of *each marked one-particle displacement at every full configuration*, and preserve the leading activation barrier of **every integrated equilibrium structural correlation time**. The comparison constants are independent of system size, temperature, density, barrier heights and observable. We also derive the consequence for level crossings of the time correlation. It applies on all diverging logarithmic time scales at regular thresholds. The construction separates short-lag propagation from the leading logarithmic scale of structural relaxation. It makes no assertion that all interventions with a matched barrier distribution give the same outcome.

## 2. Model and the intervention

Use $N$ labeled particles in a periodic box, a potential energy $U(x)$ and inverse temperature $\beta$. Normalize $\pi(dx)\propto e^{-\beta U(x)}dx$. Single displacements $d$ have symmetric law $\nu$ independent of the configuration, with support inside the injectivity radius. One unit of time has a mean of $N$ proposals by a Poisson clock. A proposal chooses particle $i$ uniformly and displacement $d$ according to $\nu$. The ordinary transition has acceptance
$$
                   a_i(x,d)=\min(1,\exp[-\beta(U(x^i)-U(x))]).
$$
Here $x^i$ denotes the configuration after the proposed displacement. The example uses a bounded proposal cube and pair interactions of finite range. All formulas below are statements about a fixed potential. They hold also for any finite mixture of symmetric proposal scales.

For two distinct particles $i,j$ and displacements $d,e$ write the rectangle of states as
$$
             A=x,\quad B=x^i,\quad C=x^j,\quad D=x^{ij}.
$$
Fix a spatial radius $R$. For the proposed $i$ move, count the other sites at distance at most $R$ from the **midpoint** $x_i+d/2$ of the displacement, giving $n_i$. Similarly define $n_j$. Call the rectangle eligible if both endpoints of particle $j$ lie in this first ball and both endpoints of particle $i$ in the second. On eligible rectangles the counts are positive and unchanged under reversal of either edge. Define
$$
 k_{ij}(A,d,e)=
 \frac{\mathbf1_{\rm eligible}}{\max(n_i,n_j)}
  \min_{Z\in\{A,B,C,D\}} \exp[-\beta(U(Z)-U(A))],                     \tag{1}
$$
with value zero on ineligible rectangles. Choose $0\le\rho<1$. On an ordinary accepted proposal for $i$,

1. If $n_i=0$, move $i$. Otherwise draw $j$ uniformly from the $n_i$ sites and independently draw $e\sim\nu$.
2. With probability $\rho n_i k_{ij}/a_i$ enter a joint decision. Otherwise move just $i$.
3. On the joint decision toss a fair coin, moving **both** particles on heads and **neither** on tails.

The conditional probability in step 2 is at most $\rho$ and only an accepted proposal can reach it. All energies can be evaluated locally for pair forces of finite range. The interaction energy between $i,j$ must be counted only once when moving both.


## 3. Exact local matching and a global comparison

Take the intensity convention of §2, so each primary site has attempt rate one. Let $K_i(A,d)=\sum_{j\ne i}\int k_{ij}(A,d,e)\,\nu(de)$. By the uniform partner choice, $0\le K_i\le a_i$. The single move of $i$ has rate density $a_i-\rho K_i$ against $\nu$. On an unordered pair $\{i,j\}$ the simultaneous move has density $\rho k_{ij}$ against $\nu\otimes\nu$, since the two possible primaries each contribute half. Thus the intensity of a jump of particle $i$ by $d$, **including jumps shared with a partner**, is exactly $a_i(A,d)\nu(dd)$ at every state. This includes the accepted displacement distribution, holding rate of the individual particle, and the associated energy-increment barrier for a marked isolated move. In a formal limit of low temperature even the input to the Arrhenius factor of each such mark stays fixed.

The measure $\pi(dA)k_{ij}(A,d,e)\nu(dd)\nu(de)$ is invariant under either move together with reversal of that move's displacement. Its Boltzmann factor is the least weight of the four corners. The proposal law is symmetric, the coordinate translation has Jacobian one and all eligibility tests are unchanged. This proves detailed balance for the simultaneous moves and for the subtracted single moves, hence for the whole dynamics. Consequently **every** stationary joint law of functions of the configuration and the original one-particle hazards is the same, including a barrier obtained by a fixed static procedure such as minimizing to an inherent structure and measuring its saddle heights. A waiting-time fit along a history need not be invariant.

Let $L_\rho$ be the continuous-time generator and $\mathcal E_\rho(f)=\langle f,-L_\rho f\rangle_\pi$. All operators are bounded at fixed $N$ because the total clock rate is $N$. Writing $\int_{ij}$ for integration against the invariant rectangle measure above, one has
$$
 \begin{split}
 \mathcal E_0(f)-\mathcal E_\rho(f)
 &=\frac{\rho}2\sum_{i<j}\int_{ij}
     [(f_B-f_A)^2+(f_C-f_A)^2-(f_D-f_A)^2]\\
 &=\frac{\rho}4\sum_{i<j}\int_{ij}
                   (f_A-f_B-f_C+f_D)^2 .                              \tag{2}
 \end{split}
$$
Indeed average the bracket over the four choices of starting corner. Each edge occurs twice and each diagonal occurs twice. The sum of four edge squares minus the sum of two diagonal squares equals the displayed mixed difference squared. Retaining the single-move rates gives the other side,
$$
                  (1-\rho)\mathcal E_0\le\mathcal E_\rho
                                     \le\mathcal E_0 .               \tag{3}
$$

For any nonzero centered observable $f\in L^2(\pi)$, write $C_\rho(t)=\langle f,e^{tL_\rho}f\rangle/\|f\|_2^2$ and $\tau_\rho=\int_0^\infty C_\rho(t)\,dt$, allowing infinity. These are equilibrium structural quantities for, e.g., a density mode, a local smoothed occupation, a stress component or a translation-invariant pair intensity. The spectral theorem and inversion of (3) after adding a strictly positive scalar give
$$
                       \tau_0\le\tau_\rho\le\tau_0/(1-\rho).           \tag{4}
$$
The proof is to let that scalar decrease to zero in the resolvents. It applies also to positive sums of equilibrium autocorrelations, such as a wave-number shell. In particular along **any** sequence of finite systems and inverse temperatures on which the times are finite, and for any $b\to\infty$ with $\log(1/(1-\rho))=o(b)$,
$$
              (\log\tau_\rho-\log\tau_0)/b\longrightarrow0 .
$$
This includes $b=\beta$ and all super-Arrhenius scales. At any fixed $\rho<1$ equation (4) also transfers divergence and exponent statements in system size. There is no perturbative expansion in $\rho$ here.

### Spectral weights and fixed thresholds

Write $F_\rho(z)$ for the normalized spectral mass of $-L_\rho$ on $[0,z]$ for $f$. If $0<z<w$ then
$$
 \sqrt{F_\rho(z)}\le\sqrt{F_0(w)}+\sqrt{z/[(1-\rho)w]},\quad
 \sqrt{F_0(z)}\le\sqrt{F_\rho(w)}+\sqrt{z/w}.                         \tag{5}
$$
To see the first, every unit vector in the low spectral subspace on the left has ordinary energy at most $z/(1-\rho)$ by (3), so its component above $w$ for the ordinary operator has norm at most the last term. Take its inner product with $f/\|f\|_2$ and then the supremum. Reverse the roles for the second inequality.

At $t=e^{bu}$, $C_\rho(t)$ is bounded below by $\exp(-e^{-b\delta}) F_\rho(e^{-b(u+\delta)})$ and above by $F_\rho(e^{-b(u-\delta)})+\exp(-e^{b\delta})$ for any $\delta>0$. Thus if the ordinary correlation at these log times has a limiting monotone curve, the modified one has the same limit at every continuity point by (5) and then $\delta\downarrow0$. The log first-crossing time of level $a\in(0,1)$ divided by $b$ therefore agrees whenever the limiting curve crosses $a$ strictly, with continuity points of strictly larger and strictly smaller value arbitrarily near on the respective sides. In particular this applies to $a=1/e$ under this condition. We do not infer an exponent for a threshold exactly on a flat segment. Equation (4) has no such qualification.


## 4. Changing strictly sequential causal facilitation

Consider two consecutive proposal ticks in equilibrium, and a tagged particle $j$. At the first tick call a single-particle move of $i\ne j$ a precursor if $|d|\ge a$ and $x_j$ is within distance $R$ of its midpoint. The criterion $I_{ij}(x,d)$ is symmetric under reversal of the move. A simultaneous move is excluded. The second-tick target is a move of $j$ of length at least $b$, whether or not it has a partner. Distances $a,b$ are fixed in advance within the proposal range. One can also demand that the first mark crosses a specified local interface, provided $I_{ij}$ remains symmetric.

Generate the factual first tick, and from the same *complete* initial state veto just the precursor if one occurs. Otherwise make the identical first update. At the second tick use a common Bernoulli variable of parameter $1/N$, a fresh common mark $u\sim\nu$ for $j$, and the same uniform acceptance coin. On success of the Bernoulli and acceptance, the target update occurs with displacement $u$. This disintegration of the one-tick law is exact by §3. Any partner or the remaining transition when $j$ stays still can be drawn according to its conditional law. The convention shares the receptor noise and is maximal for the two conditional Bernoulli decisions at each mark. It fixes a counterfactual coupling. There is no claim that the individual removed fraction is identifiable from unpaired marginals alone.

For indicator outcomes $Y,Y^-$ in the factual and vetoed copies, respectively, define
$$
 D=\Pr(Y=1),\quad R^+=\Pr(Y=1,Y^-=0),\quad
 R^-=\Pr(Y=0,Y^-=1),\qquad F^+=R^+/D .
$$
Thus $F^+$ is the fraction of target events removed by the veto. Report also the induced fraction relative to the same denominator and the net difference. The signed rate increase conditional on a given precursor and mark $u$ of sufficient length is $[a_j(x^i,u)-a_j(x,u)]/N$. It uses a copy with the same initial coordinates, particle attributes and static propensity.

Stationarity and exact intensity matching give, with $J_b=\mathbf1_{\{|u|\ge b\}}$,
$$
 D=\frac1N\int \pi(dx)\nu(du)\,J_b a_j(x,u).
$$
By averaging over the single jumps at the first tick,
$$
 R^+_\rho=\frac1{N^2}\sum_{i\ne j}
   \int \pi(dx)\nu(dd)\nu(du)\ I_{ij} J_b
       (a_i-\rho K_i)(x,d)
                  [a_j(x^i,u)-a_j(x,u)]_+ .                         \tag{6}
$$
For $R^-_\rho$ take the negative part instead. This gives a directly estimable conditional-expectation formula, even for rare events. Specifically, estimate $K_i$ by one independent local partner draw and mark, returning $n_i k_{i\ell}$ if there is a partner $\ell$, zero otherwise. The second-tick target mark must be independent of this auxiliary draw.

Exchange $(x,d)$ with $(x^i,-d)$ in (6). Reversibility of the single edges and symmetry of the cut give **$R^+_\rho=R^-_\rho$**. Rejecting exactly those edges preserves the equilibrium measure. Thus an unchanged unconditional rate is compatible with a positive fraction of individually triggered events. This distinction persists at nonzero lag. A common evolution after a symmetric veto still starts with the same marginal law on both arms.

In (6), $F^+_\rho$ decreases *linearly and strictly* in $\rho$ provided on a set of positive measure the two length and neighborhood tests hold, $a_j(x^i,u)>a_j(x,u)$ and $K_i(x,d)>0$. These conditions hold, for example, for the three-dimensional soft spheres used below. Place two particles a little inside their interaction range and well inside the selection ball, and all other particles outside the range of either endpoint or the trial marks. Place the remaining finitely many particles at distinct locations in an open remote region. All these configurations have positive Boltzmann density. Take $d$ almost radially away from $j$ and $u$ towards $i$, keeping both pair distances inside a region of strictly decreasing, strictly convex repulsion. The energy cost of $u$ strictly falls after $i$ retreats. The selection inequalities for the helper $j$ hold strictly for a neighborhood of small marks, so $K_i>0$. All assertions survive open perturbations. For the example below one may choose diameters close to one, initial separation close to $0.95$, and both mark lengths close to $0.09$ along a coordinate direction. For a finite-range interaction the expression is identically zero if even the closest possible pair endpoints throughout the two moves remain beyond its cutoff.

The strict difference concerns events at **different ticks**. The contribution to (6) from joint first moves is zero by definition. In addition, with $\rho>0$ nearby movement indicators have a positive simultaneous intensity, whereas ordinary dynamics has none. Equations (4) and (6) together exhibit an exact intervention that changes propagation while retaining the leading integrated relaxation barrier. It does not erase every causal pathway.


## 5. Beyond one-tick events

### Finite relaxation and a strict lagged effect

For the soft spheres below at fixed $N,\beta<\infty$ ordinary dynamics has a finite integrated time for every nonconstant bounded centered observable. Here is a minorization argument to make the application of (4) nonvacuous. Every compact subcube in the interior of the proposal cube has positive proposal density. In a prescribed order move each particle once to a point avoiding fixed small balls about all other current particles. Choose their exclusion radius so the total excluded volume is less than half of an interior proposal cube. Since pair energies are bounded below and bounded above away from collision, acceptance on this set is bounded below uniformly for this finite system. With uniformly positive probability this puts all particles in a compact set of separated configurations. From any configuration in that set there is a finite succession of strictly interior proposals to one given separated configuration. In dimension at least two, first move particles one at a time to distinct temporary sites avoiding the current and final sites, then one at a time to their destinations. Paths avoiding finitely many obstacles can be subdivided inside the proposal cube. All finitely many positions in this construction are separated. Using small open neighborhoods gives a uniform positive probability of following the construction from a neighborhood of the starting configuration to a neighborhood of the destination. A compact cover gives finitely many choices. The last neighborhood can be chosen uniformly small and one further sweep in prescribed order can draw from a common box of final positions with density bounded below. Extra moves near the destination can pad the lengths to one common integer. This gives minorization for a power of the one-tick kernel, hence exponential convergence for bounded observables at fixed parameters. Neither this proof nor (4) assumes a high-temperature mixing constant.

A strict difference in continuous-time correlations also follows. Let $K=(L_\rho-L_0)/\rho$ for $\rho>0$. By (2), $K$ is positive and annihilates every additive observable $f=\sum_i f_i(x_i)$ in $L^2(\pi)$. Taylor expansion of the bounded semigroups gives
$$
 \|f\|_2^2[C_\rho(t)-C_0(t)]
    =\frac{\rho\,t^3}{6}\langle L_0 f,K L_0 f\rangle+O(t^4).           \tag{7}
$$
All terms with $K$ at the left or right endpoint vanish. The coefficient is strictly positive whenever the ordinary drift $L_0 f$ has a nonzero mixed rectangle difference on a set of positive measure in (2).

For an explicit example take the centered occupation of a very small ball by a tagged particle $j$. Near a well-separated pair as in §4 put this ball just inside the proposal cube of $j$, near a displacement $0.085$ towards its neighbor $i$, with radius $0.001$ in units of mean diameter. Put the others far away. Move $i$ about $0.06$ away from $j$. The one-jump rate of entry of $j$ into the ball goes up strictly by strict convexity of the repulsion. Move $j$ instead about $0.06$ away from $i$. The ball is now out of its proposal cube with or without the change in $i$. The four current positions of $j$ are outside the ball. The drift therefore has a strictly nonzero mixed difference. These proposed displacements lie inside the cube of half-side $0.095$ and give an eligible rectangle for $R=1.45$. The same example works for the **untagged** number in the ball since the other particles cannot enter it in one step. Thus the change is also visible at strictly positive lag in a structural observable. By stationarity and translation invariance, the centered equilibrium covariance for a ball at any other fixed center is identical.

### Persistent events

For a longer path use the same definitions $D,R^+,R^-,F^+$ with any specified binary target and earlier precursor convention. Fix a cohort of possible precursors from initial coordinates before seeing any future marks. Feed two copies all the same attempted primary labels, displacement marks, auxiliary draws and coins. In the vetoed copy suppress identified excursions of that cohort during the initial time interval. Release it before the target interval. Take the displacement and the persistence condition relative to the start of each copy's target interval. The resulting estimand describes the *total* effect of that intervention, including indirect rearrangements. The event criterion, exposure window, shared noise and allowed compensating responses must be reported. For this history-dependent veto the cut need not be symmetric in a stationary edge measure. In particular $R^+=R^-$ is no longer a general identity. We measure both. The protocol and numerical evidence are given separately.


## 6. A stronger test with identical precursors and a strictly positive time lag

Equation (6) counts strictly earlier single moves. Their frequency changes when single moves are paired. To isolate **transmission conditional on identical precursor records** we now hold fixed the full law of the flagged first event, including the initial configuration. We also hold fixed the instantaneous target hazard. The subsequent time evolution alone causes the contrast below. The construction gives a signed fraction that can be measured without coupling the noise after the first tick.

Write $P_t^\rho=e^{t L_\rho}$ and fix an upper intervention strength $0<r<1$. Choose a receptor $j$ and a displacement mark $u$ in advance of an experiment. At the target tick use the disintegration in §4, with the $j$ mark set to $u$ if its Bernoulli trial of probability $1/N$ succeeds. Put
$$
            h(x)=a_j(x,u),\qquad 0\le h\le1 .
$$
The probability of the marked target at this tick is $h(x)/N$ in every dynamics. The planned $u$ may itself be sampled independently from $\nu$ before the experiment. Averaging over this mark restores the original tick. No realized target coin or later trajectory data enter the precursor definition.

For each unordered pair choose one primary index $i$ distinct from $j$, using a fixed rule when both differ from $j$. Denote the other index by $\ell$. Use the rectangle in (1), $B$ the move of $i$, $C$ that of $\ell$. Write $\nabla_i v=v_B-v_A$ and $\mathcal D v=v_A-v_B-v_C+v_D$ for a state function $v$. At an equilibrium first tick flag a subset of single $i$ jumps, with **auxiliary** displacement $e$ at $\ell$, using the measure
$$
        \frac{1-r}{2N}\,[-\mathcal D h]_+\,\pi(dA)
                 k_{i\ell}(A,d,e)\nu(dd)\nu(de) .                    \tag{8}
$$
Only $i$ actually moves on such a tick. This design compares how much the move of $i$ helps the target in the original surroundings and after a hypothetical neighbor move. In fact $-\mathcal D h=(h_B-h_A)-(h_D-h_C)$. It uses just the potential and four local rates at the decision time. If $\mathcal D h\ne0$, the proposed $i$ movement is nearby. Either $\ell=j$, or at least one endpoint of $i$ is within interaction range of $x_j$ or $x_j+u$. The midpoint distance to $j$ is bounded by the larger of $R$ and the maximum pair cutoff plus $3/2$ times the maximum proposal length.

The sum of (8) on any first mark is at most $(1-r)a_i\pi(dA)\nu(dd)/N$ since $|\mathcal D h|\le2$ and $K_i\le a_i$. These common single jumps are available under every $0\le\rho\le r$. In the algorithm, for example, reserve the portion of each accepted proposal whose uniform joint-decision coin exceeds $r$. On this portion, given a partner and mark, retain a flag with probability
$$
 \mathbf1_{\{i\ {\rm chosen\ as\ primary}\}}\,
       \frac{n_i k_{i\ell}}{a_i}\frac{[-\mathcal D h]_+}{2}.
$$
This uses one extra independent coin. It implements (8) and does not affect the actual dynamics. Equivalently one may choose a common indicator design and use a randomized veto. In particular the **same** fraction is flagged under every $\rho$, with identical joint law of state, moving site, mark and auxiliary variables.

Run the unmodified first tick in the factual arm and veto exactly the flagged move in the other. Run each for a fresh independent-clock interval of duration $t$ with the specified law $\rho$, then test the target. Let $Z_\rho(t)$ be the factual minus vetoed target probability divided by the factual one, equivalently the removed minus induced fractions. The factual denominator is $\langle h\rangle_\pi/N$ by stationarity. At fixed first record the conditional difference on a flag is $\nabla_i P_t^\rho h/N$. For any $v$,
$$
 \int_{i\ell}[-\mathcal D h]_+\,\nabla_i v
    =-\tfrac12\int_{i\ell}\mathcal D h\,\nabla_i v
    =\tfrac14\int_{i\ell}\mathcal D h\,\mathcal D v .                \tag{9}
$$
The first equality averages the two orientations of the primary edge. The second averages with reversal of the auxiliary edge. By polarization of (2), summing gives exactly
$$
 \begin{split}
 Z_\rho(t)&=\frac{1-r}{2N\langle h\rangle_\pi}
                    \langle h,K P_t^\rho h\rangle_\pi ,\\
 Z_\rho(0)&=\frac{1-r}{2N\langle h\rangle_\pi}\langle h,K h\rangle_\pi,\\
 Z'_\rho(0)-Z'_0(0)
          &=\frac{(1-r)\rho}{2N\langle h\rangle_\pi}
                                            \|K h\|_2^2 .            \tag{10}
 \end{split}
$$

For the stated atoms and a set of marks of positive probability these last two right sides are **strictly positive** when $\rho>0$. Place two particles of effective pair diameter close to one at separation $1.27$ on a coordinate line. Take $u$ of length $0.07$ toward the other particle. Choose the two rectangle moves of length $0.08$ each away from the other. All four eligibility inequalities are strict at $R=1.45$. Put the remaining particles in a remote open set as before. The trial jump encounters a positive energy cost only at corner $A$, since the potential vanishes for scaled distances at least $1.25$. Thus $h_A<1$ and $h_B=h_C=h_D=1$. The margins allow small changes of the coordinates and marks. Formula (2) yields $\langle h,K h\rangle>0$, hence $\|K h\|_2>0$. For arbitrary pair sizes with the same margins the same proof works with lengths scaled accordingly.

It follows that $Z_\rho(t)>Z_0(t)>0$ at all sufficiently short **positive** lags for each fixed $\rho>0$. The change of the signed fraction is independent of any future noise coupling. The lag can alternatively be fixed to exactly **one additional intervening proposal**. Substitute $I+L_\rho/N$ for $P_t^\rho$ in (10), and the difference in $Z$ is exactly the slope difference divided by $N$. In continuous time the difference is an entire function at finite parameters, so it is nonzero except possibly at isolated lags. This gives no uniform lower bound on its size for long lags. Averaging probabilities over a preselected population of marks preserves the positive contrasts if the examples have positive measure there. Additionally,
$$
       \|K h\|_2^2\ \ge\ 
       \frac{\langle h,K h\rangle^2}{\operatorname{Var}_\pi(h)}
$$
by Cauchy–Schwarz since $K1=0$. All conclusions in (3)–(5) still hold. Thus a change in causal transmission with matched precursor incidence and matched one-site jump intensities need not change the leading integrated relaxation barrier. The direction of the change for a particular fraction depends on the preassigned event protocol. The symmetric cut in §4 and the oriented flags in this section measure different effects.


## 7. One local rule for all lag scales

The following construction gives a **fixed** event protocol with no lower cutoff on the acceptance rate. The effect is strictly positive at **each finite lag**. It is strictly increased by pairing under an independent exponential waiting time of **any chosen mean**, including a prescribed structural time. The event uses a subset of actual finite-length jumps selected at the time of the jump. This weighted local test is distinct from the unweighted persistent-displacement test.

Suppose that the stationary ensemble and all rates are invariant under simultaneous spatial inversion. This holds for the periodic pair model. Fix receptor $j$, a coordinate axis, a threshold $b$ (for example $0.06$), and a radius $s$ (for example $1.30$). For the minimum-image vector $z_{ij}=x_i-x_j$ define
$$
   f(x)=\sum_{i\ne j}f_i(x),\qquad
   f_i(x)=\mathbf1_{\{|z_{ij}|<s\}}\operatorname{sgn}((z_{ij})_1).
$$
Assign zero at symmetric ties. The coordination imbalance $f$ is odd under inversion. A mixed difference for $\{i,j\}$ only sees the term $f_i$. All mixed differences avoiding $j$ vanish. In particular $|\mathcal D f|\le4$, independently of particle count.

Use $K_b$ given by the positive form (2) per unit $\rho$, restricted to pairs incident to $j$ and to auxiliary marks $e$ of $j$ with $|e|\ge b$. Thus $0\le K_b\le K$, and with $i$ as primary in each pair,
$$
 \begin{split}
 v(x)&=K_b f(x)=
       \sum_{i\ne j}\int_{|e|\ge b} k_{ij}(x,d,e)
                        \mathcal D f_i(x,d,e)\,\nu(dd)\nu(de),\\
 m(x)&=\int_{|e|\ge b}a_j(x,e)\,\nu(de).
 \end{split}                                                        \tag{11}
$$
The two edge reversals prove the expression for $v$ by testing against an arbitrary function. The rate budget at $j$ gives $|v|\le4m$. Here $m$ is even and $v$ odd. Also $v\ne0$ in the particle model. Put $i$ at displacement $1.27$ along the first axis from $j$ and use the two $0.08$ outward marks of §6 for this pair. Then $f_i$ takes values $1,0,0,0$ and the mixed difference is one throughout an open set of eligible rectangles of positive weight. This proves $\langle f,K_b f\rangle>0$. The whole construction only requires a nonzero mixed difference on such a set.

Flag first single moves using the common reserve as in (8), now with density
$$
      \frac{1-r}{4N}\,\mathbf1_{\{|e|\ge b\}}[-\mathcal D f_i]_+
                      \pi(dA)k_{ij}(A,d,e)\nu(dd)\nu(de).
$$
Use $i\ne j$ as primary and $j$ as the sole possible auxiliary. This fits the reserve by $|\mathcal D f_i|\le4$. The actual move is by the neighbor, never the receptor. At the target tick count a displacement of $j$ of length at least $b$ with conditional probability
$$
             \frac{h(x)}{m(x)},\qquad h(x)=\tfrac12 m(x)+\tfrac18 v(x).
$$
At zero rate count nothing. The probability lies in $[0,1]$, and is identical for all strengths at a given pre-jump state. It can be implemented **without any integration**. Given an actual qualifying jump of $j$ with mark $e$, choose an auxiliary $i$ and $d$ as in step 1 of §2 starting from $j$, independently of the original update. Count the jump with probability
$$
      \frac12+\frac18\,\frac{n_j k_{ij}(x,d,e)}{a_j(x,e)}
                                        \mathcal D f_i(x,d,e).
$$
The added term is zero if no neighbor can be drawn. It lies between $-1/2$ and $1/2$. Integrating over the jump and these extra random marks gives exactly $h(x)/N$ per tick. This realizes the same conditional probability averaged over qualifying displacement marks. The selected events have exactly half the unconditional stationary rate of qualifying jumps. No lower bound on that rate, or future state information, is needed.

The factual minus vetoed fraction for this rule is
$$
 Z_\rho(t)=\frac{1-r}{4N\langle h\rangle_\pi}
             \langle v,P_t^\rho h\rangle_\pi
          =\frac{1-r}{16N\langle m\rangle_\pi}
             \langle v,P_t^\rho v\rangle_\pi .                        \tag{12}
$$
The first equality follows from (9). The second uses $\langle v\rangle=0$ and $\langle v,P_t^\rho m\rangle=0$ by inversion symmetry. In particular the fractional excess is strictly positive and decreases with deterministic lag. Normalized by its value at zero it **is** the autocorrelation of the fixed local observable $v$. It inherits the integral comparison (4) and the crossing results (5). The derivative at zero increases strictly with $\rho$, since $\langle v,Kv\rangle=0$ would imply $K_b v=0$ and then $\|v\|^2=\langle f,K_bv\rangle=0$.

For every $a>0$, put $G_\rho=(aI-L_\rho)^{-1}$. If the interval has the exponential distribution of mean $1/a$, the effect averaged over this interval is strictly increasing in $\rho$, since
$$
 \frac{d}{d\rho}\int_0^\infty a e^{-at}Z_\rho(t)\,dt
  =\frac{(1-r)a}{16N\langle m\rangle_\pi}
                         \|K^{1/2}G_\rho v\|_2^2>0 .                 \tag{13}
$$
Indeed a vanishing norm implies $K_bG_\rho v=0$, contradicting $\langle v,G_\rho v\rangle=\langle f,K_b G_\rho v\rangle>0$. All flag and target rules are independent of $a$ and $\rho$. In particular the same conclusion holds at an exponential duration with mean equal to the ordinary equilibrium relaxation time whenever that time is finite and positive. The instant at the end of an exponential interval need not be typical of a narrow deterministic window. The difference is not claimed to be large uniformly in $N$, temperature or lag. We do not assert a pointwise ordering between different semigroups at every deterministic lag.
