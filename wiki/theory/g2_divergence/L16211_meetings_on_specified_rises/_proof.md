---
name: theory/g2_divergence/L16211_meetings_on_specified_rises/_proof
desc: |
  List arrivals with bounded peak by odd inversion. A last
  unlisted small site must begin an excursion through the
  cutoff. Check these excursions and copy the lists by slope.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16211_meetings_on_specified_rises/_proof

[[theory/g2_divergence/L16211_meetings_on_specified_rises/_index|..]]

***

The proof of [[theory/g2_divergence/L16211_meetings_on_specified_rises/_index|L16211]]
uses a [[theory/g2_divergence/L16211_meetings_on_specified_rises/evidence/_index|finite enumeration]]
for the four base cases. The following argument gives the
completeness criterion for that enumeration and justifies
the transfer.

## Below the cutoff

For each $z\in\{p,q,t,h\}$, forward iteration shows that
$z>1$ reaches one and that $a\le z<B_0=2^{20}a$. Thus $z$
cannot recur. In particular there is at most one arrival
from each start. Invert $S$ from $z$ through all odd sites
strictly below $B_0$. There are no parents at a multiple of
three. At $v\equiv2$ or $1\bmod3$ the first parent is
$(2v-1)/3$ or $(4v-1)/3$, respectively, and the next after
$x$ is $4x+1$. This follows by taking all positive exponents
$g$ making $(2^g v-1)/3$ integral.

There are finitely many sites in the interval, and a repeat
would give two arrival times. Record as $A_z$ every start
below $a$ on this tree. These are exactly the odd visitors of
peak below $B_0$.

## A missing visitor would cross the cutoff

Suppose an unlisted visitor exists for some $z$. On its path
take the **last** odd $x<a$ outside $A_z$, before the visit to
$z$. The next odd site below $a$ on this path, if any, is in
$A_z$. Stop there or at $z$, whichever comes first. Until this
stop the orbit must attain $B_0$ or more at an odd site.
Otherwise the segment from $x$, followed by the listed path
if needed, would put $x$ in $A_z$.

Pass to the shortcut $T$. Between $x$ and the first crossing,
all shortcut sites are at least $a$. Indeed an even site below
$a$ would halve down to an odd one below $a$ before crossing.
Consequently it suffices to check the following implication
for every odd $x<a$ that reaches $[B_0,\infty)$ before any
positive-time visit below $a$. Follow it from this crossing
through its first subsequent odd site below $a$. If this segment
meets $\{z\}\cup A_z$, then $x\in A_z$.

## Exhaustion in the forward direction

One maps to itself under $S$. The other odd starts are $3+2i$
with first shortcut image $5+3i$. For $j$ prescribed steps a
progression of starts of stride $2^j$ has images of odd stride
$3^s$, where $s$ counts its odd steps. Remove the initial slice
of images below $a$. Split the rest on the parity of $i$ and
continue with both halves. The image stride stays unchanged for
an even image and triples for an odd one. Through step 34 no
crossing can be missed, since
$$
 T^j x+1\le(3/2)^j(x+1)\le(3/2)^{34}a < B_0 .
$$
The counts, including one, and the numbers remaining after
this partition are as follows. The last column counts those
remaining paths for which the block scan asks for exact steps.

| Row | Odd starts | Remaining | Exact scans |
|---|---:|---:|---:|
| I | 115936065459 | 509702128 | 17099 |
| II | 133890832307 | 588637841 | 19675 |
| F | 320628586419 | 1409609711 | 47606 |
| D | 7064216262207 | 31057108786 | 1037596 |

For a survivor write the current site as $v=r+2^{12}i$,
$0\le r<2^{12}$. At times $1\le l\le12$ its sites are
$d_l i+v_l$ with $v_l=T^l r$ and $d_l=2^{12-l}3^{s_l}$,
where $s_l$ counts the odd departures from $r$. Thus a block
is entirely below the cutoff if and only if
$$
                   i\le\min_{1\le l\le12}
                      \left\lfloor\frac{B_0-1-v_l}{d_l}\right\rfloor.
