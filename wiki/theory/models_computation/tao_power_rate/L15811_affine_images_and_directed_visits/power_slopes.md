---
name: theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/power_slopes
desc: |
  Exclude nonrational coefficients using the binary
  cost of a translation and the finite bounds on
  rational maps with positive common mass.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/power_slopes

***

We finish the [proof](_proof.md) of the
[affine criterion](_index.md). Sections 1 to 5 there
are used only for the decoder, the separated sets
and the results already proved for rational maps.

## 6. An intercept at a power of three

Fix $p\in[p_*,1)$, $d\in\mathbb Z$ and
$b\in\mathbb Q_3$. Suppose a measure of positive
mass on $Y=3^d X+b$ has both marginals dominated by
$\mu_p$. We prove $b\in\mathbb Q$.

Take inverse prefixes $u,v$ of common length $m$,
counts $i,j$ and decoded tails $z,z'$. Write
$$
 L=g_v^{-1}(3^d\cdot)g_u,\qquad
 K(x)=L(x)+2^m b/3^j,\qquad z'=K(z).
$$
The first map omits $b$. It has slope $3^{d+i-j}$
and intercept $(3^d C_u-C_v)/3^j\in\mathbb Z[1/3]$.
It is $L$ that pairs the reversed words on binary
inputs $x,L(x)$, by $g_v L=3^d g_u$ and (5) of
the proof.

Fix $i,j$. As $L$ varies, the domains
$E_K=S_p\cap K^{-1} S_p$ are disjoint for distinct
$L$. The term involving $b$ is fixed. Two possible
right tails at one left tail would differ by a nonzero
element of $\mathbb Z[1/3]$, contrary to (6).
The images $F_K=S_p\cap K S_p$ are likewise disjoint,
since division by the common slope preserves this
additive group.

For the paired forward words use the count difference
$$
 D_t=d+i-j+J_t(L(x))-J_t(x),\qquad 0\le t<m,
$$
where $J_t$ counts the first $t$ odd departures. Call
a position bad if $D_t\ne0$ or the letters there differ.
Use the cost $U$ of [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]](b). It counts disagreements
and positions of nonzero $D_t$, with both counted if
they coincide. For each run of agreements at zero
difference beginning on entrance to zero, including
an initial zero, there is also the charge
$$
             \min(m-t-g,\lceil 2\log_2(g+1)\rceil)              \tag{14}
$$
for a run beginning at $t$ of length $g$.
In particular $U$ bounds the number of bad positions.

At fixed $L$, the sum of geometric mean weights
$\sqrt{P_p(u)P_p(v)}$ on $U\ge r$ is at most
$C e^{-cr}$ by [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]](b). We use a subset of a
permutation on binary residues, with entering exponent
bounded by $m+|d|\le20m$ for large $m$. As in (8),
multiply the bound by $\sqrt{\mu_p(E_K)\mu_p(F_K)}$.
Cauchy over $L$ at fixed counts costs at most one
by the disjointness just proved. Summing over $i,j$
now gives
$$
                 \mathrm{mass}(U\ge r)\le (m+1)^2 C e^{-cr}.    \tag{15}
$$
This argument makes no reduction of the ternary
coefficient $b$ modulo a power of two.

## 7. A single interval of agreement

For a sufficiently large constant $C_0$, the discarded
mass on $U>C_0\log_2 m$ tends to zero by (15).
Require also that the count through every inverse prefix
of length $s\ge\sqrt m$ up to $m$ be at least $ps/2$
on both sides. By exponential binomial tails and
marginal domination this costs $o(1)$ mass.

Number inverse positions $1,\ldots,m$. Position $r$
corresponds to forward time $t=m-r$, with
$$
             D_t=d+J_{u_1\ldots u_r}-J_{v_1\ldots v_r}.
$$
Consider the integers $q=\lceil\sqrt m\rceil 500^a$
with $a\ge0$ integral and $250q\le m$. On any retained
pair, only boundedly many intervals $(q,20q]$ contain
a bad position. Indeed, for such a failure the interval
$(100q,200q]$ contains a stretch of good positions of
length at least $c q/\log m$, by the bound on bad
positions. Extend it to the entire run. Good positions
are agreements at zero difference. A maximal run begins
in forward order at an entrance to zero or the initial
time, since a disagreement at $D_t=0$ gives $D_{t+1}=\pm1$.
Its lower inverse cut $m-t-g$ lies between $q$ and
$200q$ by the earlier bad inverse position. Its charge
(14) is at least a constant times $\log m$. Different
failed intervals have disjoint ranges for this cut.
The bound on $U$ proves the assertion.

