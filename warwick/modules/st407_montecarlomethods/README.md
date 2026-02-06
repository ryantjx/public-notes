# ST411 Monte Carlo Methods

## Exam
1.  **Monte Carlo Integration and Variance Reduction:**
    1.  Inversion and Transformation methods.
    2.  Rejection Sampling.
    3.  Importance Sampling.
    4.  Control and Antithetic Variates.
2.  **Markov Chain Theory:**
    1.  Discrete and General State Space definitions.
    2.  Irreducibility, Recurrence, and Ergodicity.
    3.  Detailed Balance and Reversibility.
3.  **MCMC Algorithms:**
    1.  The Gibbs Sampler (Systematic and Random scan).
    2.  Metropolis-Hastings (Random Walk and Independence Samplers).
    3.  Convergence Diagnostics and Effective Sample Size.

## Table of Contents
1. **Introduction**
   1. What are Monte Carlo Methods?
   2. Introductory examples
   3. A Brief History of Monte Carlo Methods
   4. Pseudo-random numbers
2. **Fundamental Concepts: Transformation, Rejection, and Reweighting**
   1. Transformation Methods
   2. Rejection Sampling
   3. Monte Carlo integration
   4. Rao-Blackwellization
   5. Control variates
   6. Antithetic variates
   7. Importance Sampling
3. **Markov Chains**
   1. Stochastic Processes
   2. Discrete State Space Markov Chains
   3. General State Space Markov Chains
   4. Selected Theoretical Results
   5. Further Reading
4. **The Gibbs Sampler**
   1. Introduction
   2. Algorithm
   3. The Hammersley-Clifford Theorem
   4. Convergence of the Gibbs sampler
5. **The Metropolis-Hastings Algorithm**
   1. Algorithm
   2. Convergence results
   3. The random walk Metropolis algorithm
   4. The (Metropolised) Independence Sampler
   5. Composing kernels: Mixtures and Cycles
6. **Diagnosing convergence**
   1. Practical considerations
   2. Tools for monitoring convergence
7. **Data Augmentation and Related Techniques**
   1. Data Augmentation and The Gibbs Sampler
   2. Data Augmentation and the Ising Model
   3. Universal Augmentation and Rejection Sampling
   4. Universal Augmentation and the Slice Sampler
8. **The Reversible Jump Algorithm**
   1. Bayesian multi-model inference
   2. Another look at the Metropolis-Hastings algorithm
   3. The Reversible Jump Algorithm
9.  **Simulated Annealing**
    1.  A Monte-Carlo method for finding the mode of a distribution
    2.  Minimising an arbitrary function
10. **Simulated Tempering and Related Methods**
    1.  The Basis of Tempering
    2.  Simulated Tempering
    3.  Parallel Tempering
11. **Current and Future Directions NOT EXAMINABLE**
    1. Ensemble-based Methods and Sequential Monte Carlo
    2. Pseudomarginal Methods and Particle MCMC
    3. Approximate Approximate Methods
    4. Quasi-Monte Carlo
    5. Hamiltonian/Hybrid MCMC
    6. Methods for Big Data

---

## 1. Introduction

### Monte Carlo Integration
To estimate a quantity $\pi$, we express it as an expectation $\mathbb{E}[\varphi(X)]$ and approximate it using sample averages.
> **Definition 1.1: Monte Carlo Estimator**
> If $X_1, \dots, X_n$ are i.i.d. samples, the estimator $\hat{\pi}_n$ converges almost surely to $\pi$ by the Strong Law of Large Numbers. The error order is typically $\mathcal{O}_{\mathbb{P}}(n^{-1/2})$ regardless of dimension, mitigating the curse of dimensionality.

### Pseudo-Random Numbers
> **Algorithm 1.1: Linear Congruential Generator**
> Defined by $Z_i = (aZ_{i-1} + c) \mod M$ and $X_i = Z_i/M$. These generators can suffer from "crystalline" properties where points lie on a finite number of hyperplanes.

---

## 2. Fundamental Concepts

### Transformation Methods
> **Theorem 2.1: Inversion Method**
> Let $U \sim U[0,1]$ and $F$ be a CDF. Then $X = F^{-}(U)$ has CDF $F$, where $F^{-}(u) := \inf\{x : F(x) \geq u\}$ is the generalized inverse.

