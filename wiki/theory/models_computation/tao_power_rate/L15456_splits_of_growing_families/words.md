---
name: theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words
desc: |
  Observe ordinary parity on a common date. A surviving
  split gives two independent stationary words at lengths
  below the square root scale. The scale is sharp for a
  pair with bounded normalized count gap.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words

***

Use the notation of [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]] and the
fair results in [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|the proof]]. A row
completes its $s$th shortcut step at adjusted ordinary
time
$$
              \sigma_i(s)=s+C_i(s).
$$
It moves one unit on an even bit, two on an odd bit.
The ordinary trajectory uses $S(x)=x/2$ on even input
and $3x+1$ on odd input. From a completion, fresh
shortcut bits give ordinary parities with first bit fair
and transition matrix
$$
             \begin{pmatrix}1/2&1/2\\1&0\end{pmatrix}.
$$
Indeed the odd step forces one even site. The stationary
probabilities are $2/3,1/3$. Starting a word $h$ dates
after a completion costs at most $2^{-h}$ in variation
from its stationary law $\mu_w$ for any length $w$,
by the scalar recurrence for the probability of a one.

## A common stopping date

For $k=o(t)$ put $c_0=2/3$ and take
$$
 r=t^{3/4}(k+\ln(2t))^{1/4},\qquad
 u=\lfloor c_0t-r\rfloor,\qquad H=\lceil3\log_2t\rceil .
$$
With error smaller than every inverse power of $t$,
all clocks at $u$ are between $t-2r$ and $t-r$.
Indeed $k=o(r)$, $r=o(t)$ and $r^2/t$ dominates
$k+\ln(2t)$, so a union bound over $2^k$ rows suffices.
On one remaining class at $u$ all words agree and have
the stationary approximation above.

On two classes with gap at least $\delta\sqrt t$ for
fixed $\delta>0$, stop at the first shortcut date the
leading clock reaches or exceeds $t-H$. It reads $t-H$
or $t-H+1$ then. The stop is within $\lceil2r\rceil$
steps. With conditional probability $1-o(1)$ the gap
at the stop is at least $\delta\sqrt t/2$ by the gap
maximal inequality over those steps. This estimate
requires no conditioning on later survival. If
$w=o(\sqrt t)$ that gap exceeds $2(H+w+1)$. Expose the
next $H+w$ bits to determine the leading word. Even at
the largest possible speed the lagging clock still has
at least $H$ dates left before its observation starts.
Its future bits are fresh given this entire exposure.
Thus, given a stopping history with such a gap, the two
words are within $O(2^{-H})$ of independent $\mu_w$
draws. The total $t+w$ bits suffice because
$\sigma_i(s)\ge s$.

In the family range $K=o(\sqrt t)$ apply the fair law at
$u$. The mass with multiple surviving classes other than
the indicated two, or with a tie, is $o(\ell/\sqrt t)$.
The small gaps cost at most
$O(\delta^2\ell/\sqrt t)+o(\ell/\sqrt t)$ by the
Rayleigh tail. The remaining conditional errors are
multiplied by the survival mass except on the diagonal,
where the stationary error is already negligible. Let
$\delta$ decrease to zero. Replacing $u$ by $c_0t$ in
the leading masses gives the mixture asserted.

## Two rows on the full range $k=o(t)$

Put $d=|j_i-j_l|$, $L$ the pair limit and
$P=\operatorname{erf}(L/\sqrt{c_0t})$ for distinct rows.
The probability of failure to agree at $u$ is $P+o(P)$.
Indeed the initial intercept has logarithm $O(k)$.
For $d=O(\sqrt t)$ apply the pair theorem and (6) of the
proof. For $d/\sqrt t\to\infty$ the gap stays above
$d/2$ until $u$ with probability $1-o(1)$ by the maximal
inequality, and $P\to1$. Thus in either case the
conditional mass of gaps below $\delta\sqrt t$ vanishes
as first $t$ grows and then $\delta$ shrinks. This also
holds for all intermediate sequences by extraction.
The same clock proof gives variation error $o(P)$ against
$$
      (1-P)\operatorname{diag}(\mu_w)+P\,\mu_w\otimes\mu_w.
                                                               \tag{1}
