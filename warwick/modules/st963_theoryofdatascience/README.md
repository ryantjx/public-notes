---
title: "ST963: Theory of Data Science"
subtitle: "Study Guide"
fontsize: 10pt
geometry: margin=2cm
linestretch: 1.0
linkcolor: blue
urlcolor: blue
header-includes:
  - \usepackage{amsmath}
  - \usepackage{amssymb}
  - \usepackage{bm}
---

## Study Guide

### Chapter 2: Fundamentals of machine learning
* **2.1 Supervised and unsupervised learning** - Core paradigms of machine learning.
* **2.2 Ordinary Least Squares** - Foundational regression technique.
* **2.3 The curse of dimensionality** - Including hypercube and Gaussian examples.
* **2.4 Bias and Variance** - Relationship with underfitting and overfitting; Mean squared error.
* **2.5 Model selection** - Filtering, wrapper, and embedded methods; AIC and BIC.
* **2.6 No free lunch theorem** - Statement and proof.
* **2.7 Double descent** - Polynomial example; underparametrised and overparametrised regimes.

### Chapter 3: Introduction to supervised learning
* **3.1 Least Squares for Classification** - Fitting linear discriminants using least squares.
* **3.2 Logistic regression** - Model, loss functions, softmax, and multi-class variants.
* **3.3 Generalized discriminants and feature mapping** - Extending linear models via feature mappings.
* **3.4 k-nearest neighbors** - Classification and regression; impact of k and dimensionality.

### Chapter 4: Support vector machines
* **4.1 Linearly Separable Data** - Separating hyperplanes, maximum margin, and support vectors.
* **4.2 Non-Linearly Separable Data** - Hinge loss and optimization for non-separable cases.
* **4.3 The Kernel Trick** - Kernel functions, examples, and the alternative optimization formulation.

### Chapter 5: Gaussian processes
* **5.1 Definition** - Motivation, view as a random function, and positive semi-definiteness.
* **5.2 Kriging and Gaussian Process Regression** - Posterior and predictive distributions.
* **5.3 GP Classifiers** - Application of GPs to classification; Brownian bridge example.

### Chapter 6: Artificial neural networks
* **6.1 Perceptron and Single Layer Neural Networks** - Architecture, perceptron criterion, and convergence.
* **6.2 Gradient Descent** - SGD, mini-batches, and high-dimensional OLS examples.
* **6.3 Multi-Layer Neural Networks** - Hidden layers, weights, and Heaviside activations.
* **6.4 Backpropagation** - The backpropagation algorithm and examples.
* **6.5 Training Issues** - Initialization, learning rates, momentum, and batch normalization.
* **6.6 Regularization Techniques** - Weight decay, L1/L2 loss, data augmentation, and early stopping.

### Chapter 7: Deep learning architectures
* **7.1 Convolutional Neural Networks (CNNs)** - Discrete convolutions, pooling, and edge detection.
* **7.2 Transformers** - Attention mappings, self-attention, and full transformer blocks.

### Chapter 8: Introduction to unsupervised learning
* **8.1 Singular Value Decomposition (SVD)** - Link with eigenvectors/eigenvalues and low-rank approximation.
* **8.2 Principal Component Analysis (PCA)** - Goal, derivation, and limitations.
* **8.3 Clustering Methods** - K-means, coordinate descent, and mixture models (EM algorithm).

### Chapter 9: Variational autoencoders
* **9.1 Variational Inference** - KL divergence, ELBO, and mean-field families.
* **9.2 Autoencoders** - Motivation, VAE objective, and the reparametrization trick.

\newpage

