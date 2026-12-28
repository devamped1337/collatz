---
name: theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_proof
desc: |
  Bound the reciprocal mass of all cuts by the visitor
  density. Expand the occupation separately at each cut.
  Average the corrections outside a sparse set and test
  them at a curved boundary.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_index|the relative estimates of L16085]]
using the strict rows of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Use $s_*=1/16$ and $\theta=\log_2 3$. A unit means a
positive integer prime to three.

## 1. Cost of the cuts

We first allow even targets too. Write $\mathcal C_y$ for
the cycle of a periodic target and the empty set otherwise.
For nonperiodic $w$ let $Z_w$ consist of the visitors $z$
to $w$ satisfying $2^{s_* i}T^i z\ge z$ through the first
visit. Use $L_y=Z_y$ for nonperiodic $y$. For periodic
$y$ take the union over $w$ just outside its cycle, that
is, $w\notin\mathcal C_y$, $Tw\in\mathcal C_y$.

By `first_visit_minima` the cut sites are exactly
$L_y\cup\mathcal C_y$. Each site in $L_y$ receives all
its strict arrivals. At date $l$ these satisfy
$T^l x=z$ and $T^{l-b}x>2^{s_* b}z$ for $1\le b\le l$.
Indeed the first minimum imposes strict inequalities
before it and weak inequalities after it up to $w$.
The suffix to $y$ then has fixed counts $v(z)$. Each
cycle cut receives only its own start.

Let $B_z$ be the limiting strict offset measure of
`strict_bands_measure`. Its total mass is comparable to
one on units, zero on nonunits. The offset $U=z-3^h2^{-l}x$
of a strict arrival lies in $[0,8]$ with $1-U/z\ge D_*>0$
uniformly, also on the limiting support. By `strict_size_law`
and `first_visit_series`,
$$
 d(y)=\sum_{z\in L_y}\int\frac{dB_z(U)}{\kappa(z-U)}
        \asymp\sum_{\substack{z\in L_y\\3\nmid z}}\frac1z.
                                                               \tag{2}
$$
We show for all unit $y$ that
$$
                 \sum_{z\in L_y\cup\mathcal C_y}1/z\ll d(y).
                                                               \tag{3}
$$

Take first a unit $w$ and $3\mid z$ in $Z_w$. Necessarily
$z\ne w$ and $z$ is odd since a halving decreases the tilted
value. All sites after the first step are units. Take the
first minimum on the segment from $Tz$ through $w$, at
$v=T^b z$, $b\ge1$. Then $v\in Z_w$ and
$$
              z\le 2^{s_* b}v\le 2^{s_*}Tz\le 2^{1+s_*}z .
$$
Write $R_i=2^i3^{-J_i(z)}$, where $J_i$ counts odd
departures among the first $i$ steps. For $i\le b$,
$$
 R_i T^i z=z+\tfrac13\sum_{\substack{0\le a<i\\T^a z\ {\rm odd}}}R_a
       \asymp z .
$$
Indeed the ratio to $z$ is a product of $1+1/(3T^a z)$
over odd inputs. The factor at zero is bounded, and for
$1\le a<b$ we have $T^a z\ge 2^{s_*(b-a)}v$.
Thus $R_i\ll2^{s_*i}$ by the cut inequalities, and
$R_b\asymp 2^{s_*b}$. For fixed $v,b$ there are only
boundedly many possible counts $J_b$. For each count
the displayed sum places $z$ in an interval of length
$O(2^{s_*b})$.

Set $r=\lfloor s_* b\rfloor$. The bound on $R_r$ forces
$J_r\ge (1-s_*)r/\theta-O(1)$, with coefficient above
$1/2$. Each parity word of length $r$ occurs once per
$2^r$ consecutive integers. In fact adding $2^r$ leaves
the first $r$ bits unchanged and adds $3^{J_r}$ to
the endpoint, switching the next bit. This proves the
bijection by induction. A fair binomial tail therefore
gives $O(2^{(1-\epsilon)r})$ possibilities for some
absolute $\epsilon>0$. Their reciprocal sum is
$O(2^{-c b}/v)$ for some $c>0$. Summing in $b$ and
over unit $v\in Z_w$ pays for the nonunit cuts.

