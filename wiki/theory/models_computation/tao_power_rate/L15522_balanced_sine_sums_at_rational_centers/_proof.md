---
name: theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_proof
desc: |
  Center each word at a signed numerator. Retain the last
  binary digits as a test of its endpoint. Clear the initial
  powers of three before using the harmonic limit. Compare
  the two dyadic multiplicities through consecutive starts.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_index|L15522]].
The main input is the harmonic limit with a periodic test in
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (4)]].
We first give a finite reduction whose error is uniform in
the number of final binary digits.

## 1. Signed numerators

For every positive odd offset $d$ the first $m$ parities of
a signed integer depend only on its residue modulo $2^m$.
Indeed adding $2^m$ changes the site after $j\le m$ steps by
$2^{m-j}3^{J_j^d}$, by induction. In particular the two lifts
of a residue have opposite next parities. Starting with
$m=0$, this proves the bijection between residues and words.
For a word $v$ of length $m$ with $r$ ones, composition gives
$$
                2^m T_d^m x=3^r x+d C_v .
$$
Thus its residue is $-3^{-r}d C_v\bmod2^m$. In particular
$a_w$ is the residue in the statement and is nonzero since
the zero start has no odd departures.

Put $d=3^h q$, $m=n-i$, $p_n=2^{-n}\binom nk$.
For each balanced word choose the lift $s$ of $a_w$ for which
$$
              x=ds-a2^m,\qquad -dQ/2<x\le dQ/2.
$$
Changing the lift by $Q$ shifts $x$ by $dQ$, giving uniqueness.
If $x=0$, then $2^m\mid s$ since $d$ is odd. Its first $m$
parities would all be zero, leaving at most $i<k$ ones.
Hence the sine has no pole. Throughout the first $m$ steps,
$$
       T_d^j x=dT^j s-a2^{m-j}3^{J_j(s)}
                 \qquad(0\le j\le m).
$$
This follows by induction since the parities agree for $j<m$.

At prefix count $J_m^d(x)=k-\ell$ with $0\le\ell\le i$,
$3^h$ divides $T_d^m x$ by the affine identity, as $k-\ell>h$.
Writing $y=T_d^m x/3^h$ gives
$$
                     y=qT^m s-a3^{k-h-\ell}.
$$
Conversely, for any $x$ with this prefix count, the first
test in $B_\ell(y)$ is equivalent to
$x\equiv-a2^m\bmod q$. Indeed
$2^m3^h y\equiv3^{k-\ell}x\bmod q$ and both two and three
are invertible modulo $q$. Keep the initial condition
$x\equiv-a2^m\bmod3^h$ separately. Together the two
congruences make $s=(x+a2^m)/d$ integral. The second test
in $B_\ell$ now requires exactly $\ell$ odd departures in the
remaining $i$ steps. This recovers the balanced word.

The distance from $t_w-\alpha$ to an integer is $|x|/(dQ)$.
The function $\pi/|\sin\pi t|-1/|t|$ is bounded on
$0<|t|\le1/2$, by the expansion at zero. There are $Qp_n$
words, so replacing the kernel by $dQ/|x|$ costs $O(1/n)$
in $H_n$. Changing the half-open interval to $0<|x|\le Q$
costs $O_d(1)$ in harmonic mass because at most one $\ell$
is possible for each $x$. Since $np_n\asymp\sqrt n$, we get
$$
 \begin{aligned}
 H_n(\alpha)
 &=\frac{d}{np_n}\sum_{\ell=0}^i
   \sum_{\substack{0<|x|\le Q\\x\equiv-a2^m\bmod3^h}}
    \frac{[J_m^d(x)=k-\ell]}{|x|}
            B_\ell(T_d^m x/3^h)\\
 &\quad+O_d(n^{-1/2}).
 \end{aligned}                                                    \tag{5}
$$
Only evaluate $B_\ell$ when the count holds. Formula (5)
holds uniformly for $i+h<k$.

Each $B_\ell$ is periodic modulo $q2^i$. Its mean is
$p_i(\ell)/q$, with $p_i(\ell)=2^{-i}\binom i\ell$.
Indeed the allowed class modulo $q$ gives every argument
of $J_i$ modulo $2^i$ exactly once per period. The first test
forces $y$ coprime to $q$. Since the greatest common divisor
with $q$ is preserved by $T_q$, only the cycles specified in
the statement contribute. If $h=0$ and $i$ is fixed, apply
L15521 (4) directly to (5) with $N=m$, $K=k-\ell$, $X=Q$.
The means sum to $1/q$, proving (1) in this case.

