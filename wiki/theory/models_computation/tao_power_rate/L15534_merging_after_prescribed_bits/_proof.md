---
name: theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_proof
desc: |
  Remove the prescribed bits and merge a larger affine family.
  A binomial point mass sets the final count. The most displaced
  track gives an upper bound without any site test.
tags: []
sources: []
created: 2026-12-26T11:33:59Z
updated: 2026-12-26T11:33:59Z
---

# theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_proof

***

For [[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534]] use the
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|lower bound in L13804 (2)]]
on fair bits. All constants below are absolute.

## 1. Removing the first bits

Changing $x$ by $2^s v$ leaves the first $s$ parities of
$z=3^a x+b$ unchanged and adds
$$
               2^{s-i}3^{a+J_i(z)}v
$$
to $T^i z$ for $0\le i\le s$. Indeed the difference is even
before the last step, giving the formula by induction. In
particular, equality of sites with equal adjusted counts
persists under changes of lift. It also persists under further
iteration. On one track each fresh bit toggles its next parity,
so the count on any $m$ fresh bits has distribution
$$
              p_m(h)=2^{-m}\binom mh .
$$
This applies conditionally on any fixed preceding bits. The
tracks need not be independent.

Take the representative $0\le r<2^j$ and write $x=r+2^j v$.
For the prefix calculation only, extend the same branches of
$T$ to all integers, since $3^a r+b$ may be nonpositive. Then
$$
 T^j z=3^i v+I,\qquad
 i=a+J_j(3^a r+b),\qquad I=T^j(3^a r+b).
$$
We have $0\le i\le j+u$. The inequality
$|T w|+1\le (3/2)(|w|+1)$ gives
$$
 |I|+1\le (3/2)^j(3^u 2^j+2^u+1)\le 3^{j+u+1}.
$$
These are members of the family in L13804 at width
$U=2(j+u+1)$. In that result the added count is $i$, exactly
the count already accumulated here including $a$. We use
large positive lifts of $v$.

## 2. A merger followed by an exact count

Take $\delta>0$ sufficiently small and $\ell$ sufficiently
large so that $U$ is in the range of L13804 at time $\ell$.
Thus the probability of the merger at $t=j+\ell$ is at least
$$
          P_0=\exp\big(-C_0(1+(j+u)^2/\ell)\big).
$$
Put $m=J_t(x)$. Under the whole prescribed class,
$m-J_j(x)$ has law $p_\ell$. For a sufficiently large
absolute $A$, the event
$$
               |2m-t|>A(j+u+\sqrt\ell)
$$
has probability at most $P_0/2$. Indeed $|2J_j(x)-j|\le j$
and the two tails of a sum of $\ell$ fair signs beyond
distance $v$ have total probability at most
$2\exp(-v^2/(2\ell))$. This follows by the exponential
moment bound $\cosh s\le\exp(s^2/2)$ and optimization in $s$.
We retain probability at least $P_0/2$ of merging within the
count bound.

For $h/m'\in[1/4,3/4]$, Stirling's formula gives
$$
 \frac{c_1}{\sqrt{m'}} e^{-C_1(2h-m')^2/m'}
 \le p_{m'}(h)\le
 \frac{C_1}{\sqrt{m'}} e^{-c_1(2h-m')^2/m'} .                 \tag{1}
$$
In fact, writing $v=h/m'$, the rate
$v\ln(2v)+(1-v)\ln(2(1-v))$ vanishes to second order at
$1/2$ with second derivative $1/(v(1-v))$ bounded above
and below on this interval.

On every retained prefix the final $\ell$ bits must add
$k-m$ odd departures to the common path. Since
$$
       |2(k-m)-\ell|=|d-(2m-t)|\le |d|+A(j+u+\sqrt\ell),
$$
the required count lies in $[\ell/4,3\ell/4]$ after reducing
$\delta$ and increasing the threshold for $\ell$. Its
conditional probability by (1) is at least
$$
        c_2\ell^{-1/2}\exp(-C_2((j+u)^2+d^2)/\ell).
$$
Multiplication by $P_0/2$ gives the lower bound on $P$.

## 3. One track bounds all the others

Fix any track and let $i=a+J_j(z)$. Requiring just
$a+J_N(z)=k$ has probability $p_{2\ell}(k-i)$. Here
$$
          2(k-i)-2\ell=d+j-2i .
$$
Its absolute value is at most $|d|+j+2u\le 3\delta\ell$.
Use (1) for the track maximizing this absolute value.
This gives the upper bound even when the sites need never
agree.

If $r=0$, the starts $x$ and $3^u x-1$ begin with $j$
even and $j$ odd departures respectively. For the second
start, an odd step multiplies the site plus one by $3/2$.
Thus the two adjusted counts at $j$ are $0$ and $j+u$.
When $j\le u+1$, the shifts $|b|\le2^u$ cover all classes
modulo $2^j$. For any $r$ we can then choose shifts giving
residues $0$ at $a=0$ and $-1$ at $a=u$. Whenever both
extremes occur,
$$
     B=\max(|d+j|,|d-j-2u|)=j+u+|d-u|\ge\max(j+u,|d|).
$$
This proves the stated comparison of exponents.
