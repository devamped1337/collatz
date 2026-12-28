---
name: theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/_proof
desc: |
  Skip one comparison interval, then divide late
  frequencies before reading the last bits. Smooth
  the future sites with the counts held fixed.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/_index|statement]]
and binary logs throughout. We give the details of the
change to the argument of *Low frequencies of joint
counts* in the paper's *Macroscopic shifts and residue classes*.

## 1. Two inputs to the comparison

A word of $t$ parities fixes a residue modulo $2^t$.
Indeed, after $h$ steps, changing the input by $2^h u$
preserves the prefix and adds $3^{J_h}u$ to its site.
This follows by composing the affine branches and
shows that the next bit toggles the next parity.
Thus uniform bits give independent fair parities.
The same calculation works for rational numbers with
odd denominator, reading parity modulo two.

Compare a state with its translate by $D=u/3^v$ for
integers $u,v$ with $v\ge0$. With the first state
uniform modulo $2^h$, the probability of failing to
agree in both site and count after $h$ steps is
$$
 \ll \sqrt{(1+v+\log(2+|u|))/h}.                    \tag{5}
$$
This is *The pair lemma, T2* from the paper's
*Two paths on common bits*, at initial gap zero.
Here its denominator cost is at most $\sqrt v$.
For $D=0$ there is no failure. The event depends
only on the $h$ low bits, since a change by $2^h$
preserves both counts and, if they agree, changes
the two sites equally. This justifies taking integer
lifts even after earlier rational translations.
For $v=0$ the integer upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
suffices.

We also need *Occupied cells* from the same paper
in *Macroscopic shifts and residue classes*.
Here is its proof to specify the finite-place input.
Let $D$ now be a positive length and $c_0,\ldots,c_{D-1}$
integers of modulus at most three with $c_0\ne0$ and
$$
 \left|\sum_{a=0}^{D-1}4^{D-1-a}3^a c_a\right|
 \le 2\cdot3^D.                                      \tag{6}
$$
For a fixed integer $P\ge10^5$ divide the positions
from $\lceil D/10000\rceil$ through $D-1$ into cells
of length $\lceil D/P\rceil$, shortening the last.
For all sufficiently large $D$ at least $1/12000$
of the cells contain a nonzero digit.

Order the nonzero terms by increasing exponent of
four. Split at gaps greater than $D/P$ into at most
$P+1$ groups. For first and last exponents $a_i,b_i$
and width $w_i=b_i-a_i$, each group sum has form
$$
 x_i=4^{a_i}3^{D-1-b_i}u_i,\quad
 0<|u_i|\le12\cdot4^{w_i},\quad \nu_2(u_i)\le1 .
$$
Use the geometric sum bound and reduce modulo four.
The final group $k$ has $b_k=D-1$. If the widths
total at most $D/1000$ along an infinite sequence,
pass to fixed $k$. Take coordinate forms at
$\infty,2,3$ with the last one at infinity replaced
by the sum. They are independent at each place.
The product of the absolute values of all evaluations
is at most
$$
 \left(\prod_i|u_i|\right)\frac{2\cdot3^D}{|x_k|}
 \le 2^{-(2-\theta)D+4D/1000+O_P(1)}<2^{-D/3}.
$$
For $k=1$ a nonzero integer gives product at least one.
Otherwise the product is less than
$\max_i|x_i|^{-1/8}$ since $\max_i|x_i|\le12\cdot4^D$.
The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|rational Subspace Theorem]]
with exponent $1/8$ puts these vectors in finitely
many proper rational subspaces. Indeed dividing out
the common integer content cannot increase the product
by the product formula. On a primitive vector the
finite sup norms are one and the height is the
ordinary sup norm. A fixed nontrivial rational
relation would recur infinitely often. This is
impossible since the valuations $2a_i+\nu_2(u_i)$
separate by more than $2D/P-1$, giving a unique
least valuation after any fixed nonzero coefficients.

