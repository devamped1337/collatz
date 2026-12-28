---
name: theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_proof
desc: |
  Use agreement on short windows and residue removal on the
  windows with unequal records. Keep the mass of each head in
  the Fourier estimate.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_proof

***

Use [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_index|the statement and hypothesis of L15460]].
We first derive the smooth estimate, keeping the contribution
of a single minimum. The two applications are the
[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/sums|convolution and discrepancy estimates]] and the
[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/logarithms|stronger cancellation in logarithmic coordinates]].
Here $\log=\log_2$, $e(s)=\exp(2\pi i s)$.

## Measures and profiles

Every path to its first visit and every escaping path has
distinct sites. The elementary part of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives a finite absolute bound on its reciprocal sum, with
power decay in the lower cutoff on the sites. The product of
$3v/(3v+1)$ at odd departures thus lies in $[D_*,1]$ for
a common $D_*>0$, also on the entire escaping path.

Use the first-visit laws of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
and the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows|stop construction of L15452]] for the
weak limits, atomlessness, and landing tails. On an escaping
path concatenate at its first tilted minimum. The limiting
mark with that stop $z$ is the mark to $z$ multiplied by
$D_\infty(z)$. An invariant weight is then fixed by $z$.
Truncating to finitely many such $z$ and using the landing tail
proves existence for escaping marks and invariant weights.
For first visits, absence of any visit means no contribution.

For an included integer $n$ with mark $d(n)$ put $a_n=d(n)/n$
and let its profile consist of $a_n$, its label, and any invariant
weight. Use one missing symbol on omitted starts. Define
$$
  U_n(v)=A_z(a_nv)e(\tau\Phi_z(a_nv)),\qquad
  I_H=\int_{2^H}^{2^{H+1}}U_{\lfloor v\rfloor}(v)\frac{dv}{v\ln2},
  \qquad B=\log|\tau|.
$$
Use zero on omissions, absorbing weights into the amplitudes,
and a common phase and amplitude where no label is needed.
At fixed $\tau$, $I_H$ tends to the desired limiting integral.
Indeed $a_nv=d(n)+O(2^{-H})$ on each unit cell, and interval
subtraction and partial summation pass to log sampling. A fixed
bounded variation amplitude has at most countably many
discontinuities, which the limiting measure does not charge.
Truncate countably many labels before using this fact.

On an interval of length and position comparable to $2^H$ set
$t_*=\lfloor H/4\rfloor$. The profile depends only on
$Z_{t_*}(n)=(T^{t_*}n,J_{t_*}(n))$ unless the path stops
by $t_*$. Indeed $a_n$ is $3^{J_{t_*}}2^{-t_*}$ times the
suffix coefficient. At most $2^{t_*+1}$ starts visit a prescribed
target this early by the two inverse choices. For a stop in
$\mathcal H\cup F$ an early stop implies
$\Lambda\ge2^{H-t_*-O_F(1)}$ as in L15452, of exponentially
small probability. Infinite marks require no exception.

## How many records can change the profile?

For a window of $D$ consecutive starts with
$1\le D\ll2^{H^{1/4}}$, let $N$ count its distinct $Z_{t_*}$.
Average over left endpoints in the given physical interval.
Then
$$
       \mathbb E(N-1)\ll(1+\log D)/\sqrt H.                      \tag{1}
$$
Indeed enlarge to the next power of two and apply
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552 (7)]]
with initial count range zero, $O(D)$ starts, and sum of square
roots of offsets $O(D^{3/2})$. The delay and cost parameter
are $O(1+\log D)$ and equal counts give equal slopes, so only
the low $t_*$ bits are needed. Replacing those by fair bits
costs exponentially little even with the population factor.
The same proof works at date $\lfloor cH\rfloor$ for fixed
$0<c\le1/4$.

For $F=\varnothing$ fix a single $z\in\mathcal H$. Let $N_z$
count records whose site at $t_*$ has tilted minimum label $z$.
Use this suffix label even on an early stop. We claim that
for any $R>0$
$$
 \mathbb E[\mathbf1_{N>1}N_z]
   \ll_R\frac{1+\log D}{\sqrt H}(1/z+H^{-R}).                   \tag{2}
