---
name: theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/_proof
desc: |
  Charge reversals to the first live tie. Couple exact records
  after that tie, keep the later survival weights, and match
  opposite multiplicities. A weighted triple bound gives the
  rate when no prefix is required.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/_proof

***

Use the [notation of L16046](_index.md). All the path
estimates below use fair low bits. These are exact through
$2B$ in the octave of (1).

## 1. The first live tie

For starts $x,x+q$ with integral shift $q$ write $L(q)$
for the limiting expected absolute gap, so $L=L(1)$.
Use the state $g,I$ giving the absolute count gap and
the intercept in $Y=3^g y+I$ in decreasing count order.
The signed gap moves by a fair sign for odd $I$ and holds
otherwise, since the lower site $y$ has odd slope in the
unread quotient. Absorption means $g=I=0$. On each move
from zero the conditional drift of the absolute gap is one,
and elsewhere zero. Thus $L(q)$ counts expected departures
from zero. For $q\ne0$,
$$
 1\le L(q)=L(-q)\ll1+\sqrt{\log(2+|q|)},\qquad
 \Pr_q(A_n)\sim 2L(q)/\sqrt{\pi n}\quad(q\text{ fixed})
 \tag{3}
$$
by [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401, §1]].
L14135 bounds survival from any state by
$O((1+g+\sqrt{\log(2+U)})/\sqrt n)$ for
$U=\sqrt{|I|/(1+3^g)}$. Each finite fair experiment admits
large positive lifts. By L15406, part 1, the drift satisfies
$\mathbb E(U'\mid g,I)\le\kappa U+1$ with $\kappa<1$.

On neighbors let $\sigma$ be the first live tie $g=0,I\ne0$
at or after $t$, infinite if absent. Use the signed site
difference $q$ there, second minus first. Then
$$
 W_t=\mathbb E[\mathbf1_{\sigma<\infty} L(q)],\qquad
 \mathbb E[\mathbf1_{\{s\le\sigma<\infty\}}(1+\sqrt{|q|})]
       \ll(1+s)^{-1/2}\quad(s\ge t).
 \tag{4}
$$
The first identity counts future departures by conditioning
on each finite stopping prefix. For the second, start on
$A_s$. Iterating the drift from halfway, with $U$ zero
on absorption, gives $\mathbb E[\mathbf1_{A_s}(1+U_s)]
\ll(1+s)^{-1/2}$ by (3).
From the restart stop at the first zero gap, truncated
at a deterministic horizon. Before stopping there are no
moves from zero. Expected moves from signed level $i$
are at most $2|i|$ by summing the drift of the distance
to $i$ and using constancy of the mean absolute gap.
Each entry at $i\ne0$ costs at most $4+v_2(|i|)$ dates in
expectation by the wait bound in L15406, part 1.
For $\kappa<r<1$, the one-step expectation of $r^{g'}U'$
is at most $r^{g-1}(\kappa U+1)$. Sum through the stop.
Expected weighted occupation is bounded by the convergent
sum of $r^{|i|}(1+2|i|)(4+v_2(|i|))$ over $i\ne0$,
so the terminal weighted mean is $O(1+U_s)$.
Remove the horizon by Fatou and restrict to live hits.
At a tie $U=\sqrt{|q|/2}$, proving (4).

The upper bound on $W_t$ follows. For the lower bound
every live pair eventually merges almost surely by L14135.
The last state before merger must be $(1,1)$, since equal
parities cannot remove a nonzero tied difference and only
an odd lower and even upper site close a unit gap, with
new intercept $(I-1)/2$. At the first such state at or
after $t$ the next five lower parities $0,1,1,0,1$ give
$$
 (1,1)\to(2,2)\to(2,-1)\to(1,-2)\to(1,-1)\to(0,-1).
$$
This follows by updating $I$ to
$(3^aI+a-3^{g+a-b}b)/2$ for upper and lower parities $a,b$
before reordering. Thus with conditional probability at
least $1/32$ given $A_t$ there is a live tie from $t$
onward. Apply (3) and (4).

## 2. The two counts on survival

Start at any fixed nonzero translation $q$ on fair bits.
Write $p_1,p_2$ for the odd counts after $n$ steps. Given
survival, the limit of
$$
 \frac{(p_1+p_2-n,\ p_2-p_1)}{\sqrt{n/2}}
$$
is an independent standard normal and symmetrically signed
standard Rayleigh variable. Here the unsigned density is
$z\exp(-z^2/2)$ for $z>0$. We give the argument for retaining
the sign as well as the common count.

On survival through $n$ each row's centered count has
maximal deviation through $n$ exceeding $z\sqrt n$ with
conditional probability $O_q(\exp(-cz^2))$ for $z\ge1$.
Split at $\lfloor n/2^j\rfloor$ down to zero. Give block
$j$ a threshold $z\sqrt n(1-2^{-1/4})2^{-j/4}$ measured
from its beginning. Multiply its conditional maximal
binomial tail $O(\exp(-cz^2 2^{j/2}))$ by survival to
its beginning, at most $O_q(2^{j/2}/\sqrt n)$ by (3).
Sum and divide by survival to $n$.

Fix $0<\delta<1/2$, restart at $l=\lfloor\delta n\rfloor$
on survival there. By the fair path of L15410 applied to
this fixed shift, ties between $l$ and $n$ have vanishing
probability given survival through $n$, since the limiting
meander stays away from zero there. A negative shift just
interchanges rows by translation. Thus we may replace
survival through $n$ by no tie in this interval up to error
$o(1)$ conditional on survival at $l$. The ratio of the
two survival probabilities tends to $\sqrt\delta$.

Use independent sign walks for moves and holds from $l$.
The first adds to the signed gap and the second to the
centered sum. The choice is made before the next bit.
By [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, part 4 (11)]]
the number of moves through each elapsed duration before
the first tie, including the step to the tie, differs from
half that duration by $o_{\Pr}(n)$ uniformly. Indeed every
date is active there, and the starting gap divided by
$\sqrt n$ is tight. Use the clock estimate with its scale
$\sqrt n$, any fixed sufficiently large bound on this
ratio, and then increase that bound.

We can therefore test avoidance instead for the first
$\lfloor(n-l)/2\rfloor$ moves. The error would require a
first walk hit within $o(n)$ of that index, apart from a
vanishing clock error. For initial gap $a>0$ the first
hit probability at index $k$ is
$(a/k)\Pr(S_k=-a)$ for a simple walk $S$ by reflection,
uniformly $O(1/k)$ by the binomial bound. Initial ties are
discarded. On avoidance both terminal walks can likewise
be read at this deterministic index at error
$o_{\Pr}(\sqrt n)$ by the maximal bound on intervals of
length $o(n)$ about the index. The hold sum is now
independent of the avoidance test and the signed walk
endpoint including its initial value. After scaling, its
limit is normal with variance $1-\delta$. The initial
centered sum at $l$ divided by $\sqrt n$ tends to zero
in the successive limits $n\to\infty$, $\delta\downarrow0$,
since its tail at fixed $\epsilon>0$ under final survival
is $O_q(\delta^{-1/2}\exp(-c\epsilon^2/\delta))$ by the
first bound of this section. The signed endpoint itself
has the claimed limit by L15410. Testing bounded Lipschitz
functions gives the joint assertion.

## 3. After a tie the actual records can be matched

Represent low $b$ bits by $x=2^b+u$, $0\le u<2^b$,
uniform. Take $b\to\infty$, $b\le B$, $t=o(b)$ and put
$R=\lfloor\sqrt{b(1+t)}\rfloor$. Retain prefixes ending
at $\sigma=r\le R$, with
$$
              0<|q|\le K,\qquad |j-r/2|\le(bR)^{1/4},
              \qquad j=J_r(x),
 \tag{5}
$$
for fixed $K$. Let $\mu$ be the law of $D_b$ restricted
without normalization to $A_b$ and $\nu$ its counterpart
under the uniform continuation of a retained prefix.
We claim uniformly for these prefixes
$$
 \|\nu-(L(q)/L)\mu\|_1+
 \|\nu-(L(q)/L)\mu^*\|_1=o_K(b^{-1/2}).
 \tag{6}
$$

Choose a small fixed $\epsilon>0$ and $n=\lfloor\epsilon b\rfloor$.
At $n$ first compare just the two counts on survival to
$n$. On a retained prefix the remaining $n-r$ dates have
the fair law for translation $q$ since either starting site
has odd slope. Add $j$ to both counts. By (5), $r=o(n)$
and $j-r/2=o(\sqrt n)$. Thus by §2, centering each total at
$n/2$ and dividing by $\sqrt n$ gives the same weak limit
as for the unconditioned experiment on survival, in either
order. The survival masses agree to $o_K(b^{-1/2})$ on
multiplying the latter by $L(q)/L$ by (3). Uniformity follows
by taking sequences and a constant $q$ subsequence. Match
these histories as measures with unmatched mass
$o_K(b^{-1/2})$ and corresponding counts differing by
$o_{\Pr}(\sqrt b)$ on the paired mass. Indeed match within
boxes of fixed small mesh with null boundary in a large
compact set, then increase the set and decrease the mesh
sufficiently slowly.

Given either history to $n$ with counts $k_i$, let $p=\min k_i$.
The lower site runs through
$$
 3^p v+a,\qquad 2^{b-n}\le v<2^{b-n+1},
          \qquad 0\le a\le2\cdot3^p.
$$
This follows by iterating on the low residue and its
neighbor. The other site has the recorded relation with
gap $g$ and intercept $I$. We may impose $g\le b^{0.54}$
and $U\le b^{10}$ at cost $o_K(b^{-1/2})$ by binomial
tails and drift from the tie. Drop the translation of the
interval while retaining the class, costing $O(2^{n-b})$.
Use the residue estimate of L16045 at delay $\lfloor b/4\rfloor$
with power four. The log length is at least $b-n$,
$g+\log(2+|I|)=O(b^{0.54})$, and $p\le n$, so choosing
$\epsilon$ sufficiently small suffices. This replaces the
lower site by a uniform integer on $3^p2^{b-n}[1,2)$ for
tests at $b$ with cost $O(b^{-4})$.

With one uniform real $z\in[1,2)$ we can now use
$$
                      \lfloor 3^{k_i}2^{b-n}z\rfloor
 \tag{7}
$$
on each row. This is exact for the lower row. Given its
fractional part, the change on the other is a fixed
translation of size at most $|I|+3^g$ applied to an integer
of odd slope in the uniform lower site. Its low $b-n$
bits are uniform. L14135 at equal counts bounds failure
of agreement by $b$ by $O(b^{-0.23})$ per survivor.

Use the same $z$ across matched histories. For corresponding
rows with credits $k,k'$ the larger scale in (7) is
$3^{|k-k'|}$ times the smaller site plus a residue fixed
by the smaller fractional part and below $3^{|k-k'|}$.
L14135 with the initial gap $|k-k'|$ therefore gives
agreement of **total** counts and sites at $b$ except
with probability $O((1+|k-k'|)/\sqrt{b-n})$, capped at one.
This tends to zero in mean on the matched histories.
Use each fractional part separately and a union bound.
Restrict to survival at $b$, which requires survival at
$n$, to get (6).

## 4. Weighting all lifts

Lifting $2^b+u$ to $2^b v+u$ adds $3^k(v-1)$ to each
site of count $k$ at $b$. Hence exact reversals lift to
every common $v$. At an off-diagonal record $D$ let $w(D)$
be the probability of $E$ over the uniform high quotient
of the full octave. Since $E$ uses the unordered records,
$$
 w(D)=w(D^*)\ll H(D)/\sqrt B,\qquad
 H(D)=1+g+\sqrt{\log(2+U)}.
 \tag{8}
$$
Indeed the high quotient supplies $2B-b\ge B$ fair bits
to the lower site by its odd slope. The state determining
further survival is unchanged, so apply L14135.

Both measures in (6) have second $H$ moment $O_K(\sqrt b)$.
Use the drift for $U$ and the maximal bound of §2 for
the gap on survival, starting at the fixed translation
for $b-r$ dates in the prefix experiment. Hence by
Cauchy–Schwarz the norms in (6) weighted by $w$ are
$o_K(B^{-1/2})$. On each retained prefix match opposite
off-diagonal records at $b$ up to the smaller multiplicity.
The mass of $E$ missed within the prefix is half the
$w$-weighted norm of $\nu-\nu^*$, while the conditional
mass of $E$ is $(L(q)/L)\Pr(E)+o_K(B^{-1/2})$.

Here are the truncation costs. For $R<\sigma\le B$ the
mass in $E$ is $O(1/\sqrt{BR})$ by (4) and L14135 with
at least $B$ remaining dates. For $|q|>K$ it is
$o_{K\to\infty}(1)/\sqrt{B(1+t)}$ since the factor
$1+\sqrt{\log(2+|q|)}$ is $o(\sqrt{|q|})$ at infinity.
For the expected $L(q)$ in (4) these errors apply without
the factor $B^{-1/2}$, including ties later than $B$.
Given $A_t$ the maximum centered count up to $R$ is
$O_{\Pr}(\sqrt R)$ by §2 to $t$ and the fresh maximal
bound after $t$. As $(bR)^{1/4}/\sqrt R\to\infty$, failure
of the count bound in (5) at the tie costs
$o((1+t)^{-1/2})$ in prefix probability. On $|q|\le K$
multiply by $O_K(B^{-1/2})$ for further survival.
All tested conditions in (5) are known at the tie.

Sum the prefix estimates, using (4) and $\Pr(E)\ll B^{-1/2}$,
and let $K$ grow. This attains the right side of (1)
up to its stated error. At $b=B$ it also proves that
$C=E\cap\{\sigma\le B\}$ has that mass and is matched
internally up to that error. To see optimality work in
one low $t$-bit class, where the signed gap at $t$ is fixed.
If zero, all eligible points are in $C$. Otherwise those
outside $C$ retain that strict sign at $B$. Within $C$
let $a,c,h$ count respectively that sign, its opposite,
and zero at $B$. Any matching in the class covers at most
$2c+h$ points. The excess over $a+c+h$ is at most the
internal unmatched count, since opposite signs must pair.
Summing proves the upper bound in (1).

For $A_{2B}$ use (3) and (4). The two-sided order holds
up to $t\le cB$ for some $c>0$ by the sequential form
of (1). Otherwise violations of the bounds with, say,
half and twice the asymptotic term would occur along
some sequence $t/B\to0$.

## 5. One rule for all deadlines

At $b=t$ start with no pairs. Increase $b$ successively,
lifting both entries of each earlier pair with the same
next bit, then matching remaining off-diagonal records
against their exact reverses within each prefix of length
$t$, in increasing residue order. Earlier pairs consume
equal numbers of both orientations or have become diagonal.
Thus the rule maximizes the covered off-diagonal count
within each record and its reverse at every $b$. It does
so also with weights (8). In particular it achieves at
least the lower bound construction in §4.

For $t=0$ write $\Delta(y,z)$ for a unit point mass at
$(Z_b(y),Z_b(z))$ minus the mass at its reverse. Use
the $\ell^1$ norm weighted by $H$ of (8), symmetric on
the two orders. Sum over $2^b\le y<2^{b+1}$ and put
$S_l=\sum_y\Delta(y,y+2^l)$. For $h=2^l$ the expression
$$
     \Delta(y,y+h)+\Delta(y+h,y+2h)-\Delta(y,y+2h)
$$
vanishes unless the three records are distinct, an event
$F$. For $0\le l<b$ its norm is $O(\sqrt b+M)$ there,
with $M$ the largest $|2J_b-b|$ on the three rows, since
the log of each site is $O(b)$ and the normalized intercept
is bounded by their sum. For $l\le c_0\sqrt b$ with $c_0$
small, [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552, §1 (3)–(5)]]
on the three translates gives
$$
 b^{3/2}\Pr(F)+b^{-1/2}\mathbb E[\mathbf1_F M^4]\ll(l+2)^3.
$$
Indeed its size parameter is $O(l+2)$ and its initial
quadratic time fits in $b$. Use Hölder to bound the mean
norm by $O((l+2)^3/b)$. Use $O(b)$ at larger $l$.
Summing over $y$ compares $2S_l$ to $S_{l+1}$ with the
additional endpoint error $O(2^l b)$ in norm. Multiply
by $2^{-b-l-1}$ and sum over $0\le l<b$. The endpoints
and $S_b$ cost $O(b^2 2^{-b})$ in total, so
$2^{-b}\|S_0\|_{1,H}\ll1/b$. By (8) the uncovered fraction
in $A_{2B}$ is $O(1/(b\sqrt B))$ of the octave. Divide
by (3) for the conditional claim.

## 6. Other clocks and the original order

In the affine reversals subtract the two identities at
$h=1,0$ for each row. The constant word gives
$$
 N/M=2^{b_i-a_i}3^{J_{a_i}(x+i)-J_{b_i}(z+1-i)}.
$$
Both exponents are independent of $i$ by unique
factorization. Advance each identity by equal steps on
its two sides until both dates on the left equal
$a=\max a_i$ and on the right $b'=\max b_i$. Future
count increases coincide across each identity, so
$G_a(x)=-G_{b'}(z)$. Take
$t'=\min(t,\lfloor\epsilon B/2\rfloor)$ and advance both
dates further if necessary until each is at least $t'$.
Both are still at most $2B-\epsilon B/2$. The initial
gaps at $t'$ are equal, so at least one partner visits a
live tie in this interval. Apply (4) from $t'$ and L14135
for at least $\epsilon B/2$ remaining dates. Disjointness
charges each such point at most twice, giving
$O_\epsilon(1/\sqrt{B(1+t)})$. Ordinary reversal is included
by taking $a_i=b_i=B$ and $M=N=2^B$.

Finally let $D_s^*(y)=s-(\log 3)J_s(y)$ in the notation
of (2). Expanding the shortcut gives
$$
 2^{D_s^*(y)}T^s y=
 y+\tfrac13\sum_{j<s,\ T^j y\ {\rm odd}}2^{D_j^*(y)}.
$$
The left sides agree at the corresponding deadlines.
A larger partner differs by at most the smaller correction
sum and by less than $2^b$. Divide by $2^t$ for the
upper bound.

For the lower bound fix the deadlines and $t$, sort by
$k=\lfloor d\rfloor$, and split into cells of length $2^k$.
Keep the low $t$ bits, both first maximizing dates, and the
counts and sites there. For given maximizing dates and
counts, at most $O(1+b^C)$ sites occur per row in each
cell. Indeed in the last display divide by the maximizing
power, at least $2^k$. The leading term varies by at most
one and the correction then lies between zero and $b^C/3$.
Thus for each $k$ there are at most $2^{b-k+t}$ times a
fixed polynomial in $b$ classes. Members have the required
records in order by persistence. Discard up to
$\lfloor b^{-H}2^{k+1-t}\rfloor$ positions at each end of
each class in increasing order. The remaining members obey
(2), using the trivial lower bound one if $d<t$.
The total discarded proportion summed over $k$, deadlines,
and $t$ is $O(b^{-A})$ for $H$ sufficiently large.
