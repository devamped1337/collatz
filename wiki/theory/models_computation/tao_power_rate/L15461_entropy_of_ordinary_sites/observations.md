---
name: theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/observations
desc: |
  Compute the information per letter in ordinary words at
  intermediate lengths. At earlier observation dates a
  polynomial list has entropy set by its initial count range.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/observations

***

Use [[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_proof|the range proof]] for
[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_index|L15461]]. Keep its notation for clock
dates, $\Delta$, $c_0=2/3$ and $\kappa=\log_2 6$.

## Two rows

For any pair and $t\ge Ck$, $M\ge1$,
$$
 H(U_1\mid U_2)=\mathbb E\min(M,\kappa\Delta)+O(\log(2t)).
                                                               \tag{1}
$$
Indeed in the good bounds of that proof use
$\log_2(2t)$ in place of $B_0$, with probability of
failure $O(t^{-4})$. The selector has only $O(t)$
choices. Give no prefix or run list, just $U_l$, the
selector and $D\bmod2^M$. The last item has at most
$\min(2^M,6^\Delta t^{O(1)})$ possibilities on good
histories, and $2^{O(t)}$ even on failures. The collision
lower bound (7) there uses just these two rows with the
same logarithmic losses. Each single residue has entropy
between $M-1$ and $M$. This proves (1), including the
trivial identical pair case.

## Ordinary words and information

Now let $k=o(t)$ and use $t+w$ low bits of $n$.
Let $B_i$ record $w$ ordinary parities starting at
$X_i$. If $w\to\infty$ with $\ln t=o(w)$, put
$m=\lfloor c_0w\rfloor$. Then
$$
 I(B_1;B_2)=\mathbb E[(m-\kappa\Delta)_+]+o(w).           \tag{2}
$$
Indeed a word uses one fair choice after each zero and
a forced zero after each one. The first letter has
some distribution and those subsequent transition
probabilities follow from the shortcut parity bijection.
Each marginal entropy is $c_0w+O(1)$. For the zero count
$Q_i$ we have $\mathbb E|Q_i-m|=O(\sqrt w)$ since the
conditional probability of a zero at distance $h$
differs from $2/3$ by at most $2^{-h}$. Deleting the
forced zeros leaves the first $Q_i$ shortcut bits of
$X_i$, plus one extra if the last ordinary letter is
one. This holds even if $X_i$ itself is a forced even
site, whose first shortcut bit is zero. The shortcut
bits determine the low bits of $X_i$ and conversely.
In either direction, given $Q_i$ and the last letter,
one needs at most $|Q_i-m|+1$ additional bits to
convert the word to $X_i\bmod2^m$ or back.
Thus the joint entropies differ by
$O(\sqrt w+\log(2w))$. Equation (1) proves (2).

Write $d=|j_1-j_2|$. For $0<\lambda<\infty$ the
following limits hold.
If $d/\sqrt t\to\infty$ and $w/d\to\lambda$,
$$
              I(B_1;B_2)/w\to c_0(1-\kappa/\lambda)_+.
                                                               \tag{3}
$$
If $d/\sqrt t\to x\ge0$ and $w/\sqrt t\to\lambda$,
$$
      I(B_1;B_2)/w\to c_0\,\mathbb E(1-\kappa R_x/\lambda)_+,
                                                               \tag{4}
$$
where $R_x$ has atom $1-\operatorname{erf}(x/\sqrt{c_0})$
at zero and density
$$
 \frac{\exp(-(y-x)^2/c_0)-\exp(-(y+x)^2/c_0)}
                   {\sqrt{\pi c_0}}\qquad (y>0).
$$
Indeed at $v=\lfloor c_0t\rfloor$ the count gap has
absolute value $W_v$. Since $v_i/t\to c_0$ in probability,
the centered increments between $v$ and $v_i$ are
$o_{\Pr}(\sqrt t)$ by the maximal inequality on a
deterministic window of radius $\epsilon t$, followed
by $\epsilon\downarrow0$. Subtracting the two clock
identities gives
$\Delta=c_0 W_v+o_{\Pr}(\sqrt t)$. In the first case
$W_v=d+O_{\Pr}(\sqrt t)$ by its martingale difference
bound. In the second the law of $W_v/\sqrt t$ tends
to that displayed by (6) in
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|the pair gap argument]] and the survival
probability there. Here the log intercept is $O(k)=o(t)$
and $L-d=O(\sqrt k)$. The point mass corresponds to
agreement. Apply (2) to the bounded positive parts.

For $w/(\sqrt t+d)\to\infty$ the same argument gives
$I(B_1;B_2)/w\to c_0$. For $w\to\infty$ with
$w=o(\sqrt t)$ the limit formula is
$c_0(1-P)+o(1)$ with
$P=\operatorname{erf}(L/\sqrt{c_0t})$, even without
$\ln t=o(w)$. Indeed use the
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words|two-row word mixture]]. Conditioning on
its mixture choice costs at most one bit. Changing
the joint law by variation distance $\delta$ costs
at most $1+2w\delta$ bits by a maximal coupling and
the entropy of its agreement flag.

## Earlier dates

Take $k\to\infty$, $k=o(t)$, $\sqrt{t\ln t}=o(k)$,
$N\ln t=o(\sqrt{kt})$ and $M=2k$. We claim
$$
       H((U_i)_i)=2k+c_0\kappa W_0+o(k).                 \tag{5}
$$
The list is polynomial in $t$. Uniformly over all rows,
$v_i=c_0(t-j_i)+O(\sqrt{t\ln t})$ off an event of any
prescribed inverse power by binomial tails at the two
bracketing dates, with sufficiently large constants.
Thus $\mathbb E\Delta=c_0W_0+o(k)$ and the same holds
for the range on the two initial extreme rows. Since
$c_0\kappa<2$, (1) for the latter pair gives the lower
bound, using the single marginal if $W_0=0$.

