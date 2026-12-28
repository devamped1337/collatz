---
name: theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence
desc: |
  Prove both uniform estimates on conditional phase losses
  by rational interval bounds and polynomial coefficients.
  Test the correction lists on short blocks.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence

[[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_index|..]]

[[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/main.py|main.py]]: ...

***

The finite part of the proof is the following inequality
for the test classes in
[[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_proof|§2]].
For either entering bit and every real parameter in
the allowed interval or square,
$$
           \sum_C \Pr(C)\big(1-Q_C^p\big)
                       \ge 1-2^{-p\mu G}.                   \tag{10}
$$
Both commands run the entire rational certificate for
(10), using Python and the shared tools package. Each
takes about three seconds. Quick mode reduces only the
separate examples.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/main.py --quick
~~~

## Interval enclosures

By conjugation take $y=|y_i|$. For $D=2^{a-2}$ consider
every branch $u=(y+j)/D$, $0\le j<D$, in both closed
zones $[\tau,y_*]$ and $[y_*,1/2]$. In a class of size
$s$ with offsets $a_i=N(A_i)$ compute
$$
 X=1-Q_C^2=\frac4{s^2}\sum_{i<j}\sin^2(\pi(a_i-a_j)u).
$$
On a closed interval for $u$, use for each difference
the minimum distance $t$ of its scaled interval to an
integer. This is zero if the interval crosses an integer,
and otherwise the smaller of the distances towards the
two neighboring integers. With $M=10^7$ put
$x=\lfloor 2\cdot3.14159\,tM\rfloor/M$. Since
$0\le x\le2\pi t\le\pi$, the degree-20 Taylor polynomial
for cosine at zero evaluated at $x$ bounds $\cos(2\pi t)$
from above by the alternating remainder. Subtract from
one, halve and round down to multiples of $1/M$, taking
the maximum with zero. This bounds the squared sine below.

With the resulting lower bound $X_0$ and $r=p/2$ use
$$
  1-Q_C^p\ge
  \sum_{h=1}^6 \frac{r\prod_{i=1}^{h-1}(i-r)}{h!} X_0^h .
$$
The binomial expansion has positive terms, also giving
the bound at one by continuity. Round this sum down
to a multiple of $1/M$.

For the constants use $\pi=16\arctan(1/5)-4\arctan(1/239)$
by the tangent addition law, taking alternating partial
sums of lengths six and seven for the first angle and
one and two for the second. This gives
$3.14159<\pi<22/7$. The first eight terms of
$2\sum_{j\ge0}3^{-2j-1}/(2j+1)$ with the next term
times $9/8$ bounding the tail give $.69<\ln2<.693148$.

## Probability parameters

Enumerate the strings in reading order, reversing for
the offsets. Ignore singleton classes of loss zero.
For I there are three remaining classes and the probability
of each is its size times $t^w(1-t)^{4-w}$ at weight $w$.
For II there are 19 per entering bit. Use both possible
following bits as separate cases, grouping internal
strings by weight and transition counts $c_{ij}$. The
probability of each class is its size times
$$
 x^{c_{01}}(1-x)^{c_{00}}y^{c_{10}}(1-y)^{c_{11}}
$$
in the notation of the transition matrix. Each variable
has degree at most six. Seven transitions with the same
starting bit would force all six internal bits.

Sum the lower bounds weighted by these probabilities.
For each variable split $[1/4,3/4]$ at the eighths.
To bound the polynomial from below on $[j/8,(j+1)/8]$,
substitute $(j+(j+1)z)/(8(1+z))$ for that variable
and multiply by $(1+z)^a$, with $a=4$ or $6$.
Divide the coefficient of $z^i$ by $\binom ai$.
Use the product of these operations for the square.
The minimum $m$ of the resulting rational coefficients
is a lower bound on the box, by reassembling the polynomial
at nonnegative $z$ and using continuity at the endpoint.

Accept a phase interval when, for both entering bits
where relevant and all boxes,
$$
           \sum_{h=1}^5 m^h/h > p\mu G\cdot .693148 .
$$
This implies (10) by the expansion of $-\ln(1-m)$.
For each zone and branch begin with 64 equal intervals
in I and eight in II. Bisect any failing interval to
depth at most five, failing the certificate if one
remains. The final interval counts in zone order are
256 and 256 in I, 145 and 129 in II. This covers the
continuous ranges, including endpoints.

## Finite code examples

For each of the eight repeated three-bit strings, truncate
to the prescribed block length. Test every nonzero
entering fraction of denominator 13, 31, 35, 65, 127,
257, 509 or 511, including unreduced fractions. Check
the parity of the recorded corrections, the endpoint
identities, the minimum recorded length before a terminal
omission and injectivity without an end symbol. There
are 1336 terminal omissions. Quick mode uses 31 and 127
with 144 omissions. These small examples illustrate
[[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/encoding|the encoding]].
The general bounds on the code and on the asymptotic
frequency sum are analytic.
