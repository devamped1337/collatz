---
name: theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums/_proof
desc: |
  Close a long odd run, then balance the resulting defect
  on geometric tuples of inverse branches. Long strings
  of halvings keep the early parities intact. A uniform
  bound on visitors justifies the infinite construction.
tags: []
sources: []
created: 2026-12-25T22:41:02Z
updated: 2026-12-25T22:41:02Z
---

# theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums/_index|the statement]]
using L13806, L13897, and L14132 for the choice of branches
and L15318 for the energy. All visits use the original rule $T$
unless specified otherwise. Write $P(y)$ for the visitors to
$y$, allowing time zero, and $d$ for natural density.

## 1. Supplying partners

**Fixed classes.** A set whose indicator changes in one $T$
step only on a finite set has a natural density by L13806.
It has that relative density on every fixed progression. To
see this, consider an interval $[\alpha Z,\beta Z]$ for fixed
$0<\alpha<\beta$ and a class modulo $2^a q$, $q$ odd.
On that class the first $a$ parities are fixed, by successive
division by two. Applying $T^a$ maps the class in order onto
one progression of step $3^j q$, where $j$ counts those odd
departures. Its spanning interval has length and endpoints
proportional to $Z$, up to bounded errors. No indicator change
occurs in those steps for large $Z$ since $Tx\ge x/2$.

