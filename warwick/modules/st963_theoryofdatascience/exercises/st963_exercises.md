# ST963 Exercises

This document contains the following mathematical and text-based exercises, extracted verbatim from the source material.

---

## Exercise 2.1

Arrange $n$ points uniformly at random inside the $d$-dimensional unit cube (Figure 2.1). We will address the question: How many points are expected to be "near the middle" of the cube? Show that the inner cube $[\epsilon, 1-\epsilon]^d$ has volume $1/2$ if $\epsilon = \frac{1}{2} - \frac{1}{2^{(1+1/d)}}$.

---

## Exercise 2.2

Another illustration of the curse of dimensionality: Suppose $X \sim \mathcal{N}_d(0, \mathbb{I}_d)$, a standard multivariate normal distribution on $\mathbb{R}^d$. Find $\mathbb{E}[||X||^2]$, the expected distance of a point to the origin. What happens as $d \rightarrow \infty$?

**Hint:** For a random vector $X$, $\mathbb{E}[||X||^2] = \mathbb{E}(X)^{\top}\mathbb{E}(X) + tr(Cov(X))$.

---

## Exercise 2.3

Show that the Bayes predictor for $\mathcal{Y} = \mathbb{R}$ and squared error loss $l(y, z) = (y-z)^2$, relevant to linear regression, is given by $f_*$ such that $f_*(x) = \mathbb{E}(Y|X=x)$.

**Hint:** $\mathbb{E}[(Y-z)^2] = Var(Y) + (\mathbb{E}(Y)-z)^2$ for any constant $z \in \mathbb{R}$.

---

## Exercise 2.4

Show that if, under $(X, Y) \sim p$, $Y$ is set deterministically given $X=x$, then the Bayes risk $\mathcal{R}(f_*) = 0$.

---

## Exercise 2.5

Suppose $\mathcal{Y} = \mathbb{R}$ and $l(y, z) = |y-z|$, the absolute loss. Find a Bayes predictor.

---

## Exercise 2.6

Consider binary classification with $\mathcal{Y} = \{0, 1\}$ with loss function

$$l(y, z) = \begin{cases} c_+ & (y, z) = (1, 0), \\ c_- & (y, z) = (0, 1), \\ 0 & (y, z) = (0, 0), \\ 0 & (y, z) = (1, 1). \end{cases}$$

(The idea here is that $c_+$ is the cost of a false positive and $c_-$ is the cost of a false negative.) Compute a Bayes predictor in terms of $\mathbb{E}(Y|X=x)$.

---

## Exercise 2.7

Consider binary classification with 0-1 loss in which we make a random prediction rule, predicting class 1 with probability $p$ and class 0 with probability $1-p$, independently of the training data. Find the expected risk.

---

## Exercise 2.8

Find the minimiser of the expected excess risk in the overparametrised regime in terms of the parameters $n$, $\sigma^2$, and $||\theta^*||_2^2$. Take care to distinguish the case that the optimum choice of $d$ is finite versus infinite.

---

## Exercise 3.1

Check that $y_k(x) = y_j(x)$ defines a $(d-1)$-dimensional hyperplane.

---

## Exercise 3.2

Consider a linear discriminant function $f: \mathbb{R}^d \rightarrow \{1, \dots, K\}$ of the following form:

$$y_k(x) = g(w_k \cdot x + w_{k0})$$

$$f(x) = k \text{ if } y_k(x) > y_j(x) \text{ for all } j \neq k,$$

where $g: \mathbb{R} \rightarrow \mathbb{R}$ is a strictly increasing function. Show that each decision region is a convex set, i.e. if $f(x_A) = k = f(x_B)$ then $f[\lambda x_A + (1-\lambda)x_B] = k$ for any $\lambda \in [0, 1]$.

---

## Exercise 3.3

Logistic regression was motivated as a probabilistic discriminative model. In this exercise we will show that it can also be derived from a specific generative model. There are many viable candidates but we will consider just one. Consider the generative model for $\mathcal{X} = \{0, 1\}^d$, $\mathcal{Y} = \{0, 1\}$ given by

$$\mathbb{P}(Y=1) = p = 1 - \mathbb{P}(Y=0),$$

$$\mathbb{P}(X=x|Y=k) = \prod_{j=1}^d P_{kj}^{x_j}(1-P_{kj})^{1-x_j}.$$

In other words, feature vectors have as their coordinates independent Bernoulli random variables with class-dependent parameters, $(X_j|Y=k) \sim Bernoulli(P_{kj})$. Show that under this model we can write $\mathbb{P}(Y=k|x) = \phi(w \cdot x)$ for a specific choice of coefficients $w$ which you should find in terms of $p$ and the $P_{kj}$.