Thus the gaps of length at most $D/P$ have total
length greater than $D/1000$. Returning to the
original order and removing the initial positions
and any gap crossing the boundary costs at most
$D/10000+1+D/P$. The remaining length is at least
$D/2000$. Enlarge each occupied cell on both sides
by $\lceil D/P\rceil$ to cover those gaps. Each
enlarged length is at most $6D/P$, proving the
fraction claimed among at most $P$ cells.

## 2. Frequencies with room for many comparisons

Use centered residues and, for a frequency of (2), set
$$
 q_p=2^{-n}[r(4/3)^p]^\pm_{2^n},\qquad
 c_p=4q_p-3q_{p+1}.
$$
Reduce odd denominators before taking representatives.
The digits are integers of modulus at most three.
Since $q_0\ne0$ and $q_{n/2}=0$, there is a first
nonzero digit $c_j$. For $0\le p\le j$ we have
$2^n q_p=4^p r/3^p$ in the rationals. In particular
$$
 3^j\mid r,\qquad |q_j|\le 2^{-\gamma(n-2j)-B}.       \tag{7}
$$

First take $n-2j\ge n^{.58}$. Use the powers
$D_1<\cdots<D_h$ of $10^5$ in $[n^{.52},n^{.56}]$,
so $h=.04\log n/\log(10^5)+O(1)$. For $D=D_i$,
$4^D|q_j|\le3^D$ by (7). Telescoping gives (6)
starting at $c_j$ since the sum is
$4^Dq_j-3^Dq_{j+D}$. Choose $P$ fixed and large.
For each $D_i$ independently select uniformly a
cell from Section 1 shifted by $j$, including empty
cells. With inclusive endpoints $p_i,t_i$ take
independent fair bits and put
$$
 V_i=\sum_{p=p_i}^{t_i+1}\xi_{i,p}(4/3)^p .
$$
These translations have a common law for the whole
group with first digit at $j$. In an occupied cell
some $|q_p|$ or $|q_{p+1}|$ is at least $1/7$.
Averaging that bit with all others fixed gives
$$
 \mathbb E|1-\exp(2\pi i rV_i/2^n)|^2\ge c_*>0
$$
with an absolute constant by the cell fraction.
Here and below the exponential uses modular reduction.

Fix the translations. Compare a branch of the
earlier choices to add or omit $V_1,\ldots,V_{i-1}$
with the same branch shifted further by $V_i$.
In each row the two paths have matching parities
through the first $2p_i$ steps. Compare until
$2p_{i+1}$, using $n$ as the last endpoint. The available
length is at least $8D_i$, since the next cell
starts at least $10D_i$ positions after $j$ and
the last interval has $n-2j-2D_h$ steps or more.

For either row $k$, with $H$ its ordinary count at
$2p_i$ on the branch, the displacement there is
$$
 3^{e_k+H-p_i}\sum_{d=0}^{t_i+1-p_i}
                    \xi_{i,p_i+d}(4/3)^d .
$$
For each fixed branch the input is uniform on the
low bits. Except with probability $O(\exp(-c n^{.02}))$
we have $|H-p_i|\le n^{.51}$ by the binomial tail.
On these prefixes, clearing the denominator of the
sum of length $\ell+1$ costs at most $3^\ell$ and
leaves an integer at most $4^{\ell+1}$ in modulus,
where $\ell\le\lceil D_i/P\rceil$. Thus the numerator
logarithm plus denominator exponent in (5) is
$O(n^{.51}+D_i/P+1)=O(D_i/P)$ for large $n$ at
fixed $P$. Given the prefix, the slope in the unread
quotient is $3^{e_k+H}$, which is odd. By (5) the
conditional probability of a failure in either row
by the endpoint is at most $C/\sqrt P$. No
independence between rows is needed.

Write $\Delta_V G(v)=G(v+V)-G(v)$ and form the
mixed difference $\Delta_{V_1}\cdots\Delta_{V_h}G$.
On success at an endpoint $t$, each row has equal
site and count in the comparison. Any sum of later
translations is divisible by $2^t$ and changes both
sites by the same amount, preserving counts through
$t$. If $s$ is at or before the start of the interval,
the counts there already agree. If $s\ge t$, they
agree by continuation. Thus success cancels the
difference for all later choices except possibly in
the one interval containing $s$ strictly inside.

