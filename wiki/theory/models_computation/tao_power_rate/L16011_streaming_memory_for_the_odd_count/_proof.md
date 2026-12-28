---
name: theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_proof
desc: |
  A shared suffix turns squared count differences into
  Hamming distances. This forces the reader to remember
  most of a site residue. Trimming atypical counts gives
  the matching reader.
tags: []
sources: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_proof

***

For [[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_index|L16011]]
we derive the record bound and the comparison of two
continuations directly. Use binary logarithms and write
$\theta=\log 3$, $a=\theta/2$, $b=a/(1+a)$.

## 1. Information at a cut

Write the uniform input as $r=v+2^\ell w$, where $v,w$
are independent uniform words of lengths $\ell,s=n-\ell$.
Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ and count
odd departures by $J_i$. Set $j=J_\ell(v)$, $y=T^\ell v$.
Then
$$
 T^\ell r=3^j w+y,\qquad
 J_n(r)=j+J_s(3^j w+y),\qquad 0\le y<3^j.             \tag{1}
$$
Indeed the difference after $i$ steps is
$2^{\ell-i}3^{J_i(v)}w$ by induction, even until the cut.
For the range, an integer below $2M$ maps below $M$
on an even step and below $3M$ on an odd step. Start
with $v<2^\ell$ and iterate. The difference formula
at each earlier cut shows that the next input bit
toggles the next departure bit with all earlier bits
fixed. Thus the departure word permutes the words
of its length, so its bits are independent fair bits.

Put $Y=y\bmod 2^s$. We show, uniformly in the cut,
$$
 H(Y\mid j)=\min(a\ell,s)+o(n).                        \tag{2}
$$
The range in (1) gives $H(y\mid j)\le\theta\mathbb E j
=a\ell$. To bound this entropy below, write
$T^i v=3^{J_i(v)}2^{-i}v+B_i$. Starting at zero,
$B_i$ changes to $(3^d B_i+d)/2$ on departure bit $d$.
This bit is independent of $B_i$, a function of earlier
departures. Hence $B_i\ge0$ and $\mathbb E B_\ell=\ell/4$.

Take the event $G$ where $|j-\ell/2|\le n^{2/3}$ and
$B_\ell\le n^3$. Its complement has probability
$O(n^{-1/3})$ by the variance $\ell/4$ of $j$ and
Markov's inequality. At fixed $(j,y)$ on $G$, all
possible $v$ lie in an interval of length $n^3 2^\ell
3^{-j}$. Each pair therefore has mass on $G$ at most
$$
 2^{-\ell}+n^3 3^{-j}\le 2^{-a\ell+O(n^{2/3}+\log(n+1))}.
$$
Conditioning on $G$ divides this bound by $\Pr(G)$.
Entropy is at least minus the log of the largest atom.
Conditioning on the event indicator and keeping only
the contribution from $G$ gives $H(j,y)\ge a\ell-o(n)$.
Subtract $H(j)\le\log(n+1)$. Given $j,Y$, there are at
most $\lceil 3^j/2^s\rceil$ choices for $y$. The entropy
lost is at most
$$
 1+\mathbb E(\theta j-s)_+
 \le 1+(a\ell-s)_++\theta\sqrt{\ell}/2
$$
by the variance bound. This proves (2), since $Y$ also
costs at most $s$ bits.

## 2. Comparing continuations

Include all independent randomization in $C$ and set
$A=(S_\ell,j,C)$. Draw two independent prefixes from
the conditional law given $A$. Append the same uniform
$w$ to both, independently of everything drawn so far.
Each completed sample has its original law because the
cut state sees only the prefix and coins. Both outputs
are the same function of $A,w$.

