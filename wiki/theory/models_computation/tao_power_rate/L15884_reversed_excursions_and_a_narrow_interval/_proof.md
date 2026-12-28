---
name: theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/_proof
desc: |
  Reverse the walk, count completions, and use the first m
  trits to recover an odd start. Compare a short fair offset
  with the infinite law one duration at a time. A bounded
  start in the resulting sum detects a repeated lap.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/_index|L15884]]. The proof uses the real
density of L13786, the product estimate of L13889, and
the initial range of L14485.

## 1. Counting completions

Reversing the word makes all interior partial sums strictly
positive, since the total is zero. Until the mark $H$ we
therefore require strict positivity. On (1) the height
$2m-H$ exceeds $r$ by an absolute multiple of $m$, so
every following word of $r$ bits is allowed. At date
$l=H+r$ the height $j$ is comparable to $m$.

For any particular such prefix the probability of seeing
it under the excursion law is
$$
 \frac{\dfrac{j}{p-l}\binom{p-l}{(p-l-j)/2}}
      {\dfrac{1}{p/2}\binom{p-2}{p/2-1}}
                  \asymp m\,2^{-H-r}.                         \tag{4}
$$
Indeed the completion from $j$ must first hit zero at its
last step. Remove that step and reflect paths hitting zero
before reaching one. With $v=p-l$, $a=(v-j)/2$, the count
is $\binom{v-1}a-\binom{v-1}{a-1}=(j/v)\binom va$.
Taking $j=1$, $v=p-1$ after the initial up step gives the
denominator. The parity is automatic and $j^2/(p-l)$ is
bounded since $p\ge m^2$ and $l<2m$. Stirling's formula
gives (4) with absolute constants. It is enough, up to
these constants, to average the $r$ bits with their fair
law and give the prefix through $H$ weight $m2^{-H}$.

## 2. The odd integer at the mark

Write $Y_0=\sum_{j\le m}3^{j-1}2^{-H_j}$ and $W=3^m2^{-H}$.
With $Y'_r$ formed by the same offset rule on the following
$r$ bits alone, we have $Y=Y_0+WY'_r$. In particular
$Y\equiv Y_0\bmod 3^m$. If (2) holds then
$z=\lfloor Y\rfloor$ is positive, since $Y_0$ is a unit
modulo three. The congruence makes
$$
              x=\frac{2^H z-2^H Y_0}{3^m}
$$
an integer. It is odd because only the term at $H_m=H$
in $2^HY_0$ is odd. The real test is exactly
$$
                         x<Y'_r\le x+\omega/W.                \tag{5}
$$
Uniformly on (1), $\omega\le\omega/W\le
2^{1-3m/16384}$ for large $m$. Since $Y'_r\ge0$, an
odd integer satisfying (5) is positive.

In chronological order the marked prefix is an $H$-step
word with affine map $v\mapsto Wv+Y_0$ obtained by composing
the indicated branches. Every length $H$ word is realized
on a unique residue modulo $2^H$. Indeed adding $2^i$
preserves the first $i$ bits and adds the odd integer
$3^k$ at date $i$ if those bits have $k$ ones, toggling the next bit. This proves the assertion
by induction. Integrality of $Wx+Y_0$ specifies exactly one
residue too, since $3^m$ is odd, so it is the same one.
Thus $T^H x=z$. The chronological word starts and ends
with an odd departure. Strict positivity in reverse says
precisely that its final excess is strictly bigger than all
earlier excesses, including zero.

