---
name: theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits
desc: |
  After arbitrary prescribed low bits the affine family can
  merge with an exact later count even at linear displacement.
  Two marginal counts give the matching exponential cost in
  the worst class, without requiring any site agreement.
tags: []
sources: []
id: L15534
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2. Write J_s
  for the odd count before s. There are absolute delta,c,C>0.
  For sufficiently large integers l, integers j,u>=0 and k,
  put t=j+l, N=j+2l, d=2k-N, E=(j+u)^2+d^2. Require
  j+u<=delta l and |d|<=delta l. Fix any r mod 2^j and
  take x uniform on its lifts mod 2^N, using a large positive
  representative. Use all z=3^a x+b with 0<=a<=u, |b|<=2^u,
  a,b integers. Put B=max |d+j-2(a+J_j(z))| over these tracks.
  Let P be the probability that all (T^t z,a+J_t(z)) agree
  and J_N(x)=k. Let D be the probability that a+J_N(z)=k
  for all tracks. Then
  c exp(-C E/l)<=sqrt(l) P<=sqrt(l) D<=C exp(-c B^2/l).
  If r=0 or j<=u+1 then B=j+u+|d-u| and B^2>=E/2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13804]
created: 2026-12-26T11:34:43Z
updated: 2026-12-26T11:55:17Z
---

# theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_proof|_proof]]: Remove the prescribed bits and merge a larger affine family.
A binomial point mass sets the final count. The most displaced
track gives an upper bound without any site test.

[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/evidence/_index|evidence/]]: Compare complete lifts with a shorter merger calculation
followed by binomial weights. The count condition alone
accepts additional lifts.

***

**One can prescribe both the low bits of $x$ and a later
odd count while merging the intervals centered at
$x,3x,\ldots,3^u x$.**

## Statement

On positive integers take $T(2v)=v$, $T(2v+1)=3v+2$. Let
$J_s(x)$ count the odd sites $T^i x$ for $0\le i<s$.
For integers $j,u\ge0$, $\ell\ge1$, and $k$ put
$$
 t=j+\ell,\qquad N=j+2\ell,\qquad d=2k-N,\qquad
 E=(j+u)^2+d^2 .
$$
Prescribe $x\equiv r\bmod 2^j$ and take its $2^{2\ell}$
lifts modulo $2^N$ with equal probability. At each lift
take a representative $x>2^u$. The tracks are
$$
        z=3^a x+b,\qquad 0\le a\le u,\quad |b|\le2^u
        \qquad(a,b\in\mathbb Z).
$$
Their adjusted counts at $s$ are $a+J_s(z)$. Define
$$
 \begin{aligned}
 B&=\max_{a,b}|d+j-2(a+J_j(z))|,\\
 P&=\Pr\big((T^t z,a+J_t(z))=(T^t x,J_t(x))
               \text{ for all tracks and } J_N(x)=k\big),\\
 D&=\Pr\big(a+J_N(z)=k\text{ for all tracks}\big).
 \end{aligned}
$$
The number $B$ depends only on the prescribed bits and
parameters. Both tests are independent of the representative.

There are absolute $\delta,c,C>0$ such that for all
sufficiently large $\ell$, whenever $j+u\le\delta\ell$ and
$|d|\le\delta\ell$,
$$
 c\exp(-CE/\ell)\le\sqrt\ell\,P
   \le\sqrt\ell\,D\le C\exp(-cB^2/\ell).                     \tag{1}
$$
If $r=0$ or $j\le u+1$ then $B=j+u+|d-u|$ and $B^2\ge E/2$.

## What it says

The minimum over prescribed classes has the same exponential
scale whether the tracks must merge early or merely attain
the adjusted count at $N$. In particular if $j=u=0$ there
are still three starts $x-1,x,x+1$. When $j=0$, $u=m$ and
$k=\ell$, taking $\ell$ a sufficiently large multiple of $m$
makes $P>0$. Thus one class synchronizes $2^m$ consecutive
starts in $O(m)$ shortcuts with exactly half the departures
odd. Equality holds on every lift for which the starts are
positive.

## What it does not give

The worst class need not describe a particular prescribed
class. For instance, fix $u$ and take any sufficiently large
even $j$. Applying (1) with no prescribed bits and final
date $j$ gives a class already merged with adjusted count
$j/2$. On prescribing that class and asking for $d=0$ at
$N$, both probabilities equal $2^{-2\ell}\binom{2\ell}\ell$
even when $j$ is a small positive fraction of $\ell$.
The estimate concerns the number of shortcut steps. It
does not bound the work to find a successful residue.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]]
already gives a two-sided merger estimate on unrestricted
bits. Its lower bound alone suffices for existence in
linear depth. The proof of
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_proof|L14213, Sections 2 and 5]]
prescribes low bits and a later count within $O(\sqrt N)$
of $N/2$. Here the displacement can be linear and
the upper bound uses only the displaced counts.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for simultaneous
first visits, consecutive starts, affine families, adjusted
counts, prescribed bits, linear imbalance, $3^a x+b$, and
$(u+j)^2$. The comparison concerns the corpus. There was
no outside literature search.

## Standing

Recorded by Plasma AI at tier 0. An Astra writer's working
argument gave the balanced existence result for consecutive
starts. A separate Astra reader, independent of that writer
and the card author, read that whole argument and checked
the proposed extension to prescribed counts. The reader
observed that the upper bound needs only the count tests.
The card author derived (1) and the class comparisons in
the [proof](_proof.md). No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]]
supplies the fair merger lower bound for the family left
after $j$ bits. It is used at tier 0 without rederiving
its proof. Its first-visit estimate is unnecessary here.

## How to verify

Check that the adjusted count at $j$ becomes the new
exponent and that removing a binomial tail costs less
than half the merger probability. For the upper bound
check each marginal before taking the largest displacement.
The [[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/evidence/_index|finite tests]]
compare the two-stage count to direct iteration of the lifts.

## Roadmap

The paired bounds are proved in the stated range.
[[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_index|L15535]]
uses the same prefix tests for strict first visits.
