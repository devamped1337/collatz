---
name: research/models_computation/prime_lifts
desc: |
  Reports on prime lifts of a hypothetical least miss.
  Many heights on the same quotient can give a prime
  at the missed offset while all the neighboring offsets
  still reach one.
tags: []
sources:
  - "P. Corvaja and U. Zannier (2005), rational Subspace Theorem on page 741"
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:33:27Z
---

# research/models_computation/prime_lifts

[[research/models_computation/_index|..]]

[[research/models_computation/prime_lifts/evidence/_index|evidence/]]: Test the translations representing earlier lifts and
the exact quadratic identity for two prime requirements.

[[research/models_computation/prime_lifts/many_primes|many_primes]]: Count prime successes for a common quotient, either
in a short window of heights or with disjoint paths
up to a logarithmic number of extra steps.

[[research/models_computation/prime_lifts/positive_proportion|positive_proportion]]: Select well-separated odd counts on a least miss.
Count a prime at one successful height and control
repetitions. Keep the visitor offsets through finite nesting.

[[research/models_computation/prime_lifts/separated_visits|separated_visits]]: Joint visit probabilities on integer rows with separated
powers of three. The same probabilities enter the upper
bound with two prime requirements.

[[research/models_computation/prime_lifts/sparse_words|sparse_words]]: The frequency estimate in the reported visit argument.
Small rational denominators have a small total reciprocal
weight even when many binary cells are sampled.

***

**If there is a least positive integer missing one, how much
of its local visit pattern can recur around a prime?** The
following reports give conditional lower bounds, including
many prime starts over the same integer.

## The pattern

Write $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers,
$J_k(x)$ for the number of odd departures before date $k$,
and $P(y)$ for the set of starts ever visiting $y$, including
at time zero.

Suppose $m$ is the least positive integer outside $P(1)$.
Then $m\equiv3\bmod4$, since otherwise its first or second
iterate is smaller. Set
$$
             v=\begin{cases}m&3\nmid m,\\ Tm&3\mid m.\end{cases}
$$
Then $v\le2m$ is odd, prime to three, and misses one.
Call a positive height $k$ **successful** for $n$ when
$$
 \begin{aligned}
                  2^k n+m&\in P(v),\\
                  2^k n+a&\in P(1)
                  &&(1\le a\le m+1,\ a\ne m).
 \end{aligned}                                                   \tag{1}
$$
The other offsets $a$ themselves reach one by minimality
and the halving at $m+1$. The lift requires a visit to
the **same integer** $v$, even if its orbit escapes.
A prime success additionally requires $2^k n+m$ prime.

Fix $m$ before taking integers $B\to\infty$. Put $X=2^B$
and use integer quotients $X<n\le2X$.

## Report 1. Positive proportion and finite depth

Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
and hypothesis (D) of
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]].
Specifically, for $Y\to\infty$, powers of two
$2\le Q\le Y^{8/100000}$, odd $b$, $Y/2\le z\le3Y$,
$Y^{1-1/200}/4\le h\le Y$, assume uniformly that
$$
          \sum_{\substack{z<j\le z+h\\j\equiv b\bmod Q}}
                \Lambda(j)=(1+o(1))h/\varphi(Q).
$$
Here $\Lambda$ is the von Mangoldt function and $\varphi$
Euler's totient.

For at least $\gg X/m^2$ distinct $n\in P(v)$ there are
$\gg B/m$ successful heights in $[\kappa B/2,\kappa B]$,
including a prime success, for an absolute $\kappa>0$.
Dropping $n\in P(v)$ gives $\gg X/m$ quotients.

More generally fix $r\ge1$. There are $\gg_r X/m^{r+1}$
starting values $n_0\in P(v)$ in the octave admitting
$$
       n_i=2^{k_i}n_{i-1}+m\in P(v)\qquad(1\le i\le r).