Let $I_m$ be the positive odd $x$ whose $m$th odd departure
is at date $H-1$ for an $H$ satisfying (1) and whose excess
sets that strict record at $H$. For each such $x$ the
prefix and $W=W(x)$ are determined. Conversely (5) for
this prefix gives (2) with integer part $z=T^H x$, since
$\omega<1$ for large $m$. Distinct integers for a fixed
prefix give disjoint events. Hence (4) yields
$$
 A_{m,p}\asymp
   \sum_{x\in I_m}\frac{W(x)}{\omega}
            \Pr_{\rm fair}(x<Y'_r\le x+\omega/W(x)).           \tag{6}
$$
For a prescribed $z$ restrict the sum to $T^H x=z$.

## 3. Comparing the real intervals

Continue the same fair bits indefinitely to form $Y'$.
The successive gaps to ones have masses $2^{-g}$ at positive
$g$, independently. By [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]] the density at $u>0$
is comparable to $(1+u)^{-2}$, so $\mathbb E\sqrt{Y'}<\infty$.
If the $r$ bits have $k$ ones, the remainder $Y'-Y'_r$
is $3^k2^{-r}$ times an independent copy of $Y'$. Thus
$$
 \mathbb E\sqrt{Y'-Y'_r}
   =\left(\frac{1+\sqrt3}{2\sqrt2}\right)^r\mathbb E\sqrt{Y'}
   \ll 2^{-m/200}.
$$
The base squared is less than $15/16$ and
$4\cdot15^{25}<16^{25}$. By Markov's inequality the cost
of $Y'-Y'_r>\omega/2$ is $O(2^{-m/200}\omega^{-1/2})$.

At each fixed $H$ set $d=\omega/W$. Outside that exception
the event $Y'\in(x+\omega/2,x+d]$ implies (5), which in
turn implies $Y'\in(x,x+d+\omega/2]$. Both families of
intervals are disjoint over odd $x$ for large $m$, with
lengths comparable to $d$. Each probability for $Y'$ is
therefore comparable to $d/x^2$. Use the same fair bits
for all $x$ at this duration and take unions before charging
the exception. There are $O(m)$ durations, and $W/\omega$
is at most $1/\omega$. The total normalized error is
$O(m2^{-m/200}\omega^{-3/2})$. For some absolute
$c_1,c_2,c_3>0$ it follows that
$$
 c_1\sum_{x\in I_m}x^{-2}-2^{-c_3m}
 \le A_{m,p}\le
 c_2\sum_{x\in I_m}x^{-2}+2^{-c_3m}.                           \tag{7}
$$
The same estimates apply under the restriction on $z$.

## 4. Distinct departures and repeated laps

For $x\in I_m$ multiplication of step ratios gives
$$
 T^H x=Wx\prod_{\substack{0\le i<H\\T^i x\ {\rm odd}}}
                      \left(1+\frac1{3T^i x}\right).
$$
If all departures are distinct, apply
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] before the first visit to one. From there
the only further odd factor possible is $4/3$. The product
is less than $(29/20)(4/3)<2$, so
$x>1/(2W)\ge 2^{(\log m)^2}/2$. If there is a repeated
departure, the last segment contains a full lap. On the
cycle of one this gives zero excess over the last two
steps, contradicting the strict record. With no extra cycle,
the upper bound in (7) is therefore a tail of the asserted
order plus an exponentially small error.

Conversely let $C$ be extra with least period $P$ and $K$
odd sites. Multiplying ratios on the lap gives
$$
 0<\frac{P-\theta K}{K}
   =\frac1K\sum_{u\in C,\ u\ {\rm odd}}\log(1+1/(3u))
   \le\log(1+1/(3\cdot 2^{40}))<1/16384
$$
by [[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|the initial range of L14485]]. In particular the net
excess $2K-P$ is positive. Extend the excess walk along
the cycle in both directions. The running maximum over
the past is finite and gains $2K-P$ per lap. Each increase
comes immediately after a record site as defined on the card.

Read backwards from $z=Tw$ for such a site $w$, starting
with the departure from $w$. Every nonempty reversed
prefix has positive excess. Stop at the $m$th odd departure.
The resulting start $x$ lies on $C$, with $T^H x=z$ and
$H=(P/K)m+O_C(1)$ by periodicity. The strict bounds on
$P/K-\theta$ place $H$ in (1) for all large $m$. Thus (7)
with this fixed $z$ contains at least $(\max C)^{-2}$ in
the sum. The unrestricted sum is at most $\sum_{x\ge1}x^{-2}$,
which proves (3).
