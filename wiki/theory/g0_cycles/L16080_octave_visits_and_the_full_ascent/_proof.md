---
name: theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/_proof
desc: |
  Compare windows on disjoint intervals where the octave
  determines their steps. Count the low returns between
  components. Split the climb at the two ends of the octave
  and bound the growth of a fixed number of runs.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/_proof

***

Use the notation and hypotheses of the [statement](_index.md).
Write $\theta=\log 3$, $e_i=v_2(3x_i+1)$, and
$\epsilon_i=\log(1+1/(3x_i))$. We have
$$
  \log(x_{i+1}/x_i)=p-(e_i-1)+\epsilon_i,\qquad x_{i+1}\le2x_i .
$$
For $A=\sum_{i<K}e_i$, the lap identity gives
$$
       0<A\ln2-K\ln3=\ln2\sum_{i<K}\epsilon_i\le K/(3m).
$$
By [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
the middle expression exceeds $2^{-53}K^{-79/19}$, so
$\log m=O(\log K)$. Also $m\to\infty$ since a bounded site can
belong to only one least cycle. By distinctness and the harmonic
sum, $\sum_{i<K}\epsilon_i=O(\log K)$, and $H\ge\log K$.

## 1. Many tests in a single component

For (2) put $b=\lceil\eta t\rceil$. Fix a constant $C>2$ and
consider all windows of $n=\lceil Ct\rceil$ odd steps, with both
endpoints included. Call a site ordinary if it lies in $[Y,2Y]$.
A test is a string of $b$ ordinary sites. A component is a maximal
interval of sites in the window at least $Y^{1-\beta}$.

We show that only $O_{C,\eta}(t)$ windows have a component with
more than $10t$ starts of tests entirely in it. In such a component
choose
$$
      l=\lfloor\eta t/8\rfloor,\qquad J=\lceil20/\eta\rceil
$$
and select $J$ disjoint intervals of $l$ steps, including their
endpoints, entirely ordinary. Indeed, for each test round its start
up to the next multiple of $l$ relative to the window, allowing
equality. The interval from there through $l$ further steps fits
in the test. At most $l$ starts give the same multiple. Of more
than $10t/l$ distinct multiples keep alternate ones to separate
the endpoints. This leaves at least $J$ for large $t$. The
selection has $O_{C,\eta}(1)$ possibilities. Trim from the start
of the first selected interval to the end of the last.

The selected intervals together have only $O_C(t)$ possible
lists of steps for a fixed selection. To see this, take $L=Y$
unless $2Y$ is odd integral, when a sufficiently small upward shift
to $L>Y$ gives exactly the same odd integers in $[L,2L)$ as in
$[Y,2Y]$. Indeed $Y$ then is not an integer. Use this shift for
the phase only. At every ordinary date $s$ of the trimmed window,
measured from its new start, the cumulative exponent is
$$
      F_s=\sum_{i<s}e_i=
      \left\lfloor w+s\theta+\sum_{i<s}\epsilon_i\right\rfloor ,
             \qquad w=\log(x_0/L)\in[0,1).
$$
The error is $O_C(tY^{-1+\beta})$ throughout the component.
The cuts $\{-s\theta\}$ for $0\le s\le n$ have mutual circular
separation greater than $2^{-53}n^{-79/19}$ by L14700(a), including
the cut at zero. The error is smaller than this separation.
Thus a single $w'\in[0,1)$ suffices for all these floors with the
errors deleted. If any floor changes on adding its error, take
the unique crossed cut as $w'$, and otherwise use $w$. This
gives at most $n+1$ lists since differences of consecutive floors
give the steps on the selected intervals.

Two distinct windows with the same selection and list would
contradict [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818, inequality (1)]]
for large $t$. Here are the parameters. Use the two trimmed
windows, marking the selected intervals. Each step has exponents
$(e_i,1)$ and offset one. Total exponents are $O_C(t)$ by the two
ordinary endpoints and the log identity. Corresponding marked
starts are distinct since their offsets agree and the original
starts differ modulo $K$. Their differences and all endpoint
differences are integral, so $Q=1$. Choose $c=1$ in L15818.
The lengths of corresponding gaps agree exactly on this clock.

In the notation of that bound $f(s)=\theta s-F_s$. For any piece
beginning at $a$ and any cut $s$ of it,
$$
 f(a)-f(s)=\log(x_a/x_s)+\sum_{i=a}^{s-1}\epsilon_i .
$$
Thus the backward cost $V$ is at most $1+o(1)$ on a mark and
$\beta\log Y+1+o(1)$ on a gap, since all pieces start at ordinary
sites. Both final log heights are at most $\log Y+1$. Counting the
gaps twice and the marks once, L15818 gives
$$
  \theta Jl\le (2+2J\beta)\log Y+O_{C,\eta}(1)+o(t).
$$
This is impossible since $Jl\ge 5t/2-J$, $J\beta\le0.021$, and
$\log Y=\theta t$. This application fixes $C,\eta$ before taking
the limit. Hence each selection and list accounts for at most
one window eventually, proving the count.