### Rejection Sampling
Used when sampling from $f$ is difficult, but a bounding density $g$ is available such that $f(x) \leq M \cdot g(x)$.
> **Algorithm 2.1: Rejection Sampling**
> 1. Draw $X \sim g$.
> 2. Accept $X$ with probability $\frac{f(X)}{M \cdot g(X)}$.
The number of trials until acceptance is geometrically distributed with mean $M$.

### Variance Reduction
**Rao-Blackwellization**
> **Proposition 2.2**
> If $X=(X^{(1)}, X^{(2)})$ and we can compute $\mathbb{E}[\varphi(X)|X^{(2)}]$, then the estimator $\hat{\varphi}_{RB}^n = \frac{1}{n}\sum \mathbb{E}[\varphi(X)|X_i^{(2)}]$ has variance $\mathbb{V}ar(\hat{\varphi}_{RB}^n) \leq \mathbb{V}ar(\bar{\varphi}_{MC}^n)$.

**Control Variates**
> **Proposition 2.3**
> Using a function $\psi$ with known expectation $\bar{\psi}$, define $\hat{\varphi}_{CV} = \varphi(X) - C(\psi(X) - \bar{\psi})$. The optimal $C^*$ minimizing variance is $C^* = \frac{\mathbb{C}ov[\varphi(X), \psi(X)]}{\mathbb{V}ar[\psi(X)]}$.

**Importance Sampling (IS)**
> **Theorem 2.2: IS Identity**
> $$\mathbb{E}_f[\varphi(X)] = \int \varphi(x) \frac{f(x)}{g(x)} g(x) dx = \mathbb{E}_g\left[ w(X)\varphi(X) \right]$$ 
> where $w(x) = f(x)/g(x)$. The optimal proposal minimizing variance is $g^*(x) \propto |\varphi(x)|f(x)$.

---

## 3. Markov Chains

### Discrete State Space
> **Definition 3.6: Invariant Distribution**
> A distribution $\mu$ is invariant for kernel $K$ if $\mu K = \mu$.

> **Proposition 3.3: Detailed Balance**
> If $\mu_x K_{xy} = \mu_y K_{yx}$ for all $x, y$, then $\mu$ is invariant and the chain is reversible.

### General State Space
**Irreducibility and Small Sets**
> **Definition 3.8: $\phi$-Irreducibility**
> A chain is $\phi$-irreducible if for every set $A$ with $\phi(A) > 0$, there exists $t$ such that $K^t(x, A) > 0$ for all $x$.

> **Definition 3.10: Small Sets**
> A set $C$ is $(\nu, s, \epsilon)$-small if $K^s(x, A) \geq \epsilon \nu(A)$ for all $x \in C$. These sets replace individual states in continuous space analysis.

**Ergodic Theorems**
> **Theorem 3.2: Strong Law of Large Numbers**
> For a $\phi$-irreducible, Harris recurrent chain with invariant distribution $\mu$:
> $\lim_{t \to \infty} \frac{1}{t} \sum_{i=1}^t \varphi(\xi_i) \to \int \varphi(x)\mu(x)dx$ almost surely.

---

## 4. The Gibbs Sampler

### Algorithm and Theory
The Gibbs sampler generates a Markov chain by sampling from full conditional distributions.
> **Algorithm 4.1: Systematic Scan Gibbs**
> At iteration $t$, for $j=1 \dots p$: 
> 1. Draw $X_j^{(t)} \sim f_{X_j|X_{-j}}(\cdot | X_1^{(t)}, \dots, X_{j-1}^{(t)}, X_{j+1}^{(t-1)}, \dots, X_p^{(t-1)})$

> **Theorem 4.1: Hammersley-Clifford**
> If the positivity condition holds (support of joint density is Cartesian product of marginal supports), the joint distribution is uniquely determined by the full conditionals.

> **Proposition 4.2: Convergence**
> If the positivity condition is satisfied, the Gibbs sampler yields an irreducible, recurrent Markov chain with invariant distribution equal to the target joint distribution.

---

## 5. The Metropolis-Hastings (MH) Algorithm

