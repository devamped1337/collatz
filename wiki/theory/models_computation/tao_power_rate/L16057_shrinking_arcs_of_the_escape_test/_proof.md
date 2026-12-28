---
name: theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/_proof
desc: |
  Recover periodic parity strings from repeated residues and
  compare neighboring windows. A positive smoothing detects
  long distinct runs. At high precision separate endpoints
  from the interior before taking a limit.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/_proof

***

For [[theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/_index|the shrinking arc estimates]]
we use [[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_proof|L15667, Section 1]].
Its first identity in (2) gives the grid $R_i$ on the card.
The factor $q_i(x)$ is the product of $3z/(3z+1)$ at the
odd departures before $i$. Thus $0\le w(x)\le x^{-2}$.
It vanishes on eventual cycles and is positive on escape
by the reciprocal sum bound there. These are the only
two cases, since an orbit with no repeated state leaves
every finite set.

## 1. Local form of a residue string

On $L$ consecutive dates with $k\ge3L+5$, the residues
of a single trajectory split into at most four successive
pieces. Each piece is distinct or repeats a lap of distinct
residues, possibly ending with part of a lap.

Up to and including the first odd site, the sites follow
division by two, a permutation on residues. This gives one
piece, and after the first odd step all sites are units
modulo three. Renumber this remaining interval from zero.
If it has repetitions, take the last index $r$ having a
later copy at some $s>r$. The suffix strictly after $r$
is distinct. For $\ell=s-r$ and $a$ odd steps between the
sites, write
$$
 2^\ell z_s=3^a z_r+B,\qquad A=2^\ell-3^a .
$$
The integer offset for any length $j$ lies between zero
and $3^j-2^j$ by induction using the all-odd word. Here
$a>0$, since otherwise $3^k$ divides $2^\ell-1$ by the
unit condition. Hence $A$ is prime to six, and
$z_r\equiv B/A\bmod 3^k$.

