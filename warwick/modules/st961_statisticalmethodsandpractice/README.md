---
title: "ST961: Statistical Methods and Practice"
geometry: margin=1in
mainfont: "Times New Roman"
linestretch: 1
fontsize: 10pt
header-includes:
  - \usepackage{framed}
  - \usepackage{xcolor}
  - \definecolor{shadecolor}{RGB}{240,240,240}
  - \let\oldquote\quote
  - \let\endoldquote\endquote
  - \renewenvironment{quote}{\begin{shaded}\begin{oldquote}}{\end{oldquote}\end{shaded}}
---

## Introduction

This module aims to provide a grounding in the foundations of modern statistics. It covers the essential techniques required to infer population characteristics from random samples using probability models.

**Tentative Course Content**

1.  Inference
2.  Maximum Likelihood
3.  Hypothesis Testing
4.  Linear Statistical Models
5.  Diagnostics for Linear Models
6.  Further Topics in Linear Models
7.  Generalized Linear Models
8.  Diagnostics for Generalized Linear Models

**Recommended Texts**

* *Statistical Inference*, Casella & Berger (2001).
* *All of Statistics*, Wasserman (2004).
* *Introduction to Statistical Thought*, Lavine (2013).
* *An Modern Approach to Regression with R*, Sheather (2009).
* *Generalized Linear Regression with R*, Dunn & Smyth (2018).

---

## Notes Checklist
0. Statistical Refresher (Prerequisites)
    - [x] Probability foundations: sets/events, axioms, conditional probability, Bayes, counting.
    - [x] Random variables: CDF/PMF/PDF, expectation/variance, Chebyshev/Jensen, MGFs and moments.
    - [x] Special distributions: discrete (Bernoulli, Binomial, Poisson, Geometric, Negative Binomial, Hypergeometric); continuous (Uniform, Normal, Exponential, Gamma, Beta).
    - [x] Joint and conditional distributions: joint/marginal, conditional expectation/variance, covariance/correlation, transformations.

1. Inference
 - 1.1 Sample Statistics
     - [x] Definitions: random sample (i.i.d.), statistic vs parameter.
     - [x] Sample mean and variance.
 - 1.2 Sampling Distributions
     - [x] Distribution of $\bar{X}$ under normality.
     - [x] Central Limit Theorem (CLT).
     - [x] Chi-squared, t, and F; independence of $\bar{X}$ and $S^2$.
 - 1.3 Point Estimation
     - [ ] Unbiasedness; consistency; MSE.
 - 1.4 Interval Estimation
     - [ ] CIs via CLT (means, proportions, differences).
     - [ ] Exact CIs for normal populations: t, chi-squared, F.

2. Maximum Likelihood
 - 2.1 Likelihood Function
     - [ ] Likelihood/log-likelihood; MLE (score equation); sufficiency (factorization).
 - 2.2 Exponential Families
     - [ ] Family form; natural (canonical) parameters.
 - 2.3 Cramér–Rao Lower Bound
     - [ ] Score; Fisher information; CR inequality; efficiency.
 - 2.4 Properties of MLEs
     - [ ] Invariance; asymptotic normality.
 - 2.5 Multi-parameter Case
     - [ ] Information matrix; asymptotic normality in $\mathbb{R}^p$; transformations.
 - 2.6 Computation of MLEs
     - [ ] Newton–Raphson; Fisher scoring; EM algorithm.

3. Hypothesis Testing
- 3.1 Introduction
    - [ ] Hypotheses (H0 vs H1); Type I/II errors; power.
- 3.2 Simple Hypothesis Tests
    - [ ] Simple vs composite; size, critical region, power function.
    - [ ] SLRT; Neyman–Pearson lemma.
- 3.3 Simple Null, Composite Alternative
    - [ ] UMP tests.
    3.4 Composite Hypothesis Tests
    - [ ] LRT; Wilks’ theorem; t- and F-tests.
    3.6 Multinomial & Goodness of Fit
    - [ ] Multinomial MLE; Pearson chi-squared; contingency tables.
    3.7 Tests and Confidence Intervals
    - [ ] Duality between tests and confidence sets.

4. Linear Statistical Models
 - 4.1–4.2 Linear Model
     - [ ] Model $Y = X\beta + \epsilon$; design matrix.
     - [ ] Assumptions: linearity, independence, homoscedasticity, normality.
 - 4.3 Normal Linear Model (NLM) MLE
     - [ ] Log-likelihood; normal equations; $\hat{\beta}$ (LS) and $\hat{\sigma}^2$ vs $s^2$.
     - [ ] Gauss–Markov (BLUE); residuals, RSS; sampling of $\hat{\beta}$.

5. Diagnostics for Linear Models
    - [ ] Residual analysis; Q–Q plots; leverage and Cook’s distance.

6. Further Topics in Linear Models
    - [ ] Variable selection (AIC, BIC, Lasso/Ridge); multicollinearity; interactions/polynomials.

7. Generalized Linear Models (GLMs)
    - [ ] Exponential family + link functions (logit, probit, log); logistic and Poisson regression.

8. Diagnostics for GLMs
    - [ ] Deviance analysis; residuals (Pearson, deviance); overdispersion.

9. Simulation for Inference
    - [ ] Monte Carlo; bootstrap (CIs, tests).

10. Elements of Bayesian Inference
    - [ ] Bayes’ theorem; priors (conjugate, non-informative); posteriors; credible intervals.
---

## Background

### 1. Probability Theory
This section establishes the mathematical framework for modeling uncertainty using set theory and measure theory.

* **Probability Space:** Defined as the triple $(\Omega, \mathcal{A}, \mathbb{P})$, where $\Omega$ is the sample space, $\mathcal{A}$ is a $\sigma$-algebra of events, and $\mathbb{P}$ is a probability measure satisfying Kolmogorov's axioms:
    1.  $\mathbb{P}[A] \ge 0$ for all $A \in \mathcal{A}$.
    2.  $\mathbb{P}[\Omega] = 1$.
    3.  For disjoint events $A_1, A_2, \dots$, $\mathbb{P}[\cup_{i=1}^\infty A_i] = \sum_{i=1}^\infty \mathbb{P}[A_i]$.
* **Conditional Probability:** The probability of $A$ given $B$ is:
    
    $$\mathbb{P}[A|B] = \frac{\mathbb{P}[A \cap B]}{\mathbb{P}[B]}, \quad \text{if } \mathbb{P}[B] > 0$$

* **Bayes' Theorem:** A fundamental result for updating probabilities:
    
    $$\mathbb{P}[A|B] = \frac{\mathbb{P}[B|A]\mathbb{P}[A]}{\mathbb{P}[B]}$$

* **Independence:** Events $A$ and $B$ are independent if $\mathbb{P}[A \cap B] = \mathbb{P}[A]\mathbb{P}[B]$.

---

### 2. Random Variables
Random variables map outcomes to real numbers, allowing for quantitative analysis.

* **Cumulative Distribution Function (CDF):** Characterizes a random variable $X$:
    
    $$F_X(x) = \mathbb{P}[X \le x]$$

* **Density Functions:**
    * **Discrete:** $f_X(x) = \mathbb{P}[X=x]$.
    * **Continuous:** $f_X(x)$ satisfies $F_X(x) = \int_{-\infty}^x f_X(u) du$.
* **Expectation and Variance:**
    * **Expectation:** $\mathbb{E}[X] = \int_{-\infty}^\infty x f_X(x) dx$ (continuous case).
    * **Variance:** $\mathbb{V}ar[X] = \mathbb{E}[(X - \mathbb{E}[X])^2] = \mathbb{E}[X^2] - (\mathbb{E}[X])^2$.
* **Key Inequalities:**
    * **Chebyshev's Inequality:** Bounds the probability of deviation from the mean:
        
        $$\mathbb{P}[|X - \mu| \ge k] \le \frac{\mathbb{V}ar[X]}{k^2}$$

    * **Jensen's Inequality:** Relates expectation of convex functions:
        
        $$\mathbb{E}[g(X)] \ge g(\mathbb{E}[X])$$

* **Moment Generating Function (MGF):** Defined as $m_X(t) = \mathbb{E}[e^{tX}]$. It uniquely characterizes the distribution and generates moments via differentiation ($m_X^{(r)}(0) = \mathbb{E}[X^r]$).

---

### 3. Special Univariate Distributions
Familiarity with these parametric families is assumed for modeling.

* **Discrete:**
    * **Binomial ($n, p$):** Number of successes in $n$ trials. $\mathbb{E}[X] = np$, $\mathbb{V}ar[X] = np(1-p)$.
    * **Poisson ($\lambda$):** Modeling counts/rates. $\mathbb{E}[X] = \mathbb{V}ar[X] = \lambda$. Limiting case of Binomial.
    * **Negative Binomial ($r, p$):** Number of failures before $r^{th}$ success.
* **Continuous:**
    * **Uniform ($a, b$):** Constant probability over an interval.
    * **Normal ($N(\mu, \sigma^2)$):** The central distribution in statistics due to the CLT.
    * **Exponential ($\lambda$) & Gamma ($r, \lambda$):** Modeling waiting times and lifetimes.
    * **Beta ($a, b$):** Flexible distribution on $[0,1]$, often used for proportions.

---

### 4. Joint and Conditional Distributions
This section deals with relationships between multiple random variables.

* **Joint CDF/PDF:** $F_{X,Y}(x,y) = \mathbb{P}[X \le x, Y \le y]$. Marginal densities are obtained by integrating/summing out other variables.
* **Conditional Expectation:** A random variable describing the expected value of $Y$ given $X=x$.
    * **Tower Property:** $\mathbb{E}[\mathbb{E}[Y|X]] = \mathbb{E}[Y]$.
    * **Variance Decomposition:** $\mathbb{V}ar[Y] = \mathbb{E}[\mathbb{V}ar[Y|X]] + \mathbb{V}ar[\mathbb{E}[Y|X]]$.
* **Covariance and Correlation:** Measure linear dependence:
    
    $$\mathbb{C}ov[X,Y] = \mathbb{E}[(X-\mu_X)(Y-\mu_Y)]$$
    
    $$\rho_{X,Y} = \frac{\mathbb{C}ov[X,Y]}{\sigma_X \sigma_Y}$$

* **Transformations:**
    * **Univariate:** If $Y=g(X)$ and $g$ is monotonic, $f_Y(y) = f_X(g^{-1}(y)) |\frac{d}{dy}g^{-1}(y)|$.
    * **MGF Technique:** If $Y = \sum X_i$ with independent $X_i$, then $m_Y(t) = \prod m_{X_i}(t)$.

\newpage

## Chapter 1: Inference

This chapter establishes the transition from probability to statistics, focusing on properties of estimators and interval estimation.

### 1.1 Sample Statistic

- For $i \in \{1,...,n\}$, let $X_i$ be a random variable denoting the $i$-th observation of a variable of interest. Under assumptions of simple random sampling, the $X_i$ are independent and identically distributed.
- Then their joint density $g$ can be characterized by a density function $f$ and the marginal density function of each $X_i$, also $f$:

    $$g(x_1, x_2, \ldots, x_n) = f(x_1)f(x_2)\cdots f(x_n) = \prod_{i=1}^n f(x_i)$$

* **Sample Statistic:** In order to make inferences about a population parameter, we use sample data to form an estimate of the population parameter, called a *estimator/sample statistic*. For example, the **sample mean** is an estimator of the population mean
  
    $$\overline{X} = \frac{1}{n} \sum_{i=1}^{n} X_i$$

    - $n$ is the size of the sample.
    - for discrete $X$, $\mu_X = \sum_{j=1}^{N} x_j \mathbb{P}[X=x_j]$, where N is the number of distinct values for which X can take.

### 1.2 Sampling Distribution
An estimator $\hat{\theta}$ is a function of random variables, so it follows that $\hat{\theta}$ is a random variable. The probability distribution of an estimator itself is called a **sampling distribution**.

> **Proposition 1.1 (Distribution of Sample Mean)**
>
> Let $\bar{X}$ denote the sample mean of a random sample of size $n$ from a normal distribution with mean $\mu$ and known variance $\sigma^2$. Then
>
> $$
> \bar{X} \sim N(\mu, \frac{\sigma^2}{n})
> $$


> **Theorem 1.1: Central Limit Theorem (CLT)**
>
> Let $f$ be a density function with mean $\mu$ and known and finite variance $\sigma^2$ for i.i.d random variables. Let $\bar{X}$ be the sample mean of a random sample size of $n$ from $f$ and let
>
> $$
> Z_n = \frac{\overline{X} - \mathbb{E}[\bar{X}]}{\sqrt{\mathbb{Var}[\bar{X}]}} = \frac{\overline{X} - \mu}{\frac{\sigma}{\sqrt{n}}}
> $$

- Distribution of $Z_n$ approaches the standard normal distribution as $n \to \infty$. This can also be written as $Z_n \xrightarrow{d} N(0,1)$.
- Proof:
    1. Get first moment of $Z_n$.
    2. Expand the first moment
    3. $\lim_{n \to \infty}$ to obtain MGF of a standard normal.

#### 1.2.1 Derived Distributions:

##### Chi-Squared ($\chi^2_n$)

- If $X_1,\ldots,X_n$ is a random sample from $N(\mu,\sigma^2)$, then $\frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$ (and in particular for standard normal, $(n-1)S^2 \sim \chi^2_{n-1}$). This is a special case of the Gamma distribution.
    
    $$S^2 = \frac{1}{n-1} \sum_{i=1}^n (X_i - \overline{X})^2$$

> **Definition 1.1: PDF of $\chi^2_k$**
>
> If a random variable with density
>
> $$
> f(x) = \frac{1}{2^{k/2}\Gamma(k/2)} x^{k/2 - 1} e^{-x/2}, \quad x>0
> $$
>
> then $X$ is defined to have a $\chi^2$ distribution with $k$ degrees of freedom, denoted by $\chi^2_k$.

- Thus, $\chi^2_k$ density is a gamma density with parameters $\alpha = k/2$ and $\beta = 2$. Thus, applying the general results for gamma distributions:
    * $\mathbb{E}[\chi^2_k] = k$
    * $\mathbb{V}ar[\chi^2_k] = 2k$
    * $m_X(t) = (\frac{\frac{1}{2}}{\frac{1}{2} - t})^{\frac{k}{2}} = (\frac{1}{1-2t})^{\frac{k}{2}}, t < \frac{1}{2}$
- *Sum of Chi-Squared Distributions*: For $X_i \sim \chi^2_{r_i}$, the sum
    
    $$\sum_i X_i \sim \chi^2_{\sum_i r_i}$$

    - Proof: Use Sum MGF which is the product of individual MGFs.

> **Theorem 1.2: Sum of Squares of Independent Normals**
>
> If the RVs $X_i$, $i = 1,2,\ldots,n$ are independently normally distributed with mean $\mu_i$ and variance $\sigma_i^2$, then the random variable
>
> $$
> U = \sum_{i=1}^{n} (\frac{X_i - \mu_i}{\sigma_i})^2 \sim \chi^2_n
> $$
>
> has a $\chi^2_n$ distribution with $n$ degrees of freedom.


