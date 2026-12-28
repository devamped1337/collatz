---
name: theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_proof
desc: |
  At each scale compare the counts with two independent
  walks, keeping a uniform upper bound for each output.
  A heat kernel controls the accumulated clock error.
  Count nearly matching ratios in narrow sectors.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_proof

***

Use the hypotheses of the
[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_index|statement]].
Write $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$.
The clock of a prefix of length $l$ is $l-2J_l$. These
clocks add under concatenation. We will replace two prefixes
at once, then start again on one fresh real argument. The
counts need only be accurate to somewhat less than the
square root of the length. Requiring distinct final labels
lets us discard an early merger when estimating their law.

## 1. Short prefixes and stopped labels

With fair low bits the parities are independent fair bits.
Indeed after $l$ bits the slope in the unread quotient is
$3^{J_l}$, which is odd. In
$$
 T^l x=3^{J_l}2^{-l}x+U_l(x)
$$
the multiplier has mean one and $\mathbb E U_l=l/4$, by
$2U_{l+1}=3^e U_l+e$ for the next parity $e$. We use this
also for affine starts of odd integral slope.

Write $D$ for the sites fixed by the earliest tilted
minimum. Equivalently $v\in D$ if $2^{j/16}T^jv\ge v$ for
all $j\ge0$. Every such site is odd. The earliest minimum
exists and occurs by $16\log x$ since the sites are positive.
Its site lies in $D$, and an earlier visit to $D$ would
contradict earliest minimality. Thus the first entry into
$D\cup F$ occurs by the same bound. An entry at $v\in D$
is strict, meaning that $b$ steps before entry the site
exceeds $2^{b/16}v$ for every available $b\ge1$.

For a continuous draw of either coefficient, the probability
of any specified second label $v$ is at most
$$
 p_v={\bf1}_{v\in F}+C{\bf1}_{v\in D}/v,
 \qquad \sum_{v\ge1}p_v^{.99}\ll1.                         \tag{1}
$$
Here we use `strict_uniform_upper` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
which bounds the number of strict arrivals through $X$ at
any $v$ by $O(X/v)$. For summability, on the integer octave
$[2^h,2^{h+1})$ a site in $D$ has $T^h v\ge2^{-h/16}v$.
The additive term exceeds half this lower bound on a
fraction $O(h2^{-15h/16})$. Otherwise $J_h\ge .58h$ for
large $h$, since $(15h/16-1)/\theta>.58h$. By the fair
binomial tail this costs $\le\exp(-2(.08)^2h)$. Both
bounds are summable after multiplication by $2^{.01h}$.

On a real octave of log height at least $.97w$, a stop
before $.02w$ costs exponentially little in $w$. For $F$
count at most two parents per step. For a visit to $D$,
take the next $\lfloor w/4\rfloor$ steps. Every site so
far is above $2^{.6w}$ by halving. The product of the
multipliers is bounded above by
$2^{-h}(3+2^{-.6w})^{J_h}$ on this segment of length $h$,
so it needs at least $.58h$ odds. The low bits through
the segment are uniform up to exponentially small error.
Sum the binomial bound over dates. This also works for
the initial integer octaves with polynomial size slopes,
by domination at polynomial cost.

## 2. A periodic estimate for unequal lengths

We give the details of the adaptation of
`prop_low_frequency_mass` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
The same translations occur in the
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof|proof of L14174, equation (8)]].
Take one or two rows $S_i u+I_i$ with positive odd
integer slopes and arbitrary integer intercepts. Use lengths
$N_i$, $m=\min N_i$, $M=\max N_i$. Take $f$ of modulus
at most one depending only on the counts at these lengths
and optionally on whether the sites at $m$ agree **and**
$S_i3^{J_m^{(i)}}$ agree. This is periodic in $u$ modulo
$2^M$, since in the equality test equal slopes give equal
lift increments. Use positive lifts.

For a large scale $n$ and fixed $1/2<\alpha<\beta<1$ assume
$$
 |N_i-n|+\log S_i=O(n^\alpha),\qquad B\asymp n^\beta .
$$
For every fixed $A>0$ the mean-normalized coefficients
on that period satisfy
$$
 \sum_{0<|k|/2^M\le2^{-\gamma n-B}}
               |\widehat f(k)|^2\ll_A n^{-A}.                \tag{2}
$$
Use centered frequencies. For each such $k$ put
$a_j=(4/3)^j$ reduced modulo $2^M$ using the odd denominator,
and take $q_j=k a_j/2^M$ modulo one in $[-1/2,1/2)$.
Let $j$ now index the first nonzero digit $4q_j-3q_{j+1}$.
It exists since the sequence ends at zero. Then
$$
 2^{-(M-2j)}\le|q_j|=(4/3)^j|q_0|
                   \le2^{-B+O(n^\alpha)} .
