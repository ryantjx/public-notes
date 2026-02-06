# ST413 Bayesian Statistics and Decision Theory 

# Introduction
**Module:** Bayesian Statistics and Decision Theory (ST301/ST413) 
**Instructor:** Dr. Ritabrata Dutta

This module serves as a "tool kit" to assist decision-makers in constructing strategies. The primary focus is on finite discrete probability models, though absolutely continuous problems are also covered. A Bayesian approach involves building probability models to draw inferences, evaluate hypotheses, and support decision-making when facing practical problems.

#### Course Structure
The content is structured into the following chapters:
* **1. Introduction**
* **2. Frequentist vs Subjective probability**
* **3. Bayesian Statistics**
* **4. Introduction to Decision Analysis**
* **5. Statistical Decision Theory**
* **6. Bayesian Prediction**
* **7. Bayesian networks**
* **8. Bayesian analysis of Bayesian networks**
* **9. Utility theory**
* **10. Decision Trees**
* **11. Causality** (ST413 only)

#### Reference Textbooks
The lecture notes and exercise sheets are designed to be self-contained and cover all material required for the exam. However, the following textbooks are recommended for support:

* **Ghosh, Delampady, Samanta (2006)**: *"An Introduction to Bayesian Analysis: Theory and Methods"*, Springer Texts in Statistics.
* **Smith JQ (2010)**: *"Bayesian Decision Analysis"*, Cambridge University Press.
    * *Note:* This book covers all course material and includes further material on practical spin-offs. It is particularly useful for students interested in becoming competent in Bayesian Decision Analysis or applying these ideas in the future.

---

## Notes Checklist
0. Foundations (Ch. 1–2)
 - 0.1 Subjective probability & coherence
     - [ ] Coherence (avoid Dutch Book).
     - [ ] Probability axioms as rational beliefs.
 - 0.2 Bayesian update mechanics
     - [ ] Prior, likelihood, posterior formula.
     - [ ] Normalizing constant interpretation.
 - 0.3 Conjugate priors portfolio
     - [ ] Beta-Binomial updating.
     - [ ] Dirichlet-Multinomial counts.
     - [ ] Normal-Normal posterior parameters.

1. Statistical Decision Theory (Ch. 3 / 5)
 - 1.1 Loss functions
     - [ ] Squared error → posterior mean.
     - [ ] Absolute error → posterior median.
     - [ ] 0-1 loss → MAP/posterior mode.
 - 1.2 Bayes decisions
     - [ ] Posterior expected loss minimization.

2. Bayesian Learning & Model Selection (Ch. 4)
 - 2.1 Naive Bayes model
     - [ ] Conditional independence assumption.
     - [ ] Parameter count reduction.
 - 2.2 Bayes factors
     - [ ] Marginal likelihood integration.
     - [ ] Model comparison interpretation.

3. Bayesian Networks (Ch. 7)
 - 3.1 Graph structure essentials
     - [ ] Factorization via parents.
     - [ ] d-separation conditions.
     - [ ] Markov blanket composition.
 - 3.2 Graph transformations
     - [ ] Skeleton & moral graph.
     - [ ] v-structures & Markov equivalence.

4. BN Inference & Learning (Ch. 8)
 - 4.1 Exact inference pipeline
     - [ ] Moralization.
     - [ ] Triangulation (chordal graph).
     - [ ] Clique identification.
     - [ ] Junction tree + running intersection.
     - [ ] Message passing (belief propagation).
 - 4.2 Parameter independence
     - [ ] Global vs local independence.
     - [ ] Dirichlet/Beta conjugate CPT updates.

5. Bayesian Prediction (Ch. 6)
 - 5.1 Predictive distribution integral.
 - 5.2 Bayes predictor under squared loss.
 - 5.3 Predictive credible intervals.

6. Calibration & Scoring Rules (Ch. 7 Utility aspects)
 - 6.1 Empirical calibration test.
 - 6.2 Proper scoring rules (Brier, Log).
 - 6.3 Absolute loss non-proper.
 - 6.4 Brier score decomposition & recalibration.

7. Utility Theory & Decision Analysis (Ch. 9 / 4)
 - 7.1 Utility functions & expected utility.
 - 7.2 Decision framing & dominance.
 - 7.3 Sensitivity analysis basics.

