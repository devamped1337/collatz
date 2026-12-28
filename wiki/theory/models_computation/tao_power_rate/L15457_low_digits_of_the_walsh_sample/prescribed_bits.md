---
name: theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/prescribed_bits
desc: |
  Bound the cost of a prescribed bit by comparing the two affine
  children in the full metric group. A stopped second moment
  estimate gives an additive error also for sparse masks.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/prescribed_bits

***

This part of [[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_index|L15457]] uses [[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]] for the affine group,
and [the low-word comparison](_proof.md) with a carry in
the second word.

## 1. Predictably prescribed bits

Let $h\ge1$ be integral and write $L(h)=L(0,h)$. Start with
the input pair $x,x+h$. Expose the bits of $x$ from low to
high. Before the next bit one may decide from the past
whether to force its value. Use at most $k$ such steps.
Otherwise take a fresh fair bit. Write $\ell_s$ for the
affine distance of the two lifts after $s$ steps in their
unread common quotient, $d_s$ for the absolute difference
of their exponents. Then, also at any bounded stopping
time $\tau$,
$$
 \left|\sqrt{1+\mathbb E\ell_\tau}-\sqrt{1+L(h)}\right|\le Ck .
 \tag{1}
$$

To prove it, order the sites by exponent so their relation
is $A(z)=3^d z+I$, $d\ge0$, $I\in\mathbb Z$. With parities
$e$ for $z$ and $e'=(e+I)\bmod2$ for the other site the
new relation before reordering is
$$
 A_e(z)=3^{d+e'-e}z+\frac{3^{e'}I+e'-3^{d+e'-e}e}{2}.
$$
For $S(z)=3z$, $R_v(z)=z+v$ substitution gives
$$
 \begin{aligned}
 A_1&=R_{(1-3^d)/2} S A_0 S^{-1} &&(I\text{ even}),\\
 A_1&=R_{-(1+3^d)/6} S^{-1} A_0 S^{-1} &&(I\text{ odd}).
 \end{aligned}
$$
At $d=0$ in the odd case a denominator three can occur.
Inversion restores an integral relation in the right order.

Write $|A|$ for distance to the identity. Right invariance
gives $|A^{-1}|=|A|$ and $|AB|\le|A|+|B|$.
The two translations above have length $O(\sqrt{1+d})$ by
the integral distance bound (1) of [the main proof](_proof.md).
For the second first use $R_v=S^{-1}R_{3v}S$.
Solving the displayed relations in either direction gives
$$
 \big||A_1|-|A_0|\big|\ll\sqrt{1+d}.
$$
The branch lengths have mean $|A|$ by the fair one-step
relation of L14682, including the trivial identity case.
The next bit of $x$ selects these branches bijectively since
the lower lift has odd slope. Reordering simply inverts the
map. At a forced step the change in expected length is
$O(\sqrt{1+\mathbb E|A|})$ since $d\le|A|$ and by Jensen.
Consequently the change in the square root augmented by one
is bounded by an absolute constant. Between forced steps
bounded optional stopping preserves the expected length,
including up to the decision to intervene. Stop the process
at $\tau$, counting missing interventions as identity steps.
Summing the changes proves (1).

## 2. Relative precision after the lift

Fix $u\ge1$ and take the first $u$ bits by that rule, then
an independent uniform high word of $N-u$ bits. Put
$$
 D_*=u+\log_2(2+h)=o(N),\qquad
 A_*=(\sqrt{1+L(h)}+Ck)^2
$$
with $C$ sufficiently large. We have
$$
 \mathbb E d_u^2\ll A_*\sqrt u,\qquad
 \mathbb E\ell_u^2\ll A_*\sqrt{D_*}.
 \tag{2}
$$
For $k\le\sqrt u$, stop when the absolute gap reaches
$\lceil\sqrt u\rceil$ or at date $u$. The hit probability
is at most $A_*/\sqrt u$ by (1). After a hit, the signed
gap changes by at most $k$ forced unit increments in absolute
total and a martingale sum of conditional second moment at
most $u$. Indeed on every unforced date the two parity
marginals are fair. Thus the conditional final second moment
is $O(u)$. On no hit use $d_u^2\le\sqrt u\,d_u$ and (1).
For $k>\sqrt u$ the same bound follows from $O(k^2+u)$
without stopping. The two original low inputs are $v,v+h$
with $0\le v<2^u$. Even with a carry past the word, the
log size of the ordered intercept at $u$ is $O(D_*)$.
By the affine bound $\ell_u\le d_u+C'\sqrt{D_*}$.
On $\ell_u\ge2C'\sqrt{D_*}$ use $\ell_u^2\le4d_u^2$.
Else use $\ell_u^2\le2C'\sqrt{D_*}\ell_u$ and (1) to
finish (2).

Now fix the low word. Both starts have maximum atom
$2^{-N+u}$ and size $2^{N+o(N)}$. The two lifts after $u$
steps are affine maps as in Section 1 of
[the main proof](_proof.md) with intercepts $T^u v,T^u(v+h)$.
The possible omitted initial class members number at most
$2^{O(D_*)}$, exponentially negligible compared with
$2^{N-u}$. The same argument gives the joint conclusions
with coefficient $\mathbb E\operatorname{erf}(\ell_u
\sqrt{\gamma/N})$. Its relative comparison error averages
to $o(A_*/\sqrt N)$ by (1), and (2) bounds the error of
linearizing by $O(A_*\sqrt{D_*}/N)=o(A_*/\sqrt N)$.
Thus the coefficient is $c_N\mathbb E\ell_u$ up to
$o(A_*/\sqrt N)$. In particular when $k=o(\sqrt{L(h)})$
it is asymptotic to $c_N L(h)$ by (1) and $L(h)\ge1$.
There is no independence assumption on the forced positions
beyond predictability and the fresh unforced bits.

## 3. Flipping a set of positions

For nonempty $S\subset[0,u)$ of cardinality $k$, put
$$
 H=\left|\sum_{i\in S}\varepsilon_i2^i\right|,\quad
 M_S=\mathbb E L(H)
$$
with independent fair signs. The largest position ensures
$H\ne0$. Flipping $S$ changes a word by this signed sum,
with the signs fixed by its $k$ bits. Given those bits,
orient the pair in increasing order. The lower word is
uniform with the corresponding $k$ prescriptions, complementing
them if the original difference was negative. Its partner
is obtained by adding $H$ without a carry past the word.
Apply (1) with $h=H$ and bound the difference of the squares.
Averaging over the signs
gives by Jensen
$$
 \big|\mathbb E_v D_u(v,v\oplus S)-M_S\big|
       \ll k\sqrt{1+M_S}+k^2 ,
 \tag{3}
$$
where $v\oplus S$ denotes the flipped word. The bits above
$u$ are unchanged.

In particular for $k=o(\sqrt{M_S})$ the mean distance is
asymptotic to $M_S$. The error from Section 2 averages to
$o(M_S/\sqrt N)$ since $\mathbb E A_*\ll1+M_S+k^2$,
$M_S\ge1$ and $D_*\le2u+2$ uniformly. The normalized
squared difference under the flip equals twice the Walsh
probability of odd intersection, by Section 2 of the main
proof. This yields the stated equivalent. The sufficient
condition with $M_S$ follows from averaging (3) before
forming the ratio. It includes the case where $k=o(\min\sqrt{L(H)})$
with the minimum over all sign choices.