> **Corollary 1.1: Special case of Theorem 1.2 (Drawn from same distribution)**
>
> If $X_i$ is a random sample from a normal distribution with mean $\mu$ and variance $\sigma^2$, then the random variable
>
> $$
> U = \sum_{i=1}^{n} (\frac{X_i - \mu}{\sigma})^2 \sim \chi^2_n
> $$

> **Theorem 1.3: Properties of $\chi^2_{n-1}$**
>
> 1. $\bar{X}$ and $\sum_{i=1}^{n} (X_i - \bar{X})^2$ are independent.
> 2. $\frac{\sum_{i=1}^{n} (X_i - \bar{X})^2}{\sigma^2}$ has a $\chi^2_{n-1}$ distribution.
>
> Proof: **TO BE FILLED IN**

> **Corollary 1.2: $\chi^2_{n-1}$ of Sample Variance**
>
> If $S^2 = \frac{1}{n-1} \sum_{i=1}^n (X_i - \bar{X})^2$ is the sample variance of a random sample of size $n$ from a normal distribution with mean $\mu$ and variance $\sigma^2$, then
>
> $$
> \frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}
> $$

##### Student's t-distribution

- Used when estimating the mean of a normally distributed population in situations where the **sample size is small and population variance ($\sigma^2$) is unknown**.

> **Definition 1.2: PDF of Student's t-distribution**
>
> If $Z \sim N(0,1)$, and $U \sim \chi^2_k$ are independent random variables, then the random variable
>
> $$
> X = \frac{Z}{\sqrt{U/k}} \sim t_k
> $$
>
> where $t_k$ denotes a Student's t-distribution with $k$ degrees of freedom. Denoting the density of $t_k$ by $f(x)$, we have
>
> $$
> f(x) = t_k(x) = \frac{\Gamma(\frac{k+1}{2})}{\Gamma(\frac{k}{2})} \frac{1}{\sqrt{k\pi}} \frac{1}{(1+\frac{x^2}{k})^{\frac{k+1}{2}}}
> $$
>
> for $-\infty < x < \infty$ and $k > 0$.

- MGF does not exist for Student's t-distribution but 
- $\mathbb{E}[X] = 0$ for $k > 1$
- $\mathbb{V}ar[X] = \frac{k}{k-2}$ for $k > 2$ as the distribution is symmetric.
- Moments of order $r$ exist only if $k > r$.

> **Theorem 1.4: Asymptotic Behaviour of Student's t-distribution**
>
> As the degrees of freedom $k \rightarrow \infty$, the $t$-distribution approaches the density of standard normal distribution $N(0, 1)$.
>
> $$
> f(x) = \frac{\Gamma(\frac{k+1}{2})}{\Gamma(\frac{k}{2})} \frac{1}{\sqrt{k\pi}} \frac{1}{(1+\frac{x^2}{k})^{\frac{k+1}{2}}} \xrightarrow{} \frac{1}{\sqrt{2\pi}} e^{-\frac{x^2}{2}}
> $$

**Pooled Variance**

- Suppose that we have two independent samples
    $$X_1, X_2, ..., X_{n_X} \sim N(\mu_X, \sigma^2) \qquad Y_1, Y_2, ..., Y_{n_Y} \sim N(\mu_Y, \sigma^2)$$
- Step 1
  - We can use the result that for $X_i \sim N(\mu_i, \sigma_i^2)$ to get that 
      $$\sum a_i X_i \sim N(\sum a_i \mu_i, \sum a_i^2 \sigma_i^2)$$
  - which implies that from 
      $$\overline{X} - \overline{Y} \sim N\!\left(\mu_X - \mu_Y, \; \frac{\sigma^2}{n_X} + \frac{\sigma^2}{n_Y}\right)$$
  - Therefore, we can standardize to get
      $$Z = \frac{(\overline{X} - \overline{Y}) - (\mu_X - \mu_Y)}{\sigma\sqrt{\frac{1}{n_X} + \frac{1}{n_Y}}} \sim N(0, 1)$$
- Step 2: 
  - Using the results from **Definition 1.1** that for $X_i \sim \chi^2_{r_i}$, the sum 
      $$\sum_i X_i \sim \chi^2_{\sum_i r_i}$$
  - We can combine the sample variances from **Corollary 1.2** to get a pooled estimate of variance to get
        $$U = \frac{(n_X - 1)S_X^2}{\sigma^2} + \frac{(n_Y - 1)S_Y^2}{\sigma^2} = \frac{1}{\sigma^2} [(n_X - 1)S_X^2 + (n_Y - 1)S_Y^2]  \sim \chi^2_{n_X + n_Y - 2}$$

- Step 3:
  - We can now combine the results from Step 1 and Step 2 using **Definition 1.2** to get the distribution of the following random variable
    $$T = \frac{(\overline{X} - \overline{Y}) - (\mu_X - \mu_Y)}{S_p \sqrt{\frac{1}{n_X} + \frac{1}{n_Y}}} \sim t_{n_X + n_Y - 2}$$
  - where $S_p^2$ is the pooled sample variance defined as
      $$S_p^2 = \frac{(n_X - 1)S_X^2 + (n_Y - 1)S_Y^2}{n_X + n_Y - 2}$$

##### F-distribution

- Used for making inferences about the ratio of two unknown population variances.

> **Definition 1.3: PDF of F-distribution**
>
> If $U \sim \chi^2_{m}$ and $V \sim \chi^2_{n}$ are independent random variables, then the random variable 
>
> $$
> X = \frac{U/m}{V/n} \sim F_{m,n}
> $$
>
> is distributed according to an F-distribution with $m$ and $n$ degrees of freedom. The density of $F_{m,n}$ is given by
>
> $$
> f(x) = \frac{\Gamma(\frac{m+n}{2})}{\Gamma(\frac{m}{2})\Gamma(\frac{n}{2})} (\frac{m}{n})^{\frac{m}{2}} \frac{x^{\frac{m}{2} - 1}}{(1 + \frac{mx}{n})^{(m+n)/2}}, \quad x > 0
> $$
>
> Proof: $g(u,v) = u / v$ Uses Theorem 4.5 from ST960

- For two independent samples from normal distributions, the ratio of their sample variances follows an F-distribution:
    
    $$X_1, ..., X_{n_X} \sim N(\mu_X, \sigma_X^2) \qquad Y_1, ..., Y_{n_Y} \sim N(\mu_Y, \sigma_Y^2)$$
    
    $$\frac{n_X - 1}{\sigma_X^2} S_X^2 \sim\chi^2_{n_X - 1} \qquad \frac{n_Y - 1}{\sigma_Y^2} S_Y^2 \sim \chi^2_{n_Y - 1}$$
    
    $$\frac{\frac{n_X - 1}{\sigma_X^2} S_X^2}{\frac{n_Y - 1}{\sigma_Y^2} S_Y^2} = \frac{S_X^2 / \sigma_X^2}{S_Y^2 / \sigma_Y^2} \sim F_{n_X - 1, n_Y - 1}$$


### 1.3 Point Estimation

What is an ideal estimator? **Unbiased** and **Consistent** estimators.

**Unbiasedness**

> **Definition 1.4: Unbiasedness**
>
> Let X be a random variable with pdf $f(x; \theta)$, where $\theta \in \Omega \subset \mathbb{R}^p$ is some unknown parameter, $p \geq 1$. Let $X_1, ..., X_n$ be a random sample from the distribution of $X$ and let $\hat{\theta}$ denote a statistic. Then $\hat{\theta}$ is an unbiased estimator of $\theta$ if
>
> $$
> \mathbb{E}[\hat{\theta}] = \theta, \quad \forall \theta \in \Omega
> $$
>
> where the expectation is with respect to the joint distribution $f(x; \theta)$.

If $\hat{\theta}$ is not unbiased, then $\hat{\theta}$ is the biased estimator of $\theta$ with bias defined as

$$Bias(\hat{\theta}) = \mathbb{E}[\hat{\theta}] - \theta$$

If $Bias(\hat{\theta}) \rightarrow  0$ when $n \rightarrow \infty$, then $\hat{\theta}$ is asymptotically unbiased. 

Questions: How to determine whether an estimator is unbiased?

**Consistency**

> **Definition 1.5: Convergence in Probability**
>
> Let ${X_n}$ be a sequence of random variables and let $X$ be another random variable. We say that $X_n$ converges in probability to $X$ if $\forall \epsilon > 0$,
>
> $$
> \lim_{n \to \infty} \mathbb{P}[|X_n - X| \geq \epsilon] = 0  \textit{ or }   \lim_{n \to \infty} \mathbb{P}[|X_n - X| < \epsilon] = 1
> $$
>
> If so, it is common to write $X_n \xrightarrow{P} X$.

> **Definition 1.6: Consistent estimator**
>
> Let $X_1, \ldots, X_n$ be a sample from the distribution of $X$ where $X$ is a random variables with the distribution function $F(x; \theta)$. Let $\hat{\theta}$ denote a statistic. Then $\hat{\theta}$ is a consistent estimator of $\theta$ if, whatever the value of $\theta \in \Omega \subset \mathbb{R}^p$,
>
> $$
> \hat{\theta} \xrightarrow{p} \theta
> $$

> **Theorem 1.5: Weak Law of Large Numbers (WLLN)**
>
> Let $X_1, X_2, ..., X_n$ be a sequence of i.i.d random variables with mean $\mu$. Then the sample mean $\overline{X}$ converges in probability to $\mu$ as $n \to \infty$, i.e.,
>
> $$
> \overline{X} \xrightarrow{p} \mu
> $$
>
> i.e. $\overline{X}$ is a consistent estimator of $\mu$.

*Proof*

Assume that the variance $\sigma^2$ of $X_i$ is finite (To simplify proof, result is true without this statement). We have $\mathbb{E}[\overline{X}] = \mu$ and $\mathbb{V}ar[\overline{X}] = \sigma_{\overline{X}}^2 = \frac{\sigma^2}{n}$. By Chebyshev's inequality, for any $\epsilon > 0$,

$$\mathbb{P}[|\overline{X} - \mu| \geq \epsilon] = \mathbb{P}[|\overline{X} - \mu| \geq \bigg (\frac{\epsilon}{\sigma_{\overline{X}}} \bigg) \sigma_{\overline{X}}] \leq \frac{\mathbb{V}ar[\overline{X}]}{\epsilon^2} = \frac{\sigma^2}{n \epsilon^2}$$

> **Theorem 1.6: Continuous Mapping Theorem**
>
> Suppose $X_n \xrightarrow{p} a$ and the real function $g$ is continuous at $a$. Then,
>
> $$
> g(X_n) \xrightarrow{p} g(a)
> $$

*Proof:*

Let $\epsilon > 0$. Since $g$ is continuous at $a$, there exists a $\delta > 0$ such that whenever $|x - a| < \delta$, we have $|g(x) - g(a)| < \epsilon$. Thus, (using the contrapositive),

$$\rvert g(x) - g(a) \rvert \geq \epsilon \Rightarrow \rvert x - a \rvert \geq \delta$$

Substituting $X_n$ for $x$, we have

$$\mathbb{P}[\rvert g(X_n) - g(a) \rvert \geq \epsilon] \leq \mathbb{P}[\rvert X_n - a \rvert \geq \delta]$$

Since $X_n \xrightarrow{p} a$, the right-hand side converges to 0 as $n \to \infty$, and hence so does the left-hand side.

As a result of this theorem, if $X_n \xrightarrow{p} a$, then

$$X_n^k \xrightarrow{p} a^k \qquad \frac{1}{X_n} \xrightarrow{p} \frac{1}{a} \quad (\textrm{if } a \neq 0) \qquad \sqrt{X_n} \xrightarrow{p} \sqrt{a}$$

Using this we can show that as $n \to \infty$, $\overline{X}^2 \xrightarrow{p} \mu^2$ and we can then proof that:

$$S^2 = \frac{1}{n-1} \sum_{i=1}^n (X_i - \overline{X})^2 = \frac{n}{n-1} \bigg( \tfrac1n \sum X_i^2 - \overline{X}^2 \bigg)\xrightarrow{p} \mathbb{E}[X^2] - \mu^2 = \sigma^2$$

Thus sample variance $S^2$ converges in probability to the population variance $\sigma^2$, and so the sample variance is a consistent estimator of the population variance.

> **Definition 1.7: Consistency in Mean Squared Error (MSE)**
>
> If $\hat{\theta}$ is an estimator of $\theta$, then the mean squared error (MSE) of $\hat{\theta}$ is defined as
>
> $$
> MSE(\hat{\theta}) = \mathbb{E}[(\hat{\theta} - \theta)^2]
> $$
>
> and $\hat{\theta}$ is said to be consistent in MSE if $MSE(\hat{\theta}) \to 0 \textit{ as } n \to \infty$ as the size of the sample on which $\hat{\theta}$ is based increases to infinity.

*Remark*

