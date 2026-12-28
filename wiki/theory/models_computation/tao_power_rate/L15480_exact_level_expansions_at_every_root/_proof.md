---
name: theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/_proof
desc: |
  Use a one-trit leaf test to control each binomial coefficient
  of the row difference. Extract a prescribed count by sampling
  without replacement and sum the remainders at a stopped cost.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/_proof

***

This proves (1), (2), and the error bound needed for (3) of
[L15480](_index.md). The [sharpness calculation](sharpness.md)
completes (3) and derives (4). Both norms use the same proof, with
$I$ in the range for that norm. A bound is rapid if it holds with
every fixed inverse power of one plus the indicated size.

## 1. An individual count

For any inverse word with $i$ ones in $m$ places, solve each step
back towards the root. Use maps
$$
 g_0(e)=e/2,\qquad g_1(e)=(1+3e)/2.
$$
For a word $v$ in inverse order this gives
$$
 g_{v_1}\circ\cdots\circ g_{v_m}(e)=Y_v+3^i 2^{-m}e .
$$
Here $Y_v$ is the sum of $3^{j-1}2^{-s_j}$ over the successive
one positions $s_j$, numbered from one, by composing the maps.
Both maps are injective on $\mathbb Z_3$. The second has image
$2+3\mathbb Z_3$, exactly the odd inverse domain. Thus the roots
realizing this word with endpoint $e\equiv u\bmod3^b$ form the
cylinder centered at $Y_v+3^i 2^{-m}u$ of depth $i+b$. This proves
the normalization and identifies the test in
[[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_index|L15476(b)]].
In particular, for every fixed $A,C>0$,
$$
 \sum_{i=0}^m\sup_{p\in I} b_{m,i}(p)
   \max_{0\le b\le C\ln(m+2),\,u}
      \|D^{b,u}_{m,i}-D^0_{m,i}\|\ll (1+m)^{-A}.                    \tag{5}
$$
Use the count-only case of L15476(b). Given $i$ the words
are uniform, so its conditional density is precisely $D^{b,u}_{m,i}$.
The factor $p^{-b}$ costs only a fixed power of $m+2$.
The pruned density is $(D^{1,1}+D^{1,2})/2$, so (5) covers it too.

Set impossible entries to zero, and define $\Delta_{0,0}=1$ and
for $m\ge1$,
$$
 \Delta_{m,i}
   =D^0_{m,i}-(1-i/m)D^0_{m-1,i}-(i/m)D^0_{m-1,i-1}.
$$
The final inverse zero is always legal. A final one tests the
preceding endpoint for residue two, and its factor of three
changes the full density to the one-residue normalization. Hence
$$
 \Delta_{m,i}=(i/m)(D^{1,2}_{m-1,i-1}-D^0_{m-1,i-1}).
$$
Since $(i/m)b_{m,i}=p b_{m-1,i-1}$, for every fixed $B>0$ we have
$$
 \sum_{m\ge0}(1+m)^B\sum_{i=0}^m
     \sup_{p\in I}b_{m,i}(p)\|\Delta_{m,i}\|<\infty .               \tag{6}
$$

## 2. Summing along a clock

Multiply the definition of $\Delta$ by $b_{m,i}$. The two
preceding terms acquire factors $q$ and $p$ respectively.
Iteration gives
$$
 b_{H,j}D^0_{H,j}=\sum_{m\le H}\sum_{i=0}^m
             b_{H-m,j-i}\, b_{m,i}\Delta_{m,i}.                    \tag{7}
$$
Summing in $j$ at fixed $H$ removes $b_{H-m,j-i}$. The left
side then sums to $A_p^H1$, where
$$
 A_p f(y)=q f(2y)+3p\mathbf1_{\{y\equiv2\bmod3\}} f((2y-1)/3).
$$
Here and below the second term is zero outside its domain.
L15476(a) identifies the limit, so
$$
                        F_p=\sum_{m,i} b_{m,i}(p)\Delta_{m,i}.
$$
For $u(z)=z^i(1-z)^{m-i}$ the product rule gives
$$
 |u^{(d)}(p)|/d!\le u(p)\binom md C_I^d,\qquad
 C_I=1/\min_{p\in I}\min(p,1-p).                                    \tag{8}
$$
Thus the series can be differentiated to every fixed order in
the indicated norm, uniformly on compact intervals. One can
first enlarge the interval within its range to cover endpoints.

Write $V_s=\sum_s b_{H,j}$ and $V_s=0$ for $s<0$.
We have $V_0=1$ and $V_s=qV_{s-1}+pV_{s-1-a}$ for $s>0$,
by considering the first trial. Consequently for $s\ge0$,
$$
 V_s=\begin{cases}
 1 & a=0,\\
 (1-(-p)^{s+1})/(1+p) & a=1.
 \end{cases}
$$
Sum (7) over the clock $H+aj=K$. Each $b_{m,i}\Delta_{m,i}$
has multiplier $V_{K-m-ai}$. For $m\le K/4$ that multiplier
agrees with $1/\rho$ to exponentially small error, including
each fixed derivative. All these derivatives are bounded also
for $m>K/4$. Apply (6) and (8) to this tail. Since $H\ge K/2$
on the clock, the sum of the errors for other leaf tests is
rapid by (5) and (8). This proves (1).

