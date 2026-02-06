# ST420 Statistical Learning and Big Data

## Table of Contents

## Chapter 2: Classification (Part I)

### 2.2 Logistic Regression

**ROC Curve** 

### 2.3 Neural Networks

**Introduction**
non-linear activation function
- sigmoid: $\phi(a) = \frac{1}{1 + e^{-a}}$
- ReLu: $\phi(a) = \max(0, a)$
- softmax: $\phi(a_k) = \frac{e^{a_k}}{\sum_{j} e^{a_j}}$

Tensorflow Playground: https://playground.tensorflow.org/

**Training**
Forward propagation and Backpropagation

Stochastic Gradient Descent (SGD)
$$
\theta_t = \theta_{t-1} - \eta \nabla_{\theta} L(\theta; x^{(i)}, y^{(i)})
$$

**Overfitting and solutions**

Regularization

$$L_{reg}(\theta) = L(\theta) + \lambda R(\theta)$$

- L2 regularization (Ridge): $L(\theta) + \lambda \sum_{j} \theta_j^2$
- L1 regularization (Lasso): $L(\theta) + \lambda \sum_{j} |\theta_j|$

## Chapter 3: Big data and multiple testing

### 3.1 Big Data

**Curse of Dimensionality**


### 3.2 Multiple Testing

**Familywise Error Rate (FWER)**: Probability of at least one Type I error among all hypotheses tested.

$$FWER = P(V \geq 1)$$

**Bonferroni Correction**: Reject $H_0$ if $p_i < \frac{\alpha}{m}$, where $m$ is the number of tests.

*Proof*: To review.

**Benjamini-Hochberg Procedure**: Controls the False Discovery Rate (FDR).