A nonzero mixed difference therefore requires a
branch failing at all unskipped comparisons. Indeed,
at each stage choose a nonzero remaining difference
among the two choices, continuing even at the skipped
interval. For each fixed branch all earlier failures
are known by the start of the next comparison.
Condition successively on the prefixes, charging the
bad count tails separately. This bounds the chance
of the prescribed failures by
$$
 (C/\sqrt P)^{h-1}+O(h\exp(-c n^{.02})).
$$
There are at most $2^h$ branches and the squared
difference is bounded by $4^h$. By Parseval its
expected squared norm is
$$
 \sum_r|\widehat G(r)|^2\prod_{i=1}^h
       \mathbb E|\exp(2\pi i rV_i/2^n)-1|^2
$$
by independence. Each product for the group under
consideration is at least $c_*^h$. Thus the group's
Fourier energy is at most
$$
 (8/c_*)^h\left((C/\sqrt P)^{h-1}
                    +O(h\exp(-c n^{.02}))\right).
$$
Choosing $P$ large enough in terms of $A$ absorbs
even the sum over at most $n$ groups.

We will also use the single-date version with
arbitrary exponents up to $n^{.65}$, no earlier
test, and $B$ replaced by $n^{.8}$. This is the
paper's *Low frequencies of joint counts* for two
rows with initial multipliers one. To see it in the
same proof, $q_j$ has denominator dividing
$2^{n-2j}$, so (7) now forces $n-2j\ge n^{.8}$.
Use powers in $[n^{.7},n^{.75}]$ and count tolerance
$n^{.66}$. There is room for every comparison,
the displacement cost is still $O(D_i/P)$, and no
interval needs to be skipped. This proves the same
arbitrary power bound in that case.

## 3. Late frequencies on each prefix

Let $n-2j<n^{.58}$ and write $v=v_0+2^s u$ with
$0\le v_0<2^s$. The prefixes with
$|j_i(s)-s/2|>B/(4\theta)$ in either row cost
$O_A(n^{-A})$ in squared Fourier norm by Parseval
and the binomial tail, since $e_i=o(B)$. Bound the
rest separately, using the squared triangle inequality.
Condition on any retained prefix satisfying (1).
At date $s$ the inputs have become
$3^{j_i(s)}u+I_i'$ with fixed integer $I_i'$.
For $p=\min_i j_i(s)$ we have
$$
 p\le (n-L)/2+B/(4\theta)<(n-n^{.58})/2<j .
$$
The same $p$ works for all late frequencies on
this prefix. By (7), $3^p$ divides $r$ as an integer.

Use $u'=3^p u\bmod 2^L$. The remaining exponents
$j_i(s)-p$ lie between zero and $n^{.38}\le L^{.65}$
by (1). With the earlier counts fixed, the remaining
test uses only the final counts over $L$ steps.
The inner Fourier sum in $u'$ has frequency $r'=r/3^p$,
apart from the unit phase contributed by $v_0$.
Indeed $r'u'\equiv ru\bmod 2^L$, and
$$
 0<|r'|/2^L\le 2^{-\gamma L-B-\theta(p-s/2)}
       \le 2^{-\gamma L-3B/4}
       \le 2^{-\gamma L-L^{.8}} .
$$
In particular the $r'$ are distinct modulo $2^L$.
The last paragraph of Section 2 at length $L$ bounds
the inner sum of squares by $O_D(L^{-D})$ for every
$D>0$. Jensen's inequality for the average over
$v_0$ gives this bound with no factor for the number
of prefixes or counts. This proves (2).

## 4. Translate the sites with fixed counts

Write $y=Y_a(z)=v+\phi$ with $v$ integral and
$0\le\phi<1$. The formulas for $I_i$ in (b) are exact.
Up to $O_I(2^{-w})$ in mass we can take $v$ uniform
on the consecutive integers whose unit intervals lie
in $2^w(I+b_a)$ and $\phi$ independent uniform.
Only two partial unit intervals can be lost.

