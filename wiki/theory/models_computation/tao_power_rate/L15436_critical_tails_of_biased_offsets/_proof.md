---
name: theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_proof
desc: |
  Cut at a drift maximum. A real bound controls multiplicity,
  and the tilted binary meeting estimate separates two large
  first branches.
tags: []
sources: []
created: 2026-12-26T08:01:36Z
updated: 2026-12-26T08:07:28Z
---

# theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_proof

***

For [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|L15436]]. We first prove (2) when
$\theta>\log_3 2$. The [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/renewal|tail argument]]
uses (2) only for the stronger conclusions in that range.

## 1. Cutting a word

With $H=|w|$, $d=d(w)$, set $a(w)=3^dP(w)$,
$G(w)=3^d2^{-H}$, $D(w)=2^H Y(w)$, and
$[w]=Y(w)+3^d\mathbb Z_3$. A remaining offset $v$ gives
$Y(w)+G(w)v$ after prefixing by $w$. On $[w]$ write
$T_w y=(2^H y-D(w))/3^d$. The probabilities

$$
                   Q(w)=3^{-d}a(w)^r
$$

are those of independent bits of bias $\theta$. Under $Q$
the mean log multiplier per bit is $\nu>0$ and under $P$
it is $B'_1<0$. Choose irrational
$\max(p,\log_3 2)<x<\theta$. Put $L(w)=d-xH$.

All partial sums of $L$ are distinct. A record is a prefix
whose maximum is attained at its end, including the empty
word. Under $P$ the infinite walk has a unique maximum
including time zero. After that cut all nonempty partial
sums are negative. The latter event $E_-$ for a fresh walk
has probability $c_->0$. Indeed a small positive exponential
of the walk is a supermartingale. After a long initial run
of zeros the probability of reaching zero again is strictly
below one. Let $h$ be the offset density conditional on $E_-$.
It exists since the conditional law is dominated by
$c_-^{-1}f\,du$. We use the
[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/negative_walk|extra moment estimate]]
$h\in L^u$ for some $u>r$.

For a record the count of each suffix of length $j$ is at
least $xj$. Thus for a prefix through $i$,

$$
 G(w_{1:i})/G(w)\le(2/3^x)^{H-i},\qquad
 Y(w)=\tfrac13\sum_{i:w_i=1}G(w_{1:i})\le C_x G(w).
$$

At fixed $H,d$ distinct words have distinct integer $D(w)$
by successive valuations at two. Records compatible with a
prescribed root have the same residue of $D(w)$ modulo $3^d$.
Since $0\le D(w)\le C_x3^d$, their multiplicity is $O_x(1)$.

## 2. A bound uniform in the stopping collection

The maximum decomposition gives

$$
 f(y)=c_-\sum_{w\ \mathrm{record}}a(w)
                              \mathbf1_{[w]}(y)h(T_w y).
$$

The empty word belongs to branch $A$ since $E_-$ forces
initial zero. Otherwise classify by the first bit of $w$.

For a prefix-free collection as in the statement, cut each
word at its own maximum. At a fixed record the allowed suffixes
are prefix-free and have all positive-date sums negative.
For each such suffix append an independent path in $E_-$.
The resulting disjoint events are contained in $E_-$ for
the suffix process and have conditional probabilities precisely
the original suffix weights. This includes an empty suffix.
The sum of their weighted Haar ball densities therefore
has mass at most one and $L^v$ norm at most $v\|h\|_v$
for $1<v\le u$. Indeed a nonnegative test integrates to
at most its trit maximal function integrated against $h$,
as in [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/approximation|the variable-depth comparison]].
Use monotone convergence for a countable collection.
At an empty record a nonempty stopped word again starts with
zero. This proves the same first-bit split in both settings.

For either sum, let $g_{H,d}$ be any portion at records of
fixed length and count. Bounded multiplicity, change of
variables, and the suffix bounds give, for $1\le v\le u$,

$$
 \|g_{H,d}\|_v^v\ll_{v,p}
          a_{H,d}^{v-r}\Pr(\operatorname{Bin}(H,\theta)=d),        \tag{3}
$$

where $a_{H,d}=q^{H-d}(3p)^d$. In particular the sums have
uniformly bounded $v$th moments for $1<v<r$. The sum of
norms at length $H$ is at most a constant times
$(H+1)^{1-1/v}B_v^{H/v}$ by Hölder and the binomial theorem.

## 3. Localization at a high value

Let $M=\ln T$ tend to infinity. Retain records satisfying

$$
 (1-\delta)M\le\ln a_{H,d}\le(1+\delta)M,\qquad
                      |d-\theta H|\le\delta M                     \tag{4}