8. Decision Trees (Ch. 10)
 - 8.1 Tree construction (chance vs decision nodes).
 - 8.2 Backward induction on trees.
 - 8.3 Value of information concept.

9. Causality (Ch. 11)
 - 9.1 Causal DAG vs BN.
 - 9.2 Interventions / do-operator.
 - 9.3 Identifiability & causal effect criteria.

---

### I. Foundations of Bayesian Inference (Chapters 1 & 2)

**Subjective Probability**
Bayesian statistics treats probability as a degree of belief rather than a relative frequency. These beliefs must be **coherent** (adhere to probability axioms) to avoid a "Dutch Book" (a scenario of guaranteed loss).

**The Bayesian Update**
Inference is based on updating a prior distribution $\pi(\theta)$ regarding a parameter $\theta$ using the likelihood of observed data $p(x|\theta)$ to obtain the posterior distribution $\pi(\theta|x)$:
$$\pi(\theta|x) = \frac{p(x|\theta)\pi(\theta)}{\int p(x|\theta)\pi(\theta)d\theta} \propto p(x|\theta)\pi(\theta)$$

**Conjugate Distributions**
A family of priors is conjugate if the posterior belongs to the same family. Key examples include:
* **Beta-Binomial:** For data $x \sim Bi(N, \theta)$ and prior $\theta \sim Be(\alpha, \beta)$, the posterior is $\theta|x \sim Be(\alpha + x, \beta + N - x)$.
* **Dirichlet-Multinomial:** For multinomial data, the conjugate prior is the Dirichlet distribution.
* **Normal-Normal:** For $x \sim \mathcal{N}(\theta, \sigma^2)$ with known $\sigma^2$, a Normal prior yields a Normal posterior.

---

### II. Statistical Decision Theory (Chapter 3)

Bayesian decision theory dictates choosing a decision $d \in \mathcal{D}$ that minimizes the **posterior expected loss** (or maximizes expected utility).

**Loss Functions & Optimal Estimators**
Given a loss function $L(d, \theta)$, the Bayes decision $d^*$ minimizes $\mathbb{E}[L(d, \theta) | x]$. Common mappings include:
* **Squared Error Loss** $L(d, \theta) = (d - \theta)^2 \rightarrow$ Posterior Mean $\mathbb{E}[\theta|x]$.
* **Absolute Error Loss** $L(d, \theta) = |d - \theta| \rightarrow$ Posterior Median.
* **0-1 (Step) Loss** $\rightarrow$ Posterior Mode (MAP).

---

### III. Bayesian Learning & Model Selection (Chapter 4)

**Naive Bayes**
Assumes observational variables $X_1, \dots, X_m$ are conditionally independent given the class/parameter $I$:
$$P(X=x|I=i) = \prod_{j=1}^m P(X_j=x_j|I=i)$$
This reduces the number of parameters required for estimation.

**Bayes Factors**
For model selection between $M_1$ and $M_2$, we compare the marginal likelihoods (evidence). The Bayes Factor $K$ is:
$$K = \frac{p(x|M_1)}{p(x|M_2)} = \frac{\int p(x|\theta_1, M_1)\pi(\theta_1|M_1)d\theta_1}{\int p(x|\theta_2, M_2)\pi(\theta_2|M_2)d\theta_2}$$

---

### IV. Bayesian Networks (Chapters 5 & 6)

A Bayesian Network (BN) represents a joint probability distribution via a Directed Acyclic Graph (DAG).

#### 1. DAG Terminology and Structure
* **Factorization:** The joint density factorizes according to the graph structure:
    $$p(x_1, \dots, x_n) = \prod_{i=1}^n p(x_i | \text{parents}(x_i))$$