$$
Skip such blocks, ending the scan at a block boundary below
$a$. A drop occurring earlier within a skipped block can only
cause extra work. For a path witnessing a missing arrival
there is no such drop before the crossing, and a block with
a crossing cannot be skipped.

From the **start** of the first block failing this test,
follow individual steps through the first odd site below $a$.
Check at each odd site, including the last, for a root or a
listed visitor. Such a hit requires membership of the original
$x$ in the corresponding $A_z$. The scan checks all four
implications with no failure, so no arrival is missing.

All sites in the prefix and the skipped blocks are below
$2^{20}\cdot14128432524415<2^{64}$. The prefix uses
$x+\lfloor x/2\rfloor+1$ on odd steps. Strides are at most
$3^{34}<2^{64}$, and $v_l<3^{12}\le B_0$. The products used
to update sites fit by positivity and the site bounds. Reverse
parents use 128 bits. The exact scan tests that each odd input
is below $2^{126}$ before forming $3x+1$ in 128 bits. All depth,
time, and overflow guards abort the check on failure. None is
a criterion for dropping an orbit.

## Reading the lists

The check follows each listed path to its root with arbitrary
precision integers. This gives the two tables, the visitor at
$p$ in row II, and the three multiples of three at $t$. The
fastest unit visitors attain their peaks at indices $58,48,35,54$
respectively. Their final parents are $16p+5$ in I and F,
$64p+21$ in II and D. In D the other example
$10574220950783$ takes 64 steps.

Earlier contact would continue to $p$. For ordinary positive
starts, an even competitor reaching an odd target can be
replaced by its smaller odd part. Since $Tp=q$ is one shortcut
step, absence at $p$ gives first contact exactly at $q$. The
exception in II maps to $a$ itself. This proves the dates.

## Transfer of the entire lists

Put $G_i=\sum_{j<i}\nu_2(3S^j a+1)$. Then $b=G_{r+n+1}+1$
in the notation of the statement. With $\Delta=a'-a$ the
reference exponents through the final seven agree, since
at date $i$ the change is $3^i\Delta/2^{G_i}$, even through
the last site. Thus $z'=z+\lambda_z\Delta$ with
$$
 \lambda_p=\frac{3^{r+k-1}}{2^{G_{r+k-1}}},\qquad
 \lambda_q=\frac{3^{r+k}}{2^{G_{r+k}}},\qquad
 \lambda_t=\frac{3^{r+n}}{2^{G_{r+n}+6}},\qquad
 \lambda_h=\frac{3^r}{2^{G_r-1}}.
$$
Each change has the form $d3^{K+i}m$ with fixed $i$ and even
$d$ prime to three. Substitution gives
$a\le z/\lambda_z<a+2$. Apply
[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof|L16210]]
at $z$ with $C=1/\lambda_z$. This includes every odd start
below $a'$, because $z'/\lambda_z\ge a'$. Each projected start
is odd and at most $z/\lambda_z$, hence at most $a$. The path
from $a$ to one visits neither $t$ nor $h$ and visits $p,q$
exactly once. Those two reference visits lift from $a'$ itself.

For each listed visitor the check verifies
$\lambda_z 2^E/3^j<1$, with $j$ the number of odd steps and
$E$ the sum of exponents. Thus the visitor is included in
the slope test and lifts to a start strictly below $a'$.
At any site of this path its change is
$\lambda_z 2^{E'}/3^{j'}$ times $\Delta$, using the remaining
suffix $(j',E')$. For each group with equal peak the maximum
of these coefficients occurs at the peak, with common value
$$
          2^{34}/3^{14},\qquad 864,\qquad 2592,\qquad 20736
$$
respectively. Hence the equal maxima persist. The exceptional
visitor in II and the direct parents at $t$ still have their
one-step relations by affine inversion. The first-contact
argument therefore carries over. The union of four exceptional
sets has summable densities. For a sufficiently large fixed
$K$, the complement has positive density in $m$ and its image
has positive density in the starts.