### Algorithm
MH allows sampling using "local updates" via a proposal distribution $q$.
> **Algorithm 5.1: Metropolis-Hastings**
> 1. Propose $X \sim q(\cdot | X^{(t-1)})$.
> 2. Accept $X$ with probability $\alpha = \min\left\{1, \frac{f(X)q(X^{(t-1)}|X)}{f(X^{(t-1)})q(X|X^{(t-1)})}\right\}$.

### Special Cases
**Random Walk Metropolis**
> **Definition**
> Uses a symmetric proposal $q(x|y) = g(x-y)$ where $g$ is symmetric. The acceptance ratio simplifies to $\min\{1, f(X)/f(X^{(t-1)})\}$. Optimal scaling often targets acceptance rates around 0.234.

**Independence Sampler**
> **Definition**: Proposal $q(x|y) = q(x)$ is independent of the current state.

**Uniformly ergodic**
> **Proposition 5.6:** If $f(x)/q(x) \le M < \infty$, the kernel is uniformly ergodic.

### Composing Kernels
> **Mixtures and Cycles**
> Transitions can be combined by cycling ($K^{\circ}$) or mixing ($K^{+}$) multiple kernels. If component kernels are invariant to $f$, the composition is also invariant. If one kernel is uniformly ergodic, the composition is uniformly ergodic.

---

## 6. Diagnosing Convergence

### Tools and Concepts
**Burn-in and Thinning**
> **Concepts**
> Burn-in: Discarding initial iterations $T_0$ to remove dependence on starting values.
> Thinning: Keeping every $m$-th sample to reduce autocorrelation, though variance of the mean does not improve compared to the full chain.

Autocorrelation
Effected Jump Size (EJS)

**Effective Sample Size (ESS)**
> **Definition: ESS**
> The size of an i.i.d. sample required to obtain the same variance as the MCMC estimator.
> $$T_{ESS} = \frac{T}{1 + 2\sum_{\tau=1}^{\infty} \rho(\tau)}$$
> where $\rho(\tau)$ is the autocorrelation at lag $\tau$.

**Diagnostics**
> **Kolmogorov-Smirnov Test**
> Used informally to compare distributions of different segments of the chain (e.g., first third vs last third) to detect non-stationarity.

> **Riemann Sums (Control Variate)**
> For 1D densities with known normalization, check if 
> $$\sum (X^{[t]} - X^{[t-1]})f(X^{[t]}) \approx 1$$

## 7. Data Augmentation

**Core concept: Demarginilazation**
The fundamental principle of data augmentation is to simplify the sampling of a complex target distribution $f(x)$ by introducing auxiliary variables $z$. We consruct a joint distribution $f(x, z)$ such that the marginal distribution over $x$ recovers the original target $f(x)$.

$$f(x) = \int f(x,z)dz$$

By sampling from the augmented joint distribution $(X, Z)$ and discarding the auxiliary variables $Z$, we obtain samples from the original target distribution $f(x)$. This is often done because the conditional distributions $f(x|z)$ and $f(z|x)$ are **easier to sample** from than the marginal distribution $f(x)$ alone.

### 7.1 Data Augmentation and The Gibbs Sampler
**Purpose:** Derive analytic full conditional distributions by introducing latent variables, enabling Gibbs sampling in complex models. Making conditionals easier to sample.

Gibbs sampling is only feasible when we can sample easily from the full conditional distributions. However, in many complex models, these conditionals may not have a closed-form or may be difficult to sample from directly. 

Data augmentation introduces a technique that can help achieve full conditionals that are easier to sample from: **Demarginilazation**. We introduce a set of auxiliary random variables $(Z_1, Z_2, \ldots, Z_r)$ such that $f$ is the marginal density of a joint distribution $(X_1, \ldots, X_p, Z_1, \ldots, Z_r)$.

$$f(x_1, \ldots, x_p) = \int f(x_1, \ldots, x_p, z_1, \ldots, z_r) d(z_1, \ldots, z_r)$$

#### Example: Mixture of Gaussians

### 7.2 Data Augmentation and the Ising Model
Decouple dependencies in the Ising model using auxiliary bond variables that conditionally depend on spins, breaking strong correlations and enabling faster traversal than single-site updates.