It can be shown that (for example, by Chebyshev's inequality) that

$$\mathbb{P}[|\hat{\theta} - \theta| \geq \epsilon] \leq \int_{\infty}^{-\infty} \frac{(\hat{\theta} - \theta)^2}{\epsilon^2} f(\hat{\theta}) d\hat{\theta} = \frac{MSE(\hat{\theta})}{\epsilon^2}$$

where $f(\cdot)$ denotes the density function of the sampling distribution of $\hat{\theta}$. 

Thus, if $\mathbb{P}[\rvert \hat{\theta} - \theta \rvert \geq \epsilon] \to 0$ as $n \to \infty$ if $MSE(\hat{\theta}) \to 0$ as $n \to \infty$. i.e. consistency in MSE implies consistency in probability.

*Note:* $MSE(\hat{\sigma^2}) < MSE(S^2)$ even though $\hat{\sigma^2}$ is biased and $S^2$ is unbiased.

Assume that $X_1, X_2, ..., X_n$ is a random sample from a distribution with mean $\mu$ and variance $\sigma^2$. Consider the following estimators of population variance:

$$\hat{\sigma^2} = \frac{1}{n} \sum_{i=1}^{n} (X_i - \overline{X})^2 \qquad S^2 = \frac{1}{n-1} \sum_{i=1}^{n} (X_i - \overline{X})^2$$

However, if we compute the MSE of both estimators, we get

$$MSE(\hat{\sigma^2}) = \mathbb{Var}(\hat{\sigma^2}) + \big[Bias(\hat{\sigma^2}) \big]^2 = \frac{2 \sigma^4 (n-1)}{n^2} + \bigg( \frac{\sigma^2}{n} \bigg)^2= \frac{2(n-1)}{n^2} \sigma^4$$

$$MSE(S^2) = \mathbb{Var}(S^2) + \big[Bias(S^2)\big]^2 = \frac{2\sigma^4}{n-1} + 0 = \frac{2}{n-1} \sigma^4$$

Therefore, $MSE(\hat{\sigma^2}) < MSE(S^2)$ for all $n > 1$.

### 1.4 Interval Estimation
When a sample is drawn, it is unlikely that the value of a point estimate $\hat{\theta}$ will equal the true value of the parameter $\theta$. In fact, if $X$ is a continuous then it is generally the case that for any finite sample size $\mathbb{P}[\hat{\theta} = \theta] = 0$. 

An alternative apporach is to estimate an interval for $\theta$, or confidence intervals, which are intervals constructed such that they contain $\theta$ with some level of confidence.

> **Definition 1.8: Confidence Interval**
>
> Let $X_1, X_2, ..., X_n$ be a random sample from the distribution of a random variable $X$ with density function $f(x; \theta)$, where $\theta \in \Omega \subset \mathbb{R}^p$ is some unknown parameter, $p \geq 1$. Let $L(X_1, X_2, ..., X_n)$ and $U(X_1, X_2, ..., X_n)$ be statistics such that
>
> $$
> \mathbb{P}[L \leq \theta \leq U] = 1 - \alpha, \quad \forall \theta \in \Omega
> $$
>
> where $0 < \alpha < 1$. Then the random interval ($L, U$) is called a $100(1 - \alpha)\%$ confidence interval for $\theta$.

Basic procedures for constructing $100 (1 - \alpha)\%$ confidence interval
1. Select a sample statistic to estimate the parameter 
2. Identify the sampling distribution of the statistic
3. Determine the bounds ($L, U$) such that the probability that the statistic falls between these bounds is $1 - \alpha$
4. Invert these bounds to obtain the confidence interval for the parameter.

#### 1.4.1 CI based on the CLT

Suppose we are interested in the population mean $\mu$ and we wish to use sample mean $\overline{X}$ as an estimator for $\mu$. Then if the population density has variance $\sigma^2$ the CLT states that,

$$Z_n = \frac{\overline{X} - \mu}{\sigma / \sqrt{n}} \xrightarrow{d} N(0, 1)$$

where $n$ is the sample size.

Hence, for the 95% confidence interval with known variance $\sigma^2$

$$
\begin{aligned}
0.95 
= & \mathbb{P}[-z_{\alpha/2} \leq Z_n \leq z_{\alpha/2}] \\
= & \mathbb{P} \bigg[-z_{\alpha/2} \leq \frac{\overline{X} - \mu}{\sigma / \sqrt{n}} \leq z_{\alpha/2} \bigg] \\
= & \mathbb{P} \bigg[\overline{X} - z_{\alpha/2} \frac{\sigma}{\sqrt{n}} \leq \mu \leq \overline{X} + z_{\alpha/2} \frac{\sigma}{\sqrt{n}} \bigg]
\end{aligned}
$$

If variance is unknown, we estimate $\sigma^2$ using a consistent estimator $S$, then it can be shown that

$$\frac{\sqrt{n}(\overline{X} - \mu)}{S} \xrightarrow{d} N(0, 1)$$

Thus the approximate $100(1 - \alpha)\%$ confidence interval for $\mu$ is given by

$$\bigg( \overline{X} - z_{\alpha/2} \frac{S}{\sqrt{n}}, \overline{X} + z_{\alpha/2} \frac{S}{\sqrt{n}} \bigg)$$

where $\mathbb{P} \bigg[ Z > z_{\alpha/2} \bigg] = \frac{\alpha}{2}$ and the statistic $\frac{S}{\sqrt{n}}$ is called the standard error of the mean.

*Notes*

- Larger sample sizes lead to narrower confidence intervals.
- Larger variance leads to wider confidence intervals.

The following are four common types of confidence intervals based on the CLT.

**1.4.1.1 CI for the Mean**

Let $X_1, X_2, ..., X_n$ be a random sample from a population with unkown mean $\mu$ and unknown variance $\sigma^2$. Let $\overline{X}$ denote the sample mean and $S^2$ denote the sample variance. We have that $S$ is a consistent estimator of $\sigma$ and by the CLT,

$$\frac{\sqrt{n}(\overline{X} - \mu)}{S} \xrightarrow{d} N(0, 1)$$

Then an approximate $100(1 - \alpha)\%$ confidence interval for $\mu$ is given by

$$\bigg( \overline{X} - z_{\alpha/2} \frac{S}{\sqrt{n}}, \overline{X} + z_{\alpha/2} \frac{S}{\sqrt{n}} \bigg)$$

**1.4.1.2 CI for a Proportion**

Let $X \sim Bernoulli(p)$ be a Bernoulli random variable with unknown parameter $p$. Let $X_1, X_2, ..., X_n$ be a random sample from the distribution of $X$ and let $\hat{p} = \frac{1}{n} \sum_{i=1}^{n} X_i = \overline{X}$ denote the sample proportion of success. By the CLT,

$$\hat{p} \xrightarrow{d} N \bigg( p, \frac{p(1-p)}{n} \bigg)$$

where variance of $X$ is $p(1-p)$.

$$\mathbb{P} \bigg(-z_{\alpha/2} \leq \frac{\hat{p} - p}{\sqrt{\frac{p(1 - p)}{n}}} \leq z_{\alpha/2} \bigg) = 0.95$$

$$\begin{aligned}
-z_{\alpha/2} &\leq \frac{\hat{p} - p}{\sqrt{\frac{p(1 - p)}{n}}} \leq z_{\alpha/2} \\
-z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} &\leq \hat{p} - p \leq z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} \\
-\hat{p} - z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} &\leq -p \leq -\hat{p} + z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} \\
\hat{p} + z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} &\geq p \geq \hat{p} - z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} \\
\hat{p} - z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} &\leq p \leq \hat{p} + z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}}
\end{aligned}$$

$$\bigg( \hat{p} - z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}}, \hat{p} + z_{\alpha/2} \sqrt{\frac{p(1 - p)}{n}} \bigg)$$

By Weak Law of Large Numbers, $\hat{p}$ is a consistent estimator of $p$ and by Theorem 1.6, $\hat{p}(1 - \hat{p}) \xrightarrow{p} p(1-p)$. Therefore, we can substitute these terms to construct an approximate $100(1 - \alpha)\%$ confidence interval for $p$ is given by

$$\bigg( \hat{p} - z_{\alpha/2} \sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}, \hat{p} + z_{\alpha/2} \sqrt{\frac{\hat{p}(1 - \hat{p})}{n}} \bigg)$$

**1.4.1.3 CI for Difference in Means**

Suppose we have two (independent) random variables $X$ and $Y$ with unknown means $\mu_X$ and $\mu_Y$ and unknown variances $\sigma_X^2$ and $\sigma_Y^2$, and we are interested in comparing their means. We shall derive a CI for the difference in means $\Delta = \mu_X - \mu_Y$ based on independent random samples from each population.

Let $X_1, X_2, ..., X_{n_X}$ be a random sample from the distribution of $X$, let $Y_1, Y_2, ..., Y_{n_Y}$ be a random sample from the distribution of $Y$ and let $\sigma_X^2 = Var(X)$ and $\sigma_Y^2 = Var(Y)$. Suppose we estimate $\Delta$ by the unbiased estimator $\hat{\Delta} = \overline{X} - \overline{Y}$ and approximate the variances $\sigma_X^2$ and $\sigma_Y^2$ by the consistent estimators $S_X^2$ and $S_Y^2$ respectively. 

$$\overline{X} \xrightarrow{d} N(\mu_X, \frac{S_X^2}{n_X}) \qquad \overline{Y} \xrightarrow{d} N(\mu_Y, \frac{S_Y^2}{n_Y})$$

with the independence between $\overline{X}$ and $\overline{Y}$. By the CLT, 

$$\frac{(\overline{X} - \overline{Y}) - (\mu_X - \mu_Y)}{\sqrt{\frac{\sigma_X^2}{n_X} + \frac{\sigma_Y^2}{n_Y}}} \xrightarrow{d} N(0, 1)$$

The appropriate $100(1 - \alpha)\%$ confidence interval for $\Delta$ is given by

$$\bigg( (\overline{X} - \overline{Y}) - z_{\alpha/2} \sqrt{\frac{S_X^2}{n_X} + \frac{S_Y^2}{n_Y}}, (\overline{X} - \overline{Y}) + z_{\alpha/2} \sqrt{\frac{S_X^2}{n_X} + \frac{S_Y^2}{n_Y}} \bigg)$$

**1.4.1.4 CI for Difference in Proportions**
For differences in proportions where $X \sim Bernoulli(p_X)$ and $Y \sim Bernoulli(p_Y)$, the difference in proportions is $\Delta = p_X - p_Y$. Let $\hat{p}_X$ and $\hat{p}_Y$ be the sample proportions from independent samples of sizes $n_X$ and $n_Y$ respectively. The approximate $100(1 - \alpha)\%$ confidence interval for $\Delta$ is given by

$$\hat{p}_X - \hat{p}_Y \pm z_{\tfrac{\alpha}{2}} \sqrt{\frac{\hat{p}_X(1 - \hat{p}_X)}{n_X} + \frac{\hat{p}_Y(1 - \hat{p}_Y)}{n_Y}}$$

#### 1.4.2 CIs for Normal Populations

We can use exact sanpling distributions to construct confidence intervals for parameters of normal populations.

Suppose $X_1, X_2, ..., X_{n_X}$ is a random sample from $N(\mu_X, \sigma^2)$. In Section 1.2, we saw

$$T = \frac{\sqrt{n}(\overline{X} - \mu)}{S} \sim t_{n-1}$$

Hence, for a $100(1 - \alpha)\%$ confidence interval for $\mu_X$, we have

$$\overline{X} \pm t_{n-1, \alpha/2} \frac{S}{\sqrt{n}}$$

as $t_{n-1, \alpha/2} \rightarrow z_{\alpha/2}$ as $n \rightarrow \infty$.

**1.4.2.1 CI for Difference in Means of Normal Populations with Equal Variance**
Suppose we have two independent random samples with equal but unknown variances from normal populations. 

$$X_1, X_2, ..., X_{n_X} \sim N(\mu_X, \sigma^2) \quad \text{and} \quad Y_1, Y_2, ..., Y_{n_Y} \sim N(\mu_Y, \sigma^2)$$

In Section 1.2, we saw

$$T = \frac{\overline{X} - \overline{Y}}{\sqrt{S_p^2 \left(\frac{1}{n_X} + \frac{1}{n_Y}\right)}} \sim t_{n_X + n_Y - 2}$$

and the pooled variance is defined as 

$$S_p^2 = \frac{(n_X - 1)S_X^2 + (n_Y - 1)S_Y^2}{n_X + n_Y - 2}$$

which can then be shown to be an unbiased estimator of $\sigma^2$. Hence, a $100(1 - \alpha)\%$ confidence interval for $\mu_X - \mu_Y$ is given by

$$(\overline{X} - \overline{Y}) \pm t_{n_X + n_Y - 2, \alpha/2} \sqrt{S_p^2 \left(\frac{1}{n_X} + \frac{1}{n_Y}\right)}$$

**1.4.2.2 CI for the Variance of a Normal Population**

Supposese $X_1, X_2, ..., X_n$ is i.i.d normal with unknown mean $\mu$ and unknown variance $\sigma^2$. From Collorary of Theorem 1.3, we have

$$Q = \frac{(n-1)S^2}{\sigma^2} \sim \chi_{n-1}^2$$

Therefore,

$$\mathbb{P} \bigg( \chi_{n-1, \alpha/2}^2 \leq \frac{(n-1)S^2}{\sigma^2} \leq \chi_{n-1, 1 - \alpha/2}^2 \bigg) = 1 - \alpha$$

where $\mathbb{P} \bigg[ Q < \chi_{n-1, \alpha/2}^2 \bigg] = 1 - \frac{\alpha}{2}$. Hence an exact $100(1 - \alpha)\%$ confidence interval for $\sigma^2$ is given by

$$\bigg( \frac{(n-1)S^2}{\chi_{n-1, 1 - \alpha/2}^2}, \frac{(n-1)S^2}{\chi_{n-1, \alpha/2}^2} \bigg)$$

*Note*: Distribution of $\chi^2$ is asymmetric, right-skewed, so the confidence interval is not symmetric about $\sigma^2$.

**1.4.2.3 CI for the Ratio of Variances of Two Normal Populations**

Suppose we have two independent random samples from normal populations with unknown means $\mu$ and variance $\sigma^2$.

$$X_1, X_2, ..., X_{n_X} \sim N(\mu_X, \sigma_X^2) \quad \text{and} \quad Y_1, Y_2, ..., Y_{n_Y} \sim N(\mu_Y, \sigma_Y^2)$$

Let

$$Q = \frac{S_X^2 / \sigma_X^2}{S_Y^2 / \sigma_Y^2} \sim F_{n_X - 1, n_Y - 1}$$

Thus we have

$$\mathbb{P} \big[F_{n_X - 1, n_Y - 1, 1-\alpha/2} < Q < F_{n_X - 1, n_Y - 1, \alpha/2} \big] = 1 - \alpha$$

i.e.

$$\mathbb{P} \big[ \frac{1}{F_{n_X - 1, n_Y - 1, \alpha/2}} < Q < F_{n_X - 1, n_Y - 1, \alpha/2} \big] = 1 - \alpha$$ 

using the fact that $\frac{1}{Q} \sim F_{n_Y -1, n_X - 1}$. From which we derive the following exact CI for the ratio of variances $\frac{\sigma_X^2}{\sigma_Y^2}$:
$$\bigg( \frac{S_X^2}{S_Y^2} \cdot \frac{1}{F_{n_X - 1, n_Y - 1, \alpha/2}}, \frac{S_X^2}{S_Y^2} \cdot F_{n_X - 1, n_Y - 1, \alpha/2} \bigg)$$

*Note*: This CI is not symmtric about $\frac{\sigma_X^2}{\sigma_Y^2}$ due to the asymmetry of the F-distribution.

<!-- * **Confidence Interval (CI):** A random interval $(L, U)$ such that $\mathbb{P}[L \le \theta \le U] = 1-\alpha$.
* **Construction:** Often based on pivoting the CLT or exact distributions. For example, the exact CI for a normal mean with unknown variance is $\overline{X} \pm t_{n-1, \alpha/2} \frac{S}{\sqrt{n}}$. -->

\newpage
## Chapter 2: Maximum Likelihood Estimation
This chapter introduces a general technique for constructing estimators by maximizing the agreement between the model and the observed data.

### 2.1 Likelihood Function and ML Estimator
Suppose we have a random sample $X_1, X_2, ..., X_n$ from a distribution with pdf (or pmf) $f(x; \theta)$, where $\theta \in \Omega \subset \mathbb{R}^p$ is some unknown parameter. The joint pdf (or pmf) of the random sample is given by

$$f(\mathbf{x}; \theta) = \prod_{i=1}^{n} f(x_i; \theta)$$