Let $D'$ count the integers in this spanning interval.
For $t=\lceil(\log_2 D')/4\rceil$, no start there can encounter
a defect in its first $t$ steps, by the same bound. Hence the
indicator is determined by $T^t$ there. Apply L13897 (1) to
consecutive starts with step one and fixed odd modulus $3^j q$.
The conditional mean differs by $o(1)$ from the full mean, which
tends to the natural density by subtraction of prefix counts.
This proves the assertion on proportional intervals, hence
also on prefixes by discarding an arbitrarily short initial
fraction. The error in counting in subintervals of $[cZ,CZ]$
is $o(Z)$ uniformly in their endpoints for fixed $0<c<C$,
by the resulting prefix estimates. Only finitely many classes
occur at fixed modulus.

**Sparse sets.** For fixed $K$ let $E\subset P(1)$ have at most
$K$ members in each $[2^a,2^{a+1})$ for integers $a\ge0$. Write
$P[E]=\bigcup_{v\in E}P(v)$ and $\Pr_X$ for the uniform law on
positive integers through $X$. Then
$$
 \sup_{E\subset[Y,\infty)}\ \sup_{X\ge1}\Pr_X(P[E])
       \longrightarrow0 \qquad (Y\to\infty),                    \tag{3}
$$
where $E$ ranges over the indicated sets. We adapt the argument
in [[theory/models_computation/tao_power_rate/L14437_disjoint_odd_changes_and_escape_density/_proof|L14437, Section 2]].
Otherwise there are arbitrarily high sets each visited by at
least a fixed positive fraction of the starts through some
finite cutoff. Keep just one visited site per such start. By
choosing the next set above the last occupied octave, form a
union $E_*$ of these finite sets with the same octave bound.

Label each start by the largest member of $E_*$ it visits,
or zero if none. The maximum exists since a hit forces a visit
to one. The label changes in a step only on $E_*$. By L13806
its law converges in total variation since
$\sum_{a\ge0}\sqrt{\min(K,2^a)/2^a}<\infty$. Thus these laws
are tight uniformly in $X$, including the finitely many small
cutoffs. The chosen cutoffs put a fixed positive mass above
arbitrarily large thresholds, a contradiction.

Both $P(5)$ and $P(85)$ have positive density by L14132. They
are disjoint since the two targets go to 8 and 128 respectively
and then halve to one. Their indicators have at most one defect
each. Write $d_*=d(P(85))$.

## 2. Local equations for the weights

Adjoin $1/n$ and the zero frequency. After multiplying the
frequency weights by $\ln 2$, the zero row is $\ln(1+1/n)$,
analytic in $1/n$ near zero. On the span of the analytic germs
choose a basis $F_p$ of distinct positive leading orders $p$
with leading coefficients one. Take a least order, pass to
the kernel of its coefficient, and repeat. All identities of
germs hold at every sufficiently large input.

For each distinct positive absolute frequency the substitution
$x=2^v$ in the frequency weight gives, up to conjugation and
the same factor $\ln 2$, the complex row
$$
 W_\tau(x)=\int_x^{x+1}v^{-1-\mathrm i\tau}\,dv,\qquad
 \tau=2\pi|t|/\ln2 .
$$
Write $w(x)$ for the vector of basis weights $F_p(1/x)$ and
these complex rows. Let $D$
be its real dimension and $p_*$ the largest integer leading order.
Let $S_R$ multiply the real rows by $R^p$ and complex rows by
$R^{1+\mathrm i\tau}$. Use the maximum of the real absolute
values and complex moduli. The function $f_R(z)=S_R w(Rz)$
extends smoothly to $1/R=0$ on compact positive $z$ intervals.
The limiting rows are $z^{-p}$ and $z^{-1-\mathrm i\tau}$,
by the Taylor series and the integral
$\int_0^1(z+v/R)^{-1-\mathrm i\tau}dv$.

Set $m_0=6M=2^\alpha 3^\beta d_0$, with $(d_0,6)=1$. Let $\nu$
be the order of two modulo $3^{\beta+1}d_0$. Choose a positive
multiple $r$ of $\nu$ so that $b=3\cdot2^{r-1}>10A$ and all
$b^{-\lambda}$ are distinct as $\lambda$ runs through the
leading orders $p$ and the conjugate pairs $1\pm\mathrm i\tau$.
Only exponents of equal real part need attention.
For each nonzero difference of imaginary parts, coincidence
requires that difference times $\ln b$ to be a multiple of
$2\pi$. This excludes at most one $r$, since two distinct
numbers $3\cdot2^{r-1}$ have irrational log ratio by prime
factorization.

At $z_i=b^i$ for $0\le i<D$ and $1/R=0$ the derivative in
$u$ at $u=z$ of
$$
 \Phi_{R,z}(u)=\sum_{i=0}^{D-1}(f_R(z_i)-f_R(u_i))
$$
is invertible. Replace real and imaginary rows by conjugate
pairs over $\mathbb C$. The entries become
$\lambda b^{-i}(b^{-\lambda})^i$, a Vandermonde matrix after
scaling rows and columns.

Fix bands about $b^i$ of relative radius below $1/10$, so
narrow that the ratio of any two points in one band differs
from one by less than $\epsilon$. By the inverse function
theorem with parameters, for all large $R$ and $z$ sufficiently
near the displayed tuple there is a common radius $\rho>0$
on which $\Phi_{R,z}(u)=v$ has a local solution through $u=z$
at $v=0$. The solutions satisfy $|u-z|\ll |v|$ uniformly and
stay a fixed distance inside the bands, by shrinking all
neighborhoods. The derivatives of $f_R$ are uniformly bounded
there. Fix $0<c<C$ enclosing all bands in $[c,C]$.

## 3. One closing exchange and the inputs to balance it

Choose $h_0\equiv1\bmod\nu$ with $h_0>\alpha+1$. For
the closing exchange choose arbitrarily large $s\equiv1\bmod\nu$
and $k$ such that
$$
 1<\lambda_0=\frac{2^{s+k}}{3^{k+1}}<1+\eta
$$
with $0<\eta<\min(1/10,\epsilon/2)$. Take $k$ the floor of
$(s-\log_2 3)/\log_2(3/2)$. The increment $\nu/\log_2(3/2)$
is irrational by unique factorization, so the fractional
parts come arbitrarily close to zero from above. Require
$s>\alpha+1$, $s+k>B$, and $\log_3(\lambda_0)/(s+k)<\epsilon$.

For a large integer $L>k+D$ choose $y\in P(5)$ arbitrarily
large with
$$
 y\equiv-1/3\pmod{2^\alpha},\qquad
 y\equiv-1\pmod{3^{L+\beta+1}d_0}.
$$
Section 1 permits this for each fixed $L$. Put
$$
 q_i=(2/3)^{L-i}(y+1)-1 \quad(0\le i\le L),\qquad
 u=(2^s q_{L-k}-1)/3 .
$$
All $q_i$ are odd integers congruent to $-1$ modulo
$3^{\beta+1}d_0$. They increase by $T$ steps to $q_L=y$.
We have $u/y\to\lambda_0$ at fixed $L$, so $u>y$ eventually.
Exchange the outputs at $u,y$. From $y$ the new path starts
at $2^{s-1}q_{L-k}$ after one step and halves down to $q_{L-k}$.
It then returns to $y$ in $k$ odd steps. The $s-1$ even and
$k+1$ odd sites are distinct within each list. Thus its least
period is $s+k$, its minimum is $q_{L-k}$, and its odd fraction is
$$
 \frac{k+1}{s+k}=\log_3 2-\frac{\log_3\lambda_0}{s+k}.
$$

For a positive multiple $F$ of $\nu$ put $Q=2^F$. At each
integer $j\ge0$ take $D$ inputs and a scale
$$
 x_{j,i}=\frac{2^{h_0+jF+ri}q_i-1}{3}\quad(0\le i<D),\qquad
 R_j=\frac{2^{h_0+jF}(q_0+1)}3 .
$$
All $x_{j,i}$ and $u$ are integers in the same class as $y$
modulo $m_0$. Indeed the powers of two in their numerators
are congruent to two modulo $3^{\beta+1}d_0$ and vanish
modulo $2^\alpha$. The extra ternary digit permits division
by three. This class is prime to six.

Each $x_{j,i}$ goes by one odd step and halvings to $q_i$.
The analogous landing from $u$ is $q_{L-k}$. None of the
inputs is a $q_i$ with $i<L$, since those have
$v_2(3q_i+1)=1$. Shared even sites before a landing are
harmless. These paths encounter no further changed odd input
before $y$, once the partners are taken in $P(85)$ and the
sites are separated as follows.

The exact tuple at each scale is
$$
 z_i=x_{j,i}/R_j=b^i-\frac{2^{ri}}{q_0+1}-\frac1{3R_j}.
$$
It lies in the common inverse neighborhood uniformly in $j$
for large $y$. The middle error stays fixed as $j$ increases,
which is why the inverse uses the actual tuple.

At fixed $L$ we have $y/R_0\to 3(3/2)^L/2^{h_0}$. First take
$L$ large enough that $CR_0<y/(2A)$ and
$$
 \left| S_{R_0}\big(w(u)-w(y)\big)\right|<\rho
$$
for all large $y$. Indeed the latter is $O(R_0/y)$ by the
leading orders and $u>y$. Next fix $F$ large enough that
$cR_1>2Au$ and $cQ>AC$ for all large $y$. Thus the bands
scaled by $R_j$ and the closing interval $[y,u]$ are separated
in order by factors strictly larger than $A$, including between
adjacent bands of one tuple. Each band contains one $x_{j,i}$
and will receive one partner $v_{j,i}$. All constants for the
choice of $y$ now apply uniformly to the infinitely many
tuples. Increase $y$ to put the cycle minimum above $B$,
to put all changes in the domain of the identities of germs,
and to make both ratios $u/y,y/u$ differ from one by less
than $\epsilon$.

## 4. Balancing and the required rounding

Start the residual at $E=w(u)-w(y)$. At scale $R=R_j$, given
$|S_R E|\le\rho$, solve
$$
 \Phi_{R,z}(u')=-S_R E .
$$
The desired partner positions are $Ru'_i$. Choose integer
partners in their bands and replace $E$ by
$$
 E'=E+\sum_{i=0}^{D-1}\big(w(x_{j,i})-w(v_{j,i})\big).
$$
Then
$$
 |S_R E'|\le C_1\max_i |v_{j,i}/R-u'_i|,\qquad
 |S_{QR} E'|\le Q^{p_*}|S_R E'|
$$
for a fixed $C_1>0$. The first estimate uses the derivative
bound after exact cancellation. The second follows since
each complex row scales by $Q$ times a rotation. Fix
$\delta_0>0$ with $C_1 Q^{p_*}\delta_0<\rho$, small enough
that the intervals of radius $\delta_0$ about the $u'_i$
stay inside their bands. This much accuracy suffices to
continue forever. We will also make the errors tend to zero.

## 5. Rounding to integers with long halving runs

We choose partners in increasing order of the bands. They
must belong to $P(85)$ and no partner may visit another.
We also need enough factors of two in the outputs for a long
parity comparison.

Choose $0<c'<C'$ with $c'<3c$ and $C'>3C+1$. For all large
$R$ let $k_R$ be the largest nonnegative integer at most
$\sqrt{\log_2 R}$ such that
$$
 2k_R\le\inf_{n\ge\sqrt{cR}}\omega(n),\qquad
 T^i z<cR\quad
 (z\in P(85),\ z\le C'2^{k_R+1},\ i\ge0).
$$
Every fixed integer eventually qualifies. Only finitely many
$z$ occur for that integer and each has a finite forward
orbit. Thus $k_R\to\infty$. Set
$$
 d_R=\lfloor\log_2 R\rfloor-k_R,\qquad
 Z=R/2^{d_R}\in[2^{k_R},2^{k_R+1}).
$$
For $x=x_{j,i}$ use candidates
$$
 v=(2^{d_R}z-1)/3,\qquad z\text{ odd in }P(85),\qquad
 |v/R-u'_i|\le\delta_0 .                                       \tag{4}
$$
The interval for $z$ is inside $[c'Z,C'Z]$. It has center
$3Zu'_i+2^{-d_R}$ and radius $3\delta_0 Z$. Require $z$ to
avoid all earlier partners on its forward path, including date
zero. From an integral $v$ the first odd return is to $z$,
with only even sites in between. From then on the path stays
below $cR\le v$. Thus a partner cannot visit a later one.
The avoidance condition rules out visits in the other direction.

Among (4) and integers $1\le t\le\lfloor R\rfloor$ with
$v$ integral and $v\equiv x\bmod m_0t!$, minimize
$$
             |v/R-u'_i|+1/t .                                  \tag{5}
$$
For fixed $t$ write $m_0t!=2^e q$ with $q$ odd. Integrality
and the congruence are equivalent to
$$
                  2^{d_R}z\equiv 3x+1\pmod{3m_0t!}.
$$
For $t=1$ the binary part holds always once $y$ is large,
since $d_R\ge\alpha$ and $2^\alpha\mid3x+1$. For every
fixed $t$ it holds for all late batches since
$v_2(3x+1)=h_0+jF+ri$. The odd part together with oddness
prescribes one class of $z$ modulo $6q$.

**The minimum exists.** At $t=1$, before excluding earlier
partners, Section 1 gives at least a fixed positive multiple
of $Z$ choices, uniformly over the intervals and classes.
The earlier partners all exceed or equal $cR_0$ and have a
common octave bound depending only on $A$ by the band spacing.
Indeed a dyadic interval is covered by at most
$\lceil\log_A 2\rceil$ intervals of ratio $A$. Apply (3)
at cutoff $C'Z$ to these partners. Taking $y$ large enough
makes their visitors cost less than half the preceding lower
bound at every step. Here $Z$ tends to infinity with $R$,
and $R\ge R_0$ tends to infinity with $y$. Thus a single
threshold on $y$ works for every selection. After this choice
the set in (5) is finite and nonempty at every step. Take
$y$ large enough also that (3) bounds the fraction visiting
the whole set of partners by $d_*/4$ at every cutoff.

**The minima tend to zero.** Fix $t$ and a radius
$0<\delta<\delta_0$. For a fixed finite prefix $\mathcal F$ of
the partners, $P(85)\setminus P[\mathcal F]$ has only finitely
many defects and density at least $3d_*/4$. On the required
class modulo $6q$, Section 1 therefore gives at least
$$
                \frac{d_*\delta}{2q}Z
$$
choices of $z$ at precision $\delta$ for large $Z$. The
coefficient is independent of $\mathcal F$, although the threshold
need not be. Choose $\mathcal F$ long enough that (3) for the remaining
partners at cutoff $C'Z$ costs less than half this bound.
Now let the batch index grow with this prefix fixed.
These choices avoid all earlier partners. This comparison
uses the tail only to bound exclusions, and the minimization
itself uses only past choices. Thus the upper limit of (5)
is at most $\delta+1/t$ for every fixed pair of parameters,
proving the assertion.

In particular $t\to\infty$ along the actual choices, and the
scaled rounding errors vanish. Section 4 gives
$|S_{R_j}E|\to0$ for the incoming residuals after the first
batch. Hence $|u'-z_{\rm in}|\to0$, where $z_{\rm in}$ is
the normalized input tuple of Section 3. Thus $v/x\to1$.
The residuals themselves tend to zero. The identity
$$
 w(u)-w(y)+\sum_{j\ge0}\sum_{i=0}^{D-1}
          \big(w(x_{j,i})-w(v_{j,i})\big)=0                    \tag{6}
$$
holds with absolute convergence, since the rows are $O(1/x)$
and the scales grow geometrically.

## 6. Dynamics and signed sums

Exchange $T$ outputs at each $(x_{j,i},v_{j,i})$ as well as
at $(u,y)$. The pairs are disjoint by the band separation and
the disjointness of $P(5)$ and $P(85)$. Each band or closing
interval has just two changes, and $[X,AX]$ meets at most one.
All changes occur inside $P(1)$. We may take $y$ so large that
$cR_0$ exceeds every site visited up to the first hit of one
from each successful start through $B$, and exceeds $B$ and
128. This preserves all decisions through $B$.

Write $\mathcal X$ and $\mathcal V$ for the sets of $x_{j,i}$
and $v_{j,i}$. The new cycle basin is exactly
$$
 \mathcal C=
 \big(P(y)\setminus(P(u)\cup P[\mathcal X])\big)
                  \ \cup\ P[\mathcal V].                        \tag{7}
$$
Indeed, no $u$ or $x_{j,i}$ visits another such input before
$y$, and the path from $Ty$ cannot return to $y$ since $y>2$
reaches one. A partner's positive path encounters no changed
input by Section 5 and disjointness. Consequently after the
exchanges, $u$ and the $x_{j,i}$ go to one. Each $v_{j,i}$
goes to $y$, and $y$ lies on the cycle of Section 3. Following
the original path up to its first changed site proves (7).
All other starts in $P(1)$ reach one.

The new basin contains $P(v)$ for any one partner $v$ prime
to three. This has positive density by L14132. The remaining
basin contains $P(85)\setminus P[\mathcal V]$, of lower density
at least $3d_*/4$. The two basin indicators and every bounded
$W$-invariant $g$ change along $T$ at only boundedly many sites
per octave. L13806 gives existence of their limiting laws,
hence both densities and the mean and variance of $g$.

Put $a_*=g(y)-g(1)$. At $u$ and $\mathcal X$ the defect
$g(Tn)-g(n)$ equals $a_*$. At $y$ and $\mathcal V$ it equals
$-a_*$. It vanishes elsewhere. Thus (6) gives (1) on the
single changed class and the other classes have no terms.

For a pair $(x,v)$ of odd inputs the two output ratios are
$(3v+1)/(3x+1)$ and its reciprocal. The bands and the choice
of $u/y$ give the strict relative bound at all changes, and
$v/x\to1$ gives the relative limit. Differences of the
exchanged images are multiples of $M$ by the input class
modulo $m_0$. By (5) they are eventually multiples of every
fixed integer.

## 7. Comparing growing prefixes

If there is a first changed input $b'$ at a date $j_0<H(n)$
from a large start $n$, both paths agree through $j_0$ and
$$
 2^{\omega(n)}\le n2^{-j_0}\le b'\le 2^{j_0}n\le n^2,\qquad
 H(n)-j_0\le\log_2 b'-\omega(n).
$$
Here $x/2\le Tx\le2x$. Thus $b'$ belongs to a late balancing
pair at some scale $R\to\infty$, with $cR\le b'\le CR$.
Since $n\ge\sqrt{cR}$, the remaining length is at most
$$
 \log_2 R+\log_2 C-2k_R\le d_R-k_R+O(1).
$$
The two output valuations are $d_R-1$ and $h_0+jF+ri-1$.
The latter is $\log_2 R+O_y(1)$ and eventually exceeds
$d_R-1$. Hence only halvings follow the exchange through
the deadline. The ratio stays equal to the first output ratio
and tends to one. Both residual binary valuations tend
uniformly to infinity. The odd part of any fixed modulus
divides the output difference eventually and continues to
divide it after halving. This proves the prefix conclusions.

For the converse use the divisibility argument of
[[theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three/_proof|L14372, Section 1]].
Suppose parity agreement holds through
$l=\lfloor\log_2 n-C\rfloor$ for all large $n$, and
$Wn/Tn\to1$. For odd $n$ large we have $Wn>n$. Apply the
agreement also at $Wn$. The first $l$ parities under $T$
from $Wn$ and $Tn$ agree, since both match the $W$ path
from $n$ at dates one through $l$. Each common step halves
the difference up to an odd factor, so $2^l\mid Wn-Tn$.
But $2^l\ge 2^{-C-1}n$ and $|Wn-Tn|=o(n)$. Thus the odd
rules eventually agree, and halving was assumed.

For the other obstruction, list the nonzero sites of a
sequence as in the statement in increasing order starting
at $n_1$. If every $[X,2X]$ has at most one, successive
ratios exceed two. The absolute reciprocal tail is strictly
less than $1/n_1$ by geometric summation. It cannot cancel
the first term.

## 8. Passing to the doubling limit

Truncate (7) to batches $j<J$, keeping the closing pair.
Assign $g(y)$ on this truncated set, $g(1)$ on the remainder
of $P(1)$, and $g$ outside $P(1)$. Extend by zero on nonpositive
integers. The resulting $g_J$ is invariant under $T$ except at
finitely many inputs, since each visitor indicator has at most
one defect and $P(1)$ is invariant. Disagreement with $g$ on
positive integers requires a visit to an omitted input.
By (3),
$$
 \eta_J=\sup_{X\ge1}\Pr_X(g_J\ne g)\longrightarrow0.
$$
In particular its natural variance tends to $V$ by boundedness.

At scale $R=(4/3)^i$ each sampled integer has probability
at most $1/R$ and is at most $2R$. Thus the disagreement
probability is at most $2\eta_J$, uniformly in $i$. The
$L^2$ error of the corresponding $D_N$ is at most
$2\|g\|_\infty\sqrt{2\eta_J}$ by the triangle inequality,
also after any conditional averaging by contraction.
Apply L15318 to $g_J$ with the uniform law on $[1,2)$ and
weight $h/2$ on $(0,2]$. First send $N$ to infinity, then
$J$ to infinity. This gives (2) and its unprojected version.
L15318 gives $C(0)=0$ and $C(a)>0$ for $a>0$ since this
weight is nonzero on $(0,2]$. For the indicator of missing
one under $W$, both values have positive natural density
by Section 6. Hence $V>0$.