Order the original rows by increasing $j_i$. At
$\lfloor t/4\rfloor$ the expected number of runs of
identical states in this order is at most
$$
     1+O((k+N\sqrt k)/\sqrt t).
$$
Indeed apply the pair bound to each neighboring edge.
The initial gaps sum to at most $k$ and the log size of
each intercept is $O(k)$. Within each run all terminal
sites and dates agree. Use the upper code with
$\log_2(2t)$ in place of $B_0$. The run endpoints,
dates and exact integer choices now cost $O(\log(2t))$
per run on the good event, hence $o(k)$ in expectation.
The exceptional histories cost at most $2kN$ bits
apiece times an arbitrarily small inverse power of $t$,
plus the entropy of the exception flag. This gives
the upper bound in (5).

For a random list independent of $n$ with the same
uniform size bound, condition on the list, then average
the right hand side. If the list is hidden, the observed
vector can carry information about the chosen rows and
this conditional formula does not estimate that extra
entropy.

## Conditioning on visitor offsets

Use the lift $z_a=2^k n+a$, $1\le a\le2^k$, and let
$\mathcal V$ be all offsets reaching one by date $k$
of the shortcut path. Put $J_*=\max_{a\in\mathcal V}J_k(a)$.
For $U_a=S^{k+t}z_a\bmod2^{2k}$ and any additional
offset $b$, take $k\to\infty$, $k=o(t)$ and
$\sqrt{t\ln t}=o(k)$. Then
$$
 H(U_b\mid(U_a)_{a\in\mathcal V})
       =c_0\kappa(J_k(b)-J_*)_++o(k).                     \tag{6}
$$
Indeed the affine rows from
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/recovery|the lift identity]] have
$c_a=T^k a\in\{1,2\}$ for these visitors. After removing
duplicates the list with or without $b$ has at most
$2(k+1)+1$ rows. This is polynomial in $t$, so the clock
concentration, extreme-pair lower bound and exceptional
history estimates in the proof of (5) apply. We need
a sharper run count here since the size condition of
(5) need not hold.

Order the distinct visitor rows by initial count. For
two consecutive rows with gap $d=j_{i+1}-j_i$, the
normalized intercept satisfies
$$
       \frac{|c_{i+1}-3^d c_i|}{1+3^d}\le2.
$$
By the fair pair bound in
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|the family proof]], they fail to agree by
$\lfloor t/4\rfloor$ with probability $O((1+d)/\sqrt t)$.
The gaps sum to at most $k$, so the expected number of
runs is $1+O(k/\sqrt t)$. Append $b$ last if present,
adding at most one run. Thus the overhead in the upper
code is $O((1+k/\sqrt t)\ln t)=o(k)$ for either list.

The least initial count is zero at $a=2^k$. With $J$
the greatest initial count in the list, the same upper
code and lower bound give joint entropy
$2k+c_0\kappa J+o(k)$. Subtract the estimates for
$J=\max(J_*,J_k(b))$ and $J=J_*$ to obtain (6).

Moreover $3^{J_*}\le2^{k+1}$ since
$T^k a\ge2^{-k}3^{J_k(a)}a$. For a fixed escaping $b$
all departures are distinct, so the sum of logarithmic
corrections to the multiplier in the first $k$ steps
is $O(\log k)$ by the harmonic sum. Hence (6) is at least
$$
           \frac{c_0\kappa}{\log_2 3}\log_2 T^k b-o(k).
$$

A sharper result for a smaller collection follows at
$t=\lceil k^{5/3}\rceil$. Suppose there is a least miss
$m$, and take
$\mathcal V_R=\{a\in\mathcal V:|J_k(a)-J_k(1)|\le R\}$
for $0\le R=o(k)$. Then
$$
 H(U_m\mid(U_a)_{a\in\mathcal V_R})
       =c_0\kappa(J_k(m)-J_k(1))+O(R+\log k).             \tag{7}
$$
Every odd departure from $m$ is at least $m\ge11$
by minimality and the paths from the smaller integers.
Thus $J_k(m)\ge k/\log_2(3+1/m)$ by the product bound
and $T^k m\ge m$. The difference $d=J_k(m)-J_k(1)$
lies between $.114k-1$ and $k/2$.
Except with probability $O(\exp(-c k^2/t))$ the range
of this pair is $v_1-v_m$ and $\kappa\Delta\le2k$,
by clock concentration within a small fixed multiple
of $k$. Optional sampling of the centered count at
$v_i+1$ and overshoot at most two give
$\mathbb Ev_i=c_0(t-j_i)+O(1)$. Apply (1) to get (7)
with only $U_1$ in the conditioning.

Include every row with $|j-J_k(1)|\le R$, $0\le j\le k$,
$c\in\{1,2\}$, ordered by $(j,c)$. Each adjacent pair
has bounded parameters. Its chance of failure at
$\lfloor t/4\rfloor$ is $O(t^{-1/2})$ and its expected
range is $O(1)$ by (3) of the range proof applied with
bounded $\ell$. Given either residue, specify the order,
range and difference (1) of that proof only on failure.
The good-event size bound costs $O(\log t+\Delta)$ bits.
In the direction requiring division by $6^\Delta$, at
most $2^\Delta$ choices remain for the other residue.
The bad histories have negligible expected cost by the
polynomial-list bounds. Thus each edge costs $O(1)$ in
conditional entropy in either direction. Summing away
from the anchor along this list costs $O(1+R)$, which
bounds how much the added conditioning can reduce the
entropy. This proves (7).
