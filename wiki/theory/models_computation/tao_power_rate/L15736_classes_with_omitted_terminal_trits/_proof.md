---
name: theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/_proof
desc: |
  Erase early ones to compare words at a reduced precision.
  Expand the probability of each prefix after forcing its
  first bit. Sum entropy increments to identify the constant.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/_proof

***

We use the [[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/_index|statement]],
the two integral class estimates below, and the recovery
and entropy comparisons of
[[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_index|L15735]].
Logs in entropy expressions are binary.

## 1. When a new difference can appear

For each sampled prefix $w$ the other word $w'$ in the
definition of $U_{r,t}$ also starts with one. In fact
$B(w)$ is odd, and $3^{a-r}j$ for even $j$ is zero
modulo two, also when $a<r$. Appending the same bit to
the two words preserves $j$, since a one multiplies
$B(w)-B(w')$ by three and a zero leaves it alone.
Thus $U_{r,t}$ increases by inclusion. A new $j$ at
$t\ge2$ requires different last bits, since otherwise
we can remove the common bit.

Under independent bits after the forced one we claim
$$
 \Pr_p(U_{r,t}\ne U_{r,t-1})
   \le\min(1,C\exp(Cr-c\ln^2(t+2))).                        \tag{1}
$$
Write $L=\ln^2(t+2)$. It suffices to work with $r\le L$
and large $t$. Take $M=\lceil K(r+L)\rceil<t$ for a fixed
large $K$. Except at cost $O(e^{-cM})$ the sampled word
has more than $r$ ones in its first $M$ bits by a binomial
tail bound. In particular $a>r$.

Replace the earliest $r$ ones by zeros in **both** words,
keeping the positions of all remaining ones. The erased
terms vanish modulo $3^{a-r}$, and each remaining term
has its original coefficient since the number of later
ones is unchanged. The last bits still differ. We now
have partners at the full precision for count $a-r$,
with no constraint on the first bit. Under unforced
independent sampling, the chance of any such partner is
$O(\exp(-c_0 L))$ by
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_proof|L14108, Section 7]]
on $[.62498,.631]$ and
[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof|L14106, Sections 1 and 3]]
on $[\log_3 2,p_{\max}]$ when nonempty.

Only the sampled word must have its erasures confined
to $M$. Each image has at most $\binom Mr$ preimages,
each of probability at most $p^{-1}(p/(1-p))^r$ times
the unforced image probability. Use
$\binom Mr\le x^{-r}(1+x)^M$ with fixed $x>0$ chosen
after $K$ so that $K\ln(1+x)<c_0/2$. This proves (1).

## 2. Summing changes

Let $\Delta_1=\delta_{U_{r,1}}$ and
$\Delta_t=\delta_{U_{r,t}}-\delta_{U_{r,t-1}}$ for $t>1$,
using unit point masses. For each $r$ the sets stabilize
almost surely by (1). Uniformly for fixed $A,d\ge0$,
$$
 \sum_{t\ge1} t^A \mathbb E_p\|\Delta_t\|_d
 \le C_{A,d}\exp(C_{A,d}\sqrt{1+r}).                        \tag{2}