$$
In particular $m-2j\ge B/2$ eventually. For $L\le B/100$
the digits $c_{j+i}=4q_{j+i}-3q_{j+i+1}$ have absolute
value at most three and satisfy
$$
 \left|\sum_{i<L}4^{L-1-i}3^i c_{j+i}\right|
             =|4^Lq_j-3^Lq_{j+L}|\le 2\cdot3^L.
$$
Apply `lem_occupied_cells` of the same paper section.
For fixed integer $P\ge10^5$, divide the positions from
$j+\lceil L/10000\rceil$ through $j+L-1$ into cells of
length $\lceil L/P\rceil$, shortening the last. For large
$L$ a fraction at least $1/12000$ contain a nonzero digit.
This is the arithmetic input. It uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over the rationals at infinity, two and three, exponent
$1/8$, with fixed coordinate forms except for replacing
one by the sum at infinity. No uniform onset in $P$ is
needed.

Group by $j$. Take the $b\gg\log n$ powers of $10^5$
from $n^{(\alpha+\beta)/2}$ to $B/100$. At each such
length independently draw one uniform cell $[p,t]$ and
the shift $V=\sum_{i=p}^{t+1}\xi_i a_i$ with fresh fair
bits. At an occupied cell some $|q_i|\ge1/7$ in this
range. Thus the mean character over these bits has modulus
at most $\cos(\pi/7)$. The expected squared modulus of
the character minus one is at least an absolute $c_0>0$
on averaging over all cells. By Parseval the group's
mass times $c_0^b$ is at most the expected mean square
of the mixed difference using these $b$ shifts. This difference
is the product of the commuting operators
$f(u)\mapsto f(u+V)-f(u)$, one for each shift.

Fix the shifts and follow one branch choosing to include
or omit each in increasing order. At $2p$ the two choices
for this shift have shared all earlier parities. With
prefix count $H$ their current displacement is
$$
 S_i3^{H-p}\sum_{d=0}^{t+1-p}\xi_{p+d}(4/3)^d=u_0/3^v .
$$
Outside tails smaller than every inverse power on this
branch, $|H-p|\le n^\alpha$ by marginal fairness. Hence
$v+\log(2+|u_0|)\ll n^\alpha+L/P+1$. Compare for $L$
steps, which fit by $m$ and before the next shift.
Conditional on the past the unread bits are uniform
in each row separately. Use `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`
at count gap zero on the $2$-adic integers. It bounds the
probability of failing to agree in site and count by
$$
 C\sqrt{(1+v+\log(2+|u_0|))/L}\ll P^{-1/2}
$$
for large $n$. Use the exact rational shifts throughout.
At success any later shift adds equal amounts in each
compared pair, because it vanishes modulo two to the
power of the comparison date. The remaining counts
and the joint equality flag then agree for both choices.
Thus a success at a node pairs all terms in its two
subtrees by identical later choices, with opposite signs.

At a node with nonzero remaining difference the comparison
must therefore fail and some child must have nonzero
remaining difference. Starting at the root when the mixed
difference is nonzero gives a single branch with failure
at every comparison. For each fixed branch condition
successively on prefixes, charging exceptional counts
separately. The union bound over branches and
$|\text{mixed difference}|\le2^b$ give a bound per group
$$
 (8/c_0)^b\left((C/\sqrt P)^b+O_D(n^{-D})\right).
$$
Choose $P$ sufficiently large, then $D$ sufficiently
large. Summing $O(n)$ groups proves (2). For one row on
a real circle, taking the floor multiplies the Fourier
coefficient at $k/2^M$ by an interval integral of
modulus at most one, so (2) still applies.

## 3. Replacing a prefix

Temporarily order the inputs as the floors of $t,st$
with $t$ uniform on $[A,2A)$, $w=\log A$ and
$0\le\log s\le w^{.60}$. In all tests retain the original
order. Put $s_i=1,s$ and $A_i=s_i A$. For the integer
variant take $t$ uniform on the integers of an octave
$[A,2A)$, $s_i$ the two odd slopes, ordered increasingly,
and $w=\log(s_1 A)$. In that case use $s_2/s_1$ for $s$
in choosing $d$ below.

Use a first trial and, if necessary, later trials on
the original input. Each has even baseline length $l$,
prefix lengths $l_i=l,l+d$ with $d$ the nearest even
integer to $\log s/\gamma$ (choose the smaller at a tie),
a parameter $B$, mesh exponent $a$ and comparison time $m$.
Put $K=10^{10}$, $c=10^{-6}/K$, $Q=\lfloor2^{cw}\rfloor$,
$\tau=10^{-8}$. For real input choose coprime $p,q$ with
$1\le q\le Q$, $|s-p/q|\le1/(qQ)$ by pigeonholing.

