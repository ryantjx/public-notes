# ST411 Stochastic Control and Reinforcement Learning

## Exam
1. Markov decision processes
2. Discrete Time Stochastic Control
3. Application to Reinforecment Learning
   1. Policy Based Methods
      1. Bellman Optimization
      2. Compute Random Policy
      3. Policy Gradient Theorem Proof

## Introduction

### **Course Overview**
This module explores stochastic control within applied probability, emphasizing applications in mathematical finance and reinforcement learning (RL). Unlike classical approaches that separate model estimation from control, we aim to bridge the gap towards learning optimal policies directly from environmental interaction.

### **Table of Contents**
The course is structured into five primary chapters:
1.  **Markov Decision Processes (MDPs):** Review of controlled Markov chains and Dynamic Programming (DP).
2.  **Application to Reinforcement Learning:** 
    1.  Value-based (TD, SARSA, Q-learning) and 
    2.  Policy-based (REINFORCE, Actor-Critic) methods.
3.  **Continuous-time Deterministic Optimal Control:** 
    1.  Calculus of variations and 
    2.  Hamilton-Jacobi equations.
4.  **(NOT EXAMINABLE) Continuous-time Stochastic Optimal Control:** 
    1.  Controlled diffusions and 
    2.  HJB equations.
5.  **(NOT EXAMINABLE) Continuous-time Reinforcement Learning:**
    1.  Entropy-regularized control and 
    2.  optimal stopping.

---

## Notes Checklist
0. Foundations & Review
 - 0.1 Markov chains basics
     - [ ] Markov property definition.
     - [ ] Transition matrix construction.
     - [ ] Recursive representation $X_{n+1}=b(X_n,\xi_{n+1})$.
 - 0.2 Controlled Markov chains
     - [ ] Control process $(u_n)$; action space.
     - [ ] Feedback (closed-loop) control $u_n = u(n,X_n)$.
     - [ ] RL correspondence (state, action, transition prob).

1. Dynamic Programming (Discrete Time)
 - 1.1 Stochastic control problem
     - [ ] Finite horizon setup; objective/value function.
     - [ ] Bellman principle (time consistency).
 - 1.2 Dynamic Programming Equation
     - [ ] Backward induction recursion.
     - [ ] Boundary/terminal condition $V(N,x)=h(x)$.
 - 1.3 Optimal stopping
     - [ ] Stopping time formulation; reward structure.
     - [ ] Max operator form of DPE.
     - [ ] Exercise vs continuation regions (American put example).

2. Reinforcement Learning (Discrete Time)
 - 2.1 MDP fundamentals
     - [ ] Tuple $(\mathcal{S},\mathcal{A},P,r,\mu,\gamma)$.
     - [ ] State-value & action-value Bellman equations.
     - [ ] Value iteration; policy iteration cycle.
 - 2.2 Value-based methods
     - [ ] Monte Carlo returns and update rule.
     - [ ] TD learning & TD error $\delta_t$.
     - [ ] SARSA (on-policy) update.
     - [ ] Q-learning (off-policy) update.
     - [ ] Double Q-learning overestimation mitigation.
 - 2.3 Policy-based methods
     - [ ] Policy gradient theorem statement.
     - [ ] REINFORCE gradient update with baseline.
     - [ ] Actor-Critic structure (value function + policy).
     - [ ] Entropy regularization rationale.

3. Continuous-Time Deterministic Optimal Control
 - 3.1 Calculus of variations
     - [ ] Functional optimization setup.
     - [ ] Euler-Lagrange equations.
 - 3.2 Hamilton-Jacobi (HJ) equations
     - [ ] HJ PDE form of value function.
     - [ ] Principle of optimality in continuous time.

4. (Not Examinable) Continuous-Time Stochastic Optimal Control
 - 4.1 Controlled diffusions
     - [ ] SDE formulation with control.
 - 4.2 Stochastic HJB
     - [ ] HJB PDE for diffusion control.

5. (Not Examinable) Continuous-Time Reinforcement Learning
 - 5.1 Entropy-regularized control
     - [ ] Temperature parameter & exploration.
 - 5.2 Optimal stopping (continuous time)
     - [ ] Free-boundary / stopping region concept.

---

## **Chapter 1: Review of Markov Chains and Controlled Markov Chains**