**Hint:** Use Bayes' rule to obtain $\mathbb{P}(Y=1|x) = \phi\left(\log\left(\frac{\mathbb{P}(X=x|Y=1)\mathbb{P}(Y=1)}{\mathbb{P}(X=x|Y=0)\mathbb{P}(Y=0)}\right)\right)$.

---

## Exercise 3.4

Consider the following generative, two-component Gaussian mixture model in $\mathbb{R}^d$.

$$\mathbb{P}(Y=1) = p = 1 - \mathbb{P}(Y=2),$$

$$\mathbb{P}(x \in dx|Y=k) = \frac{1}{(2\pi)^{d/2}\sqrt{\det \Sigma}} \exp\left\{-\frac{1}{2}(x-\mu_k)^{\top}\Sigma^{-1}(x-\mu_k)\right\}dx,$$

with class-dependent means $\mu_k$ but common, positive definite covariance matrix $\Sigma$, $k=1, 2$.

**(a)** Show that the corresponding discriminative probabilities, $\mathbb{P}(Y=k|x)$, $k=1, 2$, can be written exactly as a linear discriminant function with logistic activation, i.e. $\mathbb{P}(Y=k|x) = \phi(w \cdot x + w_0)$, $\phi(a) = \frac{1}{1+e^{-a}}$ for particular choices of $w_0 \in \mathbb{R}$ and $w \in \mathbb{R}^d$ that you should find.

**(b)** Without performing detailed calculations, describe what happens if the covariance matrix is also class-dependent.

---

## Exercise 3.5

**(a)** Show that for the softmax function the following properties hold:

**(i)** $\frac{\partial g_k(a)}{\partial a_j} = g_k(a)(\delta_{jk} - g_j(a))$, where $\delta_{jk} = \begin{cases} 1 & \text{if } j=k, \\ 0 & \text{if } j \neq k. \end{cases}$

**(ii)** $g(a) = g(a + b\mathbf{1})$ for any $b \in \mathbb{R}$, where $\mathbf{1} = (1, 1, \dots, 1)^{\top}$.

**(b)** Use property (i) to show that, for a set of one-hot encoded training data $\{(x^{(i)}, t^{(i)}) \in \mathbb{R}^{d+1} \times \mathbb{R}^K : i=1, \dots, n\}$, the maximum likelihood estimate under a multi-class logistic regression model is given by the solution $W^{\top} = (w_{kl})_{k=1,\dots,K, l=0,\dots,d}$ to $\sum_{i=1}^n [t_k^{(i)} - g_k(W^{\top}x^{(i)})]x^{(i)} = 0$, $k=1, \dots, K$. (Recall that this is as far as we can get analytically; to actually solve this system of equations requires a numerical method.)

**(c)** When implementing softmax on a computer, there is a danger that $e^a$ can be rounded to $\infty$ or 0 if $a$ is very large or small (overflow or underflow, respectively). Suggest how property (ii) is useful for mitigating this problem.

---

## Exercise 4.1

Use a geometrical argument to show that $d_+ = d_- = \frac{1}{||\beta||}$ i.e. the margin is $\frac{2}{||\beta||}$. (Here is an outline argument. Let $z$ be the projection of a margin point in class +1 onto the decision plane. Then $x-z = k\beta/||\beta||$ for some $k$ and, since $\beta \cdot x + \alpha = 1$ and $\beta \cdot z + \alpha = 0$, we find $k\beta/||\beta|| \cdot \beta = 1$ i.e. $k = ||\beta||^{-1}$ as required.)

---

## Exercise 5.5

Consider the predictive distribution $(Y_{x^*}^*|x^*, x_{1:n}, Y_{1:n} = y)$ for a new point sampled from location $x^*$ given all our observations so far.

**(a)** Show that:

$$\begin{pmatrix} Y_{x^{(1)}} \\ \vdots \\ Y_{x^{(n)}} \\ f(x^*) \end{pmatrix} \sim \mathcal{N}_{n+1} \left( \begin{pmatrix} m \\ m(x^*) \end{pmatrix}, \begin{pmatrix} K+\sigma^2 I & k(x^*) \\ k(x^*)^{\top} & K(x^*, x^*) \end{pmatrix} \right).$$

