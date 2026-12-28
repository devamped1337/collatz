---
name: theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_proof
desc: |
  Bound the number of good cuts in second moment with a moving
  terminal height. Identify the interior bridge law and transfer
  the resulting excursion by the profile comparisons.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_index|L15511]] first for a uniform
word of $\Omega_{r,m}$. The approach by good cyclic cuts follows
[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_proof|the tightness argument of L14064]].
We give the estimates for all attainable $a=\theta r-m>0$
with $a=o(\sqrt m)$.

## 1. Nonnegative bridges

Take independent bits with probability $1/\theta$ of one.
The walk $W_i=\theta J_i-i$ has centered bounded increments
of variance $\sigma^2=\theta-1$. Its ordinary bridge to $a$
is uniform on all words of weight $r$. Conditioning also on
nonnegativity gives the desired word law. Stirling's formula
gives $\Pr(W_m=a)\asymp m^{-1/2}$ since $r-m/\theta=o(\sqrt m)$.

Write $u_j(b,c)$ for the probability of going from $b$ to $c$
in $j$ steps without going below zero. For $b,c\ge0$ we use
$$
 \sum_c u_j(b,c)\ll\frac{1+b}{\sqrt{1+j}},\qquad
 u_j(b,c)\ll\frac{(1+b)(1+c)}{(1+j)^{3/2}}.                     \tag{1}
$$
For the first bound, take $j\ge1$ and $b\le\sqrt j$. Stop on
leaving $[0,\sqrt j]$. The stopped process is bounded by
$\sqrt j+1$ in absolute value. The square martingale at bounded
stopping times gives finite expected exit time, so the first
and second moment identities pass to exit. The lower overshoot
is at most one, so the upper exit probability is at most
$(1+b)/\sqrt j$. Thus the expected square of the exit value
is $O((1+b)\sqrt j)$, and so is the expected exit time. Add
the upper exit probability to the probability of an exit time
greater than $j$, using Markov's inequality. The other starting
heights are immediate. This works for either sign of the walk.
For the second bound split the steps into thirds. Use forward
survival on the first third, reversed survival from $c$ on the
last, and the largest binomial atom $O((1+j)^{-1/2})$ in the
middle given both ends. The finitely many small lengths are
absorbed into the constant.

Let $K$ count cyclic cuts at indices $0,\ldots,m-1$ giving
a nonnegative rotated word, counting positions even for a
periodic word. Every bridge has $K\gg1+a$. First cut at a
global minimum, so the rotated path is nonnegative. From
position zero list the successive strict suffix minima through
the terminal site. Their heights increase from zero to $a$
in steps of at most $\theta-1$, since the next minimum is
at most the next site. Different dates have different heights
by irrationality. Each such minimum except the final one
gives a good cut, since the wrapped heights gain $a$.

For expectation under the ordinary bridge, rotation invariance
and the two pieces between good cuts give
$$
 \mathbb E_a K^2=
 \frac{m}{\Pr(W_m=a)}
 \sum_{i=0}^{m-1}\sum_{0\le b\le a}u_i(0,b)u_{m-i}(0,a-b)
 \ll (1+a)^2.                                                   \tag{2}
$$
Indeed cuts at zero and $i$ work together precisely when both
pieces stay nonnegative relative to their own origins. This
includes the empty first piece. For the bound, (1) costs
$O((1+a)m^{-3/2})$ on the longer piece. For the shorter length
$j\le(1+a)^2$ sum the survival estimate over $j$ for a total
$O(1+a)$. For larger $j$ there are $O(1+a)$ attainable heights
in $[0,a]$ at spacing $\theta$. Summing the atom bound over
heights and then these lengths costs
$O((1+a)^2\sum_{j>(1+a)^2}j^{-3/2})=O(1+a)$.
There are at most two choices of order of the pieces.

## 2. Tightness and the middle of the bridge