$$
Here $P\gg t^{-1/2}$. For single parities the mismatch
probability is asymptotic to $4P/9$.

A direct estimate holds for $t\ge4k$, $d\ge16$,
$1\le w\le d/16$. Use $H=\lfloor d/16\rfloor$ and stop
at the first crossing of $t-H$ from the initial time.
A gap below $d/2$ there costs at most
$\exp(-d^2/(8t))$ by the martingale bound. The exposure
argument gives variation distance from independent
stationary words
$$
              \ll\exp(-d^2/(8t))+2^{-d/16}.
$$

## The word-length obstruction

Allow any $w$, still with $k=o(t)$ and distinct rows.
Denote the variation distance from (1) by $\mathcal E$.
We have $\mathcal E\le P+o(P)$ from the diagonal part
at time $u$ alone. Stop again at the first crossing
of $t-H$ with $H=\lceil3\log_2t\rceil$ and call that
date $v$. On the good clock event it lies in
$[u,u+\lceil2r\rceil]$.

Except with probability $O(t^{-2})$ the two affine
constants at $v$ are $t^{O(1)}$. Indeed every substring
of the first $t$ fair bits on each row of length
$l\ge C\ln t$ has multiplier at most $2^{-\gamma l/2}$
outside that error by binomial tails and a union bound.
Shorter multipliers are at most $(3/2)^{C\ln t}$.
Sum the suffix contributions of the additive terms
and use contraction of the initial $2^{2k}$ constant,
since $v\asymp t$ and $k=o(t)$.

When $|D_v|\le w/32$, apart from these exceptions,
the observed word pair belongs to a deterministic set
$\mathcal A$ of size at most
$$
             2^{w+(1+\theta)w/32+O(\log t)} .
$$
Give both clocks, the ordering and the intercept in
$Y_{\rm high}=3^{|D_v|}Y_{\rm low}+I_v$ for the sites
at $v$. Its size is at most $3^{|D_v|}t^{O(1)}$.
Give also $Y_{\rm low}$ modulo
$2^{w+H+\lfloor w/32\rfloor+1}$. This determines both
words, since from both completions the wait to the word
is at most $H+\lfloor w/32\rfloor$.

For $w\ge c\sqrt t$ with fixed $c>0$ the product law
gives this set exponentially small mass in $w$. Except
with exponentially small probability a stationary word
contains at least $.6w$ zeros among its first $w-1$
places. Otherwise at most $\lceil.6w\rceil$ independent
decisions after zeros must generate $.4w-O(1)$ ones,
an exponential binomial tail. Each remaining word has
mass at most $2^{-.6w}$ and $1+(1+\theta)/32<1.2$.
Consequently the comparison law gives $\mathcal A$
mass at most $1-P+o(P)$.

For $d\le C_1\sqrt t$ the conditional probability of
$|D_u|\le c\sqrt t/64$ on survival at $u$ is bounded
away from zero in terms of $c,C_1$ by (6) in the proof.
Indeed every subsequential scaled-gap limit has positive
mass there. The gap varies by more than $c\sqrt t/64$
between $u$ and $v$ with conditional probability $o(1)$
on good histories at $u$ by the maximal inequality.
On agreement at $u$ the later gap is zero. Thus
$\mathcal E\gg_{c,C_1}P$ whenever $w\ge c\sqrt t$.

If $w/(\sqrt t+d)\to\infty$, the submartingale bound
gives $\mathbb E|D_v|\le L$. Also
$L/P\ll\sqrt t+d$ by the pair input. Hence
$\Pr(|D_v|>w/32)=o(P)$ and the actual law has mass
$1-o(P)$ in $\mathcal A$. This proves
$\mathcal E=P+o(P)$ in this range.
