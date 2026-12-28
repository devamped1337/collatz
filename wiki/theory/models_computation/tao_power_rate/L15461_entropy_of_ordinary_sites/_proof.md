---
name: theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_proof
desc: |
  Two extreme clock dates give a modular collision estimate
  and one residue that encodes all intermediate sites.
  Failures of simultaneous agreement pay for the other data.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_index|L15461]]. All entropies
and logarithms on this page are in bits, except in
$\exp$ and $\ln$. Assume $t\ge Ck$ for a sufficiently
large absolute constant, and $N\ge2$ after duplicates
are removed. For one distinct row all conditional array
entropies in the statement vanish. Write
$$
 \sigma_i(v)=v+C_i(v),\qquad
 v_i=\max\{v:\sigma_i(v)\le t\},\qquad
 \alpha_i=t-\sigma_i(v_i)\in\{0,1\}.
$$
Write $h,l$ for indices attaining the minimum and maximum
of $v_i$, with ties settled by fixed index order, and
$\Delta=v_l-v_h$. Let $U_i=X_i\bmod 2^M$ where
$X_i=S^{t-j_i}y_i$. Throughout use $t+M$ uniform low
bits for the residues. All rows can use the same
extension by further bits without changing these data.

## The integral difference

At $\alpha_i=0$ the site is $T^{v_i}y_i$. At
$\alpha_i=1$ it is $3T^{v_i}y_i+1$. In either case its
coefficient of $n$ is
$$
       3^{C_i(v_i)+\alpha_i}2^{-v_i}=3^{t-v_i}2^{-v_i}.
$$
For $v_i\le v_j$ define the integer
$$
                D_{ij}=X_i-6^{v_j-v_i}X_j.                 \tag{1}
$$
Its slope vanishes. The history through $v_l+1$ bits
determines all dates, phases, selectors and differences.
Indeed $v_i+1$ is the first date when $\sigma_i$ exceeds
$t$, and $v_l+1$ is the last such crossing, a stopping
time. The parity at $v_i$ is available if needed. Given
this history the coefficient of the unread quotient in
$X_l$ is twice an odd integer. There are at least $M-1$
remaining bits since $v_l\le t$. Thus all bits of $U_l$
above the lowest are conditionally uniform, also given
any function of this history and the low bit. For any
fixed $b$ the same is true of $U_b$ given its own stopped
history.

## Uniform size bounds

Put $B_0=k+\log(2t)$. Except on an event of probability
at most $2^{-2k}t^{-4}$ we can impose all of
$$
 t/2\le v_i\le9t/10,\quad
 \Delta\le t/20,\quad J_{v_i}(y_i)\ge t/20,\qquad
 |D_{ij}|\le6^{v_j-v_i}2^{C'B_0}\quad(v_j\ge v_i).       \tag{2}
$$
For the dates use binomial tails at the two ends of a
small fixed fractional window around $2t/3$, and for
the counts use the first $\lfloor t/2\rfloor$ bits.
The union over $2^k$ rows fits the error for large $C$.
For each row every substring of its first $t$ shortcut
bits of length $r\ge C_1 B_0$ has multiplier
$3^{\#\rm odd}2^{-r}\le2^{-\gamma r/2}$, where
$\gamma=1-(\log 3)/2$, outside the required error.
Indeed use the binomial tail over at most $2^k t^2$
substrings with $C_1$ sufficiently large, then increase
$C$ so the full prefix contracts even the initial
$2^{2k}$ constant. Shorter multipliers are at most
$(3/2)^{C_1B_0}$. Sum all suffix contributions of the
additive terms and allow the final odd phase. This gives
a $2^{O(B_0)}$ bound on each affine constant and proves
(2) by cancellation. On arbitrary histories we still
have $\log(2+|D_{ij}|)=O(t)$ deterministically.

For a fixed number of rows, or a number bounded by a
fixed power of $t$, the same good bounds hold with
$B_0$ replaced by $\log(2t)$ at any prescribed inverse
power error in $t$. Use a cutoff $C_1\log(2t)$ in the
substring argument, retaining exponential contraction of
the initial constant. This version will be used below.

## The range on the ordinary clock

Let $a=\lfloor t/4\rfloor$, $F=\{N_a>1\}$ and
$q=\Pr(F)$. Use the
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|family bounds of L15456]] with $C$
large enough for all required dates. Then
$q\ll\ell/\sqrt t$. On $F^c$ all terminal dates and
sites agree since every clock is below $t$ at $a$.
Put
$$
 s_-=\min_i(v_i+1),\quad s_+=\max_i(v_i+1),\quad
 P_s=\max_i(C_i(s)-s/2),\quad Q_s=\min_i(C_i(s)-s/2).
