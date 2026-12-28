---
name: theory/g2_divergence/div/L14623_rare_gains_from_small_upward_variation/_proof
desc: |
  A large gain over one log height loses a fixed fraction of its
  length at the clipping ceiling. Select disjoint gain intervals by
  length and triple them. Windows of fixed length move the walk by
  at most one apart from their losses.
tags: []
sources: []
created: 2026-12-24T11:10:12Z
updated: 2026-12-24T11:10:12Z
---

# theory/g2_divergence/div/L14623_rare_gains_from_small_upward_variation/_proof

***

This is the proof of [L14623](_index.md), in the notation of the card.

## 1. The log-height identity

Write $u_i\ge0$ and $l_i\ge0$ for the upper and lower losses at step
$i$, so that
$$
 w_{i+1}=w_i+p_i-1/\theta-u_i+l_i,\qquad
 P_N=\sum_{i<N}u_i,\qquad L_N=\sum_{i<N}l_i .
$$
At most one of $u_i,l_i$ is positive, and $u_i\le1-1/\theta<1$,
$l_i\le1/\theta<1$. Put $y_i=\log x_i$. An even step lowers $y$ by one.
An odd step multiplies $x$ by $\tfrac32(1+1/(3x))$. Hence
$$
 y_{i+1}-y_i=\theta(p_i-1/\theta)+\rho_i,\qquad
 \rho_i=p_i\log\Bigl(1+\frac1{3x_i}\Bigr)\le\frac1{3x_i\ln2}.
$$
Summing over $r\le i<t$ and writing $\Delta$ for the increment from $r$
to $t$,
$$
 y_t-y_r=\theta\bigl(w_t-w_r+\Delta P-\Delta L\bigr)+\Delta R,
 \qquad R_N=\sum_{i<N}\rho_i .                                  \tag{1}
$$
A trajectory that tends to infinity is not eventually periodic, so its
states are distinct positive integers. Hence
$$
 R_N\le\sum_{n=1}^N\frac1{3n\ln2}\le\frac{1+\ln N}{3\ln2}.
$$
With $r=0$, $t=N$, $w_0=0$, $w_N\le1$ and $y_N\ge0$, (1) gives
$$
 L_N\le P_N+1+\frac{\log x_0+R_N}{\theta}.                       \tag{2}
$$

## 2. Gains lose at the ceiling

Fix $\epsilon>0$. Since $x_i\to\infty$, choose $i_0$ such that for every
$i\ge i_0$
$$
 m_i\ge\frac{4\theta}{\epsilon}\qquad\text{and}\qquad
 x_i\ge\frac{4}{3\epsilon\ln2}.
$$
Then $\rho_h\le\epsilon/4$ for every $h\ge i_0$.

Let $i_0\le i<N$ be a gain date, with $0\le t\le\min(m_i,N-i)$ and
$y_{i+t}-y_i\ge\epsilon m_i$. Since $\epsilon m_i>0$, $t\ge1$. By (1)
with $r=i$, using $w_{i+t}-w_i\le1$ and $\Delta L\ge0$,
$$
 \theta\,\Delta P\ge\epsilon m_i-\theta-\Delta R
   \ge\epsilon m_i-\frac{\epsilon m_i}4-\frac{\epsilon t}4
   \ge\frac{\epsilon m_i}2,
$$
since $\Delta R\le\epsilon t/4\le\epsilon m_i/4$ and
$\theta\le\epsilon m_i/4$. So the loss on the date interval
$I_i=\{i,\ldots,i+t-1\}$ is at least $\epsilon m_i/(2\theta)$, which is
at least $\epsilon|I_i|/(2\theta)$. The interval contains $i$ and lies
in $[0,N)$, since $i+t\le N$.

## 3. The covering

Let $B$ be the set of gain dates in $[i_0,N)$ and choose one interval
$I_i$ for each $i\in B$. Select greedily: take a longest remaining
interval, discard every remaining interval that meets it, and repeat.
The selected intervals are disjoint. A discarded interval meets a
selected interval $I$ that is at least as long, so it lies in the set
$3I$ of integers within distance $|I|-1$ of $I$, which has at most
$3|I|$ elements. Every date of $B$ lies in its own interval. Hence
$$
 |B|\le\sum_{\rm selected}3|I|
    \le\frac{6\theta}{\epsilon}\sum_{\rm selected}\Delta P(I)
    \le\frac{6\theta}{\epsilon}P_N,
$$
the last step because the selected intervals are disjoint subsets of
$[0,N)$. At most $i_0$ gain dates lie below $i_0$, which proves 1.

## 4. Windows of fixed length

Fix $h\ge1$. Since $\theta(J_{i+h}-J_i)-h=\theta\sum_{k=i}^{i+h-1}(p_k-1/\theta)$,
the walk equation gives
$$
 \bigl|\theta(J_{i+h}-J_i)-h\bigr|
   =\theta\bigl|w_{i+h}-w_i+\Delta P-\Delta L\bigr|
   \le\theta(1+\Delta P+\Delta L),
$$
the increments taken over $[i,i+h)$. Summing over $0\le i<N$, each loss
at a step below $N+h$ is counted at most $h$ times. Every step adds at
most one to $P$ and to $L$, so
$$
 \sum_{0\le i<N}\bigl|\theta(J_{i+h}-J_i)-h\bigr|
   \le\theta\bigl(N+h(P_N+L_N)+2h^2\bigr).
$$
Inserting (2) and the bound on $R_N$ gives 2.

## 5. The consequences

If $P_N=o(N)$ along the horizons, part 1 gives at most
$i_0(\epsilon)+o(N)=o(N)$ gain dates for every fixed $\epsilon>0$. This
is the rare-gains hypothesis of L14341 and of L14034(1), word for word:
the window is $0\le t\le\min(m_i,N-i)$ and the test is
$x_{i+t}\ge2^{\epsilon m_i}x_i$. Dividing 2 by $hN$, the upper limit in
$N$ is at most $\theta/h$, since the terms $\theta h(2P_N+1)/(hN)$,
$2\theta h^2/(hN)$ and $(\log x_0+(1+\ln N)/(3\ln2))/N$ tend to zero.
Letting $h\to\infty$ gives the mean-drift condition of L14346. L14070
takes finitely many escapes on the same horizons of rare gains, tested
separately on each path, so it applies when each has $P_N=o(N)$.

For a path of distinct states and any subsequence of deadlines, L14074
proves $P_N=o(N)$ equivalent to its other conditions, so any of them
may serve as the hypothesis. The conclusions of L14341, L14070 and
L14346 then hold under their own assumption of the Subspace Theorem.
