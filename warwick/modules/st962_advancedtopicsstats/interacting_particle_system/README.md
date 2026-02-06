# Interacting Particle Systems

## Course Description

We will discuss the construction of Interacting Particle Systems, some important examples, and key techniques. The methods discussed, including **coupling**, **monotonicity**, and **duality**, are fundamental in modern probability and have applications beyond the scope of interacting particle systems.

---

## References & Background Reading

### Background Reading: Markov Processes

#### ST924 Notes (Chleboun, 2025) — Chapters 1-2

The ST924 notes provide essential background for this course, covering:

**Chapter 1: Introduction & Notation**
- State space structure: $\Omega = S^\Lambda$ where $S$ is the local state space (finite/countable) and $\Lambda$ is the lattice
- Configuration notation: $\eta = (\eta(x))_{x \in \Lambda}$ where $\eta(x) \in S$
- Product topology on $\Omega$ (compact when $S$ finite, by Tychonoff's theorem)
- Cylinder functions $C_0(\Omega)$: functions depending on finitely many sites

**Chapter 2: Markov Processes**
- **Section 2.1**: Discrete-time Markov chains — transition matrices, stationary distributions, irreducibility, aperiodicity, ergodicity theorem, detailed balance
- **Section 2.2**: Continuous-time Markov chains — Skorokhod path space $D[0,\infty)$, transition semigroups $P_t$, Q-matrices (generators), forward/backward equations, jump chain construction
- **Section 2.3**: Feller processes — extension to uncountable state spaces, Hille-Yosida theorem establishing one-to-one correspondence between Markov generators and semigroups
- **Section 2.4**: Key examples with generators:
  - Random walk on $\mathbb{Z}$ with graphical construction
  - Exclusion process (SEP, SSEP, ASEP, TASEP)
  - Voter process
  - Contact process
  - Stochastic Ising model

#### Norris, J. (1997). *Markov Chains* — Chapters 2-3

Cambridge Series in Statistical and Probabilistic Mathematics. Essential reference for continuous-time Markov chain theory on countable state spaces.

**Chapter 2: Continuous-Time Markov Chains**
- Q-matrix definition and properties
- Jump chain and holding time construction
- Kolmogorov forward/backward equations: $P'(t) = QP(t) = P(t)Q$
- Explosion criteria: $\sup_{\eta} q(\eta) < \infty$ guarantees no explosion
- Theorem 2.8.2: Equivalence of jump chain/holding time and transition probability descriptions

**Chapter 3: Stationary Distributions & Convergence**
- Characterization of invariant measures via $\pi Q = 0$
- Detailed balance conditions for reversibility
- Ergodic theorems for continuous-time chains

---

### Classic Texts on IPS

#### Liggett, T. M. (1985). *Interacting Particle Systems*

The foundational monograph on IPS theory. Springer Berlin Heidelberg. [Available online]

**Key Content:**
- **Chapter I**: Construction of IPS via generators and Hille-Yosida theory
- **Chapter II**: General theory — duality (Proposition 4.2), coupling and monotonicity (Strassen's Theorem 4.7), attractiveness
- **Chapter III**: Spin systems and the Ising model
- **Chapter IV**: Exclusion processes — Bernoulli product measures, stationary distributions, blocking measures for ASEP
- **Chapter V**: Voter model — duality with coalescing random walks, finite/infinite collision properties
- **Chapter VI**: Contact process — graphical construction, self-duality, upper invariant measure, phase transitions

#### Liggett, T. M. (1999). *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*

A more accessible introduction focusing on three canonical examples. [Available online]

**Coverage:**
- Detailed treatment of contact, voter, and exclusion processes
- Modern perspectives on classical results
- Applications and connections to other areas

---

### Online Lecture Notes

#### Swart, J. M. (2024). *A Course in Interacting Particle Systems*

Available at: https://arxiv.org/abs/1703.10007

Comprehensive modern treatment with emphasis on:
- **Chapter 6**: Duality theory — systematic development of duality functions and their applications
- Graphical constructions for general IPS
- Pathwise approaches to particle systems

#### Chleboun, P. (2018). *Topics in IPS Module*

Previous iteration of this course at Warwick, providing additional examples and exercises.

#### Valesin, D. (2024). *The Contact Process on Random Graphs*

Ensaios Matemáticos, 40(1):1-115. Available at: https://doi.org/10.21711/217504322024/em401

**Sections 2.3.1-2.3.5** cover:
- Graphical construction review
- Stochastic monotonicity and attractiveness
- Self-duality of contact process
- Upper invariant measure
- Survival regime and phase transitions
- Metastability on finite graphs

---

### Further Reading (Beyond Course Scope)

#### Kipnis, C. & Landim, C. *Scaling Limits of Interacting Particle Systems*

Advanced treatment of hydrodynamic limits — how microscopic IPS dynamics give rise to macroscopic PDEs (e.g., heat equation from SSEP, Burgers equation from ASEP).

#### Bovier, A. & den Hollander, F. *Metastability*

[Available online] Rigorous analysis of metastable behavior:
- Potential theory approach
- Eyring-Kramers formula
- Applications to IPS on finite lattices approaching phase transitions

#### Levin, D. A., Peres, Y., & Wilmer, E. L. (2006). *Markov Chains and Mixing Times*

American Mathematical Society. [Available online]

Essential reference for:
- Coupling methods for bounding mixing times
- Spectral gap estimates
- Applications to card shuffling, random walks on groups

---

### Background Probability Theory

#### Klenke, A. *Probability Theory*

[Available online] Comprehensive graduate text covering measure-theoretic foundations needed for IPS.

#### Kallenberg, O. *Foundations of Modern Probability*

[Available online] Authoritative reference including:
- de Finetti's theorem (used in voter model analysis)
- Exchangeability and its characterizations
- General theory of stochastic processes

#### Ethier, S. N. & Kurtz, T. G. *Markov Processes*

[Available online] Definitive treatment of:
- Feller processes and semigroup theory
- Martingale problems
- Convergence of Markov processes

#### Billingsley, P. *Convergence of Probability and Measure*

Standard reference for weak convergence, Skorokhod topology, and tightness criteria essential for IPS limit theorems.

---

## Lecture Notes

### Lecture 1: Videos, Pictures & Motivation

#### Overview

Interacting Particle Systems (IPS) are continuous-time Markov processes characterized by **simple local interactions** that give rise to **extremely rich large-scale dynamics**. They have deep connections across mathematics (combinatorics, algebra, complex analysis, stochastic analysis, SPDEs) and broad applications in evolutionary games, cancer research, solid-state physics, traffic modeling, and infectious disease modeling.

#### Motivating Examples

1. **E. coli populations** — Modeled by two-type contact processes; domain boundary dynamics linked to the KPZ equation; arises as scaling limits of IPS with connections to SPDEs and rough paths

2. **Ising model** — Dating to the 1920s; cornerstone of statistical physics; exhibits mean curvature flow and **phase transitions** (abrupt behavior changes as temperature varies); domain walls connect to SLE (Schramm-Loewner Evolution, Fields Medal 2022)

3. **TASEP** (Totally Asymmetric Simple Exclusion Process)

4. **Other topics**: Metastability, large deviations, Feynman-Kac/SMC methods

#### Mathematical Setup

**State Space**:

$$\Omega_\Lambda = S^\Lambda = \{\eta : \Lambda \to S\}$$

- $S$ = local state space (typically finite, e.g., $\{0,1\}$ or $\{+1,-1\}$)
- $\Lambda$ = lattice/geometry (finite or countably infinite, e.g., $\mathbb{Z}$ or $\mathbb{Z}^d$)

**Key Examples**:

| Model | Local State $S$ | Geometry $\Lambda$ |
|-------|-----------------|-------------------|
| 2D Ising | $\{+1, -1\}$ ("up"/"down") | $\mathbb{Z}^2$ or finite box |
| Exclusion Process | $\{0, 1\}$ ("empty"/"occupied") | $\mathbb{Z}$ |

#### Continuous-Time Markov Chain Recap

For finite $\Omega$, IPS reduces to a finite-state continuous-time Markov chain.

**Path Space** (Skorokhod space):

$$D[0,\infty) = \{\eta_\cdot : [0,\infty) \to \Omega \text{ càdlàg}\}$$

where càdlàg means right-continuous with left limits.

**Transition matrix**:

$$P_t(\eta,\sigma) = \mathbb{P}_\eta(\eta_t = \sigma)$$

**Semigroup property**:

$$P_{t+s} = P_s P_t$$

**Q-matrix (Generator)**: For $\eta \neq \sigma$,

$$q(\eta,\sigma) = \lim_{t \to 0} \frac{\mathbb{P}_\eta(\eta_t = \sigma)}{t}$$

**Total escape rate**:

$$q(\eta) = \sum_{\sigma \neq \eta} q(\eta,\sigma)$$

The process has **exponential holding times** $\sim \text{Exp}(q(\eta))$ followed by Markov jumps with probability:

$$\Pi(\eta, \sigma) = \frac{q(\eta,\sigma)}{q(\eta)}$$

**Matrix exponential**:

$$P_t = e^{tQ} = \sum_{n=0}^{\infty} \frac{(tQ)^n}{n!}$$

**Forward/Backward equations** (Norris Thm 2.8.2):

$$P'(t) = QP(t) = P(t)Q$$

**Invariant distribution**: $\pi$ is invariant if

$$\pi P(t) = \pi \quad \forall t \geq 0 \iff \pi Q = 0$$

**Detailed balance** (reversibility): $\pi$ satisfies detailed balance w.r.t. $Q$ if

$$\pi(\eta) q(\eta,\sigma) = \pi(\sigma) q(\sigma,\eta) \quad \forall \eta, \sigma \in \Omega$$

**Generator action on functions**:

$$Qf(\eta) = \sum_{\sigma \neq \eta} q(\eta,\sigma)[f(\sigma) - f(\eta)]$$

This gives the time derivative of expectations:

$$\frac{d}{dt} \mathbb{E}_\eta[f(\eta_t)]\bigg|_{t=0} = Qf(\eta)$$

#### Preview

Future lectures will generalize these ideas to $S^\Lambda$ when $\Lambda$ is countably infinite using:
- **Hille-Yosida theorem**
- **Graphical/Harris construction** (for finite-range interactions)

### Lecture 2: 