The number of candidate intervals tends to infinity.
Averaging, we may select one deterministic $q=q(m)$
with no bad position on $(q,20q]$ for a set of pairs
of mass bounded below by a fixed positive constant.
Here $q\to\infty$.

Use $u,v$ now for the two length $q$ prefixes of
such a pair. The agreement implies $J_v=J_u+d$,
and the tails after this cut agree in their next
$19q$ inverse letters. Consequently
$$
 b_q=(C_v-3^d C_u)/2^q,\qquad
 v_3(b-b_q)\ge J_{v_1\ldots v_{20q}}\ge10pq>5q,                 \tag{16}
$$
where the longer word in the subscript denotes the
original right prefix. Indeed $2^q(b-b_q)$ is
$3^{J_v}$ times the difference of the tails.
For fixed $q,d,b$ there is at most one such rational
$b_q$. A difference cleared by $2^q3^{\max(0,-d)}$
is an integer of magnitude $O_d(3^q)$ by (4), while
a nonzero difference would require divisibility by
$3^{5q}$.

Write $f_q(x)=3^d x+b_q$. Every observed prefix pair
on this event satisfies $f_q g_u=g_v$. Only the
prefixes are being matched. The full outputs need not
satisfy the relation for $b_q$. These matches already
hold at the shorter length $t=\max(0,-v_2(b_q))\le q$.
Indeed cut first at $t$. The map between the remaining
words has unit slope at two and intercept integral
there, by Section 4. It takes one remaining word map
to the other. The remaining words have equal length
and their reversed parities come from the same binary
input by (5), so they agree. The map between them
is the identity.

Group the event by the shortened pairs. Each pair
has mass bounded by the lesser of its two Bernoulli
weights. Thus $R_p(f_q)$ is bounded below by a fixed
positive constant. Section 5 for rational maps leaves
only finitely many possibilities for $f_q$. An infinite
subsequence then has constant $b_q$, and (16) forces
that constant to be $b$.

## 8. The two coefficients

Suppose $f(x)=ax+b$ with $a\ne0$ has positive overlap
from $\mu_p$ to $\mu_q$, allowing $p\ne q$. There is a
Borel set $A$ of positive $\mu_p$ measure on which
$$
                    f_*(\mu_p|_A)\le C\mu_q.                   \tag{17}
$$
Indeed pull a nonzero common part back through $f$ and
take a positive level of its density against $\mu_p$.
Put $A_u=g_u^{-1} A$ for each length $m$ word $u$.

There are distinct words $u,v$ of the same count with
$\mu_p(A_u\cap A_v)>0$ for all sufficiently large $m$.
Otherwise almost every tail admits at most one word
per count. The sum
$\sum_u P_p(u)\mu_p(A_u)=\mu_p(A)$ would then be at most
$(m+1)p^m$. On the common set the outputs $f g_u(z)$,
$f g_v(z)$ differ by the translation
$$
                     a(C_v-C_u)/2^m .
$$
Each marginal is dominated by a constant times $\mu_q$
by (17) and $P_p(u)(g_u)_*\mu_p\le\mu_p$, likewise
for $v$. Rescale the common mass to apply Sections 6
and 7 at bias $q$ with $d=0$. This displacement is
rational. By (5) the integer $C_v-C_u$ is nonzero,
so $a$ is rational.

There are also two words sharing positive tail mass
with $d=J_v-J_u\ne0$. Otherwise almost every tail
allows only one count and $\mu_p(A)$ is at most the
largest binomial count probability, $O_p(m^{-1/2})$.
On this new common set the two outputs are related by
$$
       x\mapsto 3^d x+(1-3^d)b+2^{-m}a(C_v-3^d C_u).
$$
The same marginal bound and Sections 6 and 7 force
its intercept to be rational. Therefore $b$ is rational.
Constant maps have atomic images and no overlap.
This completes the proof.
