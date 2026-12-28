---
name: theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_proof
desc: |
  Compare with a sparse set of first landings away from
  the boundary. Near the boundary retain the initial
  slope maximum, remove an odd progression, and compute
  the signed contribution by a change of measure.
tags: []
sources: []
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_proof

***

For [[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_index|L15645]] we use the first-visit estimates of
[[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof|L15643, proof §§1–3]]. All logs are binary
except $\ln$. The notation $b=\log y+h-\theta k$ always
refers to the current time and odd count.

## 1. A dense set of targets

Let $A_Y$ be the set of first sites in $D_Y$ reached
from starts through $\lfloor L\rfloor$, omitting misses.
A crossing from below lands in $[Y,3Y/2)$, since the
previous site is at most $Y-1$. Thus $A_Y$ satisfies
the octave quota of L15643. This auxiliary set is used
only for the proof.

Use the source $E_y(r,j)$ of (3) in the cited proof
for $D_Y$ and for $A_Y$, with $b'=\log y+r-\theta j$.
The convolution with $p_n(l)=2^{-n}\binom nl$ follows
by iteration for either set. We take the kernel to be
zero for impossible indices. Also
$$
                      x\le 2^b\le C x                          \tag{4}
$$
at a first hit, since the path is distinct through entry.
On $b'\le K$ for fixed $K$ both sources agree for all
sufficiently large $Y$, extending the sparse one by zero
elsewhere. Each of their three terms can use only starts
through $2^{K+1}$, whose first crossings are included.

For the dense set define
$$
 V_\ell=\sum_{y,r,j:\ \ell\le b'<\ell+1}|E_y(r,j)|
$$
over all its sites. By (4) this is $O(1)$ on each strip,
since the starts are comparable with $2^\ell$ and each
gives at most three terms. For $0\le\ell\le L$ and every
fixed $N$ we have
$$
         V_\ell\ll_N (1+\ell)^{-N}+2^{\ell-L}.                 \tag{5}
$$
To prove this, compare the distribution of first-hit triples
for starts in a subinterval of $[c_0 2^\ell,C_0 2^\ell]$
with the sum of two distributions. Use the interval
scaled by $1/2$ with dates shifted by one, and the interval
scaled by $3/2$ with both indices shifted by one and
weight $1/3$. Normalize counts by $2^{-\ell}$. Take
$d=\lfloor\ell^{1/8}\rfloor$. If the test uses the state
and total odd count after $d+1$ steps, including the
initial shift on the comparison side, the error in total
variation is $O_N((1+\ell)^{-N})$ by
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, proof §1]]. In detail subtract the two
cumulative comparisons, matching the normalization up
to $O(2^{-\ell})$ from rounding. Their proof applies
with the common $d$ since both log heights are $\ell+O(1)$
and $d$ is asymptotic to their eighth roots. A test taking
the first landing from that state onward is allowed,
including a miss.

The true label can differ only if a crossing already
occurred by this short delay. The elementary affine formula
gives $T^i x\le 3^{J_i}2^{-i}(x+2^i)$, so a crossing
requires
$$
             \max_{i\le d+1}3^{J_i}2^{-i}\gg 2^{L-\ell}.
