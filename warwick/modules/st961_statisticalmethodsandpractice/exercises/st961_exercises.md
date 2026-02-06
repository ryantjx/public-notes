# Chapter 1: Inference

## Exercise 1.2.1

Let $X$ denote the number of miles per gallon achieved by cars of a particular model. Suppose that $X \sim N(20, 2^2)$. What is the probability that for a random sample of 25 cars, the average miles per gallon will be greater than 21?

## Exercise 1.2.2

Suppose a fair coin is tossed 900 times. Let $X_i$, $i=1,...,900$ denote a random variable that takes the value 1 if the $i^{th}$ outcome is a head and 0 otherwise, so that $E(X_i) = \frac{1}{2}$ and $\mathbb{V}ar(X_i) = \frac{1}{4}$. What is the probability of obtaining more than 495 heads?

## Exercise 1.2.3

Show that for $X_i \sim \chi^2_{r_i}$

$$\sum_i X_i \sim \chi^2_{\sum r_i}$$

using the MGF technique.

## Exercise 1.2.4

Consider the sample of cars from Exercise 1.2.1. What is the probability of observing a sample variance greater than 8?

## Exercise 1.2.5

Suppose that $X$, the life of a candle, follows a normal distribution with a mean of 8.6 hours. In a random sample of 10 candles, the sample mean was 8.2 and the sample variance was 0.4. What is the probability of observing a mean of 8.2 or lower?

## Exercise 1.2.6

Consider two brands of washing powder. Suppose 15 random samples were taken and tested for each powder, giving the following results:

| Brand   | Mean Score (Variance) |
|---------|-----------------------|
| Brand A | 17.89 (3.43)          |
| Brand B | 16.97 (4.76)          |

Assuming the scores are normally distributed and that there is no difference in population means or population variances, what is the probability of observing a difference in sample means of $17.89 - 16.97 = 0.92$ or greater?

## Exercise 1.3.1

Consider a random sample $X_1, ..., X_n$ from a population with unknown mean $\mu$ and variance $\sigma^2$. Consider the following estimators for $\mu$:

$\hat{\mu}_1 = \overline{X} = \frac{1}{n} \sum_{i=1}^n X_i$

$\hat{\mu}_2 = \frac{X_1 + X_2}{2}$

Determine whether or not these estimators are unbiased.

## Exercise 1.3.2

Show that $MSE(\hat{\theta}) = \mathbb{V}ar(\hat{\theta}) + [Bias(\hat{\theta})]^2$. Using this equality determine whether the estimators from Exercise 1.3.1 are consistent in MSE.

## Exercise 1.4.1

In a random sample 136 of 400 people given a flu vaccine experienced some discomfort. Construct a 95% CI for the true proportion of people who will experience discomfort from the vaccine.

## Exercise 1.4.2

If 132 of 200 male voters and 90 out of 159 female voters favour a certain candidate running for governor of Illinois, find a 99% CI for the difference between the actual proportions of male and female voters who favour the candidate.

## Exercise 1.4.3

Suppose we observe the following data on lactic acid concentrations in cheese:

0.86 1.53 1.57 1.81 0.99 1.09 1.29 1.78 1.29 1.58

Assuming that these data are a random sample from a normal distribution, calculate a 90% CI for the mean of this distribution.

## Exercise 1.4.4

Consider a study to compare the nicotine contents of two brands of cigarettes. 10 cigarettes of Brand A had an average nicotine content of 3.1 milligrams with a standard error of 0.5 mg, while 8 cigarettes of Brand B had an average nicotine content of 2.7 mg with a standard error of 0.7 mg. Assuming that the 2 data sets are independent random samples from normal populations with equal variances, construct a 95% confidence interval for the difference between the mean nicotine contents of the two brands.

## Section 1.5: Exercises

## Exercise 1.5.1

Suppose that a random sample is to be taken from a normal distribution for which the value of the mean $\theta$ is unknown and the standard deviation is 2. How large a random sample must be taken in order that $\mathbb{P}[|\overline{X} - \theta| < 0.5] \ge 0.95$ for every possible value of $\theta$?

## Exercise 1.5.2

Suppose that a random sample is to be taken from a Bernoulli distribution for which the value of the parameter $p$ is unknown. Suppose also that it is believed that the value of $p$ is in the neighbourhood of 0.2. Use the central limit theorem to find approximately the size of a random sample that must be taken in order that $\mathbb{P}[|\overline{X} - p| < 0.1] \ge 0.75$ when $p = 0.2$.

## Exercise 1.5.3

Let $X_1, ..., X_n$ be a random sample from the distribution of $X$. Let $\mathbb{E}[X] = \mu$ and $\mathbb{V}ar[X] = \sigma^2$. Consider the following estimators for $\mu$:

