---
name: theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_proof
desc: |
  Prescribing the low block leaves a multiple of a power
  of three. Separate two ranges of the gap in exponents.
  The lower orbit determines which range occurs.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_proof

***

For [[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_index|L15490]]
use the notation and assumptions of the card. We prove the
integer laws first. Only prime samples need (P).

## 1. The two bits

Write $P(z)$ for the set of positive starts visiting $z$.
By [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
it has a density, positive when $3\nmid z$. In particular
$P(5)$ and $P(16)$ have positive densities. They are
disjoint, since the orbits from 5 and 16 go next to 8
and neither target occurs thereafter. Thus $0<v<1$.
Also $d>0$. A start missing one eventually makes an odd
departure, whose successor $z$ is prime to three and still
misses one. Then $P(z)$ misses one too, since the orbit of
one stays in $\{1,2\}$. This gives $d<1$.

For $0\le i<2^k$ set $A_i=J_k(i)$ and $t_i=T^ki$. At each
date $j\le k$ the lifted start satisfies
$$
 T^j(2^kx+i)=2^{k-j}3^{J_j(i)}x+T^ji.
$$
Induct on $j$, since before $k$ the first term is even.
No visit to one or five is possible before $k$ for $x>5$.
At the end
$$
 0\le t_i<2\cdot3^{A_i}.
$$
Indeed if the odd departures before $k$ occur at dates
$u_1<\cdots<u_{A_i}$, then
$$
       2^k 3^{-A_i}t_i=i+\sum_{r=1}^{A_i}2^{u_r}3^{-r}<2^{k+1}.
$$
Thus we compare the two sites $3^{A_i}x+t_i$ for $i=a,b$.
Order them so $A_a\le A_b$. Write
$$
     y=3^{A_a}x+t_a,\quad y'=3^G y+I,\quad
     I=t_b-3^G t_a,\quad w=B+\theta A_a.
$$
In particular $\ln(2+|I|)=O(k+1)$. Up to changing $O(1)$
terms the input $y$ is uniform in one class modulo $3^{A_a}$
in $(2^w,2^{w+1}]$.

## 2. Small and large gaps

For $G=O(\sqrt B)$, use
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
with $F=\{1\}$ or $\{5\}$ and affine pair $(G,I)$. When
$G=I=0$ both lifted sites coincide. Otherwise each bit is
determined by its completed label. The joint law conditional
on permanent disagreement tends to independent copies, and
unequal bits with eventual agreement have probability $o(1)$.
The probability of permanent disagreement is
$\operatorname{erf}(D\sqrt{\gamma/w})+o(1)$, where
$D$ is the constant called $L$ there. This equals the
limit in the card by the first section of that proof.
The lower row has odd slope on the fair bits. The stated
bound for $D-G$ there uses the initial gap only through
the normalized intercept, hence applies also at large gaps.
For the octave subtract the two initial interval counts
in the same class. They have sizes $X+O(1)$ and $2X+O(1)$
before exclusions. The exclusions $y'\le0$ cost $2^{o(B)}$,
and $w,w+1$ are both asymptotic to $B$. The ternary depth
is $o(w)$.
By [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|Section 1 of the proof]],
$0\le D-G\ll 1+\sqrt{\ln(2+|I|)}=o(\sqrt B)$.
Hence the probability of a bit change is (1) for $f,h$.

Suppose now $G/\sqrt B\to\infty$. Use
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
on the two positive rows $y,y'$ to erase the ternary class.
Indeed the number of consecutive integers is $2^{w}+O(1)$,
both slopes and the modulus have logarithm $o(w)$, and
$n=\lfloor B/4\rfloor$ exceeds the stated threshold with
a fixed linear margin. The labels are determined by the
sites at $n$ because both rows stay above five until then,
by $Tz\ge z/2$. The change in any test is $o(1)$.

Take $z$ uniform in $[1,2]$. Up to $O(2^{-w})$ total variation
the new $y$ is $\lfloor2^wz\rfloor$ with an independent
uniform fraction $r=\{2^wz\}$. Compare $y'$ with
$$
             \lfloor 2^w3^G z\rfloor=3^G y+\lfloor 3^G r\rfloor .
$$
For fixed $r$ the translation has log size $O(k+1)$. Modulo
$2^n$ the variable $3^G y+I$ runs through complete residue
systems, with an incomplete part of relative size
$O(2^{n-w})$. Use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at degree zero on these residues. Equality of the sites at
$n$ for two translated starts depends only on the residue
when the counts also agree, by the affine formula. Thus the
probability of different bits is $O(\sqrt{(1+k)/B})+o(1)$,
again because there are no early visits.