Every cycle site is a unit. The sum of reciprocals
on a cycle is at most twice the sum at its odd sites
by grouping consecutive halvings. For each odd cycle
site $v$ choose an odd unit $x_v=(2^g v-1)/3$ off the
cycle with $1\le g\le6$. The powers of two run through
all six units modulo nine, so two choices give a unit
predecessor, at most one on the cycle. Visitors to
different $x_v$ are disjoint since the next odd site
is already on the cycle. Each set has density
$\gg1/x_v\gg1/v$ by (2) at $x_v$, and they all visit
$y$. Finally for a nonunit entrance $w$ we have
$Z_w=\{w\}$ since only halvings can reach it. We have
$1/w\le2/(Tw)$ and there are at most two entrances per
cycle site. Together these estimates give (3).

## 2. The signed coefficients and the walk

For every $B>0$, uniformly at each cut,
$$
               \sum_{l,h}(1+l)^B |b_z(l,h)|\ll_B1/z .          \tag{4}
$$
At a cycle cut this follows from its single mass and
two negative half masses. At any other cut take the
strict row of date $l$, count $h$, weighted by
$3^h2^{-l}$ per start on the offset $U$. Applying the
same three-term difference as for $b_z$ gives the
signed measure $E_l(h;z,dU)$ of `strict_bands_variation`.
At $l=0$ this includes the empty path. Since
$D(x)=D(z)(1-U/z)$ and $3^h2^{-l}=(z-U)/x$,
$$
 b_z(l,h)=\frac1z\int \frac{G(D(z)a)}a\,E_l(h;z,dU),
 \qquad a=\max(D_*,1-U/z).
$$
The test inside the integral has bounded variation norm
$O(1)$ by monotonicity of $a$ and the product inequality.
The sum of absolute tested values over $h$ is
$O_B((1+l)^{-B-2})$ by the cited lemma. This gives (4).
For $G=1$, summing $b_z$ through length $l$ telescopes
to $\sum_h F_z(l,h)$, tending to
$\int dB_z(U)/(z-U)$ at a strict cut, zero at a cycle
cut. Thus (2) gives the asserted total of $c_0$.

Now take $y$ odd. Let $F(t,j)$ sum $G(D(x))/x$ over
first visitors with $t$ total and $j$ odd steps. Its
three-term difference is the sum of the $b_z$ shifted
by the suffix lengths and counts. Inverting this difference
convolves with $2^{-l}\binom lh$ on nonnegative indices.
The even starts on row $(t,j)$ have weight
$\tfrac12 F(t-1,j)$ since doubling adds exactly one
initial step, preserving the mark. Subtracting these
starts replaces the binomial kernel by its mass one
at $(0,0)$ and
$2^{-l}\binom{l-1}{h-1}$ for $l\ge1$, zero when $h=0$.
At fixed $h$ this is the probability of $(h,l-h)$ after
$h$ steps of the walk, by counting compositions into
positive gaps. The sum on the left of (1) therefore equals
$$
             \sum_z\sum_{l,h} b_z(l,h)U(u+v(z)+(h,l-h)).
                                                               \tag{5}
$$
The expanded absolute sum is bounded by $M\sum|b_z|$.
Applying this also to $|G|$ justifies absolute convergence
of the original sum.

Write $D=D_2$. We have
$$
 \|DU\|_\infty\ll\sqrt M,\quad
 \|D^2U\|_\infty\ll\ln(2+M),\quad
 \|D^3U\|_\infty\ll1.                                         \tag{6}
$$
After $a\ge1$ steps the second coordinate increment has
probability $2^{-a-r}\binom{a+r-1}{r}$ at $r\ge0$.
Its largest mass is $O(a^{-1/2})$ by Stirling, and twice
that mass bounds the summed absolute first differences
by unimodality. Splitting the steps into $k$ nearly equal
blocks and differencing each block once gives
$O_k((1+a)^{-k/2})$ for the summed absolute $k$th
differences by convolution, allowing empty blocks for
small $a$. Apply this to the terms through $a<N=\lceil M\rceil$
in the occupation. The rest is expected occupation
from the random site at step $N$, costing
$O_k(MN^{-k/2})$ after differencing. This proves (6).

Let $\Delta_1$ denote forward difference in the first
coordinate. Twice the renewal identity for $U$ minus
the same identity shifted up in the second coordinate
gives
$$
       (\Delta_1+D)U(w)=-2\mathbf1_A(w)+\mathbf1_A(w+(0,1)).