$\hat{\mu}_1 = a\overline{X}$, $0 < a < 1$;

$\hat{\mu}_2 = \sum_{i=1}^n a_i X_i$ with $\sum_{i=1}^n a_i = 1$;

$\hat{\mu}_3 = \frac{1}{n^2} \sum_{i=1}^n X_i$;

$\hat{\mu}_4 = \frac{1}{n-1} \sum_{i=1}^n X_i$.

Which of these estimators are unbiased? If they are not unbiased, are they asymptotically unbiased? Which estimators are consistent in MSE?

## Exercise 1.5.4

Let $X_1, ..., X_n$ be a random sample from the distribution of $X$. Let $\mathbb{E}[X] = \mu$ and $\mathbb{V}ar[X] = \sigma^2$. Prove that $\overline{X}$ is the unbiased linear estimator with the smallest variance. Note: the class of all linear estimators is $\tilde{X} = \sum_{i=1}^n a_i X_i$.

## Exercise 1.5.5

Let $X_n$, $n = 1, 2, 3, ...$ be a sequence of random variables with $\mathbb{P}(X_n = a) = 1 - \frac{1}{n}$, $a \in \mathbb{R}$, and $\mathbb{P}(X_n = n^k) = \frac{1}{n}$, $k > 1$, $k$ fixed. Show that $X_n$ is a consistent (in probability) estimator for $a$. Is $X_n$ also consistent in MSE?

## Exercise 1.5.6

The following table gives the weight in grams of 100 airmail envelopes:

| weight | frequency | weight | frequency | weight | frequency |
|--------|-----------|--------|-----------|--------|-----------|
| 1.80   | 1         | 1.89   | 5         | 1.98   | 4         |
| 1.81   | 0         | 1.90   | 7         | 1.99   | 3         |
| 1.82   | 1         | 1.91   | 6         | 2.00   | 7         |
| 1.83   | 1         | 1.92   | 8         | 2.01   | 2         |
| 1.84   | 1         | 1.93   | 8         | 2.02   | 4         |
| 1.85   | 1         | 1.94   | 9         | 2.03   | 5         |
| 1.86   | 1         | 1.95   | 4         | 2.04   | 1         |
| 1.87   | 2         | 1.96   | 11        | 2.05   | 2         |
| 1.88   | 3         | 1.97   | 3         |        |           |

Assuming that these data are a random sample from a normal population, give 95% confidence intervals for:

- $\mu$, with $\sigma = 0.05$,
- $\mu$, with $\sigma$ unknown,
- $\sigma$, with $\mu$ unknown.

## Exercise 1.5.7

A sample was taken of 40 eligible voters. 12 of these said they were going to vote for party A. Give 90% and 99% confidence intervals for the proportion $p$ of voters of party A in the population:

- using the binomial distribution,
- using the normal distribution as an approximation.

# Chapter 2: Maximum Likelihood Estimation

## Exercise 2.1.1

Suppose $X_1, ..., X_n$ form a random sample from the Poisson distribution Poisson($\theta$). Derive the ML estimator for $\theta$.

## Exercise 2.2.1

Fill in the gaps in table 2.1 for the following:

Poisson: $\frac{e^{-\theta} \theta^x}{x!}$

Gamma (two parameters): $\frac{\beta^\alpha x^{\alpha-1} e^{-\beta x}}{\Gamma(\alpha)}$

## Exercise 2.3.1

Under the same regularity conditions as before, and the additional assumption that $l$ is twice continuously differentiable, show that $I_\theta$ can be expressed in the more useful form $I_\theta = -\mathbb{E}[\frac{\partial^2 l}{\partial \theta^2}]$. Using this result show that the ML estimator for the parameter of a Poisson distribution attains the Cramer-Rao lower bound.

## Exercise 2.4.1

According to a genetic theory, the 3 blood types A, B and O occur in a population with probabilities $Pr[A] = p^2$, $Pr[B] = 2p(1-p)$ and $Pr[O] = (1-p)^2$. A sample of 200 randomly selected individuals gave the following result:

| Blood Type | Frequency |
|------------|-----------|
| A          | 60        |
| B          | 130       |
| O          | 10        |

Derive the ML estimates for the three probabilities.

## Exercise 2.5.1

Derive the equalities stated in (2.2).

(2.2) refers to the entries of the Fisher Information matrix: $I_{ii}(\theta) := \mathbb{V}ar[\frac{\partial l(\theta;X)}{\partial \theta_i}] = -\mathbb{E}[\frac{\partial^2}{\partial \theta_i^2} l(\theta;X)]$ and $I_{jk}(\theta) = \mathbb{C}ov[\frac{\partial l(\theta;X)}{\partial \theta_j}, \frac{\partial l(\theta;X)}{\partial \theta_k}] := -\mathbb{E}[\frac{\partial^2}{\partial \theta_j \partial \theta_k} l(\theta;X)]$.

