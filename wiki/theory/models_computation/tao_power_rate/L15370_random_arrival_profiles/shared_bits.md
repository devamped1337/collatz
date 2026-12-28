---
name: theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/shared_bits
desc: |
  A block of the low intercept digits produces a positive lower
  bound for the variance of the fraction arriving by the central
  date. At a large fixed slope exponent a short block suffices.
tags: []
sources: []
created: 2026-12-26T09:40:41Z
updated: 2026-12-26T09:40:41Z
---

# theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/shared_bits

***

We prove part (c) of
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_index|L15370]].
We use its notation and take
$$
 C=2^{200},\qquad K=CD,\qquad
 \lambda=2^{-30},\qquad s=\lambda K.
$$
The intercept $c$ is unrestricted. We show that even its first
$s$ bits give a test correlated with $F_{1,c}(0)$. This proof
uses neither the finite-place Subspace Theorem nor a limit for
several coalescing paths.

## 1. The conditional probability

Write $F=F_{1,c}(0)$, $j_v=J_D(v)$, $y_v=T^D v$ and
$I_c=[V-2^D c/q,2V-2^D c/q)\cap\mathbb Z$. This interval
contains $V$ integers and lies in $[V/2,2V]$. Here $c_0$
denotes just the low $s$ bits. Put $R'=2^{K-s}V$ and
$$
 c=c_0+2^s t,\qquad 0\le c_0<2^s,\qquad 0\le t<R'/8.
$$
The integers $c_0,t$ are independent and uniform. We first
retain only indices $v\in[V/2,2V]$ with $H_1(v)\le D$. Write
$G$ for this set, $m_v(c_0)=\Pr_t(v\in I_c)$, and
$$
 Y_v=3^{j_v}c_0+y_v,\qquad
 j_v'=j_v+J_s(Y_v),\qquad w_v=n+K-s+\theta j_v'.
$$
As in the first lift of
[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_proof|L15361, equations (1) and (3)]],
the first $D$ steps copy $v$. The next $s$ copy $Y_v$.
In particular
$$
 T^{D+s} x=3^{j_v'}(2^{K-s}v+t)+T^sY_v .
$$
There is no hit before this date since $x\ge 2^{D+K}V$ on
the sample. For $v\in G$ we have $y_v\in\{1,2\}$, and
$T^sY_v/3^{j'_v}=O(1)$ by the affine formula. In fact, for
every positive integer $z$,
$$
 T^s z/3^{J_s(z)}\le z/2^s+1/3
$$
on summing the additions after division by the total power of
three.

For fixed $v,c_0$, the condition $v\in I_c$ restricts
$2^{K-s}v+t$ to one interval inside $[R'/2,5R']$. Use the
elementary comparison in
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof|L15360, section 2]].
It applies since $\log R'\ge 2^{27}(D+s)$, and all log
lengths are $O_C(n)$. With $\sigma=\theta/(2\sqrt\gamma)$
put
$$
 P(j)=\Phi\left(\frac{-\theta(j-(D+s)/2)}
                 {\sigma\sqrt{n+K-s+\theta j}}\right).
