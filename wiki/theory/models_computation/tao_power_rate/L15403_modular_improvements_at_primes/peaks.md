---
name: theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/peaks
desc: |
  Compare exact extrema before one logarithm of the input
  by short translations and a Fourier approximation on
  integers. Match a nested sequence of records to compare
  all later modular weights on one pair of starts.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/peaks

***

We prove the early comparison and coupling of
[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/_index|L15403]]. Only the mean hypothesis
$\mathsf P(\alpha)$ on primes is used in this argument.
In particular the comparison in one binary class is not
an assumption here.

## 1. Two conditions on a bounded test

Let $X$ be a large integer, $N=\log_2 X$,
$\theta=\log_2 3$, $\gamma=1-\theta/2$, $0\le\alpha<\gamma$,
$\alpha/\gamma<b<1$ and $n_0=\lfloor bN\rfloor$.
Use $P,I$ for uniform primes and uniform integers on
$(X,2X]$. For $F$ of modulus at most one on $(X,3X]$,
write $A_H F(x)=H^{-1}\sum_{0\le h<H} F(x+h)$.
Under $\mathsf P(\alpha)$, [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|Section 3 of the proof of L15400]] gives
$\mathbb E_P F-\mathbb E_I F=o(1)$ uniformly given the
following two uniform conditions.

1. At $H=\lfloor X^\delta\rfloor$ one has
   $$
     \lim_{\delta\downarrow0}\limsup_X
       (\mathbb E_P+\mathbb E_I)|F-A_H F|=0 .
   $$
2. For some fixed $0<\sigma<1-\alpha$, for all
   $\varepsilon,\kappa>0$ and all sufficiently large $X$ one
   can find a finite sum
   $$
      G(x)=\sum_j c_j g_j(x)\exp(2\pi i\xi_j x),\qquad
      \sum_j |c_j|\le X^\kappa,\qquad
      \frac1X\sum_{X<x\le3X}|F(x)-G(x)|\le\varepsilon ,
   $$
   where $|g_j|\le1$ and each $g_j$ changes at most
   $X^{1-\alpha-\sigma}$ times.

Take any test of the record on the card, extending the
last starting interval to $3X$. Decrease the parameter
$\eta>0$ if necessary so $\alpha+\eta<b\gamma$.
This enlarges the allowed partition and entrance cutoff.
For a row $z=Ax+I_0$ put $s=\nu_2(A)=o(N)$. The first
$s$ departures are fixed, with count $j_0$, and
$$
            Y=T^s z=a x+e,\qquad a=3^{j_0}A/2^s
$$
has positive odd slope $a\le X^{o(1)}$. Indeed the
residue of $z$ modulo $2^s$ is fixed and the affine
formula after those steps has additive offset at most
$(3/2)^s$. The size conditions on the original interval
extend with modified constants to $(X,3X]$, so
$Y\asymp aX$ there.

## 2. Short translations

Let $d>0$ be small compared with $\eta$, $b$ and the
positive lower bounds on relative probe dates and interval
lengths. For $0\le h<H$ compare $Y(x)$ and $Y(x)+ah$.
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|The elementary progression bound in Section 1 of L15400]] and
$\mathsf P(\alpha)$, which gives the prime total
$\sim X/\ln X$, dominate the law of $x\bmod 2^l$ by a
fixed multiple of the fair law for $l\le n_0+1$. Indeed
the number of terms per progression is $\gg X^{1-b}$.
Uniform integers satisfy the same bound. The odd slope
gives the identical domination for the residues of both
row inputs, individually.

At $l=\lfloor dN\rfloor$ use the failure bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with count gap zero and intercept $ah$. The probability
of failure to agree in site and count by this date is
$$
             O\left(\frac{1+\sqrt{\ln(2+ah)}}{\sqrt l}\right)
                   =O(\sqrt{\delta/d})+o(1)
$$
for fixed $d,\delta>0$. A zero shift already agrees.
Earlier entrances to $[1,K]$ in either row are excluded
by $T^i z\ge 2^{-i}z$ and $K\le X^{1-\alpha-\eta}$.
All probes and the terminal date follow the comparison.