## Exercise 2.5.2

Find the MLE and Fisher information for the case in which $f$ is normal with parameter vector $\theta = (\mu, \sigma)'$.

## Exercise 2.5.3

Use the theorem above to derive the asymptotic variance of the MLE $\hat{\sigma}^2$ for transformation $\sigma^2 = g(\mu, \sigma)$ in the case of a Normal density.

## Section 2.7: Exercises

## Exercise 2.7.1

Let $X_1, ..., X_n$ be i.i.d. random variables with probability distribution $F$. Derive the MLE of the parameters for each of the following distributions:

(a) $F$ is $N(\mu, 1)$.

(b) $F$ is $N(\mu, \sigma^2)$.

(c) $F$ is $Exp(\lambda)$.

(d) $F$ is $Poi(\lambda)$.

(e) $F$ is $Ber(p)$.

(f) $F$ is $U[0, b]$.

## Exercise 2.7.2

A garage assumes that the minimal time necessary for an oil change is $\alpha$. Let $X$ denote the time for an oil change in a garage which varies from client to client. Assume that $X$ is exponentially distributed with pdf $f(x) = exp(\alpha - x)$ for $x \ge \alpha$. In order to estimate $\alpha$ the following data on time to change oil was collected:

4.2 3.1 3.6 4.5 5.1 7.6 4.4 3.5 3.8 3.9 4.1 4.3 4.4 3.7 3.5 3.8 3.9

(a) Derive the MLE for $\alpha$ and give the estimate for the above data.

(b) Derive an MLE for the mean time necessary to change the oil and give an estimate.

(c) Give an ML estimate for the probability that an oil change takes longer than 5 minutes.

# Chapter 3: Hypothesis Testing

## Exercise 3.2.1

Suppose that $X_1, X_2, ..., X_n \sim N(\theta, 1)$. Show that the likelihood ratio for testing $H_0 : \theta = 0$ against $H_1 : \theta = 1$ can be written $\lambda(x) = exp[n(\overline{x} - \frac{1}{2})]$. Hence show that the corresponding SLRT of size $\alpha$ rejects $H_0$ when the test statistic $T(X) = \overline{X}$ satisfies $T \ge \Phi^{-1}(1 - \alpha)/\sqrt{n}$.

## Exercise 3.3.1

Suppose that $X_1, X_2, ..., X_n \sim N(0, \sigma^2)$.

(a) Find the UMP test of $H_0 : \sigma^2 = 1$ against $H_1 : \sigma^2 > 1$.

(b) Find the UMP test of $H_0 : \sigma^2 = 1$ against $H_1 : \sigma^2 < 1$.

(c) Show that no UMP test of $H_0 : \sigma^2 = 1$ against $H_1 : \sigma^2 \ne 1$ exists.

## Exercise 3.4.1

Suppose that $X_1, X_2, ..., X_n \sim N(\mu, \sigma^2)$, and let $\overline{X} = \sum X_i/n$, $S^2 = \sum(X_i - \overline{X})^2/(n-1)$. What is the distribution of $T = \overline{X}/(S/\sqrt{n})$ given $\mu = 0$? Is the test based on rejecting $H_0 : \mu = 0$ for large $T$ a likelihood ratio test? Assuming that the observed differences in diastolic blood pressure (after-before) are iid and normally distributed with mean $\delta_D$, use the captopril data (Table 3.1) to test the null hypothesis $H_0 : \delta_D = 0$ against the alternative hypothesis $H_1 : \delta_D \ne 0$. This procedure is known as the paired t test.

## Exercise 3.4.2 (Two sample t-test)

Suppose $X_1, X_2, ..., X_m \sim N(\mu_X, \sigma^2)$ and $Y_1, Y_2, ..., Y_n \sim N(\mu_Y, \sigma^2)$ iid.

(a) Derive the LRT for testing $H_0 : \mu_X = \mu_Y$ versus $H_1 : \mu_X \ne \mu_Y$.

(b) Show that the LRT can be based on the test statistic $T = \frac{\overline{X} - \overline{Y}}{S_p \sqrt{\frac{1}{m} + \frac{1}{n}}}$.

(c) Show that, under $H_0$, $T \sim t_{m+n-2}$.

(d) Two groups of female rats were placed on diets with high and low protein content, and the gain in weight (grammes) between the 28th and 84th days of age was measured for each rat, with the following results:

High protein diet: 134 146 104 119 124 161 107 83 113 129 97 123

Low protein diet: 70 118 101 85 107 132 94

Using the test statistic $T$ above, test the null hypothesis that the mean weight gain is the same under both diets.

## Exercise 3.4.3 (F-test)