$$
The two stopping times lie in $[a,t+1]$. At the first
and last crossings,
$$
 \tfrac32s_-+P_{s_-}=t+\delta_-,\qquad
 \tfrac32s_++Q_{s_+}=t+\delta_+,\qquad
 \delta_\pm\in\{1,2\}.
$$
The overshoots agree on $F^c$. Since $P_s$ and $-Q_s$
are submartingales, sample them separately between $a$
and any common deterministic upper bound. This puts
$\mathbb E(P_{s_-}-Q_{s_+})$ between $\mathbb E W_a$
and $\ell$. Thus, with $c_0=2/3$,
$$
          \mathbb E\Delta=c_0\ell+O(\ell/\sqrt t).
                                                               \tag{3}
$$
At $s_-$ the slowest clock is at most $W_{s_-}$ short
of reaching $t+1$, and each clock advances at least
one per step. Hence $\Delta\le W_{s_-}$. By optional
sampling of the nonnegative submartingale $W_s^2$,
$$
              \mathbb E\Delta^2\ll\ell(k+\sqrt t).         \tag{4}
$$

## Describing the runs

Take $s_0=\lceil C_2 k\rceil<a/2$ large enough for
the estimates (3) in [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|the family proof]].
On $F$ send the first $s_0$ bits of $n$, determining
the surviving classes at $s_0$. Order these by count
and index. Mark a consecutive edge if its endpoints
have failed to agree by $a$. Within each resulting
run, the terminal pairs $(v_i,X_i)$ agree. Given the
prefix the sum of probabilities of marked edges is
bounded by a constant times
$$
 \frac{N_{s_0}-1+W_{s_0}+
          \mathbf1_{\{N_{s_0}>1\}}\Sigma_{s_0}}{\sqrt t},
$$
where $\Sigma$ is the sum of square roots of the
affine constants from the family proof. The expected
number of runs counted only on $F$ is $O(\ell/\sqrt t)$,
by taking expectations and adding $q$.

Sending $F$ costs its binary entropy $h_2(q)$. The
run count and positions use $O(k)$ bits per run, and
dates and representative indices use $O(B_0)$ each.
We have
$$
 h_2(q)+q B_0\ll E_0,\qquad E_0=\ell B_0/\sqrt t,
$$
by $q\ll\ell/\sqrt t$ and $\ell\ge1$. Hence the total
expected cost of these data including the prefix is
$O(E_0)$. In particular any common $B$-valued function
of the terminal site costs at most
$O(E_0+\ell\log B/\sqrt t)$ bits beyond its value on
a fixed anchor row by giving one value per run. This
argument needs only fair bits through $a$ and arbitrary
actual sites on which to evaluate the function.

## An upper code

Write $\Gamma=(h,l,\Delta)$ and $D=D_{hl}$.
On $F^c$ both $\Gamma$ and $D$ are constant and
$X_l=X_b$. Therefore
$$
 \begin{aligned}
 H(\Gamma)&\ll E_0,\\
 H(U_l)&=H(U_b)+O(E_0),\\
 H(U_l\mid\Gamma,D\bmod2^M)&=H(U_b)+O(E_0).
 \end{aligned}                                             \tag{5}
