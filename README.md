# Exact Quantum Coherence Resource-Theory Geometry

**Conference-Matrix $\mathrm{MIO}/\mathrm{DIO}$ $\ell_1$-Amplification Laws, Real-vs.-Complex Separations, $1$-vs.-$0$ $\mathrm{DIO}/\mathrm{SIO}$ Distillation Gaps, Robustness Ceilings, and Correlated Coherence-Catalysis Floors**

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)
- **Licenses:** Manuscript (`manuscript/main.tex`) under **CC-BY-4.0**; Lean 4 formalization and Python/SymPy verification code under **MIT**.

---

## Summary of Main Results

We establish five exact, non-asymptotic structural theorems governing Maximally Incoherent Operations ($\mathrm{MIO}$), Dephasing-Covariant Incoherent Operations ($\mathrm{DIO}$), and Strictly Incoherent Operations ($\mathrm{SIO}$) across all dimensions $d \ge 2$ and catalyst dimensions $k \ge 1$:

1. **Theorem 2.1 (Universal All-$d$ $\mathrm{MIO}/\mathrm{DIO}$ $\ell_1$-Coherence Amplification Law & Exact Real-vs.-Complex Hierarchy):**
   - For all $d_1, d \ge 2$, every (pure or mixed) state $\rho \in \mathcal{D}(\mathbb{C}^{d_1})$, and every $\Lambda \in \mathrm{MIO}(\mathbb{C}^{d_1} \to \mathbb{C}^d)$, $C_{\ell_1}(\Lambda(\rho)) \le \sqrt{d - 1}\, C_{\ell_1}(\rho)$ (attained with exact equality for every even $d$ admitting a Hermitian conference matrix, e.g. $d = 2, 4, 6, 8, \dots$).
   - For every odd $d \ge 3$ under $\mathrm{DIO}$ — and unconditionally under general $\mathrm{MIO}$ at $d \in \{3, 5\}$ via exact negative-discriminant SOS variance bounds (`disc = -351 < 0` at $d = 3$, `disc = -2375 < 0` at $d = 5$) — the sharp parity ceiling tightens to $C_{\ell_1}(\Lambda(\rho)) \le \frac{d - 1}{\sqrt{d}}\, C_{\ell_1}(\rho)$ (saturated by Paley Seidel/tournament channels: $\frac{2}{\sqrt{3}}$ at $d = 3$, $\frac{4}{\sqrt{5}}$ at $d = 5$, $\frac{6}{\sqrt{7}}$ at $d = 7$).
   - **Exact Real Quantum Theory Hierarchy & Complex-Input Collapse:** Over real states $\rho \in \mathcal{D}_{\mathbb{R}}(\mathbb{C}^{d_1})$ and real channels $\mathrm{DIO}_{\mathbb{R}} \subset \mathrm{MIO}_{\mathbb{R}}$, in $d = 3$ every real channel obeys $C_{\ell_1}(\Lambda(\rho)) \le C_{\ell_1}(\rho)$ (exact ceiling $1 < \frac{2}{\sqrt{3}}$); in $d = 4$, spectral-duality certificates on all $64$ $K_4$ sign patterns prove the **globally exact** three-tier golden-ratio hierarchy $\sqrt{2}$ ($\mathrm{DIO}_{\mathbb{R}}$) $< \varphi = \frac{1 + \sqrt{5}}{2}$ ($\mathrm{MIO}_{\mathbb{R}}$) $< \sqrt{3}$ (complex); at $d \in \{5, 6\}$, real and complex ceilings collapse identically ($\frac{4}{\sqrt{5}}$ and $\sqrt{5}$) via real symmetric Paley matrices $C_5, C_6$. Conversely, feeding the complex state $\ket{+i}\bra{+i}$ into purely real skew-symmetric $\mathrm{DIO}_{\mathbb{R}}$ channels recovers the full complex ceilings in $d = 3, 4$.

2. **Theorem 3.1 (Unified Five-Term Coherence Measure Chain & Exact Extremal Families):**
   - For all $d \ge 2$ and every $\rho \in \mathcal{D}(\mathbb{C}^d)$,
     $$\frac{C_{\ell_1}(\rho)}{2(d - 1)} \;\le\; F_{\mathrm{SIO}}(\rho, 2) - \frac{1}{2} \;\le\; F_{\mathrm{MIO}}(\rho, 2) - \frac{1}{2} \;\le\; C_{\mathrm{tr}}(\rho) \;\le\; \frac{C_{\ell_1}(\rho)}{2}, \qquad \frac{C_{\ell_1}(\rho)}{d - 1} \;\le\; C_R(\rho) \;\le\; C_{\ell_1}(\rho).$$
   - On the anti-coherent projector $\rho_\perp := \frac{1}{d - 1}(I_d - \ket{+_d}\bra{+_d})$, $C_{\ell_1} = 1$, $C_R = \frac{1}{d - 1}$ (all-$d$ saturation of Piani–Napoli), $F_{\mathrm{SIO}} = F_{\mathrm{MIO}} = \frac{d}{2(d - 1)}$, and $C_{\mathrm{tr}} = \frac{1}{d}$; on the isotropic line $\rho_p = p\ket{+_d}\bra{+_d} + (1 - p)\frac{I_d}{d}$, $C_R(\rho_p)$ exhibits an exact $(d - 1)$-fold slope kink across $p = 0$.