Suppose $X_1, X_2, ..., X_m \sim N(\mu_X, \sigma^2_X)$ and $Y_1, Y_2, ..., Y_n \sim N(\mu_Y, \sigma^2_Y)$, where $\mu_X$, $\mu_Y$, $\sigma_X$ and $\sigma_Y$ are all unknown. Suppose we wish to test the hypothesis $H_0 : \sigma^2_X = \sigma^2_Y$ against the alternative $H_1 : \sigma^2_X \ne \sigma^2_Y$.

(a) Let $S^2_X = \sum_{i=1}^m (X_i - \overline{x})^2$ and $S^2_Y = \sum_{i=1}^n (Y_i - \overline{y})^2$. What are the distributions of $S^2_X / \sigma^2_X$ and $S^2_Y / \sigma^2_Y$?

(b) Under $H_0$, what is the distribution of the statistic $V = \frac{S^2_X / (m-1)}{S^2_Y / (n-1)}$?

(c) Taking values of $V$ much larger or smaller than 1 as evidence against $H_0$ and given data with $m=16$, $n=16$, $\sum x_i = 84$, $\sum y_i = 18$, $\sum x^2_i = 563$, $\sum y^2_i = 72$, test the null hypothesis $H_0$.

## Exercise 3.4.4

Suppose $X_1, X_2, ..., X_n \sim N(\theta, 1)$ iid, with hypotheses $H_0 : \theta = 0$ and $H_1 : \theta$ arbitrary. Show that $2r(x) = n \overline{x}^2$, and hence that Wilks' theorem holds exactly in this case.

## Exercise 3.4.5

Suppose now that $X_i \sim N(\theta_i, 1)$, $i=1, ..., n$ are independent, with null hypothesis $H_0 : \theta_i = \theta$ $\forall i$ and alternative hypothesis $H_1 : \theta_i$ arbitrary. Show that $2r(x) = \sum_{i=1}^n (x_i - \overline{x})^2$ and hence (quoting any other theorems you need) that Wilks' theorem again holds exactly.

## Section 3.5: Exercises

## Exercise 3.5.1

Suppose $X_1, X_2, ..., X_n \sim N(\mu, \sigma^2)$ with null hypothesis $H_0 : \sigma^2 = 1$ and alternative $H_1 : \sigma^2$ is arbitrary. Show that the LRT will reject $H_0$ for large values of the test statistic $2r(x) = n(\hat{v} - 1 - log \hat{v})$, where $\hat{v} = \sum_{i=1}^n (x_i - \overline{x})^2 / n$.

## Exercise 3.5.2

Let $X_1, ..., X_n$ be independent each with density $f(x) = \lambda x^{-2} e^{-\lambda/x}$ if $x > 0$, and 0 otherwise, where $\lambda$ is an unknown parameter.

(a) Show that the UMP test of $H_0 : \lambda = \frac{1}{2}$ against $H_1 : \lambda > \frac{1}{2}$ is of the form: 'reject $H_0$ if $\sum_{i=1}^n X_i^{-1} \le A^*$ ', where $A^*$ is chosen to fix the size of the test.

(b) Find the distribution of $\sum_{i=1}^n X_i^{-1}$ under the null & alternative hypotheses.

(c) You observe values 0.59, 0.36, 0.71, 0.86, 0.13, 0.01, 3.17, 1.18, 3.28, 0.49 for $X_1, ..., X_{10}$. Test $H_0$ against $H_1$, and comment on the test in the light of any assumptions made.

## Exercise 3.5.3

Assume that a particular bus service runs at regular intervals of $\theta$ minutes, but that you do not know $\theta$. Assume also that the times you find you have to wait for a bus on $n$ occasions, $X_1, ..., X_n$, are independent and identically distributed with density $f(x|\theta) = \theta^{-1}$ if $0 \le x \le \theta$, and 0 otherwise.

(a) Discuss briefly when the above assumptions would be reasonable in practice.

(b) Find the likelihood $L(\theta;x)$ for $\theta$ given the data $(X_1, ..., X_n) = x = (x_1, ..., x_n)$.

(c) Find the most powerful test of size $\alpha$ of the hypothesis $H_0 : \theta = \theta_0 = 20$ against the alternative $H_1 : \theta = \theta_1 > 20$.

## Exercise 3.6.1

By partial differentiation of the likelihood function, show that the MLEs $\hat{\theta}_i$ of the parameters $\theta_i$ of the $Mult(n, \theta)$ distribution satisfy the equations $\frac{x_i}{\hat{\theta}_i} - \frac{x_k}{1 - \sum_{j=1}^{k-1} \hat{\theta}_j} = 0$, ($i=1, ..., k-1$) and hence that $\hat{\theta}_i = x_i / n$ for $i=1, ..., k$.

## Exercise 3.6.2

