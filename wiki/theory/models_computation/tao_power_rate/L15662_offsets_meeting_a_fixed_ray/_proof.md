---
name: theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_proof
desc: |
  Exclude misses by comparing the leading powers exactly.
  Convert first visits into count shifts and compare the lifted
  fraction with the available room in the run of the center.
tags: []
sources: []
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_index|the statement]].

Write $J_t(x)$ for the number of odd departures before $t$.
Throughout we can discard $j<B^2$ at a cost of $O(B^2/H)$ in
probability. In the remaining range $j>p$ for large $H$.

## Literal endpoints and counts

Put $m=j+t$ and $k=J_{2m}(s)$. The first $2m$ parities
are unchanged by adding a multiple of $2^{2m}$ to $s$.
Induction through these steps gives
$$
 T^{2m}(4^m3^c n+s)=3^{k+c}n+T^{2m}s.                         \tag{5}
$$
Each odd step multiplies by at most four before division
by two. Thus $1\le T^{2m}s\le4^{k-m}s$ and
$$
 k\ge m-\tfrac12\log_2 s,\qquad
 T^{2m}s/3^k\le s\,4^{-m}(4/3)^k\le s(4/9)^m.
$$
For any positive $y$,
$T^B y=2^{-B}3^{J_B(y)}y+E$ with $0\le E\le(3/2)^B$.
This follows by iterating the error bound $E'\le(3E+1)/2$
from zero.

Write $y=3^e n+z$ for the input to the last $B$ steps in
(1). The two choices have $(e,z)=(m+c,0)$ and
$(e,z)=(k+c,T^{2m}s)$. Both have $e\ge B^2-O(B)$ since
$\log_2 S=O(B)$ and $p=O(\sqrt B)$. Relative to
$2^{-B}3^{e+J_B(y)}n$ the error is at most
$s(4/9)^m+3^{B-e}=o(1)$ uniformly. Distinct integer powers
of three differ by a factor of at least three. Thus equal
endpoints force equality of $e+J_B(y)$, for every offset
in this range once $H$ is large.

If $s$ misses one, every odd departure site is at least
three and the multiplier before division by two is at most
$10/3$. At $t=c=0$ this forces
$$
 J_{2j}(s)-j\ge(2j-\log_2 s)/\log_2(10/3)-j>B
$$
for all large $H$ since $j\ge B^2$. The final $B$ steps
cannot close that gap. Only visitors can contribute, so
$Z\le S^{-1}\sum_{s\le S} f(s)=d+o(1)$ by L14132,
uniformly for $j\ge B^2$.

## How far a visitor shifts the exponent

Let $\tau$ be the first date at one for $s\le S$, infinite
on misses. Put $u=\log_2 S\sim\alpha B$. For a uniform
visitor, L14131 gives
$$
 \frac{\tau-u/\gamma}{(\theta/(2\gamma))\sqrt{u/\gamma}}
       \Longrightarrow N(0,1).
$$
Hence visitors with $\tau>B^2$ number $o(S)$. For all other
visitors $2m\ge\tau$ throughout (1). The cycle $1,2$ gives
$$
 k=m+h_s,\qquad h_s=J_\tau(s)-\lfloor\tau/2\rfloor,\qquad
 T^{2m}s=c_s\in\{1,2\},
$$
with $c_s$ independent of $m$. Indeed after $\tau$ there
are $\lceil(2m-\tau)/2\rceil$ further odd departures.

Put $P=\prod(1+1/(3T^i s))$ over odd departures before
$\tau$. These sites are distinct since repetition would
preclude a first visit at $\tau$. Thus
$\log_2 P\ll\sum_{i=1}^{\tau}1/i\ll\log(2+\tau)$.
Multiplying the steps gives $2^\tau=s3^{J_\tau(s)}P$,
so
$$
 \theta h_s=\gamma\tau-\log_2 s-\log_2 P+O(1).