where $\mathbf{x} = (x_1, x_2, ..., x_n)$. The likelihood function $L(\theta; \mathbf{x})$ is defined as the joint pdf (or pmf) viewed as a function of $\theta$ for fixed $\mathbf{x}$, i.e.,

$$L(\theta; \mathbf{x}) = \prod_{i=1}^{n} f(x_i; \theta)$$

and the log-likelihood function is defined as

$$l(\theta; \mathbf{x}) = \log L(\theta; \mathbf{x}) = \sum_{i=1}^{n} \log f(x_i; \theta)$$

The **maximum likelihood estimator (MLE)** $\hat{\theta}$ is defined as the value of $\theta$ that maximizes the likelihood function $L(\theta; \mathbf{x})$ (or equivalently the log-likelihood function $l(\theta; \mathbf{x})$).

> **Definition 2.1: Sufficient Statistic**
> A statistic $T(\mathbf{X})$ is a sufficient statistic for $\theta$ if the conditional distribution of the sample $\mathbf{X}$ given the statistic $T(\mathbf{X})$ does not depend on the parameter $\theta$.


### 2.2 MLE and Exponential Families of Distributions

### 2.3 Cramer-Rao Inequality and and Lower Bound

### 2.4 Properties of MLEs

### 2.5 MLE and properties of MLE for the multi-parameter case

### 2.6 Computation of MLEs


\newpage
## Chapter 3: Hypothesis Testing
### 3.1 Introduction
### 3.2 Simple Hypothesis Tests
### 3.3 Simple, Null, Composite Hypothesis Tests
### 3.4 Composite Hypothesis Tests
### 3.6 Multinomial Distribution and $\chi^2$ Goodness of Fit Test

\newpage
## Chapter 4: Linear Models

### 4.2 Linear Model

### 4.3 Maximum Likelihood Estimation for NLMs

### 4.4 Fitted Values, Residuals and Deviances

### 4.5 Sampling Distribution of $\hat{\beta}(Y)$
### 4.6 Hat Matrix $\hat{H}$
### 4.7 Sampling distribution of $s^2(Y)$

\newpage
## Chapter 5: Regression Diagnostics 

### 5.1 Residuals and Leverage
Recall $H = X(X^T X)^{-1} X^T$ and $\hat{Y} = H Y$,

> **Definition 5.1: Leverage**
>
> Let $H = [h_{ij}]$ be the hat matrix for the linear model $Y = X \beta + \epsilon$. The leverage of the $i^{th}$ observation is defined as $h_{ii}$, the $i^{th}$ diagonal element of the hat matrix $H$.

*Lemma 5.1 : Properties of Leverage*

1. $0 \leq h_{ii} \leq 1$ for all $i = 1, 2, ..., n$.
2. $\tfrac1n \sum_{i=1}^{n} h_{ii} = \frac{trace(H)}{n} = \frac{p}{n}$, where $p$ is the number of parameters in the model (including the intercept).

*Proof:*

1) $0 \leq h_{ii} \leq 1$ for all $i = 1, 2, ..., n$.

    Since $H$ is an idempotent matrix, $H = H^2$

    $$h_{ii} = [H^2]_{ii} = \sum_{j=1}^{n} h_{ij} h_{ji} = \sum_{j=1}^{n} h_{ij}^2 = h_{ii}^2 + \sum_{j \neq i} h_{ij}^2$$

    So $h_{ii} > h_{ii}^2$ which implies $0 \leq h_{ii} \leq 1$.

Let

$$\hat{E} = (I_n - H) Y = Y - \hat{Y}, \qquad \hat{\epsilon} = y - \hat{y}$$

denote the random variable corresponding to residual $\hat{\epsilon}$. Since $Y \sim N(X \beta, \sigma^2 I_n)$, we see that

$$\hat{E} \sim N((I_n - H) X \beta, (I_n - H) \sigma^2 I_n (I_n - H)^T) = N(0, \sigma^2 (I_n - H))$$

Breaking down the terms,

- $\mathbb{E}[\hat{E}] = (I_n - H) X \beta = X \beta - H X \beta = X \beta - X \beta = 0$
- $\mathbb{V}ar[\hat{E}] = (I_n - H) \sigma^2 I_n (I_n - H)^T = \sigma^2 (I_n - H)(I_n - H)^T = \sigma^2 (I_n - H)$ 
  - because $\sigma^2$ is a scalar 
  - $(I_n - H)I_n = (I_n - H)$ 
  - idempotency of $H$ : $I_n - H = (I_n - H)^2$.

From the results where if $Z \sim N(\mu, \Sigma)$, then $AZ \sim N(\mu, A \Sigma A^T)$ for any matrix $A$ for $\mu \in \mathbb{R}^n$, $\Sigma \in \mathbb{R}^{n \times n}$ and $A \in \mathbb{R}^{m \times n}$

Compared with $\epsilon \sim N(0, \sigma^2 I_n)$, we have

1. While the errors are uncorrelated (i.e. $\operatorname{Cov}(\epsilon_i, \epsilon_j) = 0$ for $i \neq j$), the residuals are (weakly) correlated since
    $$\operatorname{Cov}(\hat{E}) = \sigma^2 (I_n - H)\quad\text{so}\quad \operatorname{Cov}(\hat{E}_i, \hat{E}_j) = \sigma^2(\delta_{ij} - h_{ij}),$$
    and hence for $i\neq j$, $\operatorname{Cov}(\hat{E}_i, \hat{E}_j) = -\sigma^2 h_{ij}$.
2. $\mathbb{V}ar[\epsilon_i] = \sigma^2$, but $\mathbb{V}ar[\hat{E}_i] = \sigma^2 (1 - h_{ii})$ which is less than $\sigma^2$. This means that the variance of residuals is smaller than that of the errors, and is no longer constant (but is approximately constant if all $h_{ii}$ are small).

*Note*: As $h_{ii} \rightarrow 1$, $\mathbb{V}ar[\hat{E}_i] \rightarrow 0$ which means that the residual $\hat{E}_i$ becomes very small and the fitted value $\hat{y}_i \rightarrow y_i$. Thus, points with high leverage have small residuals and exert a strong influence on the fitted model.

### 5.2 Residual Plots
#### 5.2.1 Residuals vs Fitted Values
#### 5.2.2 Unusual Observations
The $i$th leverage $h_{ii}$ is a measure of how much weight the $i$th observed response $y_i$ has in determining its fitted value $\hat{y}_i$. Observations with high leverage have a greater potential to influence the fitted model.

For simple linear regression, $Y = \beta_0 + \beta_1 X + \epsilon$, the leverage of the $i$th observation is given by
$$h_{ii} = \frac{1}{n} + \frac{(x_i - \overline{x})^2}{\sum_{j=1}^{n} (x_j - \overline{x})^2}$$

**Proof (TO BE DONE)**

Breakdown $H = X(X^T X)^{-1} X^T$. Recall definition of $X^TX$, and try to derive it given that

- $X = \begin{bmatrix} 1 & x_1 \\ 1 & x_2 \\ \vdots & \vdots \\ 1 & x_n \end{bmatrix}$
- For a 2x2 matrix $\left(\begin{matrix}a&b\\ c&d\end{matrix}\right)$, the inverse is $\frac{1}{ad-bc}\left(\begin{matrix}d&-b\\ -c&a\end{matrix}\right)$.
- determinant $ad-bc$ is $n(\sum x_{j}^{2})-(n\bar{x})^{2}$

The observations with the highest lverage are the ones furthest from $\overline{x}$, i.e. the extreme values of $x$. Average leverage is $\frac{p}{n}$ where $p$ is the number of parameters in the model (including the intercept). A common rule of thumb is to consider an observation as having high leverage if $h_{ii} > \frac{2p}{n}$.

### 5.3 Outliers
Regression outliers are response values that do not fit the current model. We can determine these by looking at the corresponding standardized or internally studentised residuals $r_i$ defined 

$$r_i = \frac{\hat{\epsilon}_i}{s \sqrt{1 - h_{ii}}}, \qquad R_i = \frac{\hat{E}_i}{s\sqrt{1-h_{ii}}}$$

where

- $\hat{E}_i \sim N(0, \sigma^2 (1 - h_{ii}))$ under classic linear model assumptions.
- $\hat{\epsilon}_i = y_i - \hat{y}_i = [(I - H) y]_i$
- $s^2 = \frac{1}{n - p} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$ is the unbiased estimator of $\sigma^2$, where $p$ is the number of parameters in the model (including the intercept).

If model's assumptions hold, then $R_i \sim t_{n - k}$ for large $n$. Thus, we can use $r_i$ to identify outliers by checking if $|r_i|$ is large. A common rule of thumb is to consider an observation as an outlier if $|r_i| > 2$.

### 5.4 Q-Q Plots


### 5.5 Cook's Distance
A useful measure of the influence of a single observation is the following: it can be shown that the random variable

$$D(Y) = \frac{(\beta - \hat{\beta}(Y))^T X^TX (\beta - \hat{\beta}(Y))}{k s^2} \sim F_{k, n-k}$$

implying that $\{\beta : D(Y) \leq F_{k, n-k, 0.5}\}$ is a 50\% confidence region for $\beta$ (ellipse centered at $\hat{\beta}(Y)$).

Now define $\hat{\beta}_{(i)} (Y)$ to be the estimate of the cofficients of the linear fit with the $i$th observation removed. Then Cook's Distance is defined as

$$D_i = \frac{(\hat{\beta} - \hat{\beta}_{(i)})^T X^TX (\hat{\beta} - \hat{\beta}_{(i)})}{k s^2}$$

$D_i$ is called the Cook's Distance of the $i$th observation, which measures the influence of the $i$th observation on the estimated regression coefficients. If $D_i > F_{k, n-k, 0.5}$, it is conventional to say that the $i$th observation is influential.

It can also be shown that 

$$D_i = \frac{\hat{\epsilon}_i^2}{k s^2} \cdot \frac{h_{ii}}{(1 - h_{ii})^2} = \frac{r_i^2}{k} \cdot \frac{h_{ii}}{1 - h_{ii}}$$

In general, we should not throw points which have signifcantly larger Cook's Distance away without further investigation, as these points may contain important information about the relationship between the response and the predictors. You should only do so if there is a good reason (e.g. entry error or belong to a wrong population).

\newpage

## Chapter 6: Inference in NLMS

Before we move on, these are some of the key results we will need for inference in NLMs.

> **Theorem 6.1: Distributional properties of $\hat{\beta}(Y)$ and $s^2(Y)$**
> Let $Y \sim N(X \beta, \sigma^2 I_n)$ where $rank(X) = k \leq n$ (i.e. $X^TX$ is invertible). Then
> 1. $\hat{\beta}(Y) = (X^TX)^{-1} X^T Y \sim N(\beta, \sigma^2 (X^TX)^{-1})$
> 2. $\frac{1}{\sigma^2} (\hat{\beta}(Y) - \beta)^T X^TX (\hat{\beta}(Y) - \beta) \sim \chi^2_k$
> 3. $\hat{\beta}(Y)$ and $s^2(Y)$ are independent.
> 4. $\frac{n-k}{\sigma^2} s^2(Y) \sim \chi^2_{n-k}$

Note:

- **Lemma 2.1:** $AZ \sim N(A \mu, A \Sigma A^T)$
- **Lemma 2.2:** $(Z - \mu)^T \Sigma^{-1} (Z - \mu) \sim \chi^2_n$ for $Z \sim N(\mu, \Sigma)$ and $\Sigma$ is positive definite.
- **Lemma 2.3:** Let $U = AZ$ where $Z \sim N(\mu, \Sigma)$ and $A$ is a matrix such that $A \Sigma A^T$ is positive definite. Then $U$ and $Z - A^T (A \Sigma A^T)^{-1} A \mu$ are independent.

### 6.1 T-Statistic

<!-- Assume $Y \sim N(X \beta, \sigma^2 I_n)$ where $rank(X) = k \leq n$ (i.e. $X^TX$ is invertible). -->

<!-- Let $\alpha \in \mathbb{R}^k$ be a non-zero vector i.e. $\alpha = \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_k \end{bmatrix}$. -->

Recall that

$$\hat{\beta}(Y) = (X^TX)^{-1} X^T Y \sim N(\beta, \sigma^2 (X^TX)^{-1})$$

It follows that

$$\alpha^T \hat{\beta} \sim N(\alpha^T \beta, \sigma^2 \alpha^T (X^TX)^{-1} \alpha)$$

> **Definition 6.1: T-Statistic**
> 
> The t-statistic associated with $\alpha \in \mathbb{R}^{k \times 1}$ is defined as is the random variable
>
> $$
> T(Y) = \frac{\alpha^T \hat{\beta} - \alpha^T \beta}{ s \sqrt{\alpha^T (X^TX)^{-1} \alpha}} \sim t_{n-k}
> $$

where $s^2 = \frac{1}{n - k} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2 = \frac{1}{n-k} (Y - X \hat{\beta})^T (Y - X \hat{\beta}) = \frac{1}{n-k} \sum_{i=1}^{n} \hat{\epsilon}_i^2$ is the unbiased estimator of $\sigma^2$.

<!-- We then have that $T \sim t_{n-k}$. T can be writen as the ratio of

$$Z = \frac{a^T \hat{\beta} - a^T \beta}{\sigma \sqrt{a^T (X^TX)^{-1} a}} \sim N(0,1) \qquad \text{and} \qquad \frac{n-k}{\sigma^2}s^2 \sim \chi^2_{n-k}$$

*Note*

- Although T depends on $\beta$, its distribution does not depend on either $\beta$ or $\sigma^2$. We call a statistic whose distribution does not depend on unknown parameters a *pivot*. -->

> **Corollary 6.1: T-Statistic for 1 Variable**
> Consider $\alpha = (0, \ldots, 0, 1, 0, \ldots, 0)^T$ (1 at the $j$th position), we then have
> 
> $$T_j = \frac{\hat{\beta}_j - \beta_j}{s \sqrt{d_{ii}}} \sim t_{n-k}$$ 
>
> where $d_{ii} = [(X^TX)^{-1}]_{ii}$. The **standard error** of the coefficient estimator $\hat{\beta}_j$ is given by $s \sqrt{d_{ii}}$.

Other combinations of $\alpha$:

- Taking $\alpha = (0, \ldots, 0, -1, 0, \ldots, 0, 1, 0, \ldots, 0)^T$ ($-1$ at the $i$th position and $1$ $j$th position), gives $a^T \beta = \beta_j - \beta_i$. This allows us to do inference on the difference between two regression coefficients $\beta_j$ and $\beta_i$ (e.g. $H_0: \beta_j = \beta_i$ vs $H_1: \beta_j \neq \beta_i$).
- Taking $\alpha^T = x_i^T = (x_{i1}, x_{i2}, \ldots, x_{ik})$ (the $i$th row of $X$), gives 
$$a^T \beta = x_i^T \beta = \mathbb{E}[Y_i | x_i^T]$$