$$
For each $v\in G$, the probability over $t$ of membership and
a hit by $L/\gamma$ is
$$
 m_v(c_0)\rho P(j_v')+o(1),                                  \tag{1}
$$
uniformly. Indeed the numerator of the standardized deadline
is $L-\gamma(D+s)-w_v$. The comparison holds on every interval
with absolute count error $o(R')$, even for a short interval.
It is uniform in the standardized deadline by a fixed grid,
monotonicity, continuity of $\Phi$ and the comparison for
eventual hits to bound the upper tail.

The indices omitted from $G$ contribute $o(1)$ to the mean of
$F$. By
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
there are $o(V)$ with $D<H_1(v)<\infty$. On a miss,
$\theta(j_v-D/2)\ge n$ for large $n$ by L15361 proof (6).
Apply the same elementary comparison at date $D$, now averaging
over the full $c$. The offset satisfies
$y_v/3^{j_v}\le v/2^D+1/3$. The standardized residual deadline
is at most $-n/(\sigma\sqrt{n+K+\theta D})$, which tends to
minus infinity. Dropping the sample restriction for this
nonnegative bound is harmless.

## 2. One common count

Set
$$
 Y_*=3^{D/2}c_0+1,\qquad i_*=J_s(Y_*),\qquad j_*=D/2+i_*.
$$
For $v\in G$ compare $Y_v$ and $Y_*$. With
$h_v=|j_v-D/2|$, one input equals $3^{h_v}$ times the other
plus an integer $I$ with $|I|\le 3(1+3^{h_v})$. In this
ordering the other input is uniform modulo $2^s$. Thus
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
applies to the test for agreement of the endpoints and
adjusted counts. Indeed changing the smaller-slope input by
a multiple of $2^s$ leaves both parity words unchanged. If
the adjusted counts agree, the endpoints move by the same
amount. The agreement test is consequently a test on residues,
so it has the same law on a consecutive block. If the two
forms are identical there is no error. Success gives
$j_v'=j_*$.

The mass of $G$ divided by $V$ tends to $3\rho/2$. For
uniform $v\in G$, L14131 and L15361 proof (5) give
$$
 \frac{h_v}{\sqrt s}\ \Longrightarrow\
 \frac{|Z|}{8\sqrt{\gamma\lambda C}},
 \qquad Z\ \text{standard normal}.
$$
For $h=H_1(v)\le D$ the sites before $h$ are distinct. Thus
$h-\theta J_h(v)=\log v+O(\log(h+1))=n+O(\log n)$ by (4)
in the proof of L15361. From time $h$ the departures alternate,
so $j_v=J_h(v)+(D-h)/2+O(1)$. This gives
$\theta(j_v-D/2)=\gamma h-n+O(\log n)$ throughout $G$.
The error-function limit in L14135 is uniform on compact
sets of the scaled gap here, by taking subsequences, since
the normalized intercept is bounded. Truncate that gap and
then let the truncation grow. Using
$\operatorname{erf}(u)\le 2u$ for $u\ge0$ and
$\mathbb E|Z|\le1$, we obtain
$$
 \limsup_{n\to\infty}
 \frac1V\sum_{v\in G}\Pr_{c_0}(j_v'\ne j_*)
 \le \frac{3\rho}{8\sqrt{\gamma\lambda C}}.                   \tag{2}
$$
In (1) replacing $P(j_v')$ by $P(j_*)$ therefore costs at
most $\rho$ times (2) in limiting mean absolute error after
summing and dividing by $V$. The factor $\rho$ matters here
since no numerical lower bound for $\rho$ is used.

For every $c$, the number of $v$ in $I_c\cap G$ divided by
$V$ tends uniformly to $\rho$, by the same ordinary visit law
at the endpoints. Averaging in $t$ and applying (1) gives
$$
 \begin{aligned}
 &\limsup_{n\to\infty}
 \mathbb E_{c_0}
 \big|\mathbb E_t F-\rho^2P(j_*)\big|\\
 &\hspace{15mm}\le \frac{3\rho^2}{8\sqrt{\gamma\lambda C}}
 <2^{-80}\rho^2 .
 \end{aligned}                                                 \tag{3}
$$
Here $\gamma>1/5$ and $\lambda C=2^{170}$.

## 3. A binary test

The count $i_*$ is fair binomial with $s$ trials by the
parity bijection. Write $Z_s=(2i_*-s)/\sqrt s$. Then
$$
 (Z_s,P(j_*))\ \Longrightarrow\ (Z,\Phi(-a_0 Z)),\qquad
 a_0^2=\frac{\gamma\lambda C}
              {(1-\gamma\lambda)C+\theta/2+1/16}.
$$
The test $Q=\operatorname{sign}(-Z_s)$, with sign zero at a
tie, has mean zero and second moment at most one. For two
independent standard normals, rotational symmetry gives
$$
 \lim_{n\to\infty}\mathbb E[Q P(j_*)]
 =\mathbb E[\operatorname{sign}(-Z)\Phi(-a_0 Z)]
 =\frac{\arctan(a_0)}{\pi}.
$$
The last expectation is the probability in two opposite
sectors, each of angle $\arctan(a_0)$, after subtracting
$1/2$ inside the expectation.

Since $1/5<\gamma<1/4$, we have $a_0<1/4$ and
$a_0^2>\lambda/(5(1+1/C))>16\lambda/81$.
Integrating $1/(1+t^2)$ gives $\arctan(a_0)\ge16a_0/17$.
Using $\pi<22/7$ and (3) yields
$$
 \liminf_{n\to\infty}\mathbb E[Q F]
 \ge \rho^2\left(\frac{16}{17}\frac{4}{9}\frac{7}{22}
                  2^{-15}-2^{-80}\right)>2^{-18}\rho^2.
$$
Finally $\operatorname{Var}(F)\ge(\mathbb E[Q F])^2$ by
Cauchy-Schwarz. This proves (c).