1. Graph and Model Definitions
   1. Definition (Graph): A graph has vertices $\mathcal{V}$ and edges $\mathcal{E}$ connecting vertex pairs.
   2. Definition (Ising Model): Spins $X_i\in\{-1,+1\}$ on each $v_i\in\mathcal{V}$ with distribution
      $$f(x_1,\dots,x_m)=\frac{1}{Z}\exp\Big(J\sum_{(i,j)\in\mathcal{E}} x_i x_j\Big).$$
   3. Interaction Regimes:
      1. $J>0$ (ferromagnetic) favors equal neighbors.
      2. $J<0$ (antiferromagnetic) favors unequal neighbors.
      3. $J=0$ independent spins.
   4. Mixing Issue: Single-site Gibbs flips one spin per step → slow for large $J$.
   5. Cluster Motivation: Bonds permit flipping whole like-spin components.

2. Rewriting the Ising Distribution
   1. Standard Form: $$f(x)=\frac{1}{Z}\exp\Big(J\sum_{(i,j)\in\mathcal{E}} x_i x_j\Big).$$
   2. Indicator Identity: $x_i x_j = 2\mathbb{I}(x_i=x_j)-1$.
   3. Substitute: $$f(x)=\frac{1}{Z}\exp\Big(2J\sum \mathbb{I}(x_i=x_j)-J|\mathcal{E}|\Big).$$
   4. Absorb Constant: $Z'=Z e^{J|\mathcal{E}|}$ ⇒ $$f(x)=\frac{1}{Z'}\exp\Big(2J\sum_{(i,j)\in\mathcal{E}}\mathbb{I}(x_i=x_j)\Big).$$

3. Joint Distribution with Auxiliary Bonds
   1. Goal: Add $u_{ij}$ to enable cluster flips.
   2. Conditional Bonds: $$u_{ij}|x \sim \text{Bernoulli}(\rho\,\mathbb{I}(x_i=x_j)),\quad \rho=1-e^{-2J}.$$ If $x_i\neq x_j$ then $u_{ij}=0$.
   3. Conditional Density: $$f(u|x)=\prod_{x_i=x_j}[\mathbb{I}(u_{ij}=1)\rho+\mathbb{I}(u_{ij}=0)(1-\rho)]\prod_{x_i\neq x_j}\mathbb{I}(u_{ij}=0).$$
   4. Unnormalized Joint: $$f(x,u)\propto\exp\Big(2J\sum\mathbb{I}(x_i=x_j)\Big)f(u|x).$$
   5. Edge Partition:
      1. $E_\Delta=\{(i,j):x_i\neq x_j\}$
      2. $E_0=\{(i,j):x_i=x_j, u_{ij}=0\}$
      3. $E_1=\{(i,j):x_i=x_j, u_{ij}=1\}$
      Total like edges $=|E_0|+|E_1|$.
   6. Exponential Simplification: $\rho=1-e^{-2J}\Rightarrow e^{2J}=(1-\rho)^{-1}$ ⇒ $$\exp\Big(2J\sum\mathbb{I}(x_i=x_j)\Big)=(1-\rho)^{-(|E_0|+|E_1|)}.$$
   7. Rearranged Joint: $$f(x,u)\propto(1-\rho)^{-(|E_0|+|E_1|)}\rho^{|E_1|}(1-\rho)^{|E_0|}\prod_{u_{ij}=1}\mathbb{I}(x_i=x_j).$$ Using $(1-\rho)^{|\mathcal{E}|}$ gives $$f(x,u)\propto(1-\rho)^{|E_\Delta|+|E_0|}\rho^{|E_1|}\prod_{u_{ij}=1}\mathbb{I}(x_i=x_j).$$
   8. Interpretation: Depends on bonded vs non-bonded counts with constraint of equal spins on bonded edges.

4. Swendsen-Wang Algorithm (Block Gibbs)
   1. Target: $$f(x,u)\propto(1-\rho)^{|E_\Delta|+|E_0|}\rho^{|E_1|}\prod_{u_{ij}=1}\mathbb{I}(x_i=x_j).$$
   2. Step A (Bond Sampling): For each edge $(i,j)$ sample $$U_{ij}\sim \text{Bernoulli}(\rho\,\mathbb{I}(x_i=x_j)).$$
   3. Step B (Cluster Flip): Identify connected components using edges with $U_{ij}=1$.
   4. Assign Spin: For each component draw $s\sim\text{Uniform}\{-1,+1\}$ and set all spins in component to $s$.
   5. Repeat: Iterate A–D to produce the Markov chain.