Deduce that $Cov(Y_{x^{(i)}}, Y_{x^{(j)}}) = K_{ij} + \sigma^2 \delta_{ij}$, $Cov(Y_{x^{(i)}}, f(x^*)) = k_i(x^*)$, and $Cov(f(x^*), f(x^*)) = K(x^*, x^*)$, where $\delta_{ij} = \begin{cases} 1 & i=j \\ 0 & i \neq j \end{cases}$ is the Kronecker delta.

**(b)** Hence use (5.2) to find the distribution of $f(x^*) | Y_{1:n} = y, x_{1:n}$.

**(c)** Finally, show that the Gaussian predictive distribution for a new observation $Y^*$ sampled from location $x^*$ is given by $(Y_{x^*}^*|x^*, x_{1:n}, Y_{1:n}=y) \sim \mathcal{N}_1(m'(x^*), K'(x^*, x^*) + \sigma^2)$.

---

## Exercise 6.2

Give an explicit construction of a two-layer feedforward network with Heaviside activation functions that can represent the function $f(x) = \mathbb{I}_C(x)$ where $C$ is the shaded region shown in Figure 6.7.

---

## Exercise 6.3

**(a)** For each of the following mappings from $\{0, 1\}^d$ to $\{0, 1\}$, describe an artificial feedforward neural network that computes the function. The network should require no more than one layer of weights and should use only Heaviside activations.

$$OR(x) := \mathbb{I}_{\{y \in \{0, 1\}^d : \sum_{i=1}^d y_i \geq 1\}}(x)$$

$$AND(x) := \mathbb{I}_{\{y \in \{0, 1\}^d : \sum_{i=1}^d y_i = d\}}(x)$$

**(b)** Using no more than two layers of weights and Heaviside activations, describe an artificial feedforward neural network to compute the function XOR: $\{0, 1\}^2 \rightarrow \{0, 1\}$ given by $XOR(x) = \mathbb{I}_{\{y \in \{0, 1\}^2 : y_1 + y_2 = 1\}}(x)$. Why is an extra layer needed by comparison with the previous question?

**(c)** Using no more than two layers of weights and Heaviside activations, describe an artificial feedforward neural network to compute the function $f: \mathbb{R}^2 \rightarrow \mathbb{R}$ given by $f(x) = \mathbb{I}_{\{y \in \mathbb{R}^2 : |y_1 - y_2| \leq 1\} \cup \{y \in \mathbb{R}^2 : |y_1 + y_2| \leq 1\}}(x)$.

---

## Exercise 6.6

Show that the velocity variable can be eliminated so that the update step of SGD with momentum can be written $w^{(t+1)} = w^{(t)} - \eta\nabla l(w^{(t)}; x^{(i+1)}, y^{(i+1)}) + \alpha(w^{(t)} - w^{(t-1)})$.

---

## Exercise 6.7

*Non-examinable exercise.* Suppose we introduce a residual connection between layer $i$ and the final layer $L$, so that $z^{(L)} = z^{(i)} + \mathcal{G}(z^{(i)})$, where $\mathcal{G}$ represents the action of the intermediate layers. Write down an expression for $\delta^{(i)}$ in terms of $\mathcal{G}$, and hence use the chain rule...

---

## Exercise 6.10

Suppose $w$ and $H$ are defined as in Exercise 6.8.

**(a)** Assuming again that $H$ is diagonal with each diagonal entry positive and that $l(w)$ can be approximated by its Taylor expansion about $w^*$ up to the quadratic term, show that steps of the gradient descent algorithm starting from $w^{(0)} = 0$ leads to $w^{(\tau)} = [I - (I - \eta H)^{\tau}]w^*$. Hence write down a condition on $H$ to ensure $w^{(\tau)} \rightarrow w^*$ as $\tau \rightarrow \infty$. 

**Hint:** For the first part, use induction.

**(b)** Suppose we apply early stopping and halt the gradient descent algorithm at step $\tau$. By comparing your result from above with the expression for the minimum of an $L^2$-regularized objective function with regularization parameter $\lambda$, show that if $\eta$, $\lambda$, and $\tau$ are chosen such that $(I - \eta H)^{\tau} = (H + \lambda I)^{-1}\lambda$, then $L^2$-regularization and early stopping are equivalent (at least under the quadratic approximation of the loss function).

**(c)** Show that if $h_{uu} \ll \lambda$ and $\eta h_{uu} \ll 1$ then the quantity $\frac{1}{\eta\tau}$ plays the role of $\lambda$. 

**Hint:** Use $\log(1+x) = x + O(x^2)$ as $x \rightarrow 0$ for $-1 < x < 1$.

---

## Exercise 7.1