Interpolate $W_i/(\sigma\sqrt m)$ at $i/m$. Ordinary bridges
to $a$ are tight. On either half of the letters their density
relative to independent letters is bounded by the maximal
remaining binomial atom divided by $\Pr(W_m=a)$, hence uniformly
bounded. Read the final half from its end. For independent
letters the fourth moment of an increment over $n$ steps is
$O(n^2)$ by centering and boundedness. After scaling and
interpolation this bounds the fourth moment over an interval
of length $t$ by $O(t^2)$, since partial steps of length
$h\le1/m$ cost $O(m^2h^4)\le O(h^2)$. This suffices for
tightness by the continuous path moment criterion.

For a path $f$ let $\omega_f(t)$ be its modulus of continuity.
Rotating increments increases the modulus by at most a factor
two by splitting at the wrap. Rotation averaging therefore
gives under the nonnegative bridge law
$$
 \Pr_\Omega(\omega_f(t)>\delta)
 \le\frac{\mathbb E_a[K{\bf1}_{\omega_f(t)>\delta/2}]}{\mathbb E_a K}
 \ll\Pr_a(\omega_f(t)>\delta/2)^{1/2}
$$
by (2) and the lower bound on $K$. This proves tightness also
after the nonnegativity condition.

At $i=\lfloor tm\rfloor$ with $0<t<1$, the mass of a nonnegative
walk from zero through $b$ to $a$ is bounded by
$O_t((1+a)(1+b)^2m^{-3})$ via (1). The total nonnegative mass
to $a$ is $\Pr(W_m=a)\mathbb E_a K/m\gg(1+a)m^{-3/2}$. Summing
over $0\le b\le h\sqrt m$ yields
$$
             \Pr_\Omega(W_i\le h\sqrt m)
                      \ll_t(h+m^{-1/2})^3\qquad(h\ge0).
$$
Consequently every subsequential limit is continuous, is zero
at both ends, and is positive almost surely at each fixed
interior time.

Fix $0<t<1/2$ and cut at the mesh points just before $t,1-t$.
Given the outside letters, the middle is a nonnegative bridge
between the specified heights. For scaled endpoints converging
to positive $x,y$ the ordinary middle bridge converges to a
Brownian bridge between them of duration $1-2t$. Indeed for
any piece of $n\asymp m$ steps with attainable displacement
$z=O(\sqrt m)$, Stirling gives mass
$$
 \frac{\theta}{\sigma\sqrt{2\pi n}}
      \exp\left(-\frac{z^2}{2\sigma^2n}\right)(1+o(1))
$$
uniformly on bounded scaled ranges, with lattice spacing $\theta$.
Multiplying these estimates on consecutive pieces and dividing
by the full middle atom gives the Gaussian bridge densities
as Riemann sums. Tightness and control of the omitted tails
follow from the same two-half bound, since the denominator
remains comparable to $m^{-1/2}$.

By reflection the limiting minimum has no atom at zero and
the chance of positivity is $1-\exp(-2xy/(1-2t))>0$.
Thus conditioning gives the positive Brownian bridge on this
interval. Convergence of bounded continuous test means is
uniform on compact sets of positive endpoint pairs by the
converging-sequence argument. The limiting kernel is continuous
there by coupling bridges via linear endpoint shifts. Tightness
and the preceding small-height estimate allow restriction to
these compacts with arbitrarily small omitted mass. Hence the
middle of each subsequential limit is a mixture of positive
Brownian bridges over its two cut heights.

As $t\downarrow0$ these two heights tend to zero by continuity.
To identify the mixture limit, let $g_h$ denote the centered
Gaussian density of variance $h$. For radii $x,y>0$ the transition
density of the norm of three-dimensional Brownian motion is
$$
            \frac yx\big(g_h(y-x)-g_h(y+x)\big).