## Table of Contents
2. [2 Fundamentals of ML](#chapter-2-fundamentals-of-ml)
   2. [2.3 Curse of Dimensionality](#section-2-3-curse-of-dimensionality)
   3. [2.6 No Free Lunch Theorem](#section-2-6-no-free-lunch-theorem)
   4. [2.7 Double Descent](#section-2-7-double-descent)
3. [3 Supervised Learning](#chapter-3-supervised-learning)
   1. [3.1 Least Squares for Classification](#section-3-1-least-squares-for-classification)
   2. [3.2 Logistic Regression](#section-3-2-logistic-regression)
   3. [3.3 Generalized discriminants and feature mapping](#section-3-3-generalized-discriminants-and-feature-mapping)
   4. [3.4 k-nearest neighbors](#section-3-4-k-nearest-neighbors)
4. [4 Support Vector Machines](#chapter-4-support-vector-machines)
   1. [4.1 Linearly Separable Data](#section-4-1-linearly-separable-data)
   2. [4.2 Non-Linearly Separable Data](#section-4-2-non-linearly-separable-data)
   3. [4.3 Kernel Trick](#section-4-3-the-kernel-trick)
5. [5 Gaussian Processes](#chapter-5-gaussian-processes)
   1. [5.1 Definition](#section-5-1-definition)
   2. [5.2 Kriging and Gaussian Process Regression](#section-5-2-kriging-and-gaussian-process-regression)
   3. [5.3 GP Classifiers](#section-5-3-gp-classifiers)
6. [6 Neural Networks](#chapter-6-neural-networks)
   1. [6.1 Perceptron and Single Layer Neural Networks](#section-6-1-perceptron-and-single-layer-neural-networks)
   2. [6.2 Gradient Descent](#section-6-2-gradient-descent)
   3. [6.3 Multi-Layer Neural Networks](#section-6-3-multi-layer-neural-networks)
   4. [6.4 Backpropagation](#section-6-4-backpropagation)
   5. [6.5 Training Issues](#section-6-5-training-issues)
   6. [6.6 Regularization Techniques](#section-6-6-regularization-techniques)
7. [7 Deep Learning](#chapter-6-deep-learning)
   1. [7.1 Convolutional Neural Networks (CNNs)](#section-7-1-convolutional-neural-networks-cnns)
   2. [7.2 Transformers](#section-7-2-transformers)
8. [8 Unsupervised Learning](#chapter-7-unsupervised-learning)
   1. [8.1 Singular Value Decomposition (SVD)](#section-8-1-singular-value-decomposition-svd)
   2. [8.2 Principal Component Analysis (PCA)](#section-8-2-principal-component-analysis-pca)
   3. [8.3 Clustering Methods](#section-8-3-clustering-methods)
9.  [9 Variational Autoencoders](#chapter-8-variational-autoencoders)
    1.  [9.1 Variational Inference](#section-9-1-variational-inference)
    2.  [9.2 Autoencoders](#section-9-2-autoencoders)
10. [Appendix](#appendix)

\newpage

## Chapter 2: Fundamentals of ML

### 2.5 Model Selection and Evaluation
### 2.5.4 Information Criteria (TO BE DONE, Rewrite with Laplace Approximation)
<!-- In selecting a model, we would like to automate overfitting and underfitting. We should try to find a function that captures the tradeoff between log likelihood of the model and its complexity.

Given a set of observations $\mathcal{D} = \{(\bm{x}_i, y_i)\}_{i=1}^n$ and a candidate model $m$, the likelihood function $L(\bm{\theta}; \mathcal{D}, m)$ is defined as the joint probability of observing the data $\mathcal{D}$ given the model parameters $\bm{\theta}$:

$$L(\bm{\theta}; \mathcal{D}, m) = \prod_{i=1}^n p_m(y_i | \bm{x}_i, \bm{\theta})$$

$$\log L(\bm{\theta}; \mathcal{D}, m) = \sum_{i=1}^n \log p_m(y_i | \bm{x}_i, \bm{\theta})$$

Given that $\bm{\hat{\theta}} = \arg\max_{\bm{\theta}} L(\bm{\theta}; \mathcal{D}, m)$ is the MLE and coverting the problem to a minimization problem, we define the penalized log-likelihood function as:

$$\ell(m) =  - \bigg[\sum_{i=1}^n \log p_m(y_i | \bm{x}_i, \bm{\hat{\theta}}) \bigg] - \mathcal{C}(m)$$

where $\mathcal{C}(m)$ is the penalty term for choosing the model $m$. 

For a model with $\theta \in \mathbb{R}^k$,

$$L(\theta) = \prod_{i=1}^n p(y_i | x_i, \theta), \quad \ell = \log L(\theta) = \sum_{i=1}^n \log p(y_i | x_i, \theta)$$

Let $\hat{\theta} = \arg\max_\theta L(\theta)$ be the MLE. A second order Taylor expansion of $\ell(\theta)$ around $\hat{\theta}$ gives:
$$\ell(\theta) = \ell (\hat{\theta}) - \tfrac12 (\theta - \hat{\theta})^\top J_n(\hat{\theta}) (\theta - \hat{\theta}) + o_p(1), \qquad J_n(\hat{\theta}) = -\nabla^2 \ell(\hat{\theta})$$

where $J_n(\hat{\theta})$ is the observed information matrix. Asymptotically, $J_n(\hat{\theta}) \xrightarrow{p} nI(\theta_0)$ where $I(\theta_0) + o_p(n)$ is the Fisher information matrix.

Under regularity conditions, MLE is asymptotically normal:

$$\sqrt{n}(\hat{\theta} - \theta_0) \xrightarrow{d} \mathcal{N}(0, I^{-1}(\theta_0))$$

The marginal likelihood of a model $m$ is given by:
$$p(\mathcal{D} | m) = \int \mathcal{L}(\theta) p(\theta | m) d\theta$$

Given the expansion of $\ell(\theta)$, 
$$p(\mathcal{D} | m) \approx \exp ({\ell(\hat{\theta})}) p(\hat{\theta} | m) \exp \big({-\tfrac12 (\theta - \hat{\theta})^\top J_n(\hat{\theta}) (\theta - \hat{\theta})} \big)$$

Thus,
$$p(\mathcal{D} | m) \approx \exp ({\ell(\hat{\theta})}) p(\hat{\theta} | m) \int \exp \big({-\tfrac12 (\theta - \hat{\theta})^\top J_n(\hat{\theta}) (\theta - \hat{\theta})} \big) d\theta$$

And the integral is the kernel of a multivariate normal distribution with mean $\hat{\theta}$ and covariance matrix $J_n^{-1}(\hat{\theta})$:
$$\int \exp \big({-\tfrac12 (\theta - \hat{\theta})^\top J_n(\hat{\theta}) (\theta - \hat{\theta})} \big) d\theta = (2\pi)^{k/2} |J_n^{-1}(\hat{\theta})|^{1/2}$$

Taking the logarithm, we have:
$$\log p(\mathcal{D} | m) \approx \ell(\hat{\theta}) + \log p(\hat{\theta} | m) + \tfrac{k}{2} \log (2\pi) - \tfrac12 \log |J_n(\hat{\theta})|$$

And because $J_n(\hat{\theta}) = nI(\theta_0) + o_p(n)$, we have:
$$\log |J_n(\hat{\theta})| = k \log n + \log |I(\theta_0)| + o_p(1)$$

And inserting this definition,

$$
\begin{aligned}
\log p(\mathcal{D} | m) & \approx \ell(\hat{\theta}) + \log p(\hat{\theta} | m) + \tfrac{k}{2} \log (2\pi) - \tfrac{k}{2} \log n - \tfrac12 \log |I(\theta_0)| + o_p(1) \\ 
& = \ell(\hat{\theta}) - \tfrac{k}{2} \log n + \mathcal{C}_m + o_p(1)
\end{aligned}
$$

where $\mathcal{C}_m$ is a constant that does not depend on $n$. Hence, we have
$$ -2 \log p(\mathcal{D} | m) \approx -2 \ell(\hat{\theta}) + k \log n$$ -->

> **Definition 2.4: Laplace's Approximation**
> The approximation of a posterior $p(\theta | \mathcal{D})$ with model $\hat{\theta}$ for a $d$-dimensional parameter $\theta$ is given data $\mathcal{D}$ is:
> $$p(\theta | \mathcal{D}) \approx \mathcal{N}(\hat{\theta}, H^{-1})$$
> where $H = -\nabla^2 \log p(\theta | \mathcal{D}) |_{\theta = \hat{\theta}}$ is the Hessian of the negative log-posterior evaluated at the mode $\hat{\theta}$.


> **Definition 2.5: Bayesian Information Criterion (BIC)**
> For a dataset $\mathcal{D}$ and model $m$ with $d_m$-dimensional parameters, the Bayesian Information Criterion (BIC) is defined as:
> $$BIC = -2 \log p_m(\hat{\theta}; \mathcal{D}, m) + d_m \log n$$
> where $\hat{\theta}$ is the MLE of the model parameters, $L(\hat{\theta}; \mathcal{D}, m)$ is the maximized likelihood, and $n$ is the number of data points.

> **Definition 2.6: Akaike Information Criterion (AIC)**
> For a dataset $\mathcal{D}$ and model $m$ with $d_m$-dimensional parameters, the Akaike Information Criterion (AIC) is defined as:
> $$AIC = -2 \log p_m(\hat{\theta}; \mathcal{D}, m) + 2 d_m$$

For large $n$, BIC tends to penalize complex models more heavily than AIC due to the $\log n$ term. Thus, BIC is more conservative in selecting models with more parameters.

### Exercises

## Chapter 3: Supervised Learning

## Chapter 4: Support Vector Machines

## Chapter 5: Gaussian Processes

## Chapter 6: Neural Networks

### 6.3 Gradient Descent
> **Definition 6.1: Gradient Descent**
> $$w^{t+1} = w^t - \eta \nabla \ell_n (w^t ; \mathcal{D}_n)$$
> where $\eta > 0$ is the learning rate.

> **Definition 6.2: Stochastic Gradient Descent (SGD)**
> $$w^{t+1} = w^t - \eta \nabla \ell_i (w^t ; \mathcal{D}_i)$$
> where $\mathcal{D}_i = (x_i, y_i)$ is a randomly selected data point from the training set $\mathcal{D}_n$.

> **Definition 6.3: Stochastic Gradient Descent (SGD) with Minibatches**
> $$w^{t+1} = w^t - \eta \nabla \ell_B (w^t ; \mathcal{D}_B)$$
> where sample $\mathcal{D}_B$ is a randomly selected minibatch of size $|B| = b$ from the training set $\mathcal{D}_n$. $\ell_B = \sum_{i \in B} \ell(w_i; x_i, y_i)$

Example 6.1: High-Dimensional OLS (TO BE DONE)

### 6.2 Perceptron
The **Activation Function** asssociated with the perceptron is:

$$g(z) = \begin{cases} 1 & z > 0 \\ -1 & z \le 0 \end{cases}$$

then the prediction function is written as $f(x) = g(w^\top \phi(x))$, where $\phi(x)$ is the feature vector of input $x$. The **Perceptron Criterion**, which is how the weights are learned is given by:

$$\ell_n (w; \mathcal{D}_n) = - \sum_{i \in M(w)} (w^\top \phi(x_i)) \cdot y_i$$

where $M = \{i : y_i (w^\top \phi(x_i)) \le 0\}$ is the set of misclassified points. The idea is that the product of a misclassified point is negative for $y_i (w^\top \phi(x_i))$, so multiplying by $-1$ makes it positive, and we want to minimize this loss, which encourages the model to correctly classify the points.

Using the gradient descent algorithm, the weight update rule is:

$$w^{t+1} = w^t + \eta \sum_{i \in M(w^t)} y_i \phi(x_i)$$

Perceptron criterion loss $\ell_n$ is differentiable and piecewise linear in $w$ (0 if correctly classified, linear otherwise) which allows the use of gradient descent. We also note that the activation function is non-linear (step function) and non-differentiable at $z=0$ so there is no closed-form solution for the weights.

> **Lemma 6.1: Stochastic gradient descent for the perceptron has**
> $$\ell (w^{(t+1)}; x_i, y_i) \leq \ell (w^{(t)}; x_i, y_i)$$
> i.e. the loss decreases with each update.

> **Theorem 6.1: Perceptron Convergence Theorem**

<!-- Contrasting with the loss function of number of misclassifications $\ell_n^{0-1} (w; \mathcal{D}_n) = \sum_{i=1}^n \mathbb{I} (y_i \neq g(w^\top \phi(x_i)))$, which is non-differentiable and non-convex. -->

### 6.3 Multi-Layer Neural Networks
Let $L$ be the number of layers in the neural network, with layer $l$ having $d_l$ neurons. The input layer is layer 0 with $d_0$ features, and the output layer is layer $L$ with $d_L$ outputs. Let $W^{(l)} \in \mathbb{R}^{d_l \times d_{l-1}}$ be the weight matrix connecting layer $l-1$ to layer $l$, and $b^{(l)} \in \mathbb{R}^{d_l}$ be the bias vector for layer $l$.

Let $z_{j}^{(l)}$ be the post-activation output of the $j$th unit in layer $l$ and let $a_{j}^{(l)}$ be the pre-activation (input) to the $j$th unit in layer $l$.

$$z_j^{(l)} = \begin{cases} g(a_j^{(l)}) & l = 1, 2, ... \\ x_j & l = 0 \end{cases}$$

where $g$ is a non-linear activation function (e.g., ReLU, sigmoid, tanh). The pre-activation $a_j^{(l)}$ is computed as:

$$a_j^{(l)} = \sum_{i=1}^{d_{l-1}} W_{ji}^{(l)} z_i^{(l-1) } + b_j^{(l)}$$

At the output layer $L$, the output of the network is given by:

$$\hat{y} = z^{(L)} = h(a^{(L)})$$

where $h$ may be a different activation function suitable for the output (e.g., softmax for multi-class classification). The loss function for the neural network is then defined as 

$$\ell_n (W, b; \mathcal{D}_n) = \frac1n \sum_{i=1}^n \mathcal{L} (y_i, \hat{y}_i)$$

where $\mathcal{L}$ is an appropriate loss function. Some common choices are:
- Mean Squared Error (MSE) - Regression: $\mathcal{L} (y, \hat{y}) = \frac{1}{2} \|y - \hat{y}\|^2$
- Mean Absolute Error (MAE) - Regression: $\mathcal{L} (y, \hat{y}) = \|y - \hat{y}\|_1$
- Binary Cross-Entropy Loss - Binary Classification: $\mathcal{L} (y, \hat{y}) = - [y \log(\hat{y}) + (1 - y) \log(1 - \hat{y})]$
- Cross-Entropy Loss - Multi-Class Classification: $\mathcal{L} (y, \hat{y}) = - \sum_{c=1}^{C} y_c \log(\hat{y}_c)$

**Vector Form**
For layer $l$, we can express the computations in vector form:

$$a^{(l)} = W^{(l)} z^{(l-1)} + b^{(l)}$$

$$z^{(l)} = g(a^{(l)})$$

$$\ell_n (W, b; \mathcal{D}_n) = \frac1n \sum_{i=1}^n \mathcal{L} (y_i, z^{(L)}_i)$$

where

- $a^{(l)} \in \mathbb{R}^{d_l}$: Pre-activation vector for layer $l$.
- $z^{(0)} = x \in \mathbb{R}^{d_0}$: Input feature vector.
- $z^{(l - 1)} \in \mathbb{R}^{d_{l-1}}$: Output from the previous layer.
- $z^{(l)} \in \mathbb{R}^{d_l}$: Post-activation vector for layer $l$.
- $W^{(l)} \in \mathbb{R}^{d_l \times d_{l-1}}$: Weight matrix for layer $l$.
- $b^{(l)} \in \mathbb{R}^{d_l}$: Bias vector for layer $l$.

<p align="center">
<img src="./images/chap6_nn.png" width="600" height="400" alt="Neural Network">
</p>

**Three-Layer Neural Network Example**
For a three-layer neural network (input layer, one hidden layer, output layer), the computations are as follows:

$$\mathcal{F} = \left\{ f: \mathbb{R}^d \to \mathbb{R}^K \mid f(\mathbf{x}) = g^{(3)} \left( \mathbf{W}^{(3)} g^{(2)} \left( \mathbf{W}^{(2)} g^{(1)} \left( \mathbf{W}^{(1)} \mathbf{x} + \mathbf{b}^{(1)} \right) + \mathbf{b}^{(2)} \right) + \mathbf{b}^{(3)} \right) \right\}$$

where $g^{(l)}$ is the activation function at layer $l$ (e.g., ReLU, sigmoid), $\mathbf{W}^{(l)}$ are the weights, $\mathbf{b}^{(l)}$ are the biases for layer $l$ and $K$ is the number of output classes.

## 6.6 Backpropagation
The backpropagation algorithm is a gradient computation method used for training a neural network. It is used to update the weights and biases of the network by calculating the gradient of the loss function with respect to each weight and bias.

Defining 

$$z^l = g(a^l)$$

$$a^{(l)} = \sum_{i=1}^{d_{l-1}} W_{i}^{(l)} z_i^{(l-1) } + b^{(l)}$$

**Key Equations (with proof)**
Error term $\delta^{(l)}$ for layer $l$ is defined as the gradient of the loss w.r.t. the pre-activation $a^{(l)}$:

1. Error term in the output layer $L$, $\delta^{(L)}$:
   $$\boxed{
   \delta^{(L)} 
   = \frac{\partial \mathcal{L}}{\partial a^{(L)}}
   = \nabla_{a^{(L)}} \mathcal{L}(y, z^{(L)}) \odot g'(a^{(L)})
   }
   $$

2. Error $\delta^{(l)}$ in terms of the error in the next layer $\delta^{(l+1)}$:
   $$\boxed{
   \delta^{(l)} 
   = \frac{\partial \mathcal{L}}{\partial a^{(l)}}
   = \frac{\partial \mathcal{L}}{\partial a^{(l+1)}} \frac{\partial a^{(l+1)}}{\partial z^{(l)}} \frac{\partial z^{(l)}}{\partial a^{(l)}}
   = \delta^{(l+1)} (W^{(l+1)})^\top \odot g'(a^{(l)})
   = g'(a^{(l)}) \sum_{i=1}^{d_{l+1}} \delta_i^{(l+1)} w_{i}^{(l+1)}
   }
   $$

3. Rate of change of the loss w.r.t. weights $W^{(l)}$:
   $$
   \boxed{
   \frac{\partial \mathcal{L}}{\partial W^{(l)}}
   = \frac{\partial \mathcal{L}}{\partial a^{(l)}} \frac{\partial a^{(l)}}{\partial W^{(l)}}
   = \delta^{(l)} (z^{(l-1)})^\top
   }
   $$

4. Rate of change of the loss w.r.t. biases $b^{(l)}$:
   $$\boxed{
   \frac{\partial \mathcal{L}}{\partial b^{(l)}}
   = \frac{\partial \mathcal{L}}{\partial a^{(l)}} \frac{\partial a^{(l)}}{\partial b^{(l)}}
   = \delta^{(l)}
   }
   $$

> **Definition 6.7: Backpropagation Algorithm**
> 1. Feedforward Pass: Compute activations $z^{(l)}$ and pre-activations $a^{(l)}$ for each layer $l$.
> $$a^{(l)} = W^{(l)} z^{(l-1)} + b^{(l)}, \qquad z^{(l)} = \begin{cases} g(a_j^{(l)}) & l = 1, 2, ... \\ x_j & l = 0 \end{cases}$$
> 2. Compute Output Layer Error **BP1**:
> $$\delta^{(L)} = \nabla_{a^{(L)}} \mathcal{L}(y, z^{(L)}) \odot g'(a^{(L)})$$
> 3. For each hidden unit, compute the error term **BP2**:
> $$\delta^{(l)} = (W^{(l+1)})^\top \delta^{(l+1)} \odot g'(a^{(l)})$$
> 4. Compute Gradients **BP3** and **BP4**:
> $$\frac{\partial \mathcal{L}}{\partial W^{(l)}} = \delta^{(l)} (z^{(l-1)})^\top, \qquad \frac{\partial \mathcal{L}}{\partial b^{(l)}} = \delta^{(l)}$$
> 5. Update Weights and Biases using Gradient Descent:
> $$W^{(l)} := W^{(l)} - \eta \frac{\partial \mathcal{L}}{\partial W^{(l)}}, \qquad b^{(l)} := b^{(l)} - \eta \frac{\partial \mathcal{L}}{\partial b^{(l)}}$$


## 6.5 Universal Approximation Theorem

> **Definition 6.4: Heaviside Function**
> The Heaviside step function $H : \mathbb{R} \to \mathbb{R}$ is defined as
> $$H(x) = \begin{cases} 0 & x < 0 \\ 1 & x \ge 0 \end{cases} = \mathbb{I}_{[0,\infty]} (a)$$

> **Theorem 6.2: Universal Representation Thorem for Boolean Functions**
> Any Boolean function $f: \{0,1\}^n \to \{0,1\}$ can be represented exactly by a two-layer neural network with Heaviside activation functions.

*Proof (TO BE DONE)*: See Appendix 1.

> **Definition 6.5: Convex Polytope**
> Any set $C \subset \mathbb{R}^n$ that can be expressed as the intersection of a finite number of half-spaces is called a convex polytope.
> $$w_i^\top x + b_i \ge 0, \quad i = 1, 2, ..., m$$

> **Theorem 6.3 Convex Polytope represented by Two-layer feedforward NN**
> Any function $f: \mathbb{R}^n \to \{0,1\}$ of the form
> $$f(x) = \begin{cases} 1 & x \in C \\ 0 & x \notin C \end{cases} = \mathbb{I}_{C}(x)$$
> where $C$ is a convex polytope, can be represented exactly by a two-layer neural network with Heaviside activation functions.

Note: Must be able to construct a convex polytope from the intersection of half-spaces.

> **Theorem 6.4: Universal Approximation Theorem for Boolean functions**
Any function $f: \mathbb{R}^d \to \{0,1\}$ of the form
$$
f(x) = \mathbb{I}_{\bigcup_{j=1}^m C_j}(x) = 
\begin{cases} 
1 & x \in \bigcup_{j=1}^m C_j \\ 
0 & x \notin \bigcup_{j=1}^m C_j 
\end{cases}
$$
can be represented exactly by a three-layer neural network with Heaviside activation functions, where each $C_j$ is a convex polytope.

> **Definition 6.6: Uniform Approximation on compact sets**
> A family of functions $\mathcal{F}$ is said to achieve uniform approximation of $f: \mathbb{R}^d \to \mathbb{R}^K$ on compact sets (with respect to a norm $\|\cdot\|$ on $\mathbb{R}^K$) if for every compact set $\mathcal{K} \subseteq \mathbb{R}^d$ and every $\epsilon > 0$, we can find a function $f_w \in \mathcal{F}$ such that
> $$\|f_w(x) - f(x)\| < \epsilon, \qquad x \in D$$

> **Theorem 6.5: Universal Approximation Theorem for Continuous functions**
> Any continuous function $f: \mathbb{R}^d \to \mathbb{R}$ can be approximated uniformly (with respect to the Euclidean norm) on compact sets by the family of feedforward networks with two layers, with linear activation at the output layer and Heaviside activation functions at the first layer.

*Proof (TO BE DONE)*: See Appendix 1.

> **Thoerem 6.6: (A variation of ) Kolmogorov-Arnold representation thoerem**
> Any continuous function $f: [0,1]^d \to \mathbb{R}^K$ can be represented exactly as
> $$f_k(\mathbf{x}) = \sum_{j=1}^{2d+1} \Phi_k \left( \sum_{i=1}^d \lambda_{i} g_j (x_i) \right), \qquad k = 1, 2, ..., K$$
> where $\lambda_i \in \mathbb{R}$ are fixed constants independent of $f$, $g_j: \mathbb{R} \to \mathbb{R}$ is continuous and monotonically increasing, and $\Phi_k: \mathbb{R} \to \mathbb{R}$ is continuous.

Note: Need to be able to construct a function $f$ using neural networks consisting of weights and Heaviside activation functions.

**TO DO: ADD IN ANSWERS FOR NEURAL NETWORKS with HEAVISIDE ACTIVATION FUNCTIONS**
Exercises
1. $OR(\mathbf{x})$
2. $AND(\mathbf{x})$
3. $XOR(\mathbf{x})$
4. $f(x) = \mathbb{I}_{\{y \in \mathbb{R}^2: |y_1 - y_2| \leq 1\} \cup \{y \in \mathbb{R}^2: |y_1 + y_2| \leq 1\}}(x)$

## 6.7 Training Issues

**6.7.1 Activation Functions**

**6.7.2 Number of layers**

**6.7.3 Weight Initialization**

**6.7.4 Learning Rate**

**6.7.5 Momentum**
Steps of gradient descent can be imbued with "momentum" to help accelerate convergence.

> **Definition 6.8: Gradient Descent with Momentum**
> $$v^{t+1} = \beta v^t + (1 - \beta) \nabla \ell_n (w^t ; \mathcal{D}_n)$$
> 
> $$w^{t+1} = w^t - \eta v^{t+1}$$
> 
> where $\beta \in [0,1)$ is the momentum parameter.

**6.7.6 Batch Normalization (TO CLARIFY SYNTAX)**
Batch Normalization is the normalization of the inputs to each hidden layer to have zero mean and unit variance across a mini-batch. This helps stabilize and accelerate training by reducing internal covariate shift.

> **Definition 6.9: Batch Normalization**
> Given a mini-batch of activations $\{a_i^{(l)}\}_{i=1}^m$ for layer $l$, the batch normalization process is as follows:
> 
> $$B_j^{(i)}(a) = \gamma_j^{(i)} \frac{a_j - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}} + \beta_j^{(i)}$$
> 
> where
> $$\mu_B = \frac1m \sum_{i=1}^m a_j^{(i)} x^{(i)} \quad \text{(batch mean)} \qquad \sigma_B^2  = \frac1m \sum_{i=1}^{m}(a_j^{(i)} - \mu_B)^2 \text{(batch variance)}$$
> 
> where $\epsilon$ is a small constant added for numerical stability.

You may also come across *Group Normalization* and *Layer Normalization*.

**6.7.7 Residual (Skip) Connections**
**Problem**
Large architectures are susceptible to vanishing gradients. By defining 

$$\delta^{(i)} = \mathbf{J}^{(i)} \delta^{(i+1)}$$

where $\mathbf{J} = \frac{\partial a^{(i+1)}}{\partial a^{(i)}}$, we find that 

$$\delta^{(i)} = \mathbf{J}^{(L-i)} \delta^{(L)}$$

which means that the errors at a lower layer $i$ dpeend on $\mathbf{J}^{(L-i)}$. If the eigenvalues of $\mathbf{J}$ are less than 1, then the gradients will vanish as we go deeper into the network. Conversely, if the eigenvalues are greater than 1, the gradients will explode.

**Solution**

Residual connection is the addition of shortcut connections that skip one or more layers in a neural network.

$$z^{(i+k)} = z^{(i)} + \mathcal{G}(z^{(i)})$$

<p align="center">
  <img src="./images/chap6_residualconnection.png" width="400" height="300" alt="Residual Connection">
</p>

Exercise 6.7: For the term $\frac{\partial z_k^{(L)}}{\partial z_k^{(i)}}$, the first term does not depend on the depth of the network.

## 6.8 Regularization Techniques
Regularization techniques are used to prevent overfitting in neural networks by adding constraints or penalties to the loss function during training.

**6.8.1 Weight Decay**
Modify the loss function to include a penalty term for large weights:

$$\ell^{reg} (w, b; \mathcal{D}_n) = \ell_n (w, b; \mathcal{D}_n) + \lambda \Omega(w)$$

where $\lambda > 0$ is the regularization parameter controlling the strength of the penalty and $\Omega(w)$ is the regularization term, commonly chosen as:

- L2 Regularization (Ridge): $\Omega(w) = \frac12 \|w\|_2^2 = \frac12 w \cdot w = \frac12 \sum_{i,j,l} (w_{j,l}^{(i)})^2$
  - Ensures weights remain small, promoting smoother functions.
- L1 Regularization (Lasso): $\Omega(w) = \|w\|_1 = \sum_{i,j,l} |w_{j,l}^{(i)}|$
  - Encourages sparsity in the weights, leading to feature selection.

> **Proposition 6.1: Suppose $\eta \lambda < 1$, then applying $L^2$ Regularization is equivalent to shrinkage adjustment in which weights are pulled towards $\mathbf{0}$ at each step**
> 
> $$w^{t+1} = (1 - \eta \lambda) w^t - \eta \nabla \ell_n (w^t ; \mathcal{D}_n)$$
>
> Proof is straightforward by substituting the regularized loss into the gradient descent update rule.

Using a qudratic approximation of the loss function around the unregularized minimizer $w^* = \arg\min_w \ell(w)$, we have

$$\ell(w) \approx \ell(w^*) + \frac12 (w - w^*)^\top \mathbf{H}(w^*) (w - w^*)$$

where $\mathbf{H}(w^*) = \nabla^2 \ell(w) |_{w = w^*}$ is the Hessian of the loss at $w^*$. Let $\tilde{w}^* = \arg\min_w \tilde{\ell}(w)$ be the minimizer of the regularized loss $\tilde{\ell}(w) = \ell(w) + \lambda \Omega(w)$.

Note that since $w^*$ is a minimizer of $\ell(w)$, we have $\nabla \ell(w^*) = 0$ and the second term vanishes. Now, what is $\tilde{w}^*$ in terms of $w^*$?

**L2 Loss under quadratic approximation**
Under the quadratic approximation, we have

$$\ell(w) \approx \ell(w^*) + \frac12 (w - w^*)^\top \mathbf{H}(w^*) (w - w^*) + \frac\lambda2 w \cdot w$$

Using the quadratic approximation of $\ell(w)$, we have

$$0 = \mathbf{H}(w^*) (\tilde{w}^* - w^*) + \lambda \tilde{w}^*$$

Rearranging terms,
$$\tilde{w}^* = (\mathbf{H}(w^*) + \lambda \mathbf{I})^{-1} \mathbf{H}(w^*) w^*$$

To interpret this result, we assume $\mathbf{H}(w^*)$ is diagonalizable with $h_{uu} > 0$ for each $u$. Then,

$$\boxed{\tilde{w}^* = w_u^* \frac{h_{uu}}{h_{uu} + \lambda}}$$

**L1 Loss under quadratic approximation (Ex 6.8)**

$$\ell(w) \approx \ell(w^*) + \frac12 (w - w^*)^\top \mathbf{H}(w^*) (w - w^*) + \lambda w$$

$$0 = \mathbf{H}(w^*) (\tilde{w}^* - w^*) + \lambda \text{sign}(\tilde{w}^*)$$

$$h_{uu} (\tilde{w}_u^* - w_u^*) + \lambda \text{sign}(\tilde{w}_u^*) = 0$$

$$\tilde{w}_u^* = w_u^* - \frac{\lambda}{h_{uu}} \text{sign}(\tilde{w}_u^*)$$

which is a valid solution provided that $w_u^* - \frac{\lambda}{h_{uu}} \geq 0$. If this does not hold, then $\tilde{w}_u^*$ cannot be a local minimum of $\tilde{\ell}$, and the best thing we can do is $\tilde{w}_u^* = 0$. Therefore, the final solution is

$$\boxed{\tilde{w}_u^* = \text{sign}(w_u^*) \max\left\{ |w_u^*| - \frac{\lambda}{h_{uu}}, 0 \right\}}$$

**6.8.2 Data Augmentation**

**6.8.3 Training with Noise**

**6.8.4 Early Stopping**
Halt the algorithm when we observe a sustained uptick in validation error.

> **Definition 6.10: SGD with Early Stopping**
> Repeat until either
> - $\|w^{t+1} - w^t\| < \epsilon$
> - $\arg\min_{s} \{ \ell_V(w^s; x'^V, y'^V) : s = 0, ..., t \} \leq t-p$
> where $\ell_V = \sum_{j=1}^{\|V\|} \ell(w^s; x_j'^V, y_j'^V)$ is the error on the validation set and $p$ is the patience parameter.

**6.8.5 Weight Sharing**
Soft Weight sharing encourages weights to take similar values by expressing prior beliefs in a Bayesian manner e.g. through a Gaussian Mixture Model (GMM) prior.

$$\mathbb{P}(\mathbf{w}) = \prod_{i} \sum_{j} \pi_j \mathcal{N}(w_i | \mu_j, \sigma_j)$$

Our loss function by Bayes rule is the log of the posterior distribution of the weights given the training data:

$$\begin{aligned}
\tilde{\ell} (\mathbf{w}, b; \mathcal{D}_n) 
&= -\log \mathbb{P}(\mathbf{w} | \mathcal{D}_n; \pi, \mu, \sigma) \\
&= -\log \left[ \mathbb{P}(\mathcal{D}_n | \mathbf{w}) \mathbb{P}(\mathbf{w}) \right] + \text{constant} \\
&= - \log \mathbb{P}(\mathcal{D}_n | \mathbf{w}) - \log \mathbb{P}(\mathbf{w}) + \text{constant} \\
&= \ell_n(\mathbf{w}; \mathcal{D}_n) + n \Omega (\mathbf{w}) + \text{constant}
\end{aligned}$$

Where:

- $\mathbb{P}(\mathcal{D}_n | \mathbf{w})$ is the likelihood of the data.
- $\ell_n(\mathbf{w}; \mathcal{D}_n) = - \log \mathbb{P}(\mathcal{D}_n | \mathbf{w})$ represents the standard data loss (e.g., Cross-Entropy or MSE).
- $\Omega (\mathbf{w}) = - \frac1n \log \mathbb{P}(\mathbf{w})$ represents the penalty function / regularization cost induced by the GMM prior.

The relative strength of the penalty term can be controlled by reintroducing the usual regularization coeffcient $\tilde{\ell} = \ell + \lambda \Omega$. This corresponds to the use of a tempered posterior distribution $\propto \mathbb{P}(\mathbf{w} | \mathcal{D}_n)^\frac{1}{\lambda}$.

\newpage

## Chapter 7: Deep Learning

### 7.1 Convolutional Neural Networks (CNNs)

1. Sparse Interactions
2. Hard Parameter Sharing

> **Definition 7.1: Discrete Convolution**

> **Definition 7.2: Discrete Cross-Correlation**


### 7.2 Transformers

\newpage
## Chapter 8: Unsupervised Learning

### 8.1 Singular Value Decomposition (SVD)
> **Definition 8.1: Singular Value Decomposition (SVD)**
> 
> Any real matrix $A \in \mathbb{R}^{m \times n}$ (not necessarily square) can be factorized as:
> $$A = U \Sigma V^\top$$
> * $U \in \mathbb{R}^{m \times m}$: Orthogonal matrix. Columns are **left-singular vectors** (eigenvectors of $AA^\top$).
> * $V \in \mathbb{R}^{n \times n}$: Orthogonal matrix. Columns are **right-singular vectors** (eigenvectors of $A^\top A$).
> * $\Sigma \in \mathbb{R}^{m \times n}$: Rectangular diagonal matrix containing **singular values** $\sigma_i \ge 0$.
> * **Relationship:** The non-zero singular values are the square roots of the non-zero eigenvalues of $A^\top A$ (i.e., $\sigma_i = \sqrt{\lambda_i}$).

**Problem**: SVD is not unique.
**Solution**: 
1. Non-negative singular values: $\sigma_i \ge 0$.
2. Order singular values in descending order: $\sigma_1 \ge \sigma_2 \ge ... \ge \sigma_r > 0$ where $r = \text{rank}(A)$.


**Structural Properties of A**
1. If $A$ is square and diagonalizable over $\mathbb{R}$ by an orthogonal matrix, then the SVD can be chosen to coincide with the eigendecomposition of $A$. More generally:
    $$Av_j = \sigma_j u_j \qquad u_j^T A = \sigma_j v_j^T$$

2. **Spectral Properties of $A$**
    - left singular vectors $u_i$ are eigenvectors of $AA^\top$
    - right singular vectors $v_i$ are eigenvectors of $A^\top A$
    - non-zero eigenvalues of $A^\top A$ and $AA^\top$ are the squared singular values of $A$, i.e., $\lambda_i = \sigma_i^2$.

> **Definition 8.2: Frobenius Norm**
> The Frobenius norm is the Euclidean norm applied to matrix elements:
> $$\|A\|_F = \sqrt{\sum_{i,j} A_{ij}^2} = \sqrt{tr(A^\top A)} = \sqrt{\sum_{i} \sigma_i^2}$$
> **Orthogonal Invariance:** $\|Q A R\|_F = \|A\|_F$ for orthogonal $Q, R$. Use trace properties to prove.
> How much total information lost when approximating $A$ with a low-rank matrix.

> **Definition 8.3: Spectral Norm**
> The Spectral norm is the maximum amplification of a vector by the matrix:
> $$\|A\|_2 = \sup_{x \neq 0} \frac{\|Ax\|_2}{\|x\|_2} = \sigma_1 (\text{largest singular value})$$
> What is the worst-case distortion of a vector by $A$?

> **Theorem 8.1: Eckart-Young-Mirsky (Schmidt Low-Rank Approximation)**
> The matrix $B$ of rank $k < \text{rank}(A)$ that minimizes $\|A - B\|_F$ is the **truncated SVD**:
> $$\tilde{A}_k = U_k \Sigma_k V_k^\top = \sum_{i=1}^k \sigma_i u_i v_i^\top$$
> where
> - $U_k \in \mathbb{R}^{m \times k}$: First $k$ columns of $U$.
> - $\Sigma_k \in \mathbb{R}^{k \times k}$: Diagonal matrix with first $k$ singular values.
> - $V_k \in \mathbb{R}^{n \times k}$: First $k$ columns of $V$.
> 
> Furthermore,
> * **Approximation Error**
>   - Frobenius norm - total deviation:
>       $$\|A - \tilde{A}_k\|_F = \sqrt{\sum_{j=k+1}^{\min(m,n)} \sigma_j^2}$$ 
>   - Spectral norm - largest deviation direction:
>       $$\|A - \tilde{A}_k\|_2 = \sigma_{k+1}$$


### 8.2 Principal Component Analysis (PCA)
Goal: Find an orthonormal basis $(v_1, v_2, ... v_d)$ that best explains the variance in the data.

1. First principal component $v_1$


> **Theorem A.1: The Spectral Theorem (Eigendecomposition)**
> If $A \in \mathbb{R}^{n \times n}$ is symmetric, it can be factorized as:
> $$A = Q \Lambda Q^\top = \sum_{i=1}^n \lambda_i q_i q_i^\top$$
> * $Q$: An orthogonal matrix whose columns $q_i$ are the **eigenvectors** of $A$.
> * $\Lambda$: A diagonal matrix containing the **eigenvalues** $\lambda_i$.
> * **PCA Connection:** In Principal Component Analysis, we perform this decomposition on the covariance matrix $X^\top X$. The eigenvector corresponding to the largest eigenvalue $\lambda_1$ points in the direction of maximum variance.

### 8.3 Clustering Methods

\newpage

## Chapter 9: Variational Autoencoders
Variational autoencoders (VAEs) are a class of generative models that combine principles from variational inference and autoencoders to learn complex data distributions. They are an alternative to Monte Carlo methods for approximating intractable posterior distributions in probabilistic models. They are particularly useful for unsupervised learning tasks, such as image generation, anomaly detection, and representation learning.

Consider a *latent variable model* for an observation $x$:
$$p_\theta (\mathbf{x}) = \int p_\theta(\mathbf{x}, \mathbf{z}) d\mathbf{z} = \int p_\theta(\mathbf{x}|\mathbf{z}) p_\theta(\mathbf{z}) d\mathbf{z}$$

where $\mathbf{z}$ is a latent variable, $p_\theta(\mathbf{z})$ is the prior over the latent variables, and $p_\theta(\mathbf{x}|\mathbf{z})$ is the likelihood of the data given the latent variables. Our interest is in sampling from the posterior distribution $p_\theta(\mathbf{z}|\mathbf{x})$, which is often intractable.

For simplicity, we will omit the dependence on $\theta$ in the notation below.

### 9.1 Variational Inference
The idea of variational inference is to posit a family $Q$ of possible distributions of x try to find (by optimisation) the member of the family which best approximates $p(\mathbf{z}|\mathbf{x})$. 

What is meant by 'close'? To measure the closeness of two distributions, we use the Kullback-Leibler (KL) divergence:

> **Definition 9.1: Kullback-Leibler (KL) Divergence**
> The KL divergence of a probability density $p$ from another probability density $q$ is defined as:
> $$D_{KL}(q \rVert p) = \mathbb{E}_p \bigg[ \log \frac{q(X)}{p(X)} \bigg] =  \int q(x) \log \frac{q(x)}{p(x)} dx$$

*Note*: 
- KL-divergence is not symmetric in p and q and thus not a metric.
- Since expectation is w.r.t. $p$, $D(p || q)$ as measuring the distance of an approximating distribution $q$ from the true distribution $p$.
- It is non-negative and minimized when $p = q$.

Our goal is to find 

$$q^* = \arg \min_{q(\mathbf{z}) \in Q} D_{KL}(q(\mathbf{z}) \rVert p(\mathbf{z}|\mathbf{x}))$$

For computational tractability, 

$$
\begin{aligned}
D_{KL}(q(\mathbf{z}) \rVert p(\mathbf{z}\mid \mathbf{x}))
&= \mathbb{E}_q[\log q(\mathbf{Z})] - \mathbb{E}_q[\log p(\mathbf{Z}\mid \mathbf{x})] \\
&= \mathbb{E}_q[\log q(\mathbf{Z})]- \mathbb{E}_q[\log p(\mathbf{Z}, \mathbf{x})] + \log p(\mathbf{x})
\end{aligned}
$$

We cannot compute the last term, $\log p(\mathbf{x})$, since it involves integrating over all possible values of the latent variable $\mathbf{z}$. However, since this term does not depend on $q(\mathbf{z})$, minimizing the KL divergence is equivalent to maximizing the Evidence Lower Bound (ELBO).

> **Definition 9.2: Evidence Lower Bound (ELBO)**
> The evidence lower bound (ELBO) is defined as:
> $$ELBO(q) = \mathbb{E}_q[\log p(\mathbf{Z}, \mathbf{x})] - \mathbb{E}_q[\log q(\mathbf{Z})]$$
> The ELBO is simply the negative of the first two terms of the KL divergence expression above. Minimizing the KL divergence is equivalent to maximizing the ELBO.

### 9.2 Autoencoders
> **Definition 9.3: Autoencoder**
> An autoencoder is an artificial neural network that is trained to output its own input.

A trained encoder can be viewed as a deterministic mapping taking $\mathbf{x} \to \mathbf{z}$ (encoder) and $\mathbf{z} \to \mathbf{x}$ (decoder), which are trained jointly. 

#### 9.2.1 Variational Autoencoders (VAEs)
We will introduce a variational family $Q = \{{q_\phi(\mathbf{z}|\mathbf{x})} : \phi \in \Phi \}$ parameterized by $\phi$ (the encoder network parameters) to approximate the true encoder model $p_\theta(\mathbf{z}|\mathbf{x})$. 

Unlike in 9.1, we are now conditioning on $\mathbf{x}$, so we are trying to model only those $mathbf{z}$ that are likely to have given rise to the $\mathbf{x}$ observed.

In full, 
$$ELBO(\phi, \theta; \mathbf{x}) = \mathbb{E}_{q_\phi(\mathbf{z}|\mathbf{x})}[\log p_\theta(\mathbf{x}|\mathbf{z})] - \mathbb{E}_{q_\phi(\mathbf{z}|\mathbf{x})}[\log q_\phi(\mathbf{z}|\mathbf{x})]$$

If $x$ is a single datapoint then for i.i.d data $\{x_i\}_{i=1}^n$, the total ELBO is simply the sum over all data points:
$$ELBO(\phi, \theta; \{x_i\}_{i=1}^n) = \sum_{i=1}^n ELBO(\phi, \theta; x_i)$$

The same $\phi, \theta$ are used for all data points, a property known as *amortized variational inference*. Hence, total number of parameters does not grow with $n$.

#### 9.2.2 Reparameterization Trick
The elbow can be maximized w.r.t. $\phi, \theta$ using stochastic gradient descent (SGD). This requires us to be able to computer $\nabla_{\phi, \theta} ELBO(\phi, \theta; \mathbf{x})$ but this is not straightforward because of the expectation over $q_\phi(\mathbf{z}|\mathbf{x})$ which itself depends on $\phi$ in the term $E_{q_\phi(\mathbf{z}|\mathbf{x})}[\log p_\theta(\mathbf{x}|\mathbf{z})]$.

To address this, we reparameterize ELBO to *separate the dependence on any parameters from the source of any randomness, an idea known as noise outsourcing or reparameterization*.

Rewrite $\mathbf{z} \sim q_\phi(\mathbf{z}|\mathbf{x})$ as 

$$\mathbf{z} = h_\phi(\varepsilon, \mathbf{x})$$ 

with $\varepsilon = h_\phi^{-1}(\mathbf{z}, \mathbf{x})$ where $\varepsilon$ is a random variable from a fixed distribution (we choose) does not depend on $\phi$ or $\mathbf{x}$ (e.g., standard normal) and $h_\phi$ is a deterministic function parameterized by $\phi$.

After reparameterization, the ELBO becomes:
$$ELBO(\phi, \theta; \mathbf{x}) = \mathbb{E}_r [\log p_{\mathbf{\theta}} (h_\phi(\varepsilon, \mathbf{x}), \mathbf{x})] - \mathbb{E}_r [\log q_\phi(h_\phi(\varepsilon, \mathbf{x})|\mathbf{x})]$$
and since $\mathbb{E}_r$ does not depend on $\phi$, we can interchange $\mathbb{E}_r$ and $\nabla_{\phi, \theta}$ to compute gradients for SGD.

$$\nabla_{\phi, \theta} ELBO(\phi, \theta; \mathbf{x}) = \mathbb{E}_r [\nabla_{\phi, \theta} \log p_{\mathbf{\theta}} (h_\phi(\varepsilon, \mathbf{x}), \mathbf{x})] - \mathbb{E}_r [\nabla_{\phi, \theta} \log q_\phi(h_\phi(\varepsilon, \mathbf{x})|\mathbf{x})]$$

Provided $h$ is differentiable, we can compute the derivatives and the expectations can be approximated by Monte Carlo simulation:
1. simulate $\varepsilon^{(1)}, \varepsilon^{(2)}, ... \varepsilon^{(L)}$ from $r(\varepsilon)$
2. compute $z^{(l)} = h_\phi(\varepsilon^{(l)}, \mathbf{x})$ for $l=1, 2, ... L$
3. The mean, over L replicates of this simulation, is approximated by
    $$\nabla_{\phi,\theta}\, \widehat{ELBO}(\phi,\theta;\mathbf{x}) = \frac{1}{L} \sum_{l=1}^L \Big[\nabla_{\phi,\theta}\log p_\theta\big(h_\phi(\varepsilon^{(l)},\mathbf{x}),\mathbf{x}\big) - \nabla_{\phi,\theta}\log q_\phi\big(h_\phi(\varepsilon^{(l)},\mathbf{x}) \mid \mathbf{x}\big) \Big], \qquad \varepsilon^{(l)} \overset{i.i.d.}{\sim} r(\varepsilon)$$

When implementing stochastic gradient ascent with minibatches, we have to select the parameters $|B|$ (minibatch size) and $L$ (number of Monte Carlo samples per data point). In practice, $L=1$ is often sufficient.

For $h$ to be differentiable assumes $z$ to be continuous, but there do exist analogous methods for discrete latent variables. Now additionally, $h$ is invertible. Recall that if $\mathbf{z} = h_\phi(\varepsilon, \mathbf{x})$ then the change of variables formula gives:

$$q_\phi(\mathbf{z}|\mathbf{x}) = r(h_\phi^{-1}(\mathbf{z}, \mathbf{x})) | \det J_{h_\phi^{-1}}(\mathbf{z}, \mathbf{x})| = r(h_\phi^{-1}(\mathbf{z}, \mathbf{x})) \bigg| \det J_{h_\phi} (h_\phi^{-1}(\mathbf{z}, \mathbf{x}), \mathbf{x}) \bigg|^{-1}$$

where $J_{h_\phi} (\varepsilon) = \left(\frac{\partial h_{\phi,i}}{\partial \varepsilon_j}\right)_{ij}$ is the Jacobian matrix of $h_\phi$ evaluated at $\varepsilon$ and hence 
$$\log q_\phi(\mathbf{z}|\mathbf{x}) = \log r(h_\phi^{-1}(\mathbf{z}, \mathbf{x})) - \log \bigg| \det J_{h_\phi} (h_\phi^{-1}(\mathbf{z}, \mathbf{x}), \mathbf{x}) \bigg|$$


## Appendix

### Appendix 1: Proofs

#### Chapter 6


*Theorem 6.2: Universal representation for Boolean functions (Proof)*

### Appendix 2: Review

> **Definition A.5: Eigenvalues and Eigenvectors**
> For a square matrix $A$, a scalar $\lambda$ is an eigenvalue and $v \neq 0$ is an eigenvector if $Av = \lambda v$.
> 
> **Diagonalizable:** $A$ is diagonalizable if $A = P \Lambda P^{-1}$ for a diagonal matrix $\Lambda$ of eigenvalues.

> **Definition A.3: The Trace Operator**
> For a square matrix $A \in \mathbb{R}^{n \times n}$, the trace is the sum of diagonal elements: $tr(A) = \sum_{i=1}^n A_{ii}$.
> * **Cyclic Property:** 
>   $$tr(ABC) = tr(BCA) = tr(CAB)$$
>   This is invariant to cyclic permutations.
> * **Frobenius Norm:** 
>   $$\|A\|_F = \sqrt{tr(A^\top A)} = \sqrt{\sum \sigma_i^2}$$
>   Used to measure reconstruction error in low-rank approximations.

> **Definition A.6: Positive Semidefinite (PSD) Matrices**
> A symmetric matrix $M \in \mathbb{R}^{n \times n}$ is **Positive Semidefinite (PSD)**, denoted $M \succeq 0$, if:
> $$x^\top M x \ge 0, \quad \forall x \in \mathbb{R}^n$$
> * **Eigenvalues:** $M \succeq 0 \iff \lambda_i \ge 0$ for all $i$ .
> * **Gram Matrix:** Any matrix of the form $X^\top X$ is PSD. This is the basis of the "Kernel Trick" where $K_{ij} = \phi(x_i)^\top \phi(x_j)$.


<!-- ### Appendix 1: Linear Algebra Review
Topics
1. inverse matrices and rank
2. Trace
3. Orthogonal Matrices - and their properties
4. Eigenvalues/Eigenvectors and Diagonalization
5. Positive (Semi)Definite Matrices
6. Matrix Norms and Low-Rank Approximation


#### I. Vector Space Fundamentals
> **Definition A.1: The Inner Product**
> For $x, y \in \mathbb{R}^d$, the standard inner product is $\langle x, y \rangle = x^\top y = \sum_{j=1}^d x_j y_j$.
> * **Geometry:** $x^\top y = \|x\|\|y\| \cos \theta$. If $x^\top y = 0$, vectors are **orthogonal**.

> **Norms:** 
> The $L_p$ norm of a vector $x \in \mathbb{R}^n$ is defined as $\|x\|_p = (\sum_{i=1}^n |x_i|^p)^{1/p}$.
>   * **$L_2$ (Euclidean) Norm:** $\|x\|_2 = \sqrt{x^\top x}$. Used in K-means clustering and Ridge regression.
>   * **$L_1$ (Manhattan) Norm:** $\|x\|_1 = \sum |x_i|$. Used in Lasso regularization to induce sparsity.

> **Definition A.2: Rank**
> The rank of matrix $A \in \mathbb{R}^{m \times n}$, denoted $\text{rank}(A)$, is the dimension of the vector space spanned by its columns (or rows).
> * **Full Rank:** If $\text{rank}(A) = \min(m, n)$, $A$ is full rank.
> * **Rank Deficiency:** Essential for understanding identifying when standard inverses fail (e.g., in OLS when $n < d$) and implies data lies on a lower-dimensional subspace.

#### II. Matrix Properties

> **Definition A.4: Orthogonal Matrices**
> A square matrix $Q \in \mathbb{R}^{n \times n}$ is orthogonal if $Q^\top Q = Q Q^\top = I_n$.
> * **Isometry:** $\|Qx\|_2 = \|x\|_2$. Orthogonal matrices represent rotations and reflections; they preserve Euclidean distance.



> **Theorem A.1: The Spectral Theorem (Real Symmetric Matrices)**
> If $A \in \mathbb{R}^{n \times n}$ is symmetric ($A = A^\top$), then $A$ is orthogonally diagonalizable:
> $$A = Q \Lambda Q^\top = \sum_{i=1}^n \lambda_i q_i q_i^\top$$
> where $Q$ is an orthogonal matrix of eigenvectors and $\Lambda$ contains **real** eigenvalues .
> * *Relevance:* This guarantees that Covariance matrices (PCA)  and Kernel matrices (SVM/GPs)  can be decomposed into orthogonal principal components.

#### IV. Positive Definiteness

> **Definition A.7: Positive Definite (PD) Matrices**
> A symmetric matrix $M$ is **Positive Definite (PD)**, denoted $M \succ 0$, if $x^\top M x > 0$ for all $x \neq 0$.
> * **Invertibility:** PD matrices have strictly positive eigenvalues ($\lambda_i > 0$) and are always invertible.
> * *Relevance:* In Gaussian Processes, we add noise $\sigma^2 I$ to a PSD kernel matrix ($K + \sigma^2 I$) to ensure it becomes PD and invertible for stable inference. -->

<!-- #### IV. Matrix Norms and Low-Rank Approximation
To evaluate how well a compressed matrix represents the original data (as discussed in Chapter 8.1), we define matrix norms. -->
<!-- > **Theorem A.3: Eckart-Young-Mirsky (Schmidt Low-Rank Approximation)**
> The matrix $B$ of rank $k < \text{rank}(A)$ that minimizes $\|A - B\|_F$ is the **truncated SVD**:
> $$\tilde{A}_k = \sum_{i=1}^k \sigma_i u_i v_i^\top$$
> * **Error:** The approximation error is determined by the discarded singular values: $\|A - \tilde{A}_k\|_F = \sqrt{\sum_{j=k+1}^{\min(m,n)} \sigma_j^2}$. -->