Set $v_r=B/A$. For $i<r$ pull back along the actual
branches. If $2^{r-i}z_r=3^b z_i+B'$ put
$$
 v_i=\frac{2^{r-i}B-B'A}{3^b A}.
$$
The congruence at $r$ shows that $3^b$ divides the
numerator. After cancellation the denominator is prime
to six and $v_i\equiv z_i\bmod 3^{k-L}$. Numerators
and denominators in lowest terms have magnitude at most
$2\cdot3^L$, since $\ell+r-i\le L$.
The branch equation $2v_{i+1}=3^e v_i+e$, with
$e=z_i\bmod2$, forces $v_i$ to have parity $e$.
Consequently this rational path follows a deterministic
map through date $r$.

Equal full residues through $r$ therefore give identical
rationals, since the cross difference is divisible by
$3^{k-L}$ and has magnitude at most $8\cdot3^{2L}$.
At the first repetition in this prefix the rational path
starts repeating from the earlier copy. The matching
parities then propagate the original full congruence
forward since two is a unit modulo $3^k$. Thus through
$r$ there is a distinct initial piece and at most one
periodic piece with a distinct first lap. On the latter
the departure bits up to but excluding its final site
have the same period. This proves the decomposition.

## 2. Comparing two successive windows

Pad $U_i=u_k(z_i(x))$ on any interval of length at most
$n+1$ by zero outside it. The full difference polynomial
equals $(e(-t)-1)\sum_i U_i e(it)$. Take
$m=\lfloor(2d)^{-1}\rfloor$. On $|t|\le d$ the average
$m^{-1}\sum_{j=0}^{m-1}e(jt)$ has modulus at least
$2/\pi$ by the sine formula. Multiply the polynomial by
the square of this average. Cancel one geometric sum
against the difference factor and use Parseval on the
whole circle. The original arc energy is bounded by an
absolute constant times
$$
 m^{-4}\sum_{j\in\mathbb Z}
 \left\|\sum_{i=j}^{j+m-1}U_i-
          \sum_{i=j+m}^{j+2m-1}U_i\right\|_2^2.               \tag{4}
$$
For $k\ge8$ cut the interval into blocks of length
$\lfloor(k-5)/3\rfloor$ with a possible shorter remainder.
Apply Section 1 in each block. For $k<8$ take singletons.
There are $O(1+n/k)$ pieces. Inside one piece each coordinate
count changes by at most one between the two windows,
since each residue occurs once per lap or at most once
in the piece. Thus each such summand is at most $2m$.
There are at most $n+2m$ nonzero terms, and
$O(m(1+n/k))$ windows meeting a boundary, including the
outer endpoints. Use $4m^2$ at boundaries. Since
$m\asymp1/d$ this gives the first upper bound in (1).
Using $4m^2$ everywhere gives the second.

For $J=[a,b)$ pad the values on $[a,b]$ as above.
The two extra exterior differences each have squared
arc norm at most $2d$. For each $x$, its weight
$\mathbf1_{\{x\le2^i\}}q_i(x)^2/x^2$ is nonincreasing
after it first becomes positive. On $[a,b]$ this is
a positive combination of interval indicators with sum
of coefficients equal to the maximum weight, by taking
successive drops. Apply the triangle inequality in the
space of square integrable vector functions on the arc.
This proves (1) since the sum of the maxima is at most
$W=\sum_{x\ge1}x^{-2}$. In fact for any subset of starts
we can multiply the right side by the square of the sum
of their maxima. This also applies to the padded
polynomial before removing its exterior terms.

If no start escapes, the sum of the maximum weights on
dates $i\ge A$ tends to zero as $A\to\infty$, by dominated
convergence. The first $A$ differences have energy
$O_A(d)$. Apply the bound to the rest, taking $n\to\infty$
before $A\to\infty$. This gives $o(nd^3)$ for either
$J_r$ when $k\ge cn$ and $nd^2\to\infty$.

## 3. Escape forces a distinct run

Fix an escaping start $x$ and put
$L=\lfloor\min(k,n)/100\rfloor$, $b=\lfloor L/10\rfloor$.
For sufficiently large $\min(k,n)$ there is a run of
$b$ consecutive distinct residues in $[n,2n)$.

Otherwise slide a length-$L$ window from date $n$ in
steps of $\lfloor L/2\rfloor$ while it fits. All sites
are units for large $n$. In each window the last repeated
index $r$ of Section 1 is at least $L-b$ in local indices,
since the suffix is distinct. The first $b$ sites already
contain a repetition. Thus on the central dates
$[b,L-b)$ the departure bits have a period at most $b$.

Consecutive central intervals overlap on more than $2b$
dates. Two periodic continuations of periods $p,q$ that
agree for $p+q$ dates coincide everywhere. In fact the
$p$-periodic one agrees with its shift by $q$ for $p$
dates and hence everywhere, and then both are $q$-periodic.
So one period $p\le b$ works on the union, of length at
least $n-2L$. Beginning at $i=n+b$ the distinct integers
$z_i,z_{i+p}$ agree in at least $n-2L-p$ initial parities.
Their difference is divisible by $2^{n-2L-p}$ by the
affine formula for a fixed word. Yet its magnitude is at most
$(x+1)(3/2)^{n+2b}$, since $z_j+1\le(x+1)(3/2)^j$.
This is smaller for large $n$, a contradiction.

## 4. A lower bound in the full interval

For $J=[a,b)$ extend $R_i$ constantly by $R_a$ to the
left and by $R_b$ to the right. Convolve the extended
sequence with
$$
 \kappa_j=d\left(\frac{\sin(\pi d j)}{\pi d j}\right)^2,
 \qquad \kappa_0=d .
$$
These are the nonnegative Fourier coefficients of the
triangle $(1-|t|/d)_+$ on the circle, by integration.
They sum to one by absolute convergence. The resulting
$F_i$ have $\|F_i\|_1\le W$ and
$\sum_i\|F_{i+1}-F_i\|_2^2\le E(J)$ by Parseval applied
to the convolution of the differences.

Write $w=w(x)>0$. In a late distinct run of length $B$
inside $J$, each tested coordinate at its own date $i$
has mass at least $dw$ in $F_i$ from the term $j=0$,
since $x\le2^i$. At most two dates are omitted.
Put $M=\lceil8W/(dw)\rceil$ and suppose $B\ge2M$.
Form disjoint batches of $M$ dates, ignoring a remainder.
At the first date of each batch at most $2W/(dw)$
coordinates exceed $dw/2$. At least half the dates
therefore witness rises of at least $dw/2$ from that
first date, in separate coordinates. Cauchy–Schwarz
charges at least $(dw/2)^2/M$ in squared differences
per such coordinate. These time intervals are disjoint
between batches. Thus the run contributes $\gg_x Bd^3$.

For $J_2$ apply Section 3. For $J_1$ use disjoint
$[m,2m)$ starting at $m=\lfloor n/2\rfloor$ and repeatedly
replacing $m$ by $\lfloor m/2\rfloor$ while $m\ge h/3$.
Their number is comparable to $1+\ln(n/h)$ and
$\min(k,m)\ge h/3$. A sufficiently large lower cutoff on
$hd$ makes each run long enough. The smoothing is that
of $J_1$ throughout, so the time charges add. This proves
(2) and, with Section 2, the assertion at $d=n^{-1/3}$.

## 5. Two meeting terms

Let $J_r=[a,b)$ and take $k\ge\beta b-O(1)$ first.
Fix finitely many starts. Every escaping trajectory has
infinitely many even steps, since an all-odd tail from
$z$ would imply $2^\ell\mid z+1$ for every $\ell$.
The formula for $q_i$ and its positive limit give
$z_i=o((3/2)^i)$. The same size bound holds on eventual
cycles. Thus all sites of these starts through date $b$,
even through $b$ plus any fixed number of dates, lie
below $3^k$ for large $n$. Different integers then give
orthogonal coordinates unless omitted.

Use the exact polynomial
$$
 e((b-1)t)R_b-e(at)R_a
 +(e(-t)-1)\sum_{i=a+1}^{b-1}R_i e(it).                     \tag{5}
$$
Here and until the tail estimate take $R_i,D,D_0$ restricted
to the selected starts. On an escaping class choose a
representative orbit. After a fixed date each member $x$
follows that orbit shifted by an integer $h_x$. Equality
of shifts is equivalent to eventual same-date meeting,
by distinctness of that orbit.

At either endpoint tending to infinity the squared norm
tends to $D_0$. Contributions from eventual cycles vanish,
and $R_0=0$. The two late endpoints on a block occupy
disjoint coordinates on escape since their distance in dates
is $n$ and the shifts are fixed. This gives the term
$2rdD_0+o(d)$ in energy.

In the interior of (5) replace weights by their limits.
For the first $A$ dates the squared error is $O_A(d^3)$
from the explicit difference factor. After a sufficiently
late $A$ the errors are nonnegative and decreasing, with
sum of maxima tending to zero as $A\to\infty$. By the
padded estimate of Section 2 the replacement costs
$o(\sqrt{d+nd^3})$ in norm. For the surviving terms,
discard bounded initial portions and translate indices
by $h_x$ to use a common range of $n-O(1)$ dates for
each class. The boundary cost is again $O(d^3)$ in
squared norm. Different classes and different sites of
one representative occupy orthogonal coordinates.
Thus the main interior energy equals
$$
 (n-O(1))\int_{-d}^d 4\sin^2(\pi t)
 \sum_A\left|\sum_{x\in A}w(x)e(-h_xt)\right|^2\,dt
 =\left(\frac{8\pi^2}{3}D+o(1)\right)nd^3.
$$
The inner coefficients converge uniformly to their values
at zero. Each endpoint coordinate meets at most one date
of each escaping orbit in the interior. The cross term
therefore costs $O(d^2)$ after integration of the single
difference factor. This proves (3) for finite selections.

If $k\ge\beta b-o(n)$ and $nd^2\to\infty$, remove the
last $o(n)$ differences so that the new endpoint $b'$
satisfies $k\ge\beta b'$ and $b'\le b$. Their squared
norm is $O(o(n)d^3+d)=o(nd^3)$ by (1). The same argument
on the retained interval of length $n-o(n)$ applies,
with endpoint energies negligible.

Finally, the norm of the omitted starts divided by
$\sqrt{d+nd^3}$ is at most a constant times the sum of
their $x^{-2}$ by Section 2, since $k\gg n$. Both sums
of squares converge by the same summable bound on the
weights. Exhaust the starts to obtain (3).