which is the expected response at the predictor value $x_i$.

### 6.2 Interval Estimation

Using our results that

$$T = \frac{\alpha^T \hat{\beta} - \alpha^T \beta}{s \sqrt{\alpha^T (X^TX)^{-1} \alpha}} \sim t_{n-k}$$

we can deduce that the 

> **Theorem 3.1: Confidence Intervals for Normal Linear Models**
> The $100(1 - \alpha)\%$ confidence interval for $\alpha^T \beta$ is given by
>
> $$\mathbb{P} \bigg[ -t_{n-k, \alpha/2} \leq T \leq t_{n-k, \alpha/2} \bigg] = 1 - \alpha$$
>
> which can be rearranged to give the interval estimate
> 
> $$\alpha^T \hat{\beta} \pm t_{n-k, \alpha/2} s \sqrt{\alpha^T (X^TX)^{-1} \alpha}$$
> 
> where $t_{n-k, \alpha/2}$ is defined as the value such that $\mathbb{P}[T > t_{n-k, \alpha/2}] = \frac{\alpha}{2}$ for $T \sim t_{n-k}$. i.e. $t_{n-k, \alpha/2}$ is the $100(1-\frac{\alpha}{2})$th quantile of the $t$-distribution with $n-k$ degrees of freedom.

**Confidence Intervals for Regression Coefficients**

Take $\alpha = (0, \ldots, 0, 1, 0, \ldots, 0)^T$ (1 at the $i$th position), we have that

<!-- $$\bigg( \hat{\beta}_i - t_{n-k, \alpha/2} s \sqrt{d_{ii}}, \hat{\beta}_i + t_{n-k, \alpha/2} s \sqrt{d_{ii}} \bigg)$$ -->

$$\hat{\beta}_i \pm t_{n-k, \alpha/2} s \sqrt{d_{ii}}$$

where $d_{ii} = [(X^TX)^{-1}]_{ii}$ is the $100(1 - \alpha)\%$ confidence interval for the $i$th regression coefficient $\beta_i$. $s \sqrt{d_{ii}}$ is the standard error of the coefficient estimator $\hat{\beta}_i$.

*Note*: Even though an estimate is non-zero, it can be statistically insignificant if the confidence interval contains 0. Likewise, an estimate can be zero but statistically significant if the confidence interval does not contain 0.

**Confidence Intervals for Response Expectation**

Suppose we have fit a linear model and now wish to use our model to estimate $\mathbb{E}[Y | X = x^T]$ the expected value of the respose given a value $x^T$ of the predictor variables. Recall that

$$\mathbb{E}[Y | X = x^T] = x^T \beta$$

The corresponding interval estimate is given by

$$x^T \hat{\beta} \pm t_{n-k, \alpha/2} s \sqrt{x^{T} (X^TX)^{-1} x}$$

<!-- $$\bigg( x^T \hat{\beta} - t_{n-k, \alpha/2} s \sqrt{x^{T} (X^TX)^{-1} x}, x^{T} \hat{\beta} + t_{n-k, \alpha/2} s \sqrt{x^{T} (X^TX)^{-1} x} \bigg)$$ -->

### 6.2 Hypothesis Testing

We often wish to test the **null hypothesis** $H_0: \beta = 0$ against the **alternative hypothesis** $H_1: \beta \neq 0$ for some $1 \leq i \leq k$ to determine whether the predictor variable $x_i$ has a significant effect on the response variable $Y$. We do this by defining

> **Theorem 6.2: t-test for $\beta_i$**
> 
> $$T = \frac{\hat{\beta}_i - 0}{s \sqrt{d_{ii}}} = \frac{\hat{\beta}_i}{s \sqrt{d_{ii}}} \sim t_{n-k}$$
> 
> where $d_{ii} = [(X^TX)^{-1}]_{ii}$ is the $i$th diagonal element of $(X^TX)^{-1}$. $s \sqrt{d_{ii}}$ is the standard error of the coefficient estimator $\hat{\beta}_i$.

**Rejection Region with Alpha**
A size $\alpha$ rejection region for $C_\alpha \subset \mathbb{R}$ is given by $\mathbb{P}[T \in C_\alpha | H_0] = \alpha$. For a two-sided test, the symmetric rejection region is given by

$$C_\alpha = (-\infty, -t_{n-k, \alpha/2}) \cup (t_{n-k, \alpha/2}, \infty)$$

where $\mathbb{P}[|T| \geq t_{n-k, \alpha/2} | H_0] = \tfrac\alpha2$. 

**Rejection with p-value**
Alternatively, we can represent in p-value terms, given an observed value

$$t_{obs} = T(y) = \frac{\hat{\beta}_i}{s \sqrt{d_{ii}}}$$

Where we define the p-value as

$$p = \mathbb{P}\left(|T| \geq |t_{obs}| | H_0\right) = \mathbb{P} \left(T \geq |t_{obs}|\right) + \mathbb{P}\left(T \leq -|t_{obs}| | H_0\right) = 2 (1 - F_{t_{n-k}}(|t_{obs}|))$$

where $F_{t_{n-k}}$ is the cumulative distribution function of the $t_{n-k}$ distribution.

- If $p > \alpha$, we **do not have enough evidence to reject** $H_0$ and so $\beta_i$ is statistically zero/insignificant.

- If $p \leq \alpha$, we **reject** $H_0$ and **accept** $H_1$ and so $\beta_i$ is statistically non-zero/significant.

*Note*: t-statistic in R model summary are not generally independent of each other. They are computed by assuming all other variables are in the model. Thus, removing/adding variables can change the t-statistics and p-values of other variables.

More generally, we can use the t-statistic to test the hypothesis

$$H_0: \alpha^T \beta = 0 \quad \text{vs} \quad H_1: \alpha^T \beta \neq 0$$

$$T = \frac{\alpha^T \hat{\beta} - 0}{s \sqrt{\alpha^T (X^TX)^{-1} \alpha}} = \frac{\alpha^T \hat{\beta}}{s \sqrt{\alpha^T (X^TX)^{-1} \alpha}} \sim t_{n-k}$$

Example: To test $H_0: \beta_A = \beta_B$ vs $H_1: \beta_A \neq \beta_B$, we take $\alpha^T = (1, -1)$ and $\beta = (\beta_A, \beta_B)^T$. The t-statistic will then be distributed as $t_{n-2}$.

**Limitations of t-tests**
Only allows us to test a hypothesis of the from $H_0: \alpha^T \beta = c$ where $\alpha \in \mathbb{R}^{k \times 1}$, $\beta \in \mathbb{R}^{k \times 1}$ and $c \in \mathbb{R}$. The t-test therefore imposes one constant, whereas we may wish to test more than one constraint on $\beta$ simultaneously. (e.g. $\beta_1 = \beta_2 = 0$)

In order to do so, we need to consider the **F-test** to test constraints of the form $H_0: A \beta = C$ where $A \in \mathbb{R}^{m \times k}$, $\beta \in \mathbb{R}^{k \times 1}$ and $C \in \mathbb{R}^{m \times 1}$ for some $m \leq k$.

### 6.3 F-Test

**Nested Linear Models**
Suppose we have n observations for which we consider the linear model $M_2$ given by 

$$Y_i = \beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \beta_3 x_{i3} + \epsilon_i, \qquad i = 1, 2, \ldots, n$$

Now suppose we impose the condition $\beta_2 = \beta_3 = 0$. This produces a smaller model $M_1$ given by

$$Y_i = \beta_0 + \beta_1 x_{i1} + \epsilon_i, \qquad i = 1, 2, \ldots, n$$

$M_1$ is a special case of $M_2$ obtained by imposing two linear constraints $\beta_2 = \beta_3 = 0$ on $M_2$. We can express these linear constraints in matrix form as

$$A \beta = C \quad \text{where} \quad A = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix} \in \mathbb{R}^{2 \times 4}, \quad \beta = \begin{bmatrix} \beta_0 \\ \beta_1 \\ \beta_2 \\ \beta_3 \end{bmatrix} \in \mathbb{R}^{4 \times 1}, \quad C = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \in \mathbb{R}^{2 \times 1}$$

We say that $M_1$ is nested within $M_2$. More generally, 

> **Definition 6.2: Nested Linear Model**
>
> Let $M_1$ be a linear model with a parameter vector of length $k$ and $M_2$ be a linear model with a parameter vector of length $k_2$. Suppose $k_2 > k_1$ and let q = $k_2 - k_1$. 
> We say that $M_1$ is **nested** within $M_2$ if $M_1$ if there exists a matrix $A \in \mathbb{R}^{q \times k_2}$ of rank $q$ and a vector $C \in \mathbb{R}^{q \times 1}$ such that the parameters $M_1$ is obtained from $M_2$ by imposing the condition $A \beta = C$.

We refer to $M_2$ as the 'larger' model and $M_1$ as the 'smaller' model. The smallest model we will usually consider is the so-called null model which contains only the intercept term i.e. $Y_i = \beta_0 + \epsilon_i$.

> **Definition 6.3: Null Model**
>
> Suppose we have $n$ observations $Y_1, Y_2, \ldots, Y_n$. The null model is the linear model given by
>
> $$
> Y_i = \beta_0 \mathbb{1}_{n \times 1}+ \epsilon_i, \qquad i = 1, 2, \ldots, n
> $$

The null model is the simplest statistical model for a dataset. It contains no predictor variables apart from the offset.

#### 6.3.1 **Decomposition of the total sum of squares**
Suppose we have a model $M_1$ given by 

$$Y = X \beta + \epsilon$$

and a nested model given by $M_0$ 

$$Y = \beta_0 \mathbb{1}_n + \epsilon$$

In particular, 

$$X = \begin{bmatrix} 1 & x_{11} & x_{12} & \ldots & x_{1p} \\ 1 & x_{21} & x_{22} & \ldots & x_{2p} \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ 1 & x_{n1} & x_{n2} & \ldots & x_{np} \end{bmatrix}, \qquad p = k-1$$

> **Theorem 6.1: Decomposition of the Total Sum of Squares**
>
> If the null model is nested within the full model, then
>
> $$
> \sum_{i=1}^n (y_i - \bar{y})^2 = \sum_{i=1}^n (\hat{y}_i - \bar{y})^2 + \sum_{i=1}^n (y_i - \hat{y}_i)^2
> $$
>
> $$
> TSS = RegSS + SSE/RSS
> $$
>
> where $\bar{y} = \frac{1}{n} \sum_{i=1}^n y_i$ is the sample mean of the observed responses, $\hat{y}_i$ are the fitted values from the full model.

- *TSS* = $\sum_{i=1}^n (y_i - \bar{y})^2$ : Total Sum of Squares 
- *RegSS* = $\sum_{i=1}^n (\hat{y}_i - \bar{y})^2$ : Regression Sum of Squares
- *SSE* (also called *RSS*) = $\sum_{i=1}^n (y_i - \hat{y}_i)^2$ : Sum of Squared Errors / Residual Sum of Squares

*Proof*
This proof can be done two ways: Geometric and Algebraic. 

**Geometric Proof**
Omitted for now.
<!-- Define the 2-norm $\|u\|^2 = u^T u = \sum_{i=1}^n u_i^2$ for any vector $u \in \mathbb{R}^{n \times 1}$. Then, we can rewrite the sums of squares as follows:

$$\|y - \bar{y} \mathbb{1}_n\|^2 = \|y - \hat{y}\|^2 + \|\hat{y} - \bar{y} \mathbb{1}_n\|^2$$

where $\mathbb{1}_n = \begin{bmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{bmatrix} \in \mathbb{R}^{n \times 1}$.

To see this result is true, note that since the null model is nested in $M$, we have $\mathbb{1}_n \in C(X)$, the column space of $X$. Then we can write 

$$\hat{y} - \bar{y} \mathbb{1}_n \in C(X) \quad \text{and} \quad y - \hat{y} \in C(X)^{\perp}$$

$$
\begin{aligned}
y - \bar{y} \mathbb{1}_n & = \|y - \hat{y}\|^2 + \|\hat{y} - \bar{y} \mathbb{1}_n\|^2 + 2 (y - \hat{y})^T (\hat{y} - \bar{y} \mathbb{1}_n) \\
& = \|y - \hat{y}\|^2 + \|\hat{y} - \bar{y} \mathbb{1}_n\|^2
\end{aligned}
$$

where the cross term is zero since $y - \hat{y} \in C(X)^{\perp}$ and $\hat{y} - \bar{y} \mathbb{1}_n \in C(X)$. -->

<!-- ![ST961 2025-11-26 Diagram for Residuals](./images/20251126_proofforresiduals.png) -->

**Algebraic Proof**

In OLS, there are two important properties of the residuals (TO BE DONE PROOF):
1. Residuals sum to zero: $\sum_{i=1}^n \hat{\epsilon}_i = 0$
2. Residuals are orthogonal to fitted values: $\sum_{i=1}^n \hat{\epsilon}_i \hat{y}_i = 0$

Therefore, we have that from property 1,

$$\sum_{i=1}^n \hat{\epsilon}_i = \sum_{i=1}^n (y_i - \hat{y}_i) = 0$$

Using this property, we can deduce that

$$
\begin{aligned}
\sum_{i=1}^n (y_i - \bar{y})^2 & = \sum_{i=1}^n \big( (y_i - \hat{y}_i) + (\hat{y}_i - \bar{y}) \big)^2 \\
& = \sum_{i=1}^n (y_i - \hat{y}_i)^2 + \sum_{i=1}^n (\hat{y}_i - \bar{y})^2 + 2 \sum_{i=1}^n (y_i - \hat{y}_i)(\hat{y}_i - \bar{y}) \\
& = \sum_{i=1}^n (y_i - \hat{y}_i)^2 + \sum_{i=1}^n (\hat{y}_i - \bar{y})^2
\end{aligned}
$$

### 6.4 Analysis of Variance (ANOVA)

<!-- Assume as usual a NLM $Y \sim N(X \beta, \sigma^2 I_n)$ where $rank(X) = k \leq n$ with a nested null model and write

$$\beta = \begin{bmatrix} \beta_0 \\ \beta^* \end{bmatrix} = \begin{bmatrix} \beta_0 \\ \beta_1 \\ \vdots \\ \beta_{k-1} \end{bmatrix}$$ -->

<!-- We want to consider the distribution of the terms in this expression

$$\sum_{i=1}^n (y_i - \bar{y})^2 = \sum_{i=1}^n (\hat{y}_i - \bar{y})^2 + \sum_{i=1}^n (y_i - \hat{y}_i)^2$$ -->

The test for regression is defined as

$$
H_0: \beta^* = 0 \quad \text{vs} \quad H_1: \beta^* \neq 0.
$$

This is also the assumption that the null model is true. We already know that **(PROOF TO BE DONE)**

$$\frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2}{\sigma^2}  = \frac{SSE}{\sigma^2}  \sim \chi^2_{n-k}$$

and under $H_0$ we also have

