# ST405 Bayesian Forecasting and Intervention

## Overview

**Context**
- Goal: Sequential learning for time series
- History: From batch (retrospective) to sequential (online, streaming)
- Example: Space race and the Kalman filter

**Resources**
- Matrix Cookbook - https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf
- Interactive notebook for Bayesian Filtering and Kalman Filters - https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python
- List of probability distributions - https://en.wikipedia.org/wiki/List_of_probability_distributions
- Manim Community (Mathematical Animation Engine) - https://github.com/ManimCommunity/manim

**Why Bayesian?** Natural framework to update beliefs $p_t \to p_{t+1}$ as data arrives.

**Learning Outcomes**
1. Build a Dynamic Linear Model (DLM)
2. Estimate the state of a dynamic model
3. Infer parameters of a dynamic model
4. Accommodate new/external information (intervention)
5. Forecast based on a dynamic model

**Syllabus**
1. Bayesian Analysis (6 lectures)
2. Dynamic Linear Models (6 lectures)
3. Classifying and Building DLMs (6 lectures) — model selection and common properties
4. Intervention (3 lectures) — change point detection and model adaptation
5. Time Series (6 lectures) — link between DLMs and classical models (AR, MA, ARMA)
6. Non-linearity & Monte Carlo (3 lectures, ST405 only) — particle filters and advanced inference

**References** 
1. West, Harrison, and Migon (2006). Bayesian Forecasting and Dynamic Models. 2nd Edition. Springer.
2. Bayesian Filtering and Smoothing. Simo Särkkä. Cambridge University Press, 2013.

## Chapter 1: Introduction to Bayesian Forecasting

### 1.1 Bayesian Inference

**Joint Distribution:**
$$p(y, \theta) = p(y|\theta)p(\theta) = p(\theta|y)p(y)$$