* **d-separation:** A criterion to determine if variables sets $A$ and $C$ are independent given $B$. $B$ d-separates $A$ from $C$ if it blocks all paths. A path is blocked if it contains a chain/fork with the middle node in $B$, or a collider (inverted fork) where the middle node (and its descendants) are *not* in $B$.
* **Markov Blanket:** The set $mb(A)$ (parents, children, and children's other parents) renders $A$ independent of the rest of the graph.
* **Skeleton:** The undirected graph obtained by removing arrowheads from the DAG.
* **Moral Graph:** Obtained by "marrying" (connecting) unmarried parents of a common child and then dropping edge directions.
* **Markov Equivalence:** Two DAGs are equivalent (represent the same independence assertions) if they have the same skeleton and the same "v-structures" (unmarried parents).

#### 2. Computational Methods for Propagation (Inference)
To perform exact inference, the DAG is transformed into a structure suitable for local computation:
1.  **Moralization:** Convert DAG to undirected Moral Graph.
2.  **Triangulation:** Add edges to ensure the graph is **chordal** (or decomposable). This means every cycle of length $\ge 4$ has a chord.
3.  **Clique Identification:** Identify maximal cliques (subsets where every node is connected to every other).
4.  **Junction Tree:** Construct a tree of cliques satisfying the **running intersection property** (if a node is in two cliques, it is in all cliques on the path between them).
5.  **Propagation:** Information is passed between cliques via separators using message passing algorithms to update beliefs.

#### 3. Bayesian Analysis of BNs (Learning)
* **Global Independence:** Parameters for different variables $\theta^{(i)}$ are independent a priori.
* **Local Independence:** Parameters for the same variable under different parent configurations are independent.
* **Conjugate Analysis:** If using Dirichlet/Beta priors for the conditional probabilities (CPTs), the posterior distributions remain Dirichlet/Beta and independent. We update counts by adding observed data to the prior hyperparameters.

This framework allows us to perform efficient "belief updates" on complex multivariate data.

--- 

### V. Utility Theory (Chapter 7)

#### 1. Bayesian Prediction
The primary goal in this chapter is forecasting an unobserved random variable $X_{n+1}$ based on observed data $x_1, ..., x_n$.

* **Predictive Distribution:** To predict $X_{n+1}$, we calculate the predictive density by integrating the model density over the posterior distribution of the parameter $\theta$:
    $$\pi(X_{n+1}|x) = \int_{\Theta} f(x_{n+1}|\theta)\pi(\theta|x)d\theta$$
* **Optimal Predictor:** Under a squared error loss function, the Bayes decision (the optimal predictor) is the expectation of the predictive distribution, $\mathbb{E}(X_{n+1}|x)$.
* **Credible Intervals:** A predictive credible interval $(c, d)$ is constructed using the quantiles of this predictive distribution.

#### 2. The Calibrated Forecaster
This section defines how to evaluate the quality of probability statements, using the example of a weather forecaster predicting rain.

* **Definition:** A forecaster is **empirically well calibrated** if, for every set of days where they quoted a probability $q$ for rain, the actual proportion of days it rained ($\hat{q}$) is equal to $q$.
* **Verification:** This is verified by checking if the proportion of events occurring matches the quoted probability for each distinct probability value provided.

#### 3. Scoring Rules
To rank forecasters, we aggregate their losses over time using a **scoring rule** $L(a, q)$, where $a$ is the outcome (0 or 1) and $q$ is the quoted probability.

* **Strictly Proper Scoring Rules (SPSR):** A scoring rule is strictly proper if the expected loss is uniquely minimized when the forecaster quotes their true subjective probability ($q^* = p$). This incentivizes honest forecasting.
* **Examples of Rules:**
    * **Brier Score (Quadratic):** $L(a,q) = (a-q)^2$. This is a strictly proper rule.
    * **Logarithmic Score:** $L(a,q) = -\log(q)$ (if $a=1$) or $-\log(1-q)$ (if $a=0$). This is a strictly proper rule.
    * **Absolute Loss:** $L(a,q) = |a-q|$. This is **not** a proper scoring rule; it encourages quoting 0 or 1 rather than the true probability.

#### 4. Relating Calibration to Score
There is a mathematical link between calibration and the Brier score.

* **Decomposition:** The empirical Brier score $S_n(q)$ can be decomposed into a term involving the calibrated proportions and a penalty term for poor calibration:
    $$S_n(q) = S_n(\hat{q}) + \sum_{i=1}^m n_i(\hat{q}_i - q_i)^2$$
* **Recalibration:** Consequently, unless a forecaster is already empirically well calibrated ($q = \hat{q}$), they can always improve (lower) their Brier score by replacing their quoted probabilities with the actual observed proportions.


## Chapter 8: Utility Theory and 
    
## Chapter 9: Multiattribute utility thoery

## Chapter 10: Causality