$$
This includes immediate hits and applies on both scaled
intervals. The parity words on the full range have fair
normalized counts up to a constant factor and total error
$O(2^{d-\ell})$ by the parity bijection. Under fair bits the
slope is a nonnegative martingale of mean one. Stopping
at the first crossing gives an upper bound $O(2^{\ell-L})$
for the cost. Bounding by the full range works on every
subinterval. Partial summation for $1/x$ now costs a
constant and gives weights $1/(2x')$ at either scaled
input $x'$. Taking $c_0$ small and $C_0$ large in terms
of (4) covers every start in the three terms on the strip.
This proves (5).

For a nonzero kernel $n=h-r$, $l=k-j$ we have
$$
             p_n(l)\le\min(1,2^{b-b'}),                       \tag{6}
$$
since $2^{\theta l-n}p_n(l)$ is a binomial probability
with bias $3/4$. Also
$\sqrt{b/\gamma}\,p_n(l)\ll\sqrt{1+|b'|}$ by $n\ge b-b'$.
Thus the sparse tail at $b'>K$ costs $o_K(1)$ by
L15643 (3) in the proof. For the dense tail the first
term of (5) gives this same bound. For the second term
through $L$ and the $O(1)$ bound above $L$, take
$b_*=L-a\log L$. The cost by (6) is at most
$$
       O\big(\sqrt L(1+L-b_*)2^{b_*-L}\big)=o(1).
$$
Indeed sum $2^{\ell-L}$ geometrically through $b_*$,
allow $O(2^{b_*-L})$ per strip up to $L$, and sum
$2^{b_*-\ell}$ above it. These estimates cover the sum
of the coordinate suprema since each source entry uses
the same majorant for every admissible pair.

## 2. Identifying the masses

In each fixed escaping component $C$ all starts through
any fixed $M$ in that component eventually cross first at
$y_C(Y)$. They join the path of the least member at fixed
dates before the crossing. In particular $y_C(Y)$ belongs
to $A_Y$ eventually and is also their first site in $A_Y$.
A fixed start that eventually repeats has no crossing once
$Y$ is large. It follows from [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof|L15643, proof (5)]]
that the summed first-label density on the other sites
of this fixed escaping component is $o(1)$, and likewise
on each fixed eventually periodic component.

The visitor density at $y_C(Y)$ tends to $d_C$ by the
finite-minima argument in §3 of that proof. The total
density entering $A_Y$ from this component lies between
that visitor density and $d_C$. Hence
$$
                   \sum_y |d_{A_Y,y}-d_Y(y)|\to0
$$
by summability of the component densities, with the sparse
mass extended by zero. The Gaussian shift $\Delta_y$ from
L15643 uses the least visitor to $y$ independently of
the set. Thus (7) there and §1 here give (1).

## 3. Keeping the first part of the path

We turn to (2). Fix $h$ in the stated window, put
$k=k_R(h)$, and note
$$
                  b=L-\log R+O(1),\qquad x\asymp Y/R
$$
by (4). Take $m=\lceil2048\log L\rceil$. For each binary
word $w$ of length $m$ write $j_i$ for the number of ones
through $i$ bits, and set
$$
 M_i=3^{j_i}2^{-i},\quad M^*=\max_{0\le i\le m}M_i,\quad
 j=j_m,\quad W=M_m,\quad q=3^j .
$$
Its first bit $w_1$ is the input parity. Discard words
with $|j/m-1/2|>1/20$. By the binomial bound and parity
bijection their cost in the norm of (2) is at most
$$
       O\big(\sqrt L\,R(2 e^{-m/200}+2^m R/Y)\big)=o(1).
$$
Here each start has just one first record, so its absolute
weight bounds its cost summed over all labels and dates.
On the retained words $W\le L^{-100}$ and $2^m,3^m,W^{-1}$
are at most fixed powers of $L$.

The word maps its input class modulo $2^m$ bijectively
on the full integer line to one residue of $z=T^m x$
modulo $q$. The affine formula gives
$$
    z=Wx+O(3^m),\qquad T^i x=M_i z/W+O(L^{O(1)})\quad(i\le m).
$$
For this $j$ let $\mathcal Z_{y,h,j}$ be the set of starts
$z$ with first visit to $D_Y$ at $y$ with time $h-m$ and
count $k-j$. Its log height is $b+\log W$. Throughout
these sets, by (4),
$$
                             z\asymp WY/R .                    \tag{7}
$$
In particular all preimages in the prescribed word are
positive. An earlier hit in that word is excluded by
$M^*<YW/z$, up to an error interval of length at most a
fixed power of $L$ per inequality in $z$. Including date
$m$ in the maximum is harmless since (7) forces $z<Y$.
The number of exceptional integers summed over words
and inequalities is polynomial in $L$. For each word
and $z$ there is only one first record. These changes
and replacing $Y/x^2$ by $YW^2/z^2$ cost $o(1)$ in (2),
since $x\asymp Y/R$ and the additive error in $x$ is
polynomial in $L$.

## 4. Removing the residue without losing the crossing

On (7) cut down by $z<YW/M^*$ replace the prescribed
residue by weight $1/q$. First use labels obtained by
looking for the first visit at or after
$t=\lfloor L/4\rfloor$, retaining both clocks up to $t$.
For subintervals of length at least $Y^{1/2}$ the
individual residue assertion in [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] gives total
variation cost $O_N(L^{-N})$ for every $N$ on probability
laws. Indeed $q$ is polynomial in $L$ and $t$ exceeds
a fixed positive fraction of the binary log length.
To compare counts multiply by length divided by $q$,
allowing endpoint rounding. For shorter intervals use
the trivial $O(Y^{1/2})$ bound on counts. Partial summation
with $YW^2/z^2\ll R^2/Y$ gives an error per word
$$
           O_N(R\,2^{-m} L^{-N}+R^2/\sqrt Y)
$$
before the factor $\sqrt{L/\gamma}$.

For the true label, restore possible earlier hits on the
full interval (7) on both sides. The parity words through
$t$ steps are fair up to $O(q2^t R/(WY))$ in total variation,
also on the class since $q$ is odd. Its interval has lower
endpoint much larger than $2^t$. The same slope argument
as in §1 gives probability $O(W/R)$ plus the exponentially
small rounding cost for reaching $Y$ by date $t$.
The error in weighted counts is therefore
$O(2^{-m} W)$ per word plus exponentially small errors.
This is negligible even after summing the words and
multiplying by $\sqrt L$.
All these comparisons are in total variation over the
full record. For each fixed word a remaining record can
contribute to at most one pair $y,h$, since its date fixes
$h$. Hence the long range of allowed dates incurs no factor.

For a fair word define
$$
 \psi_{m,j}(v)=\mathbb E\big[(-1)^{w_1}[M^*<v]\mid j_m=j\big].
$$
Using $YW^2/(q z^2)=2^{-m}v/z$ with $v=YW/z$, the resulting
formula is
$$
 S_y(h)=
  \sum_{|j/m-1/2|\le1/20}p_m(j)
    \sum_{z\in\mathcal Z_{y,h,j}}\frac{v\psi_{m,j}(v)}{z}
         +\text{error},                                      \tag{8}
$$
where the error tends to zero in the scaled norm of (2).
Throughout the sum $v\asymp R$ and
$L-O(\log L)\le b+\log W\le L-2\log L$. Thus (1) applies
to the inner sums without $v\psi$, bounding their scaled
norms uniformly in the retained $j$. We may now discard
$|j/m-1/2|>m^{-1/3}$ at cost $O(R\exp(-2m^{1/3}))$.

## 5. The parity factor

Uniformly in the remaining range and $v\asymp R$,
$$
                         v\psi_{m,j}(v)\to C_*/2.              \tag{9}
$$
Indeed through $n=\lfloor(\ln m)^2\rfloor$ bits a word
conditioned on $j_m=j$ differs from fair bits in total
variation by $O(n^2/m+nm^{-1/3})$, by sampling with
replacement and changing the bias. For either process
the probability of reaching $v>1$ after $n$ is exponentially
small in $n$ through the end of the conditioned word, or
forever for the fair process. Reaching it at $i$ requires
$j_i/i\ge1/\theta$. For sampling without replacement the
usual exponential moment upper bound follows by expanding
$\mathbb E(1+s)^{j_i}$ for $s>0$. The probability of ones
at any specified $a$ positions is at most $(j/m)^a$.
Sum the resulting binomial tails in $i$. Both costs are
$o(1/R)$ because $R\asymp m^{1/4}$.

For infinite fair bits put $P(v)=\Pr(\sup_i M_i\ge v)$.
The unconditioned expectation replacing $\psi$ is
$\tfrac12(P(2v/3)-P(2v))$ by the first bit. Thus (9)
follows from $vP(v)\to C_*$, proved below. Insert (9)
in (8) using the uniform norm bound from (1). The excess
in the remaining record differs from $2k-h$ by $m-2j$
and its log height differs from $L$ by $O(\log L)$.
Both perturbations cost $o(1)$ in the scaled Gaussian
estimate since $\phi'$ and $u\phi'(u)$ are bounded and
$\sum_y d_Y(y)\le1$. Summing $p_m(j)$ now gives (2).

## 6. The overshoot

Change the odd probability to $3/4$, denoting the new
law by a star. The likelihood ratio through $i$ is $M_i$.
The walk $S_i=\log M_i$ has positive drift under this
law. For the first time $T_u$ with $S_i\ge u>0$,
summing over crossing words yields
$$
                 2^u P(2^u)=\mathbb E_*2^{-(S_{T_u}-u)} .
$$
The successive strict record increments are independent
with law $\mu$ of the first strictly positive height $Z$
under the starred law. Here $0<Z\le\theta-1$.

For completeness the renewal measure
$U=\sum_{n\ge0}\mu^{*n}$ has uniformly bounded mass on
unit intervals. Restart upon reaching the lower endpoint
and bound the expected number of renewals through height
one by the expected time to a fixed number of increments
larger than a fixed positive threshold of positive
probability. Thus every sequence of translates
$U(u+\cdot)$ as $u\to\infty$ has a vaguely convergent
subsequence, by weak compactness on bounded intervals
and a diagonal selection. Its limit $V$ satisfies
$V=V*\mu$ by bounded support of $\mu$.

For any real continuous compactly supported $f$, the
bounded continuous function $g=V*f$ satisfies
$g=g*\mu^{*n}$. The law $\mu$ has atoms at
$a=\theta-1$ and $b=2a-1$ from an odd step and an even
step followed by two odd steps. The total variation
distance of $\mu^{*n}$ from its translate by $a-b$
tends to zero. Condition on which increments take these
two values and on the values of the others. The remaining
binomial law differs from its unit translate by at most
twice its largest atom, tending to zero as the number
of retained increments grows. Therefore $g$ has period
$a-b$. At a maximum the averaging equation forces the
same maximum after subtraction of $a$, hence after every
such subtraction. Since $a/(a-b)$ is irrational, $g$ is
constant. This for all $f$ implies $V$ is a constant
multiple of Lebesgue measure.

Count the unique crossing of $u$ by the strict records,
$$
                   \int_{s<u}\Pr_*(Z\ge u-s)\,U(ds)=1 .
$$
The test in $u-s$ has bounded support and only countably
many possible discontinuities. Thus the constant in
every limit is $1/\mathbb E_*Z$. Replace that test by
$\mathbb E_*[2^{-(Z-v)}[Z\ge v]]$ at $v=u-s>0$. Integration
gives the limit $(1-\mathbb E_*2^{-Z})/(\ln(2)\mathbb E_* Z)$,
which lies in $[2/3,1]$ by the overshoot bound. This proves
the assertion used in §5.

## 7. Attaining the peaks

At $k_L(h)$ we have $b=L-\log L+O(1)$ so (1) applies,
for example with $a=3/4$. At $k_R(h)$ use (2).
Both give the upper estimates in (3) by $\phi\le\phi(0)$.
Fix an escaping component with least member $m$ and
first crossing date $t$ at $y_C(Y)$. For large $Y$ this
site is in the specified range and $m$ is its least visitor.
By (4),
$$
              \Delta_{y_C(Y)}
                   =(2/\theta-1)t+(2/\theta)L+O_m(1).
$$
For $s=L$ or $R$, take $h=t+\lfloor(L-\log s)/\gamma\rfloor$.
Then $2k_s(h)-h-\Delta_{y_C(Y)}=O_m(1)$. This date is
admissible. Indeed the distinct sites before crossing lie
below $Y$, so $t\le10Y^{19/20}$ by the elementary bound
in [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] with $H_2(1/\theta)<19/20$. To check the exponent,
$3^{200}<2^{317}$ gives $1/\theta>200/317>1/2$.
Binary entropy decreases there, and $H_2(200/317)<19/20$
by the integer comparison
$317^{6340}<2^{6023}200^{4000}117^{2340}$. Also $h\ge L$
eventually. The Gaussian therefore tends to its peak
on each fixed component. The component densities sum
to one over both types and crossing sites from different
components are distinct. Finite exhaustion proves both
first-norm limits, and positivity of the density of each
escaping component gives the claimed positive peak.
