---
name: research/models_computation/relaxed_paths/limiting_ratios
title: "Which large counts lead to a given unit?"
desc: |
  If the ordinary orbit reaches the cutoff, the limiting
  ratios of legal words fill a half-line. On every compact
  interval in its interior all sufficiently large counts work.
tags: []
sources: []
created: 2026-12-26T23:10:52Z
updated: 2026-12-26T23:10:52Z
---

# Which large counts lead to a given unit?

***

Fix a positive integer $x$, a positive integer $w$ prime to three,
and a real number $H>0$. Allow $U(z)=3z+1$ at odd sites
and at even sites $z\ge H$, and $D(z)=z/2$ on even sites.
Call a pair of counts $a,b$ feasible if a word with $a$
upward steps and $b$ halvings leads from $x$ to $w$. Put
$$
                         R=2^b w/3^a .
$$

If the ordinary path from $x$ never reaches $H$ or higher,
there are no finite limit points of $R$ on feasible pairs
as $a\to\infty$. Otherwise take the first even ordinary
site $N\ge H$, counting $x$ itself if appropriate. Let
$a_0,b_0$ be the two counts on the way to $N$. Define
$$
           \sigma=2^{b_0}/3^{a_0},\qquad
           L=\sigma(N+1/2).
$$
The finite limit points are exactly $[L,\infty)$. For
each compact interval inside $(L,\infty)$ and each
integer $K>0$, every pair with $R$ in this interval and
$a$ sufficiently large admits at least $K$ distinct words.
Here the threshold on $a$ may depend on the interval,
$K,x,w$, and $H$.

## A forced prefix and the endpoint

If the ordinary path stays below $H$, no change is permitted.
The [[research/models_computation/relaxed_paths/high_departures|product of step ratios]]
gives $R\ge x(1+1/(3H))^a$. Otherwise $N$ exists since
an upward step from an odd site gives a larger even site.
For $a>a_0$ the prefix through $N$ is forced. Write
$A=a-a_0$, $B=b-b_0$. Every feasible word has $B\ge0$ and
$$
    R\ge L-\frac{\sigma}{2\cdot3^A}.
$$
Indeed the remaining offset $2^B w-3^A N$ is at least
$(3^A-1)/2$, with equality precisely when all remaining
upward steps come first. If $R\le L$, equality is forced
because the offset is integral and $3^A/2$ is a half
integer. For a common $a$ this side thus permits at most
one odd target, even allowing different $b$.

## Two loops and a final word

Fix the compact interval. Climb by $\ell\ge1$ upward steps
from $N$ to $X=U^\ell N>\max(8H,w)$. This is a unit.
Write $s=\sigma3^{-\ell}$, so $s(X+1/2)=L$. Use natural
logarithms and set
$$
 J=\{\ln(1+(1/2+d)/X):d\in I\},\qquad
 u=\ln(R/(sX)),
$$
where $I$ is an open interval of length at least $1/200$
in row $X\bmod128$ of the
[[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|prescribed-count criterion]].
Such a choice exists in every row. The endpoints of $J$ and
its length are each comparable to $1/X$ with absolute constants.
For all large $X$, $u$ lies between positive constants
depending only on the compact interval and $L$.

Choose two words from $X$ back to $X$ with log ratios
$v_i=\ln(2^{B_i}/3^{A_i})$, $i=0,1$, in the first and
last quarters of $J$, respectively. To obtain them use the
[[../library/astra_2026_relaxed_collatz_conjecture/theorem_1_1|irrational rotation argument]]
with both $A_i\ge2$. Choose $A_0$ for the first loop
larger than $A_1$ for the second. All their upward departures
are above $2X/15>H$ by the product bound.

Put $m=(v_0+v_1)/2$, $\Delta=v_1-v_0$. Take $n$ nearest
to $u/m-1$ and $j$ nearest to $(u-m-nv_0)/\Delta$. Then
$$
 n\asymp Xu,\qquad
 |j-n/2|\le1/2+m/(2\Delta)=O(1),\qquad
 u-(n-j)v_0-jv_1\in[v_0,v_1].
$$
In particular both multiplicities $n-j,j$ can be made as
large as desired by choosing $X$ large. Fix $X$ and the
two loops once this is done. The number of upward steps
used by the prefix, the climb, and the $n$ loops is now
bounded independently of $a,b$. For all large $a$ there
remain counts $a',b'$ with $a'\ge2$ and
$$
              \ln\!\left(\frac{2^{b'}w}{3^{a'}X}\right)
                 =u-(n-j)v_0-jv_1\in J .
$$
This forces $b'\ge0$ and $2^{b'}/3^{a'}>1$ since $X>w$.
The criterion supplies the final word. Its upward steps
also start above $2X/15$.

The loops do not commute as words. If they did, cancellation
of the shorter prefix and induction on total length would
make them powers of a common word. Their positive log ratios
would then be ordered like their upward counts. Arrange
$\min(j,n-j)$ disjoint pairs containing one loop of each
kind. Reversing each pair independently gives at least
$2^{\min(j,n-j)}$ words, since each pair has fixed length.
This proves the multiplicity assertion. Irrational rotation
gives count pairs with arbitrarily large $a$ inside any open
subinterval. Taking a sequence of such intervals also gives
$L$ as a limit point.

## Reading and scope

This is a research argument with no tier. One Astra reader derived
the filling argument and a separate Astra reader checked it
using the source at its stated verification status. Repeated loops need not satisfy the
bound on upward steps per octave. The result requires the
ordinary prefix through $N$ and does not force such a hit.