5. Summary of Benefits
   1. Enables global moves crossing energy barriers.
   2. Preserves original Ising marginal via augmentation.
   3. Improves mixing for large positive $J$.


> **Algorithm 7.1: The Swendsen-Wang Algorithm**
> Extended target: $$f(x,u)\propto(1-\rho)^{|E_{\Delta}|+|E_{0}|}\rho^{|E_{1}|}\prod_{(i,j):u_{ij}=1}\mathbb{I}(x_{i}=x_{j}).$$
> Steps each iteration:
> 1. Sample bonds $U|X$ via Bernoulli $(\rho\,\mathbb{I}(x_i=x_j))$.
> 2. Form clusters from edges with $U_{ij}=1$.
> 3. Flip each cluster to a uniform spin in $\{-1,+1\}$.

### 7.3 Universal Augmentation and Rejection Sampling
Theoretical reinterpretation of Rejection Sampling as a form of importance sampling on the extended space created by data augmentation.

**Generic Augmentation Scheme**
Given any density $f(\bold{x})$, define 
$$\bar{f}(\bold{x},u) = f(\bold{x}) \cdot \bar{f}_{U|X} (u|\bold{x})$$
where $\bar{f}_{U|X} (u|\bold{x}) = U[0, f(\bold{x})]$, then 
$$\bar{f}(\bold{x}, u) = \mathbb{I}_{[0, f(\bold{x})]}(u)$$

Idea: Introduce auxiliary variable $U$ uniformly distributed between $0$ and $f(\bold{x})$. The marginal over $\bold{x}$ recovers the original density $f(\bold{x})$.

> **Proposition 7.1 Rejection Sampling is the self-normalized importance sampling on an Extended Space**
> - Given a distribution of interest $f$, define $\bar{f}(\bold{x},u) = \mathbb{I}_{[0, f(\bold{x})]}(u)$
> - Given a proposal $g(\bold{x})$ and constant $M$ such that $f(\bold{x}) \leq M g(\bold{x})$ or $M \geq \sup_{\bold{x}} \frac{f(\bold{x})}{g(\bold{x})}$,
> - Define the extended proposal distribution $\bar{g}(\bold{x},u) = \frac{1}{M} g(\bold{x}) \mathbb{I}_{[0, M g(\bold{x})]}(u)$.
> - Given an (integrable) function $\varphi:\mathcal{X} \to \mathbb{R}$, the self-normalized importance sampling estimator on the extended space is $\mathbb{E}_{\bar{f}} [\varphi(\bold{X})] \equiv \mathbb{E}_f [\varphi(\bold{X})]$  is the standard rejection sampling estimator obtained using g as a proposal distribution and M as a bounding constant.

*Proof:*
Sampling from $\bar{g}(\bold{x},u)$: and importance weight to target $\bar{f}(\bold{x},u)$ gives the importance weight of the form:
$$w(\bold{x}, u) = \frac{\bar{f}(\bold{x}, u)}{\bar{g}(\bold{x}, u)} = \frac{\mathbb{I}_{[0, f(\bold{x})]}(u)}{\frac{1}{M} \mathbb{I}_{[0, M g(\bold{x})]}(u)} = M \cdot \mathbb{I}_{[0, f(\bold{x})]} (u)$$

and by construction $\mathbb{I}_{[0, f(\bold{x})]}(u) \neq 0 \rightarrow \mathbb{I}_{[0, M \cdot g(\bold{x})]}(u) = 1$ i.e. $0\leq u \leq f(\bold{x}) \leq M \cdot g(\bold{x})$.

The self-normalized importance sampling estimator leads to an estimator:
$$
\hat{\varphi}_{SNIS}^N = \mathbb{E}[\varphi(X)] 
= \frac{\sum_{i=1}^n w(\bold{X}^{(i)}, U^{(i)}) \varphi(\bold{X}^{(i)})}{\sum_{j=1}^n w(\bold{X}^{(j)}, U^{(j)})}
= \frac{\sum_{i=1}^n \mathbb{I}_{[0, f(\bold{X}^{(i)})]}(U^{(i)}) \varphi(\bold{X}^{(i)})}{\sum_{j=1}^n \mathbb{I}_{[0, f(\bold{X}^{(j)})]}(U^{(j)})}
= \frac{\sum_{i : U^{(i)} \leq f(\bold{X}^{(i)})} \varphi(\bold{X}^{(i)})}{|{i : U^{(i)} \leq f(\bold{X}^{(i)})}|}
$$