The first $n_0+1-s$ parity bits of each $Y$ separately
are dominated by fair bits by the same residue argument
and the parity bijection. On an interval meeting the
initial $l$ dates of that row, the probability that any
such date belongs to either requested strip is
$O(\sqrt d)+o(1)$ by (5) in
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_proof|Section 4 of the class proof]].
The remaining part has length bounded below by a fixed
multiple of $N$. Apply this to both translates. Outside
the charged events all strips agree by the later scores
and bits. The deterministic first $s$ steps may be
adjoined to the full interval separately.

Crossing a partition boundary has probability
$O(X^{\delta-\alpha-\eta}\ln X)$ since at most $h$ starts
per boundary can cross it. Sum over the fixed rows and
observations and average in $h$. Taking the upper limit
in $X$, then sending $\delta$ and then $d$ to zero,
verifies the first condition.

## 3. Approximation on uniform integers

Work only on uniform integers in $(X,3X]$. We use the
rounded counts and vector projections from
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_proof|Sections 2–5 of the class proof]].
Here we check their single-run, size and frequency
requirements independently. In particular no separation
of frequencies or dyadic prime estimate enters.

Use relative dates from $s$ in each row. Take even
$t_*=\chi N/\gamma+O(1)$ with $\chi=\alpha+\eta/2$.
Use even runs and comparison delays with total length
at most $\eta N/100$, and buffer $B_0=\lceil N^{2/3}\rceil$.
At positive even $t\gg N$ through $t_*+\eta N/100$
read
$$
             w+v=3^{t/2-B_0}Y/2^t,\qquad w=\lfloor w+v\rfloor,
                    \qquad 0\le v<1.
$$
At zero use $w=Y,v=0$ and omit $B_0$ in the exponents.
A run of length $l\le\eta N/100$ reads $w\bmod 2^l$
and an interval partition of $v$ with $2^{o(N)}$ cuts,
possibly depending on the word. Expose $x\bmod 2^{t+l}$.
Here $t+l\le(\chi/\gamma+2\eta/100)N+O(1)$ is bounded
away from $N$ by a positive multiple of $N$. The residue
is uniform to error $O(2^{t+l}/X)$ and the numerator
has odd slope. Thus the word is fair with an independent
uniform fraction to total error $o(1)$ on the cuts,
including the mesh error $2^{-t+o(N)}$ for $t>0$.
This verifies the single-run requirement.

At date $t\le t_*$ the rounded sites and counts are
$$
        Z(t,j)=\lfloor 3^{t/2+j}Y/2^t\rfloor,\qquad
        j_0+t/2+j,\qquad j=O(\sqrt N).
$$
At zero use $j=0$. All sites are at least
$X^{1-\chi-o(1)}$, and at $t_*$ at most
$X^{1-\chi+o(1)}$. Even after any run and its delay
the lower bound with an additional factor $X^{-\eta/100}$
exceeds $K$. Also $n_0-s>t_*+\eta N/100$.

These bounds allow the following construction for any
fixed accuracy.

* In each row split after $t_*$ between added times
  $\eta N/800$ and $\eta N/500$, staying a fixed positive
  multiple of $N$ away from the finitely many deterministic
  endpoints and probes. Read everything after the split
  using the final node. Choose the guard $h=\lambda N+O(1)$
  even with $\lambda$ small enough that agreement precedes
  the split. The size bound excludes a cutoff hit up to it.
* Omit an arbitrarily small initial fraction of the
  relative dates in the strips, at arbitrarily small
  probability cost by the reflection estimate of Section 2.
  Divide remaining portions before the split into panels
  of lengths $\gg N$ and at most $\eta N/500$. For each
  panel and each earlier probe separately use a history
  ending at the largest even $t\le\min(t_*,t_1-2h)$, where
  $t_1$ is the first read date. Choose $\lambda$ small
  relative to the retained dates. Then $t\gg N$ and
  the read from $t$ through its last requested bit fits
  in a run of length $\gg N$ and at most $\eta N/100$.