**Theorem 1 (Bayes' Rule):**
$$p(\theta|y) = \frac{p(y|\theta)p(\theta)}{p(y)} \propto p(y|\theta)p(\theta)$$
where $p(y) = \int p(y|\theta)p(\theta)d\theta$ is the marginal likelihood (evidence).

**Law of Total Variance:**
$$\text{Var}(\theta) = E[\text{Var}(\theta|y)] + \text{Var}(E[\theta|y])$$
Since $\text{Var}(E[\theta|y]) \geq 0$, expected posterior uncertainty $\leq$ prior uncertainty.

**Maximum A Posteriori (MAP) Estimate:**
$$\hat{\theta}_{MAP} = \arg\max_{\theta} p(\theta|y) = \arg\max_{\theta} p(y|\theta)p(\theta)$$

**Conditional Independence:** Given $\theta$, observations $y$ and $y'$ are independent:
$$p(y, y'|\theta) = p(y|\theta)p(y'|\theta) \implies p(\theta | y, y') \propto p(y'|\theta)p(\theta|y)$$

**Sequential Updating:** For observations $y_{1:n}$:
$$p(y_{1:n}|\theta) = \prod_{i=1}^{n} p(y_i|\theta)$$
$$p(\theta | y_{1:n}) \propto p(y_n|\theta)p(\theta|y_{1:n-1}) = \frac{\prod_{k=1}^n p(y_k |\theta) p(\theta)}{p(y_{1:n})}$$
where $p(y_{1:n}) = \int \prod_{k=1}^n p(y_k |\theta) p(\theta) d\theta$.

**Tower Property (Law of Iterated Expectation):**
$$p(y | \theta) = \int p(y | z, \theta)p(z | \theta) dz, \quad E[Y | X] = E[E[Y | X, Z] | X]$$

With conditional independence $Y \perp X | Z$:
$$p(y | \theta) = \int p(y | z)p(z | \theta) dz, \quad E[Y | X] = E[E[Y | Z] | X]$$

### 1.2 Conjugate Priors

**Key Distributions:**
- Discrete: Bernoulli($p$), Binomial($n, p$), Poisson($\lambda$)
- Continuous: Beta($a, b$), Normal($\mu, \sigma^2$), Gamma($a, b$)

**Definition 1 (Conjugate Prior):** A class of priors $\mathcal{P}$ is conjugate for a likelihood class $\mathcal{F}$ if $p(\theta) \in \mathcal{P}$ and $p(y|\theta) \in \mathcal{F}$ imply $p(\theta|y) \in \mathcal{P}$.

**Conjugacy Pairs (Likelihood → Prior):**
| Likelihood | Conjugate Prior |
|------------|-----------------|
| Bernoulli  | Beta            |
| Binomial   | Beta            |
| Poisson    | Gamma           |
| Normal     | Normal          |
| Gamma      | Gamma           |

### 1.3 Normal Distributions

#### 1.3.1 Unknown Mean, Known Variance
$$p(\mu | y) \propto p(y|\mu)p(\mu)$$
- Likelihood: $y | \mu \sim N(\mu, \sigma^2)$ with $\sigma^2$ known
- Prior: $\mu \sim N(\mu_0, \sigma_0^2)$
- Posterior: $\mu | y \sim N(\mu_n, \sigma_n^2)$

#### 1.3.2 Known Mean, Unknown Variance
Let $\tau = 1/\sigma^2$ (precision):
$$p(\tau | y) \propto \tau^{1/2} \exp\left(-\frac{\tau}{2}(y-\mu)^2\right) p(\tau)$$
- Likelihood: $y | \tau \sim N(\mu, \tau^{-1})$ with $\mu$ known
- Prior: $\tau \sim \text{Gamma}(\alpha, \beta)$
- Posterior: $\tau | y_{1:n} \sim \text{Gamma}(\alpha + n/2, \beta + nv/2)$ where $v = \frac{1}{n}\sum(y_i - \mu)^2$

#### 1.3.3 Unknown Mean and Variance
Joint prior (Normal-Inverse Gamma):
$$\tau \sim \text{Gamma}(\alpha, \beta), \quad \mu | \tau \sim N(\mu_0, (\kappa \tau)^{-1})$$
- Marginal likelihood: $y \sim t_{2\alpha}$ (Student's t)
- Prior: Normal-Inverse Gamma
- Posterior: Normal-Inverse Gamma

## Chapter 2: State Space Models and Dynamic Linear Models

### 2.1 State Space Models or Hidden Markov Models
1. **State**: $\theta_k = f_k (\theta_{k-1}, \mu_k)$
   1. $f_k$: State transition function
   2. $\mu_k$: Process noise (independent, zero-mean)
2. **Observation**: $y_k = h_k (\theta_k, \nu_k)$
   1. $h_k$: Observation function
   2. $\nu_k$: Measurement noise (independent, zero-mean)

### 2.2 Filtering and Smoothing

Key Notations
- Marginal / Prior : $\pi_k(\theta) = p_{\theta_k}(\theta)$
- Transition: $q_k(\theta|\theta') = p_{\theta_k|\theta_{k-1}}(\theta|\theta')$
- Likelihood / Measurement: $\ell_k(y|\theta) = p_{y_k|\theta_k}(y|\theta)$

### 2.2.1 Smoothing (Offline)
Smoothing distribution is the joint distribution of the states given all observations:

$$p(\theta_{0:n} | y_{0:n}) \propto \pi_0(\theta_0) \ell_0 (y_0 | \theta_0) \prod_{k=1}^n q_k(\theta_k|\theta_{k-1}) \ell_k(y_k|\theta_k)$$

- $\pi_0(\theta_0)$: Initial state distribution
- $\ell_0(y_0|\theta_0)$: Likelihood of the first observation
- $q_k(\theta_k|\theta_{k-1})$: Transition probability from state $\theta_{k-1}$ to $\theta_k$
- $\ell_k(y_k|\theta_k)$: Likelihood of the observation at time $k$ given state $\theta_k$

Note: grows with n computational efficiency.

#### 2.2.1.1 Forward-Filtering Backward-Smoothing (FFBS)
1. **Forward Filtering**: Compute filtering distributions $\pi_{k|k}(\theta_k | y_{0:k})$ for $k=0,1,...,n$ using the recursive filtering algorithm.
2. **Backward Smoothing**: Compute smoothing distributions $p(\theta_k | y_{0:n})$ for $k=n-1, n-2, ..., 0$ using the forward filtering results and the transition probabilities.

### 2.2.2 Filtering (Online)
Filtering distribution is the distribution of the current state $\theta_n$ given available data:

$$\pi_{n | n}(\theta_n | y_{0:n}) = p_{\theta_n | y_{0:n}}(\theta_n | y_{0:n})$$

- $\pi_{n|n}(\theta_n | y_{0:n})$: Posterior distribution of the state at time $n$ given all observations up to time $n$.
- $\pi_{n|n-1}(\theta_n | y_{0:n-1})$: Prior distribution of the state at time $n$ given observations up to time $n-1$.
<!-- - $p(\theta_n | y_{0:n})$: Posterior distribution of the state at time $n$ given all observations up to time $n$. -->

Note: can be computed recursively by marginalizing the smoothing distribution.

$$\pi_{n|n}(\theta_n | y_{0:n}) = \int p(\theta_{0:n} | y_{0:n}) d\theta_{0:n-1}$$

#### 2.2.2.1 Recursive Filtering
Setup : Initial filtering distrbution at time $n-1$, $\pi_{n-1|n-1}(\theta_{n-1} | y_{0:n-1})$.

1. **Prediction**: Move state from $n-1$ to $n$ using transition distribution:
   1. $$\pi_{n|n-1}(\theta_n | y_{0:n-1}) = \int q_n(\theta_n | \theta_{n-1}) \pi_{n-1|n-1}(\theta_{n-1} | y_{0:n-1}) d\theta_{n-1}$$
      1. $\pi_{n|n-1}(\theta_n | y_{0:n-1})$: Prior distribution of the state at time $n$ given observations up to time $n-1$.
      2. $q_n(\theta_n | \theta_{n-1})$: Transition probability from state $\theta_{n-1}$ to $\theta_n$.
      3. $\pi_{n-1|n-1}(\theta_{n-1} | y_{0:n-1})$: Posterior distribution of the state at time $n-1$ given all observations up to time $n-1$.
2. **Update**: Compute the posterior at time $n$ using the new observation $y_n$:
   1. $$\pi_{n|n}(\theta_n | y_{0:n}) \propto \ell_n(y_n | \theta_n) \pi_{n|n-1}(\theta_n | y_{0:n-1})$$
   2. Normalizing constant is the **predictive / forecasting** distribution of the new observation:
      1. $$p(y_n | y_{0:n-1}) = \int \ell_n(y_n | \theta_n) \pi_{n|n-1}(\theta_n | y_{0:n-1}) d\theta_n$$

### 2.3 MLE and Decomposition
Parameters (transitions $M$ and $\lambda$) must be estimated. Let $\psi$ denote parameters.

Likelihood of parameters given data:
$$L(\psi) = p(y_{0:n} | \psi)$$

Filtering recursion gives us one-step ahead 

$$p(y_{0:n}) = \prod_{k=0}^n p(y_k | y_{0:k-1})$$

where each term is $p(y_k | y_{0:k-1}) = \int \ell_k(y_k | \theta_k) \pi_{k|k-1}(\theta_k | y_{0:k-1}) d\theta_k$.

### 2.4 Dynamic Linear Models (DLMs)
Simplification of state space models with linear transition and observation functions, and Gaussian noise.

$$\theta_k = F_k \theta_{k-1} + u_k$$

$$y_k = H_k \theta_k + \nu_k, \quad$$

**Predicive Moments** - predicting next state
Given the mean and covariance of the prior distribution $\pi_{n-1|n-1}(\theta_{n-1} | y_{0:n-1})$,

$$m_{k-1} = \mathbb{E}[\theta_{k-1} | y_{0:k-1}], \qquad P_{k-1} = \text{Var}(\theta_{k-1} | y_{0:k-1})$$

We can compute the predictive mean and covariance at $k$. Assume $\mathbb{E}[u_k] = 0$,

$$
\begin{align*}
m_k^{-} 
&= \mathbb{E}[F_k \theta_{k-1} + u_k | y_{0:k-1}] \\
&= F_k \mathbb{E}[\theta_{k-1} | y_{0:k-1}] + \mathbb{E}[u_k] \\
&= F_k m_{k-1}
\end{align*}
$$
So the mean propagates **linearly** through the transition function. Assume $u_k$ is independent of $\theta_{k-1}$ and $\text{Var}(u_k) = U_k$,

$$
\begin{align*}
P_k^{-} 
&= \text{Var}(F_k \theta_{k-1} + u_k | y_{0:k-1}) \\
&= F_k \text{Var}(\theta_{k-1} | y_{0:k-1}) F_k^T + \text{Var}(u_k) \\
&= F_k P_{k-1} F_k^T + U_k
\end{align*}
$$
So the covariance propagates **quadratically** through the transition function, and increases by the process noise covariance $U_k$.


**Forecasting Moments** - predicting next observation
Assume $\mathbb{E}[\nu_k] = 0$ and $\text{Var}(\nu_k) = V_k$,

$$\mathbb{E}[y_k | y_{0:k-1}] = H_k m_k^{-}, \qquad \text{Var}(y_k | y_{0:k-1}) = H_k P_k^{-} H_k^T + V_k$$

*What happens when we stop observing $y_k$?* We can still predict the state and observation at $k$ using the transition model, but uncertainty will grow over time due to process noise and lack of new data. Let $P_{k+h}^{-}$ denote the predictive covariance at time $k+h$ without observing new data:

$$P_{k+h}^{-} = F_{k+h} P_{k+h-1}^{-} F_{k+h}^T + U_{k+h}$$

$U_{k+h}$ adds uncertainty at each step, and the covariance grows quadratically through the transition function. This leads to increasing uncertainty in future predictions.

**Exercise:** Redo derivation but with the following explicit affine functions (without augmentation)

$$\theta_k = F_k \theta_{k-1} + c_k + u_k, \quad u_k \sim N(0, U)$$

$$y_k = H_k \theta_k + d_k + \nu_k, \quad \nu_k \sim N(0, V)$$

### 2.5 Kalman Filter

#### 2.5.1 Kalman Filter with Gaussian Noise

A Gaussian DLM adds the following assumptions to the DLM:
1. Process noise $u_k \sim N(0, U_k)$
2. Observation noise $\nu_k \sim N(0, V_k)$ 
3. Initial state $\theta_0 \sim N(m_0, P_0)$
4. Independence: $u_k$ and $\nu_k$ are independent of initial state $\theta_0$. $\theta_{k+1} | y_{0:k} \perp u_k, \nu_k$.

**Theorem: Conditional Gaussian**
Let $y$, $z$ be jointly Gaussian with mean 

$$\begin{pmatrix}y \\ z\end{pmatrix} \sim N\left( \begin{bmatrix} \mu_y \\ \mu_z \end{bmatrix}, \begin{bmatrix} \Sigma_{yy} & \Sigma_{yz} \\ \Sigma_{zy} & \Sigma_{zz} \end{bmatrix} \right)$$

Then the conditional distribution of $y$ given $z$ is Gaussian, $p(y|z) = N(\mu_{y|z}, \Sigma_{y|z})$
where
$$\mu_{y|z} = \mu_y + \Sigma_{yz} \Sigma_{zz}^{-1} (z - \mu_z) \qquad \Sigma_{y|z} = \Sigma_{yy} - \Sigma_{yz} \Sigma_{zz}^{-1} \Sigma_{zy}$$

**Proof of Conditional Distribution**
To insert proof here.

##### 2.5.1.1 Recursive Filtering
Recall the equations

$$\theta_k = F_k \theta_{k-1} + u_k, \quad  u_k \sim N(0, U_k)$$

$$y_k = H_k \theta_k + \nu_k, \quad \nu_k \sim N(0, V_k)$$

**1 Predictive Step**

Under Gaussian DLM assumptions, the **predictive distribution** is 

$$\pi_{n|n-1}(\theta_k | y_{0:n-1}) = N(m_k^{-}, P_k^{-})$$

$$m_k^{-} = \mathbb{E}[\theta_k | y_{0:k-1}] = F_k m_{k-1}, \qquad P_k^{-} = \text{Var}(\theta_k | y_{0:k-1}) = F_k P_{k-1} F_k^T + U_k$$

The observation equation is $y_k = H_k \theta_k + \nu_k$ where $\nu_k \sim N(0, V_k)$ is independent of $\theta_k | y_{0:k-1}$. So conditionally, the observations on $y_{0:k-1}$:

$$\mathbb{E}[y_k | y_{0:k-1}] = H_k \mathbb{E}[\theta_k | y_{0:k-1}] = H_k m_k^{-}$$

$$\text{Var}(y_k | y_{0:k-1}) = H_k P_k^{-} H_k^T + V_k = S_k$$

$$\text{Cov}(\theta_k, y_k | y_{0:k-1}) = \text{Cov}(\theta_k, H_k \theta_k + \nu_k | y_{0:k-1}) = P_k^{-} H_k^T$$

where $\text{Cov}(\theta_k, \nu_k) = 0$ by independence. So the joint distribution of 

$\theta_k$ and $y_k$ given $y_{0:k-1}$ is Gaussian:

$$\begin{pmatrix}\theta_k \\ y_k\end{pmatrix} \bigg| y_{0:k-1} \sim N\left( \begin{bmatrix} m_k^{-} \\ H_k m_k^{-} \end{bmatrix}, \begin{bmatrix} P_k^{-} & P_k^{-} H_k^T \\ H_k P_k^{-} & S_k \end{bmatrix} \right)$$

**2 Update Step**

Now applying the conditional Gaussian formula, we can compute the **posterior distribution** of $\theta_k$ given $y_{0:k}$:

$$
m_k = \mu_{\theta_k | y_k} = m_k^{-} + P_k^{-} H_k^T S_k^{-1} (y_k - H_k m_k^{-}) = m_k^{-} + K_k z_k
$$

$$P_k = \Sigma_{\theta_k | y_k} = P_k^{-} - P_k^{-} H_k^T S_k^{-1} H_k P_k^{-} = (I - K_k H_k) P_k^{-}$$


where **Innovation** represents difference between observed and predicted observation

$$z_k = y_k - H_k m_k^{-}$$

$$S_k = \text{Cov}(z_k | y_{0:k-1}) = H_k \underbrace{\text{Var}(\theta_k - m_k^{-} | y_{0:k-1})}_{= P_k^{-}} H_k^T + V_k = H_k P_k^{-} H_k^T + V_k$$

and the **Kalman Gain** $K_k$ is the weight on the innovation:

$$
\begin{equation}
\boxed{
K_k = \text{Cov}(\theta_k, z_k | y_{0:k-1}) \text{Var}(z_k | y_{0:k-1})^{-1} = P_k^{-} H_k^T S_k^{-1}}
\end{equation}
$$

##### 2.5.1.2 Intuition

**Mean: Adjusted by weighted innovation**
$$m_k = m_k^{-} + K_k z_k$$

- $m_k^{-}$ is our prior best guess (from the model dynamics alone) for current guess $m_k$ before seeing the new observation $y_k$.
-   $z_k = y_k - H_k m_k^{-}$ is how "surprised" we are by the observation 
    -   if $z_k = 0$, the observation matched our prediction perfectly and no correction is needed
-   $K_k = P_k^{-} H_k^T S_k^{-1}$ controls **how much we correct** based on the ratio of state uncertainty to total innovation uncertainty:
    - If $P_k^{-}$ is large (we're uncertain about the state) relative to $V_k$ (observation noise is small), then $K_k$ is large → we trust the observation more and correct heavily
    - If $P_k^{-}$ is small (we're confident in our prediction) relative to $V_k$ (observation is noisy), then $K_k$ is small → we mostly ignore the observation and stick with $m_k^{-}$

**Variance: Reduced by Kalman Gain**
$$P_k = (I - K_k H_k) P_k^{-}$$

Observing data always reduces uncertainty. The factor $(I - K_k H_k)$ shrinks the predictive covariance:
- $K_k H_k$ represents the fraction of uncertainty explained by the observation. Consider the extreme cases:
  - Perfect observation ($V_k \to 0$): $S_k \to H_k P_k^{-} H_k^T$, so $K_k H_k \to I$ in the observed directions, giving $P_k \to 0$ — the observation tells us the state exactly
  - Useless observation ($V_k \to \infty$): $K_k \to 0$, so $P_k \to P_k^{-}$ — the observation is so noisy it provides no information, uncertainty stays the same

- Crucially, $P_k$ does not depend on $y_k$ — the amount of variance reduction is the same regardless of what value we actually observe. Only the observation model structure ($H_k$, $V_k$) and prior uncertainty ($P_k^{-}$) matter.


#### 2.5.2 Kalman Filter with Non-Gaussian Noise
Background: Gauss-Markov Theorem states that the OLS estimator is the BLUE under linear regression with Gaussian noise. 

The Kalman Filter can be viewed as a generalization of OLS to sequential data, so it retains the BLUE property even when noise is non-Gaussian. However, **without Gaussian assumptions, the posterior distribution of the state given observations is not Gaussian**, and the Kalman Filter's linear update is no longer the Bayes optimal estimator (which would require computing the full posterior).

Intuition: Regardless of distribution, Kalman Gain gives us the minimum variance estimator among ALL linear estimators regardless of noise distrubtion.

Consider the linear estimator

$$\hat{\theta} = K' m_k^{-} + K y_k + b$$

where $K'$, $K$ are matrices and $b$ is a vector, and we want to find $\hat{\theta}$ such that 

1. **Unbiased**: $E[\hat{\theta}] = E[\theta_k]$
   1. Require $E[\hat{\theta} - \theta_k] = 0$ for all $\theta_k$ in the state space
   2. $$\mathbb{E}[\hat{\theta}] = K' m_k^{-} + K \mathbb{E}[y_k] + b = K' m_k^{-} + K H m_k^{-} + b$$
   3. We want all possible values of $m_k^{-}$ to satisfy $K' m_k^{-} + K H m_k^{-} + b = m_k^{-}$, which implies $K' = I - K H$ and $b = 0$.
   4. So then the unbiased linear estimator is 
      1. $$\hat{\theta} = (I - K H) m_k^{-} + K y_k = m_k^{-} + K(y_k - H m_k^{-})$$
   5. This is exactly the Kalman Filter update for the mean.
2. **Optimal** - Minimize Mean Squared Error: $E[\|\hat{\theta} - \theta_k\|^2]$
   1. Choose $K$ to minimize $\mathbb{E}[\|\hat{\theta} - \theta_k\|^2] = tr(\mathbb{E}[(\hat{\theta} - \theta_k) ((\hat{\theta} - \theta_k)^T)])$
   2. Let **estimation error** be $\epsilon = \hat{\theta} - \theta_k$, then we want to minimize $tr(\mathbb{E}[\epsilon \epsilon^T])$.
      1. $$\begin{align*}\epsilon 
         &= m_k^{-} + K(H \theta_k + \nu_k - H m_k^{-}) - \theta_k \\
         &= (m_k^{-} - \theta_k) + KH(\theta_k - m_k^{-}) + K \nu_k \\
         &= (KH - I)(\theta_k - m_k^{-}) + K \nu_k
         \end{align*}$$
      2. We can then compute the **squared error expectation** $P_{post} = E[\epsilon \epsilon^T]$. Since $\nu_k \perp \theta_k - m_k^{-}$ (observation noise independent of prior error), we have
         1. $$\begin{align*}P_{post} 
         &= (I-KH) \mathbb{E} [(\theta_k - m_k^{-})(\theta_k - m_k^{-})^T] (I-KH)^T + K \mathbb{E}[\nu_k \nu_k^T] K^T \\ 
         &= (I - KH) P_k^{-} (I - KH)^T + K V_k K^T
         \end{align*}$$
         where $\mathbb{E} [(\theta_k - m_k^{-})(\theta_k - m_k^{-})^T] = P_k^{-}$ is the predictive covariance, and $\mathbb{E}[\nu_k \nu_k^T] = V_k$ is the observation noise covariance.
      3. **Optimization**: Differentiate w.r.t. $K$,
         1. $$\frac{\partial}{\partial K} tr(P_{post}) = -2 H P_k^{-} + 2 K (H P_k^{-} H^T + V_k)$$
         2. Setting to zero gives us the optimal $K$ that minimizes the MSE:
            1. $$K_{opt} = P_k^{-} H^T (H P_k^{-} H^T + V_k)^{-1}$$
         3. This is exactly the Kalman Gain formula.
      4. And if we plug $\lambda K_{opt} = K$ back into the update structure for $\theta$
         1. $$\hat{\theta} = (I - \lambda K_{opt} H) m^{-} + \lambda K_{opt} y$$
         2. The optimal $\lambda$ is $\lambda = 1$, which gives us the Kalman Filter update. If $\lambda < 1$, we have undercorrection, where we trust the prior too much. If $\lambda > 1$, we have overcorrection, where we overweight the observation and also have higher MSE.




<!-- Kalman Filter is algorithm used to compute the filtering distribution for DLMs. 

| Filter Name | Linearity | Noise Distribution | Computational Method |
|------------|-----------|-------------------|---------------------|
| Kalman Filter (KF) | Linear | Gaussian | Exact Analytic (Closed-form) |
| Extended Kalman Filter (EKF) | Non-Linear | Gaussian | Approximation (Taylor Series linearization) |
| Unscented Kalman Filter (UKF) | Non-Linear | Gaussian | Approximation (Sigma points / Deterministic sampling) |
| Ensemble Kalman Filter (EnKF) | Linear/Non-Linear | Non-Gaussian | Approximation (Monte Carlo ensemble) |
| Particle Filter (SMC) | Non-Linear | Non-Gaussian | Numerical (Monte Carlo Simulation) |
| Grid Filter | Any | Any | Numerical (Discretization of state space) | -->

# Exam
- Decreasing uncertainty with more data of future predictions - exponential decay. WHY???
