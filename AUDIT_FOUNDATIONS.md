# Independent audit of the particle propagation comparison

Read 2026-12-19 13:37 UTC. [Proof](PROOF.md), SHA-256
`af9328f9daa7a54da7efa6cc4799631d8faf90361bca8f31c77c24f21f4b0371`, and [problem](problem.json).

**Verdict.** I found no blocking defect in §§3–4 or §6. The experiment addresses the constructive counterfactual question and gives a negative case for a change of the leading relaxation barrier in the specified atomistic stochastic dynamics. It cannot support a universal statement about other stationary-barrier-preserving interventions, Newtonian dynamics, or all glass formers.

**Additional result.** The [unthinned target](#unthinned-target-fixed-rule-and-full-intervention-for-every-exponential-lag-scale) section at the end gives the cleanest exact extension. One fixed geometric target and precursor work for every exponential lag scale. The last paragraph there checks the suggested odd observable. Earlier extensions are alternative designs with different criteria.

## Direct checks

* At eligible rectangles both endpoint tests hold, so moving either partner does not change its membership in the other count. Reversing the displacement leaves the midpoint fixed. The minimum over the four Boltzmann weights is symmetric. Thus the rectangle measure is invariant under either reversal, even though the selection count can vary at other configurations. For an unordered pair the two primary choices contribute $\rho k/2$ each. The integrated simultaneous contribution restores the entire $\rho K_i$ withdrawn from the single edges for every mark of $i$.
* For real $f$ the four-corner average of the bracket in (2) is half the square of $f_A-f_B-f_C+f_D$. With complex-valued density modes, take absolute squares and Hermitian polarization. Total rates are bounded by $N$. Resolvent order after adding $\epsilon I$ needs no spectral gap or operator commutation. Monotone scalar spectral integration as $\epsilon\downarrow0$ allows infinite correlation integrals. For (5), the norm of a vector's high-energy component is bounded by the square root of its energy divided by the spectral cutoff. Applying this in both directions and leaving a fixed logarithmic buffer before sending it to zero proves the strict-crossing assertion under $\log(1/(1-\rho))=o(b)$. No pointwise semigroup order follows or is needed.
* The one-step receptor intensity is $a_j(x,u)\nu(du)/N$ in the proposal chain, including jumps where $j$ is a partner. A Bernoulli of parameter $1/N$ followed by the mark and acceptance trial disintegrates that law exactly. Draw the rest of the accepted move conditional on the mark, and on the complementary event use the law conditional on no receptor jump. This coupling maximizes agreement of the two acceptances given the common receptor mark, without a claim of unique identification from unpaired data. The two factors $1/N$ in (6) come from the primary precursor tick and the receptor trial respectively. Exchange of endpoints turns the positive part into the negative part by reversibility of the single measure. The symmetric cut therefore gives equal removed and induced masses, while strict positive support of the integrand with $K_i>0$ gives a strictly decreasing removed fraction at fixed denominator.
* In the §5 minorization the energy differences in one accepted update involve only the moved site. This is why the acceptance lower bound after excluding sufficiently small balls does not need an initial bound on all pair energies. Finite covers of separated configurations suffice after the first sweep. In the third-order expansion, the only surviving word containing the positive operator $K$ is $L_0 K L_0$. Additive observables are annihilated by $K$, but need not have additive drifts.
* The common reserved slice in §6 has rate $(1-r)a_i/(Nn_i)$ for the specified helper and mark. Multiplication by the two thinning factors gives exactly (8). Use the same auxiliary experiment also at $\rho=0$. The mixed difference $D=\mathcal D h$ changes sign under either reversal. Primary reversal turns the oriented weight into $-D/2$ multiplying the primary increment. Auxiliary reversal turns the averaged product $D\nabla_i v$ into $-D\mathcal D v/2$. Thus the sign and the factor $1/4$ in (9) agree with (2). One extra $1/N$ for the receptor trial cancels in the ratio to its factual denominator. Differentiating the bounded semigroups at zero gives $\rho\langle h,K^2 h\rangle=\rho\|K h\|^2$. At separation $1.27$ and effective diameter one the trial distances at the four corners are $1.20,1.28,1.28,1.36$, and the extremal midpoint distance is $1.39<1.45$. This proves strictness for positive inverse temperature on an open set. The normalizations apply when the target denominator is positive.

## Scope

The change preserves the isolated-move barrier field, all its joint statistics under equilibrium and even the marked per-particle instantaneous jump rates. It changes the joint incidence of moves. Therefore the energetic cost of an actual simultaneous displacement and path-conditioned waiting times are not among the invariant quantities. The one-tick and fixed-positive-lag tests need no inference from the large-time numerical data. The result does not guarantee a nonvanishing size of either fraction in the thermodynamic limit. The permanent conclusion on the logarithmic relaxation scale is stronger than the short-lag strictness in this respect. At singular collision configurations the statewise formulas should be read on the finite-energy support. The continuous displacement cube in the experiment has no atoms at zero. With an abstract law that includes zero marks, count zero displacements as null moves when speaking of physical jump rates.


## Additional consequence for prescribed random lag scales

There is a variant giving a monotone transmission contrast at long as well as short random lags. This is an extension, independent of the checks above. It uses a different, tagged intervention. Retain the pairing rule only on eligible unordered pairs containing the fixed receptor $j$. Keep exactly the original denominator in (1), setting $k_{i\ell}$ to zero off these pairs. All of §§2–3 still apply, since the restriction is reversal invariant. In what follows $K\ge0$ denotes this restricted operator. All flagged precursors are nearby, regardless of their thinning criterion.

Fix a target mark and $h$ as in §6. Choose a rate $a>0$ in advance and put
$$
 R_\rho=(aI-L_\rho)^{-1},\qquad g=aR_0 h .
$$
This $g$ is in $[0,1]$, the expected target acceptance after an independent exponential lag of rate $a$ in the ordinary process. Use $[-\mathcal D g]_+$ in (8) instead of $[-\mathcal D h]_+$. This design may use the full initial configuration. It need not be a local function of it. It depends only on predictions under the fixed ordinary process and the chosen rate, never on subsequent factual outcomes or the intervention strength. If desired it can be implemented from independent auxiliary trial runs at decision time by drawing a binary target in each of the four corners and replacing $[-\mathcal D g]_+$ with the positive part of the negative mixed difference of those four binary observations. This last design is different, but gives the same signed contrast. The difference between the two oriented mean thinning weights is exactly $-\mathcal D g$ by exchange symmetry of the auxiliary runs.

Observe the target at an independent exponential lag of rate $a$ under the actual dynamics. For the signed fraction $Z_{\rho,a}$, the proof of (9) gives
$$
 Z_{\rho,a}=c\langle g,K a R_\rho h\rangle,\qquad
 Z_{\rho,a}-Z_{0,a}=c\rho\langle Kg,R_\rho Kg\rangle,
 \qquad c=\frac{1-r}{2N\langle h\rangle_\pi}.
$$
Here $aR_\rho h=g+\rho R_\rho Kg$. In fact
$$
 Z_{\rho,a}=c\left\langle K^{1/2}g,\,
      (I-\rho K^{1/2}R_0K^{1/2})^{-1} K^{1/2}g\right\rangle .
$$
The middle contraction before multiplication by $\rho$ has norm at most one since $0\le K\le-L_0$. Hence
$$
       0\le Z_{0,a}\le Z_{\rho,a}\le Z_{0,a}/(1-\rho)
$$
and the signed fraction is increasing and convex in $\rho$. It increases strictly whenever $Kg\ne0$. Since $aR_0 h\to h$ in norm at large $a$ and the §6 rectangle involving $j$ still gives $Kh\ne0$, the analytic function $a\mapsto\|K aR_0 h\|^2$ can vanish only at isolated positive rates. This argument requires no pole-free extension through zero.

In particular one may prescribe **any** positive time scale $T$ and choose the planned rate with a density on $[1/T,2/T]$, using its corresponding precursor criterion. The signed rate contrast averaged over this plan is strictly positive and strictly increasing in $\rho$ at every finite parameter value admitting the §6 example. A positive-measure set of planned target marks suffices when their probabilities are averaged. This provides no uniform lower bound as $T$ grows. The lag is random and the criterion is specified for that lag law. The full untagged intervention of the main proof and its deterministic short-lag result are distinct.

### Removing the exceptional rates by one fixed local target gate

For the specified soft-sphere process one can get strict increase at **every** finite positive exponential lag rate, without drawing a random scale. Keep the restricted pairing intervention involving $j$ as above. In a coordinate chart about a point $o$ fix a position gate $H$ which near $o$ is a half-space through $o$. Require the receptor to be in $H$ immediately before its target trial. Thus
$$
              h(x)=\mathbf1_H(x_j)a_j(x,u).
$$
Fix any nonzero strictly interior $u$ of length near $0.07$. The two-arm denominator is the positive factual target probability as before. All the preceding calculations apply to this new $h$. We show $Kg\ne0$ for **every** $a>0$ at positive finite inverse temperature.

Suppose the contrary. Use the representative $0\le g\le1$ from the probabilistic resolvent. Put $V=B_{0.01}(o)$, $W=B_{1.4}(o)$, $W'=B_{1.2}(o)$. These balls fit unambiguously for the stated boxes. Write $x=(z,y)$ with $z=x_j$, $y$ the other positions. Every mixed difference of $g$ in (2) for pairs $j,i$ vanishes almost everywhere on eligible rectangles. The Boltzmann and proposal densities and the rectangle weight are positive off coincidence null sets for the small interior marks here. For $z,z'\in V$ and positions of $i$ anywhere in $W$ differing by a sufficiently small displacement in the proposal cube, all eligibility inequalities are strict. It follows that
$$
                    g(z,y)=G(z)+F(y)
        \quad\text{a.e. on } V\times W^{N-1}.                       \tag{11}
$$
Indeed for a.e. $z,z'$ the difference $g(z,y)-g(z',y)$ is unchanged a.e. by changing any one coordinate of $y$ within a small ball in $W$. A countable cover by overlapping such balls and connectedness of $W$ give constancy in that coordinate, and integrating successively gives constancy in all coordinates. Fix a typical $z'$ and integrate over the product set to obtain bounded measurable representatives $G,F$.