## 2. Low sites between returns

Let $j$ count components of a window containing a test. Between
successive such components a site below $Y^{1-\beta}$ must climb
back to at least $Y$. Since each step grows by at most two, at
least $\beta t/2$ sites in this passage are at most
$Y^{1-\beta/2}$. The passages between consecutive components can
be chosen disjointly. If the window has $R$ sites below or at that
cutoff then $j\le1+2R/(\beta t)$. Outside the exceptional windows
of Section 1 there are thus at most $10t+20R/\beta$ tests.

Each test is contained in $n-b+2$ windows. Each site occurs in
$n+1$ windows. Writing $N$ for the lap count at or below the
cutoff, and charging the exceptional windows at most $n+1$ each,
we have
$$
 P_\eta\le\frac{10tK}{n-b+2}
      +\frac{20(n+1)N}{\beta(n-b+2)}+O_{C,\eta}(t).
$$
Divide by $K$, take the upper limit of $(P_\eta-20N/\beta)/K$
using $N\le K$ and $t=o(K)$, and then send $C$ to infinity.
This gives (2).

When $D=o(K)$, distinctness gives $Y\gg K$. Climbing from $m$ to
the first site at least $Y$ takes at most $D$ steps if $m<Y$.
Hence $\log Y\le D+\log m=o(K)$. We can apply (2), with $N\le D$,
so $P_\eta=o(K)$ for each fixed $\eta$. In particular $D>0$
eventually. Every ordinary site either begins a test or is among
the last $b-1$ sites of its ordinary run. There are $B$ such runs,
so $K-D\le P_\eta+B(b-1)$. Letting $\eta$ decrease to zero gives
$Bt/K\to\infty$.

## 3. Separate charges below and above

For (1) suppose the octave meets the cycle. If it misses, replacing
$Y$ by $m$ only decreases $D$ while leaving $W,H$ unchanged.
Follow the arc from $m$ to $X$. If $m<Y$, charge departures up to
the first site at least $Y$. If $X>2Y$, charge arrivals after
the last site at most $2Y$ up to and including $X$. These step
intervals are disjoint because the first crossing from below $Y$
lands at most at $2Y$. All charged sites are distinct and outside
the octave.

Let $L_0$ count those sites, equivalently the steps on the two
intervals, and let $G$ sum $e_i-1$ on these steps. Their total
log gain is at least $W-1$. The lap bound on the corrections
therefore gives
$$
              pD-W\ge p(D-L_0)+G-O(\log K).                       \tag{3}
$$

For $H\le K/\log K$, failure of (1) along a sequence would give,
after restriction, $pD-W\le O(K/H)$. Since $W\le H$, this
implies $D=o(K)$. By (3), $D-L_0=O(K/H)$. But the charged sites
form at most two runs, so $B\le D-L_0+2=O(K/H)$. This contradicts
$Bt/K\to\infty$ since $t\le H/\theta$.

## 4. Climbing with few even steps

It remains to treat $H>K/\log K$. Split each charged interval
into pieces. A piece is a run of odd shortcut departures followed
by the even departures before the next odd site. The final piece
can end without any even departures. The shortcut is
$T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ otherwise. There are
at most $G+2$ pieces since each nonfinal piece uses at least one
even departure.

Fix $d\ge1$. In any group of at most $d$ consecutive pieces of one
interval, from $z$ to $z'$, let $A_0$ count shortcut steps.
We claim uniformly that
$$
             \log(z'+1)\le(\theta+o(1))\log(z+1).                \tag{4}
$$
Indeed, if $A_0$ is unbounded, along any sequence where it tends
to infinity apply [[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819, forward bound (1)]]
with scale $A_0$. Each shortcut step has exponents $(1,e)$ and
offset $e$, where $e$ is the parity bit. Mark every nonempty
constant-parity stretch separately, at most $2d$ marks, leaving
empty gaps. Use the constant reference $-1$ on odd stretches,
zero on even stretches. All starts differ from the references,
the reference endpoints are bounded, and $Q=1$ clears all
differences. With zero gap costs this gives
$A_0\le\log z+o(A_0)$, hence $A_0\le(1+o(1))\log(z+1)$.
The latter estimate also holds for bounded $A_0$ since $z\ge m$
tends to infinity. Now $T(x)+1\le(3/2)(x+1)$ proves (4).

Group each interval into successive groups of $d$ pieces, allowing
a last shorter group. The number of groups is at most
$(G+2)/d+2$. The second interval starts at most at $2Y$, at most
twice the first endpoint if the first interval exists, and at
most twice $m$ otherwise. If there is no second interval then
$X\le2Y$ and the same comparison applies to $X$. These joins
increase the logarithm of the site plus one by a factor at most
two. Consequently
$$
           H\le 2(\theta+o(1))^{(G+2)/d+2}\log(m+1).
$$
Since $\log m=O(\log K)$ and $H>K/\log K$, this gives
$\liminf G/\log K\ge d/\log\theta$. Taking $d$ arbitrarily large
shows $G/\log K\to\infty$. Equation (3) gives (1) in this range too.