$$
Expose the first $k=\lfloor c_R H\rfloor$ low bits of the left
endpoint with $0<c_R<1/16$ small. They determine $N_k$, the
number of records then, and one representative of each.
All final records descend from those representatives.
We may drop the later survival requirement once $N_k>1$
is imposed.

For a representative with $i$ odd steps the current site
ranges over one class modulo $3^i$ on an interval of length
and position comparable to $3^i2^{H-k}$. Indeed changing the
endpoint by $2^k$ changes the site by $3^i$, and the intercept
from the initial residue and window displacement is bounded
by $2^k(2^k+D)$. Use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
after $t_*-k$ further steps for the test of the resulting
label. The date exceeds a fixed fraction of the log length.
Choose $c_R$ small enough for $3^k$ to be within the permitted
power of the interval length. Removing the class costs
$O_R(H^{-R})$. On this full interval the label agrees with
the original tilted label except at exponentially rare early
stops. The latter label has mass $O(1/z)$ by the upper bound
`landing_law_upper_bound` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
Thus the conditional cost per representative is
$O_R(1/z+H^{-R})$. On $N_k>1$ use $N_k\le2(N_k-1)$ and
(1) at date $k$. This proves (2).

Both (1) and (2) hold for averages on a regular grid of
$D$-windows, also for pairs of adjacent windows. Each pair
is contained in the $3D$-windows with $D$ consecutive left
endpoints ending at the pair's first start. These batches can
be taken disjoint and the estimated quantities increase on
enlargement.

## At the oscillation scale

Use $b_H=1$ for the general estimate and $b_H=1/z+H^{-R}$
for a single head, setting the amplitudes zero elsewhere.
For $H=B+O(1)$ partition the octave into runs of unit cells
with the same record, removing early stops. A run carrying a
nonzero test starts at a boundary, after an exception, or next
to an unequal pair. In the single-head case that pair has at
least one suffix label $z$. Therefore (1)–(2) at $D=2$ bound
the number of contributing runs by
$O_R(2^H b_H/\sqrt H)$, absorbing the smaller exceptions.
On each run change variable to $r=a_nv$. Integrate
$A_z(r)e(\tau\Phi_z(r))/(r\ln2)$, with the same profile
throughout. One integration by parts gives
$O_{c,C}(1/|\tau|)$ by the derivative and variation bounds.
Consequently
$$
                  |I_H|\ll_R b_H/\sqrt H
                            \qquad(H=B+O(1)).                  \tag{3}
$$
For later use one may impose an interval restriction on any
amplitude, allowing a fixed multiple of its variation bound.
It suffices to have the phase derivative bounds on the interval
of restriction. All oscillatory integrals are taken just on
the active subinterval. Constants allow the common coordinate
bounds and, for the stopping family, the fixed $F$.

## One step above that scale

Take $H\ge B+C_0$ for a sufficiently large fixed $C_0$.
On first parity $e_0$, substitute $v=3^{e_0}u/2$ in the
defining integral with variable $u$. Before a stop,
$a_n=3^{e_0} a_{Tn}/2$ and the label and weight persist.
Discard immediate stops at exponentially small cost. For the
even branch the transformed test is $U_j(v)$ on $[j,j+1/2)$
and zero on the other half. For the odd branch it is
$U_{3j+2}(v)$ on $[3j+3/2,3j+3)$ and zero on the first half
of this three-unit period. In each case the comparison
integrand uses $\tfrac12 U_{\lfloor v\rfloor}(v)$ throughout.

Put $M=\lfloor\min(H-B,H^{1/4})\rfloor$, $D=3\cdot2^M$.
Use the grid of multiples of $D$ on each shifted octave.
End fragments and cells containing a stop of the suffix by
$t_*$ have exponentially small total cost since $D=2^{o(H)}$.