3. **Theorem 4.1 (Exact Factor-Width-2 $\mathrm{SIO}$ Characterization, $1$-vs.-$0$ Probabilistic Separation, & Asymptotically Maximal $\mathrm{DIO}/\mathrm{MIO}$-vs.-$\mathrm{SIO}$ Distillation Gap):**
   - Exact factor-width-2 program: $F_{\mathrm{SIO}}(\rho, 2) = \frac{1}{2} + \max\{\sum_{a \neq b} |\rho_{ab}|\sqrt{w_{ab} w_{ba}} : w_{ab} \ge 0,\; \sum_{b \neq a} w_{ab} \le \frac{1}{2}\}$.
   - On even-$d$ Hermitian conference states $\rho_K = \frac{1}{d}(I_d + K)$ ($d = 4, 6, 8, \dots$): $F_{\mathrm{DIO}}(\rho_K, 2) = P_{\max}^{\mathrm{DIO}}(\rho_K \to \ket{\Phi_2}) = 1$ (deterministic exact qubit distillation!) whereas $P_{\max}^{\mathrm{SIO}}(\rho_K \to \ket{\Phi_2}) = 0$ (strict zero, since every $2 \times 2$ minor has $\det = \frac{d - 2}{d^2(d - 1)} > 0$) and $F_{\mathrm{SIO}}(\rho_K, 2) = \frac{1}{2} + \frac{1}{2\sqrt{d - 1}} \to \frac{1}{2}$ (exact gap $\frac{1}{2} - \frac{1}{2\sqrt{d - 1}} \to \frac{1}{2}$ and exact advantage ratio $\sqrt{d - 1}$!).

4. **Theorem 5.1 (Exact Selective-$\mathrm{MIO}$ Probabilistic Conversion Ceiling & Exact Catalytic Boost):**
   - Single-copy ceiling $P_{\max}^{\mathrm{sMIO}}(\rho \to \tau) \le \min\bigl(1, \frac{C_R(\rho)}{C_R(\tau)}\bigr)$; catalytic ceiling $P_{\max}^{\mathrm{sMIO}}(\rho \otimes \sigma_C \to \tau \otimes \sigma_C) \le \frac{(1 + C_R(\rho))(1 + C_R(\sigma_C)) - 1}{(1 + C_R(\tau))(1 + C_R(\sigma_C)) - 1} < \frac{1 + C_R(\rho)}{1 + C_R(\tau)}$ (monotonically ascending in $C_R(\sigma_C)$ toward the universal catalyst-free limit $\frac{1 + C_R(\rho)}{1 + C_R(\tau)}$).
   - **Exact All-$(d, m, k)$ Attainment:** Explicitly constructed $\mathrm{sMIO}$ instruments achieve $P_{\max}^{\mathrm{sMIO}}(\rho_\perp \otimes \ket{\Phi_k} \to \ket{\Phi_m} \otimes \ket{\Phi_k}) = \frac{d k - d + 1}{(d - 1)(m k - 1)}$ identically (boosting $d = 3, m = 2$ from $P_0 = \frac{1}{2}$ to $P_2 = \frac{2}{3} \to \frac{3}{4}$, and giving unbounded $\frac{d}{2}\times$ catalytic boost as $d \to \infty$, while $P_{\max}^{\mathrm{SIO}} = 0$).

5. **Theorem 6.1 (Correlated Coherence Catalysis under $\mathrm{MIO}$: Mandatory Cost, Universal $4\delta$ Hadamard-Pinched Floors, & Incoherent-Catalyst Error Law):**
   - When $C_R(\rho) < C_R(\tau)$, any CPTP correlated coherence catalysis under $\mathrm{MIO}$ requires $C_{\max}(\sigma_C) \ge C_{\max}(\tau) - C_{\max}(\rho) > 0$, obeys universal witness and $4$-block Hadamard-pinched correlation floors $\|\rho_{SC} - \tau \otimes \sigma_C\|_1 \ge \frac{4|I^*||J^*|}{dk}(C_R(\tau) - C_R(\rho))(1 + C_R(\sigma_C))$ (saturated with exact equality $\frac{1}{8}$ across all even $k = 2m$ and multi-index $8 \times 2$ $|I^*| = 2$ by explicit Hadamard-diagonal $\mathrm{DIO} \subset \mathrm{MIO}$ channels), and satisfies the $k$-independent incoherent-catalyst error floor $\|\rho_q' - \tau\|_1 \ge 2\max\bigl(\sup_{m \ge 2}(F_{\mathrm{MIO}}(\tau, m) - F_{\mathrm{MIO}}(\rho, m))_+,\, \frac{(C_R(\tau) - C_R(\rho))_+}{\|W_S\|_\infty}\bigr) > 0$.

---

## Independent Verification Artifacts

- **Lean 4.36.0 (`lean/`):** 26 standalone zero-Mathlib cleared-denominator certificates (`-DwarningAsError=true`, `0 sorry`, 26/26 axiom-audited in `AuditAxioms.lean`).
- **Zero-Float SymPy (`scripts/` & `tests/`):** 6 `pytest` entry points (`ZERO_FLOAT_AST_CLEAN`).