For $y\in(W')^{N-1}$, any allowed displacement of a nonreceptor site stays inside $W$, since $\sqrt3\,0.095<0.2$. For almost every such $y$ with all particles distinct and away from $o$, consider the equation $(aI-L_0)g=ah$ as a function of $z$ in a small neighborhood of $o$. The sum $L_{-j}g$ from all nonreceptor moves has a continuous version there. Indeed (11) cancels $G$ in its increments, and dominated convergence in the mark gives continuity of the remaining rates against the bounded increments of $F$. The gain part of the receptor move
$$
           \int g(z+v,y)a_j((z,y),v)\,\nu(dv)
$$
also has a continuous version there, by changing the integration variable to the new receptor position, using translation continuity of the proposal density in $L^1$ and continuity of the acceptance away from collisions. All these statements concern versions equal almost everywhere, which suffices by Fubini. The total receptor rate $\lambda_j(z,y)=\int a_j((z,y),v)\nu(dv)$ is continuous there. Thus $(a+\lambda_j(z,y))G(z)$ differs from $ah(z,y)$ by a continuous function of $z$. The essential one-sided limits of $G$ at $o$ exist. Their jump $c_*$ from outside to inside $H$ is independent of $y$, giving
$$
                 (a+\lambda_j(o,y))c_*
                        =a\,a_j((o,y),u).                           \tag{12}
$$
At any two typical $y$ the versions for $G$ on each open half-ball agree almost everywhere and have the same limiting value, which justifies the common $c_*$. Equation (12) extends by continuity to every separated $y$ in the indicated open set with no particle at $o$ or $o+u$.

Invert all other positions through $o$. The left side is unchanged by this inversion because the interactions are radial and the displacement law symmetric. The right side need not be. Place one particle just beyond $o+u$ in the direction of $u$, and all others at distinct points of the perpendicular plane through $o$ at radii between $0.9$ and $1.1$. A trial move by $u$ has arbitrarily large positive cost as the first particle approaches $o+u$, since the repulsion diverges there and the other changes are bounded for fixed $N$. After inversion all receptor distances increase, giving acceptance one for the monotone repulsion. This contradicts (12). A weaker sufficient condition for this last step would be bounded cost after inversion, since that gives a strictly positive acceptance independent of the close approach on the other arm.

Consequently the exponential-lag contrast is positive and strictly increasing at any specified mean duration $1/a$ with this fixed target gate and the corresponding planned flag rule. The argument also works when averaging over a fixed narrow neighborhood of these target marks. The extra gate is a condition on the state before the target trial. This is a different experiment from requiring a bare jump of a prescribed size. It does not imply strict monotonicity of the effect at every deterministic lag or a contrast bounded below uniformly in volume or temperature.

## Simpler extension for the original intervention at any chosen mean lag

There is also a direct resolvent construction that uses the **original unrestricted pairing dynamics** in the proof for all particles. It gives a preassigned local target criterion adapted to the chosen mean lag. It does not require the preceding gated-target argument.

Fix two distinct tagged particles $i,j$ and let $f(x)=\mathbf1_{\{d(x_i,x_j)<1.30\}}$. Then $\|L_0 f\|_\infty\le2$, since only two primaries can change it. Only the mixed rectangle for $\{i,j\}$ can contribute to $Kf$, where $K=(L_\rho-L_0)/\rho$ uses **all** pairs as in §5. The example at separation $1.27$ with both displacements $0.08$ away has values $1,0,0,0$. Thus $\langle f,K f\rangle>0$ at finite parameters. Use exactly the precursor rule (8) with $f$ in place of $h$, orienting $i$ as the primary and $j$ as the helper. No other pair is flagged because all other mixed differences vanish. This common precursor rule uses only local instantaneous structure, and it is independent of the lag and of $\rho$.

Select a positive displacement threshold $b$ below the proposal range, e.g. $0.05$. The ordinary rate
$$
                   m_j(x)=\int_{|u|\ge b}a_j(x,u)\nu(du)
$$
has a uniform positive lower bound $m_*$ at fixed $N$ and finite temperature for these soft spheres. Indeed take a compact subcube of positive proposal mass strictly inside the allowed mark range and outside the threshold. Remove balls of radius $\delta$ about every other particle in the new receptor position variable. Choose $\delta>0$ so that even their sum of volumes is less than half this cube. On the remainder each changed pair energy has a finite uniform upper bound after the move and a finite uniform lower bound before the move. This supplies $m_*>0$ depending on the fixed system and temperature. No uniform size claim is needed.

Given **any** rate $a>0$, put
$$
     h_a=\frac{m_*}{2}+\frac{m_*}{4(a+2)}(aI-L_0)f.
$$
The bounds $m_*/4\le h_a\le3m_*/4$ hold. This is a local static criterion, since $L_0 f$ is computed by the single-particle acceptance integrals for $i,j$. If the pair is farther apart than $1.30$ plus the largest displacement, both $f$ and $L_0f$ vanish. Otherwise all needed neighbors are at bounded range of $j$. Count a target jump of $j$ of length at least $b$ with probability $h_a(x)/m_j(x)$ on the pre-jump state. This criterion is common to both arms and every intervention strength. It counts actual displacements. A deterministic alternative is to keep only marks in a lower quantile of their first Cartesian coordinate under the measure $\mathbf1_{|u|\ge b}a_j(x,u)\nu(du)$, with the quantile chosen for mass $h_a(x)$. This measure is nonatomic in that coordinate. In either implementation the one-tick target probability is $h_a(x)/N$. The target is deliberately weighted by local propensity, unlike the unweighted test in §4.

Run the factual and vetoed copies to an independent exponential lag of mean $1/a$, then apply this target. Write $R_\rho=(aI-L_\rho)^{-1}$ and $c_a=(1-r)/(2N\langle h_a\rangle_\pi)$. The same calculation as (9) gives the signed fraction
$$
 \begin{split}
  Z_{\rho,a}
    &=c_a\langle f,K aR_\rho h_a\rangle\\
    &=c_a\frac{m_*a}{4(a+2)}
        \left(\langle f,K f\rangle+\rho\langle Kf,R_\rho Kf\rangle\right).
 \end{split}
$$
Here $R_\rho(aI-L_0)=I+\rho R_\rho K$ and $K1=0$. Thus $Z_{\rho,a}>Z_{0,a}>0$ at **every** prescribed positive mean duration and $\rho>0$. It is strictly increasing and convex in $\rho$ by the same positive resolvent expansion as above. One can alternatively use $f$ replaced by a smooth function of the separation taking value one at $1.27$ and zero on $[1.35,\infty)$, still bounded between zero and one. This keeps the nonzero mixed rectangle.

The model, displacement lengths, precursor prescription and intervention itself can stay fixed across the family of lag experiments. The *target weight* changes with $a$. This exact positive result makes no claim about unweighted events at all deterministic lags, an effect bounded below in a limit, or a new absolute barrier estimate.

## Stronger fixed-target variant, recommended if using just one extension

A simpler choice removes **all** dependence of the event rule on the lag. Use the same unrestricted pairing intervention, distance indicator $f$, fixed first flag with $[-\mathcal D f]_+$, positive displacement threshold $b$ and lower bound $m_*$ from the preceding section. Put
$$
                  v=K f,\qquad h_*=\frac{m_*}{2}+\frac{m_*}{8}v.
$$
This does not need any prediction of future states. By the explicit generator difference, or by the same two reversals in (2),
$$
       v(x)=\int k_{ij}(x,d,e)\,
                  (f_A-f_B-f_C+f_D)\,\nu(dd)\nu(de).
$$
No other pair contributes. Thus $v$ is local with $|v|\le2$ by $K_i\le1$, has zero equilibrium mean, and is nonzero since $\langle f,K f\rangle>0$. In particular $h_*\in[m_*/4,3m_*/4]$. Use the same actual receptor jump thinning as above with probability $h_*/m_j$, or the same deterministic mark quantile. This is now one fixed target at every lag and strength. The factual probability is $m_*/(2N)$, and (9) gives at every deterministic lag
$$
       Z_\rho(t)=\frac{1-r}{8N}\langle v,e^{tL_\rho}v\rangle .
$$
This is **strictly positive** at all finite lags, even for the ordinary dynamics. The zero-lag value is identical at all strengths. Normalizing by it gives exactly the equilibrium autocorrelation of one fixed, centered local observable. In particular the integrated time comparison (4) holds also for this causal response. Since $K\ge0$ and $v=Kf\ne0$, the initial derivative strictly increases with $\rho$.

Moreover, with $R_\rho=(aI-L_\rho)^{-1}$ and any $a>0$,
$$
 \frac{d}{d\rho}\int_0^\infty e^{-at} Z_\rho(t)\,dt
         =\frac{1-r}{8N}\|K^{1/2}R_\rho v\|_2^2>0 .
$$
Indeed if the norm vanished then $\langle v,R_\rho v\rangle=\langle K^{1/2}f,K^{1/2}R_\rho v\rangle=0$, contradicting positivity of the resolvent on nonzero vectors. Hence at **every** preselected exponential lag scale, the signed causal fraction is strictly increasing in the intensity of the intervention. This holds with the very same precursor, target and full dynamics, without assuming pointwise semigroup order between two generators. Multiplying by $a$ converts the integral to the mean under a normalized exponential lag law. The criterion is a designed subset of real local jumps, with the same local rule on both arms. The mean fraction need not have a positive lower bound in volume or inverse temperature.

## Unthinned target, fixed rule and full intervention for **every** exponential lag scale

This is an alternative to the weighted constructions above. There is no thinning, no rate evaluation, and no auxiliary mark at the target. The precursor uses only the standard common slice of the primary decision. The pair is isolated within a prescribed local guard. The effect includes a genuine change of the receptor's acceptance due to its pair interaction.

Choose a tagged pair $i,j$ of effective diameter near one, a fixed origin $o$ in the periodic box and a unit axis $n$. Write $z=x_j-o$, $w=x_i-o$ in the local chart and $r=w-z$. Choose the following symmetric geometric gate:
* $|z|<0.15$, $0.70<|r|<1.05$.
* All other particles are farther than $1.20+r_{\rm cut}$ from $o$, where $r_{\rm cut}$ bounds the interaction range of the two tags with any third particle. Take a box with a nonempty open exterior to that ball. The exterior can be arbitrarily crowded at finite $N$ in the soft-sphere model.
* The receptor mark $u$ has $0.06<|u|<0.08$ and $0.70<|r-u|<1.05$.

At the target tick count **every** actual displacement $u$ of $j$ passing the gate with $(n\times z)\cdot u>0$, including joint moves. The vector $r-u$ uses the *pre-jump* position of $i$ as reference, also when $i$ moves jointly. These are tests on the marked jump, the initial state of the tick and fixed geometry. Let $h_+(x)$ be its rate, $h_-(x)$ the rate with the orientation reversed, and $v=h_+-h_-$. The per-tick target probability is $h_+/N$. The unconditioned mean $\bar h=\langle h_+\rangle_\pi$ is strictly positive.

At the first tick use the same position and isolation gates. Flag a single accepted primary move $d$ of particle $i$ on the common reserved slice of probability $1-r_0$ in §6, where $r_0<1$ bounds all intervention strengths. Require $0.06<|d|<0.08$, $0.70<|r+d|<1.05$ and $(n\times z)\cdot d>0$. No other selection is necessary. The reserved slice can be recorded also when pairing is off. As $j$ stays fixed, the geometric tests are symmetric under reversal apart from the orientation. Isolation gives the identity
$$
                   a_i(x,d)=a_j(x,-d)
$$
for these edges, since the two energy increments are identical. The outgoing intensity on this orientation before the constant reserve factor is $h_-$. Reversal of the primary edge and detailed balance give the incoming intensity $h_+$ relative to $\pi$. Thus vetoing these moves gives
$$
        Z_\rho(t)=\frac{1-r_0}{N\bar h}\langle v,P_t^\rho h_+\rangle_\pi
               =\frac{1-r_0}{2N\bar h}\langle v,P_t^\rho v\rangle_\pi. \tag{12}
$$
For the last equality choose $n$ along the third Cartesian axis and reflect the first coordinate of **all** particles about $o$. Both dynamics and the equilibrium measure are invariant. The two orientations are exchanged. In particular $v$ is odd and $h_++h_-$ is even under this symmetry.

The function $v$ is nonzero. For instance $z=(0.10,0,0)$, $r=(0,0.90,0)$ put both radius tests strictly inside their ranges for all admissible marks. Reflecting a positive-second-component displacement across its second coordinate makes the final frozen-neighbor separation larger. The acceptance cannot decrease and increases strictly on an open set by monotone repulsion at positive inverse temperature. This difference persists on an open set of states. No calculation with the hypothetical activated pair is needed at the target.

**Strict monotonicity at all rates.** We claim $v\perp\ker K$ for the unrestricted $K$ of (2). Let $G\in\ker K$ and freeze all other positions satisfying the guard, outside a null set. On $V\times W=B_{0.15}(o)\times B_{1.20}(o)$ one has
$$
                   G(z,w)=G_1(z)+G_2(w)\quad\text{a.e.}              \tag{13}
$$
Indeed every sufficiently small rectangular change of these two coordinates is eligible because $0.15+1.20<1.45$. The measure in (2) has strictly positive density there off coincidence null sets. Thus the mixed difference vanishes almost everywhere on such rectangles. For a.e. nearby $z,z'$ the difference $G(z,w)-G(z',w)$ is constant in $w$ almost everywhere in each small ball, hence on $W$ by a countable chain of overlapping balls. Applying the same connectivity argument in $z$ gives (13). One may justify the second step by Fubini on $w,w'$ and constancy of the difference in $z$. No smoothness is needed.