**Cells with more than one record.** Sum over the records,
or just those with suffix label $z$ in the single-head case.
For a given record use its profile throughout the cell with
weight $1/(v\ln2)$. Its supremum plus variation is $O(2^{-H})$
since $a_n\asymp2^{-H}$ and $|\tau|2^{-H}D\ll1$. All mark
arguments stay in $[D_*/2,2]$ for large heights. Replacing
each integral by length times its weighted test at the
associated integer costs $O(2^{-H})$ in total per record,
by bounded overlap of the intervals for variation. The even
sums now agree exactly. For the odd sums the difference uses
the record indicator times
$$
              \tfrac32\mathbf1_{n\equiv2\bmod 3}-\tfrac12 .
$$
On each subinterval with at least $2^{M/2}$ integers the
unweighted sum costs its length times $O_P((1+M)^{-P})$ for
any fixed $P>0$, by L13897 with modulus three and date $t_*$.
Use the trivial bound on shorter ones, absorbing bounded $M$
in the constant. Partial summation costs
$O_P(D2^{-H}(1+M)^{-P})$ per record. Use (1) and
$N\le2(N-1)$ there, or (2), for total cost
$O_{P,R}(b_H(1+M)^{1-P}/\sqrt H)$.

**Cells with one record.** Merge successive such cells with
the same record. As for (3), counting the changes across
adjacent cells bounds contributing runs by
$$
        O_R\left(1+\frac{2^H}{D}
                  \frac{(1+M)b_H}{\sqrt H}\right)
$$
apart from at most two more runs per removed cell. Their
integrand difference is a single weighted profile times a
mean-zero square wave of period one or three. Its integral
over a whole run is $O_{c,C}(2^{-H})$, as follows.
On any subinterval, the $j$th nonzero mode of the wave has
coefficient $O(1/|j|)$ and, combined with $\tau\Phi_z(a_nv)$,
has phase derivative at least $|j|/6$ in absolute value for
large $C_0$. Indeed the latter phase has derivative
$O(2^{B-H})$. The integral of its absolute second derivative
is also $O(2^{B-H})$. Integration by parts costs $O(1/|j|)$
before the coefficient. Sum the resulting absolutely convergent
bound using Fejér approximations to the wave. Reinstate
$A_z(a_nv)/(v\ln2)$ by partial integration, using its
$O(2^{-H})$ supremum plus variation throughout the run.
This proves the integral bound. Thus the total cost is
$O_R(b_H(1+M)2^{-M}/\sqrt H)$ plus an exponentially small error.

Combining the two estimates and increasing $P$ gives
$$
 \left|I_H-\tfrac12(I_{H-1}+I_{H-1+\theta})\right|
       \ll_{P,R} b_H H^{-1/2}(1+\min(H-B,H^{1/4}))^{-P}.       \tag{4}
$$
Iterate the walk with these two fair shifts of mean $-\gamma$
to first entry below $B+C_0$. Expected visits to any unit
interval are bounded since a return $j$ steps after first entry
needs displacement at least $-1$, of exponentially decreasing
probability. Boundedness of the integrals permits stopping by
truncation. Use $b_H\ll b_B$ and sum by $H-B$ when
$H-B\le H^{1/4}$ and by $H^{-1/2-P/4}$ otherwise. With $P>5$
the error is $O_R(b_B/\sqrt B)$. Apply (3) at the terminal
height, then let the starting height tend to infinity.

This proves the smooth estimate. It gives in particular, for
a transformed single head measure $\chi_z$ with an interval
restriction and $B=\log_2(2+|\tau|)$,
$$
 |\widehat\chi_z(\tau)|\ll_R
             \min\{1/z,\ B^{-1/2}(1/z+B^{-R})\} .              \tag{5}
$$
Here the first bound is total mass. Bounded frequencies are
absorbed into the constant. Composing the coordinate with
a dilation in $[D_*,1/D_*]$ is allowed when restricting the
dilated mark to $[D_*,1]$, by the active-interval observation
after (3).
