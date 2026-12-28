---
name: theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_proof
desc: |
  Two-word sums propagate backwards, allowing the full ratio
  27/8 or a shrinking gap below four. A signed weight on two
  alphabets gives the short stays and the resulting minimum
  and visit bounds.
tags: []
sources: []
created: 2026-12-26T08:05:02Z
updated: 2026-12-26T08:05:02Z
---

# theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_proof

***

Use the definitions and logarithm estimate of
[L15439](_index.md) and the
[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/records|record construction in L15438]].
In (1)–(8) take $q=1$, $t=0$, and the two-term record.
Logarithms are binary, $D=\lim\log(R/2)$, and
$H_2(z)=-z\log z-(1-z)\log(1-z)$.

A stay contains $L=\lfloor M^\sigma\rfloor$ consecutive odd
sites for some chosen $0<\sigma<1$. The construction gives
$J=M^{\sigma+o(1)}$ shifts $h$ with roots $x_h$ and binary
words indexed by the shifts. Since $L\le u\le K$, distinct
shifts give distinct words. Equal two-word sums give (7)
because an integral zero propagates backwards for two terms.
The same construction counts single words in (5) and gives
the separation (8). Below we bound $J$ using differences of
the words. The [finite checks](evidence/_index.md) cover
the constants and the layer counts in small dimensions.

## A two-word estimate

Here use the two-sum record. Put $s_2=l_0$ and $s_3=d_0$ in (4).
For $j=2,3$, the alphabet of size $j$ occurs at
$(s_j+o(1))\log M$ positions. At a single bit the alphabet is
binary. Each marked pair is one ternary position. Label the
symbols by distinct residues modulo $j$. A zero difference of
labels forces zero actual bit difference. Given a nonzero
difference of labels, at most $j$ actual differences are possible.
All word equalities used for decoding are over the integers.

For each active alphabet choose $0<\tau_j<(j-1)/j$ and put
$$
 \begin{aligned}
 Z_j&=\log j-H_2(\tau_j)-\tau_j\log(j-1),\\
 W_j&=\frac{\log j}{j}\left(
 j-1-(j-2)\tau_j-2\sqrt{(j-1)\tau_j(1-\tau_j)}
 \right).
 \end{aligned}
$$
An alphabet can instead be required to have zero difference,
with $Z_j=W_j=0$. Set
$$
 Z'=\sum_j s_jZ_j,\qquad W'=\sum_j s_jW_j,\qquad
 Q=\sum_j s_j\log j,\qquad F'=Q-Z'.
$$
If each nonzero difference determines its ordered pair of
distinct words, with distinct indices giving distinct words, then
$$
               \sigma\le\max\{F',(Q+W')/2\}.                      \tag{9}
$$