$$
Indeed the selectors have at most $N^2(t+1)$ choices.
The high $M-1$ bits in each comparison contribute exactly
$M-1$ by the stopped-history property. Reveal $F$ at a
cost at most $h_2(q)$ to compare the lowest bits alone.
On $F^c$ the conditioning data are constant, and on $F$
the entropy of one bit is at most one.

Send $U_l$ first. Use the preceding description of the
runs on $F$. On the good event of (2) send
$X_h\bmod6^\Delta$ in at most $\kappa\Delta+1$ bits
with $\kappa=\log 6$. For an intermediate run $i$
this gives $D_{hi}\bmod6^{v_i-v_h}$. The size bound
determines $D_{hi}$ up to $2^{O(B_0)}$ possibilities.
Select it with $O(B_0)$ bits. Subtract and divide by
$6^{v_i-v_h}$ to obtain $X_i\bmod6^{v_l-v_i}$. This
gives $D_{il}$ modulo the same power, so another
$O(B_0)$ bits select the integer. Recover $U_i$ by (1)
from $U_l$. This works also at equal dates.

On the exceptional event, send the $D_{il}$ directly
with $O(t)$ bits apiece. Its probability times this
cost, even for $N$ rows, and the entropy of the
exception flag are negligible at scale $E_0$ by (2),
uniformly in $M$. These descriptions give upper bounds
by the chain rule and conditional support sizes. Thus
$$
             H((U_i)_i\mid U_b)\le
                      \kappa\mathbb E\Delta+O(E_0).       \tag{6}
$$

## A matching lower bound

Given $\Gamma$, the extreme residues determine $U_l$
and $D\bmod2^M$. By (5) it suffices to bound
$H(D\bmod2^M\mid\Gamma)$ below. Fix a value of
$\Gamma$ and keep the **unnormalized** masses on $F$
and (2) with this value. The sum of squared masses
of $D\bmod6^\Delta$ is at most
$$
                 t^{O(1)}6^{-\Delta}.                    \tag{7}
$$
At $\Delta=0$ this is immediate. Otherwise
$D\equiv X_h\bmod6^\Delta$. Split by the at most
$2(t+1)$ choices of $v_h=v$ and $\alpha_h=\alpha$.
For the upper bound on the masses drop all restrictions
except at least $\Delta$ odd bits in the first $v$
of this row. Calculate $X_h$ using the **fixed** phase
formula on the enlarged set, dropping even the phase
restriction on the unread bits.

The first $v$ shortcut bits are fair. Modulo $3^\Delta$
the site $T^v y_h$ is determined by the positions
$H_j$ of its last $\Delta$ odd departures counted from
the right starting at one. Its residue is
$$
                 \sum_{j=1}^{\Delta}3^{j-1}2^{-H_j}.
$$
Extend the reversed word with independent bits. The
unrestricted gaps from $H_0=0$ are independent with
$\Pr(H_j-H_{j-1}=g)=2^{-g}$ for $g\ge1$. The retained
masses are bounded by the unrestricted ones. By
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
their squared sum is $O((1+\Delta)3^{-\Delta})$.
This uses the upper bound on its integral $T_\Delta$
divided by $3^\Delta$. The phase $\alpha=1$ applies
$x\mapsto3x+1$, increasing this bound by at most three
by the fiber size. In either phase the low $\Delta$
binary bits are uniform given the first $v$ bits,
since the new slope is odd and $v+\Delta\le t$.
The Chinese remainder theorem thus gives a further
factor $2^{-\Delta}$ in the squared sum. Summing the
polynomial list of dates and phases by Cauchy–Schwarz
proves (7).