$$\frac{\sum_{i=1}^{n} (y_i - \bar{y})^2}{\sigma^2} = \frac{TSS}{\sigma^2} \sim \chi^2_{n-1} \qquad \text{and} \qquad \frac{\sum_{i=1}^n (\hat{y}_i - \bar{y})^2}{\sigma^2} = \frac{RegSS}{\sigma^2} \sim \chi^2_{k-1}$$

<!-- *Proof*

Under $H_0: \beta^* = 0$, we have that $Y \sim N(\beta_0 \mathbb{1}_n, \sigma^2 I_n)$ and so $Y_i \sim N(\beta_0, \sigma^2)$ i.e. the responses $y_i$ are i.i.d. $N(\beta_0, \sigma^2)$ random variables.

$$ \frac{\sum_{i=1}^n (y_i - \bar{y})^2}{\sigma^2}  \sim \chi^2_{n-1}$$

and

$$ \frac{\sum_{i=1}^n (\hat{y}_i - \bar{y})^2}{\sigma^2} \sim \chi^2_{k-1}$$

is the projection of this onto column space of X with rank k-1.

So we have that under $H_0: \beta^* = 0$,

$$\frac{\sum_{i=1}^n (y_i - \bar{y})^2}{\sigma^2} = \frac{\sum_{i=1}^n (\hat{y}_i - \bar{y})^2}{\sigma^2} + \frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2}{\sigma^2}$$

other than $\frac{RSS}{\sigma^2}$, the two other terms are conditioned on $H_0$.  -->

Exercise (TO BE DONE): **$\frac{RegSS}{\sigma^2}$ and $\frac{SSE}{\sigma^2}$ are independent**.

From **Definition 1.3**, if $U \sim \chi^2_{d_1}$ and $V \sim \chi^2_{d_2}$ are independent, then

$$F = \frac{U/d_1}{V/d_2} \sim F_{d_1, d_2}$$

where $F_{d_1, d_2}$ is the F-distribution with $d_1$ and $d_2$ degrees of freedom. 

> **Definition 6.4: F-Statistic for NLM**
> The F-statistic for the normal linear model $Y = X \beta + \epsilon$ with nested null model is defined as the random variable
> 
> $$F = \frac{RegSS/(k-1)}{SSE/(n-k)} = \frac{\sum_{i=1}^n (\hat{y}_i - \bar{y})^2 / (k-1)}{\sum_{i=1}^n (y_i - \hat{y}_i)^2 / (n-k)} \sim F_{k-1, n-k}$$
> under the null hypothesis $H_0: \beta^* = 0$ where $k$ is the number of parameters in the full model including the intercept.

Alternatively, we can interpret the F-statistic as the difference in the SSE between the null model and the full model adjusted by their respective degrees of freedom.

$$F = \frac{(SSE_0 - SSE_1)/(k-1)}{SSE_1/(n-k)} \sim F_{k-1, n-k} \text{ under } H_0$$

where $SSE_0 = \sum_{i=1}^n (y_i - \bar{y})^2$ is the SSE for the null model and $SSE_1 = \sum_{i=1}^n (y_i - \hat{y}_i)^2$ is the SSE for the full model.

<p align="center">
  <img src="./images/chap6_anovatable.png" alt="ANOVA Table" width="800" height="300"/>
  <img src="./images/chap6_anovatable.png" alt="ANOVA Table" width="800" height="300"/>
</p>

#### 6.4.1 Deviance

Defining

$$D_0(Y) = \sum_{i=1}^n (y_i - \bar{y})^2, \quad D_1(Y) = \sum_{i=1}^n (y_i - \hat{y}_i)^2$$

where $D_0$ is the deviance corresponding to the null model and $D_1$ is the deviance corresponding to the full model, we can rewrite the F-statistic as

$$F = \frac{(D_0 - D_1)/(k-1)}{D_1/(n-k)}$$

Deviance gives a **measure of the part of the data not explained by the model**. The numerator measures the reduction in deviance achieved by moving from the null model to the full model. 

F adjusts these by the relevant degrees of freedom and measures change relative to $D_1$, the deviance of the full model.

If the full model 'explains' the data much better than the null model, we would expect $D_1$ to be much smaller than $D_0$ and so $F$ to be large.

*Note*

For a particular set of observed values $\{(x_i^T, y_i): i = 1, ..., n\}$, we can compute the observed value of the F-statistic as

$$f_{obs} = \frac{\sum_{i=1}^n (\hat{y}_i - \bar{y})^2 /(k-1)}{\sum_{i=1}^n (y_i - \hat{y}_i)^2 /(n-k)} = \frac{RegSS / (k-1)}{SSE / (n-k)}$$

The corresponding p-value for the hypothesis test $H_0: \beta^* = 0$ vs $H_1: \beta^* \neq 0$ is given by

$$p = \mathbb{P}[F_{k-1, n-k} \geq f_{obs} | H_0] = 1 - F(f_{obs})$$

where $F$ is the cumulative distribution function of the $F_{k-1, n-k}$ distribution under $H_0$. We reject $H_0$ at significance level $\alpha$ if $p < \alpha$.

#### 6.4.2 General Model Comparison / Distribution of F-statistic

> **Theorem 6.3: Distribution of F-statistic**
> Let the normal linear model $M_2$ be given by $Y = X \beta + \epsilon$ where $X \in \mathbb{R}^{n \times k}$. Let $A \in \mathbb{R}^{q \times k}$ be a matrix of rank $q$ and let $C \in \mathbb{R}^{q \times 1}$. Consider the nested model $M_1$ obtained from $M_2$ by imposing the constraint $A \beta = C$. We wish to test the hypothesis
> 
> $$H_0: A \beta = C \quad \text{against} \quad H_1: A \beta \neq C$$
> 
> Let $D_2(Y) = (Y - X \hat{\beta})^T (Y - X \hat{\beta})$ where $\hat{\beta}$ is the least squares / MLE for $\hat{\beta}$ in model $M_2$, the full model. 
> Let $D_1(Y) = (Y - X \hat{\beta}_H)^T (Y - X \hat{\beta}_H)$ where $\hat{\beta}_H$ is the least squares / MLE for $\hat{\beta}$ in model $M_1$, the smaller model.
> Since we are imposing $q$ constraints on $\beta \in \mathbb{R}^{k \times 1}$, $\hat{\beta}_H \in \mathbb{R}^{(k-q) \times 1}$, we define the F-statistic as
> 
> $$F = \frac{(D_1 - D_2)/q}{D_2/(n-k)} \sim F_{q, n-k} \text{ under } H_0$$

*Example: ANOVA on Nested Models*

Consider the two nested models

- Full: $Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \beta_3 X_3 + \epsilon$
- Nested: $Y = \beta_0 + \beta_1 X_1 + \epsilon$

The difference in coefficients is $k = 4 - 2 = 2$.The additional coefficients in $M_F$ are $\boldsymbol{\beta}_{extra} = (\beta_2, \beta_3)$. The hypotheses would be:

$$H_0: \beta_2 = 0 \text{ and } \beta_3 = 0$$

$$H_a: \beta_2 \neq 0 \text{ or } \beta_3 \neq 0 \text{ (or both)}$$

and the F-statistic would be

$$F = \frac{(\text{RSS}_R - \text{RSS}_F) / (\text{df}_R - \text{df}_F)}{\text{RSS}_F / \text{df}_F} = \frac{(D_{nested} - D_{full})/2}{D_{full}/(n-4)} \sim F_{2, n-4} \text{ under } H_0$$

where $D_{nested}$ is the deviance of the nested model and $D_{full}$ is the deviance of the full model.

Proof: Omitted for now. In ST961 notes part 2, Appendix D.

### 6.5 Model Selection

#### 6.5.1 Coefficient of Determination ($R^2$)

> **Definition 6.2: Coefficient of Determination ($R^2$)**
> 
> $$R^2 = \frac{RegSS}{TSS} = 1 - \frac{SSE}{TSS} = 1 - \frac{D_1}{D_0} = 1 - \frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2}{\sum_{i=1}^n (y_i - \bar{y})^2}$$
> 
> where $D_1$ is the deviance of the full model and $D_0$ is the deviance of the null model.

*Properties of $R^2$*

- $0 \leq R^2 \leq 1$, Follows from $0 \leq SSE (D_1) \leq TSS (D_0)$
- Measures the proportion of variance in the response variable explained by the predictor variables in the model.

<!-- *Note*
- $R^2 = 0$ corresponds to $SSE (D_1) = TSS (D_0)$ i.e. full model fits same as null model, the model does not explain any of the variability in the data.
- $R^2 = 1$ corresponds to $SSE (D_1) = 0$ i.e. full model fits data perfectly, the model explains all the variability in the data. -->

#### 6.5.2 Adjusted $R^2$

Deviance of a model usually decreases as we add more predictor variables. Thus, $R^2$ will always increase as we add more variables, even if they are not statistically significant. Hence, sometimes we use adjusted $R^2$ defined as

> **Definition 6.3: Adjusted Coefficient of Determination (Adjusted $R^2$)**
> $$\begin{aligned} R^2_{adj} &= 1 - \frac{SSE / (n - k)}{TSS / (n - 1)} \\&= 1 - \frac{s^2_{error}}{s^2_{total}} \\
&= 1 - \left( \frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2 / (n - k)}{\sum_{i=1}^n (y_i - \bar{y})^2 / (n - 1)} \right) \\
&= 1 - (1 - R^2) \frac{n - 1}{n - k}
\end{aligned}$$
> where $k$ is the number of parameters in the model (including intercept).

where $k$ is the number of parameters in the model (including intercept) accounts for the complexity of the model.

#### 6.5.3 Akaike Information Criterion (AIC)
> **Definition 6.4: Akaike Information Criterion (AIC)**
>
> Let $\ell(\beta, \sigma^2)$ be the log-likelihood function for a normal linear model with parameter vector $\beta \in \mathbb{R}^{k \times 1}$ and variance $\sigma^2$. The Akaike Information Criterion (AIC) is defined as
>
> $$
> AIC = -2 \ell(\hat{\beta}, \hat{\sigma}^2) + 2k
> $$
>
> where $\hat{\beta}$ is the MLE for $Y$ and $\hat{\sigma}^2 = \frac{SSE}{n}$ is the MLEs for error variance.

It can also be shown that

$$AIC = n \log\left(\frac{SSE}{n}\right) + 2k + \text{constant}$$

*Proof* **(TO BE DONE)**

We favour models with lower AIC values. AIC balances the decrease in SSE with increase in number of predictors $k$. One advantage of AIC over adjusted $R^2$ is that AIC has a straightforward generalization to GLMs.

\newpage

## Chapter 7: Categorical Variables

Qualitative predictor variables are called categorical variables or factors.

### 7.1 Default method - Picking a reference level

If we have d levels for a categorical variable we create d-1 indicator variables (0/1) to represent the levels, called dummy or indicator variables. One level is chosen as the reference level and the other levels are compared to this reference level.

$$Y = \beta_0 + \beta_1 X_1 + \mu_B x_B + \mu_C x_C + \epsilon$$

where

$$x_{iB} = \begin{cases} 1 & \text{if the observation is in Class B} \\ 0 & \text{otherwise (i.e., Class A or Class C)} \end{cases}$$

$$x_{iC} = \begin{cases} 1 & \text{if the observation is in Class C} \\ 0 & \text{otherwise (i.e., Class A or Class B)} \end{cases}$$

The design matrix is then defined by

$$\mathbf{X} = \begin{bmatrix} 1 & x_{11} & x_{1B} & x_{1C} \\ 1 & x_{21} & x_{2B} & x_{2C} \\ \vdots & \vdots & \vdots & \vdots \\ 1 & x_{n1} & x_{nB} & x_{nC} \end{bmatrix} \qquad \boldsymbol{\beta} = \begin{bmatrix} \beta_0 \\ \beta_1 \\ \mu_B \\ \mu_C \end{bmatrix}$$

where $D_{iB}, D_{iC}$ are the values of the dummy variables for observation i and the coefficient matrix is given by $\boldsymbol{\beta}$.

If observations are ordered by brand, the design matrix looks like

$$\mathbf{X} = \begin{bmatrix} 1 & x_{11} & 0 & 0 \\ 1 & x_{21} & 0 & 0 \\ \vdots & \vdots & \vdots & \vdots \\ 1 & x_{m1} & 0 & 0 \\ 1 & x_{(m+1)1} & 1 & 0 \\ 1 & x_{(m+2)1} & 1 & 0 \\ \vdots & \vdots & \vdots & \vdots \\ 1 & x_{(2m)1} & 1 & 0 \\ 1 & x_{(2m+1)1} & 0 & 1 \\ 1 & x_{(2m+2)1} & 0 & 1 \\ \vdots & \vdots & \vdots & \vdots \\ 1 & x_{n1} & 0 & 1 \end{bmatrix}$$

where $m$ is the number of observations for each brand.

We then use the usual process of fitting a linear model and obtain estimates $\hat{\beta_0}, \hat{\beta}_1, \hat{\mu}_B, \hat{\mu}_C$ of the parameters.

$$ \hat{Y} = \hat{\beta_0} + \hat{\beta}_1 X_1 + \hat{\mu}_B D_B + \hat{\mu}_C D_C$$

So we get three regression lines, one for each brand:

- Brand A (reference level): $\hat{Y} = \hat{\beta_0} + \hat{\beta}_1 X_1$
- Brand B: $\hat{Y} = (\hat{\beta_0} + \hat{\mu}_B) + \hat{\beta}_1 X_1$
- Brand C: $\hat{Y} = (\hat{\beta_0} + \hat{\mu}_C) + \hat{\beta}_1 X_1$

### 7.2 Alternative parametrizations

#### 7.2.1 No reference level

We can choose to not have a reference level by including all d levels of the categorical variable as dummy variables.

$$Y = \beta_1 X_1 + \mu_A x_A + \mu_B x_B + \mu_C x_C + \epsilon$$

where $x_A, x_B, x_C$ are dummy variables for each category. The design matrix is then defined by

$$\mathbf{X} = \begin{bmatrix} x_{11} & x_{1A} & x_{1B} & x_{1C} \\ x_{21} & x_{2A} & x_{2B} & x_{2C} \\ \vdots & \vdots & \vdots & \vdots \\ x_{n1} & x_{nA} & x_{nB} & x_{nC} \end{bmatrix},  \qquad \boldsymbol{\beta} = \begin{bmatrix} \beta_1 \\ \mu_A \\ \mu_B \\ \mu_C \end{bmatrix}, \qquad rank(X) = 4 = k$$

Fitting the linear model gives estimates $\hat{\beta}_1, \hat{\mu}_A, \hat{\mu}_B, \hat{\mu}_C$ where the relationship between these estimates is given by

- Brand A (reference level): $\hat{Y} = \hat{\beta}_1 X_1 + \hat{\mu}_A$
- Brand B: $\hat{Y} = \hat{\beta}_1 X_1 + \hat{\mu}_B$
- Brand C: $\hat{Y} = \hat{\beta}_1 X_1 + \hat{\mu}_C$
- 
#### 7.2.2 Centering around mean of $X$