For the proof let $D$ range over the product of the label groups
and write $d_j(D)$ for the number of nonzero entries in the
$n_j$ positions of alphabet $j$. For fixed $\eta>0$ we construct
a signed weight $k$ with nonnegative Fourier coefficients,
$k(0)=1$, and
$$
 \sum_D k(D)\ge M^{Z'-o(1)},\qquad
 \sum_D k(D)_+\le M^{Z'+o(1)} .
$$
On its positive support the number of possible actual differences
for each $D$ is at most $M^{W'+\eta}$.

On an active group with $n=n_j$ use a Fourier sum with coefficient
$b_i/\sqrt{\binom ni(j-1)^i}$ on each character of support size
$i$. Use $b_i=\sin(\pi h/(m+1))$ for
$i=\lfloor\tau_j n\rfloor+h$, $1\le h\le m=\lfloor\sqrt n\rfloor$,
and zero elsewhere. Let $B$ be the product of these sums. It is
real by symmetry under negation. Use
$$
 k(D)=\left(1-\frac{\sum_{j\ {\rm active}}(\log j)d_j(D)}
                          {(W'+\eta)\log M}\right)
                 \frac{|B(D)|^2}{B(0)^2}
$$
on active groups, multiplied by the indicator of zero difference
on the others.

On Fourier coefficients, multiplication by $d_j$ acts by
$((j-1)nI-\mathcal A)/j$, with $\mathcal A$ summing over
neighbors obtained by changing one character coordinate. This
follows by summing all nonconstant characters on that coordinate.
At support size $i$ there are $i$ neighbors in the layer below,
$(j-1)(n-i)$ above, and $(j-2)i$ inside. Multiplying coefficients
by the square root of their layer size gives off-diagonal entries
of $\mathcal A$ equal to
$\sqrt{(j-1)i(n-i+1)}$ and $\sqrt{(j-1)(i+1)(n-i)}$.

Thus on the sine interval each coefficient of
$(\log j)d_j B$ is at most $(W_j+o(1))n$ times the corresponding
coefficient of $B$. Indeed $i/n\to\tau_j$ uniformly and the two
neighboring sine weights sum to $2\cos(\pi/(m+1))b_i$. Off
that interval the coefficient is nonpositive. As
$n_j=(s_j+o(1))\log M$, multiplication of $B$ by the parenthesis
in $k$ leaves every Fourier coefficient at least a fixed positive
fraction of its original value. Multiplying by $\overline B$
preserves nonnegative coefficients by convolution. So does the
indicator on the remaining groups.

The mean of $k$ on the active groups is at least a fixed positive
fraction of the mean of $|B|^2/B(0)^2$, by orthogonality. Its
positive part is at most that square ratio pointwise. In one
group the ratio has mean
$$
 \frac{\sum_i b_i^2}
      {(\sum_i b_i\sqrt{\binom ni(j-1)^i})^2}
      =2^{-n(H_2(\tau_j)+\tau_j\log(j-1))+o(n)}.
$$
Multiplying by the group sizes gives the two sum bounds since
the indicator groups contribute one. The positive support bound
follows from $\prod_{j\ {\rm active}} j^{d_j(D)}\le M^{W'+\eta}$.

Take two independent uniform indices. The signed expectation
$E$ of $k$ of their label difference is at least $M^{-F'-o(1)}$
by the constant Fourier coefficient, since every character
contributes a squared modulus times a nonnegative coefficient.
Also $|k|\le k(0)=1$. Discarding any bad pairs of probability
$o(E)$ and then taking the positive part retains mass at least
$(1-o(1))E$. If the actual differences of the remaining pairs
identify them, summing by label differences yields
$$
               (1-o(1))J^2 E\le M^{Z'+W'+\eta+o(1)} .
$$
For $\sigma>F'$ the diagonal alone costs $1/J=o(E)$. Letting
$\eta\downarrow0$ proves (9).

We will also use the same argument on a fraction $0<v<1$ of
the positions of each alphabet, rounding down. In this case
$E\ge M^{-v F'-o(1)}$. The untested positions allow three
differences per single bit and seven per paired position.
Thus if the bad pairs have probability $o(E)$ and all other
differences identify their pairs,
$$
 2\sigma\le v(Q+W')+(1-v)(s_2\log 3+s_3\log 7).                  \tag{10}
$$

## Applying the two-word estimate

For limiting $R=27/8$, take $\tau_2=0.055846$ and require
equality at the ternary positions. Both $F'$ and $Z'+W'$ are
less than $0.2512926$. For limiting $R=4$, use
$\tau_2=0.033588$ and $\tau_3=0.266667$. Both quantities are
less than $0.3116489$. Hence the maximum in (9) is strictly
below the corresponding stated exponent $A_2$ since
$Q+W'=F'+Z'+W'$.

Suppose that along a sequence of cycles there are stays of
length greater than $\max(M^{A_2},u^{0.99})$ in a block of
$u$ sites. Take $r=\lim\log_M u$, possibly infinite. For
$r\le1/3$ choose $\sigma=A_2$. The stay of this length fits
and its shifts are distinct modulo $u$. Since $\sigma+2r<1$,
(7) and (8) imply that two-word sums determine their unordered
pairs even with repetitions. Consequently a nonzero difference
determines its ordered pair. This contradicts (9).

For $r>1/3$ use $R=4-1/\log M$ in both cases, which can
only widen the band for large $M$. Its parameters
satisfy
$$
 Q<0.523,\quad
 s_2\log 3+s_3\log 7<0.906,\quad
 s_2\log 3+s_3\log 6<0.847.
$$
If $1/3<r\le0.45$, put $\sigma=0.989r$. Discard pairs at
root distance below $M^{\sigma+r-1+\xi}$ for fixed small
$\xi>0$. By (8) their fraction is at most
$M^{-\lambda+\xi+o(1)}$ for $\lambda=\min(\sigma,1-2r)$.
For every other pair $x,y$, a second representation
$x-y=x'-y'$ gives $x+y'=x'+y$. Compare at the root of $x$.
If $x'\ne x$ the product of the two opposite distances is
$\gg M^{\sigma+r-1+\xi}/u$, contradicting (7).
Then $y'=y$ by single-word injectivity.

For $v<\min(1,\lambda/0.312)$ sufficiently small $\xi$ makes
the discarded probability $o(E)$ in (10). Let $v$ tend to that
endpoint. We obtain
$$
 \sigma\le0.312v+0.453(1-v)
 \qquad\left(v=\min(1,\lambda/0.312)\right).
$$
If $\lambda\ge0.312$ this contradicts $\sigma>0.329$.
Otherwise $\lambda=1-2r$, and
$0.453-0.141(1-2r)/0.312<0.989r$ throughout the range,
as is seen at both ends by linearity.

If $0.45\le r\le0.56$, use $\sigma=0.425<0.99r$. Two
separated phase intervals give injective sums by (7) and (8),
since $\sigma+r<1$. With three single sums and six paired sums
this gives $2\sigma\le s_2\log 3+s_3\log 6<0.847$, impossible.
For $r\ge0.56$ take $\sigma=0.53<0.99r$ and apply (5).
This proves the two length bounds.

If a whole cycle fits, $K=u$ by the downcrossing at the
end of the record construction and
$K\le M^{A_2}$. The two products
$3.9794\cdot0.251293$ and $3.2087\cdot0.311649$ are below one.
For the visit bounds use $3.97\cdot0.251293<0.998$ and
$3.2\cdot0.311649<0.998$. As there are at most $j+1$ intervening
runs for $j$ visits above the band, each stated hypothesis
forces $j>u^{0.002}$ eventually.