where $(\bold{X}_i, U_i) \sim \bar{g}(\bold{x},u)$ i.i.d. for $i=1,\ldots,n$. This is also known the sample mean of $\varphi(\bold{X})$ over accepted samples in rejection sampling and is equaivalent to the rejection sampling estimator with $M$ accepted samples.

> **Corollary 7.1: Variance of Importance Sampling Weights vs. Rejection Sampling (Augmented Space)**
> Standard importance sampling has lower weight variance than the augmented importance sampling interpretation of rejection sampling:
> $$\mathbb{V}ar_g \left[\frac{f(\bold{X})}{g(\bold{X})}\right] \leq \mathbb{V}ar_{\bar{g}} \left[ \frac{\bar{f}(\bold{X}, U)}{\bar{g}(\bold{X}, U)}\right]$$
> This shows that while rejection sampling can be viewed as importance sampling on an extended space, direct importance sampling is more efficient in terms of weight variance.

*Proof:*
For standard importance sampling with $\bold{X} \sim g(\bold{x})$:
$$\mathbb{V}ar_g\left[\frac{f(\bold{X})}{g(\bold{X})}\right] = \mathbb{E}_g\left[\left(\frac{f(\bold{X})}{g(\bold{X})}\right)^2\right] - 1 = \int \frac{f^2(\bold{x})}{g(\bold{x})}d\bold{x} - 1$$

For the augmented space with $(\bold{X}, U) \sim \bar{g}(\bold{x},u)$, the weight is $w(\bold{X}, U) = M \cdot \mathbb{I}_{[0, f(\bold{X})]}(U)$:
$$\mathbb{E}_{\bar{g}}[w^2] = M^2 \cdot \mathbb{P}_{\bar{g}}(U \leq f(\bold{X})) = M^2 \cdot \int \frac{f(\bold{x})}{Mg(\bold{x})} g(\bold{x})d\bold{x} = M$$

Since $\mathbb{E}_{\bar{g}}[w] = 1$, we have:
$$\mathbb{V}ar_{\bar{g}}[w] = M - 1$$

By Jensen's inequality applied to the convex function $x^2$ and the fact that $M = \sup_{\bold{x}} \frac{f(\bold{x})}{g(\bold{x})}$:
$$\int \frac{f^2(\bold{x})}{g(\bold{x})}d\bold{x} = \int f(\bold{x}) \cdot \frac{f(\bold{x})}{g(\bold{x})}d\bold{x} \leq M \int f(\bold{x})d\bold{x} = M$$

Therefore: $\mathbb{V}ar_g\left[\frac{f(\bold{X})}{g(\bold{X})}\right] = \int \frac{f^2(\bold{x})}{g(\bold{x})}d\bold{x} - 1 \leq M - 1 = \mathbb{V}ar_{\bar{g}}[w]$


### 7.4 Universal Augmentation and the Slice Sampler
Algorithm that replaces "reject" step of rejection sampling with sampling from the "slice" defined by an auxiliary variable, , eliminating the need to find a bounding envelope or tune a proposal distribution. General purpose sampler.

> **Algorithm 7.2: The Slice Sampler**
> 1. Initialize $X^{(0)}, U^{(0)}$.
> 2. For $t=1,2,\ldots$:
>    1. Draw $\bold{X}^{(t)} \sim \bar{f}_{\bold{X}|U} (\cdot | U^{(t - 1)})$
>    2. Draw $U^{(t)} \sim \bar{f}_{U|\bold{X}} (\cdot | \bold{X}^{(t)})$
>       where $\frac{1}{f(\bold{X})} \mathbb{I}_{[0, f(\bold{X})]} (u) = (U|X) \sim U[0, f(X)]$$