$$
As $d>0$, $u-\log_2 s$ is bounded in probability among
visitors, by counting $s\le2^{-D}S$ for large $D$. It
follows that the finite measures
$$
 \nu_H=\frac1S\sum_{\substack{1\le s\le S\\\tau\le B^2}}
                  \delta_{h_s/\sqrt B}
 \quad\Longrightarrow\quad d\,N(0,\alpha/(4\gamma)).           \tag{6}
$$
The limiting distribution function is continuous, so the
errors for intervals are uniform, including endpoint choices.
Indeed use a finite grid of small limiting masses with
two small tails and bound each endpoint between grid points.

## Comparing the two windows

Use the distances $U_H,V_H$ in L15661 at $M=B$. Fix $C>0$.
For a retained visitor with $|h_s|\le C\sqrt B$, the two
inputs to the last $B$ steps are
$$
             3^{j+t+c}n,\qquad 3^{j+t+c+h_s}n+c_s.
$$
By the first step of the proof the test is precisely agreement
in site and adjusted count. Compare it with agreement of
all unshifted powers with exponents from $j-l$ to $j+r'$,
where
$$
 l=p+(-h_s)_+,\qquad r'=q+r+(h_s)_+,\qquad x_+=\max(x,0).
$$
Both lists contain $3^j n$. Their intersection as events
is therefore agreement of their union. All three lists have
range $l+r'$ and all shifts are $O_C(\sqrt B)$ for the
given parameter sequence. L15661 (1) gives the same
probability up to $o(1)$ for both events and their
intersection, uniformly over these visitors. Their symmetric
difference has probability $o(1)$.

The second event says $U_H\sqrt B\ge l,V_H\sqrt B\ge r'$
except for $O_C(\sqrt B)$ positions near the ends of $I$.
Put $a_H=p/\sqrt B$, $b_H=(q+r)/\sqrt B$. Average the
symmetric difference bound over $s$, then let $C\to\infty$
using (6) for the tails. This gives
$$
 \mathbb E_j\left| Z-
 \mathbf1_{\{U_H\ge a_H,\ V_H\ge b_H\}}\,
 \nu_H([a_H-U_H,V_H-b_H])\right|\longrightarrow0 .             \tag{7}
$$
The two separate inequalities outside the interval test
are necessary even if the interval is nonempty.

Replace $\nu_H$ by its limit in (7) using uniformity for
intervals. L15661 (3) gives the same limiting pair $U,V$
for the whole list. Its density
$4(u'+v')e^{-(u'+v')^2}/\sqrt\pi$ on the quadrant gives
zero mass to each boundary $U=a$ or $V=b$. Thus the
displayed expression converges jointly in law to (2)
by continuity off the finitely many boundaries and the
vanishing mean errors.

## Consequences

At $a=b=0$, boundedness gives convergence of the mean.
Conditioning on an independent $X=\sigma_\alpha G$ with
$G$ standard normal, the resulting mean is
$d\,\mathbb E\operatorname{erfc}(|X|)$ by the joint tail.
With $G'$ an independent standard normal this is
$d\Pr(|G'|\ge\sqrt2\,\sigma_\alpha |G|)$. The uniform
angle of $(G,G')$ gives (3).

At $(U,V)=(a+w,b+w)$ the expression in (2) varies
continuously from zero to $d$ as $w$ increases from zero
to infinity, approaching $d$ in the limit. Every point with
$w>0$ has positive density. For a finite list, a common
small positive pair makes all values close to zero and a
common large pair makes all close to $d$. Choose the pairs
off the finitely many boundaries. Open neighborhoods then
give the asserted lower fractions by joint convergence.
The deterministic upper bound and nonnegativity give the
extrema after the restriction.

Take $r=1$, $p=q=\lfloor A\sqrt B\rfloor$. For the positive
fraction of positions with all $Z>d-\epsilon$ and $j\ge B^2$,
every successful offset visits one. All its lifted starts
have label $f(3^j n)$ since $f(Tx)=f(x)$, including at one.
Exactly one of $n,3n$ has the opposite label. This choice
works throughout (4). L15660 gives the stated pair from
the least miss.
