---
name: theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/marks
desc: |
  On one interval of integers, transfer opposite prescribed marks
  in several pairs, including a sign observed at a growing date.
  For larger lists use the separation between the two color classes.
  An occurrence for the indicator of missing one forces positive
  leading mass.
tags: []
sources: []
created: 2026-12-26T08:21:23Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/marks

***

The integer comparison in this part of [[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_index|the dilation test]]
uses the finite-place rational Subspace Theorem through the
progression comparison below. We use the notation and estimates
of [the joint survival proof](joint_survival.md), writing
$\theta=\log_2 3$ and $\gamma=1-\theta/2$. All group
multipliers $c_g$ are fixed here.

## 1. One pair or one row per group

Let $n$ be uniform on the integers in $[X,2X)$, $B=\log_2 X$.
Use rows $x_i(n)=c_i3^{a_i}n+b_i$ as on the fair input.
Let $f$ be binary on positive integers, with $f(Tx)=f(x)$
outside a fixed finite set and natural mean $p_f\in(0,1)$.
Extend by zero on nonpositive arguments. Fix the desired
bit of each row. Take $r$ groups of two, with opposite bits
in each pair, and $s_b$ singletons of bit $b$ for $b=0,1$.
Let $E$ denote success on every row. Put
$$
 \mu=[p_f(1-p_f)]^r p_f^{s_1}(1-p_f)^{s_0},\qquad
 P_t=\prod_{\text{pairs }i,j}|H_i(t)-H_j(t)|.
$$
When $P_t$ is evaluated on fair bits, the joint survival proof
gives $W=\lim_t\mathbb E P_t$. For fixed rows we have
$$
       \Pr(E)=(2\sqrt{\gamma/\pi})^r\mu B^{-r/2}W
                       +o(B^{-r/2}).                          \tag{11}
$$
A bounded weight determined by a fixed number of low bits
may multiply both $\mathbf1_E$ and $P_t$ inside the expectations.
Under (2) with $R\to\infty$, $R^2=o(B)$, replace $W$ by
$\prod_{\text{pairs }i,j}|a_i-a_j|$ with error
$o((R/\sqrt B)^r)$ in (11) without weights.

### Comparing on successive intervals

Fix small $\delta>0$ and let $t_*$ be an even integer nearest
to $(1-\delta)B/\gamma$. Use blocks of length
$l=\lfloor\gamma\delta B/(16\theta)\rfloor$, shortening the
last if necessary. For fixed $\delta$ there are boundedly many.
On fair histories through $t_*$ require
$|J_t(x_i)-t/2|\le B^{27/50}$ for every row and date. The cost
of violations is smaller than every inverse power of $B$.

At a prefix of length $t$ put $h=\min_i H_i(t)$. Choose
$0\le\tau<1$ making $z=3^h 2^{-t}n+\tau$ integral on the
prefix class. Use the interval
$$
          \mathcal I=3^h 2^{-t}[X,2X)+\tau,\qquad
          w=\log_2|\mathcal I|=B-t+\theta h
$$
where the length is real. With offsets $U_i(t)$ as in the
joint survival proof the current sites are
$$
 S_i z+I_i,\qquad S_i=c_i3^{H_i(t)-h},\qquad
 I_i=3^{J_t(x_i)}2^{-t}b_i+U_i(t)-S_i\tau .                    \tag{12}
$$
The intercepts are integers by evaluation at any lift. On the
retained prefixes $w\ge\delta B-O(B^{27/50})$ and
$\log_2 S_i=O(B^{27/50})$. Throughout the interval the sites
are $\gg 2^w$, since $c_i3^{a_i}X$ dominates $|b_i|$ and
the offsets are nonnegative.

