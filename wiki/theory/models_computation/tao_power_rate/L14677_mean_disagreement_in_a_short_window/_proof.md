---
name: theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_proof
desc: |
  The asymptotic for one moving shift holds along every sequence
  of shifts in the window, hence uniformly. Sum it over the
  window. Averaging the pair constants over a full set of
  residues compares two independent binomial counts.
tags: []
sources: []
created: 2026-12-24T10:36:37Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_index|L14677]].
Put $B=\log_2X$, take $n$ uniform on the integers $1\le n\le X$ and let
$\tau_i$ be the first date at which $n$ and $n+i$ have equal sites and
equal odd counts, with $\tau_i=\infty$ if there is none.

## 1. Bounds for one constant

Let $i\ge1$. In
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
take the count gap $0$ and the intercept $i$. The fair probability
$p_m$ that $u,u+i$ have not coalesced by date $m$ satisfies
$\sqrt m\,p_m\le c'(1+\sqrt h)$ with $h=\ln(2+i/2)$, for every $m$. By
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
$\sqrt m\,p_m\to2L(0,i)/\sqrt\pi$. With $L(0,i)\ge1$ from
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (d)]],
$$
 1\le L(0,i)\le C_0\sqrt{\ln(2+i)}\qquad(i\ge1)                   \tag{1}
$$
for an absolute $C_0$. Summing over $1\le i<K$ and using
$\ln(1+K)\le\ln(2K)$ gives the upper bound in (c).

## 2. The average over a full set of residues

Let $m\ge1$ and let $u,k$ be independent and uniform modulo $2^m$. Then
$u$ and $u+k$ are independent and uniform modulo $2^m$. The first $m$
parities of a uniform residue modulo $2^m$ are independent and fair,
since residues and parity words of length $m$ correspond one to one. So
$J_m(u)$ and $J_m(u+k)$ are independent binomial variables with
parameters $m,\tfrac12$, and their difference has the law of $S-m$
with $S$ binomial with parameters $2m,\tfrac12$. The sum of
$(j-m)\binom{2m}j=m\bigl(\binom{2m-1}{j-1}-\binom{2m-1}j\bigr)$ over
$j>m$ telescopes to $m\binom{2m-1}m=\tfrac m2\binom{2m}m$. Hence
$$
 \mathbb E|J_m(u+k)-J_m(u)|=\frac m{4^m}\binom{2m}m
     \ge\tfrac12\sqrt m .                                         \tag{2}
$$
The inequality is $\binom{2m}m\ge4^m/(2\sqrt m)$: it is an equality at
$m=1$, and the ratio of the squares of the two sides grows from $m$ to
$m+1$ by the factor $(2m+1)^2/(4m(m+1))>1$.

By L14558 (d), at a fixed $k\ge1$ the mean of $|J_m(u+k)-J_m(u)|$ over
$u$ is at most $L(0,k)$. At $k=0$ it is zero. Therefore
$$
 \sum_{1\le k<2^m}L(0,k)\ge2^{m-1}\sqrt m .                       \tag{3}
$$
For $K\ge2$ take $m=\lfloor\log_2K\rfloor\ge1$. Then
$2^m\le K<2^{m+1}$, the terms of $A(K)$ are nonnegative, and (3) gives
$A(K)\ge2^{m-1}\sqrt m\ge\tfrac14K\sqrt m$. This proves (c).

## 3. Uniformity over the window

Put $P_i=\operatorname{erf}\bigl(L(0,i)\sqrt{\gamma/B}\bigr)$. The claim is
$$
 \max_{1\le i<K(X)}\left|\frac{\Pr(\tau_i=\infty)}{P_i}-1\right|
        \longrightarrow0\qquad(X\to\infty).                       \tag{4}
$$
For each $X$ choose $i_X$ where the maximum is attained. Then
$\ln(2+i_X)\le\ln(2K)+1=o(B)$ and the count gap is $0$. So the shifts
$i_X$ satisfy the hypotheses of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]],
which gives $\Pr(\tau_{i_X}=\infty)\sim P_{i_X}$. This is (4). The same
argument applies along any sequence of $X$ tending to infinity.

By (1), $\max_{i<K}L(0,i)\le C_0\sqrt{\ln(2K)+1}=o(\sqrt B)$. Since
$\operatorname{erf}(z)/z\to2/\sqrt\pi$ as $z\to0$,
$$
 \Pr(\tau_i=\infty)=(1+o(1))\,2L(0,i)\sqrt{\frac{\gamma}{\pi B}}
      \quad\text{uniformly in }1\le i<K .                         \tag{5}