Round each baseline down to even. Denote the first by $n$.

* For $\log q\le w^{.999}$ or integer input, take
  $n=cw/100$, $B=w^{.9995}$, $a=.00005$, $m=n$.
* Otherwise take $n=w^{.998}$, $B=n^{.67}$, $a=.08$, $m=n$.
* For the $K$ later trials use $l=100jcw$ for
  $1\le j\le K$, $B=l^{.67}$, $a=.000005$,
  $m=\lfloor cw\rfloor$.

Round $C_i=J_{l_i}$ down on a mesh of step
$\lceil l^{1/2-a}\rceil$ based at $l_i/2$. Denote the
output by $b_i$. Retain cells meeting
$|C_i-l_i/2|\le l^{1/2+\tau}$. When a total map is needed,
send other counts to the center, charging the tails
separately. For $b=(b_i)$ use new coefficients, height
and projected clock correction
$$
 A_i'=A_i3^{b_i}2^{-l_i},\qquad
 w'=\min_i\log A_i',\qquad Z=\Pi((l_i-2b_i)_i).              \tag{3}
$$
Here $\Pi$ takes the difference or the ordered pair.
A fresh draw uses a single continuous uniform argument
on $[1,2)$ with the coefficients $A_i'$. We have
$w'=w-\gamma l+O(w^{1/2+\tau})$. The new log ratio
is $O(w^{1/2+\tau})$ by the choice of $d$, hence within
$(w')^{.60}$.

At each trial take a fresh independent real $V$ uniform
on $[0,L]$, $L=2^{\gamma l+2B}$. Compare each actual
site at $l_i$ to
$$
                 \lfloor3^{b_i}2^{-l_i}s_i(t+V)\rfloor
$$
for $m$ further steps, requiring equality in site and
count with initial counts $C_i$ and $b_i$. If both
comparisons succeed, the new records at $t+V$ restore
the old ones with clock additions $l_i-2b_i$, except
for early stops. All original and replacement early
stops cost exponentially little by §1. Indeed $l_i+m<.02w$,
the replacement log heights exceed $.97w$ and, for each
fixed $b$, the translated argument has density bounded
by twice the reciprocal octave length on $[A,2A+L)$.
The extra end costs $O(L/A)$. Sum over the polynomially
many outputs.

For one row condition on the fractional part of $s_i t$
and the low $l_i$ bits of its floor, and fix $V$. In
the integer case use the uniform residues of $s_i t$
since $s_i$ is odd. The two comparison starts have
slopes $3^{C_i}$ and $3^{b_i}$ in the unread quotient.
Thus one is $3^{|C_i-b_i|}$ times the other plus an
integer $I$. The normalized intercept satisfies
$$
 \frac{|I|}{1+3^{|C_i-b_i|}}
 \le 1+U_{l_i}+3^{C_i}2^{-l_i}(1+s_iL).
$$
Indeed subtract the real homogeneous terms after scaling
the smaller slope up, then divide by one plus their
ratio. The translation term uses the actual count.
Off exceptions smaller than any inverse power, the log
of two plus this bound is $O(B)$ by §1, Markov's
inequality and the retained count range. The low $m$
bits in the smaller row are uniform on a full period.
Use the upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
to bound conditional failure by
$$
 O((1+l^{1/2-a}+\sqrt B)/\sqrt m)=O(l^{-a}).                 \tag{4}
$$
This failure flag depends only on the fraction and the
first $l_i+m$ bits. A higher lift adds equal amounts
at the end if the adjusted counts agree. Full-period
estimates here transfer to the octave with exponentially
small end errors.

Each later trial's prefix contains the bits for earlier
tests in that row. Apply (4) successively on that row,
charging bad prefixes unconditionally. If all later
trials fail some row fails at least $K/2$ times.
A union over subsets therefore costs $O(w^{-1000})$,
since $.000005 K/2>1000$. This argument conditions on
no bits of the other row.

In §4 the large-denominator first trial includes an
additional random rejection. Let $P(t)$ be the probability
of rejection or first comparison failure given $t$.
For any later trial and output drop all restrictions
except failure of the first trial. Changing to $t'=t+V$
bounds the relative density by
$$
                   L^{-1}\int_0^L P(t'-v)\,dv .              \tag{5}
$$
Use the sum over integers divided by $L$ for integer
input, with an exponentially small normalization error.
Extend the tests off the interval using low bits. For
small denominator or integer input there is no rejection.
The separate first failure tests have periods at most
$2^{2n+d}$ in the common variable. Their averages in
(5) cost $O(w^{-.00005})$ by (4) since
$\log L\ge 100\gamma cw-O(1)$ in every later trial. For large
denominator we prove a bound $O(w^{-.07})$. Since each
later trial has $O(w^{2(.000005+\tau)})$ output pairs,
all these upper masses together cost $O(w^{-.00003})$
or $O(w^{-.06})$, respectively. Each mass still multiplies
the fresh event with (3).

## 4. First trial at large denominator

Use independent uniform real positions on circles of
periods $2^{n_i}$, $n_i=n,n+d$. Write $F_{i,b_i}$ for the
indicator of the rounded output on the floor, and $\mu_b$
for the independent output law. At translated positions
$u_i=s_i(t+V)$ set
$$
 \rho_b(u)=L^{-1}\int_0^L
          F_{1,b_1}(u_1-v)F_{2,b_2}(u_2-sv)\,dv .
$$
Accept the output with probability
$\min(1,\mu_b/\max(\rho_b(u),2^{-n}))$. The translated
density of that output relative to uniform is then at
most $\mu_b$, by changing variables as in (5). Dropping
the comparison success condition gives the desired
upper mass times the fresh event.

On the independent circles we claim
$$
                \int\sum_b|\rho_b-\mu_b|\ll n^{-.08}.         \tag{6}
$$
Average the replacement of the argument of $F_{2,b_2}$
by $3^h$ times itself over $0\le h<H=\lfloor n^{1/3}\rfloor$.
For a uniform argument $x$ before replacement the new
floor is $3^h\lfloor x\rfloor+\lfloor3^h\{x\}\rfloor$.
By (4)'s pair bound at gap $h$, except on probability
$O((1+h)/\sqrt n)$ the new count differs by $-h$.
Crossing a mesh boundary costs $O(n^{.08+\tau}H/\sqrt n)$
in total by counting boundaries and bounding binomial
atoms. The tail and dummy convention obey the same
bound. A changed output affects at most two indicators.

Multiplication by $3^h$ preserves uniform measure.
For fixed $h$ apply Parseval in the two positions, after
that multiplication, with translation speeds $1,3^hs$.
In row $i$ the squared spectral weights summed over
outputs and frequencies equal one. Nonzero frequencies
$|\xi_i|\le2^{-\gamma n_i-n_i^{.65}}$ contribute less
than any inverse power by (2) with $\alpha=.60$,
$\beta=.65$ and scale $n_i$, summing over outputs.
For any remaining nonconstant mode the two nonzero
magnitudes $|\xi_1|,3^h s|\xi_2|$ can be within a factor
$4/3$ for at most one $h$. At every other $h$, also if
one frequency vanishes, $L|\xi_1+3^h s\xi_2|\gg2^{n^{.67}}$
since $d=O(w^{.60})$. Hence the averaging multiplier is
exponentially small. The average squared error summed
over outputs is $O(1/H)$. Cauchy-Schwarz gives first
norm $O(n^{.08+\tau}/\sqrt H)$, which with the boundary
cost proves (6).

With independent positions, conditioning on the translated
positions gives rejection probability at most (6) plus
$2^{-n}$ per output. Add (4) for the two failures.
To use this bound in (5), regard the first test as a
function of two original positions of period $P_0=2^{2n+d}$
each. Its probability after averaging over the extra
randomness has variation at most $2^{20n}$ in the second
position uniformly in the first. For fixed $V$ each unit
interval has boundedly many cuts from the two floors
since $3^{b_i}2^{-n_i}<1$. Each $\rho_b$ changes by
$O(|h|)$ under a displacement $|h|\le1$, by measuring
the part of the translation crossing integer boundaries.
The acceptance function is $2^{2n}$-Lipschitz in that
density. Sum the variations over unit intervals.

On any interval of length $M$ in the common argument,
use blocks of length $qP_0$. At fixed first position
modulo $P_0$ the second positions in circumference units
differ from a translated $q$-mesh by at most $1/Q\le1/q$,
using the approximation to $s$ on the successive $q$
periods. Integrating the bounded variation test costs
$O(2^{20n}/q+qP_0/M)$ including the ends. This is
exponentially small for $M=A$ or any later $L$, since
$w^{.999}<\log q\le cw$ and $n=o(w^{.999})$. We obtain
$O(n^{-.08})=O(w^{-.07})$ in (5).

## 5. First trial at small denominator

Split the octave into pieces of length $H_0=2^{cw/2}$,
discarding a final remainder. On a piece starting at $T_0$
use $(p/q)t+(s-p/q)T_0$ in place of $st$ only for
computing the prefix data. The displacement is at most
$H_0/Q$, so a floor changes on exponentially small mass
by interval length. The replacement coefficients and
future tests still use the true slope. Write $t=q(u+\phi)$
with $u$ integral and $0\le\phi<1$. At fixed piece and
fraction the two initial integers have slopes $S_i=q,p$
in $u$ and fixed integral intercepts. For the integer
variant use $u=t$, the given slopes and no partition.

The first $h_i=\nu_2(S_i)$ parities are fixed. After
them the slopes are odd, $S'_i=2^{-h_i}S_i3^{J_{h_i}}$,
of log size $O(w^{.999})$. Set $N_i=n_i-h_i$,
$m=\min N_i$, $M=\max N_i$ in this section. Discard
equality of both the sites and the slopes
$S'_i3^{J_m^{(i)}}$ after $m$ common steps, where the
counts here are taken after the initial $h_i$. Earlier
such equality persists. On the desired event the exclusion
is valid off early stops and the floor error since the
stop set is common.

After dropping comparison success, a given output $b$
multiplies a future test averaged over $t+V$, bounded
by one and $2/L$-Lipschitz in $t$. Replace the periodic
indicator of the output and exclusion by its mean on
$u\bmod 2^M$. Indeed first average the indicator over
$\lfloor2^{\gamma n+1.5B}/q\rfloor$ consecutive shifts
starting at zero, using $q=1$ for integer input. The
Lipschitz and piece boundary errors are exponentially
small. Apply (2) with $\alpha=.999$, $\beta=.9995$.
Outside that frequency range the geometric sum kills
nonconstant modes with multiplier $O(q2^{-.5B})$.
By Parseval the averaged indicator differs from its
mean by less than every inverse power in normalized
second norm. Each piece contains exponentially many
periods even at fixed fraction, since $\log q=o(w)$.
Thus the total weighted error after summing the outputs
and averaging the pieces and fractions is smaller than
any inverse power.

### Comparing the full-period counts

Average the full-period laws over pieces and fractions.
Under this average, uniformly in the original slopes,
apart from mass $O_D(w^{-D})$ for every fixed $D>0$,
a path passing the exclusion has
$$
 \#\{\text{parity disagreements in the common steps}\}
                    =m/2+O(w^{.9996}).                       \tag{7}
$$
We detail the dependence on the intercepts. At every
step agreement or disagreement is predictable because
both slopes in the unread quotient are odd. The first
parity is fair given the past. Thus the count difference
moves by fair signs at disagreements.

Omit the first $\lceil w^{.9995}\rceil$ steps. Split
the remainder into pieces of length $k=\lceil w^{.10}\rceil$
and a final fragment. At elapsed time $v$ in the common
steps write $L_1\ge L_2$ for the slopes reduced by their
greatest common divisor, reordering rows as necessary.
Off arbitrary inverse powers, after the omissions
$\log L_1<v$, since the initial log slopes are
$O(w^{.999})$ and all marginal centered counts are
$O(\sqrt w\log w)$.

First take a piece starting with $\log L_1>w^{.20}$.
We use the counting argument of `tracks_large_slope_ratio`
in `paper/parts/p02_two_starts/several_tracks.tex`.
For the two starts $x_i=S'_i u+I_i'$ after their initial
bits put
$$
 I_*=L_2T^v x_1-L_1T^v x_2.
$$
Fix the counts and hence slope order and reduced slopes.
The contribution
$$
 2^{-v}(L_2 3^{J_v^{(1)}} I'_1-L_1 3^{J_v^{(2)}} I'_2)
$$
is fixed. The rest is bounded
by $2L_1 w^{D+10}$ off the tails $U_v>w^{D+10}$, which
are negligible by §1. Thus polynomially many blocks of
$L_1$ consecutive integers cover all these intercepts,
however far from zero. Each value of $I_*$ fixes
$2^vU_v(x_1)$ modulo $L_1$, by multiplying through
by $2^v$ and using coprimality. At fixed count $j$
this numerator determines the word. Indeed for odd
positions $i_1<\cdots<i_j$ starting at zero it is
$\sum_{t=1}^j 2^{i_t}3^{j-t}$. Its binary valuation
gives the first position, then subtract and repeat.
The joint mass per value with the restrictions above
is therefore at most $w^{D+10}/L_1+2^{-v}$.

Given the past, the next $k$ low bits of the second
site are uniform. The first site modulo $2^k$ is then
determined by $I_*$ since $L_2$ is odd. Averaging the
conditional bad probability over $L_1$ consecutive
intercepts costs at most
$2\exp(-2kw^{-.08})+O(2^k/L_1)$ for a disagreement
fraction outside $1/2\pm w^{-.04}$. This follows by
comparison with uniform intercept modulo $2^k$, which
gives independent uniform sites. This bound absorbs
the polynomial losses in the joint masses, blocks,
counts and piece starts. No division by the probability
of a given count pair is used.

In pieces starting below or at that threshold, every
step lies at one of $O(w^{.20})$ possible count-difference
levels. Indeed the log ratio before ordering is affine
in that difference with slope $\theta$ and changes by
at most $\theta$ per step. The reduced slopes also have
log size $O(w^{.20})$ throughout each piece, since a
step multiplies each by at most three before reduction.
At each level the number of departures is
$O(\sqrt w\log w)$ off superpolynomial tails. To see
this subtract from absolute distance to the level its
predictable drift, which is one exactly on departure
and zero otherwise. Apply bounded-difference martingale
tails to this martingale and to the count difference.
Entries exceed departures by at most one.

At unequal slopes, holding for $u'$ steps requires
sites congruent modulo $2^{u'}$ by the parity bijection.
The slope difference has binary valuation $O(w^{.20})$
because the common factor is odd. The unread quotient
thus bounds this probability by
$\min(1,2^{O(w^{.20})-u'})$. At equal slopes use the
exclusion. A hold of length $\lceil w^{.20}\rceil$
now requires a **nonzero** site difference divisible by
$H=2^{\lceil w^{.20}\rceil}$. This event at equal slopes
is periodic in the original integer variable. Its
unweighted mass therefore transfers back from the full
period to the actual pieces and fractions with exponentially
small error, including the floor replacement.

In the real octave, for fixed elapsed times $k_i=h_i+v$
and total counts $j_i$, this actual site difference,
up to sign, is
$$
 (3^{j_1}2^{-k_1}-s3^{j_2}2^{-k_2})t+O(w^{D+10}).
$$
The error bound follows simultaneously by §1 and Markov
on the two offsets and multipliers. Before imposing those
counts, the absolute linear term ranges from $B'$ to
$2B'$ for some $B'\ge0$. If $B'<H/3$ there is no such
multiple. Otherwise intervals about the multiples cost
$O(w^{D+10}/H)$ of the octave. Sum over the polynomially
many times and counts. In the integer variant the
homogeneous difference is zero at equal slopes, so the
offset bound alone suffices.

Consequently the time in small-slope pieces is at most
$O(w^{.20}\sqrt w\log w\cdot w^{.20})$. Indeed each
visit to a level beginning in such a piece, or continuing
into it, has at most $O(w^{.20})$ steps left there from
the first such date. The union bounds apply at every
possible date with that slope bound. Together with the
omissions and the large-slope error this proves (7).

### A uniform upper mass

Read two independent fair sign streams, one for agreements
and one for disagreements, to choose the first parity
at each step. For comparison choose the stream by a
fresh independent fair coin at each step, reading the
same streams in order from the beginning. This makes
two independent fair parity words. The new disagreement
count is within $O(\sqrt w\log w)$ of $m/2$ off negligible
tails. In both constructions each stream therefore
stops within $O(w^{.9996})$ of $m/2$ on the retained
paths. Centered sums over this window in either direction
are $O(w^{.4999})$ outside arbitrary inverse powers by
fair tails, since $.9996/2<.4999$. These estimates use
unconditional streams before restriction.

The initial $h_i$ bits are marginally fair up to negligible
error after averaging pieces and fractions by the original
floor comparison. The final $N_i-m$ bits are marginally
fair by the full-period law. Both lengths are $O(w^{.999})$.
Pad the independent words at those ends with independent
fair bits. All four end corrections in centered counts
are $O(w^{.4999})$ apart from averaged exceptions. Thus
for each output cell we may use the probability of two
independent binomials of lengths $n_i$ in that cell
enlarged by $Cw^{.4999}$ in each coordinate, plus the
exceptional mass belonging to the cell. Charge the dummy
tails separately. The enlarged probabilities are common
to every piece and fraction. Their total excess over
the ordinary rounded law is $O(w^{-.00004})$ by the
binomial atom bound at $O(n^{.00005+\tau})$ boundaries.

Pull these uniform upper masses outside the future
integrals. For integer input replacing the integer
average of each smoothed test by its continuous average
costs $O(1/L+1/A)$ by its Lipschitz bound. In either
case discarding the far end costs $O(L/A)$. The result
is a positive upper sum over fresh real draws.

## 6. Accumulating the clock corrections

For every event on the stopped labels and clocks requiring
distinct labels, §§3 to 5 bound its probability above
by a positive sum $\mathcal K$ of the corresponding fresh
probabilities with corrections (3), plus $O(w^{-1000})$.
The weights do not depend on the event. Write $\lambda=n/w$.
The main weights are bounded by the independent rounded
count law at lengths $n,n+d$. All additional weights
together are $O(\lambda w^{-.00002})$, since $\lambda$
is bounded below by a fixed positive constant for small
denominator and comparable to $w^{-.002}$ otherwise.
For every output,
$$
 w/2\le w'\le w-c_1\lambda w,\qquad |Z|\ll w^{1/2+\tau}
$$
for an absolute $c_1>0$, and for main outputs
$w'=w-\gamma n+O(w^{1/2+\tau})$.

Use $r=1$ for the difference, $r=2$ for the pair.
Let $G_w$ be the centered Gaussian density in dimension
$r$ of covariance $\sigma^2 w I_r$, with $\sigma^2=2/\gamma$
for the difference and $1/\gamma$ for the pair. Set
$\epsilon=10^{-6}$ and
$$
 P_w(x)=w^{-r/2}(1+|x|^2/w)^{-4},\qquad
 F_w=G_w+w^{-\epsilon}(P_w-C_0G_w).
$$
For sufficiently large fixed $C_0$, then large $w$,
$F_w\ge G_w/2$ and
$$
                \mathcal K[F_{w'}(x-Z)]\le F_w(x).            \tag{8}
$$
To verify it apply $\mathscr D=\partial_w-(\sigma^2/2)\Delta_x$.
It kills $G_w$. For $z=|x|^2/w$, the ratio of
$\mathscr D(w^{-\epsilon}P_w)$ to $w^{-1-\epsilon}P_w$
is
$$
 -r/2-\epsilon+\frac{4z+4r\sigma^2}{1+z}
                   -\frac{40\sigma^2 z}{(1+z)^2}.
$$
It is positive near infinity. On the remaining compact
range the contribution $C_0\epsilon G_w/P_w$ gives a
strictly positive lower bound for the total ratio.
Differentiating $G_u*F_{w-u}$ and integrating from zero
to $\gamma n$ therefore gives, for $g$ of density
$G_{\gamma n}$,
$$
 F_w(x)-\mathbb E F_{w-\gamma n}(x-g)
                   \gg\lambda w^{-\epsilon}P_w(x).
$$
Here $G_u*P_{w-u}\gg P_w$ by restricting to displacements
of norm at most $\sqrt w$.

For $w/2\le h\le w$ derivatives of $F_h(x-y)$ of spatial
order $0\le j\le3$ are bounded by
$Cw^{-j/2}P_w(x)(1+|y|/\sqrt w)^8$. A height derivative
has the same bound with $w^{-1}$. In units of $P_w(x)$
the additional weights cost $O(\lambda w^{-.00002+8\tau})$.
For the main weights increase to the retained independent
law by positivity. Replacing height by $w-\gamma n$ and
undoing rounding costs
$$
 O\left((w^{-1/2+\tau}+n^{1/2-a}/\sqrt w)w^{8\tau}\right).
$$
Omitted binomial tails cost less than any inverse power
even with the polynomial weight. Remove the extra $d$
fair signs at cost $O(\sqrt{d/w})$ by Cauchy-Schwarz
and bounded normalized walk moments. Finally replace
the $2n$ independent signs one at a time by independent
standard Gaussians along the same projected vectors.
Taylor expansion cancels through order two. The third
derivative bound and bounded normalized moments give
total error $O(nw^{-3/2})$. The resulting covariance
is $\sigma^2\gamma n I_r$. All errors are
$o(\lambda w^{-\epsilon})$ for both choices of $n,a$.
This proves (8).

Start at height $W$. Iterate until first crossing below
a fixed large $W_0$, chosen so positivity also holds on
the last step. Write $S$ for the sum of the corrections
so far. On any collection of nodes with none extending
another, the total weight in
$R/2\le w\le2R$, $|S-x|\le\sqrt R$ is $O((R/W)^{r/2})$.
Indeed apply (8) to $F_w(x-S)$, which is $\gg R^{-r/2}$
there, whereas $F_W(x)\ll W^{-r/2}$. Also the total
descendant weight on any such collection below one node
is bounded by a constant times that node's weight.
Normalize each nonzero outgoing sum to one. The product
of the removed masses is at most
$\exp(C\sum\lambda w^{-.00002})=O(1)$, since the
height drop bounds the sum of $\lambda$ in each dyadic
band by a constant.

Each path visits a band at most $O(R^{.002})$ times.
Take first entrances into a ball in that band, then
sum over later visits using the descendant bound.
A ball of radius $CR$ takes $O_C(R^{r/2})$ balls of
radius $\sqrt R$. Hence the weight of all nodes with
$|S-x|\le CR$ in the band is
$O_C(R^{.002+r}W^{-r/2})$.

Charge the initial error once on the union event of
part (a). Thereafter a fixed second label $v$ costs
at most $\min(p_v,Cw^{-1000})\ll p_v^{.99}w^{-10}$
in additive error by (1) and positivity. The error
is needed only at $|S-a(v)|\ll w$, since each remaining
clock has magnitude at most $16\log X_i$ for current
start $X_i$. The total in a dyadic band is thus
$O(p_v^{.99}R^{-10+.002+r}W^{-r/2})$. At the terminal
crossing use $p_v$ itself in the fixed terminal band.
Summing over bands and then over labels by (1) proves
part (a). No suffix time bound conditional on the
label was used.

## 7. From clocks to products

Put $X=2^N$, $q=4/3$, $\delta=1/(XN^2)$ and use the
lists in part (b). At the first visit to $y$ the product is
$$
 D_y(x)=(x/y)2^{-M_y(x)}q^{-J_t(x)},
 \qquad M_y(x)=t-2J_t(x).
$$
For one exact multiplier all possible reduced ratios
$x/x'=a/b$ have the same valuations away from two and
three. There are $O((1+\log L)^2)$ through height
$L=\max(a,b)$, since each of the two free valuations
has $O(1+\log L)$ choices. Each ratio specifies at
most one difference $M_y(x)-M_z(x')$ by multiplicative
independence of two and $q$.

On a ray $x=au,x'=bu$ of height $L\le N$, remove the
powers of two in $a,b$ by initial halvings. Adjust the
clock difference by those known lengths. No such
departure is odd, so none belongs to $D\cup\{y,z\}$.
At a strict first visit the first stop there must be
$y$. An earlier site in $D$ contradicts strictness
and an earlier visit to $z$ contradicts disjointness.
The second label $v$ differs from $y$ and reaches $z$.
Its fixed suffix adds $M_z(v)$ to the stopped clock.
Thus the required stopped difference is a function of
$v$ alone. This remains true when the suffix is long.

Apply the integer case of (a) to dyadic octaves of
$u\le X/L$ starting at or above $2^{N/2}$, enlarging
the final octave. The odd slopes are at most $N$.
The smaller inputs cost $O(\sqrt X)$ per ray. Summing
the bounds $O(X/(L\sqrt N))$ on dyadic height ranges
uses $\sum_{j\ge0}(1+j)^2 2^{-j}<\infty$. Above height
$N$ use $X/L$ per ray for a total $O(X(1+\log N)^2/N)$.
This gives $O(X/\sqrt N)$ ordered pairs per exact
multiplier.

For the stated tolerance, fix a multiplier $\lambda$.
Group the ratios by
$$
 R=\frac{y}{z\lambda}2^d q^j,\qquad
 d=M_y(x)-M_z(x'),\qquad j\in\mathbb Z,
 \qquad (1+\delta)^{-1}\le (x/x')/R\le1+\delta.
$$
There are $O(N)$ choices of $d$ by the deadlines and
$O(N)$ relevant $j$ per $d$ since $1/X\le x/x'\le X$.
In each sector of the square $[0,X]^2$ containing
noncollinear rays, the number of integer pairs is at
most a constant times its area. Triangulate the convex
hull of the points and the origin, using all points
as vertices. Each triangle has area at least $1/2$.
The sector area is $O(\delta X^2\min(R,1/R))$ by
integrating in the direction of the shorter width.
Summing the geometric tails over $j$ costs $O(1)$
in the minimum, so all such sectors cost $O(X/N)$.

In a single-ray sector of primitive height above $N^4$
there are at most $X/N^4$ pairs. Over all sectors this
costs $O(X/N^2)$. Every remaining occupied sector fixes
an exact multiplier within a factor $1+\delta$ of
$\lambda$, by replacing $R$ by the actual ratio.
Group the differences $d$ into boundedly many intervals
of length $N/100$. In one interval the ratio of two
such exact multipliers is
$$
 (A/B)2^u q^v,\qquad A,B\le N^8,\qquad |u|\le N/100
$$
with integer exponents and positive integers $A,B$.
Its absolute logarithm is at most $2\log(1+\delta)$,
so $|v|\le N/20$ eventually. The denominator is at most
$N^8 2^{|u|+2|v|}<2^{N/2}$, forcing the ratio to be
one. The exact estimate therefore bounds the entire
numerator by $O(X/\sqrt N)$, even counting pairs.

Finally use
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
at modulus one, with $\alpha=\epsilon=1/2$, $K=0$,
$u_1=-1$, $u_2=1$. The log ratio $V=N-\log y$ is
at least $N/2$. This gives $\gg X/y$ strict first
visitors through $X$, with date below
$V/\gamma+\sqrt V<5N$ eventually since $1/\gamma<5$.
Dividing the pair bound by that supply proves (b),
including reuse of witnesses.