## 3. Extracting a prescribed count

For $m\le H$ and $u$ as in (8), let $(v)_i$ denote a falling
factorial. In the uniform word of count $j$ the probability of
any specified initial $m$ bits with $i$ ones is
$$
 u(p)\frac{b_{H-m,j-i}(p)}{b_{H,j}(p)}
     =\frac{(j)_i(H-j)_{m-i}}{(H)_m}
     =\sum_{d=0}^m M_d(p;H,j)\frac{u^{(d)}(p)}{d!}.                 \tag{9}
$$
For the last equality write each one test as $p+(B_v-p)$
and each zero test as $q-(B_v-p)$. A choice of $d$ centered
factors has expected product $M_d$ before the signs. The
remaining factors and signs sum to the Taylor coefficient.

At $p=x=j/H$, abbreviate $M_d=M_d(x;H,j)$. We have $M_1=0$.
Multiply $\sum_v(B_v-x)=0$ by the first $d$ centered bits, use
$(B_v-x)^2=(1-2x)(B_v-x)+x(1-x)$, and average. This gives
$$
 (H-d)M_{d+1}=-d\big((1-2x)M_d+x(1-x)M_{d-1}\big),\quad 1\le d<H.
                                                                        \tag{10}
$$
For $d\le m\le H^{1/4}$ and large $H$, induction gives
$|M_d|\le(3\sqrt{m/H})^d$. Indeed with $r=3\sqrt{m/H}\le1$
we have $d(r+1/4)/(H-d)\le r^2$. By (8) the terms of (9)
from $2L$ onward cost
$$
 u(x)\sum_{d\ge2L}(3 C_I m^{3/2}/\sqrt H)^d
          \ll u(x) m^{3L}H^{-L}
$$
since the ratio tends uniformly to zero. In (7) divided by
$b_{H,j}$ sum this bound against $\binom mi\|\Delta_{m,i}\|$,
using (6).

For $m>H^{1/4}$ the exact multiplier $b_{H-m,j-i}/b_{H,j}$
when $m\le H$ is at most $H+1$, since $j$ is a mode at
$p=j/H$. Every retained derivative in (9) costs a fixed power
of $1+m$, also when extending the sums to $m>H$ to form the
derivatives of $F$. Thus (6) makes these tails rapid. The same
lower bound on $b_{H,j}$ and (5) allow the other leaf tests.
This proves $\|R_{2L}(x;H,j)\|\ll H^{-L}$ for every fixed $L$.

For fixed $k\ge1$, (10) gives by induction
$$
 M_{2k}=(-x(1-x))^k\frac{(2k)!}{2^k k! H^k}+O(H^{-k-1}),
 \qquad M_{2k+1}=O(H^{-k-1}).
$$
Indeed the leading even term multiplies the preceding even
one by $-(2k-1)x(1-x)/H$. Both inputs to the next odd term
are $O(H^{-k})$ before division by $H-2k$.
Using the bound for $R_{2L+2}$ now gives (2).

## 4. Keeping one bias throughout a clock

Take independent Bernoulli bits of bias $p$. Let $S_d(h)$ be
the sum, over all $d$-subsets of the first $h$ positions, of
the products of their centered bits. It is a martingale since
every new term contains the next centered bit. Different subsets
are orthogonal, so its second moment at $K$ is $\binom Kd(pq)^d$.

Stop when the sum of costs $1+aB_v$ first reaches or exceeds $K$.
This takes at most $K$ trials. The second moment there is at most
the final second moment by conditional Jensen, applied on each
stopping event. On an exact hit at $H$ with count $j$, of
probability $b_{H,j}$, the stopped value is $\binom Hd M_d(p;H,j)$
by symmetry. Cauchy–Schwarz and $V_K\le1$ give, for $1\le d\le K^{1/4}$,
$$
 \sum_K b_{H,j}|M_d(p;H,j)|
 \le \frac{\sqrt{\binom Kd(pq)^d}}{\binom{\lceil K/2\rceil}d}
 \le (C_0\sqrt{d/K})^d.
$$
The last bound follows by using $\binom Kd\le K^d/d!$ and
$\binom{\lceil K/2\rceil}d\ge(K/3)^d/d!$ for large $K$.

For $m\le K^{1/4}$, (8) now bounds the weighted cost of the
$d$th term in (9) by
$$
 u(p)\binom md C_I^d(C_0\sqrt{d/K})^d
      \le u(p)(C_1 m/\sqrt K)^d
$$
using $\binom md\le(em/d)^d$. Beginning at $d=D$ this sums to
$O(u(p)m^D K^{-D/2})$. Use (6) as in §3. When $m>K^{1/4}$ the
weighted exact multiplier summed on the clock over $H\ge m$
is $V_{K-m-ai}\le1$. The finitely many retained derivatives
still cost polynomial factors, including the terms with $m>H$.
By (6) this tail is rapid, and (5) handles the leaf errors.
Thus, for every fixed $D\ge1$,
$$
       \sum_K b_{H,j}\|R_D(p;H,j)\|\ll K^{-D/2}.                    \tag{11}
$$
The bounds also hold for absolute values at a specified root.
The [next step](sharpness.md) uses (11) at $D=d+1$.
