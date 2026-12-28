---
name: theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/_proof
desc: |
  Discard the same exceptional lengths for all characters.
  Draw separated cells without replacement. In time order
  one successful comparison cancels every continuation.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/_proof

***

Use the notation of the [[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/_index|statement]].
Put $B=n^{.67}$. We use the translations of
`prop_low_frequency_mass` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
The number of translations at each length will grow.

## 1. Lengths common to all the characters

Reduce odd denominators modulo $2^n$. For a frequency
in (1) let $q_p$ be the representative of
$r(4/3)^p$ modulo $2^n$ in $[-2^{n-1},2^{n-1})$,
divided by $2^n$. Then $c_p=4q_p-3q_{p+1}$ is integral
and $|c_p|\le3$. Since $q_0\ne0$ and $q_p=0$ for
$2p\ge n$, a first nonzero digit $c_j$ exists, with
$2j<n$. The earlier digits vanish, so
$$
 2^{-(n-2j)}\le |q_j|=(4/3)^j|q_0|\le2^{-B}.
$$
Indeed $2^n q_j$ is divisible by $4^j$ and
$(4/3)^{n/2}=2^{\gamma n}$. Thus $n-2j\ge B$.
For every positive integer $L\le B/10$,
$$
 \left|\sum_{i=0}^{L-1}4^{L-1-i}3^i c_{j+i}\right|
       =|4^Lq_j-3^Lq_{j+L}|\le2\cdot3^L.                      \tag{2}
$$

Take $P=\lfloor a A\rfloor$ for a small absolute $a>0$,
so eventually $P\ge10^5$. By
[[theory/models_computation/L15425_digit_packing/_index|L15425(1)]]
under (H), with bases $3,4$ and constant two, outside
$O(P^7\ln(2P))$ dyadic scales of $L$, every list as in
(2) with first entry nonzero has consecutive gaps of
length at most $L/P$ between nonzero positions summing to
more than $(1-\log_4 3)L/4>L/20$. This single exceptional
set works for all the lists. The powers of $10^5$ in
$[n^{.66},B/10]$ occupy distinct dyadic scales. There
are $.01\ln n/\ln(10^5)+O(1)$ such powers. Since
$P^7\ln(2P)\ll a^7\ln n$ for $0<a\le1$, fixing $a$
sufficiently small leaves $m\asymp\ln n$ good lengths.

Group frequencies by $j$. For each retained length divide
the positions from $j+\lceil L/10000\rceil$ through
$j+L-1$ into cells of width $b=\lceil L/P\rceil$,
shortening the last. There are at most $P$ cells.
The short gaps with right endpoints in these cells sum
to more than $L/25$, since the omitted prefix costs at
most $\lceil L/10000\rceil$. Those ending in one cell
have disjoint interiors and total length at most
$b+L/P\le3L/P$. Thus more than $P/75$ cells contain
a nonzero digit for each frequency.

## 2. Random translations

Let $D=\lceil D_0\ell^2\rceil$ for an absolute $D_0\ge1$
to be chosen. Take $d$ in the statement small enough
that $P\ge 2000D$ throughout the range of $\ell$.
At each length draw $h=\lfloor P/(1000D)\rfloor$ cells
in succession. Choose uniformly among cells at index
distance at least $D$ from every previous draw at that
length. At most $2Dh\le P/500$ have been excluded.
For every fixed frequency in the group the conditional
probability of an occupied cell exceeds $1/100$.

For a draw $[p,t]$ use
$$
 V=\sum_{i=p}^{t+1}\xi_i(4/3)^i
$$
with fresh independent fair bits. If the cell is occupied,
some $|q_i|\ge1/7$ in this enlarged range by the digit
formula. Hence the absolute mean of
$\chi_r(V)=\exp(2\pi i r V/2^n)$, with $V$ reduced modulo
$2^n$, is at most $\cos(\pi/7)$ over the bits. Including
the cell draw, the conditional expectation of
$|\chi_r(V)-1|^2$ is at least
$c_0=2(1-\cos(\pi/7))/100$. By conditioning backwards,
the expected product of these squared differences over
the $q=mh$ draws is at least $c_0^q$.

