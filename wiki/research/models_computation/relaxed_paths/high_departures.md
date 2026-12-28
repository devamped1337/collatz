---
name: research/models_computation/relaxed_paths/high_departures
title: "How high can every extra move be made?"
desc: |
  The largest permitted height threshold for an ordinarily missed
  target is the ordinary maximum. A bound on upward moves per
  octave gives analogous criteria for sums of decreasing costs.
tags: []
sources: []
created: 2026-12-26T23:06:06Z
updated: 2026-12-26T23:06:06Z
---

# How high can every extra move be made?

***

On positive integers use the unshortened operations $U(z)=3z+1$ and $D(z)=z/2$.
A halving requires an even input. The ordinary rule halves
whenever possible. A relaxed path may instead take $U$ at
an even input. Call such a move a change. Let $M(x)$ be the
supremum of all the ordinary sites from $x$, including $x$
and the even sites immediately after odd steps. A unit here
is a positive integer prime to three.

## The height threshold

For any $H>0$ allow changes only at inputs $z\ge H$.
The set of units accessible from $x$ is
$$
 \begin{cases}
   \text{all units},&M(x)\ge H,\\
   \text{the units on its ordinary orbit},&M(x)<H.
 \end{cases}                                                     \tag{1}
$$
The first case uses the
[[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|prescribed-count criterion]]
from *On the Relaxed Collatz Conjecture*, at the partial
verification status recorded there. Its conclusion is stronger
than [[../library/astra_2026_relaxed_collatz_conjecture/theorem_1_1|reachability without a cutoff]].

Indeed, for a unit $w$ and $X\ge w$ take $a\ge2,b\ge0$
as in the proof of that theorem. There is a word from $X$
to $w$ with $a$ upward steps and $b$ halvings such that
$0<2^bw/3^a-X<5/2$. Multiplying its step ratios gives
$$
       \prod_{U\text{ at }z}\left(1+\frac1{3z}\right)
              =\frac{2^bw}{3^aX}<1+\frac5{2X}.
$$
Each factor is at least one. Every upward departure, even
or odd, therefore has $z>2X/15$.

Follow the ordinary path to a site at least $H$. Such a site
exists in the first case of (1), since any finite supremum is
attained. Take successive upward steps until
$X>\max(w,15H/2)$, then use the preceding word. In the
second case a first change is impossible. This proves (1).
In particular all units at least $H$ communicate by paths
entirely in that set. Each step from a unit gives a unit.
Once below $H$ the constructed final word can only halve,
so this cannot happen for a target at or above $H$.

## Reading the ordinary outcome at three targets

Write $d_w$ for the infimum, over relaxed paths from $x$ to
$w$, of the largest reciprocal input at a change, using zero
when there is none. Equation (1) gives
$$
 d_w=0\quad\text{on an ordinary visit},\qquad
 d_w=1/M(x)\quad\text{on an ordinary miss},
$$
where $1/\infty=0$. Five goes to 16 and 85 to 256, then
both reach one by halvings. Neither path contains the other
target. Thus $B=\max(d_5,d_{85})=1/M(x)$ for every $x$.
The three cases are
$$
 \begin{array}{c|c}
 \text{ordinary outcome from }x & \text{costs}\\ \hline
 \text{visit to one} & d_1=0<B\\
 \text{another cycle} & d_1=B>0\\
 \text{escape} & d_1=B=0 .
 \end{array}                                                     \tag{2}
$$
A bounded orbit repeats and an unbounded orbit never repeats,
so the latter eventually leaves every finite interval. An
infimum zero need not be attained by any path in the third case.

At a fixed $H$, (1) lets a finite graph decide reachability
of any prescribed unit. Retain the ordinary edges below $H$
and make all sites at least $H$ one vertex, with access from
it to every unit. The first entry into this vertex is determined
by ordinary steps. A visit to one is equivalent to the existence
of a cutoff permitting access to one while denying it to at least
one of five and 85. No bound on a sufficient cutoff follows.

## How many upward steps lie in one octave?