Suppose $H_0$ is that $Y_1, Y_2, ... Y_n \sim Bin(3, \phi)$ iid. Let $X_i$ (for $i=1,2,3,4$) denote the number of observations $Y_j$ taking value $i-1$. What is the null distribution of $X = (X_1, X_2, X_3, X_4)$?

## Section 3.8: Exercises

## Exercise 3.8.1

The random variables $X_1, X_2, ..., X_n$ are iid with $\mathbb{P}(X_i = j) = p_j$ for $j=1,2,3,4$, where $\sum p_j = 1$ and $p_j > 0$ for each $j=1,2,3,4$. Interest centres on the hypothesis $H_0$ that $p_1 = p_2$ and simultaneously $p_3 = p_4$.

(a) Define the following terms: (i) a hypothesis test, (ii) simple and composite hypotheses, and (iii) a likelihood ratio test.

(b) Letting $\theta = (p_1, p_2, p_3, p_4)$, $X = (X_1, ..., X_n)^T$ with observed values $x = (x_1, ..., x_n)^T$ and letting $y_j$ denote the number of $x_1, x_2, ..., x_n$ equal to $j$, what is the likelihood $L(\theta|x)$?

(c) Assume the usual regularity conditions, i.e. that the distribution of $2r(x)$ tends to $\chi^2_\nu$ as the sample size $n \to \infty$. What are the dimension of the parameter space $\Omega_\theta$ and the number of degrees of freedom of the asymptotic chi-squared distribution?

(d) By partial differentiation of the log-likelihood, or otherwise, show that the maximum likelihood estimator of $p_j$ is $y_j/n$.

(e) Hence show that the asymptotic test statistic of $H_0 : p_1 = p_2$ and $p_3 = p_4$ is $2r(x) = 2 \sum_{j=1}^4 y_j log(y_j / m_j)$, where $m_1 = m_2 = (y_1 + y_2)/2$ and $m_3 = m_4 = (y_3 + y_4)/2$.

(f) In a hospital casualty unit, the numbers of limb fractures seen over a certain period of time are:

| Limb | Left | Right |
|------|------|-------|
| Arm  | 46   | 49    |
| Leg  | 22   | 32    |

Using the test developed above, test the hypothesis that limb fractures are equally likely to occur on the right side as on the left side. Discuss briefly whether the assumptions underlying the test appear reasonable here.

## Exercise 3.8.2

Suppose 200 students are selected at random at a large university and each student in the sample is classified both according to the faculty in which he/she is enrolled and according to his/her preference for either of two candidates A and B in a forthcoming election.

| Curriculum                        | A  | B  | Undecided | Totals |
|-----------------------------------|----|----|-----------|--------|
| Engineering & Science             | 24 | 23 | 12        | 59     |
| Humanities & Social Science       | 24 | 14 | 10        | 48     |
| Fine Arts                         | 17 | 8  | 13        | 38     |
| Industrial & Public Administration| 27 | 19 | 9         | 55     |
| Totals                            | 63 | 49 | 27        | 200    |

Test the hypothesis $H_0 : p_{ij} = p_{i+} p_{+j}$ for $i=1, ..., R$, $j=1, ..., C$ versus $H_1 : H_0$ is not true.

# Chapter 4: Normal Linear Models

## Exercise 4.1

Give the Cramér-Rao lower bound for an unbiased estimator of $\beta$ and $\sigma^2$ and verify whether $\hat{\beta}$ and the unbiased estimator of $\sigma^2$ attain it.

## Exercise 4.2 (Dependence and heteroscedasticity)

Suppose that $Y|X$ is multivariate normal: $N(X\beta, \sigma^2 \Phi)$ where $\Phi$ is a known positive definite matrix. Show that the MLE of $\beta$ is given by the generalised least squares estimator $\tilde{\beta} = (X^T \Phi^{-1} X)^{-1} X^T \Phi^{-1} y$.

## Exercise 4.3

In an investigation of the properties of a synthetic rubber, varying amounts and types of compounding material were used to prepare a number of specimens. The following table lists the abrasion loss ($y$) and hardness ($x$) of thirty different specimens. Given that $\sum x_i = 2108$, $\sum x^2_i = 152422$, $\sum y_i = 5263$, $\sum y^2_i = 1148317$, $\sum x_i y_i = 346867$, find the coefficients of the simple linear regression model $Y_i = \beta_0 + \beta_1 x_i + \epsilon_i$ $i=1, ..., 30$ for these data.

# Chapter 5: Regression Diagnostics

## Exercise 5.1

Fill out the missing values in the following ANOVA table for the test of existence of regression:

| Source     | d.f. | SS  | MS | F |
|------------|------|-----|----| --|
| Regression | 4    |     |    |   |
| Residual   |      | 200 |    |   |
| Total      |      | 543 |    |   |