Let $\sigma: \{1, \dots, M\} \rightarrow \{1, \dots, M\}$ be a permutation of $\{1, \dots, M\}$ and for $X \in \mathbb{R}^{d \times M}$ write $X_{\sigma}$ for the matrix whose columns are permuted by $\sigma$, i.e. its $m$-th column is $x_{\sigma(m)}$. A function $f: \mathbb{R}^{d \times M} \rightarrow \mathbb{R}^{d \times M}$ is said to be equivariant under column permutation if $f(X_{\sigma}) = (f(X))_{\sigma}$, for any permutation $\sigma$. Show that the self-attention mapping $s$ is equivariant under permutations. In other words, show that $s(XP) = s(X)P$ where $P$ is an $M \times M$ permutation matrix. (A permutation matrix for the permutation $\sigma$ is a binary matrix with a 1 in each position $(m, \sigma(m))$, $m=1, \dots, M$. Permutation matrices are orthogonal: they satisfy $P^{\top} = P^{-1}$.)

---

## Exercise 8.1

Recall the eigendecomposition for a real symmetric matrix $M$, $M = Q\Lambda Q^{-1}$, which identifies the eigenvectors (columns of $Q$) and eigenvalues (diagonal entries of $\Lambda$). Prove the following equivalences:

1. The left-singular vectors of $A$ are eigenvectors of $AA^{\top}$.
2. The right-singular vectors of $A$ are eigenvectors of $A^{\top}A$.
3. The non-zero eigenvalues of $AA^{\top}$ and $A^{\top}A$ are the squared singular values of $A$, i.e. $\lambda_j = \sigma_j^2$.

---

## Exercise 8.2

Show that the Frobenius norm satisfies the following property: if $Q$ is an $n \times n$ orthogonal matrix, then $||MQ||_F = ||M||_F$. Similarly if $R$ is an $m \times m$ orthogonal matrix then $||RM||_F = ||M||_F$. 

**Hint:** Use the cyclic property of the trace operator: $tr(ABC) = tr(BCA) = tr(CAB)$.

---

## Exercise 8.4

Consider the constrained optimisation problem expressed in terms of Lagrange multipliers: "Maximise $F(v, \lambda) = v^{\top}X^{\top}Xv - \lambda(v^{\top}v - 1)$, by solving $\nabla F(v, \lambda) = 0$." Show that the solution satisfies $X^{\top}Xv = \lambda v$ with $F(v, \lambda) = \lambda$. 

**Hint:** Check the identity $\frac{\partial a^{\top}Sa}{\partial a_i} = 2(Sa)_i$ for a symmetric matrix $S$.

---

## Exercise 9.2

In this exercise we will analyse the normal encoder given by equations (9.3)–(9.4). Suppose that $z$ is $m$-dimensional and we choose $\epsilon \sim \mathcal{N}(0_m, I_m)$.

**(i)** Check that $h_{\phi}(\epsilon, x) := \mu_{\phi}(x) + diag(\sqrt{v_{\phi}(x)})\epsilon$ is consistent with (9.3) (here we have emphasised the dependence of $\mu$ and $v$ on $\phi$).

**(ii)** Show that $\log q_{\phi}(z | x) = -\frac{m}{2}\log(2\pi) - \sum_{j=1}^m \left[ \frac{1}{2}\epsilon_j^2 + \log \sigma_j \right]$, where you should specify the $\sigma_j$. (Hence the decoder density is easy to compute.) 

**Hint:** You will need to use the change of variables formula, $p(z) = p(\epsilon) | \det \frac{\partial \epsilon}{\partial z} |$.

**(iii)** Suppose we generalise our model by using $h_{\phi}(\epsilon, x) := \mu_{\phi}(x) + L_{\phi}(x)\epsilon$ where $L$ is a possibly non-diagonal matrix (and without loss of generality we can arrange for $L$ to be lower triangular). What is the distribution of $z | x$ in this case? Write down an expression for $\log q_{\phi}(z | x)$. 

**Hint:** If $L$ is lower triangular then $\det L = \prod_{j=1}^m L_{jj}$.

---

## Exercise 4.2

**(a)** Show that the solution to the optimisation problem (4.2) must satisfy $\hat{\xi}_i = l(x^{(i)} \cdot \hat{\beta} + \hat{\alpha}, y^{(i)})$, where $l$ is the hinge loss.

**(b)** Consider the following optimisation problem: Choose $(\beta, \alpha)$ to minimise

$$\sum_{i=1}^n l(x^{(i)} \cdot \beta + \alpha, y^{(i)}) + \frac{\lambda}{2} ||\beta||^2.$$