### **1.1 Markov Chains**
A sequence of random variables $(X_n)_{n \ge 0}$ on a state space $S$ is a Markov chain if it satisfies the Markov property:
$$P(X_{n+1} \in A | \mathcal{F}_n) = P(X_{n+1} \in A | \sigma(X_n))$$
where $\mathcal{F}_n$ represents the history up to time $n$.

**Representations:**
* **Transition Matrix:** Defined by $\mathbb{P} = (p_{xy})_{x,y \in S}$ where $p_{xy} = P(X_{n+1}=y | X_n=x)$.
* **Recursive Equation:** $X_{n+1} = b(X_n, \xi_{n+1})$, where $(\xi_n)$ are i.i.d. random variables and $b$ is a measurable function.

### **1.2 Controlled Markov Chains**
We introduce a control process $(u_n)_{n \ge 0}$ valued in action space $U$. The system evolves according to:
$$X_{n+1} = b(X_n, \xi_{n+1}, u_n)$$
where $u_n$ is adapted to $\mathcal{F}_n$. If $u_n = u(n, X_n)$, it is a **feedback control**.

**RL Correspondence:**
This framework maps directly to Reinforcement Learning notation:
* $X_n \to S_t$ (State)
* $u_n \to A_t$ (Action)
* $p_{xy}(u) \to P(s'|s,a)$ (Transition Probability).

---

## **Chapter 2: Dynamic Programming (Discrete Time)**

### **2.1 The Stochastic Control Problem**
For a time horizon $N$, objective function $f$, and terminal reward $h$, the goal is to maximize the value function $V(0,x)$:
$$V(0,x) = \sup_{(u_n)} E \left[ \sum_{n=0}^{N-1} f(n, X_n, u_n) + h(X_N) \mid X_0 = x \right]$$
The fundamental principle used to solve this is **Bellman's Principle of Optimality (Dynamic Programming Principle)**, which relies on time consistency: an optimal policy viewed from $t=0$ remains optimal from $t=1$.

### **2.2 Dynamic Programming Equation (DPE)**
We solve for the optimal control recursively using backward induction. The value function $V(t,x)$ satisfies the Bellman equation:
$$V(t,x) = \sup_{u \in U} \left\{ f(t,x,u) + E[V(t+1, X_{t+1}) \mid X_t=x, u_t=u] \right\}$$
with boundary condition $V(N,x) = h(x)$.

### **2.3 Optimal Stopping Problems**
For optimal stopping (e.g., American Options), the control is a stopping time $\tau$. The problem is:
$$V(0,x) = \sup_{\tau} E \left[ \sum_{n=0}^{\tau-1} f(n, X_n) + h(X_{\tau}) \mid X_0 = x \right]$$
**The DPE for Stopping:**
$$V(t,x) = \max \left\{ h(x), f(t,x) + E[V(t+1, X_{t+1}) \mid X_t=x] \right\}$$
The optimal stopping time $\tau^*$ is the first time the value process hits the "obstacle" (reward) $h(X_t)$:
$$\tau^* = \inf \{ t \in [0,N] : V(t, X_t) = h(X_t) \} \wedge N$$
.

**Example: American Put Option**
The payoff is $(K - X_t)^+$. The DPE is:
$$V(t,x) = \max \left\{ (K-x)^+, \frac{1}{\rho} E[V(t+1, X_{t+1}) \mid X_t=x] \right\}$$
This defines an **Exercise Region (ER)** where $V(t,x) = K-x$ and a **Continuation Region (CR)** where holding the option is optimal.

---

Here is the mathematical description of Chapter 3, focusing on the transition from classical MDPs to modern Reinforcement Learning algorithms.

---

## **Chapter 3: Reinforcement Learning**

This chapter bridges the gap between Stochastic Control and Reinforcement Learning (RL). Unlike classical control, which assumes a known model (separation principle), RL learns optimal policies through trial-and-error interaction with an unknown environment.

### **3.1 Markov Decision Processes (MDPs)**
An MDP is defined by the tuple $(\mathcal{S}, \mathcal{A}, P, r, \mu, \gamma)$, where $\mathcal{S}$ is the state space, $\mathcal{A}$ is the action space, $P(s'|s,a)$ is the transition probability, and $\gamma \in [0,1]$ is the discount factor.


**Bellman Equations:**
The value functions $V^\pi(s)$ and $Q^\pi(s,a)$ satisfy the recursive Bellman equations:
$$V^{\pi}(s) = \sum_{a \in \mathcal{A}} \pi(a|s) \left[ r(s,a) + \gamma \sum_{s' \in \mathcal{S}} P(s'|s,a)V^{\pi}(s') \right]$$
$$Q^{\pi}(s,a) = r(s,a) + \gamma \sum_{s' \in \mathcal{S}} P(s'|s,a) \sum_{a' \in \mathcal{A}} \pi(a'|s') Q^{\pi}(s',a')$$

**Iterative Algorithms (Model-Based):**
When the model is known, we solve for $V^*$ using **Value Iteration** (applying the Bellman optimality operator $\mathcal{T}$) or **Policy Iteration** (alternating between evaluation and greedy improvement).

### **3.2 Value-Based Reinforcement Learning**
In the model-free setting, the agent estimates values from sampled trajectories.

* **Monte Carlo (MC):** Updates estimates based on the full episodic return $G_m(s)$.
    $$V(s) \leftarrow V(s) + \alpha [G_m(s) - V(s)]$$
    MC is unbiased but suffers from high variance and requires episodic tasks.

* **Temporal Difference (TD) Learning:** Updates estimates via bootstrapping (using current estimates of future states).
    $$V(S_t) \leftarrow V(S_t) + \alpha [r_t + \gamma V(S_{t+1}) - V(S_t)]$$
    The term $\delta_t = r_t + \gamma V(S_{t+1}) - V(S_t)$ is the **TD Error**.

* **SARSA (On-Policy):**
    $$Q(S_t, A_t) \leftarrow Q(S_t, A_t) + \alpha [R_t + \gamma Q(S_{t+1}, A_{t+1}) - Q(S_t, A_t)]$$
    SARSA evaluates the policy actually being executed (typically $\epsilon$-greedy).

* **Q-Learning (Off-Policy):**
    $$Q(S_t, A_t) \leftarrow Q(S_t, A_t) + \alpha [R_t + \gamma \max_{a'} Q(S_{t+1}, a') - Q(S_t, A_t)]$$
    This approximates $Q^*$ directly, independent of the behavior policy.

    > **Note on Overestimation Bias:** The text notes that the max operator in Q-learning can lead to overestimation bias. This specific issue was addressed by Hado van Hasselt through **Double Q-learning**, which decouples action selection from evaluation.
    > *Reference:* van Hasselt, H. (2010). *Double Q-learning*. [Lecture 6: Model-Free Control](https://hadovanhasselt.com/wp-content/uploads/2016/01/control3.pdf).

### **3.3 Policy-Based Reinforcement Learning**
These methods parameterize the policy $\pi_\theta(a|s)$ directly and maximize the objective function $J(\theta) = \mathbb{E}^{\pi_\theta}[\sum \gamma^t r_t]$ via stochastic gradient ascent.

**The Policy Gradient Theorem:**
The gradient of the objective does not require differentiating the system dynamics:
$$\nabla_{\theta}J(\theta) = \frac{1}{1-\gamma} \sum_{s \in \mathcal{S}} \rho_{\pi_{\theta}}(s) \sum_{a \in \mathcal{A}} \pi_{\theta}(a|s) \nabla_{\theta} \log \pi_{\theta}(a|s) Q^{\pi_{\theta}}(s,a)$$
where $\rho_{\pi_\theta}(s)$ is the discounted state visitation distribution.

**Algorithms:**
* **REINFORCE:** A Monte Carlo policy gradient method using the return $G_t$ as an unbiased estimate of $Q^{\pi_\theta}$.
    $$\theta \leftarrow \theta + \alpha (\gamma^t G_t - b(S_t)) \nabla_\theta \log \pi_\theta(A_t|S_t)$$
    Baseline $b(S_t)$ is used to reduce variance.
* **Actor-Critic:** Combines a **Critic** (estimates $V_w \approx V^\pi$) and an **Actor** (updates $\pi_\theta$). The critic minimizes the square of the TD error $\delta_t$, while the actor uses $\delta_t$ as an estimate of the advantage function $A^{\pi}(s,a)$.
    > *Reference:* For derivation details, see van Hasselt, H. [Lecture 9: Policy Gradient](https://hadovanhasselt.com/wp-content/uploads/2016/01/pg1.pdf).

* **Entropy Regularization:** To prevent premature convergence to deterministic policies, an entropy term $\mathcal{H}(\pi_\theta)$ is added to the objective.