On the support of $v$, the conditional equilibrium weight in $z,w$ is a constant times the radial two-particle Boltzmann weight. For fixed $z$ integrate $v$ over $w$ against this weight. The integral is zero by inversion of the $i$ edge, as in the incoming and outgoing calculation. Equivalently reflect $w,u$ in any plane through $o$ containing $n$ and $z$. For fixed $w$ the integral over $z$ is also zero, by reflecting $z,u$ in a plane containing $n,w$. These reflections preserve the mark density because the spherical shell is entirely inside the uniform proposal cube. They preserve the gates and radial energy while reversing the triple product. The guard makes it unnecessary to reflect the frozen other particles. For integrability, on the fixed separation annulus the weight is bounded above and below by positive constants at fixed parameters. The additive pieces in (13) are integrable on the two balls, by taking a slice at almost any fixed $w$ outside $\overline V$ for $G_1$ and covering $W$ with a finite collection of regions avoiding one of two distinct typical fixed $z$ for $G_2$. Thus (13) implies orthogonality.

For $a>0$, write $R_\rho=(aI-L_\rho)^{-1}$. Now
$$
        \partial_\rho\langle v,R_\rho v\rangle
                    =\|K^{1/2}R_\rho v\|^2>0.
$$
Otherwise $R_\rho v$ belongs to $\ker K$ and hence is orthogonal to $v$, contradicting positivity of the resolvent. Equation (12) therefore gives strict increase of the signed causal fraction at **every** independent exponential lag of any prescribed mean, with exactly the same local precursor and target tests. It also gives strict positivity at every deterministic finite lag and the integrated time comparison (4) after dividing by the common zero-lag value. It makes no pointwise ordering assertion between two distinct dynamics for all deterministic lags. The calibrated sector is rare in a dense system. The proof does not assert a macroscopic minimum effect size.

