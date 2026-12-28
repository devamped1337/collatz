---
name: theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof
desc: |
  Uniformity of the visitor law removes the doubling remainder
  from the shortcut equation. The reflected tree then gives
  the series, and an extra ternary digit preserves unit starts
  in the lower count.
tags: []
sources: []
created: 2026-12-26T11:36:13Z
updated: 2026-12-26T11:36:13Z
---

# theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|the series and both row counts]].
The only pointwise limits we take before using the finite
shortcut recursion are at fixed positive integers.

## 1. The doubling remainder

For a gap list $G$ of length $m$ put $h_i=\sum_{j\le i}g_j$.
The list is admitted at $z$ exactly when
$$
 z\equiv\sum_{i=1}^m3^{i-1}2^{-h_i}\pmod{3^m}.
$$
Indeed the first digit tests $2^{g_1}z\equiv1\bmod3$.
Multiplying by $2^{g_1}$, subtracting one, and dividing by
three leaves the test for the remaining list at $P_{g_1}(z)$.

At a positive integer $w$, $R_m(w)$ is therefore $\Pi_m(w)$
of `ll_gap_counts` in
`paper/parts/p04_backward_tree/inverse_words.tex`.
This is the sum for odd starts over all durations, including
repeated visits. An even target is allowed. For $3\nmid w$,
`ll_fixed_target` there gives the finite positive limit $c_w$.
If $3\mid w$, all rows with $m>0$ vanish.

Let $d(w)$ be the natural density among positive starts of
those that visit $w$ under $T$, including time zero. In
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
take the whole interval of marks in `first_visit_series`.
It gives
$$
 \delta_X=\sup_{w\ge1}\left|
 \frac1X\#\{1\le x\le X:T^i x=w\text{ for some }i\ge0\}
       -d(w)\right|\longrightarrow0 .
$$
The same theorem gives $c_w^\flat\le\kappa w d(w)$ for
$3\nmid w$, with $\kappa=\tfrac12\ln(4/3)$.
By `first_arrivals_at_one` in that file, $c_w^\flat=c_w$
when $w$ is nonperiodic.

Fix a positive integer $y$. A visit to $2^j y$ forces a visit
to $y$ exactly $j$ steps later. For fixed $X$, the paths from
starts through $X$ that reach $y$ cover only finitely many
sites up to their first visit to $y$. Any $2^j y$ visited
after that first visit would be on a cycle containing $y$.
Such a cycle has only finitely many sites. Thus for all
sufficiently large $j$ no start through $X$ visits $2^j y$,
and $2^j y$ itself is nonperiodic. It follows that
$\limsup_j d(2^j y)\le\delta_X$. Let $X$ tend to infinity.
For $3\nmid y$ this gives
$$
 0\le 2^{-j}R(2^j y)\le\kappa y d(2^j y)\longrightarrow0
 \qquad\text{for large }j.                                      \tag{5}
$$
For $3\mid y$ the left side vanishes.

## 2. The pointwise equation on the trees

For $m\ge1$, split the first gap according as it is one or
larger. Shortening a larger gap by one gives
$$
 R_m(z)=\tfrac12 R_m(2z)+
   \tfrac32\mathbf1_{2z\equiv1\bmod3}R_{m-1}((2z-1)/3),          \tag{6}
$$
omitting the second term off its indicated class. All these
sums are finite since unrestricted lists have total weight
$3^m$.

After $i\le n$ admitted inverse shortcut steps from $y_n$ the
value is at least $CB^{n-i}-1>0$. This follows by induction
using the smaller branch $(2z-1)/3$. For $z=A/2^q$ with
$q>0$ the same branch is $(A-2^{q-1})/(3\cdot2^{q-1})$.
Admission makes $A-2^{q-1}$ divisible by three. Thus either
step removes at least one denominator bit. After $n$ steps
the values are positive integers, and all further admitted
steps preserve that property.