$$
Indeed $|U_{r,t}|\le2^t$. Sum the bound $2(1+t)^d$
for the norm up to $\exp(K'\sqrt{1+r})$. For $K'$ large
the remaining terms acquire the factor $C\exp(-cL/2)$
by (1). Every derivative of fixed order $i$ of a prefix
probability costs at most $O_i(t^i)$ times that probability
on the bias interval. Thus $\nu_r(p)=\sum_t\mathbb E_p\Delta_t$
is smooth in this norm with the indicated one-sided
derivatives.

## 3. Sampling without replacement

Let $a,b$ now count ones and zeros **after** the forced
letter, so $a+b=t-1$. Put $P=p^a(1-p)^b$. At fixed count
$n=ps$ the probability of the prefix for $t\le s$ is
$P R(1/s)$, with
$$
 R(z)=
 \frac{\prod_{i=1}^a(1-iz/p)\prod_{i=0}^{b-1}(1-iz/(1-p))}
      {\prod_{i=1}^{t-1}(1-iz)} .
$$
This follows by drawing from $n-1$ ones and $s-n$ zeros.
For complex $|z|\le c_1/t^2$ with small fixed $c_1$, each
product and its reciprocal are bounded since the sum
of distances of its factors from one is bounded and each
distance is at most $1/2$. Thus $R_j=[z^j]R=O_j(t^{2j})$
by Cauchy's estimate. For $t\le s^{1/3}$ and large $s$
the error at $1/s$ through order $k$ is
$O_k((t^2/s)^{k+1})$ by summing the geometric bound.

Use the coefficient measures
$$
              \lambda_{r,j}(p)=\sum_{t\ge1}
                            \mathbb E_p[R_j\Delta_t].
$$
The expectations use the observed prefix for $R_j$.
Equation (2) bounds all these coefficients and the summed
remainder up to $s^{1/3}$. Beyond that cutoff, insert
$1\le t^{3B}s^{-B}$ in (2) with $B=k+2$. This also
handles the actual fixed-count increments up to $s$,
whose expected norms cost at most $O(\sqrt s)$ times
the independent ones by conditioning on the binomial
count. The constant coefficient is $\nu_r(p)$ and
$$
 R_1=\tfrac12\left(t(t-1)-a(a+1)/p-b(b-1)/(1-p)\right),
 \qquad R_1P=-(1-p)(P'+pP''/2).
$$
Termwise differentiation gives the claimed first
correction, including the first derivative from forcing
one bit.

## 4. Entropy from the size of a class

Take $0\le r\le n$ and $m=n-r$. Read a word at fixed
count as $10^{G_n-1}\cdots10^{G_1-1}$. This is a
bijection to positive compositions of $s$ into $n$
parts, and $2^{-s}B(w)$ gives $A_m$ modulo $3^m$ since
the one positions are $s-S_i$. Two such words give
the same record exactly when their difference in $B$
is divisible by $3^m$, in which case the quotient is
even. Distinct competitors give distinct differences
because successively removing the term of least binary
valuation recovers all the one positions. Hence
$$
 H_s(G_{1:n}\mid A_m)
   =\mathbb E_s\log_2|U_{r,s}|.                              \tag{3}
$$
Here we use uniformity within each record. Subtract
the analogous expression at $r-1$ for $r\ge1$ and use
$A_{m+1}=(A_m,D_{m+1})$ in digit notation. This proves
the trit formula by Section 3 with $d=1$. The strict
gap below $h(p)$ in the limit for fixed $r$ follows from
L15735(c) by continuity and approximation by $n/s$.

## 5. The constant

Write $H_p$ for independent gaps and $H_s$ for fixed
total. Put $T=s-S_m$. Subtract the trit entropies
through $m$ from $H_s(G_{1:n})$ and use
[[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_proof|L15735, (6)]]
at each step. The result is
$$
\begin{aligned}
 H_s(G_{1:n}\mid A_m)
  &=\mathbb E_s\log_2\binom{T-1}{r-1}
      +\sum_{i=1}^m H_s(G_1\mid A_i)\\
  &\quad-\sum_{i=1}^m
     \bigl(H_s(G_i\mid A_{i-1})-H_s(G_i\mid G_{1:i-1})\bigr).
\end{aligned}
$$
Indeed the last $r$ gaps given the first $m$ are uniform
at their remaining total. The final sum before its minus
sign is nonnegative since the record is a function of
the earlier gaps. By L15735(b) it costs at most
$C\sum_{j=r+1}^n j^{-2}\le C/r$.

First let $n\to\infty$ with $r$ fixed and the ratio $n/s$
tending within the interval to $p$. By (3) and Section 3
the left side tends to $b_r(p)$. For any fixed $l$,
a given list of $l$ gaps of total $u$ has probability
$\binom{s-u-1}{n-l-1}/\binom{s-1}{n-1}\to p^l(1-p)^{u-l}$
by factorial cancellation. The uniform exponential
tails in the proof of L15735, Section 2, give convergence
of these entropies too. Indeed each atom is bounded by
$C_l e^{-c_l u}$ by considering the largest gap, and
there are only polynomially many atoms at total $u$.
The same domination applies to a single gap with any
fixed number of trits. Thus the middle sum tends to
$B(p)$ by the summable bound in L15735(a).
The first term tends by exchangeability to
$$
 \mathbb E_p\log_2\binom{S_r-1}{r-1}=rh(p)-H_p(S_r),
$$
using uniformity given the sum. Hence
$$
      0\le rh(p)-H_p(S_r)+B(p)-b_r(p)\le C/r.               \tag{4}
$$

Finally take $x=S_r/r$ under independence. On a compact
interval in $(1,\infty)$ containing all the allowed
means in its interior, Stirling's formula and
$\binom{S_r-1}{r-1}=x^{-1}\binom{S_r}r$ yield
$$
 \log_2\binom{S_r-1}{r-1}
    =r f(x)-\tfrac12\log_2(2\pi r x(x-1))+O(1/r),
$$
where $f(x)=x\log_2 x-(x-1)\log_2(x-1)$ and $f(1)=0$.
Outside the interval bound the left side by $S_r$ and
use the exponential tail. Apply the logarithmic term
only inside the interval. With $\mu=1/p$ and
$V=\mu(\mu-1)$ the second, signed third, and fourth
centered moments of $S_r$ are $rV$, $O(r)$, and
$O(r^2)$ by independence. Taylor expansion of $f$ through
degree three gives $r\mathbb E_p f(x)=rh(p)-(\log_2 e)/2
+O(1/r)$ since $f''(\mu)=-(\log_2 e)/V$. The restricted
expectation of $\log_2(x(x-1))$ is $\log_2 V+O(1/r)$
by expansion through degree one. This gives
$H_p(S_r)=\tfrac12\log_2(2\pi e V r)+O(1/r)$ in (4).