The artificial reserve at the precursor can also be removed if the intervention pairs only small marks. Replace $k_{i\ell}$ for every pair by $k_{i\ell}\mathbf1_{\{|d|<0.04,\ |e|<0.04\}}$. This symmetric restriction preserves (1)–(5) and still allows all small rectangles used in (13). Every accepted primary precursor in the indicated shell is now a true single jump with no thinning at any strength. Count **all** of them. Replace $1-r_0$ in (12) by one and use the restricted $K$ in the argument. Both target and precursor are then precisely specified classes of actual single jumps. Only the motion between the two observations changes their causal contrast.

The proposed odd-$f$ variant of the weighted construction is valid as well. If $f=\sum_{i\ne j}\operatorname{sign}((x_i-x_j)_1)\mathbf1_{r_{ij}<1.30}$, then only pairs containing $j$ contribute mixed differences, each bounded by four. The restriction $|u|\ge b$ on the receptor mark gives $0\le K_b\le K$, and $|K_b f|\le4m_j$. Global inversion exchanges the sign of $K_b f$ while fixing $m_j$, so the target $m_j/2+K_b f/8$ retains only the odd term in the signed contrast. With $[-\mathcal Df]_+/4$ on the common slice the resulting prefactor of $\langle K_b f,P_t^\rho K_b f\rangle$ is $(1-r_0)/(16N\langle m_j\rangle)$. Strict increase of its Laplace integral follows from $\ker K\subset\ker K_b$ and nonzero mixed difference on the separation example, provided the threshold admits those marks. Minimum-image tie planes can be ignored as null sets.

I checked the expanded implementation in §7 at 13:45 UTC. Conditional on the actual $j$ mark its auxiliary sampling probability can differ from $h/m$, but the stated equality upon averaging those marks is sufficient for (12). Also, for the weighted test, $D=\langle f,K_b f\rangle>0$ and $I_\rho(a)=\langle v,G_\rho v\rangle$ satisfy
$$
 I_\rho(a)^2\le D\langle G_\rho v,K_b G_\rho v\rangle
       \le D\,\partial_\rho I_\rho(a)\le D I_\rho(a)/(1-\rho).
$$
The last step uses $-L_\rho\ge(1-\rho)K$. Hence $I_\rho(0)=\lim_{a\downarrow0}I_\rho(a)$ exists and is bounded by $D/(1-\rho)$ even without a gap. Integrating the first derivative bound gives $I_{\rho_2}(0)-I_{\rho_1}(0)\ge(\rho_2-\rho_1)I_{\rho_1}(0)^2/D>0$. This is strict growth also for the total area under the weighted signed-fraction curve.