Write $\Delta_VG(y)=G(y+V)-G(y)$ and take normalized
second norms on the period. The operators commute.
By Parseval the mass of this group is at most
$$
 c_0^{-q}\mathbb E\|\Delta_{V_1}\cdots\Delta_{V_q}G\|_2^2.     \tag{3}
$$
Fix the draws and bits and order the cells by increasing
$p$. Use dates $2p$ through $s=2p+Db$ for the comparison.
At the same length successive starts differ by at least
$2Db$ in date. The next length starts at index at least
$j+10L$, while $p<j+L$ and $Db\le2DL/P\le L$.
Also $n-2p\ge8L$. Thus $s\le n$ and every later shift
is divisible by $2^s$ in $\mathbb Z[1/3]$.

## 3. Conditioning on the past

Use exact rational translations, reading parity modulo
two with odd denominators. Changing any argument by $2^u z$
for $z\in\mathbb Z[1/3]$ preserves its first $u$ parities
and changes its site at $u$ by $3^{J_u}z$, by induction.
This proves periodicity of the counts and permits the
exact lifts in (3). Each uniform input residue gives
fair independent parities in any one fixed row after
any fixed translation. Indeed the next unread bit has
odd coefficient $S_i3^{J_u}$ in the current site.

Fix one of the $2^q$ branches, specifying which shifts
to include. At each comparison take the translate by the
chosen earlier shifts and compare it with the same input
plus $V$. At date $2p$ the parities so far agree within
each row. In row $i$ with prefix count $H$ the displacement
is exactly
$$
 I=S_i3^{H-p}\sum_{u=0}^{t+1-p}\xi_{p+u}(4/3)^u.             \tag{4}
$$
Call the prefix good if $|H-p|\le n^{.56}$ in every row.
The marginal binomial tail and a union bound give probability
$O(\ell q\exp(-c' n^{.12}))$ of any bad prefix along this
fixed branch for an absolute $c'>0$. On a good prefix write
$I=U/3^v$ with $v=\max(0,t+1-H)$ and integral $U$.
Clearing denominators in at most $b+1$ terms gives
$$
 v+\log_2(2+|U|)\ll b+n^{.56}+\log_2 S_i\ll b,
$$
since $b\ge n^{.66}/P$.

Given the first $2p$ input bits, each first site is uniform
modulo $2^{Db}$ by the odd coefficient above. The upper
bound in `eng_pair_lemma` of
`paper/parts/p07_machinery/two_paths_common_bits.tex`
at count offset zero gives probability at most
$$
 C\frac{1+\sqrt v+\sqrt{\ln(2+|I|)}}{\sqrt{Db}}
$$
that the two sites or the two counts disagree after
the next $Db$ steps. For $I=0$ agreement is automatic.
The lemma allows an integer first site. Replacing a
rational first site by its integer residue and moving
the second by the same amount preserves the event.
The counts are unchanged and, when equal, the two
sites change by the same amount. Thus on a good prefix
the conditional probability of any row failing is at
most $C_1\ell/\sqrt D$. This uses only a union bound
over rows.

Success in every row at $s$ persists for every subset
of later shifts. Each such total shift $W$ changes both
sites in row $i$ by the same $S_i3^{J_s}W/2^s$. Hence
the two terms paired by inclusion of $V$ cancel for each
continuation. If the mixed difference is nonzero, some
branch must therefore fail at every comparison. Indeed
at the first node with success one can erase its whole
subtree, and continue on the remaining branches.

Past failures are measurable from the bits read by the
current start, by the same lift identity. Test goodness
only at that start. Successive conditioning gives a bound
$(C_1\ell/\sqrt D)^q$ on the probability that every prefix
is good and every comparison fails along a fixed branch.

## 4. Total mass

The squared difference is at most $4^q$. Sum over branches
and at most $n$ groups in (3) to obtain the bound
$$
 n(8/c_0)^q\left((C_1\ell/\sqrt D)^q+
         O(\ell q\exp(-c'n^{.12}))\right).
$$
Fix $D_0$ large enough that $8C_1/(c_0\sqrt{D_0})\le1/2$.
Now $q\asymp A\ln n/\ell^2$ with absolute constants.
Decreasing $d$ further ensures $q\ge4\log_2 n$. The first
term is at most $2^{-3q/4}$, and the second is $o(2^{-q})$
since $q=O(A\ln n)$. This gives (1) for some absolute
$c>0$.
