---
name: theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_proof
desc: |
  Compare the family to its extreme pair, then complete shorter binary periods.
tags: []
sources: []
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_index|the statement]].

## Fair low bits

First use distinct $3^{a_i}z+b_i$ with integral $0\le a_i\le k$,
$0\le b_i\le2^{2k}$, $k=O(\sqrt B)$, and $2\le N\le2^k$
polynomially bounded in $B$. A singleton always agrees.
Take $z$ with uniform low bits to any required depth and
observe the rows at date $m\sim B$. At date
$t$ write $C_i=a_i+J_t$ and let $W_t$ be their range.
A site has form $2^{-t}3^{C_i}z+E_i$ with $E_i\ge0$.
The error starts at $b_i$ and updates to $(3^u E_i+u)/2$
for parity $u$. Increasing $z$ by $2^t$ preserves the first $t$
parities and increases the site by $3^{C_i}$ by induction.
Thus equality of site and count depends only on the prefix
and persists. Each next parity is marginally fair given
the prefix, by odd slope in the unread quotient.

Write $Q_t$ for the number of classes minus one and $S_t$
for the sum of $\sqrt{E_i}$ over one representative per class.
From [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|L15456 proof (1)–(3)]],
with $D=W_0$, $\ell=\lim_s\mathbb E W_s$, for $t\gg k$
with large enough constant and $a\ge1$,
$$
 \begin{aligned}
 \mathbb E W_t&\le\ell\le D+O(\sqrt{k\ln(2N)}),\\
 \mathbb E(Q_t+S_t\mathbf1_{Q_t>0})&\ll\ell/\sqrt t,\\
 \mathbb E_t Q_{t+a}&\ll
 (Q_t+W_t+S_t\mathbf1_{Q_t>0})/\sqrt a.
 \end{aligned}
$$
The last expectation conditions on the prefix. Only the
first moments are needed. The small-width relative survival
asymptotic is unnecessary.

Choose distinct rows of extreme initial counts, breaking
ties arbitrarily. Their signed high minus low gap $G_t$
has mean $D$. At $t=m-\lceil B^{3/4}\rceil$ let $A$
denote agreement of this pair in both entries. Since
$G_t=0$ on $A$ and $W_t\ge G_t$ everywhere,
$\mathbb E[\mathbf1_A W_t]\le\ell-D$. Multiply the last
conditional bound by $\mathbf1_A$ and take expectations to get
$$
 \Pr(A,Q_m>0)\ll
 \frac{\sqrt{k\ln(2N)}+\ell/\sqrt t}{\sqrt{m-t}}=o(1).
$$
At either $t$ or $m$ the pair agrees with probability
$\operatorname{erfc}(D/\sqrt B)+o(1)$ by L14135. Indeed
the lower row has uniform low bits by odd slope, and the
other equals $3^D$ times it plus $I=b_+-3^D b_-$ with
$\ln(2+|I|)=O(k)$. Positive representatives can be chosen
arbitrarily far out. Pass to subsequences where $D/\sqrt B$
converges to obtain uniformity. Pair agreement at $m$ is
necessary for full agreement. The estimate on $A$ gives
the matching lower bound.

## Sampling exponents

Discard $j<B^2$, costing $O(B^2/H)$. Write $h_*=\min h_i$,
$v=3^{j+h_*}n$, $e_i=h_i-h_*$. Under uniform residues
modulo $2^M$ in either class $w=n,3n\bmod8$, take
$v=w+8z$ with $1\le w<8$. We can take positive representatives
for $z$, since changes by multiples of $2^{M-3}$ preserve the
agreement test. After three steps each row is
$$
 3^{a_i}z+T^3(3^{e_i}w+c_i),\qquad
 a_i=e_i+J_3(3^{e_i}w+c_i).
$$
The adjusted count is $a_i+h_*$. The range changes by at
most three. After removing duplicates there are $O_C(\sqrt B)$
rows and one can take $k=O_C(\sqrt B)$ since the constants
are at most $2^{O_C(1+\sqrt B)}$. Apply the fair result
to the remaining $M-3$ bits. This also works with
$M_0=M-\lceil\sqrt B\rceil$ replacing $M$.

Modulo $2^s$, $s\ge3$, the powers have period $2^{s-2}$
since $3^{2^r}-1$ has valuation $r+2$ for $r\ge1$ by
successive squaring. Multiplication by $n$ therefore covers
every residue in the two classes exactly once each period,
since the powers alternate between those classes, whose
total size is $2^{s-2}$. At $M_0$ completion
costs $O(2^{M_0}/H)=o(B^{-1/2})$. At $M$ the sampled law
has bounded density against the uniform law on both classes
since $2^M\le H$. The probability of new agreement between
these dates is $o(1)$ under the uniform law by persistence
and the two limits, hence also in the sample. Here the projection
from $M$ to $M_0$ takes uniform residues to uniform residues
in the same two classes. This proves (1).

## Runs

For $v,3v$ take the two pairs
$(J_3(w),T^3 w),(1+J_3(3w),T^3(3w))$. In increasing count
order, write them as $(a,x),(b,y)$. The gap $b-a$ and
intercept $y-3^{b-a}x$ give (2), reversing the original
order at $w=7$. L14558 (c)
gives uniform failure probability
$(2L(d_w,q_w)+o(1))/\sqrt{\pi B}$ in each class at either
date. Thus the preceding transfer now costs $o(B^{-1/2})$.
Average the two classes equally. Count one run plus the
failed internal edges to get (2).

For (3) take all shifts from $-\lceil x\sqrt B\rceil$
to $\lceil y\sqrt B\rceil$ in (1) with zero offsets.
Boundary losses are $O_{x,y}(\sqrt B/H)$. The stated tail
is obtained by integrating $4(u+v)e^{-(u+v)^2}/\sqrt\pi$
on $u\ge x,v\ge y$, giving a continuous probability law.