## Exercise 5.2

Consider the following toy example:

$$E[Y_{1}]=\alpha, \quad E[Y_{2}]=\beta, \quad E[Y_{3}]=\alpha-\beta$$

and $y=(6,9,3)^{T}$ and $\hat{y}=(8,7,1)^{T}$.

(a) Compute the deviance $D$ of the model above as well as the deviance $D_{0}$ of the null model.

(b) Compute the coefficient of determination as $R^{2}=1-\frac{D}{D_{0}}$.

(c) Compute the coefficient of determination as $R^{2}=\frac{RegrSS}{TotalSS}$.

Why do the results in (b) and (c) not agree?

## Exercise 5.3

For the leafburn dataset in the faraway package use R to fit the model $log(Y)=\alpha+\beta x+\epsilon$ where x is the nitrogen % of the leaf.

(a) In R determine the deviance of the model and the unbiased estimate $s^{2}(\text{current model})$ of the error variance $\sigma^{2}$.

(b) Next determine the deviance of the null model and the unbiased estimate $s^{2}(\text{null model})$ of the error variance $\sigma^{2}$ under the null model.

(c) Use these quantities to compute $R^{2}$ and $R_{adj}^{2}$ from first principles and compare your results with the results in the summary output of the model in (a).

(d) Next simulate 30 independent observations from a $U(0,1)$ distribution and use these to define a new input variate w.

(e) Fit the model $log(Y)=\alpha+\beta x+\gamma w+\epsilon$.

(f) Identify $R^{2}$ and $R_{adj}^{2}$ in the summary output of the model in (e) and compare it to your results in (c). What do you conclude?

## Exercise 5.4

Consider the artificial data $Y_{i}=x_{i}^{3}+x_{i}^{2}-2x_{i}+3+\epsilon_{i}$, where $\epsilon_{i} \sim N(0,0.4)$ iid, $i=1,...,20$, as generated by the R code below:

```r
set.seed(30)
x <- runif(20,-2,2)
y <- rnorm(20, x^3+x^2-2*x+3,0.4)
```

Fit polynomial regression models from degree 1 up to degree 5 to the data. Compute $R_{adj}^{2}$ and the AIC for each and decide which model is best. To compute the AIC use the function `extractAIC(model)` which returns the number of regression parameters and the AIC of model.

# Chapter 6: Categorical Variables

## Exercise 6.1

Consider a linear model for the Retail data that is based on one predictor variable only, the categorical variable brand.

(a) Give an interpretation of the parameters $\mu_{A}$, $\mu_{B}$ and $\mu_{C}$ in the model

$$Sales_{j} = \begin{cases} \mu_{A} + \epsilon_{j} & \text{if store } j \text{ is of Brand A} \\ \mu_{B} + \epsilon_{j} & \text{if store } j \text{ is of Brand B} \\ \mu_{C} + \epsilon_{j} & \text{if store } j \text{ is of Brand C} \end{cases}$$

(b) Determine the design matrix for the model in (a).

(c) Use R to fit the model in (a).

(d) Verify that R used the design matrix that you determined in (b).

(e) Compare the parameter estimates with the sample means of sales volume for stores of Brand A, Brand B and Brand C respectively.

(f) Next consider the following re-parameterisation of the model in (a):

$$Sales_{j} = \begin{cases} \mu + \epsilon_{j} & \text{if store } j \text{ is of Brand A} \\ \mu + \alpha_{B} + \epsilon_{j} & \text{if store } j \text{ is of Brand B} \\ \mu + \alpha_{C} + \epsilon_{j} & \text{if store } j \text{ is of Brand C} \end{cases}$$

Give an interpretation of the parameters $\alpha_{B}$ and $\alpha_{C}$.

(g) Determine the design matrix for the parameterisation in (f).

(h) Use R to fit the model using the parameterisation in (f).

(i) Verify that R used the design matrix that you determined in (g).

(j) What sales volume does the model you fitted in (h) predict for stores of Brand C? How does this compare to the sales volume for Brand C stores predicted by the model that you fitted in (c)?

## Exercise 6.2

Consider the model in Exercise 6.1(a). Show that the least squares estimate for $\mu=(\mu_{A},\mu_{B},\mu_{C})$ is given by

$$\begin{bmatrix} \hat{\mu}_{A} \\ \hat{\mu}_{B} \\ \hat{\mu}_{C} \end{bmatrix} = \begin{bmatrix} \frac{1}{n_{A}} \sum_{i \in S_{A}} sales_{i} \\ \frac{1}{n_{B}} \sum_{i \in S_{B}} sales_{i} \\ \frac{1}{n_{C}} \sum_{i \in S_{C}} sales_{i} \end{bmatrix}$$