To implement the slice sampler, we alternate sampling from the two conditional distributions derived from the augmented joint distribution $\bar{f}(\bold{x}, u) = \mathbb{I}_{[0, f(\bold{x})]}(u)$.
$$\bar{f}_{\bold{X}|U}(\bold{x} | u) \propto \bar{f}(\bold{x},u) = \mathbb{I}_{[0, f(\bold{x})]}(u)$$
$$\bar{f}_{U|\bold{X}}(u | \bold{x}) = \frac{\bar{f}(\bold{x},u)}{\int \bar{f}(\bold{x},u) dx'} = \frac{\mathbb{I}_{[0, f(\bold{x})]}(u)}{\int \mathbb{I}_{[0, f(\bold{x'})]}(u) dx'} = \frac{\mathbb{I}_{[0, f(\bold{x})]}(u)}{f(\bold{x})}$$

i.e. $\bar{f}_{U|\bold{X}} (u|\bold{X})$ is uniform over *level sets* of $f(\bold{X})$. That is letting $L(u) \coloneqq \{\bold{x} : f(\bold{x}) \geq u\}, \bar{f}_{\bold{X} | U}(\bold{x} | u) \propto \mathbb{I}_{L(u)}(\bold{x})$

The second full conditional distribution is straightforward to simulate from:

$$\bar{f}_{U|\bold{X}} (u|\bold{X}) = \frac{1}{f(\bold{X})} \mathbb{I}_{[0, f(\bold{X})]} (u)$$

**Definition: Level Sets**

A level set is the region where a function takes on values greater than or equal to a specific threshold.

For a function $f:\mathcal{X} \to \mathbb{R}$ and a value $u \in \mathbb{R}$, the level set is:
$$L(u) = \{\bold{x} \in \mathcal{X} : f(\bold{x}) \geq u\}$$

> **Algorithm 7.3: Coordinate-wise Slice Sampler**
>
> Starting with $(X_{1}^{(0)}, \dots, X_{p}^{(0)}, U^{(0)})$, iterate for $t=1, 2, \dots$
>
> 1.  **Update State Components:**
>     For $j = 1, \dots, p$
>     - Draw $X_{j}^{(t)} \sim \overline{f}_{X_{j}|X_{-j}, U}(\cdot \mid X_{1}^{(t)}, \dots, X_{j-1}^{(t)}, X_{j+1}^{(t-1)}, \dots, X_{p}^{(t-1)}, U^{(t-1)})$.
>     - $\ldots$
>     - Draw $X_{p}^{(t)} \sim \overline{f}_{X_{p}|X_{-p}, U}(\cdot \mid X_{1}^{(t)}, \dots, X_{p-1}^{(t)}, U^{(t-1)})$.
>     >  *(Note: This corresponds to sampling uniformly from the set $L_j(U^{(t-1)} | X_{-j}) = \{x_j : f(X_{1}^{(t)}, \dots, x_j, \dots, X_{p}^{(t-1)}) \ge U^{(t-1)}\}$.)*
>
> 2.  **Update Auxiliary Variable:** Draw $U^{(t)} \sim \overline{f}_{U|X}(\cdot \mid X^{(t)})$
>     *(Note: This corresponds to $U^{(t)} \sim U[0, f(X^{(t)})]$)*

> **Algorithm 7.4: Metropolised Slice Sampler**
>
> Starting with $(X^{(0)}, U^{(0)})$, iterate for $t=1, 2, \dots$
>
> 1.  **Propose New State:** Draw $X \sim q(\cdot \mid X^{(t-1)}, U^{(t-1)})$.
>
> 2.  **MH Step:** Compute the acceptance probability:
>     $$\alpha(X \mid X^{(t-1)}, U^{(t-1)}) = \min \left\{ 1, \frac{\overline{f}(X, U^{(t-1)}) q(X^{(t-1)} \mid X, U^{(t-1)})}{\overline{f}(X^{(t-1)}, U^{(t-1)}) q(X \mid X^{(t-1)}, U^{(t-1)})} \right\}$$
>     With probability $\alpha$, *accept* and set $X^{(t)} = X$. Otherwise, set $X^{(t)} = X^{(t-1)}$.
>     *(Note: Since $\overline{f}(x,u) \propto \mathbb{I}_{[0, f(x)]}(u)$, the target density is zero if $f(X) < U^{(t-1)}$.)*
>
> 3.  **Update Auxiliary Variable:** Draw $U^{(t)} \sim \overline{f}_{U|X}(\cdot \mid X^{(t)})$
