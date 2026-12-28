---
name: theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/_proof
desc: |
  A bounded product correction leaves only constantly many
  dates per minimum and odd count. For each record count
  the extreme ranks on disjoint classes of low bits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/_index|L16139]].
Put $\theta=\log_2 3$, $\gamma=1-\theta/2$, and let $E$
be the set of eligible starts. Probabilities below are
uniform on $E$ unless specified otherwise.

## 1. A small set of records

For any $\eta>0$ there are constants $K,M$ such that
for all sufficiently large $b$, with probability above
$1-\eta$ we have on both rows $y=x,x+1$
$$
      v(y)\le K,\qquad
      |j(y)-b/(2\gamma)|\le M\sqrt b .                       \tag{2}
$$
This is the minimum assertion of L16116 (2) with $X=2^b$.
Its conditioning is on unequal site-count pairs at
$r=\lfloor b/8\rfloor$. Its count center differs from
$b/(2\gamma)$ by less than one and its scale $\sqrt N$
is comparable to $\sqrt b$.

We recall the bounded correction in
`paper/parts/front_matter/conventions_and_engines.tex`,
“A reciprocal bound for distinct sites”. On any finite
shortcut segment of distinct sites the sum of their
reciprocals is $O(1)$. Indeed in the octave
$[2^l,2^{l+1})$ for integral $l\ge1$, set aside sites
with fewer than $l$ steps left in the segment, at most
$l$ such sites. Among the others, those with at most
$3l/5$ odd departures in the next $l$ steps have distinct
images at that lag, each at most $3\cdot3^{3l/5}$.
This follows on expanding the affine formula, since for
$k=J_l(w)$
$$
              2^l T^l w\le3^k(w+2^l-1).
$$

Every parity word of length $l$ occurs once in the
octave. Adding $2^a$ keeps the first $a$ bits and
changes the site after $a$ steps by an odd integer,
so each word extends in both ways. Hence the number
of sites with larger count is at most
$$
 \sum_{k=0}^l\binom lk(3/2)^{k-3l/5}
          =\big((5/2)(2/3)^{3/5}\big)^l.
$$
This base and $3^{3/5}$ are strictly below two. Divide
by $2^l$, sum over $l$, and include one separately.

The sites through the first minimum are distinct. Any
repeat would allow an earlier visit by omitting the loop.
With $(v,s,j)=(v(y),s(y),j(y))$ the exact product gives
$$
 s-\theta j
 =\log_2(y/v)+\sum_{\substack{0\le a<s\\T^a y\ {\rm odd}}}
                   \log_2(1+1/(3T^a y)).
$$
The sum is bounded by the reciprocal estimate. Thus on
(2), $s-\theta j=b+O_K(1)$, including $y=2^{b+1}$.
In particular $s=b/\gamma+O_{K,M}(\sqrt b)<5b$ for
large $b$ since $3^5<2^8$.

There are $O(K)$ choices of $v$, $O_M(\sqrt b)$ choices
of $j$ and then only $O_K(1)$ choices of $s$. Therefore
the set $\mathcal H$ of ordered pairs of triples obeying
(2) that occur on $E$ has size at most $C_\eta b$.
Agreement of two such triples gives the same date, site
and accumulated count, hence equality of all later
records by determinism. This argument requires no test
deciding when the first global minimum has occurred.

## 2. Counting partners

Partition $E$ by low $t$ bits. For any nonempty part $U$
the common value of $N_t$ on it is $|U|$. The partitions
are nested. For a record $h\in\mathcal H$ put
$U_h=\{x\in U:H(x)=h\}$.

First keep those parts with $|U_h|<\delta|U|/b$ for which
no strict ancestor in the sequence of partitions has
already passed this test. Equivalently take the first
failure of the size bound along each branch, including
the root if appropriate. These parts are disjoint for
fixed $h$. The number of starts with record $h$ seeing
any failure is at most $\delta |E|/b$. Summing over
$\mathcal H$ costs probability at most $C_\eta\delta$.
Since $|U_h|=1+K_+(t)+K_-(t)$ at such a start, this is
the first bound of (1) on the good records.

For the second bound take instead the parts where the
rule stops on starts with record $h$. These too are
disjoint for that record, since the decision uses only
$h$ and the bits so far. In $U_h$ the quantities
$1+K_+(t),1+K_-(t)$ are the ranks from the two ends.
At most $2\delta |U|/b$ starts have a rank below
$\delta|U|/b$. Sum first over
the disjoint parts for $h$ and then over $h$. The total
probability cost is at most $2C_\eta\delta$. This
argument permits a different partition for each record.

For the third bound let $p_t$ be the probability of
$Z_t(x)\ne Z_t(x+1)$ on the **whole** octave.
For $0\le t\le r$ this is an event of the low $t$ bits
alone. Both parity words are fixed by those bits and,
if the counts agree, the slopes in the remaining
quotient are equal, so the site difference is fixed.
For $t\ge1$ use L14135 with initial count gap zero
and shift one to get $p_t\asymp(1+t)^{-1/2}$ through
$r$ by periodicity. We have $p_0=1$ and $|E|=2^b p_r$.
Agreement persists, so for $u<r$ at most $2^u p_u$
low prefixes of length $u$ meet $E$. For each fixed
$h$ and such prefix, the two end ranks eliminate at
most $2\delta 2^{b-u}\sqrt{(1+u)/b}/b$ starts. The
conditional loss summed over the good records is at most
$$
        2 C_\eta\delta\,\frac{p_u}{p_r}
                 \sqrt{\frac{1+u}b}\ll C_\eta\delta .
$$
Choose $\eta<\epsilon/2$ and then $\delta$ small enough
for the three losses together. For $t\ge r$ every lift
of an eligible prefix is eligible, giving $N_t=2^{b-t}$.
When $2^{b-t}/b\to\infty$, taking $\tau=t$ and removing
the one in the second bound gives the assertion for
prescribed lengths.

## 3. Disjoint pairs

Partition $E$ by the record, stopped length and low
bits through that length. In each part with both first
dates at most $5b$, pair consecutive members, leaving at
most one unpaired. These parts are exactly the sets
$U_h$ for the stops, now allowing every record with
the date bound. By (1) and $2^{b-\tau}/b\to\infty$ in
probability, for every fixed $D$ the probability of a
part of size below $D$ or of a date above $5b$ tends
to zero. Indeed first apply (1) with arbitrary fixed
$\epsilon$, then use the growth assumption for its
$\delta$, and let $\epsilon$ decrease. The missed
fraction in remaining parts is at most $1/D$. Let
$D$ increase to conclude.