Show that this is equivalent to (4.2) for a specific choice of $C$ in terms of $\lambda$. This shows that the SVM is also an example of an $L^2$-regularised learning algorithm.

---

## Exercise 4.3

Consider the simple quadratic kernel $K(x, x') = (x \cdot x')^2$ (a polynomial kernel with $c=0, \gamma=1, p=2$), with data dimension $d=2$. Show that the underlying feature mapping is given by

$$\phi(x) = \begin{pmatrix} x_1^2 \\ \sqrt{2}x_1x_2 \\ x_2^2 \end{pmatrix}$$

i.e. that $K(x, x') = \phi(x) \cdot \phi(x')$. Further show that the decision boundaries $\beta \cdot \phi(x) + \alpha = 0$ when viewed in the original 2D space are conic sections, i.e. curves of the form $\beta_1 x_1^2 + \beta_2 x_1 x_2 + \beta_3 x_2^2 + \alpha = 0$ such that:

- if $\beta_2^2 - 4\beta_1\beta_3 < 0$ then the decision boundary is an ellipse or circle;
- if $\beta_2^2 - 4\beta_1\beta_3 = 0$ then the decision boundary is parallel lines;
- if $\beta_2^2 - 4\beta_1\beta_3 > 0$ then the decision boundary is a hyperbola, or two intersecting lines;

all centred at the origin.

---

## Exercise 4.4

Consider a quadratic kernel: $K(x, x') = (1 + x \cdot x')^2$. Show that

$$\phi(x) = \begin{pmatrix} 1 \\ \sqrt{2}x_1 \\ \sqrt{2}x_2 \\ x_1^2 \\ \sqrt{2}x_1x_2 \\ x_2^2 \end{pmatrix}$$

is a valid feature mapping.

---

## Exercise 5.1

Show that $k(x, z) = \exp(-\gamma ||x-z||^2)$ is a valid covariance kernel.

---

## Exercise 5.2

Let $f \sim GP(m, k)$. Show that for any $x_1, \dots, x_n \in \mathcal{X}$, the vector $(f(x_1), \dots, f(x_n))^\top$ follows a multivariate normal distribution.

---

## Exercise 5.3

Show that if $k_1$ and $k_2$ are valid covariance kernels, then $k(x, z) = k_1(x, z) + k_2(x, z)$ is also a valid covariance kernel.

---

## Exercise 5.4

Check that the periodic kernel $k(x, z) = \exp\left(-\frac{2 \sin^2(\pi|x-z|/p)}{\ell^2}\right)$ is periodic with period $p$.

---

## Exercise 5.6

Show that the log-marginal likelihood for a GP regression model is given by

$$\log p(y | x_{1:n}) = -\frac{1}{2} y^\top (K + \sigma^2 I)^{-1} y - \frac{1}{2} \log |K + \sigma^2 I| - \frac{n}{2} \log(2\pi).$$

---

## Exercise 5.7

Consider a GP with mean zero and kernel $k$. Show that the optimal prediction $m'(x^*)$ at a new point $x^*$ is a linear combination of the training labels $y_1, \dots, y_n$.

---

## Exercise 5.8

Describe how you would use cross-validation to choose the hyperparameters of a squared exponential kernel.

---

## Exercise 6.1

Show that a single-layer perceptron can only represent functions whose decision boundaries are hyperplanes.

---

## Exercise 6.8

Show that for the $L^2$ regularised loss function, the gradient is given by $\nabla \tilde{l}(w) = \nabla l(w) + \lambda w$.

---

## Exercise 6.9

Consider the $L^1$ regularised loss function $\tilde{l}(w) = l(w) + \lambda ||w||_1$. Show that the gradient (where it exists) is $\nabla \tilde{l}(w) = \nabla l(w) + \lambda \text{sign}(w)$, where the sign function is applied element-wise.

---

## Exercise 8.3

Show that the $k$-means algorithm is guaranteed to converge in a finite number of steps.

**Hint:** Note that there are only a finite number of ways to partition $n$ points into $k$ clusters.

---

## Exercise 8.5

Show that the first principal component $v_1$ is the direction that minimizes the sum of squared distances from the data points to their projections onto $v_1$.

---

## Exercise 8.6

Show that for a Gaussian mixture model, (8.6) is maximised when for each $k \in \{1, \dots, K\}$

$$\mu_k = \frac{\sum_{i=1}^n \gamma_{ik} x^{(i)}}{\sum_{i=1}^n \gamma_{ik}}.$$

---

## Exercise 9.1

Show that the KL divergence $D_{KL}(q || p)$ is non-negative and is zero if and only if $q = p$ almost everywhere.