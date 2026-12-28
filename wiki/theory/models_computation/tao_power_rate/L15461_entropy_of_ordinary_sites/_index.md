---
name: theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites
desc: |
  The expected limiting count range determines how many
  bits a family of ordinary Collatz sites contains beyond
  a single observed site. A truncated range gives the
  transition for shorter residues.
tags: []
sources: []
id: L15461
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, S(2x)=x, S(2x+1)=6x+4
  and J_s the odd count for T. For 1<=N<=2^k rows
  y_i=3^j_i n+c_i with 0<=j_i<=k, 0<=c_i<=2^(2k)
  integral, let W_s be the range of C_i(s)=j_i+J_s(y_i)
  and ell=lim E W_s on common fair low bits. Put c=2/3,
  a=log_2 6. Take n uniform through t+M low bits and
  U_i=S^(t-j_i)(y_i) mod 2^M. For any anchor b, t>=Ck,
  M>=at, H((U_i)|U_b)=ca ell+O(ell(k+log(2t))/sqrt t)
  bits. For k=o(sqrt t) and arbitrary M>=1 it equals
  ca ell erf(M/(ca sqrt(ct)))+o(ell). For any common
  B-valued function of the sites and t>=Ck the extra
  entropy beyond its anchor value is O(ell(k+log(2tB))/
  sqrt t). Write Delta for the range of max{s:s+C_i(s)<=t}.
  For a pair and t>=Ck the extra residue entropy is
  E min(M,a Delta)+O(log(2t)) uniformly in M. For k=o(t),
  log t=o(w) the mutual information of the two ordinary
  parity words starting there, on t+w fair bits, is
  E(floor(cw)-a Delta)_+ + o(w). For k=o(t), sqrt(t ln t)
  =o(k), N ln t=o(sqrt(kt)) and M=2k, the joint entropy
  is 2k+ca W_0+o(k). In binary lifts 2^k n+i at date k+t,
  1<=i<=2^k, conditioning on every offset reaching one
  by k shortcut steps leaves ca times the positive count
  excess above the highest visitor, up to o(k) bits.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L15456]
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_proof|_proof]]: Two extreme clock dates give a modular collision estimate
and one residue that encodes all intermediate sites.
Failures of simultaneous agreement pay for the other data.

[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/evidence/_index|evidence/]]: Check the reconstruction of all intermediate residues,
the uniform unread bits and the reversed count formula
on four affine starts.

[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/observations|observations]]: Compute the information per letter in ordinary words at
intermediate lengths. At earlier observation dates a
polynomial list has entropy set by its initial count range.

***

**The extra entropy in all the observed residues is set
by the range of the odd counts, even for the entire
array of offsets in a binary lift.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and $S(2x)=x$,
$S(2x+1)=6x+4$. Let $J_s$ count odd departures in
$s$ steps of $T$. Use logarithms to base two for entropy.
Take a nonempty deterministic list of rows
$$
 y_i=3^{j_i}n+c_i,\qquad
 0\le j_i\le k,\quad 0\le c_i\le2^{2k},
$$
with integer parameters, $k\ge1$ and at most $2^k$
distinct rows. Write $N$ for their number after
identifying duplicates. Define
$$
 C_i(s)=j_i+J_s(y_i),\quad
 W_s=\max_i C_i(s)-\min_i C_i(s),\quad
 \ell=\lim_{s\to\infty}\mathbb E W_s
$$
using common fair low bits as in
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]]. Set $c_0=2/3$ and
$\kappa=\log_2 6$. For $t\ge k$, $M\ge1$, let $n$
be uniform through $t+M$ low bits, meaning a uniform
residue modulo $2^{t+M}$ with any positive lift. Put
$$
 X_i=S^{t-j_i}y_i,\qquad U_i=X_i\bmod2^M.
$$
These residues do not depend on the lift. All estimates
are uniform over the indicated lists.

### Entropy beyond an anchor

For $t\ge Ck$ with a sufficiently large absolute constant
and $M\ge\kappa t$, any row $b$ satisfies
$$
 H((U_i)_i\mid U_b)=c_0\kappa\ell+
   O\!\left(\frac{\ell(k+\log_2(2t))}{\sqrt t}\right).     \tag{1}
$$
For nonempty nested sublists the gain on passing from
the smaller to the larger is given by the difference of
the two main terms with the same error order for the
larger list. In particular the main term for adding
a single distinct row is $c_0\kappa$ times the weight of
the split isolating it.

For $k=o(\sqrt t)$ and **every** $M\ge1$ we have
$$
 H((U_i)_i\mid U_b)=
   c_0\kappa\ell\operatorname{erf}
       \left(\frac M{c_0\kappa\sqrt{c_0t}}\right)+o(\ell).
                                                               \tag{2}
$$
For one distinct row these entropies are exactly zero.
In particular the error in (2) is $o(1)$ on a fixed list.
For a common function $f$ of the terminal site taking
at most $B$ values, possibly varying with the parameters,
and $t\ge Ck$,
$$
 H((f(X_i))_i\mid f(X_b))
       \ll\frac{\ell(k+\log_2(2tB))}{\sqrt t}.            \tag{3}
$$

### Two rows and earlier dates