Here $S_{A}$, $S_{B}$ and $S_{C}$ are the sets containing the indices of the observations that are of Brand A, of Brand B or of Brand C respectively. Similarly, $n_{A}$, $n_{B}$ and $n_{C}$ are the number of observations that are of Brand A, of Brand B or of Brand C respectively. Hence the least squares estimates of the parameters coincide with the sample means of sales for the respective brands.

## Exercise 6.3

Consider the two parameterisations of the parallel lines model given by

$$Sales_{j} = \begin{cases} \mu_{A} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand A} \\ \mu_{B} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand B} \\ \mu_{C} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand C} \end{cases}$$

and

$$Sales_{j} = \begin{cases} \mu + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand A} \\ \mu + \alpha_{B} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand B} \\ \mu + \alpha_{C} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand C} \end{cases}$$

where $j=1,...,96$.

(a) State the mathematical relationship between the parameters $\mu_{A}$, $\mu_{B}$, $\mu_{C}$ and $\mu$, $\alpha_{B}$, $\alpha_{C}$.

(b) Use R to fit the above two parameterisations to the Retail data.

(c) Check numerically that the relationship in (a) is also satisfied for the corresponding estimates (modulo rounding errors) and thus that the fitted model for the first parameterisation is identical to the fitted model for the second parameterisation.

## Exercise 6.4

Another parameterisation of the parallel lines model is produced by changing the reference category of the brand variable. Use the command `brand <- relevel(brand, ref="C")` to change the reference category of brand to be Brand C.

(a) Write out the model equations for the parallel lines model such that Brand C is the reference category.

(b) Explain what the various parameters correspond to in terms of the three brand-specific regression lines.

(c) Write out the design matrix for this parameterisation of parallel lines model.

(d) Use the command `brand.model <- lm(sales ~ price + brand, data = Retail)` to fit the model in R.

(e) State which estimated coefficient corresponds to which parameter estimate.

## Exercise 6.5

What is the design matrix for the model defined in (1.6)?

Note: Equation (1.6) is $Sales_{j} = \mu + \alpha_{B}x_{jB} + \alpha_{C}x_{jC} + \beta price_{j} + \gamma_{B}(x_{jB} \times price_{j}) + \gamma_{C}(x_{jC} \times price_{j}) + \epsilon_{j}$

## Exercise 6.6

Use Theorem 2.2 to prove Corollary 2.1 above.

## Exercise 6.7

Consider the simple linear regression model from Section 2.4. We are interested in the response when the explanatory variable takes value $x_{0}=5$. Compute:

(a) the estimated value of $E[Y_{0}|x_{0}=5]$.

(b) a 95% confidence interval for $E[Y_{0}|x_{0}=5]$.

## Exercise 6.8

Compute (by hand) $\hat{\mu}_{1}$, $\hat{\mu}_{2}$, $s^{2}$ and $T_{obs}$ for the first model considered in the above example and thus verify that these are correct.

## Exercise 6.9

Suppose we have n independent random samples from a normally distributed population and we would like to test the hypothesis that the population mean is equal to some value $\mu_{0}$. This is what we call a one-sample t-test. Set up the appropriate linear model to perform this test and compute an expression for the relevant T-statistic. (You should find that the relevant quantities are familiar to you from your mathematical statistics modules.)

## Exercise 6.10

Suppose for the normal linear model $Y_{i}=\beta_{0}+\beta_{1}x_{i}+\epsilon_{i}$ where $i=1,...,n$ we would like to test whether the slope coefficient $\beta_{1}$ can be assumed to be equal to 3. Find the vector $a$ and scalar $c$ such that the null hypothesis can be written in the form $H_{0}:a^{T}\beta=c$ where $\beta=(\beta_{0},\beta_{1})^{T}$.

Suppose for the normal linear model $Y_{i}=\beta_{0}+\beta_{1}x_{i,1}+\beta_{2}x_{i,2}+\epsilon_{i}$ where $i=1,...,n$ we would like to test whether $\beta_{1}=\beta_{2}$. Find the vector $a$ and scalar $c$ such that the null hypothesis can be written in the form $H_{0}:a^{T}\beta=c$ where $\beta=(\beta_{0},\beta_{1},\beta_{2})^{T}$.

Suppose for the normal linear model $Y_{i}=\beta_{0}+\beta_{1}x_{i,1}+\beta_{2}x_{i,2}+\epsilon_{i}$ where $i=1,...,n$ we would like to test whether $\beta_{1}=\beta_{2}=0$. Find the matrix $A$ and vector $c$ such that the null hypothesis can be written in the form $H_{0}:A\beta=c$ where $\beta=(\beta_{0},\beta_{1},\beta_{2})^{T}$.

## Exercise 6.11

In Chapter 1 we fit the following model to the Retail data:

$$Sales_{j} = \begin{cases} \mu_{A} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand A} \\ \mu_{B} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand B} \\ \mu_{C} + \beta price_{j} + \epsilon_{j} & \text{if the } j\text{th store is of Brand C} \end{cases}$$

where $j=1,...,96$. Explain why we cannot use a t-test to decide whether brand should be included in the model.

## Exercise 6.12

By finding an appropriate matrix $A$ and vector $c$ show that the linear model $Y_{i}=\beta_{0}+2x_{i}+\epsilon_{i}$ is nested in the linear model $Y_{i}=\beta_{0}+\beta_{1}x_{i}+\epsilon_{i}$ where $i=1,...,n$. Which linear constraints are imposed on the larger model to produce the smaller model?

By finding an appropriate matrix $A$ and vector $c$ show that the linear model $Y_{i}=\beta_{0}+\beta_{1}(x_{i,1}+x_{i,2})+\epsilon_{i}$ is nested in the linear model $Y_{i}=\beta_{0}+\beta_{1}x_{i,1}+\beta_{2}x_{i,2}+\epsilon_{i}$ where $i=1,...,n$. Which linear constraints are imposed on the larger model to produce the smaller model?

By finding an appropriate matrix $A$ and vector $c$ show that the linear model $Y_{i}=\beta_{0}+2(x_{i,1}+x_{i,2})+\epsilon_{i}$ is nested in the linear model $Y_{i}=\beta_{0}+\beta_{1}x_{i,1}+\beta_{2}x_{i,2}+\epsilon_{i}$ where $i=1,...,n$. Which linear constraints are imposed on the larger model to produce the smaller model?

## Exercise 6.13

Consider again the linear model from Exercise 6.1 fitted to the Retail dataset:

$$Sales_{j} = \begin{cases} \mu_{A} + \epsilon_{j} & \text{if store } j \text{ is of Brand A} \\ \mu_{B} + \epsilon_{j} & \text{if store } j \text{ is of Brand B} \\ \mu_{C} + \epsilon_{j} & \text{if store } j \text{ is of Brand C} \end{cases}$$

Show that the above model has the null model nested within it.

## Exercise 6.14

Show that for a linear model that has the null model nested within it the residuals must sum to zero. Hint: Without loss of generality assume that the model has an intercept term, then use the normal equations to show that $0=X^{T}\hat{\epsilon}$ where X is the design matrix and $\hat{\epsilon}$ is the vector of residuals. What does the fact that the linear model has an intercept term tell us about X?

# Chapter 7: Inference for Regression

# Chapter 8: Generalized Linear Models

## Exercise 5.1 (Canonical form)

Derive the canonical form of the probability mass function for the Poisson distribution.

## Exercise 5.2 (Canonical link)

Find the canonical link given the cumulant function for the following distributions:

- The gamma distribution: $b(\theta)=-log(-\theta)$ for $\theta<0$.
- The negative binomial distribution: $b(\theta)=-k log(1-exp(\theta))$ for $\theta<0$.
- The inverse Gaussian distribution: $b(\theta)=-\sqrt{-2\theta}$ for $\theta<0$.

## Exercise 5.3 (Binomial unit deviance)

Derive the unit deviance for the scaled binomial distribution. There are three cases to consider:

- $y=r/m$ for $r=1,...,m-1$,
- $y=0$,
- $y=1$.

## Exercise 5.4 (Variance function)

Derive the cumulant function for the scaled binomial and the Poisson distributions from their variance functions. Recall:

(a) the scaled binomial variance function is $V(\mu)=\mu(1-\mu)$;

(b) the Poisson variance function is $V(\mu)=\mu$.

## Exercise 8.5 (GLM scenarios)

Consider the following scenarios. Determine which model might be appropriate to use in each case. Give the exponential dispersion model, the link function, the outcome variable, and the predictor variables.

(a) A cohort of 18 year-old school leavers were surveyed regarding their future plans, with specific interest in higher education. Several variables were measured, including age, gender, smoking status, as well as whether or not they had a place at university or other higher education institute. We wish to investigate the variables which are associated with higher education attendance.

(b) Sixty rats of the same age were divided into 2 groups of 30. At the start of the experiment, all animals were weighed. Then one group was fed a control diet, whilst the other was fed a diet supplemented with vitamin D. After 6 weeks, all rats were weighed again. We wish to understand how vitamin D supplementation affects weight gain.

(c) A car manufacturer conducted a study to investigate the reliability of their cars. They measured the number of times that each of 1000 vehicles had broken down in the 10 years since it was made. They also measured the number of miles that each car had been driven as well as the model of each vehicle and the number of times that it had been serviced.

## Exercise 8.6

Show that the Normal distribution belongs to the exponential family of distributions. Derive the expectation and variance of the Normal distribution by computing $b'(\theta)$ and $\phi b''(\theta)$.
8888