$$
Every $k_i$ is successful for $n_{i-1}$, and $n_r$ is
prime. The first $r-1$ heights can be fixed in advance for
the octave. Each counted $n_0$ has $\gg B/m$ successful
choices of $k_r$ including one with this prime property.
All heights are proportional to $B$, with proportionality
bounds allowed to depend on $r,m$.

The [[research/models_computation/prime_lifts/positive_proportion|argument]] uses the
[[research/models_computation/prime_lifts/separated_visits|joint law of visits]] under an upper
sieve for two prime requirements. Only one prime is required
in the lower bound.

## Report 2. Many prime successes

Keep the Subspace Theorem. For this report the prime input
is the smoothed primitive character estimate
[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_index|(P) of L15466]].
It bounds the total absolute error of smoothed von Mangoldt
sums over primitive conductors through $X^{10\beta}$ by
one hundredth of the interval length, allowing omission of
multiples of one prime at least five. Use exactly the scales
and test functions specified there. No use of (D) is needed.

There are $X^{1-o(1)}$ quotients $n\in P(v)$ each having
$\gg m^{-4}\ln B$ prime successes in the same window
of $\lfloor(\ln X)^{1/5}\rfloor$ consecutive heights,
beginning at $\lfloor a_0\ln X\rfloor$ for some $a_0>0$
depending on $m$.

Alternatively there are $X^{1-o(1)}$ quotients $n\in P(v)$
each with $\gg m^{-5}\ln B$ prime successes with these
additional properties, writing $p_k=2^k n+m$.

* With $K=\lfloor B^{3/4}\rfloor$ the heights lie in
  $[K/2,K]$. Both the heights and the counts $J_k(m)$
  have pairwise gaps at least $B^{3/5}$.
* The paths $p_k,Tp_k,\ldots,T^{k+\lfloor B/3\rfloor}p_k$
  have pairwise disjoint sets of sites, even at unequal dates.
  All visit $v$ later.
* The first entrances into $[1,X^{0.97}]$ have distinct sites
  and dates at pairwise distances at least $B^{3/5}/2$.

Without $n\in P(v)$ the respective counts improve to
$\gg m^{-2}\ln B$ and $\gg m^{-3}\ln B$, with the window
allowed to change. The constants in the prime success bounds
are absolute given (P). Different $n$ in the octave cannot
give the same prime, since $p_k-m=2^k n$ determines its
quotient in this octave.

The [[research/models_computation/prime_lifts/many_primes|argument]] uses the same integer
law of visits and the square weight of L15466.

## Standing

Both statements are reported results of an Astra working
text on lifted starts, conditional on its dynamical and
prime estimates. An Astra reader independent of the writer
and report author checked these implications under the
stated inputs. The report author read the two results and
their arguments in full, including the arguments for
separated visits and the sieve. The broader results of
that text were read in part.

The pages here give the arguments in this notation. In
Report 1 the author substitutes the joint class comparison
of L15402 for the source's prime comparison with large
slopes. It uses (D) at the precise parameters of L15402.
The integer calculation specializes to powers of three
and uses the manuscript's normal averages of rows. In
Report 2 the prime assumption is isolated as (P) instead
of using the source's proposed derivation from zero estimates.
The full chains of auxiliary results and the external prime
inputs have not been independently derived here. These are
research reports. No record is filed and they have no tier.

The [[research/models_computation/prime_lifts/evidence/_index|finite checks]] use examples of
the arithmetic identities. No least miss is available as
an example.

On 2026-12-26 the ledger, theory, research and library
Markdown pages were searched for prime lifts, prime starts,
prime ancestors, common quotients, prime first arrivals,
synchronized primes, Romanoff and Maynard. The fixed-target
density and binary merger results used here concern separate
parts of the test. The search found no matching count for
(1). No external literature search was made.

## What the reports do not give

Neither result puts a prime on the original forward orbit of
$m$. They do not require the quotient and the lift both to
be prime, or a single starting integer supporting an infinite
nested sequence. The visit to $v$ is consistent with a least
miss. No contradiction to its existence follows.
