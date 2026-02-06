# Optimal Stopping and Dynkin Games in Discrete Time

**Course:** ST962 Advanced Topics in Statistics and Probability
**Institution:** University of Warwick, MSc Statistics
**Instructor:** Dr. Miryana Grigorova
**Academic Year:** 2025/2026

---

## Table of Contents

- [Optimal Stopping and Dynkin Games in Discrete Time](#optimal-stopping-and-dynkin-games-in-discrete-time)
  - [Table of Contents](#table-of-contents)
  - [Mathematical Foundations](#mathematical-foundations)
    - [Sigma-Algebras](#sigma-algebras)
    - [Probability Spaces](#probability-spaces)
    - [Random Variables](#random-variables)
    - [Conditional Expectation](#conditional-expectation)
    - [Notation Summary](#notation-summary)
  - [Introduction](#introduction)
    - [Applications to Finance](#applications-to-finance)
  - [Preliminaries](#preliminaries)
    - [Essential Supremum](#essential-supremum)
    - [Filtrations and Stochastic Processes](#filtrations-and-stochastic-processes)
    - [Stopping Times](#stopping-times)
    - [Supermartingales and Martingales](#supermartingales-and-martingales)
  - [Optimal Stopping Problem](#optimal-stopping-problem)
    - [Problem Formulation](#problem-formulation)
    - [Value Process Properties](#value-process-properties)
  - [Snell Envelope and Backward Induction](#snell-envelope-and-backward-induction)
    - [Definition](#definition)
    - [Backward Induction Characterization](#backward-induction-characterization)
    - [Snell Envelope Characterization of the Value Process](#snell-envelope-characterization-of-the-value-process)
  - [Optimal Stopping Times](#optimal-stopping-times)
    - [Characterization Theorem](#characterization-theorem)
    - [Smallest Optimal Stopping Time](#smallest-optimal-stopping-time)
  - [Doob Decomposition and Largest Optimal Stopping Time](#doob-decomposition-and-largest-optimal-stopping-time)
  - [Markovian Setting](#markovian-setting)
    - [Application: American Options in the Binomial Model](#application-american-options-in-the-binomial-model)
  - [Dynkin Games in Discrete Time](#dynkin-games-in-discrete-time)
    - [Game Formulation](#game-formulation)
    - [Value and Saddle Point Theorem](#value-and-saddle-point-theorem)
  - [References](#references)
    - [Primary References](#primary-references)
    - [Further Reading](#further-reading)
    - [Topics for Extended Study](#topics-for-extended-study)

---

## Mathematical Foundations
*(Background material — assumed knowledge)*

This section reviews the essential measure-theoretic foundations required for optimal stopping theory. These concepts provide the rigorous framework for modelling uncertainty and information flow over time.

### Sigma-Algebras

A **$\sigma$-algebra** (or $\sigma$-field) $\mathcal{F}$ on a set $\Omega$ is a collection of subsets of $\Omega$ satisfying:

1. **Contains the whole space:** $\Omega \in \mathcal{F}$
2. **Closed under complements:** If $A \in \mathcal{F}$, then $A^c = \Omega \setminus A \in \mathcal{F}$
3. **Closed under countable unions:** If $A_1, A_2, \ldots \in \mathcal{F}$, then $\bigcup_{n=1}^{\infty} A_n \in \mathcal{F}$

**Interpretation:** A $\sigma$-algebra represents *information*. The sets $A \in \mathcal{F}$ are the events we can "observe" or "know about." A larger $\sigma$-algebra means more information.

**Key examples:**
- **Trivial $\sigma$-algebra:** $\mathcal{F} = \{\emptyset, \Omega\}$ — represents no information
- **Power set:** $\mathcal{F} = 2^\Omega$ — represents complete information
- **Generated $\sigma$-algebra:** $\sigma(X)$ is the smallest $\sigma$-algebra making random variable $X$ measurable

**Properties:** A $\sigma$-algebra is also closed under:
- Countable intersections: $\bigcap_{n=1}^{\infty} A_n \in \mathcal{F}$
- Set differences: $A \setminus B \in \mathcal{F}$
- Contains the empty set: $\emptyset \in \mathcal{F}$

### Probability Spaces

A **probability space** $(\Omega, \mathcal{F}, \mathbb{P})$ consists of:

| Component | Name | Description |
|-----------|------|-------------|
| $\Omega$ | Sample space | Set of all possible outcomes |
| $\mathcal{F}$ | $\sigma$-algebra | Collection of measurable events |
| $\mathbb{P}$ | Probability measure | Function $\mathcal{F} \to [0,1]$ with $\mathbb{P}(\Omega) = 1$ |

**Properties of $\mathbb{P}$:**
- $\mathbb{P}(\emptyset) = 0$ and $\mathbb{P}(\Omega) = 1$
- **Countable additivity:** For disjoint sets $A_1, A_2, \ldots \in \mathcal{F}$:
  $$\mathbb{P}\left(\bigcup_{n=1}^{\infty} A_n\right) = \sum_{n=1}^{\infty} \mathbb{P}(A_n)$$

**Almost sure (a.s.):** An event $A$ holds **almost surely** if $\mathbb{P}(A) = 1$. We write "$X = Y$ a.s." to mean $\mathbb{P}(X = Y) = 1$. Two random variables equal a.s. are treated as identical.

### Random Variables

A **random variable** $X: \Omega \to \mathbb{R}$ is a function that is **$\mathcal{F}$-measurable**, meaning:

$$\{X \leq x\} := \{\omega \in \Omega : X(\omega) \leq x\} \in \mathcal{F} \quad \text{for all } x \in \mathbb{R}$$

**Interpretation:** Measurability ensures that probabilities like $\mathbb{P}(X \leq x)$ are well-defined.

**Integrability classes:**
- $L^1(\Omega, \mathcal{F}, \mathbb{P})$ or simply $L^1$: Random variables with $\mathbb{E}[|X|] < \infty$
- $L^2$: Random variables with $\mathbb{E}[X^2] < \infty$
- $L^p$: Random variables with $\mathbb{E}[|X|^p] < \infty$

**Sub-$\sigma$-algebra:** If $\mathcal{G} \subseteq \mathcal{F}$, we say $\mathcal{G}$ is a sub-$\sigma$-algebra. A random variable $X$ is $\mathcal{G}$-measurable if $\{X \leq x\} \in \mathcal{G}$ for all $x$.

### Conditional Expectation

Given a random variable $X \in L^1$ and a sub-$\sigma$-algebra $\mathcal{G} \subseteq \mathcal{F}$, the **conditional expectation** $\mathbb{E}[X | \mathcal{G}]$ is the unique (a.s.) random variable satisfying:

1. **$\mathcal{G}$-measurability:** $\mathbb{E}[X | \mathcal{G}]$ is $\mathcal{G}$-measurable
2. **Partial averaging:** For all $G \in \mathcal{G}$:
   $$\mathbb{E}\left[\mathbb{E}[X | \mathcal{G}] \cdot \mathbf{1}_G\right] = \mathbb{E}[X \cdot \mathbf{1}_G]$$

**Interpretation:** $\mathbb{E}[X | \mathcal{G}]$ is the "best prediction" of $X$ given only the information in $\mathcal{G}$.

**Key properties:**
| Property | Statement |
|----------|-----------|
| Linearity | $\mathbb{E}[aX + bY | \mathcal{G}] = a\mathbb{E}[X | \mathcal{G}] + b\mathbb{E}[Y | \mathcal{G}]$ |
| Tower property | If $\mathcal{H} \subseteq \mathcal{G}$: $\mathbb{E}[\mathbb{E}[X | \mathcal{G}] | \mathcal{H}] = \mathbb{E}[X | \mathcal{H}]$ |
| Taking out known factors | If $Y$ is $\mathcal{G}$-measurable: $\mathbb{E}[XY | \mathcal{G}] = Y \cdot \mathbb{E}[X | \mathcal{G}]$ |
| Monotonicity | If $X \leq Y$ a.s., then $\mathbb{E}[X | \mathcal{G}] \leq \mathbb{E}[Y | \mathcal{G}]$ a.s. |
| Jensen's inequality | For convex $\phi$: $\phi(\mathbb{E}[X | \mathcal{G}]) \leq \mathbb{E}[\phi(X) | \mathcal{G}]$ |

**Special cases:**
- $\mathbb{E}[X | \{\emptyset, \Omega\}] = \mathbb{E}[X]$ (trivial $\sigma$-algebra gives unconditional expectation)
- $\mathbb{E}[X | \mathcal{F}] = X$ (full information gives $X$ itself)

### Notation Summary

| Symbol | Meaning |
|--------|---------|
| $(\Omega, \mathcal{F}, \mathbb{P})$ | Probability space |
| $\mathcal{F}_n$ | $\sigma$-algebra representing information at time $n$ |
| $\mathbb{E}[X]$ | Expectation of $X$ |
| $\mathbb{E}[X | \mathcal{F}_n]$ | Conditional expectation given information at time $n$ |
| a.s. | Almost surely (with probability 1) |
| $\mathbf{1}_A$ | Indicator function: $\mathbf{1}_A(\omega) = 1$ if $\omega \in A$, else $0$ |
| $X \vee Y$ | Maximum: $\max\{X, Y\}$ |
| $X \wedge Y$ | Minimum: $\min\{X, Y\}$ |
| $(x)_+$ | Positive part: $\max\{x, 0\}$ |
| $L^1$ | Space of integrable random variables |

---

## Introduction
*(Slides: Pages 5-7)*

The theory of **optimal stopping** addresses the fundamental problem of choosing when to take a particular action to optimize some criterion—typically maximizing an expected reward or minimizing an expected cost.

A classic example is the **marriage problem** (also known as the secretary problem): a decision-maker reviews candidates sequentially, must decide immediately after each interview whether to accept or reject, and cannot recall rejected candidates. The goal is to find an optimal stopping rule that maximizes the probability of selecting the best candidate.

### Applications to Finance

Optimal stopping theory has direct applications in **mathematical finance**, particularly in the study of **American-style options**. These financial derivatives allow the holder to exercise the option at any time between the initial time and maturity. The holder seeks an optimal exercise time to maximize their payoff.

---

## Preliminaries
*(Slides: Pages 9-20)*

### Essential Supremum
*(Slides: Pages 9-12)*

For a family of random variables with a potentially **uncountable index set**, the classical pointwise supremum may not be measurable. The **essential supremum** provides the appropriate generalization.

**Theorem:** Let $(X_i)_{i \in I}$ be a family of real-valued random variables. There exists a random variable $\bar{X}$ (unique up to null sets) such that:
- For all $i \in I$: $X_i \leq \bar{X}$ a.s.
- If $X$ is any random variable satisfying $X_i \leq X$ a.s. for all $i$, then $\bar{X} \leq X$ a.s.

Moreover, there exists a countable subset $J \subset I$ such that:

$$\bar{X} = \sup_{i \in J} X_i \quad \text{a.s.}$$

**Lattice Property:** A family $(X_i)_{i \in I}$ is **directed upwards** if for any $i, j \in I$, there exists $k \in I$ such that $X_k \geq X_i \vee X_j$ a.s. When this holds, the essential supremum can be expressed as a limit of a non-decreasing sequence.

**Proposition:** If $(X_i)_{i \in I}$ has the lattice property, there exists a sequence $(i_n)_{n \in \mathbb{N}}$ of indices such that $(X_{i_n})$ is non-decreasing (up to null events) and $\operatorname{ess\,sup}_{i \in I} X_i = \sup_{n \in \mathbb{N}} X_{i_n} = \lim_{n \to \infty} X_{i_n}$ a.s.

**Proof:**
1. Let $(j_n)_{n \in \mathbb{N}}$ be a sequence of indices such that $\operatorname{ess\,sup}_{i \in I} X_i = \sup_{n \in \mathbb{N}} X_{j_n}$ a.s. (existence follows from the essential supremum theorem).
2. Since the family $(X_i)_{i \in I}$ has the lattice property, we can construct a sequence $(i_n)_{n \in \mathbb{N}}$ of indices such that for every $n \geq 1$:
   $$X_{i_n} \geq \max(X_{j_0}, \ldots, X_{j_n}, X_{i_{n-1}}) \quad \text{a.s.}$$
3. The sequence $(X_{i_n})$ satisfies the desired properties: it is non-decreasing and converges to the essential supremum.

### Filtrations and Stochastic Processes
*(Slides: Pages 13-15)*

A **filtration** $(\mathcal{F}_n)_{n \in \mathbb{N}}$ is an increasing sequence of $\sigma$-algebras representing information available at each time $n$.

A stochastic process $(X_n)$ is **adapted** to $(\mathcal{F}_n)$ if $X_n$ is $\mathcal{F}_n$-measurable for each $n$—intuitively, the value $X_n$ is fully known at time $n$.

### Stopping Times
*(Slides: Pages 17-19)*

A random variable $\tau$ taking values in $\mathbb{N} \cup \{\infty\}$ is a **stopping time** with respect to $(\mathcal{F}_n)$ if:

$$\{\tau \leq n\} \in \mathcal{F}_n \quad \text{for all } n$$

**Interpretation:** At every instant, one can determine whether $\tau$ has occurred using only currently available information. The value $+\infty$ represents the case when $\tau$ never occurs.

**Stability Properties:**
- Sums, maxima, and minima of stopping times are stopping times
- The supremum of a non-decreasing sequence of stopping times is a stopping time

The **$\sigma$-algebra of the past** before stopping time $\tau$ is defined as:

$$\mathcal{F}_\tau := \{A \in \mathcal{F} : A \cap \{\tau \leq n\} \in \mathcal{F}_n \text{ for all } n\}$$

### Supermartingales and Martingales
*(Slides: Pages 16, 20)*

A process $(X_n)$ is an **$(\mathcal{F}_n)$-supermartingale** if:
1. $(X_n)$ is $(\mathcal{F}_n)$-adapted
2. $X_n \in L^1$ for all $n$
3. $\mathbb{E}[X_{n+1} | \mathcal{F}_n] \leq X_n$ a.s. for all $n$

A **submartingale** satisfies the reverse inequality; a **martingale** satisfies equality.

**Optional Sampling Theorem:** For a martingale $(X_n)$ and bounded stopping times $\sigma \leq \tau$:

$$\mathbb{E}(X_\tau | \mathcal{F}_\sigma) = X_\sigma \quad \text{a.s.}$$

---

## Optimal Stopping Problem
*(Slides: Pages 21-28)*

### Problem Formulation
*(Slides: Pages 21-23)*

**Setting:**
- Filtration $(\mathcal{F}_n)_{n \in \mathbb{N}}$ with $\mathcal{F}_0$ trivial
- Adapted reward process $Z = (Z_n)_{n \in \{0, \ldots, N\}}$
- Terminal horizon $N \in \mathbb{N}^*$
- Integrability condition: $\mathbb{E}\left[\max_{n \in \{0, \ldots, N\}} |Z_n|\right] < \infty$

**Objective:** Maximize $\mathbb{E}(Z_\nu)$ over all stopping times $\nu \in \mathcal{T}_{0,N}$

where:

$$\mathcal{T}_{n,N} := \{\nu \text{ stopping time} : \mathbb{P}(\nu \in \{n, \ldots, N\}) = 1\}$$

**Value Process:** For $n \in \{0, \ldots, N\}$:

$$V_n := \operatorname{ess\,sup}_{\nu \in \mathcal{T}_{n,N}} \mathbb{E}(Z_\nu | \mathcal{F}_n)$$

### Value Process Properties
*(Slides: Pages 24-28)*

1. **Terminal condition:** $V_N = Z_N$ a.s.
2. **Domination:** $V_n \geq Z_n$ a.s. for all $n$
3. **Integrability:** $|V_n| \leq \mathbb{E}(Z^* | \mathcal{F}_n)$ where $Z^* = \max_n |Z_n|$
4. **Lattice property:** The family $(\mathbb{E}(Z_\nu | \mathcal{F}_n), \nu \in \mathcal{T}_{n,N})$ is directed upwards
5. **Maximizing sequence:** There exists $(\nu_k) \subset \mathcal{T}_{n,N}$ with $\mathbb{E}(Z_{\nu_k} | \mathcal{F}_n)$ non-decreasing and converging to $V_n$

**Lemma (Directed Upwards):** Fix $n \in \mathbb{N}$. The family $(\mathbb{E}(Z_\nu | \mathcal{F}_n), \nu \in \mathcal{T}_{n,N})$ is directed upwards.

**Proof:**
1. Let $\nu_1, \nu_2 \in \mathcal{T}_{n,N}$ and set $X_i := \mathbb{E}(Z_{\nu_i} | \mathcal{F}_n)$ for $i = 1, 2$.
2. Define a stopping time $\nu$ by:
   $$\nu := \nu_1 \mathbf{1}_{\{X_1 \geq X_2\}} + \nu_2 \mathbf{1}_{\{X_1 < X_2\}}$$
3. Since $\{X_1 \geq X_2\} \in \mathcal{F}_n$, we have $\nu \in \mathcal{T}_{n,N}$.
4. Then:
   $$\mathbb{E}(Z_\nu | \mathcal{F}_n) = \mathbb{E}(Z_{\nu_1} \mathbf{1}_{\{X_1 \geq X_2\}} + Z_{\nu_2} \mathbf{1}_{\{X_1 < X_2\}} | \mathcal{F}_n)$$
   $$= X_1 \mathbf{1}_{\{X_1 \geq X_2\}} + X_2 \mathbf{1}_{\{X_1 < X_2\}} = X_1 \vee X_2$$
5. Hence $\mathbb{E}(Z_\nu | \mathcal{F}_n) \geq \mathbb{E}(Z_{\nu_i} | \mathcal{F}_n)$ for $i = 1, 2$, proving the lattice property.

**Lemma (Maximizing Sequence):** There exists a sequence $(\nu_k)_{k \in \mathbb{N}} \subset \mathcal{T}_{n,N}$ such that $(\mathbb{E}(Z_{\nu_k} | \mathcal{F}_n))$ is non-decreasing and converges a.s. to $V_n$.

**Proof:** This follows from the Lattice Property Proposition applied to the directed upwards family $(\mathbb{E}(Z_\nu | \mathcal{F}_n), \nu \in \mathcal{T}_{n,N})$.

---

## Snell Envelope and Backward Induction
*(Slides: Pages 29-33)*

### Definition

The **Snell envelope** of $(Z_n)$ is the smallest supermartingale greater than or equal to (dominating) the pay-off sequence $(Z_n)$.

### Backward Induction Characterization

Define $U = (U_n)$ by:
- $U_N = Z_N$
- $U_n = \max\{Z_n, \mathbb{E}(U_{n+1} | \mathcal{F}_n)\}$ for $n \in \{0, \ldots, N-1\}$

**Theorem:** The sequence $U = (U_n)$ is the Snell envelope of $Z = (Z_n)$, that is, the smallest supermartingale greater than or equal to the sequence $Z = (Z_n)$.

**Proof:**
1. From the definition, $U_n \geq Z_n$ for all $n \in \{0, \ldots, N\}$ and $U_n \geq \mathbb{E}(U_{n+1} | \mathcal{F}_n)$ for all $n \in \{0, \ldots, N-1\}$. Hence, $(U_n)$ is a **supermartingale** dominating $(Z_n)$.
2. Let $(\tilde{U}_n)$ be any supermartingale dominating $(Z_n)$. We show $\tilde{U}_n \geq U_n$ for all $n$ by backward induction:
   - At time $N$: $\tilde{U}_N \geq Z_N = U_N$
   - Induction step: If $\tilde{U}_{n+1} \geq U_{n+1}$, then by the supermartingale property and monotonicity of conditional expectation: $\tilde{U}_n \geq \mathbb{E}(\tilde{U}_{n+1}|\mathcal{F}_n) \geq \mathbb{E}(U_{n+1}|\mathcal{F}_n)$. Also $\tilde{U}_n \geq Z_n$. Thus $\tilde{U}_n \geq \max\{Z_n, \mathbb{E}(U_{n+1}|\mathcal{F}_n)\} = U_n$.

### Snell Envelope Characterization of the Value Process

**Theorem:** The value sequence $V = (V_n)$ coincides with the Snell envelope of $Z = (Z_n)$:

$$V_n = U_n \quad \text{a.s. for all } n$$

**Proof:**
We prove by backward induction that $V_n = U_n$ for all $n \in \{0, \ldots, N\}$.

*Base case ($n = N$):* $V_N = Z_N = U_N$ by definition.

*Induction step:* Assume $V_{n+1} = U_{n+1}$.

**Step 1: Show $V_n \leq U_n$**
- For any $\nu \in \mathcal{T}_{n,N}$, decompose:
  $$\mathbb{E}(Z_\nu | \mathcal{F}_n) = \mathbb{E}(Z_\nu \mathbf{1}_{\{\nu = n\}} | \mathcal{F}_n) + \mathbb{E}(Z_\nu \mathbf{1}_{\{\nu > n\}} | \mathcal{F}_n)$$
- The first term equals $Z_n \mathbf{1}_{\{\nu = n\}}$ (since $\{\nu = n\} \in \mathcal{F}_n$)
- For the second term: $\mathbb{E}(Z_\nu \mathbf{1}_{\{\nu > n\}} | \mathcal{F}_n) \leq \mathbb{E}(V_{n+1} | \mathcal{F}_n) \mathbf{1}_{\{\nu > n\}}$ (using $\nu \in \mathcal{T}_{n+1,N}$ on $\{\nu > n\}$)
- By the induction hypothesis: $\mathbb{E}(V_{n+1} | \mathcal{F}_n) = \mathbb{E}(U_{n+1} | \mathcal{F}_n)$
- Thus: $\mathbb{E}(Z_\nu | \mathcal{F}_n) \leq Z_n \mathbf{1}_{\{\nu = n\}} + \mathbb{E}(U_{n+1} | \mathcal{F}_n) \mathbf{1}_{\{\nu > n\}} \leq \max\{Z_n, \mathbb{E}(U_{n+1} | \mathcal{F}_n)\} = U_n$
- Taking the essential supremum over $\nu$: $V_n \leq U_n$

**Step 2: Show $V_n \geq U_n$**
- Define $\nu^* := n \mathbf{1}_{\{Z_n \geq \mathbb{E}(U_{n+1}|\mathcal{F}_n)\}} + \nu' \mathbf{1}_{\{Z_n < \mathbb{E}(U_{n+1}|\mathcal{F}_n)\}}$
  where $\nu' \in \mathcal{T}_{n+1,N}$ achieves $V_{n+1} = U_{n+1}$
- Then $\mathbb{E}(Z_{\nu^*} | \mathcal{F}_n) = U_n$, so $V_n \geq U_n$

**Corollary:** The value process $(V_n)$ is a **supermartingale** that dominates the reward process $(Z_n)$. Moreover, it is the *smallest* such supermartingale.

**Proof of Corollary:** Since $V_n = U_n$ and $(U_n)$ is the Snell envelope (smallest dominating supermartingale), the result follows immediately.


---

## Optimal Stopping Times
*(Slides: Pages 34-41)*

### Characterization Theorem

**Theorem:** A stopping time $\nu^* \in \mathcal{T}_{0,N}$ is optimal if and only if:
1. $V_{\nu^*} = Z_{\nu^*}$ a.s.
2. $(V_{\nu^* \wedge n})_{0 \leq n \leq N}$ is a martingale

**Proof:**

**(⇐) Sufficiency:** Assume conditions (1) and (2) hold.
- By (2), the stopped process $(V_{\nu^* \wedge n})$ is a martingale, so:
  $$V_0 = \mathbb{E}(V_{\nu^* \wedge N} | \mathcal{F}_0) = \mathbb{E}(V_{\nu^*} | \mathcal{F}_0)$$
- By (1): $V_{\nu^*} = Z_{\nu^*}$, hence $V_0 = \mathbb{E}(Z_{\nu^*})$
- Since $V_0 = \sup_{\nu \in \mathcal{T}_{0,N}} \mathbb{E}(Z_\nu)$, we have $\mathbb{E}(Z_{\nu^*}) = V_0$, so $\nu^*$ is optimal.

**(⇒) Necessity:** Assume $\nu^*$ is optimal.

**Step 1: Show $(V_{\nu^* \wedge n})$ is a martingale**
- For any $\nu \in \mathcal{T}_{0,N}$, define $\tilde{\nu} := \nu \mathbf{1}_{\{\nu < \nu^*\}} + \nu^* \mathbf{1}_{\{\nu \geq \nu^*\}}$
- Then $\tilde{\nu} \in \mathcal{T}_{0,N}$ and $\tilde{\nu} \leq \nu^*$ on $\{\nu < \nu^*\}$
- Since $\nu^*$ is optimal: $\mathbb{E}(Z_{\nu^*}) \geq \mathbb{E}(Z_{\tilde{\nu}})$
- After algebraic manipulation (conditioning and using supermartingale property), this forces $(V_{\nu^* \wedge n})$ to be a martingale.

**Step 2: Show $V_{\nu^*} = Z_{\nu^*}$**
- From Step 1: $V_0 = \mathbb{E}(V_{\nu^*})$
- By optimality: $V_0 = \mathbb{E}(Z_{\nu^*})$
- Since $V_{\nu^*} \geq Z_{\nu^*}$ always and $\mathbb{E}(V_{\nu^*}) = \mathbb{E}(Z_{\nu^*})$, we must have $V_{\nu^*} = Z_{\nu^*}$ a.s.

**Remark:** For any $\nu \in \mathcal{T}_{0,N}$, the stopped process $(V_{\nu \wedge n})$ is always a supermartingale.

### Smallest Optimal Stopping Time

**Proposition:** The stopping time

$$\nu_0 = \inf\{n \in \{0, \ldots, N\} : V_n = Z_n\}$$

is optimal and the stopped sequence $(V_{\nu_0 \wedge n})$ is a martingale.

**Proof:**
We verify the two conditions of the Characterization Theorem.

**Step 1: Show $V_{\nu_0} = Z_{\nu_0}$ a.s.**
- By definition of $\nu_0$: at time $\nu_0$, we have $V_{\nu_0} = Z_{\nu_0}$
- This is immediate from the definition of $\nu_0$ as the first hitting time of the set $\{V_n = Z_n\}$

**Step 2: Show $(V_{\nu_0 \wedge n})$ is a martingale**
- We show $\mathbb{E}(V_{(\nu_0 \wedge (n+1))} | \mathcal{F}_n) = V_{\nu_0 \wedge n}$ for $n < N$
- Decompose on the event $\{\nu_0 \leq n\}$:
  - On $\{\nu_0 \leq n\}$: $V_{\nu_0 \wedge (n+1)} = V_{\nu_0} = V_{\nu_0 \wedge n}$
  - On $\{\nu_0 > n\}$: We have $V_n > Z_n$, which by the backward induction formula means:
    $$V_n = \mathbb{E}(V_{n+1} | \mathcal{F}_n)$$
    (If $V_n > Z_n$, then $V_n = \max\{Z_n, \mathbb{E}(V_{n+1}|\mathcal{F}_n)\} = \mathbb{E}(V_{n+1}|\mathcal{F}_n)$)
- On $\{\nu_0 > n\}$:
  $$\mathbb{E}(V_{\nu_0 \wedge (n+1)} | \mathcal{F}_n) = \mathbb{E}(V_{n+1} \mathbf{1}_{\{\nu_0 = n+1\}} + V_{\nu_0 \wedge (n+1)} \mathbf{1}_{\{\nu_0 > n+1\}} | \mathcal{F}_n)$$
  $$= \mathbb{E}(V_{n+1} | \mathcal{F}_n) = V_n = V_{\nu_0 \wedge n}$$
- Combining both cases: $\mathbb{E}(V_{\nu_0 \wedge (n+1)} | \mathcal{F}_n) = V_{\nu_0 \wedge n}$

**Step 3: Verify $\nu_0 \leq N$**
- Since $V_N = Z_N$, we have $\nu_0 \leq N$ a.s., so $\nu_0 \in \mathcal{T}_{0,N}$

By the Characterization Theorem, $\nu_0$ is optimal.

**Interpretation:** Stop at the first time the value process equals the immediate reward—this is the earliest optimal exercise time.

**Theorem:** The stopping time $\nu_0$ satisfies:
$$V_0 = \mathbb{E}(Z_{\nu_0} | \mathcal{F}_0) = \sup_{\nu \in \mathcal{T}_{0,N}} \mathbb{E}(Z_\nu | \mathcal{F}_0)$$

---

## Doob Decomposition and Largest Optimal Stopping Time
*(Slides: Pages 42-43)*

**Doob Decomposition:** Any supermartingale $(X_n)$ can be uniquely decomposed as:

$$X_n = M_n - A_n$$

where:
- $(M_n)$ is a martingale
- $(A_n)$ is predictable, non-decreasing with $A_0 = 0$

**Proof of Doob Decomposition:**
Define $A_0 := 0$ and for $n \geq 1$:
$$A_n := \sum_{k=0}^{n-1} \left(X_k - \mathbb{E}(X_{k+1} | \mathcal{F}_k)\right)$$

Then $(A_n)$ is predictable (each $A_n$ is $\mathcal{F}_{n-1}$-measurable) and non-decreasing (since $X_k \geq \mathbb{E}(X_{k+1}|\mathcal{F}_k)$ by the supermartingale property).

Define $M_n := X_n + A_n$. Then:
$$\mathbb{E}(M_{n+1} | \mathcal{F}_n) = \mathbb{E}(X_{n+1} + A_{n+1} | \mathcal{F}_n) = \mathbb{E}(X_{n+1}|\mathcal{F}_n) + A_{n+1}$$
$$= \mathbb{E}(X_{n+1}|\mathcal{F}_n) + A_n + (X_n - \mathbb{E}(X_{n+1}|\mathcal{F}_n)) = X_n + A_n = M_n$$

Hence $(M_n)$ is a martingale.

**Application:** Let $(M_n)$, $(A_n)$ be the Doob decomposition of the value process $(V_n)$.

**Proposition:** The stopping time

$$\nu_{\max} = \begin{cases} N & \text{if } A_N = 0 \\ \inf\{n : A_{n+1} \neq 0\} & \text{otherwise} \end{cases}$$

is optimal and is the **largest optimal stopping time**.

**Proof:**
**Step 1: $\nu_{\max}$ is a stopping time**
- The set $\{A_{n+1} \neq 0\}$ is $\mathcal{F}_n$-measurable (since $A_{n+1}$ is predictable, hence $\mathcal{F}_n$-measurable)
- Thus $\{\nu_{\max} = n\} = \{A_1 = 0, \ldots, A_n = 0, A_{n+1} \neq 0\} \in \mathcal{F}_n$

**Step 2: $(V_{\nu_{\max} \wedge n})$ is a martingale**
- On $\{\nu_{\max} > n\}$: $A_{n+1} = 0$, so $A_1 = \cdots = A_{n+1} = 0$ (since $A$ is non-decreasing)
- This means $V_k = M_k$ for $k \leq n+1$ on this set
- Since $(M_n)$ is a martingale, $(V_{\nu_{\max} \wedge n})$ is a martingale

**Step 3: $V_{\nu_{\max}} = Z_{\nu_{\max}}$ a.s.**
- At $\nu_{\max}$: either $\nu_{\max} = N$ (and $V_N = Z_N$), or $A_{\nu_{\max}+1} \neq 0$ but $A_{\nu_{\max}} = 0$
- The increase in $A$ at time $\nu_{\max}+1$ means $V_{\nu_{\max}} > \mathbb{E}(V_{\nu_{\max}+1}|\mathcal{F}_{\nu_{\max}})$
- By backward induction: $V_{\nu_{\max}} = \max\{Z_{\nu_{\max}}, \mathbb{E}(V_{\nu_{\max}+1}|\mathcal{F}_{\nu_{\max}})\} = Z_{\nu_{\max}}$

By the Characterization Theorem, $\nu_{\max}$ is optimal.

**Step 4: $\nu_{\max}$ is the largest optimal stopping time**
- For any optimal $\nu^*$: $(V_{\nu^* \wedge n})$ is a martingale
- This implies $A_{\nu^* \wedge n} = 0$ for all $n$, hence $A_{\nu^*} = 0$
- Thus $\nu^* \leq \nu_{\max}$ a.s.

---

## Markovian Setting
*(Slides: Pages 45-49)*

When the reward process has the form $Z_n = f(n, X_n)$ where $(X_n)$ is a homogeneous Markov chain with transition kernel $P$:

**Theorem:** The Snell envelope satisfies $U_n = v(n, X_n)$ where:
- $v(N, x) = f(N, x)$
- $v(n, x) = \max\{f(n, x), P[v(n+1, \cdot)](x)\}$ for $0 \leq n \leq N-1$

Here $P[v](x) = \int_E v(y) P(x, dy)$ denotes the action of the transition kernel on the value function.

**Proof:** By backward induction.

*Base case ($n = N$):*
$$U_N = Z_N = f(N, X_N) = v(N, X_N)$$

*Induction step:* Assume $U_{n+1} = v(n+1, X_{n+1})$.

By the backward induction formula for the Snell envelope:
$$U_n = \max\{Z_n, \mathbb{E}(U_{n+1} | \mathcal{F}_n)\}$$

Using the induction hypothesis:
$$\mathbb{E}(U_{n+1} | \mathcal{F}_n) = \mathbb{E}(v(n+1, X_{n+1}) | \mathcal{F}_n)$$

By the Markov property (with respect to the natural filtration $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$):
$$\mathbb{E}(v(n+1, X_{n+1}) | \mathcal{F}_n) = \mathbb{E}(v(n+1, X_{n+1}) | X_n) = P[v(n+1, \cdot)](X_n)$$

Therefore:
$$U_n = \max\{f(n, X_n), P[v(n+1, \cdot)](X_n)\} = v(n, X_n)$$

completing the induction.

### Application: American Options in the Binomial Model
*(Slides: Pages 50-52)*

The **Cox-Ross-Rubinstein (binomial) model** consists of:
- Risky asset with $S_{n+1} = S_n \cdot u$ or $S_n \cdot d$ where $0 < d < u$
- Riskless asset with $S^0_n = (1+r)^n$

**No-arbitrage condition:** $d < 1+r < u$ (implies market completeness)

**American put pricing:** $P_n = P_{\text{am}}(n, S_n)$ where:

$$P_{\text{am}}(N, x) = (K - x)_+$$

$$P_{\text{am}}(n, x) = \max\left\{(K-x)_+, \frac{f(n+1, x)}{1+r}\right\}$$

with:

$$f(n+1, x) = q \cdot P_{\text{am}}(n+1, xd) + (1-q) \cdot P_{\text{am}}(n+1, xu)$$

and the risk-neutral probability:

$$q = \frac{u - 1 - r}{u - d}$$

---

## Dynkin Games in Discrete Time
*(Slides: Pages 53-63)*

### Game Formulation
*(Slides: Pages 53-56)*

**Setup:**
- Two adapted processes $(\xi_n)$, $(\zeta_n)$ with $\xi_n \leq \zeta_n$ and $\xi_N = \zeta_N$
- Player A chooses stopping time $\tau$; Player B chooses $\sigma$
- Game terminates at $\tau \wedge \sigma$

**Payoff:**

$$I(\tau, \sigma) = \xi_\tau \cdot \mathbf{1}_{\{\tau \leq \sigma\}} + \zeta_\sigma \cdot \mathbf{1}_{\{\sigma < \tau\}}$$

This is a **zero-sum game**: Player A receives $\mathbb{E}[I(\tau, \sigma)]$, Player B receives $-\mathbb{E}[I(\tau, \sigma)]$.

**Upper and Lower Values:**

$$\bar{V}_k := \operatorname{ess\,inf}_{\sigma \in \mathcal{T}_k} \operatorname{ess\,sup}_{\tau \in \mathcal{T}_k} \mathbb{E}[I(\tau, \sigma) | \mathcal{F}_k]$$

$$\underline{V}_k := \operatorname{ess\,sup}_{\tau \in \mathcal{T}_k} \operatorname{ess\,inf}_{\sigma \in \mathcal{T}_k} \mathbb{E}[I(\tau, \sigma) | \mathcal{F}_k]$$

Always $\underline{V}_k \leq \bar{V}_k$. If equality holds for all $k$, the game has a **value**.

A **saddle point** $(\tau^*, \sigma^*)$ satisfies:

$$V_k = \mathbb{E}[I(\tau^*, \sigma^*) | \mathcal{F}_k]$$

### Value and Saddle Point Theorem
*(Slides: Pages 57-63)*

**Theorem:** Under the assumptions $\xi_n \leq \zeta_n$, $\xi_N = \zeta_N$:

1. The game has a value computed by backward induction:

$$V_N = \xi_N = \zeta_N$$

$$V_k = \min\{\zeta_k, \max\{\xi_k, \mathbb{E}[V_{k+1} | \mathcal{F}_k]\}\}$$

2. The following stopping times form a saddle point:

$$\tau_k := \inf\{n \geq k : V_n = \xi_n\}$$

$$\sigma_k := \inf\{n \geq k : V_n = \zeta_n\}$$

**Proof:**

**Part 1: Properties of the value process**

*Claim 1:* $\xi_n \leq V_n \leq \zeta_n$ for all $n$.

*Proof of Claim 1:* By backward induction.
- At $n = N$: $V_N = \xi_N = \zeta_N$ ✓
- Induction step: Assume $\xi_{n+1} \leq V_{n+1} \leq \zeta_{n+1}$. Then:
  - $V_n = \min\{\zeta_n, \max\{\xi_n, \mathbb{E}(V_{n+1}|\mathcal{F}_n)\}\} \geq \min\{\zeta_n, \xi_n\} = \xi_n$
  - $V_n = \min\{\zeta_n, \max\{\xi_n, \mathbb{E}(V_{n+1}|\mathcal{F}_n)\}\} \leq \zeta_n$ ✓

**Part 2: Submartingale and supermartingale properties**

**Lemma (Submartingale property):** The stopped process $(V_{n \wedge \tau_k})_{k \leq n \leq N}$ is a submartingale.

*Proof:* On $\{\tau_k > n\}$, we have $V_n \neq \xi_n$, so $V_n > \xi_n$ (since $V_n \geq \xi_n$). Thus:
$$V_n = \min\{\zeta_n, \max\{\xi_n, \mathbb{E}(V_{n+1}|\mathcal{F}_n)\}\} = \min\{\zeta_n, \mathbb{E}(V_{n+1}|\mathcal{F}_n)\}$$
If $V_n < \mathbb{E}(V_{n+1}|\mathcal{F}_n)$, then $V_n = \zeta_n$, contradicting $\tau_k > n$ since then $\sigma_k \leq n$. Thus $V_n \leq \mathbb{E}(V_{n+1}|\mathcal{F}_n)$ on $\{\tau_k > n\}$.

**Lemma (Supermartingale property):** The stopped process $(V_{n \wedge \sigma_k})_{k \leq n \leq N}$ is a supermartingale.

*Proof:* On $\{\sigma_k > n\}$, we have $V_n \neq \zeta_n$, so $V_n < \zeta_n$. Thus:
$$V_n = \max\{\xi_n, \mathbb{E}(V_{n+1}|\mathcal{F}_n)\} \geq \mathbb{E}(V_{n+1}|\mathcal{F}_n)$$

**Part 3: Saddle point verification**

To show $(\tau_k, \sigma_k)$ is a saddle point, we verify:
$$\mathbb{E}(I(\tau_k, \sigma) | \mathcal{F}_k) \leq V_k \leq \mathbb{E}(I(\tau, \sigma_k) | \mathcal{F}_k)$$
for all stopping times $\tau, \sigma \in \mathcal{T}_k$.

*Upper bound:* Using the supermartingale property of $(V_{n \wedge \sigma_k})$:
$$V_k \geq \mathbb{E}(V_{\tau \wedge \sigma_k} | \mathcal{F}_k) \geq \mathbb{E}(I(\tau, \sigma_k) | \mathcal{F}_k)$$
(since $V_{\tau \wedge \sigma_k} \geq \xi_\tau \mathbf{1}_{\{\tau \leq \sigma_k\}} + \zeta_{\sigma_k} \mathbf{1}_{\{\sigma_k < \tau\}} = I(\tau, \sigma_k)$)

*Lower bound:* Using the submartingale property of $(V_{n \wedge \tau_k})$:
$$V_k \leq \mathbb{E}(V_{\tau_k \wedge \sigma} | \mathcal{F}_k) \leq \mathbb{E}(I(\tau_k, \sigma) | \mathcal{F}_k)$$

*Equality:* For $(\tau_k, \sigma_k)$: $(V_{n \wedge \tau_k \wedge \sigma_k})$ is both a sub- and supermartingale, hence a martingale. Thus:
$$V_k = \mathbb{E}(V_{\tau_k \wedge \sigma_k} | \mathcal{F}_k) = \mathbb{E}(I(\tau_k, \sigma_k) | \mathcal{F}_k)$$

**Key Lemmas (Summary):**
- $(V_n, k \leq n \leq \tau_k)$ is a submartingale
- $(V_n, k \leq n \leq \sigma_k)$ is a supermartingale

---

## References
*(Slides: Page 64)*

### Primary References

1. **Lamberton, D. & Lapeyre, B.** (2007). *Introduction to Stochastic Calculus Applied to Finance* (2nd ed.). Chapman and Hall/CRC.
   - Comprehensive treatment of stochastic calculus and option pricing

2. **Neveu, J.** (1975). *Discrete-Parameter Martingales*. North-Holland.
   - Original French edition: *Martingales à temps discret* (Masson, 1972)
   - Classical reference for discrete-time martingale theory

### Further Reading

3. **Peskir, G. & Shiryaev, A.** (2006). *Optimal Stopping and Free-Boundary Problems*. Birkhäuser.
   - Comprehensive monograph covering both discrete and continuous time

4. **Shiryaev, A.N.** (1978). *Optimal Stopping Rules*. Springer.
   - Foundational text on optimal stopping theory

5. **Karatzas, I. & Shreve, S.E.** (1998). *Methods of Mathematical Finance*. Springer.
   - Applications to American option pricing and hedging

6. **El Karoui, N.** (1981). "Les aspects probabilistes du contrôle stochastique." *Lecture Notes in Mathematics*, Vol. 876.
   - Seminal work on reflected BSDEs and optimal stopping

### Topics for Extended Study

- **Continuous-time optimal stopping** (Chapter II of the full course)
- **Continuous-time Dynkin games** (Chapter III of the full course)
- **Reflected Backward Stochastic Differential Equations (RBSDEs)**
- **Non-linear expectations and $g$-expectations**
- **Game options (Israeli options) in finance**

---

*This document summarizes Chapter 1 of the ST962 lecture notes on Optimal Stopping and Dynkin Games.*