$$

## 4. Clause (a)

The number of pairs in (a) is
$\lfloor X\rfloor\sum_{1\le i<K}\Pr(\tau_i=\infty)$. Insert (5). All
terms are positive, so the relative error of the sum is $o(1)$.

For the second assertion take integers $b,k\ge1$ with $k=o(b)$ and
put $K=2^k$. Equation (5) holds
with this $K$ at both cutoffs $X=2^b-1$ and $X=2^{b+1}-1$, for which
$B=b+O(1)$. For $1\le i<K$ subtract the two counts of $n$ with
$\tau_i=\infty$. The interval $[2^b,2^{b+1})$ has $2^b$ integers, and
it contains
$$
 \bigl(2^{b+1}-2^b\bigr)\,2L(0,i)\sqrt{\gamma/(\pi b)}
     +o\bigl(2^bL(0,i)/\sqrt b\bigr)
$$
of them, uniformly in $i$. Divide by $2^b$, sum over $1\le i<2^k$ and
divide by $2^k$. The shift $i=0$ contributes nothing.

## 5. Clause (b)

Let $C(x)$ be the component of $x$, where $x,y$ are in one component if
$T^sx=T^ty$ for some $s,t\ge0$. Let $\mu$ be the law of natural
densities on components, as in L14311 and L14559. In L14401 take the
finite set $F=\{1\}$. A start has the label $1$ if it visits 1, and
otherwise its label is its component. A start visits 1 exactly when it
lies in the component of 1, because every start in that component meets
the cycle $1,2$. So this label and the component determine each other.
L14401 says that along every sequence of shifts allowed there, the law
of $(C(n),C(n+i))$ given $\tau_i=\infty$ tends to $\mu\otimes\mu$ in total
variation. Choosing in each window the shift with the largest distance,
as in the last section,
$$
 \max_{1\le i<K}\bigl\|\mathcal L\bigl(C(n),C(n+i)\mid\tau_i=\infty\bigr)
        -\mu\otimes\mu\bigr\|\longrightarrow0 .                   \tag{6}
$$
Here $\|\cdot\|$ is the largest difference of the two probabilities of a
set.

Let $f(Tx)=f(x)$ for every $x$. Then $f$ is constant on each component.
If $\tau_i<\infty$, then $n$ and $n+i$ have a common site and lie in one
component, so $f(n)=f(n+i)$. Hence
$$
 \Pr\bigl(f(n+i)\ne f(n)\bigr)=\Pr(\tau_i=\infty)\,
     \Pr\bigl((C(n),C(n+i))\in\mathcal D_f\mid\tau_i=\infty\bigr),
$$
where $\mathcal D_f$ is the set of pairs of components with different
values of $f$. The $\mu$-mass of the components with one value of $f$ is
the density of that level set, by
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559]].
So $\mu\otimes\mu(\mathcal D_f)=1-s(f)$. By (6) the conditional
probability is $1-s(f)+o(1)$, uniformly in $i<K$ and in $f$, because the
distance in (6) does not involve $f$. With (5),
$$
 \Pr\bigl(f(n+i)\ne f(n)\bigr)
   =\bigl(1-s(f)+o(1)\bigr)\,2L(0,i)\sqrt{\frac\gamma{\pi B}}
$$
uniformly in $i$ and $f$. Multiply by $\lfloor X\rfloor$ and sum over
$1\le i<K$. This is (b).

## 6. Clause (d)

The mean in (d) is the sum in (b) divided by $\lfloor X\rfloor(K-1)$,
that is,
$$
 \bigl(2\sqrt{\gamma/\pi}\,(1-s(f))+o(1)\bigr)
      \frac{A(K)}{(K-1)\sqrt{\log_2X}} .
$$
For $K\ge2$ one has $K\le2(K-1)$,
$\lfloor\log_2K\rfloor\ge\tfrac12\log_2K$ and $\ln(2K)\le2\ln K$. So (c)
bounds $A(K)/(K-1)$ above and below by absolute positive multiples of
$\sqrt{\ln K}$. If $f$ is not constant, then $1-s(f)>0$ by L14559 (a),
and for all large $X$ the first factor lies between $\sqrt{\gamma/\pi}$
and $3\sqrt{\gamma/\pi}$ times $1-s(f)$. This proves (d).