## 2. Removing the initial powers of three

Keep $i,h,q$ fixed and suppose $h\ge1$.
Put $L=\lceil4\log_2 n\rceil$. Ignore starts with fewer
than $h$ odd departures in their first $L$ steps. Their
harmonic cost before normalization is
$$
           O_h\left(1+L+n2^{-L}\sum_{r<h}\binom Lr\right)
                        =o(\sqrt n).
$$
Use the full harmonic sum up to $2^L$. On each larger
octave either sign runs through whole periods modulo $2^L$.

For every prefix $v$ ending with the $h$-th odd departure
at step $t\le L$ (steps counted from one), the affine identity
and the residue formula give the exact parametrization
$$
              x=2^t y-q C_v,\qquad T_d^t x=3^h y,
                         \qquad y\in\mathbb Z .
$$
The condition on $x$ modulo $3^h$ fixes one class of $y$
modulo $3^h$. Since $T_d(3^h y)=3^h T_q(y)$, the remaining
test is
$$
      [J_p^q(y)=k-\ell-h]B_\ell(T_q^p y),\qquad p=m-t.
$$
It vanishes at $y=0$ since $k-\ell-h>0$.

Replace $1/|x|$ by $2^{-t}/|y|$ and use $0<|y|\le Q/2^t$.
The error per prefix is $O_{q,h}(1)$ since $q C_v/2^t$
is bounded in terms of $q,h$. In a fixed interval around
zero only boundedly many integers occur and each original
nonzero denominator is at least one. Farther out the weight
change is $O_{q,h}(2^{-t}/|y|^2)$, and the endpoints move
by bounded distances.

We can now drop the residue condition on $y$ at the price
of a factor $3^{-h}$ and another $O_{q,h}(1)$ error per
prefix in harmonic mass. To see this, take a subinterval
of the octave $2^{b-1}<|y|\le2^b$ and split it into classes
$y=r+qz$. Choose integers $c,e$ with $qc=r+2^p e$ and
$z+c>0$ throughout the class. This is possible by increasing
$c$ by multiples of $2^p$. By
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322 (a)]],
$$
 T_q^p y=qT^p(z+c)-3^{J_p(z+c)}e,\qquad
 J_p^q(y)=J_p(z+c).
$$
The remaining test therefore uses only the endpoint and count
of the positive start $z+c$. Its initial congruence selects
one class of $z+c$ modulo $3^h$ because $3\nmid q$.

If the class in the subinterval has $D\ge2^{b/2}$ terms,
apply [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
with step one, modulus $3^h$, power two, and time parameter
$c=1/2$ in that estimate. Indeed $b\le n-t$ and for large
$n$ one has $p\ge b/2\ge(\log_2 D)/2$. The fixed modulus
meets its size requirement for large $b$. The unweighted
error on replacing the class indicator by $3^{-h}$ is
$O_{q,h}(2^b(1+b)^{-2})$ after summing over $r$. Shorter
subintervals of the progression satisfy the same estimate
by size, and bounded $b$ can be absorbed into the constant.
Partial summation gives a summable bound over the octaves.
This proves the replacement on both signs, including the
bounded contribution from $|y|=1$.

There are $O_h(L^h)$ possible prefixes, so all these errors
sum to $o(\sqrt n)$ for fixed $i,h,q$. Apply L15521 (4)
with
$$
                  N=m-t,\qquad K=k-\ell-h,\qquad X=Q/2^t .
$$
The shifts are $O_{i,h}(\log n)$, so the error is uniform.
Each prefix retains weight $2^{-t}$. Their sum is
$1-2^{-L}\sum_{r<h}\binom Lr=1-o(1)$ by the first occurrence
of the $h$-th one in fair words. Thus $d\,3^{-h}=q$ is the
remaining multiplier. Summing the means and the cycle terms
as in the case $h=0$ proves (1).

## 3. Phases, the origin, and one seventh

The tests are fixed once $3^k\bmod q2^i$ is fixed, since
$3^{h+\ell}$ is invertible there. Every cycle coefficient
in (1) is positive by L15521. Thus a phase has positive
excess over $\ln3$ exactly when at least one test passes
on a cycle.

For $q=1$ the minimum bound in L15521 forces the unique
balanced cycle $(1,2)$. Negative integers stay negative,
so its mass equals $d_1$. When $i=0$ the test is identically
one. Hence all centers with denominator a power of three,
including one as denominator, have limit $\ln3+\lambda d_1$.
If some positive start misses one, the set of all starts
missing one is invariant. It has positive density on the
positive integers by
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710 (c)]]
at $q=1$. This proves (2).