Read the first block in $n$ itself. Its bits are fair up to
$O(2^{l-B})$ in total variation, and at its end the new $z$
is uniform in one class modulo $3^h$ in $\mathcal I$. After
each class comparison described below, start the next block
with a fresh uniform integer $z$ in the current interval.
Its next $l'\le l$ low bits correspond bijectively to the
possible extensions of the original prefix, since $3^h$ is
odd. They are uniform up to $O(2^{l'-w})$. With child
parameters denoted by primes, the new variable
$$
               z'=3^{h'-h}2^{-l'}(z-\tau)+\tau'
$$
runs over exactly one class modulo $3^{h'-h}$ in the child
interval. Indeed the old $z$ in that branch runs in steps
of $2^{l'}$. Formula (12) at the child is the actual shortcut
update of the parent sites, by equality of the affine maps
on all lifts. During a block no site reaches the finite
exceptions, since $Tx\ge x/2$ and $l<w/2$ for large $B$.

After each block drop count violations. A merged pair then
makes the test impossible, so discard its branch before
comparing classes. On each remaining branch use
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
to replace the class by the full integer interval. In its
notation the log of the integer length is $w'+o(1)$.
The modulus $Q$ is a power of three with
$\log_2 Q\le\theta(l+\min_i a_i)\le\gamma w'/4$ for large $B$,
including the first block. Take $\beta=1/2$ in L14125.
All slopes have log size $o(w')$ and the sites are positive
throughout. At delay $\lfloor w'/2\rfloor$ its upper
comparison applies with margin $1/8$ of the log length.
No site can reach an exception up to this delay, so the marks
are functions of the compared endpoints. The error in mean
is $o(1)$ uniformly on the retained branches.

At every such comparison the total fair mass still under
consideration is $O_\delta((R/\sqrt B)^r)$ by (3), since
the first block has already been read. Thus the sum of
the comparison errors is $o_\delta((R/\sqrt B)^r)$,
with $\delta$ fixed. To see the weighting explicitly,
expand the mean one block at a time, replacing the bit law
by fair weights and the class mean at each surviving child
by its fresh mean. Previous replacements leave precisely
the fair weights for that comparison. A fixed prefix factor
is known after the first block. This procedure never requires
an integer of size $X$ to supply $t_*$ uniform bits at once.

### Terminal marks

At $t=t_*$ drop offsets $U_i(t)>B^{r+4}$ at cost
$o(B^{-r/2})$ by their first moments. Now
$|I_i|\le2^{O(B^{27/50})}$. Take a common uniform real
$u\in[1,2)$ and use $z=\lfloor 2^w u+\tau\rfloor$, at
total variation cost $O(2^{-w})$. Replace the final marks
by
$$
       f\!\left(\left\lfloor c_i 2^{w_0}
                      3^{Y_i(t)/2}u\right\rfloor\right),
       \qquad w_0=B-\gamma t .                                \tag{13}
$$
Indeed conditional on the fractional part defining $z$,
the integer is uniform on consecutive integers up to
endpoint rounding. The new argument is $S_i z$ plus
a fixed integer of modulus at most $S_i+1$. Its difference
from (12) is at most $2^{O(B^{27/50})}$. Both are large,
and the first has uniform low $\lfloor w/4\rfloor$ bits
up to $O(2^{-w/2})$ since $S_i$ is odd. By (4) at gap
zero, failure to merge before a possible exception costs
$O((1+B^{27/100})/\sqrt w)=o(1)$ per surviving history.
A zero difference costs nothing.

Use $y=Y(t)/\sqrt t$ and in (13) replace $Y_i(t)/2$
by $\lfloor y_i\sqrt t/2\rfloor$, exact since $t$ is even.
The joint test averaged in $u$ is bounded. For $y,y'$ in
a fixed compact set its oscillation is
$O_\delta(\|y-y'\|+B^{-1/2})$. In fact two arguments in
one row are related by multiplying the smaller floor by
$3^d$ and adding an integer between zero and $3^d-1$,
where $d\le1+\sqrt t\,|y_i-y'_i|/2$. Fixing the fractional
part of the smaller argument leaves a consecutive interval
of log length $\delta B+o(B)$. Use (4) for
$\lfloor\delta B/4\rfloor$ steps, with normalized intercept
at most one, and sum over rows. This proves the oscillation
estimate. A finite mesh with continuous interpolation on
each compact set therefore permits (1) for these varying
tests. The tail cost is uniform by the bound on $G_t$
from (6), or by marginal moments when $r=0$.

In each integral of (1) put $z_i=\sqrt{t/B}\,y_i/2$.
The transformed chamber density converges in $L^1$ first
as $B\to\infty$ and then as $\delta\downarrow0$, by
continuity of dilation in $L^1$. Approximate the last
density in $L^1$ by finite linear combinations of products
of normal densities of fixed positive variances. Convolution
with a narrow product Gaussian, truncation, and approximation
by finite sums of translates suffice. The test integral for
each product factors conditionally on $u$.

Here we use `tracks_normal_averages` of
`paper/parts/p02_two_starts/several_tracks.tex`. Its exact
input here is that for any fixed normal density $\psi$ of
positive variance and fixed $c_i$,
$$
 \lim_{\delta\downarrow0}\limsup_{B\to\infty}
 \left\|\int_{\mathbb R}\psi(z)
   f(\lfloor c_i2^{w_0}3^{\lfloor z\sqrt B\rfloor}u\rfloor)\,dz
                   -p_f\right\|_{L^2([1,2),du)}=0 .
$$
We have $w_0/B\to\delta$ at fixed $\delta$, and $c_i u$
ranges over a fixed bounded positive interval. Complementing
the test gives the zero bit as well. Thus boundedness gives
$\mu$ times the mass of each chamber in the iterated limit.
The coefficients divided by $R^r$ are bounded by (7) and
(8). The original normalized mean is independent of
$\delta$, so this iterated limit suffices.

For one ordered pair the integral of $y_2-y_1$ against the
two independent standard normals on $y_1<y_2$ is $1/\sqrt\pi$.
Singletons contribute one. Each pair gap in $Y$ is twice
its count gap, and $t/B\to(1-\delta)/\gamma$. Summing over
orders gives (11) and its two variants.

## 2. A common date for the signs

Keep the rows fixed and give each pair an orientation.
Write $D_{i,t}$ for its signed adjusted count difference
and $Z_k=\prod_i\operatorname{sgn}D_{i,k}$ with
$\operatorname{sgn}0=0$. In (11) one may insert $Z_\ell$
in the integer mean and replace $W$ by
$\lim_t\mathbb E\prod_i D_{i,t}$ on fair bits, for any
integer $\ell\to\infty$ with $\ell\le\eta B$ for fixed
$0<\eta<1$.

For fixed $k$ use (11) with $Z_k$. By (7) the fair limit
of $\mathbb E Z_k P_t$ differs from $\mathbb E Z_k P_k$
by $o(1)$ as $k\to\infty$, since $G_k$ is bounded.
The latter expectation is $\mathbb E\prod_i D_{i,k}$.
This already proves the assertion for successive limits.

For the moving observation put $T_0=\lfloor(1+\eta)B/2\rfloor$.
On the actual integer interval all bits through $T_0$ are
uniform up to exponentially small error, and the paths avoid
the exceptional set that long. Thus $E$ requires $S_{T_0}$.
To change $Z_k$ by time $\ell\ge k$ some tested pair must
tie in $[k,\eta B]$, since each gap moves by at most one.
No tie across two different pairs is included.

On $[v,2v)$ cut off at $\eta B$, stop at the first such
tie. Reaching it without a merger costs $O(v^{-r/2})$
by (3) from the original rows. In the fair experiment the
unread variable at this stopping prefix can be changed to
the $z$ in (12), a Haar variable since its slope in the
unread quotient is odd. The new exponents are $H_i-h$,
and the tie persists as an initial tie. Off a set of
probability smaller than every inverse power of $v$,
(2) holds for these new rows with $R=O(\sqrt v\ln v)$.
Indeed impose count errors at most $\sqrt v\ln v$ and
offsets at most $2^{\sqrt v}$ throughout the interval.
The fixed multipliers are important here. Always one can
use $R=O(1+v)$ by the elementary size bound on canonical
prefixes. At least $(1-\eta)B/2-O(1)$ steps remain, so
(9) bounds the scaled cost on this interval by
$$
  B^{r/2}\Pr(S_{T_0},\ \text{a tested tie in this range})
      \ll_\eta v^{-1/8}(1+\ln v)^r+O(v^{-2}).
$$
Here the probability is on fair bits. On the exceptional
prefixes we used their unconditional probability together
with (9) at the larger scale. Summing over $v=2^jk$ gives
$o(1)$ as $k\to\infty$. This controls the change of sign
in the integer mean, and proves the assertion.

### Why the restriction to tested pairs matters

In the fair experiment take two fixed pairs with $W_2>0$,
for instance from [the example modulo four](slopes.md),
Section 6, fixing a sufficiently large exponent there.
Choose an internal order $W$ with $L_W>0$ by (23).
For $0<\alpha<\beta<\eta$ put $v=\lfloor\alpha B\rfloor$
and $w=\lfloor\beta B\rfloor$. With probability $\gg B^{-1}$
both pairs survive to $T_0$ and a designated row in the
first group ties a designated row in the second in $[v,w]$.

Indeed choose nonzero smooth tests $f_1,f_2,f_3$ between
zero and one with compact support inside $W$. Require the
first designated row to be strictly below the second on
the support of $f_1$, and above it on the support of $f_2$.
Test $Y/\sqrt B$ at $v,w,T_0$ respectively, on $S_v$ and
no internal tie from $v$ through $T_0$. This forces the
cross-group tie because the adjusted gap moves by at most
one. For $\tau>0$ write
$$
 K_\tau f(x)=\int_W f(y)
       \prod_g\det[\varphi_\tau(y_j-x_i)]_{i,j\in g}\,dy
$$
with $\varphi_\tau$ the centered normal density of variance
$\tau$. Every two-row determinant is strictly positive for
$x,y\in W$ by comparing the squared distances.

Apply (10) and the antisymmetric extension on $[w,T_0]$,
keeping the earlier tests and no-tie condition through $w$
as prefix weight. This replaces $f_3$ with
$K_{(1+\eta)/2-\beta} f_3$ at $w$ and drops the no-tie
condition on that last interval, at cost $o(B^{-1})$.
The time rounding changes the kernel by $o(1)$ uniformly
on compact sets, by continuity. Apply the same argument
on $[v,w]$ to the smooth compactly supported product with
$f_2$. By (1) the remaining mean multiplied by $B$ has a
positive limit, since
$f_1 K_{\beta-\alpha}(f_2 K_{(1+\eta)/2-\beta} f_3)$ is
positive on an open subset of $W$. This proves the lower
bound. At a single terminal date (1) gives negligible
scaled mass on any such cross-group equality.

## 3. More than two rows

Give each row a specified bit $w_i$. Call a group active
if both bits occur and put $r$ equal to the number of active
groups. Let $s_b$ count the remaining groups of bit $b$.
For an active group let $F_g(y)$ be the distance between
the closed intervals spanned by its two sets of coordinates.
Equivalently, with $A,B'$ its color classes, put
$$
 F_g(y)=(\min_A y-\max_{B'} y)_+
                    +(\min_{B'}y-\max_A y)_+,\qquad
 F(y)=\prod_{g\ \mathrm{active}} F_g(y).
$$
In (11) the fixed-row coefficient is now
$$
                W_w=\lim_t\mathbb E F(H(t)).                  \tag{14}
$$
In the moving version use $F(a)$ in place of the initial
product. Both statements use the same $\mu$ as before
with the new group counts. Reversing all bits in a group
leaves its width unchanged.

For fixed rows, expose a fixed prefix of length $s$. A
merger between colors precludes the test for large $X$
and sets the width product to zero thereafter. If the
merger blocks in each group are exactly its nonempty
color classes, keep one representative per class. The
width product then agrees forever with the pair product,
including after a later merger. On this prefix $n=b+2^s v$
with $0\le b<2^s$ the new rows at $s$ are
$$
             c_i3^{H_i(s)}v+T^s x_i(b).
$$
Use (11) at scale $X/2^s$, allowing $O(1)$ endpoints.

All other surviving prefixes have mass $O(s^{-(r+1)/2})$.
Select two unmerged rows per active group and either an
additional pair in an inactive group or a triple in place
of one active pair. Apply (3) and sum over finitely many
choices. To control the scaled cost, choose one fixed
opposite-color pair per active group. The width is bounded
by its gap. The common Haar change (12) at $s$ gives scale
$R=O(\sqrt s\ln s)$ off superpolynomial exceptions and
$R=O(1+s)$ always, as in Section 2. The conditional expected
limsup, meaning $\limsup_t\mathbb E[F(H(t))\mid\mathcal F_s]$,
is $O(R^r)$ by (7) and (8) on these pairs. The limsup of
the conditional integer probability times $B^{r/2}$ is
also $O(R^r)$ by requiring their survival through
$\lfloor B/2\rfloor$ steps and using (3) on the fair
continuation. For fixed $s$ the low bits to that date
are uniform up to $O_s(2^{-B/2})$ even on the prefix.
For $r=0$ both bounds are one. Thus the unaccounted
cost is $O(s^{-1/2}(1+\ln s)^r)+o(1)$. Sending $s$ to
infinity proves convergence in (14) and the formula.

For moving rows use $t=\lfloor B/2\rfloor$ directly.
For any selected pair per active group, survival of all
these pairs together with a final tie or a strict order
opposite to any one weak initial order has probability
$o((R/\sqrt B)^r)$. This is (1) and (8) on the selected
pairs, also when a pair starts tied. A triple in place of
a pair costs $O((R/\sqrt B)^{r+2})$ by (3). An extra
inactive pair costs $O((R/\sqrt B)^{r+1})$.

If one initial width vanishes, strict separation there
at $t$ would require a reversed order or an initially
tied opposite pair. Without separation one has a tied
opposite pair or at least three blocks, since a merger
between colors precludes success. These events have the
bounds just given. Otherwise choose in each active group
the highest row of the lower class and lowest row of the
upper class by initial count. Apply (11) to these boundary
pairs and one representative per inactive group. Off the
same small events each active group has just the two
boundary blocks in their original order. If another row
of the lower class joins the upper block, it has reversed
its weak initial order relative to the lower representative.
These two rows survive, as do the other groups' boundary
pairs, so the bound applies to that selection as well.
The upper side is identical with the order reversed.
Every inactive group has just one block outside the
extra-pair event. Thus the full and representative tests
agree to the required precision. This proves the claim,
including $r=0$.

## 4. An occurrence at one integer

For fixed positive integral slopes and integral shifts,
group slopes by their parts prime to six. Reduce an even
slope $A$ by applying one shortcut step to $An+b$. This
gives slope $A/2$ or $3A/2$ according to the parity of
$b$, with shift $Tb$. Repeat to obtain the rows above.
The operation preserves the indicator $G$ of missing one
on every positive argument, and a mark for large $n$.
The limit from (11) and (14) also holds for uniform
positive $n\le X$, ignoring inadmissible inputs. Sum
over dyadic intervals down to $\sqrt X$, using the fixed
row bound for the geometric tail, and drop the remaining
$O(\sqrt X)$ starts.

Suppose a word for $G$ occurs at one integer $n_0$ with
all arguments positive. Then $W_w>0$. Indeed prescribe
$n=n_0+2^h v$. At date $h$ the lifted rows have exponents
$H_i(h)$ from $n_0$ and translations $T^h x_i(n_0)$.
They satisfy (2) at $R=h$. A visitor has adjusted count
$h/2+O(1)$, and by the [odd frequency bound](_proof.md)
a miss exceeds this by at least $\epsilon h$ for all
large $h$, with a common $\epsilon>0$ for the finite
list. Thus $F(H(h))\gg h^r$.

Use any positive-variance binary mark to compare the
fixed and moving formulas on the lifted list. For example
the indicator of visiting five has this property by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
at $5$ and $85$, since $5$ goes to $8$ and $85$ to $128$,
with disjoint predecessor sets. For fixed $h$ the lifted
coefficient $W^{(h)}$ exists. For each successive $h$
choose $X$ so large that the fixed-row scaled error is at
most $1/h$ and $h^2/\log_2 X\le1/h$. The moving formula
on this sequence gives
$W^{(h)}=F(H(h))+o(h^r)$. Conditioning the nonnegative
width on this one prefix gives $W_w\ge2^{-h}W^{(h)}>0$
for sufficiently large fixed $h$.

If a least miss $m$ exists, $G$ has density strictly
between zero and one by L14132 at $1$ and $Tm$.
Indeed $m$ is odd, $Tm$ is prime to three, and all
its predecessors miss one. Thus every word for $G$
on the fixed forms either never occurs or has the full
positive leading term of (11). This also gives the
positive leading term for any positive-variance binary
mark on the same word, or with whole groups complemented.

## 5. Adjacent offsets

The least miss $m$ is odd and greater than one. Both
$m-1$ and $m+1$ visit one, the first by minimality and
the second by halving. For each of $r$ distinct fixed
positive multipliers $c_i$ prime to six, take the three
arguments
$$
                 2^h c_i n+m+j,\qquad j=-1,0,1.
$$
Require either $010$ or $101$ in that order for $f$,
with a prescribed choice in each triple. If $h\to\infty$
and $h=o(\sqrt B)$, the probability is asymptotic to
$$
       \left(2\sqrt{\gamma/\pi}\,p_f(1-p_f)
                    \frac{J_h(m)-h/2}{\sqrt B}\right)^r .
$$
The first $h$ steps avoid the finite exceptions, and
the three adjusted counts at the restart are the three
ordinary counts at the offsets. The two outer counts
are $h/2+O_m(1)$. The sites of $m$ stay at least $m$ by
minimality. Multiplying step ratios gives
$2^h\le (3+1/m)^{J_h(m)}$, so $J_h(m)-h/2\gg h$.
Thus each width is $J_h(m)-h/2+O_m(1)$, and the moving
formula in Section 3 gives the equivalent. For a fixed
center where all three offsets visit one, the probability
is $O(B^{-r/2})$.
In that case all counts differ from $h/2$ by $O(1)$
and the translations are bounded. Absorb the common
power of three into a fair input and use (3) for one
opposite pair per group on the next $\lfloor B/2\rfloor$
bits of $n$.

Keeping the center fixed matters. With center $2^h$,
the three counts are $h,0,\lceil h/2\rceil$ from the
residues $-1,0,1$ modulo $2^h$. The center visits one,
yet the same proof gives the displayed equivalent with
$h/2$ in place of $J_h(m)-h/2$.