The construction from $X$ in the first proof can be chosen
to use at most 3,078 upward departures in every interval
$[Y,2Y)$, $Y\ge1$. This uses the nested construction in
the [[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|proof by removing two words]],
including the direct small cases there. Use $X_t,w_t,r_t,d_t$
for the input, target, ratio, and displacement at level $t$,
after normalization. Thus
$$
 \rho=133/200,\qquad \rho\le r_t<2\rho,\qquad
 d_t=r_tw_t-X_t-1/2\in[11/200,240/200].
$$
Normalizing removes only final halvings and preserves the
displacement. Put $F_t=X_t/d_t$.

Suppose the prefix and suffix removed have respective counts
and offsets $(i,k,c)$ and $(j,v,e)$. Put $r'=r_t3^{i+j}/2^{k+v}$
before normalizing again. The new displacement is
$$
 d_{t+1}=\frac{3^i}{2^k}
 \left(d_t-\frac{c+2^k/2}{3^i}+\frac12-\frac{r_t e}{2^v}\right).
$$
The offsets satisfy $c\ge(3^i-1)/2$, $e\ge(3^j-1)/2$.
As $X_{t+1}\ge3^iX_t/2^k$, substitution gives
$$
 \frac{F_{t+1}}{F_t}
 \ge 1+\frac{(1-2^{-k})+r'(1-3^{-j})}{2d_{t+1}} .
$$
If $k>0$ or $j>0$, this is greater than $7/6$ since
$r'\ge\rho$ and $d_{t+1}\le6/5$. Otherwise $i\ge1$ and $d_{t+1}=3^i d_t$.
Consecutive removals of the latter kind have total $i$
at most two, since $27\cdot11>240$.

Every upward departure $z$ assigned to level $t$ has
$10X_t/51\le z<2^{27}X_t$. The lower bound uses the
product estimate with $1/2+d_t\le17/10$. For the upper bound a prefix
or base case has at most 16 upward steps. Even without any
halvings its height is below $3^{16}(X_t+1/2)$. Reading
a suffix backwards multiplies by at most $2^{24}$ from
$w_t<6X_t$. Normalization has no upward steps to count.

A level contributing to $[Y,2Y)$ therefore satisfies
$$
              Y/2^{28}<F_t<(2040/11)Y .
$$
The ratio of the two bounds is less than $2^{36}$, and
$(7/6)^5>2$. From the first to the last contributing level
there are at most 180 removals of the first kind, counting
the last level itself. Each removes at most 15 upward steps.
There are at most 181 intervening runs of the second kind,
and at most 16 upward steps in the base case. The sum is
at most $180\cdot15+181\cdot2+16=3078$.

## Total cost

Let $\phi$ be positive and nonincreasing on $[1,\infty)$
with $\sum_{j\ge0}\phi(2^j)<\infty$. Charge $\phi(z)$ at
each change and let $s_w$ be the infimum total cost to $w$.
An ordinary visit has cost zero. On a miss with $M=M(x)<\infty$,
$$
 \phi(M)\le s_w\le
       \sum_{j\ge0}\phi\big(9^j(M+1/2)-1/2\big).
$$
The first change gives the lower bound. A finite maximum
is even. From that site take pairs of upward steps to
arbitrarily large $X$. The changed inputs on this climb
are the displayed arguments of $\phi$. The rest of the
path costs at most $3078\sum_{k\ge0}\phi(2^k\,2X/15)$ for
large $X$, which tends to zero. On escape start instead
at an arbitrarily large even site on the ordinary orbit.
Both costs tend to zero by the summability assumption.

In particular for $\phi(z)=z^{-\eta}$ with $\eta>0$, a
miss costs between $M^{-\eta}$ and $M^{-\eta}/(1-9^{-\eta})$,
again with both zero on escape. Thus
$$
 \text{ordinary visit to one}
  \quad\Longleftrightarrow\quad
         s_1<(1-9^{-\eta})\max(s_5,s_{85}).
$$
A proof for every positive start would require this strict
inequality. Making each cost small at large height does
not compare them at that precision.

## Reading and scope

This is a research argument with no tier. One Astra reader
derived (1), (2), and the reciprocal estimate from the paper.
A separate Astra reader checked the construction and derived
the count per octave and the general cost estimate. Another
Astra reader verified the calculations and sharpened the
count using the extreme endpoints of the 128 rows. The
proofs here use the source criterion at its stated scope.
They give no bound on the number of changes independent
of the number of occupied octaves.