$$
Along any path of $h$ first-coordinate and $l-h$
second-coordinate steps give these signs $-1,+1$,
respectively. For one step of sign $\epsilon$ the
increments of $U,DU,D^2U$ are $\epsilon DU+O(1)$,
$\epsilon D^2U+O(1)$ and $O(1)$ by this identity, its
differences and (6). Through $a$ steps the value of
$D^2U$ therefore changes by $O(a)$, and $DU$ changes by
the sum of signs times the initial $D^2U$ up to
$O(a^2+a)$. Summing the increments of $U$ now gives
$$
 U(w+(h,l-h))=\sum_{r=0}^2 P_r(l,h) D^r U(w)+O((1+l)^3).
$$
The second coefficient after the linear term is the sum
of products of distinct signs over unordered pairs.
Insert this formula into (5) and use (3), (4) and (6).
This proves (1) at all three orders.

## 3. Averages over ordinary targets

We need examples where each correction survives the sum
over cuts. For $X$ large set $I_X=[X,2X)\cap\mathbb N$,
$m=\lceil\log_2(2X)\rceil$ and
$$
 E=T^m(\{x:1\le x\le2X\})\cup\{x:1\le x\le\sqrt X\},
 \quad Y_X=I_X\setminus\bigcup_{i\ge0}T^i E .
$$
Here and in this section all site sets are integral.
For some $c>0$, $|E|\ll X^{1-c}$. Indeed at most this
many starts have $J_m>3m/5$ by parity coding. The others
have $T^m x\le3^{J_m}(2^{-m}x+1)\le2\cdot3^{3m/5}$
by the affine formula and $3^3<2^5$. Any finite subset
$B$ of the forward closure of $E$ has
$|B|-|TB|\le|E|$. Enclose $B$ in the union of the
first finitely many images including $E$. This union
is contained in $E$ together with its own image, and
cardinality loss is monotone under inclusion. Iterating
on $I_X\setminus Y_X$ gives size at most $(m+1)|E|$
since its $m$th image lies in $E$. Every path has at
most $m$ visits to $Y_X$, since $m$ steps after the
first such visit it enters $E$. In particular $Y_X$
contains no periodic site.

Write $t_y(z)$ for the first visit date. With possibly
smaller $c>0$, uniformly for $0\le L\le(\log_2 X)/4$,
$$
 \sum_{y\in Y_X}\sum_{\substack{z\in Z_y\\t_y(z)>L}}\frac1z
                          \ll e^{-cL}+X^{-c}.                   \tag{7}
$$
For $L<t\le(\log_2 X)/4$ we have
$X2^{-t}\le z\le2X2^{s_* t}$. Since $z\ge2^t$,
the cut test and $T^t z\le3^{J_t}(2^{-t}z+1)$ give
$\theta J_t\ge(1-s_*)t-1$. The binomial tail in each of
$O(1+t)$ octaves saves an exponential, and $z$ determines
$y$ at fixed $t$. Sum over these dates. For longer dates
$z>\sqrt X$ by the deletion. Up to $X^2$ the same test
at $\lfloor(\log_2 X)/4\rfloor$ saves a power of $X$ on
each octave. Above $X^2$ we have $t>\log_2 z$ by the cut
inequality. Use the test at $\lfloor\log_2 z\rfloor$,
giving a summable geometric bound over these octaves.
Each $z$ contributes at most $m$ times in the last two
ranges, proving (7).

Take $G=1$. At a strict cut the coefficients $c_r(z)$
are independent of the target. Define them for every $z$
by the strict rows there. Put $C_r(y)=\sum_{z\in Z_y}c_r(z)$
for nonperiodic $y$. With $J_i$ now the count of ones
among $i$ independent fair bits, put
$$
 Q_i=(1-s_*)i-\theta J_i,\quad
 \tau=\inf\{i\ge1:Q_i<0\},\quad
 q_t=\Pr(Q_i<0\text{ for }1\le i\le t),\quad q_0=1 .
$$
There is no tie at a positive date. The probabilities
$q_t$ and $\Pr(\tau=t)$ decay exponentially by the last
test. Since $P_r(l,J_l)$ is a martingale for each $r$,
$$
 m_r=\lim_{l\to\infty}\mathbb E[P_r(l,J_l)\mathbf1_{\tau>l}]
   =P_r(0,0)-\mathbb E[P_r(\tau,J_\tau)\mathbf1_{\tau<\infty}].
$$
This follows by stopping at $\tau\wedge l$ and using the
exponential bound. We claim
$$
 \lim_{X\to\infty}
   \sum_{\substack{y\in Y_X\\y\ {\rm odd},\ 3\nmid y}} C_r(y)
      =\tfrac12(\ln2)m_r\sum_{t\ge0}q_t .                       \tag{8}