The separated scales lemma `lem_separated_scales` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`
applies to these two floors with $I_0=[1,2]$, gap $G$,
and translation zero. Indeed $G/\sqrt w\to\infty$ and
$G\le B^{0.58}\le2w^{0.6}$. Its centered product has mean
$o(1)$ and each marginal tends to its natural law by
subtraction at the endpoints. Thus the bit change has
probability $2p(1-p)+o(1)$, again (1). Every sequence of
gaps admits a subsequence in one of the two ranges, proving
the uniform additive error by contradiction.

## 3. Fixed starts and finite tests

For every prefix $i$ use the single-row comparison of
L14125 on $3^{A_i}x+t_i$, exactly as in Section 2. A visit
to five after the first $n$ steps in this row, with its
date or absence, is a function of the site at $n$. On the
resulting unrestricted octave of log height $w_i=B+\theta A_i$
use
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
at the singleton $\{5\}$. Apart from $o(1)$ of all starts,
any visit occurs by $\lceil5B\rceil-k$, since $w_i\sim B$
and $1/\gamma<5$. The bound is uniform over $i$. This proves
the replacement of $h$ by $h_B$.

The orbit of 1 alternates, so $A_1=k/2+O(1)$. For each fixed
$b$ reaching one, $A_b=k/2+O_b(1)$. A path missing one
has every odd site at least three, so
$$
  1\le T^k b\le b\,2^{-k}(10/3)^{A_b}.
$$
For $k=\lfloor\sqrt B\rfloor$ this gives (2) by (1) and
Section 1. In particular this test need not change the
identity of a fixed proposed miss as $k$ grows.

## 4. The lower octave

Take $a$ uniform on $(2^L,2^{L+1}]$ as in (3). Let $t$
be the earliest date minimizing $2^{t/16}T^t a$, and
$z=T^t a$. By
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and L14131, outside probability at most $\epsilon$, for
fixed $\epsilon>0$ and all large $L$,
$$
 z=O_\epsilon(1),\qquad t=L/\gamma+O_\epsilon(\sqrt L).
$$
A tail bound for starts through $2^{L+1}$ costs at most
a bounded factor on restricting to this octave. The sites
before $t$ are distinct. A repetition would put the minimizing
site on a cycle with an earlier, cheaper occurrence. The
shortcut product gives
$$
 \log_2 z=\log_2 a-t+\theta J_t(a)
    +\sum_{\substack{0\le i<t\\T^ia\ \mathrm{odd}}}
                 \log_2(1+1/(3T^ia)).
$$
The sum is $O(\ln(2+t))$ by distinctness. Therefore
$J_t(a)=t/2+O_\epsilon(\sqrt L)$. Moreover
$(k-t)/\sqrt B\to+\infty$ and $\sqrt L=o(\sqrt B)$.

If $a$ reaches one, so does $z$, and it does so within
$O_\epsilon(1)$ steps since only finitely many $z$ remain.
Thus $A_a-A_1=o(\sqrt B)$. Otherwise apply the product
bound of Section 3 from $z$ for $k-t$ steps. Then
$$
 A_a-A_1\ge
 \left(\frac1{\log_2(10/3)}-\frac12\right)(k-t)
                      -O_\epsilon(\sqrt L+1).
$$
The ratio of this lower bound to $\sqrt B$ tends to infinity.
Now average (1) and let $\epsilon$ tend to zero. The success
fraction tends to $d$, giving (3). Restricting to odd $a$
costs at most a bounded factor in exceptional probabilities
and leaves that limiting fraction unchanged by $f(2x)=f(x)$.

For comparison, on all $0\le a<2^k$ the parity word is
uniform. Indeed shifting a start by $2^j$ preserves the first
$j$ parities and toggles the next. Thus $A_a$ is binomial
with parameters $k,1/2$. Its mean absolute difference from
$A_1$ is $O(1+\sqrt k)=o(\sqrt B)$, and the left side of
(3) tends to zero without any information about $d$.

## 5. Prime sampling

Use the [record comparison](records.md) at $K=5$ and a
sufficiently late date in (5) on the two lifted rows. Their
slopes are $2^k$ with $k=o(B)$. The first date and site
in $[1,5]$ determine both bits, and also $h_B$, by following
that site's trajectory. This proves the assertions under
primality of $Wx+c$.

For $x$ itself prime, write $x=2u+1$ and use $W=2,c=1$ on
the octave with left endpoint $X/2$. Endpoint rounding costs
$o(1)$ by the [prime count](progressions.md). The new slopes
$2^{k+1}$ still fit. This compares prime $x$ with odd $x$.
Couple the latter with uniform $x$ by shifting even values
up by one, at cost $O(1/X)$ at the ends. In each lifted row
the shift after the prefix is $3^{A_i}$. Under unrestricted
$x$ the chance that the row fails to agree with its shifted
copy by $\lfloor B/4\rfloor$ more steps is $o(1)$ by the
complete residue argument of Section 2. Restricting this
failure to even $x$ costs at most twice as much. Agreement
suffices for all three tests.

For a prime $a$ from the lower octave, first remove any upper
prime restriction with $a$ fixed. For each fixed large $x$
the first test in (3) is a function of $(J_k(a),T^k a)$
by Section 1, also for the finite clock. Use $a=2u+1$
and the same prime comparison at the lower scale $2^{L-1}$,
row $2u+1$, date $k$, and cutoff one. The date in (5)
is admissible since $\gamma k>L$ eventually. Uniformity
in the record test allows averaging over upper $x$. This
reduces to the odd lower sample of Section 4.

Finally condition on $a$ in (4). Each allowed class has
$(2+o(1))X/\ln Y$ primes uniformly by the prime count at
$W=2^k,c=a$. The condition $Y<Wx+a\le2Y$ changes only
$O(1)$ quotient endpoints from $(X,2X]$. Thus the class
law is within $o(1)$ in total variation of uniform on the
allowed residues. For each class remove the upper primality
first, as above. The remaining experiment is precisely (3)
with the lower digit uniform over all odd integers or over
all primes of the smaller octave. This proves (4).

## 6. Relative comparison

Set $U=\operatorname{erf}(D\sqrt{\gamma/B})$. An identical
pair after the prefix gives $D=0$ and no mismatch. Otherwise
$D\ge1$ by Section 1 of the proof of L14401, so
$U\gg B^{-1/2}$. For $h$ under integer sampling, Section 2
already gives (1a). For bounded $G/\sqrt B$ the two initial
interval estimates at $w$ and $w+1$ have errors $o(U)$ by
the relative assertions of L14401. Indeed concavity of the
error function gives a change of relative size $O((k+1)/B)$
on replacing either log height by $B$. Rounding and exclusion
errors are exponentially small. If $G/\sqrt B\to\infty$ then
$U\to1$ and (1) suffices.

Expose $r=\lfloor10^{-5}B\rfloor$ further bits of $x$.
Let $E$ be failure to agree in site and adjusted count
of $y,y'$ after $r$ steps. This is a union of residues
$u\bmod 2^r$ by the affine formula. Both sites stay above
five through this date, so both mismatches vanish outside
$E$. Its fair mass is $O(U)$. Indeed for bounded $G/\sqrt B$
use the fair assertion of L14401 at $r$, since
$\ln(2+|I|)=o(r)$ and $G=O(\sqrt r)$. This gives mass
asymptotic to $\operatorname{erf}(D/\sqrt r)=O(U)$.
For $G/\sqrt B\to\infty$ use the trivial bound. As in
Section 2 these ranges give a uniform bound by subsequences.

On $x=2^r z+u$, $0\le u<2^r$, the two initial residues
become $i'=2^ku+i$ for $i=a,b$. At date $k+r$ the
corresponding row is $3^J z+T^{k+r}i'$, $J=J_{k+r}(i')$.
Under ordinary sampling this is a uniform ternary class
on the octave of log height $w'=B-r+\theta J$, up to
$O(2^r/X)$ by Section 1. Since $\theta J<0.0001B$ eventually,
L14125 applies there with $\beta=0.01$, $\eta=0.1$ and
date $\lfloor B/4\rfloor$ to the identity row. Indeed the
date exceeds $\theta J/\gamma+0.1w'$. There are no visits
before that date in the new row. By L14131 and
$k+r+w'/\gamma<4.9B$, replacing the infinite test by the
finite test costs $o(1)$ uniformly in $u$. Both event
indicators are zero off $E$, so the summed cost is $o(U)$.

For the prime restriction the new class is
$2^{k+r}z+2^k u+c$ prime. Here $k+r\le(B-r)/10000$
eventually. Apply (5) under (P) to the two rows
$2^{k+r} z+i'$ at quotient scale $X/2^r$, with cutoff
five. This compares each conditional mismatch probability
up to $o(1)$ uniformly. By (7) the class masses for either
sampling law are $(1+o(1))2^{-r}$ uniformly, including
the negligible endpoint changes in the quotient. Summing
only over $E$ gives an error $o(U)$ and proves (1a).

## 7. Short prefixes on one prime

In the range of (4a), apply (1a) at fixed $a$, with $c=a$
and comparison digit one. Since $D=G+O(1+\sqrt k)$ and
$k=o(\sqrt B)$, expansion at zero gives, uniformly,
$$
 \frac{\sqrt B}{k}\Pr(h_B(p)\ne h_B(p-a+1)\mid a)
                     =C_v |A_a-A_1|/k+o(1).
$$
Endpoint errors remain negligible even after multiplication
by $\sqrt B$. The right side is bounded, so the class
count and then the lower prime comparison in Section 5
replace the average by the ordinary odd-digit average.
Here $k/L\to\infty$, and the required statistic is a
function of the date-$k$ count alone.

On digits reaching one the contribution tends to zero by
the bounded visit argument in Section 4, since $t=O_\epsilon(L)$
and $L=o(k)$. On every miss Section 3 gives
$$
      c_0-O((L+1)/k)\le |A_a-A_1|/k\le 1/2+O(1/k).
$$
The odd-digit miss fraction tends to $1-d$, proving (4a).