Let $P,P'$ be the last $s$ departure bits of these
samples, $D$ their Hamming distance and $X,X'$ the
two total counts. Then
$$
 \mathbb E D=\mathbb E(X-X')^2
 =2\mathbb E\operatorname{Var}(X\mid A,w)\le2e_n.        \tag{3}
$$
Indeed, fix the two prefixes and coins. After exposing
$i<s$ bits of $w$, the next bit toggles both next
departures by (1) at cut $\ell+i$. Their difference
is either identically zero or equally likely to be
$1$ and $-1$. It has conditional mean zero, so its
product with each earlier difference has mean zero.
The squared differences sum to $D$, and the counts
agree up to the cut. This gives the first equality.
The second follows by conditional independence given
$A,w$. The conditional mean minimizes squared loss,
giving the inequality even for a reader ignoring $j$.

At fixed $A,w$ the map from $Y$ to $P$ is translation
modulo $2^s$ followed by the departure permutation.
Since $w$ is fresh and the copies are conditionally
independent, for $s>0$ we have
$$
 \begin{aligned}
 H(Y\mid A)&=H(P\mid P',A,w)\\
 &\le H(P\oplus P')\le s h_2(\mathbb E D/s).
 \end{aligned}                                          \tag{4}
$$
Here bitwise exclusive or recovers $P$ given $P'$,
and the last step sums bit entropies and uses concavity.
For each bit its conditional disagreement probability
is $2p(1-p)\le1/2$ given $A,w$, with $p$ its conditional
chance of being one. Thus $\mathbb E D/s\le1/2$.

Independence of $C$ from the input gives
$$
 H(S_\ell\mid C)\ge I(Y;S_\ell\mid j,C)
 =H(Y\mid j)-H(Y\mid A).
$$
For $e_n=o(n)$, (4) costs $o(n)$ uniformly. Indeed
for $s<\epsilon n$ use $s$ itself, including zero.
Otherwise (3) makes the argument of $h_2$ uniformly
small for fixed $\epsilon>0$. Now let $\epsilon$
decrease to zero. This proves the profile by (2).

At $\ell=\lfloor n/(1+a)\rfloor$ we have
$s=bn+O(1)$ and $a\ell=bn+O(1)$. If peak space is
at most $Rn+o(n)$ with $0\le R<b$, then
$h_2(\mathbb E D/s)\ge 1-R/b-o(1)$. Invert on the
increasing half, using continuity also at the endpoints,
and apply (3) to obtain the stated error bound.

## 3. A reader attaining the profile

Store $(j,Y)$, starting with $(0,0)$. When $s>0$ and
bit $d$ arrives, form $z=(Y+3^j d)\bmod 2^s$. Use
$$
 j'=j+(z\bmod 2),\qquad Y'=Tz\bmod 2^{s-1}.
$$
By (1) the extended prefix reaches $y+3^j d$ at date
$\ell$. Reduction preserves parity and applying $T$
loses at most one bit of congruence, proving the update.
At the last cut the residue is zero and $j$ gives the
answer.

Enter one absorbing failure state with output zero if
$|j-\ell/2|>n^{2/3}$ at any cut. At each positive cut
the probability of this deviation for the true count
is at most $2\exp(-2n^{4/3}/\ell)$. Indeed the centered
exponential moment at real $t$ is
$\cosh(t/2)^\ell\le\exp(\ell t^2/8)$ by the power series.
Apply Markov's inequality at $t=\pm4n^{2/3}/\ell$.
A union bound gives failure probability at most
$2n\exp(-2n^{1/3})=o(1/n)$, hence loss $o(n)$ even
charging $n^2$ on failure.

At each cut there are at most
$1+(\ell+1)2^{\min(s,a\ell+\theta n^{2/3})}$ states
by (1). This gives the required uniform upper bound
on space, hence also on entropy. The profile attains
height $bn+O(1)$ on the integer grid. Summing gives
$bn^2/2+o(n^2)$ by the area of the triangle of base
$n$ and height $bn$, since rounding costs $O(n)$ and
the uniform errors sum to $o(n^2)$.