Take an independent integer $u$ uniform on $[0,M)$,
where $M=\lceil 2^{\gamma n+2B}\rceil$. Keep the
actual counts at $s,n$ and compare the actual sites
at $n$ with
$$
 F_i(v+u,\phi)=
 \left\lfloor 3^{C_i}2^{-n}
        (Y_i(z)+3^{e_i}u)\right\rfloor .              \tag{8}
$$
Here $Y_i(z)=3^{e_i}(v+\phi+2^w(b_i-b_a))$.
We only compare the records after the next $m$ steps.

Fix $\phi,u$ and $v\bmod 2^n$. The counts, the
fraction $\{Y_i(z)\}$, and the additive term $U_i$
in $T^n x_i=3^{C_i}2^{-n}x_i+U_i$ are fixed.
Both sites at $n$ in this comparison are affine in
the unread quotient of $v$ with odd slope
$3^{e_i+C_i}$. Their constant integer displacement
has modulus at most
$$
 1+U_i+3^{C_i}2^{-n}(1+3^{e_i}M).
$$
The low $n$ bits are uniform up to $O_I(2^{n-w})$,
and conditionally the next $m$ bits have error
$O_I(2^{n+m-w})$. For a uniform word,
$\mathbb E U_i=n/4$, since each new parity gives
mean multiplier one and mean addition $1/4$
independently of the past. Thus except for
$O_I(w^{-8})$ of the mass, both rows satisfy
$|C_i-n/2|\le B$ and $U_i\le w^{10}$ by the binomial
tail and Markov's inequality. There the binary log
of two plus the displacement bound is $O(B)$.
By (5) for integer shifts, failure in either row
after $m$ further steps costs
$O(\sqrt{B/m})=O(w^{-1/4}\sqrt{\log w})$.
This uses only two comparisons before restriction.
It controls the absolute mass norm up to a factor
of two. We use (8) on **all** prefixes from now on,
charging this error once. In particular we do not
insert a test on $U_i$ into (2).

## 5. Separate the future real sample

Test the restricted records by an arbitrary function
of modulus at most one. For fixed $\phi$ and an
allowed count tuple $c$ let $G_c$ indicate that
tuple on the low $n$ bits of $v$. Given $c$, all
future data in (8) are functions of $v+u$ alone.
Write the combined test as
$\sum_c G_c(v)H_c(v+u)$, extending $H_c$ by zero
outside the needed range. Change variables to $v+u$
and return to the original integer interval. The
boundary cost is $O_I(M2^{-w})$ since for fixed $u$
at most one indicator contributes at each integer.
We now integrate $H_c(v)$ against the moving average
$M^{-1}\sum_{u=0}^{M-1}G_c(v-u)$.

On one period this average differs from the period
mean of $G_c$ in mean square by $O_A(n^{-A})$.
Indeed use (2) at low frequencies. On all other
nonzero frequencies the geometric sum multiplier
has modulus at most $2^n/(2M|r|)\le 2^{-B}$, so
Parseval suffices. The integer interval is much
longer than a period and is covered by full periods
of total length at most twice its length. Apply
Cauchy-Schwarz and sum over at most $(n+1)^4$
tuples. The resulting error is smaller than every
fixed inverse power. The period means amount to
using a separate uniform residue for the four counts.

Finally the same $\phi$ still enters those counts
and the future sites. Replace it in the future by a
fresh independent fraction. The period means of
tuples with $|C_i-n/2|>B$ in either row have negligible
total by the binomial tail for each $\phi$. Otherwise
the slope inside each floor in the new real argument
$v+\phi$ is $3^{e_i+C_i}2^{-n}\le 2^{-c n}$ for
some absolute $c>0$. As the fraction varies, each
jump can affect at most one integer. Thus for each
tuple the fraction of affected integers is
$O_I(2^{-c n}+2^{-w})$. Weight by the period means,
whose sum is at most one. Restoring the two partial
unit intervals now gives exactly the fresh $z'$ of
(3), with boundary error $O_I(2^{-w})$.

This proves (4) by the dual description of the sum
of absolute mass differences. Later observations
are determined by the recorded sites and counts.
Also, for either sample all sites before the delayed
observation exceed any fixed bound for large $w$,
by $T^t x\ge 2^{-t}x$ and the lower endpoint of $I$.