$$

for small fixed $\delta>0$. The discarded sum exceeds $T/2$
on a set of measure $O_\delta(e^{-(r+\eta_\delta)M})$ for
some $\eta_\delta>0$. To verify this use (3) separately
on three parts, applying the triangle inequality before
Markov's inequality. Fix $C_1>4/\nu$.

* Below the multiplier window use $v=u>r$. Up to $C_1 M$
  the sum of norms is bounded by a polynomial in $1+M$ times
  $\exp((u-r)(1-\delta)M/u)$. Beyond that the tilt probability
  in (3) is exponentially small in $H$ by the positive drift.
* Above the window use $v=1$. The corresponding exponential
  factor is $\exp(-(r-1)(1+\delta)M)$. For $H>C_1M$ either
  the probability is exponentially small in $H$ or
  $\ln a_{H,d}\ge\nu H/2\ge(1+\delta)M+\nu(H-C_1M)/2$.
* For the remaining atypical counts use $v=r$. Their tilted
  probabilities decay exponentially in $M$ up to $C_1 M$
  by the bounded independent sum estimate, and exponentially
  in $H$ thereafter by the multiplier restriction.

Since $\ln a_{H,d}=\nu H+(d-\theta H)\ln(3p/q)$, retained
records have

$$
 H=M/\nu+O_p(\delta M),\qquad d=\theta M/\nu+O_p(\delta M).
$$

If both branches exceed $T$ outside the discarded set, the
same root admits two such records with different first bits.

## 4. Passing to an exact meeting

Trim the larger count to the smaller one by ending at the
corresponding one, leaving equal counts unchanged. A removed
suffix of $k$ ones has length at most $k/x$, so both prefixes
still satisfy the last two estimates and have log multiplier
$M+O_p(\delta M)$. Their first bits survive. The low $d$
trits agree at the common count $d$. Trimming cannot increase
$Y$ and changes $G$ by at most a factor $\exp(O_p(\delta M))$.
Thus both numerators divided by $3^d$ are
$O_p(\exp(O_p(\delta M)))$, even if a prefix is no longer
a record.

Call the prefixes $w,v$ of lengths $H,H+l$ in increasing
order. Then

$$
 0\le l\ll_p\delta M,\qquad
 z=\frac{2^l D(w)-D(v)}{3^d}\in\mathbb Z,\qquad
                     |z|\ll_p e^{O_p(\delta M)} .
$$

For an integer $s$ with shortcut parities the reverse of $w$,

$$
 \frac{3^d s+D(w)}{2^H}
       =\frac{3^d(2^l s+z)+D(v)}{2^{H+l}}.
$$

Divisibility on the right forces the parities of $2^l s+z$
to be the reverse of $v$. Indeed each such parity string
specifies one initial class, since the next bit is flipped
on changing the start by the corresponding power of two,
and the displayed divisibility specifies one class by the
odd slope. The terminal states agree and the last parities
differ.

At fixed $H,l,z$ each class $s\bmod 2^H$ determines both
strings. Apply [[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_proof|the binary estimate of L14028, Section 2]]
at $\theta>\log_3 2$. It gives
$\sum\sqrt{Q(w)Q(v)}\ll_p e^{-c_pH}$ uniformly in those two
integer parameters for the retained classes. Since
$Q(v)=(1-\theta)^l Q(w)$, each compatible pair costs Haar mass

$$
 3^{-d}=a(w)^{-r}(1-\theta)^{-l/2}\sqrt{Q(w)Q(v)}.
$$

Take the union over distinct prefix pairs. There is no need
to count how many original records gave each pair. The choices
of lengths and counts are polynomial in $1+M$, and of $z$
at most $O_p(e^{O_p(\delta M)})$. The total mass is bounded by

$$
 (1+M)^{O(1)}\exp(-rM-c_pM/\nu+O_p(\delta M)).
$$

Fix $\delta$ small enough. With the discarded set this gives
a power saving over $T^{-r}$, uniformly in the collection.
Thus $\min(A,B)$ has a moment above $r$. Use
$AB\le f\min(A,B)$ and Hölder with the minimum in an exponent
above $r$ and $f$ in one just below $r$ to get (2), decreasing
$\xi$ if necessary. Indeed $f(1+f)^{r-2+\xi}\le(1+f)^{r-1+\xi}$.
Also $\Phi(v,w)\ll_r\min(v,w)(v+w)^{r-1}$, so these cross
terms are uniformly bounded in $L^{1+\epsilon}$ for some
$\epsilon>0$.