$$
Indeed integrate the three-dimensional Gaussian on the sphere
of radius $y$ using the polar cosine $v$ and surface measure
$2\pi y^2\,dv$, with squared displacement $x^2+y^2-2xyv$.
The difference in parentheses is the killed one-dimensional
kernel by reflection. Ratios of radii telescope on a bridge.
Thus the positive bridge is the radial bridge with these endpoint
radii. Given also the endpoint directions, the vector bridge is
a centered three-dimensional bridge plus the linear interpolation
of the two endpoint vectors. This shift tends uniformly to zero
as both radii vanish, independently of the directions. Rescaling
the middle interval to unit time gives duration factor
$\sqrt{1-2t}\to1$ for the centered bridge. By bounded convergence
the mixture thus tends to $\mathcal E$. The rescaled restrictions
of the continuous limit path itself converge uniformly to that
path. This identifies every subsequential limit.

## 3. Heights and conditional transfer

Write $A_i=2^{W_i}$. On every row word $A_i\ge1$, and direct
iteration yields
$$
              \frac{T^i x}{A_i}
                      = x+\sum_{j<i}\frac{w_j}{3A_j}.
$$
Thus the logarithm of $T^ix/x$ in base two differs from $W_i$
by $O(\log m)$ uniformly in the positive start.

The fixed point of the indicated affine word is $v=-C/D$.
Reduction modulo two gives its first prescribed parity. One
step sends it to the fixed point of the rotated word by
composition, hence all subsequent parities also agree. Every
rotation has a positive carry and the same positive $D$, so
all these rational sites are negative. Write $v_i=|T^i v|$.
The factor on an odd branch in addition to its slope is
$1-1/(3v_i)$, positive and at most one. The product over one
lap is $2^{-a}$ by periodicity. Every partial product therefore
lies between $2^{-a}$ and one, giving
$$
            W_i-a\le\log_2(v_i/v_0)\le W_i .
$$
For absolute heights use also
$$
 v_0=\frac{\sum_{j<m}w_j/(3A_j)}{1-2^{-a}} .
$$
The numerator lies between $1/3$ and $m/3$ since the word
starts with one. Under the additional assumption in the card,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
with $p=m,q=r$ gives $a>1/(360r^{133/10})$. Thus
$\log_2 v_0=O(\log m)$, proving the optional approximation.

Any two words with the same profile differ by at most one in
every $J_i$. Consequently a function of the profile approximates
all the scaled paths simultaneously to uniform error
$O((1+a+\log m)/\sqrt m)=o(1)$, for example by using the walk
of the first qualifying word with that profile. At $q=1$,
[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]] gives total variation convergence
of the weighted profile and gcd to the independent model
profile and tilted gcd. For bounded Lipschitz tests the approximation
just proved has vanishing error. The model conditional mean
given the gcd is constant and tends to the common excursion
test mean by Section 2. Multiplying the centered test by any
function of $G$ bounded by one gives vanishing expectation
uniformly over such functions by total variation. Taking its
sign proves the stated conditional mean conclusion.

Under the height assumption apply
[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_index|L15510 (3)]] to any bounded
Lipschitz test of the normalized prime counts multiplied by a
bounded function of the profile. Replacing the path test by the
profile approximation thus gives the product limit. Marginal
tightness gives joint tightness and these products determine the
joint law.

## 4. Mixing durations

For actual non-descent, Sections 4–5 of the
[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_proof|proof of L15509]] discard failures
of the multiplier test and durations outside
$0<\theta r-m\le(\log r)^2$ with probability smaller than
any inverse power of $r$ under the given conditioning. This
is negligible even relative to the sifted probability in (1)
of [[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_index|L15509]]. The retained rows all
satisfy $a=o(\sqrt m)$.

Choose adjacent disjoint pairs from the beginning of the
word, leaving just the final bit unpaired when necessary.
The joint profile and duration transfer in L15509 applies
before and after either sifting condition. Under its reference
law the profile approximation converges to excursion along
every sequence of the retained rows by Sections 1–3. This
uniformity gives the same limit for the mixture, hence also
for the actual integer paths. Without sifting and under the
height bound, apply the joint row result of Section 3 with
$K=\ell=z=0$ along these same rows, choosing $\epsilon$
small enough for the number of dates. The product limit is
the same on each sequence of rows, so it also passes to actual
non-descent.