* For every history use the initial hold of length
  $\tau_0N+O(1)$ and subsequent runs of length at most
  $\eta N/400$ from Section 3 of the class proof.
  Their unconditioned errors are $O(\sqrt{\tau_0/\lambda})+o(1)$
  for the hold and $O(b'/\sqrt\lambda)+o(1)$ on the
  covered range for mesh $b'\sqrt N+1$. These follow
  there from the single-run law and L14135 and apply
  here with the same slopes in the unread bits. Choose
  the grids successively over each fixed input list.
  At the read runs the comparison with $3^{j+B_0}w$
  costs $o(1)$ by the same calculation. Combine panels
  by trimming at the joint extrema. This approximates
  the test to arbitrary accuracy in mean.

Expand over the finite tuples of histories. Each positive-time
run supplies an indicator or a record of counts, words or
strips. Apply **one** projection of Section 5 of the class
proof to each such run. In that calculation take $m=M$,
the number of fine cells. Resampling one cell can change
the count by $O(\sqrt{l/M})$ in mean. The next
$\lceil M^{2/3}\rceil$ cells restore agreement except at
cost $O(M^{-1/3})+o_M(1)$ by (7) there. The probe avoids
boundary neighborhoods after moving a boundary if needed,
and the strip diameter estimate applies on every panel.
Thus (8) there and the squared vector estimate give error
$O(M^{-1/12})+o_M(1)$ in mean absolute mass with pointwise
mass bounded by $9^M$. These estimates concern single
runs with all their cuts, exactly the law checked above.
Choose $M$ successively in the order of replacing outputs,
absorbing the earlier bounds and summing over all histories.
This is done before expanding any assignments of words.

Each expanded term uses at most $2M^{5/6}$ fine cells per
run. Make the total length of its selected cells across
runs at most $\kappa N/2$ by increasing the successive
counts, since each run contributes $O(lM^{-1/6})$.
A cell of length $f$ beginning at relative date $u'$ reads
$$
      \left\lfloor\frac{3^{u'/2-B_0}Y}{2^{u'}}\right\rfloor
                                                      \bmod 2^f .
$$
Here $u'\gg N$. A prescribed value tests an interval of
length $2^{u'}$ in the cyclic group modulo $2^{u'+f}$
on the numerator, an integer affine function of $x$.
The normalized discrete Fourier coefficients of an
interval sum in absolute value to $O(1+u'+f)=O(N)$.
Indeed the coefficient at frequency $k$ in representatives
$0<|k|\le 2^{u'+f-1}$ is $O(1/|k|)$ by geometric summation.
Composition with an affine map does not increase the sum.

For fixed assignments, the remaining weight is bounded by
one by the squared-coordinate expansion in Section 5 of
the class proof. It depends only on the terminal sites,
the fixed offsets and the partition. The sites are monotone
on $x$ at fixed counts. Hence the number of changes is at most
$$
 X^{1-\alpha-\eta}+O(X^{1-\chi+o(1)})
                               \le X^{1-\alpha-\eta/3}.
$$
The list of terms before assignment has fixed length,
and there are at most $X^{\kappa/2}$ assignments in any
term. The absolute coefficient sum is at most
$X^{\kappa/2+o(1)}$. Taking mean error at most
$\varepsilon/2$ on the enlarged interval proves the
second condition with $\sigma=\eta/3$. This proves the
early comparison by taking the supremum over tests.

## 4. Two consequences of matching

Since $T^i z\ge2^{-i}z$ and $b<1$, every visitor has
first hit $H>n_0$ for large $X$. On matching the terminal
site and count the entire subsequent path agrees.
Consequently the visitor strips on $[0,H]$ can be read
by adjoining the deterministic prefix and the continuation,
then trimming the strips. The same operation on a
nonvisitor gives the prescribed absence symbol.

For any one choice of widths, one can also arrange maximum
score discrepancy $o_{\Pr}(\sqrt N)$ through $n_0$, while
matching the records with probability $1-o(1)$. To see this,
include the counts at a fixed mesh of $m$ equal intervals
in each row from $s$ to $n_0$, rounding to integer dates.
The initial count is known. All other dates are admissible
probes for fixed $m$. Match these augmented records with
failure equal to their total variation distance. On each
mesh interval the fair walk has probability
$O((N/m+1)^2/(\lambda^4 N^2))$ of moving more than
$\lambda\sqrt N$ from the initial score. This follows by
reflection and the fourth moment $3l^2-2l$ of the endpoint
of a walk of length $l$. Domination as in Section 2 applies
under both laws. Sum over the fixed rows and $m$ intervals.
For fixed $\lambda>0$ the upper limit is $O(1/(m\lambda^4))$.
Choose $m=m(X)$ tending to infinity sufficiently slowly
that the augmented failure tends to zero, for instance
by choosing successive thresholds after which each fixed
$m$ costs at most $1/m$ and $N\ge m^2$. Matched mesh
scores and the two oscillation estimates give the assertion.

## 5. A coupling for the entire modular weight function

Now use only the row $x$ with cutoff one and a partition
of mesh at most $2\sqrt X$ into $O(\sqrt X)$ intervals.
This is allowed after decreasing $\eta$ as above. Use
strips on $[0,n_0]$ at integer widths from zero through
$2n_0$. Keep the same terminal, entrance and interval
records for every width.

There is a single coupling of the prime $p$ and integer
$y$ that attains the maximal matching probability at each
of these widths. Indeed each larger width refines the
preceding one since the extrema are included. At the
finest width pair mass inside each class up to the smaller
of its marginal masses. Work downwards, pairing remaining
mass of both sides inside each parent up to the smaller
residual. All earlier matches there were internal, so
the total internal match in the parent is the minimum of
its two masses. Remaining mass at the end pairs arbitrarily.
This gives failure at each width equal to the total
variation distance for that width.

Take any prescribed $r_N\to\infty$, $r_N=o(\sqrt N)$
and put $w=\lceil3r_N+10\log_2 N\rceil$. Then $w=o(\sqrt N)$
so the coupling succeeds at $w$ with probability $1-o(1)$
by Sections 1–3. On success $p/y=1+O(X^{-1/2})$, visitor
status matches and on visitors the dates and counts at
first arrival agree. Use the formula of
[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]]
as in [Section 2 of the count proof](_proof.md).
On nonvisitors only the caps matter, which already gives
the weight conclusion.

For both inputs, with probability $1-o(1)$,
$$
     \max_{0\le i\le n_0}|D_i|\le N^{2/3}
$$
and all dates of the upper strip exceed $N^{3/4}$.
The first follows from reflection and the second moment,
the second from the initial strip bound in Section 2 with
initial length $\lceil N^{3/4}\rceil$. Both use domination
under the two marginals. At such strip dates, for $z=p,y$,
$$
 T^i z\le 2X\,2^{-\gamma i+\theta D_i/2}+(3/2)^i
                           \le X\,2^{-\gamma N^{3/4}/2}.
$$
The first bound follows by using the all-odd case for
the affine offset. The second uses $i\le bN$ and
$\log_2(3/2)<1$.

On visitors put $D_*=\max_{0\le i\le n_0}D_i$.
At and after $n_0$ every summand of $F_z(B')$ is
identical in both rows. Earlier upper-strip numerators
agree and their denominators are
$B'(1+O(2^{-\gamma N^{3/4}/2}))$ uniformly over $B'\ge X$.
A maximum term, possibly at $n_0$, gives at least
$2^{D_*}/(2B')$ to each sum. Earlier omitted terms
together cost at most $4n_0\,2^{D_*-w}/B'$ per sum.
It follows that
$$
  \sup_{B'\ge X}\left|\frac{F_p(B')}{F_y(B')}-1\right|
         \ll N2^{-w}+2^{-\gamma N^{3/4}/2}=o(2^{-r_N}).
$$
The caps have ratio $1+o(2^{-r_N})$ as well. Taking the
minimum preserves the relative bounds simultaneously
for all allowed moduli.

Finally both roots exceed $X$ since $\rho(z)\ge3z$.
At the larger root the normalized value $zF_z$ for the
smaller root is $1+o(2^{-r_N})$ by the same estimate
including the starting ratio. Integrate the logarithmic
derivative bound from Section 4 of the count proof between
the roots. Half the absolute difference of their logarithms
is bounded by the absolute logarithm of that normalized
value. This gives relative error $o(2^{-r_N})$ for the
root ratio and proves the two asserted inequalities.
The coupling construction never used the choice of $r_N$.