$$

Indeed, inverting the row difference at the strict cut and
using the martingale identity yields
$$
 \sum_h P_r(l,h)F_z(l,h)
   =\sum_{i\le l,j}P_r(i,j)b_z(i,j)
   =c_r(z)+O((1+l)^{-2}/z)
$$
by (4). At fixed $l$ sum this over $aX\le z<2aX$ in any
one class modulo $2^b$, with $a>0$ and $b$ fixed. A word
of length $l$ with $h$ ones reads backwards integrally
on one class modulo $3^h$, since each odd inverse
$(2x-1)/3$ prescribes one successive trit. On it $z/x$
for the resulting start tends to $3^h2^{-l}$. The strict
tests become precisely $Q_i>0$ on all nonempty reversed
prefixes by the affine formula and absence of ties.
Thus the sum on the left tends to
$2^{-b}(\ln2)\mathbb E[P_r(l,J_l)\mathbf1_{\tau>l}]$
by harmonic summation on residue classes. Let $l$ grow.
The sum of $c_r(z)$ has limit $2^{-b}(\ln2)m_r$.
On multiples of three these coefficients are zero,
since the sole strict word has weight $2^{-l}/z$.

For a fixed suffix length $t$, the cuts leading to odd
$y$ in the octave require $Q_i<0$ on all nonempty
forward prefixes through $t$, and an odd next bit, once
$X$ is large. These conditions occupy fraction $q_t/2$
of the binary classes modulo $2^{t+1}$. Within each
such class the condition on $T^t z$ restricts $z$ to
an interval $[aX+O_t(1),2aX+O_t(1))$ for fixed $a>0$.
Removing the deleted targets costs $o(1)$ by (4) and the
bound on their number, with at most $2^t$ preimages each.
The remaining targets are nonperiodic, so these visits
are first visits. Targets divisible by three give zero
since their preimages are nonunits. Apply the class
limit and sum in $t$ using (7) and (4). This proves (8).

## 4. Signs and attainment of the orders

At a crossing $2J_\tau-\tau>0$, so $m_1\ge1/2$ by
the first bit. For $t>120$ a crossing gives
$2J_t-t>t/8$ since $\theta<8/5$, hence $P_2(t,J_t)>0$.
It suffices for $m_2<0$ to compute the surviving
second moment at date 120. Starting with $a_{0,0}=1$
and zero elsewhere, use
$$
 a_{t,j}=[3^{16j}<2^{15t}]\,(a_{t-1,j}+a_{t-1,j-1})
       \qquad(1\le t\le120).
$$
These are the survivor counts. The integer calculation in
[[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence/_index|the evidence]] gives
$$
 \sum_{j=0}^{120}((120-2j)^2-120)a_{120,j}
              =-284390118848546491369273711176084476 .
$$
Later crossings only decrease the survival expectation by
the stopped identity. The sum of $d(y)$ in (8) is bounded
by the $r=0$ case and (2). Thus there are arbitrarily large
targets with $C_1(y)\gg d(y)$ and arbitrarily large ones
with $-C_2(y)\gg d(y)$, by the two nonzero signed limits.

For $A_N$ the supremum is $N$, attained from $(0,2N)$.
At any fixed $(i,f)$ put $r_a=a+i+\lfloor\sqrt{a+i}\rfloor-f$
and write $p_a(r)$ for the second increment mass after
$a$ steps. The first and second differences at $(i,f)$
are the sums over $0\le a<N-i$ of $p_a(r_a-1)$ and
$p_a(r_a-2)-p_a(r_a-1)$ respectively. Stirling in the
mass formula of Section 2 gives
$p_a(r_a-1)\sim e^{-1/4}/\sqrt{4\pi a}$ since
$r_a=a+\sqrt a+O_{i,f}(1)$. The preceding atom divided
by this atom minus one is $(r_a-a)/(a+r_a-2)\sim1/(2\sqrt a)$.
Consequently the differences divided by $\sqrt N$ and
$\ln N$ tend to $e^{-1/4}/\sqrt\pi$ and
$e^{-1/4}/(4\sqrt\pi)$ respectively. By (3), (4) and
(6) these limits pass through the coefficient sums for
fixed $y$. Apply (1) at $s=2$. After dropping both
corrections the error divided by $\sqrt N$ tends to the
first constant times $C_1(y)$. Dropping only the last
correction the error divided by $\ln N$ tends to the
second constant times $C_2(y)$. The selected targets
give both assertions.