We could also reparameterize $X$ by centering it around its mean value $\bar{x}_j$.

$$Y = \beta_1 (X_j - \overline{X}) + \mu_A D_A + \mu_B D_B + \mu_C D_C + \epsilon$$

Fitting the linear model gives estimates $\hat{\beta}_1, \hat{\mu}_A, \hat{\mu}_B, \hat{\mu}_C$ 

- Brand A (reference level): $\hat{Y} = \hat{\mu}_A + \hat{\beta}_1 (X_j - \overline{X})$
- Brand B: $\hat{Y} = \hat{\mu}_B + \hat{\beta}_1 (X_j - \overline{X})$
- Brand C: $\hat{Y} = \hat{\mu}_C + \hat{\beta}_1 (X_j - \overline{X})$


### 7.3 Interaction Terms
If we wish to have non-parallel regression lines, we can include interaction terms between the categorical variable and the continuous predictor variable.

$$Y= \beta_0 + \beta_1 X_1 + \mu_B x_B + \mu_C x_C + \gamma_B (x_B \cdot X_1)+ \gamma_C (x_C \cdot X_1) + \epsilon$$

Then we get that the regression lines are given by:

- Brand A (reference level): $\hat{Y} = \hat{\beta_0} + \hat{\beta}_1 X_1$
- Brand B: $\hat{Y} = (\hat{\beta_0} + \hat{\mu}_B) + (\hat{\beta}_1 + \hat{\gamma}_B) X_1$
- Brand C: $\hat{Y} = (\hat{\beta_0} + \hat{\mu}_C) + (\hat{\beta}_1 + \hat{\gamma}_C) X_1$

The design matrix is then defined by

$$\mathbf{X} = \begin{bmatrix} 1 & x_{11} & x_{1B} & x_{1C} & (x_{1B} \cdot x_{11}) & (x_{1C} \cdot x_{11}) \\ 1 & x_{21} & x_{2B} & x_{2C} & (x_{2B} \cdot x_{21}) & (x_{2C} \cdot x_{21}) \\ \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\ 1 & x_{n1} & x_{nB} & x_{nC} & (x_{nB} \cdot x_{n1}) & (x_{nC} \cdot x_{n1}) \end{bmatrix}$$

\newpage
## Chapter 8: Generalized Linear Models (GLMs)

The assumptions of normal linear models are often too restrictive. In particular, we assume

1. Variance $\sigma^2$ is constant for all observations
2. Expecation of reposone variable $Y$ is highly related to the predictor variables $x_1, ..., x_k$ through a linear relationship i.e. $\mathbb{E}[Y] = \beta_1 x_1 + ... + \beta_k x_k$

To relax these assumptions, we consider a more general class of models.

<p align="center">
  <img src="./images/chap7_glms.png" alt="GLM Diagram" width="400" length="400">
</p>

### 8.1 Definition

Generalized Linear Models (GLMs) consist of two components:

**1. Random Component:** The response variable $Y$ follows a distribution from the exponential dispersion model (EDM) family with pdf/pmf given by

$$f(y; \theta, \phi) =  a(y, \phi) \exp\left\{ \frac{y \theta - \kappa(\theta)}{\phi} \right\}$$

where 

- $\theta$ is the canonical parameter
- $\phi$ is the dispersion parameter, may be free or fixed (e.g., fixed for Poisson and Binomial $\phi = 1$)
- $\kappa(\theta)$ is the cumulant function
- $a(y, \phi)$ is a normalizing function. Ensures that $\int_S f(y; \theta, \phi) dy = 1$ or $\sum_{y \in S} f(y; \theta, \phi) = 1$).

**2. Systematic Component:** The mean of the response variable $\mu = \mathbb{E}[Y]$ is related to the predictor variables $x_1, x_2, ..., x_k$ through a **link function** $g(\cdot)$ such that

$$g(\mu) = \eta = \beta_0 + \sum_{j=1}^k \beta_j x_j = X \beta$$

Formally, it is can be defined as 

$$\begin{cases} Y_i \sim \text{EDM}(\mu_i, \phi) \qquad \text{(random)} \\ g(\mu_i) = \eta_i = X_i^T \beta \qquad \text{(systematic)} \end{cases}$$

### 8.2 Exponential Dispersion Models (EDMs) and Notes

Questions: What are the EDMs? How do you express the EDMs in the canonical form? 

#### 8.2.1 MGF and Cumulant Function
<!-- EDMs have have simple MGFs. The MGF for a variable $y$ with density function given by $\mathcal{P}(y)$ is 

$$M_Y(t) = \mathbb{E}[e^{tY}] = 
\begin{cases} 
\int_S \mathcal{P}(y) e^{ty}  \, dy & \text{if } Y \text{ is continuous} \\ 
\sum_{y \in S} \mathcal{P}(y) e^{ty}  & \text{if } Y \text{ is discrete} 
\end{cases}$$

for all values of $t$ such that the expectation exists. The cumulant generating function (CGF) is defined as

$$K_Y(t) = \log M_Y(t) = \log E[e^{ty}]$$

The CGF is used to derive the cumulants of a distribution. The n-th cumulant $\kappa_n$ is given by the n-th derivative of the CGF evaluated at $t=0$:

$$\kappa_n = K_Y^{(n)}(0) = \left. \frac{d^n}{dt^n} K_Y(t) \right|_{t=0}$$

Using the CGF, we can derive the mean and variance of a distribution as follows:
$$\mathbb{E}[Y] = \kappa_1 = K_Y'(0) \qquad \operatorname{Var}(Y) = \kappa_2 = K_Y''(0)$$

For an EDM, the MGF, and thus the CGF, has a simple form. The MGF is given by