The squared mass sum for the integer $D$ can only be
smaller. Each residue modulo $2^M$ has at most
$2^{O(B_0)}(1+6^\Delta/2^M)$ possible representatives
on the good event. Hence Cauchy–Schwarz bounds the new
squared sum by $2^{O(B_0)}(6^{-\Delta}+2^{-M})$.
Normalize a retained class of mass $p>0$ by dividing
by $p^2$ for the collision probability. By Jensen the
Shannon entropy is at least minus its logarithm, giving
$$
         \min(M,\kappa\Delta)-O(B_0)-2\log(1/p).
$$
The sum of $p\log(1/p)$ is at most
$O(q\log(2N^2(t+1)/q))=O(E_0)$ by concavity, with
zero contribution at $q=0$. Conditioning additionally
on the flags can only lower entropy. On $F^c$ the
minimum vanishes and the loss from the exceptional
event is bounded by $O(t)$ times its probability.
Thus for **all** $M\ge1$,
$$
        H((U_i)_i\mid U_b)\ge
                 \mathbb E\min(M,\kappa\Delta)-O(E_0).    \tag{8}
$$
For $M\ge\kappa t$ the minimum is $\kappa\Delta$.
Together (3), (6) and (8) prove the quantitative law.
For a nonempty sublist containing $b$, subtract its
conditional entropy from the full one. The error order
persists since the range limit decreases on restriction.
Deleting one distinct row removes precisely the weight
of the split isolating it, by restriction of the weights.

## The transition for growing arrays

Suppose $k=o(\sqrt t)$. Then $E_0=o(\ell)$.
On $N_a\le2$ there are at most two distinct terminal
pairs. In addition to the run data one may indicate
which one of at most two classes each run belongs to
and give the one extra $M$-bit residue when needed.
Use this option if $M<\kappa\Delta$, and the preceding
code otherwise. The class indicators and the choice of
code on $F$ cost $O(E_0)$ in first mean. Identifying
a representative for the extra class costs at most
$O(k)$ bits there. By L15456,
$\Pr(N_a\ge3)=o(\ell/\sqrt t)$. On that event the
excess cost of the original range code is at most
$\kappa\Delta$ plus the accounted overhead. Its first
mean is $o(\ell)$ by (4) and Cauchy–Schwarz. Thus (8)
is an equality up to $o(\ell)$ uniformly in $M$.

Use $r=t^{3/4}(k+\ln(2t))^{1/4}$ and
$u=\lfloor c_0t-r\rfloor$ as in
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words|the word comparison]]. Outside probability
smaller than every inverse power the clocks at $u$
are between $t-2r$ and $t-r$. At $N_u=1$ on such
histories the range $\Delta$ vanishes. At $N_u=2$,
subtract the equations
$t=\sigma_i(v_i)+\alpha_i$ for the two representatives.
The conditional expected absolute difference between
$\Delta$ and $c_0 W_u$ is $O(1+\sqrt r)$ by the maximal
inequality for the centered increments of these two rows
over the next $\lceil2r\rceil+1$ dates. This multiplies
a probability $O(\ell/\sqrt t)$. At $N_u\ge3$ use
Cauchy–Schwarz as above with (4) and the second moment
of $W_u$. Hence
$$
                 \mathbb E|\Delta-c_0 W_u|=o(\ell).       \tag{9}
$$
Given $N_u>1$, the variable $W_u/\sqrt u$ has limiting
tail $e^{-x^2}$ by (3) of L15456, and bounded second
moment by (1) there and the survival mass. Its tails
therefore converge in integral over $[0,\infty)$.
Integrate up to $M/(c_0\kappa\sqrt u)$ and multiply by
$c_0\kappa\sqrt u\,\Pr(N_u>1)$. Equations (8) and (9)
give
$$
 H((U_i)_i\mid U_b)
   = c_0\kappa\ell\,
       \operatorname{erf}\!\left(\frac M{c_0\kappa\sqrt{c_0t}}\right)
       +o(\ell).
$$
Replacing $u$ by $c_0t$ is uniform since
$x e^{-x^2}$ is bounded. The
[[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/observations|shorter observations]] use
the same lower bound with fewer selector choices.
