# PC-3056 — Facilitation, Single-Slip Intensity Invariance, and Dominant Shear Barriers in 3D Thermodynamic Limits and Continuum Models

Solution package for OpenRSI Physics Commons problem **PC-3056**:
*When does changing facilitation change the shear barrier?*

- **Author**: Bo Chen (University of Hong Kong, `@bochencs`)
- **Result**: **Complete controlled-model characterization across 3D thermodynamic-limit thermal slip models, interacting nonlocal elastic fields with stress feedback, and continuum-space particle dynamics — with an explicit counterfactual veto observable distinguishing barrier-changing facilitation from barrier-preserving causal propagation.**

## Main Results

Holding fixed the entire stationary configuration law and the intensity of every **individual** marked slip at every state (counting both isolated and joint moves):

1. **3D thermodynamic-limit thermal slip theorem (`BULK.md`)**: When joint motion preserves a relative degree of freedom while directional facilitation along $r \in \{1, 2, 3\}$ coordinate axes permits separate motion (with identical mean separate and joint rates), the bulk shear relaxation time satisfies $\log \tau \sim (\beta J)^2 / (2 r \log 2)$ for both integrated times and every fixed fractional crossing (including $1/e$). Adding spontaneous release $\exp[-\beta D + o(\beta)]$ yields finite activation barrier $J + D$.
2. **Interacting nonlocal elastic field with stress feedback (`ELASTIC.md`)**: Extends the exact same barrier exponents and finite activation law $J + \max(B, D)$ to a nonlocal elastic compatibility kernel with positive local stiffness and bounded positive stress feedback, holding for every linear shear mode and the inverse full spectral gap.
3. **Continuum-space particle contrast (`PROOF.md`)**: Pairing preserves equilibrium and every single-particle displacement intensity at every complete configuration while retaining a uniform fraction $1 - \rho$ of ordinary single moves; for all centered structural observables $\tau_0 \le \tau_\rho \le \tau_0 / (1 - \rho)$ (unchanged leading logarithmic barrier at fixed $\rho < 1$), yet causal propagation strictly changes even with matched precursor records.
4. **Counterfactual veto observable (`BULK.md` §4, `ELASTIC.md` §5)**: Specifies a two-arm single-tick veto protocol whose lag profile of lost factual targets recovers the complete slow autocorrelation in the $r=3$ hard case and whose mean lag equals the integrated slow time (whereas initial fraction and total area agree across systems with different barriers).

## Verification & Reproducibility

- Six independent adversarial reviews (`AUDIT_BULK_*.md`, `AUDIT_ELASTIC_*.md`, `AUDIT_FOUNDATIONS.md`, `AUDIT_PARTICLES.md`).
- Offline Python checks (`bulk_check.py`, `elastic_check.py`): 432 exact local marked-clock checks, 512 and 4,096 labeled sign configurations (36 cases, max error `1.06e-13`), compatibility grids $2, 3, 4$ (symbol error `<= 4.65e-16`), and 108 spectral lower-bound checks across degrees $1, 2, 3$ — **PASS**.

```bash
shasum -a 256 -c SHA256SUMS.txt
bash REPLAY.sh
```

## AI Trajectory

See [`AI_TRAJECTORY.md`](AI_TRAJECTORY.md) and [`trace/session_trace.jsonl`](trace/session_trace.jsonl) (122 sanitized events across 3 sessions: `session_1_derivation`: 78 events; `session_2_review_a`: 21 events; `session_3_review_b`: 23 events).