$$M_Y(t) = E[\exp(ty)] = \int_S \exp(ty) a(y,\phi) \exp\left\{ \frac{y \theta - b(\theta)}{\phi} \right\} \, dy = \exp\left\{ \frac{b{\theta'} - b(\theta)}{\phi} \right\} \int_S a(y,\phi) \exp\left\{ \frac{y \theta' - b(\theta')}{\phi} \right\}$$

where $\theta' = \theta + t\phi$. Since the integral is 1, we have that

$$M_Y(t) = \exp\left\{ \frac{b(\theta + t\phi) - b(\theta)}{\phi} \right\}$$ -->
For an EDM, the moment generating function (MGF) is given by
$$\boxed{\kappa_Y(t) = \log M_Y(t) = \frac{b(\theta + t\phi) - b(\theta)}{\phi}}$$

$$\kappa_Y'(t) = b'(\theta + t\phi)$$

$$\kappa_Y''(t) = \phi b''(\theta + t\phi)$$

Hence, we have that

$$\kappa_r = \phi^{r-1} \frac{d^r \kappa{(\theta)}}{d \theta^r}$$

where $\kappa(\theta)$ is the cumulant function of the EDM.

$$\mathbb{E}[Y | \phi, \theta] = \kappa_Y'(0) = \kappa'(\theta)$$

$$\operatorname{Var}(Y | \phi, \theta) = \kappa_Y''(0) = \phi \kappa''(\theta)$$

Note: Mean is independent of $\phi$ but variance is dependent on $\phi$. If the CGF exists then it uniquely defines the distribution.

**Proof : TO BE DONE. In Notes / Textbook.** Obtain MGF of EDM, let $\theta' = \theta + t\phi$ and use the fact that the integral of the pdf $\int_S p(y | \theta^*, \phi) dy = 1$.

#### 8.2.2 Canonical Link Function
Let $\mu = \mathbb{E}[Y | \theta] = \kappa'(\theta)$. Then 

$$\frac{d \mu}{d \theta} = \kappa''(\theta) = \frac{\operatorname{Var}(Y | \phi, \theta)}{\phi} > 0$$

So $\mu$ is a strictly increasing function of $\theta$ and hence invertible so there exists a function $\theta(\mu)$ such that $\theta = \theta(\mu)$. 

For every EDM there exists a function $g$ that maps the mean $\mu$ to the canonical parameter $\theta$ such that

$$g(\mu) = \theta$$

That is called the **canonical link function**. We can also derive it from the canonical mean function $h(\theta) = \kappa'(\theta) = \mu$ so $(\kappa')^{-1} (\mu) = \theta = g(\mu)$.


#### 8.2.3 Mean and Variance, Variance Function
Since $\mu = \mathbb{E}[Y] = \kappa'(\theta)$, we have that $\frac{d \mu}{d \theta} = \kappa''(\theta)$. Thus, we can express the variance as

$$\operatorname{Var}(Y) = \phi \kappa''(\theta) = \phi \frac{d \mu}{d \theta} = \phi V(\mu)$$

where $V(\mu) = \frac{d \mu}{d \theta}$ is called the **variance function**, which uniquely characterizes the EDM.

> **Lemma 7.1**
> $$\theta(\mu) = \int \frac{1}{V(\mu)} \, d\mu$$

> **Lemma 7.2**
> $$\kappa(\theta(\mu)) = \int \frac{\mu}{V(\mu)} \, d\mu$$

Now we can construct the canonical parameter $\theta$ and the cumulant function $\kappa(\theta)$ from the variance function $V(\mu)$.

**Example: Normal Distribution**

$$V(\mu) = 1$$

$$\theta(\mu) = \int \frac{1}{V(\mu)} \, d\mu = \mu$$

$$\kappa(\theta(\mu)) = \int \frac{\mu}{V(\mu)} \, d\mu = \frac{\mu^2}{2}$$

Substituting $\mu = \theta$, we have that $\kappa(\theta) = \frac{\theta^2}{2}$.

Exercise 22: Derive the cumulant function for the scaled binomial and the Poisson distributions from their variance functions. Recall
a. the scaled binomial variance function is V(µ) = µ(1−µ);
b. the Poisson variance function is V(µ) = µ.

#### 8.2.4 Weighted EDMs
Suppose we have independent $Y_i \sim \text{EDM}(\mu_i, \phi)$ for $i = 1, ..., n$ and $w_1, \ldots, w_n$ are fixed weights. The weighted EDM is defined as

$$p(y_i; \mu_i, \phi) = a(y_i, \phi/w_i) \exp\left\{ \frac{w_i [y_i \theta_i - \kappa(\theta_i)]}{\phi} \right\}$$

### 8.3 Unit and Total Deviance of EDMs
#### 8.3.1 Unit Deviance
We have shown that canonical parameter $\theta$ and $\mu = \mathbb{E}[Y]$ are one-to-one functions. Thus we can express the pdf/pmf of an EDM in terms of $\mu$ as

$$t(y, \mu) = \theta y - \kappa(\theta)$$

$$p(y; \mu, \phi) = a(y, \phi) \exp\left\{ - \frac{d(y, \mu)}{2\phi} \right\}$$

where 

$$\boxed{d(y, \mu) = 2 [t(y, y) - t(y, \mu)]}$$ 

is known as the **unit deviance**. $t(\cdot)$ is some function. Derivation is done by just substituting $t(y, \mu)$ into the pdf/pmf of EDM.

> **Proposition 7.1: Unit Deviance**
> The unit deviance of $d(y, \mu)$ is non-negative and exactly zero when $y = \mu$. It is thus a measure of the discrepancy between the expected value $\mu$ and the observed value $y$.

Exercise: Deriving unit deviance for normal, Poisson and scaled binomial distributions.

#### 8.3.2 Unit Deviance on the Boundary
If the parameter space for $\mu$ is bounded, and $y$ lies on the boundary of possible values of $\mu$, then it is possible that $t(y,y)$ is not decined. In this case, we define the unit deviance as

**Bounded Below**
$$d(y, \mu) = \lim_{\epsilon \to 0 +}  2 [t(y, y + \epsilon) - t(y, \mu)] \qquad \text{ where } \epsilon > 0$$

**Bounded Above**
$$d(y, \mu) = \lim_{\epsilon \to 0 +}  2 [t(y, y - \epsilon) - t(y, \mu)] \qquad \text{ where } \epsilon > 0$$

Exercise: Unit deviance for poission distribution when $y=0$, exponential distribution when $y=0$, and scaled binomial distribution when $y=0$ or $y=m$.

#### 8.3.3 Total Deviance
Suppose that we have independent $Y_i \sim \text{EDM}(\mu_i, \phi)$ for $i = 1, ..., n$ and $w_1, \ldots, w_n$ are fixed weights. The **total deviance** is defined as

$$\boxed{D(y, \mu) = \sum_{i=1}^n w_i d(y_i, \mu_i) = 2 \sum_{i=1}^n [t(y_i, y_i) - t(y_i, \mu_i)]}$$

The **scaled deviance** is defined as

$$D^*(y, \mu) = \frac{D(y, \mu)}{\phi}$$

Exercise: Total deviance for normal, Poisson and scaled binomial distributions ($y=r/m$ for $r = 1,...,m-1$, $y=0$, $y=1$).

### 8.4 Examples of EDMs

![alt text](images/chap7_EDMs.png)

#### 8.4.1 Gamma Distribution
- Cumulant Function
- Variance Function
- Canonical Link Function

#### 8.4.2 Normal Distribution

### 8.4 Diagnostics for GLMs
GLMs do not have closed form solutions for MLEs of $\hat{\beta}$ and $\hat{\phi}$. They must be computed via an iterative algorithm called Fisher Scoring.

#### 8.4.1 MLE for $\beta$
The likelihood of the dispersion model form of an EDM is given by

$$L(\beta, \phi; \mathcal{X}, \mathcal{y}) = \prod_{i=1}^n L(\beta, \phi; x_i^\top, y_i) = \left( \prod_{i=1}^n a^*(y_i, \phi) \right) \exp \left[ - \frac{1}{2\phi} \sum_{i=1}^n w_i d(y_i, \mu_i) \right]$$

where $\mu_i = g^{-1}(x_i^\top \beta)$. Hence the maximum likelihood for $\beta$ is equivalent to minimizing the total deviance $D(y, \mu) = \sum_{i=1}^n w_i d(y_i, \mu_i)$.

The value of the total deviance at the MLEs is then called the **residual deviance**.

$$\boxed{D(y, \hat{\mu}) = \sum_{i=1}^n w_i d(y_i, \hat{\mu}_i)} \qquad g(\hat{\mu}_i) = x_i^\top \hat{\beta}$$

where $g$ is the link function. The **scaled residual deviance** is given by

$$D^*(y, \hat{\mu}) = \frac{D(y, \hat{\mu})}{\hat{\phi}}$$
Note: scaled residual deviance can only be calculated once we have an estimate for $\phi$.

This is similar to the residual sum of squares (RSS) in normal linear models.

#### 8.4.2 Pearson Residuals and Diagnostics
The most useful for diagnostics in GLMs are the Pearson residuals defined as

$$r_i = \frac{y_i - \hat{\mu}_i}{\sqrt{V(\hat{\mu}_i)}}$$

where $V(\hat{\mu}_i)$ is the variance function. It can also be shown that for continuous distributions and a large number of observations, the random variable $r_i$ approximately follows a standard normal distribution $N(0,\phi)$.

$$r_i \sim N(0,\phi)$$

The Pearson residuals are equivalent to residuals in normal linear models.

#### 8.4.3 MLE for $\phi$
Total deviance is independent of $\phi$, so $\hat{\beta}$ can be estimated without knowing $\phi$. Once $\hat{\beta}$ is estimated, we can estimate $\phi$ by maximizing the likelihood function with respect to $\phi$. Like in NLMs, the estimator for $\phi$ is biased. An unbiased estimator for $\phi$ is given by

$$\boxed{\hat{\phi} = \frac{1}{n-k} \sum_{i=1}^n w_i r_i^2} = \frac{1}{n-k} \sum_{i=1}^n w_i \frac{(y_i - \hat{\mu}_i)^2}{V(\hat{\mu}_i)}$$

where $k$ is the number of parameters in the model (including intercept). The statistic $\hat{\phi}(\mathbb{Y})$ is called the **Pearson estimator** of $\phi$. It can be shown that asymptotically

$$\frac{(n-k) \hat{\phi}}{\phi} \sim \chi^2_{n-k}$$

This is similar to $s^2$ in normal linear models.

#### 8.4.4 Analysis of Deviance

Let Model A be a nested model of Model B. They have the characteristics:

- Same EDM
- Same link function $g$
- Common parameter space. If $\phi$ is free, both models have the same $\phi$.

##### 8.4.4.1 Fixed $\phi$ - e.g., Poisson and Binomial
As $n \to \infty$, under model A

$$\delta = \frac{D(y, \hat{\mu}_A) - D(y, \hat{\mu}_B)}{\phi} \sim \chi^2_{\kappa_B - \kappa_A}$$

where $\kappa_A, \kappa_B$ are the number of parameters in Model A and Model B respectively. The p-value is 

$$\mathbb{P} (\Delta \geq \Delta^{obs}) = 1 - F_{\chi^2_{\kappa_B - \kappa_A}} (\Delta^{obs})$$

where $F_{\chi^2_{\kappa_B - \kappa_A}}$ is the CDF of $\chi^2_{\kappa_B - \kappa_A}$.

##### 8.4.4.2 Free $\phi$ - e.g., Normal and Gamma
As $n \to \infty$, under model A

$$\Delta= \frac{D(y, \hat{\mu}_A) - D(y, \hat{\mu}_B)}{\hat{\phi}_B} \sim (\kappa_B - \kappa_A) F_{\kappa_B - \kappa_A, n - \kappa_B}$$

Note $\hat{\phi}_B$ is used, which is a valid estimator for both models. The p-value is

$$\mathbb{P} (\Delta \geq \Delta^{obs}) = 1 - F_{F_{\kappa_B - \kappa_A, n - \kappa_B}} \left( \frac{\Delta^{obs}}{\kappa_B - \kappa_A} \right)$$

where $F_{F_{\kappa_B - \kappa_A, n - \kappa_B}}$ is the CDF of $F_{\kappa_B - \kappa_A, n - \kappa_B}$.

#### 8.4.5 Alternative

$$AIC = - 2 \log L(\hat{\beta}, \hat{\phi}_{MLE}) + 2k$$

$$BIC = - 2 \log L(\hat{\beta}, \hat{\phi}_{MLE}) + k \log n$$

#### 8.5 Summary Interpretation

- $\phi \approx \hat{\sigma}^2$

## Appendix

### Proofs

#### Chapyer 6: Inference in NLMs


<!-- ## Glossary

### 1. Estimation and Properties of Estimators

* **Random Sample (i.i.d.):** A collection of independent and identically distributed observations $X_1, \dots, X_n$ drawn from a common population distribution $F(x;\theta)$.
* **Parameter:** A characteristic of the **population distribution**, denoted $\theta$, which is typically unknown and fixed.
* **Statistic:** Any **function of the sample** (the data, $X_1, \dots, X_n$). It is an observable $\mathcal{R}V$ used to estimate a parameter.
* **Sampling Distribution:** The probability distribution of a $\mathcal{Statistic}$ across all possible samples of size $n$.
* **Unbiased Estimator** ($\hat{\theta}$): An estimator satisfying $\mathbb{E}[\hat{\theta}] = \theta$ for all $\theta$ in the parameter space. The **Bias** is $Bias(\hat{\theta}) = \mathbb{E}[\hat{\theta}] - \theta$.
* **Consistent Estimator:** An estimator $\hat{\theta}$ that converges in probability to the true parameter $\theta$, i.e., $\hat{\theta} \xrightarrow{p} \theta$ as $n \to \infty$.
* **Mean Squared Error (MSE):** A measure of an estimator's quality, incorporating both variance and bias: $\operatorname{MSE}(\hat{\theta}) = \operatorname{Var}(\hat{\theta}) + [\operatorname{Bias}(\hat{\theta})]^2$.
* **BLUE (Best Linear Unbiased Estimator):** The estimator that is **Linear** (a linear function of the data), **Unbiased**, and has the **minimum variance** among all such estimators. The Ordinary Least Squares (OLS) estimator is the BLUE under the classical linear model assumptions (Gauss–Markov Theorem).

---

### 2. Maximum Likelihood (MLE)

* **Likelihood Function:** $L(\theta; x) = \prod_{i=1}^n f(x_i; \theta)$, treated as a function of the parameter(s) $\theta$ for the fixed observed data $x$.
* **Log-Likelihood:** $\ell(\theta; x) = \log L(\theta; x) = \sum_{i=1}^n \log f(x_i; \theta)$. Maximizing this function is generally easier than maximizing $L(\theta; x)$.
* **Maximum Likelihood Estimator (MLE):** The value $\hat{\theta}$ that maximizes the likelihood (or log-likelihood) function, $L(\theta; x)$. It is $\mathcal{consistent}$ and $\mathcal{asymptotically}$ $\mathcal{efficient}$.
* **Score (Function):** The vector of first partial derivatives of the log-likelihood: $U(\theta) = \frac{\partial}{\partial \theta}\ell(\theta)$. Its expectation is $\mathbb{E}[U(\theta)] = 0$. Setting $U(\theta) = 0$ yields the likelihood equations for the MLE.
* **Fisher Information (Matrix):** The variance of the Score, quantifying the amount of information the data contains about the parameter(s) $\theta$: $I(\theta) = \mathbb{E}[U(\theta)^2] = -\mathbb{E}[\ell''(\theta)]$ (for the scalar case).
* **Cramér–Rao Lower Bound (CRLB):** The minimum attainable variance for any unbiased estimator $\hat{\theta}$: $\operatorname{Var}(\hat{\theta}) \ge I(\theta)^{-1}$.
* **Efficiency:** An unbiased estimator whose variance attains the CRLB is called $\mathcal{efficient}$. The ratio of the CRLB to the estimator's actual variance measures efficiency.
* **Asymptotic Normality of MLE:** Under regularity conditions, $\hat{\theta} \xrightarrow{d} N(\theta, I(\theta)^{-1})$, meaning the MLE is asymptotically efficient.
* **Sufficiency:** A statistic $T(X)$ is $\mathcal{sufficient}$ for $\theta$ if the conditional distribution of the sample $X$ given $T(X)$ does not depend on $\theta$ (Factorization Theorem).
* **Exponential Family:** A class of distributions whose probability density function (or probability mass function) can be written as $f(x; \theta) = \exp\{\sum_{j=1}^k A_j(\theta)B_j(x) + C(x) + D(\theta)\}$. This family possesses sufficient statistics $T_j = \sum B_j(X_i)$ which lead directly to the MLEs.

---

### 3. Hypothesis Testing

* **Hypothesis Test:** A procedure for deciding whether to **accept** a default assumption (null hypothesis, $H_0$) or **reject** it in favor of an alternative (alternative hypothesis, $H_1$) based on the data.
* **Null Hypothesis ($H_0$):** The default assumption or simplifying condition being tested.
* **Alternative Hypothesis ($H_1$):** The alternative explanation(s) for the data.
* **Type I Error ($\alpha$, Size):** Rejecting the null hypothesis $H_0$ when it is actually true. The size $\alpha$ is the probability of this error: $\alpha = \mathbb{P}(\text{Reject } H_0 \mid H_0 \text{ is true})$.
* **Type II Error:** Failing to reject $H_0$ when the alternative $H_1$ is true. The probability of this error is denoted $\beta$.
* **Power Function:** $\beta(\theta) = \mathbb{P}_\theta(\text{Reject } H_0)$. The **Power** of the test is $1-\beta$ (the probability of correctly rejecting a false $H_0$).
* **p-Value:** The probability, assuming $H_0$ is true, of observing a test statistic value as extreme as, or more extreme than, the value observed from the data. It is the smallest size $\alpha$ at which $H_0$ would be rejected.
* **Likelihood Ratio Test (LRT):** A test comparing the maximum likelihood under the unrestricted parameter space $\Theta$ to the maximum likelihood under the constrained null parameter space $\Theta_0$. The test statistic $\lambda(x) = \frac{L(\hat{\theta}; x)}{L(\hat{\theta}_0; x)}$ is maximized by $H_1$ over $H_0$.
* **Wilks' Theorem:** States that, under $H_0$, the log likelihood ratio test statistic, $2\log \lambda$, is asymptotically distributed as a $\chi^2$ distribution with degrees of freedom equal to the difference in the dimensions of $\Theta$ and $\Theta_0$: $2r(X) \xrightarrow{d} \chi^2_{\operatorname{dim}(\Theta) - \operatorname{dim}(\Theta_0)}$ as $n \to \infty$.
* **Goodness of Fit ($\chi^2$ Statistic):** Pearson's Chi-squared statistic for assessing discrepancy between observed counts ($o_i$) and expected counts ($e_i$) under the null hypothesis: $X^2 = \sum \frac{(o_i - e_i)^2}{e_i}$.

---

### 4. Sampling Distributions and Intervals

* **Central Limit Theorem (CLT):** States that the $\mathcal{standardized}$ $\mathcal{sample}$ $\mathcal{mean}$ $\overline{X}$ converges in distribution to the **standard normal distribution** $N(0, 1)$ as the sample size $n \to \infty$, regardless of the population distribution (provided variance is finite).
* **Pivotal Quantity / Pivot:** A function of the data and the unknown parameter(s) whose probability distribution **does not depend on any unknown parameters**. Used to construct exact confidence intervals.
* **Confidence Interval (CI):** A random interval $(L, U)$ calculated from the data that is intended to contain the true parameter $\theta$. The confidence coefficient $1-\alpha$ is the probability that this interval contains $\theta$: $\mathbb{P}(L \le \theta \le U) = 1-\alpha$.
* **Chi-Squared ($\chi^2$) Distribution:** Arises in statistical inference concerning **variances** and goodness-of-fit tests. If $Z_i \sim N(0, 1)$ are independent, $\sum Z_i^2 \sim \chi^2_k$ with $k$ degrees of freedom. It is a special case of the Gamma distribution.
* **Student's t-Distribution:** Arises when estimating the **mean** $\mu$ of a normal population when the **variance $\sigma^2$ is unknown** and estimated by the sample variance $S^2$. $T = \frac{Z}{\sqrt{U/k}} \sim t_k$, where $Z \sim N(0, 1)$ and $U \sim \chi^2_k$ are independent. It converges to $N(0, 1)$ as $k \to \infty$.
* **F-Distribution:** Arises when comparing two independent sample **variances** (or variance components in ANOVA). $X = \frac{U/m}{V/n} \sim F_{m, n}$, where $U \sim \chi^2_m$ and $V \sim \chi^2_n$ are independent.

---

### 5. Linear and Generalized Linear Models (LMs/GLMs)

* **Normal Linear Model (NLM):** A regression model $Y = X\beta + \epsilon$, where the error term $\epsilon$ is assumed to be normally distributed: $\epsilon \sim N(0, \sigma^2 I_n)$. This implies $\mathbb{E}[Y | X] = X\beta$ and $Y \sim N(X\beta, \sigma^2 I_n)$.
* **Fitted Values:** The predicted mean response values from the model: $\hat{y} = X\hat{\beta}$.
* **Residuals:** The difference between the observed response $y$ and the fitted value $\hat{y}$: $\hat{\epsilon} = y - \hat{y}$. They are estimates of the unobservable errors $\epsilon$.
* **Deviance (Residual Sum of Squares, ResidSS):** $D(y) = \sum_{i=1}^n (y_i - \hat{y}_i)^2 = \sum \hat{\epsilon}_i^2$. This quantity, divided by $n-k$, gives the unbiased estimator for $\sigma^2$: $s^2(y) = \frac{\operatorname{ResidSS}}{n-k}$.
* **Leverage:** The diagonal elements of the **Hat Matrix** $H = X(X^\top X)^{-1}X^\top$. They measure the influence of the observed $y_i$ on its own fitted value $\hat{y}_i$  (often used for diagnostics).
* **Cook's Distance:** A measure of the **overall influence** of a single observation on the estimated regression coefficients $\hat{\beta}$.
* **Link Function (GLM):** In a Generalized Linear Model (GLM), the link function $g(\cdot)$ transforms the mean response $\mu$ to the $\mathcal{linear}$ $\mathcal{predictor}$ $\eta$: $g(\mu) = \eta$. The $\mathcal{canonical}$ link function links $\mu$ to the natural parameter $\phi$ of the exponential family.
* **Overdispersion:** A condition, typically found in discrete data models (like Poisson), where the observed variance in the data is **greater** than the variance predicted by the theoretical distribution.

---

### 6. Simulation and Advanced Concepts

* **Bootstrap:** A computer-intensive resampling technique (sampling with replacement) used to estimate the $\mathcal{sampling}$ $\mathcal{distribution}$ of a statistic, especially when an analytical form is complex or unavailable.
* **Prior / Posterior (Bayesian):** In Bayesian inference, the **Prior** $\pi(\theta)$ represents initial beliefs about $\theta$ before observing data. The **Posterior** distribution $\pi(\theta | x)$ is the updated belief after observing data $x$, calculated via Bayes' Theorem: $\pi(\theta|x) \propto L(\theta; x)\pi(\theta)$.
* **Credible Interval:** The Bayesian equivalent of a Confidence Interval. It is an interval that contains the parameter $\theta$ with a specified posterior probability $1-\alpha$.
* **Jensen's Inequality:** For a convex function $g$, it states that the function of the expectation is less than or equal to the expectation of the function: $g(\mathbb{E}[X]) \le \mathbb{E}[g(X)]$.
* **Chebyshev's Inequality:** A non-distribution-specific inequality bounding the probability that a random variable $X$ deviates from its mean $\mu$ by more than $k$ standard deviations: $\mathbb{P}(|X-\mu| \ge k) \le \frac{\sigma^2}{k^2}$.
 -->