The origin can also be checked by reflection.
On $0<t<1$ the difference of $\pi/|\sin\pi t|$ and
$1/t+1/(1-t)$ is bounded. As $w$ varies, the two lifts
$a_w$ and $a_w-Q$ exhaust the positive and negative
representatives of the balanced row through absolute
value $Q$. The missing endpoints $\pm Q$ have count zero.
Thus the two terms give exactly the two normalized rows
in L15521 (5) at $b=1$. Their sum has the limit in (2).

For $q=7$, a minimum is odd, at most seven, and coprime
to three and seven. The possibilities are one and five.
Direct iteration gives
$$
             1\longmapsto 5\longmapsto11\longmapsto20
                   \longmapsto10\longmapsto5 .
$$
The cycle has two odd sites and four distinct residues
$5,4,6,3$. For $k=0,1,\ldots,5$ the residues of $-3^k$
are $6,4,5,1,3,2$. The test at $1/7$ selects no site in
classes three and five, and one site in all other classes.
This gives the two limits on the card.

## 4. The two multiplicities

At fixed count $\ell$ a word with
$C_w+3^\ell y\equiv v\bmod2^i$ must come from the
residue $y-3^{-\ell}v$. Conversely its word works if the
count is $\ell$. Thus
$$
             M_{i,y}(v)=\sum_{\ell=0}^i
                    [J_i(y-3^{-\ell}v)=\ell].
$$
Use any lift of each argument. Taking $v=-a3^k$ gives
exactly the terms $B_\ell(y)$ for $h=0$, $q=1$. Averaging
over the two cycle sites proves (3). Each of the $2^i$
words has one label, so both multiplicities have mean one.

For $y=1,2$ apply
[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]]
to residue labels with shifts $r_\ell=3^\ell y$.
They satisfy $|r_\ell|\le2\cdot3^\ell$ and
$r_\ell\equiv r_j\bmod3^j$ for $j\le\ell$.
For $Z_y=M_{i,y}(V)/\sqrt i$ this gives
$$
 \sqrt i\,\mathbb E[Z_y^p\,\mathbf1_{\{Z_y>0\}}]
           \longrightarrow \frac{2\Gamma(1+p/2)}{\sqrt\pi}
                       \qquad(p>-2),
$$
where powers at zero are omitted. It also gives the
conditional law with density $2x e^{-x^2}$.

For each $\ell$ separately change variables to the uniform
residue $U=1-3^{-\ell}V$. Summing the resulting expectations
with a common uniform $U$ gives
$$
 \begin{aligned}
 \mathbb E|M_{i,1}(V)-M_{i,2}(V)|
 &\le\sum_{\ell=0}^i
       \mathbb E\big|[J_i(U)=\ell]-[J_i(U+1)=\ell]\big|\\
 &=2\Pr(J_i(U)\ne J_i(U+1))=O(i^{-1/2}).
 \end{aligned}
$$
Indeed the mismatch requires no meeting at equal site and
count by date $i$. Use positive lifts and
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311 (1)]]
for $a=0$, $I=1$ in the fair experiment.

Put $Z=M_i(V)/\sqrt i$. For any Lipschitz test supported
in a compact subset of $(0,\infty)$, extended by zero,
the difference of its expectations at $Z$ and $Z_1$ times
$\sqrt i$ tends to zero by the displayed estimate. This
transfers the limit on such tests. For every $r>-2$,
$$
   Z^r\mathbf1_{\{Z>0\}}
            \le \max(1,2^{-r})\sum_{y=1,2}
                              Z_y^r\mathbf1_{\{Z_y>0\}}.
$$
For $r\ge0$ use $Z\le\max_y Z_y$, and for $r<0$ use
$Z\ge Z_y/2$ for a positive constituent. Given $p>-2$,
choose $-2<r<p<s$. In the measure scaled by $\sqrt i$ the
$p$ moment below $\delta$ is $O(\delta^{p-r})$ on the positive
axis and that above $R$ is $O(R^{p-s})$. Truncating to compact
intervals and then removing both cutoffs gives the same
moment limit for $Z$. At $p=0$ this gives the probability
in (4). Dividing by the scaled positive mass gives the
conditional law and the stated finite moments. For $p\le-2$
the integral against $2x e^{-x^2}\,dx$ diverges at zero.
Truncating away from zero and taking the distributional
limit proves divergence of the conditional moments as well.