Expand (6) to depth $n$ with $m>n$. There are at most $2^n$
terms, each at a positive integer and with remaining gap count
at least $m-n$. The fixed-target limits give a finite limit
at $y_n$. The same argument at an intermediate vertex uses
only the remaining depth. A unit has positive limit by the
all-doubling path to an integer unit. At a multiple of three
no first gap is admitted.

Pass to the limit in the two terms of (6). Iterating the
result along $J$ doublings gives
$$
 R(z)=\sum_{\substack{1\le g\le J\\2^g z\equiv1\bmod3}}
       3\,2^{-g} R(P_g(z))+2^{-J}R(2^Jz).
$$
Some $2^q z$ is a positive integer, so (5) at this integer
makes the remainder tend to zero. This proves (1) without
interchanging a limit with an infinite sum of branches.

## 3. From the reflected tree to the series

Use the tree in the [[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof|proof of L14157, section 1]].
At $-1$ the intermediate values of a gap list are negative
odd integers. In absolute values an inverse gap sends $w$ to
$v=(2^g w+1)/3$. Since $3v-1=2^g w$ and $w$ is odd, the
forward $U$ path from $v$ returns to $w$ in exactly $g$
steps, with one odd departure. The fixed loop at one has
gap one. Hence the lists of length $n$ are in bijection with
the $v\in V_t$ over all $t$ with $r(v)\le n$. The unique
padding consists of $n-r(v)$ loops at the beginning in
inverse order. The duration is $n+t$.

Each odd departure before first arrival starts at least at
three and multiplies the magnitude by at least $4/3$.
The even departures halve it. It follows that
$$
 v(4/3)^{r(v)}\le 2^t .                                        \tag{7}
$$
In particular every row is finite and $V_0=\{1\}$.

The trits of $y_n$ and $-1$ agree modulo $3^n$. Thus exactly
the same lists of length $n$ are admitted. Their inverse
slopes are $2^{n+t}/3^n$, so the endpoint $-v$ changes to
$$
 -v+\frac{2^{n+t}}{3^n}(y_n+1)=C2^t-v.
$$
This lies in the claimed interval by (7). Iterate (1) for
$n$ gaps, grouping the nonnegative terms by $t$. Each
coefficient after scaling is $B^{-n}3^n2^{-(n+t)}=2^{-t}$,
giving (3), also for the empty list at $n=0$. The restrictions
$r(v)\le n$ increase to the full sets, proving (4) by monotone
convergence. Since $y_1\equiv-1\bmod3$, the term $B^{-1}R(y_1)$
is positive even if $R(y_0)=0$.

## 4. Row counts at the fixed address

Choose an integer $n\ge\max(1,t/\log_2(4/3))$. By (7) and
the padding bijection, $\#V_t=N_{n,t}(-1)$ in the notation of
[[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_index|L14451]].
Its assertion (1) bounds this count by $B^t\exp(o(t))$.

For the reverse bound take $r=\lfloor t/2\rfloor$, $h=r+t$,
and $w=2\cdot3^{r+1}-1$. The target $w$ is positive, odd,
and prime to three. Apply
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
at duration $h$ and odd count $r$ with the constant profile
$r/h$. This ratio tends to $1/3$, so for large $t$ it stays
in a compact subinterval of $(0,1/2)$, below the profile cap.
The estimate is uniform in $w$. It supplies a set of odd
starts prime to three with
$$
 \log_2\#\mathcal X_w
    =hH_2(r/h)-r\log_2 3+o(h)
    =t\log_2 B+o(t),
$$
where $H_2$ is binary entropy and
$H_2(1/3)=\log_2 3-2/3$.

Each start gives a list of $r$ inverse gaps at $w$ because
both start and target are odd. Different starts give different
lists. Transfer them to $-1$. The extra digit in
$w\equiv-1\bmod3^{r+1}$ preserves the final residue modulo
three since each inverse gap removes one digit. Thus every
new endpoint is a negative odd integer prime to three.
Deterministic forward motion for the common duration $h$
keeps the endpoints distinct. An early visit to $-1$ adds
only odd departures after that visit. Negating the endpoints
therefore gives members of $V_t^\times$. This proves the
lower bound for that subset and completes (2).