Put $v_i=\max\{s:s+C_i(s)\le t\}$ and
$\Delta=\max v_i-\min v_i$. For a pair, $t\ge Ck$
and any $M\ge1$,
$$
 H(U_1\mid U_2)=\mathbb E\min(M,\kappa\Delta)+O(\log(2t)).
                                                               \tag{4}
$$
For $k=o(t)$ take $t+w$ fair low bits and let $B_i$
be the ordinary parity word of length $w$ starting at
$X_i$. For $\ln t=o(w)$,
$$
 I(B_1;B_2)=\mathbb E[(\lfloor c_0 w\rfloor-\kappa\Delta)_+]
                  +o(w).                                  \tag{5}
$$
The [[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/observations|word limits]] give the transition
at $w$ comparable to $\sqrt t$ or a larger count gap.

For $k\to\infty$, $k=o(t)$, $\sqrt{t\ln t}=o(k)$,
$N\ln t=o(\sqrt{kt})$ and $M=2k$,
$$
                H((U_i)_i)=2k+c_0\kappa W_0+o(k).         \tag{6}
$$
An independent random list satisfying the same bounds
can be **conditioned on**, then (6) averaged.

### Applications to high inputs

For a binary lift $z_a=2^k n+a$, $1\le a\le2^k$,
use $j_a=J_k(a)$, $c_a=T^k a$. The observations are
then $X_a=S^{k+t}z_a$. On the full array
$k\le\ell\ll k$ by L15456, since counts zero and $k$
occur at $2^k$ and $2^k-1$. Thus at $t=k^5$, $M=3t$
the extra residue entropy is of order $k$, whereas
the extra entropy in a fixed finite alphabet of marks
tends to zero by (3). For marks invariant under $T$
outside a fixed finite set, (3) here applies to the
initial $z_a$ themselves if $n$ is uniform on the
octave $[2^{4t},2^{4t+1})$. All sites through the
observation stay above the exceptional set since a
step at worst halves the site. The odd ordinary step
leads to twice the shortcut successor, with unchanged
mark. The low bits still have the required law.

Under the date assumptions of (6), take all offsets
$\mathcal V$ reaching one by date $k$ of $T$, and
$J_*=\max_{a\in\mathcal V}J_k(a)$. Uniformly in one
additional offset $b$,
$$
 H(U_b\mid(U_a)_{a\in\mathcal V})
           =c_0\kappa(J_k(b)-J_*)_++o(k).
$$
There is no size restriction on this visitor list. It
reduces to at most $2(k+1)$ rows. The
[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/observations|visitor argument]] also gives a
sharper estimate near the count of the anchor $a=1$
if there is a least miss.

## What it says

At ordinary time $t$ the linear coefficients of two
sites differ by a power of **six**. The integer difference
after multiplying by this power contains information
from two sources, the binary bits still unread in the
leading row and its last odd positions modulo a power
of three. A single modular residue of an extreme row
suffices to describe all intermediate rows up to the
specified error.

## What it does not give

The formula for short residues has additive error
$o(\ell)$. This need not be small relative to the main
term when $M/\sqrt t\to0$. The entropy for a random
list hidden from the observer can include extra
information about the list. The visitor estimate does
not decide whether any fixed initial value escapes or
enters a nontrivial cycle.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_index|L14549]]
and [[theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_index|L14556]]
treat entropy and repeated words for one initial sample
and parity records. The ternary collision estimate is
already on file in L13779. Here multiple affine starts
share the same initial bits and the observations use
the ordinary clock. Equations (1) and (2) give quantitative
and truncated entropy laws uniform in the array, including
all subarrays of a binary lift. The visitor formulas and
ordinary word transition use that common input.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for
conditional entropy, residue entropy, entropy of pairs,
families and arrays, ordinary parity words, collision
growth, count ranges, and the coefficient $\log_2 6$.
The related parity and coalescence entries were checked.
No outside literature search or priority claim is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The array code,
collision argument, shorter-date results and fixed-pair
transition came from a Plasma AI working text by an
Astra writer. A separate Astra second reader, independent
of that writer and of the card's author, examined these
arguments and identified the need to condition on any
independent random list. The Astra card author derived
the proofs here and combined the range code with the
two-class law to obtain (2) for growing lists. The
$\ell$ factor in the error of (1) uses the strengthened
first moments. These extensions are author derivations.
No independent verification record is claimed.

**Dependency roles.** Both inputs are author-recorded,
tier 0.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
was read for its ternary collision bound
$O((1+r)3^{-r})$, used without rederiving the density
theorem. [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]] supplies the fair
pair and family estimates, the two-class and gap laws,
the stationary comparison for short words and the lift
identity. Its family proof provides the restricted
drift estimate used to count runs. The information
arguments use only its fair part.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_proof|the proof]]. Check that the last
crossing exposes just one low bit of the selected residue,
and drop the phase restriction before using binary
uniformity in the collision upper bound. Compare the
run code with the [[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/evidence/_index|finite checks]].
The [[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/observations|applications]] explain the
conversion between shortcut bits and ordinary words.

## Roadmap

Determine the entropy at bounded residue lengths to
relative accuracy, including the information from the
lowest bit at the last clock crossing.
