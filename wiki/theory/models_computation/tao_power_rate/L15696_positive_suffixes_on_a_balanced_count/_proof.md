---
name: theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_proof
desc: |
  Bound atypical trailing counts at a strict tilted minimum.
  Control later drops by a second cut for the shorter input
  range. At permanent minima each positive count level gives
  one record date.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_index|L15696]]. Write
$L=(\ln 3)/2$ and let $\phi$ be the standard normal density.
A record is a strict new minimum of $2^{i/16}T^i x$.
Include date zero. A record at date $t$ with site $z$
is a strict arrival, meaning
$$
 T^t x=z,\qquad T^{t-b}x>2^{b/16}z\quad(1\le b\le t).
$$
Cut each path at the **earliest** tilted minimum through
date $n$. Its prefix is strict. From the resulting site $z$
the suffix of length $s=n-t$ satisfies
$2^{i/16}T^i z\ge z$ through $s$, with ties allowed.
Conversely these two conditions specify the cut uniquely.
Call $z$ permanent if this last inequality holds forever.

## 1. Reciprocal weights at a strict arrival

Let $W_{z,t}(d)$ sum $1/x$ on strict arrivals at $z$ of
length $t$ with $V_t(x)=d$. Uniformly,
$$
 \sum_d W_{z,t}(d)\ll 1/z,\qquad
 W_{z,t}(d)=\frac{2s_z}{\sqrt t}\phi(d/\sqrt t)
    +O\left(\frac{t^{-1}e^{-a d^2/t}+t^{-5}}z\right)
                                                        \tag{2}
$$
in the second formula for $t\ge1$, $|d|\le t$, and
$d\equiv t\bmod 2$. Outside this count range the weight
is zero. Here $0\le s_z\ll1/z$. For permanent $z$,
$s_z=c\varpi(z)$, where $\varpi$ is the law in
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
Positive absolute constants $a$ in exponential bounds may
decrease from line to line.

We derive (2) from
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Put
$$
 P_t(x)=\prod_{\substack{0\le j<t\\T^j x\ {\rm odd}}}
          (1+1/(3T^j x)),\qquad
 \lambda=3^{J_t(x)}2^{-t},\qquad \chi=\ln P_t(x).
$$
Iteration gives $z=\lambda x P_t(x)$. Strictness gives
$$
 0\le\chi\le\frac{1}{3z}\sum_{b\ge1}2^{-b/16}<8/z,
 \qquad U=z-\lambda x=z(1-e^{-\chi})\in[0,8].
$$
Hence
$$
 \ln x=\ln z+ct-Ld-\chi .                              \tag{3}
$$
In `strict_bands_rows` let $D_t(i)$ be the measure in $U$
with mass $3^i2^{-t}$ per strict arrival with $i$ odd
departures. Write $p_t$ for the fair binomial law on counts.
Take $E_0=D_0$ and $E_t=D_t-p_1*D_{t-1}$ for $t>0$,
convolving in the count only. Test these signed measures
with $A(U)=1/\max(z-U,e^{-8}z)$, which on every arrival
equals $1/(\lambda x)$. Its supremum plus variation on
$[0,8]$ is $O(1/z)$. By `strict_bands_variation`,
$$
 a_l(i)=\int A\,dE_l(i),\qquad
 \sum_i|a_l(i)|\ll_R (1+l)^{-R}/z
$$
for every fixed $R>0$. With $j=(t+d)/2$, iteration gives
$$
 W_{z,t}(d)=\sum_{l=0}^t\sum_{i=0}^l a_l(i)p_{t-l}(j-i).
$$
This proves the row sum bound. Summing over $d$ and
passing to the limit gives $s_z=\sum_{l,i}a_l(i)$.
By `strict_bands_measure` this is $\int A\,dB_z$ for the
limiting offset measure. Its support still satisfies
$z-U\ge e^{-8}z$. By `strict_size_law` the natural density
of starts arriving strictly at $z$ is therefore $s_z/c$.
At a permanent site these are precisely the starts whose
earliest global tilted minimum occurs at $z$, proving the
identification in (2).

To obtain the individual estimate, $l>\sqrt t$ costs
$O(t^{-5}/z)$ with $R=12$, also in extending the main sum
to all $l$. For $l\le\sqrt t$ put $u=t-l$, $v=d-2i+l$.
At matching parity Stirling's formula gives
$$
 p_u((u+v)/2)=\frac2{\sqrt u}\phi(v/\sqrt u)
                 +O(u^{-1}e^{-a v^2/u})
$$
for $u\ge1$. Indeed for $|v|\le u^{5/8}$ the relative
error is $O(u^{-1}+v^2/u^2+v^4/u^3)=O(u^{-1/2})$.
Outside, the fair binomial tail and the Gaussian pay for
the factor $u^{-1}$ on reducing $a$. For large $t$,
$u\asymp t$ and $|v-d|\le l\le\sqrt t$. Differentiating
the Gaussian term in its two arguments bounds the cost
of replacing $(u,v)$ by $(t,d)$ by
$O(l t^{-1}e^{-a d^2/t})$. Summing the signed coefficients
with their absolute first moments proves (2).

## 2. First drops and trailing imbalances

Every word of $r$ parities determines one residue modulo
$2^r$. Indeed adding $2^r$ preserves those parities and
adds the odd number $3^{J_r}$ at time $r$, proving the
claim by induction. In particular fair independent signs
describe a full period. For $m$ signs the probability of
sum at least $h$ is at most $\exp(-h^2/(2m))$, by using
$\cosh u\le e^{u^2/2}$ at $u=h/m$ in the exponential
moment bound. This proves the counting bound for $A_n$.

Fix $y$. On starts $u$ first dropping strictly below their
initial tilted height at date $j\ge1$ with $T^j u=y$,
$$
                  \sum_u y/u\ll e^{-a j}.                     \tag{4}
$$
Such an arrival is strict. At fixed odd count $i$ put
$\lambda=3^i2^{-j}$. Then $\lambda<2^{-j/16}$,
$y/u\le e^8\lambda$, and the possible starts lie in an
interval of length $8/\lambda$ by the offset bound.
For $r=\lfloor j/16\rfloor$, survival to $r$ and
$P_r(u)\le P_j(u)\le e^8$ imply
$$
 J_r(u)\ge\frac{15r}{16\log_2 3}-\frac8{\ln 3}.
$$
The linear coefficient exceeds $1/2$. Cover the interval by
complete parity periods of length $2^r\le1/\lambda$.
By the same exponential moment estimate the total number of
eligible starts is $O(e^{-a j}/\lambda)$. Multiply by the
weight bound and sum over $i$, absorbing $j+1$ by reducing
$a$. This proves (4), including small $j$ by a constant.

For a strict arrival of length $t\ge m$ at $z$, let $w_l$
denote the sum of the last $l$ departure signs of this
arrival. We claim
$$
 \sum_{x\ {\rm strict}}\frac1x
       [\max_{1\le l\le m}|w_l|>h/4]\ll h^{-3}/z .             \tag{5}
$$
Fix $l$ and take the last record at or before $t-l$.
Write $t-b$ for its date. The length $b$ remaining is
at least $l$. Its first drop from this record occurs at
a time $j$ with $b-l<j\le b$, because $t$ is itself a
record. The pieces before this drop segment and after it
are strict, allowing empty pieces.

For fixed $l,b,j$ the total reciprocal cost is
$O(e^{-a j}/z)$. In fact when each piece is weighted by
endpoint divided by start the weights telescope to $z/x$.
Summing backward, the two strict pieces have bounded row
sums by (2), and the middle piece has (4). Thus, for each
$l$, summing over $j$ and then $b$ with $b-l>H$ costs
$O(e^{-a H}/z)$ for any $H\ge0$. Take $H=h/8$ and sum over
$l\le m$.

In the remaining case $b-l\le h/8$, a violation implies
$|w_b|>h/8$ and $h/8<b\le m+h/8$. Take the union over
$b$ alone. The suffix of length $b$ is strict at $z$,
and the earlier prefix arriving at its start $u$ costs
$O(1/u)$. Summing (2) over the suffix counts therefore
costs at most
$$
 \frac{C}{z}\sum_{h/8<b\le m+h/8}
            \big(e^{-a h^2/b}+b^{-4}\big)\ll h^{-3}/z .
$$
Here $h^2/m$ grows as a positive power of $n$. This
finishes (5).

## 3. Sites that survive only a finite time

For each age $s$ the reciprocal sum of nonpermanent $z$
surviving through $s$ is $O(e^{-a s})$ per octave
$[2^b,2^{b+1})$. Indeed a later strict drop requires
$z>2^{s/16}$. Use $r=\lfloor s/40\rfloor$ bits. For
large $s$, $r\le b$ and every site up to date $r$ is at
least $2^{-r}z>2^{s/16-r}$. Thus the odd numerator
$3y+1$ is at most $(3+1/16)y$. Survival requires
$$
 J_r(z)\ge \frac{15r}{16\log_2(3+1/16)}>r/2.
$$
The fair bound on complete periods in this octave gives
the asserted exponential estimate. For permanent sites in
the same octave use $r=\lfloor b/2\rfloor$ for large $b$.
The identical argument now gives
$$
            \sum_{z\ {\rm permanent}} (1+\ln z)/z<\infty .     \tag{6}
$$

On balance $V_t(x)=-V_s(z)$, so (3) gives
$$
 H=\ln(x/X)=\ln z+L V_s(z)-cs-\chi .                           \tag{7}
$$
Both input ranges use only $O(n)$ octaves for $z$ since
$z\le x$. Put $g=\lceil(\ln n)^2\rceil$. For nonpermanent
sites with $s>g$, (2) and the octave estimate give total
cost $O(n e^{-a g})$. For $s\le g$ in $A_n$, use
$D_m=V_s(z)+w_{m-s}$. Since $s=o(h)$, the required
height forces a violation in (5) for large $n$. Summing
(5) over these sites and ages costs $O(n h^{-3})=o(1)$.

For $B_n$ put $k=\lfloor n^{1/3}\rfloor$. For $s\le g$
and $H\le100k$, (7) uses only $O(k)$ octaves of $z$.
By (2) one prescribed imbalance costs $O(1/(z\sqrt n))$.
The octave estimate then gives $O(k/\sqrt n)$ in total.

For $H>100k$ take the last record at or before $n-k$.
In the proof of (5) use $l=k-s$ for this strict prefix
of length $t=n-s$. For large $n$, $1\le l\le m$.
A gap greater than $g$ between the record and $n-k$
costs $O(e^{-a g}/z)$ at each $s,z$, hence $O(n e^{-a g})$
in all by the octave estimate. Otherwise the record
date is $n-r$ with $k\le r\le k+g$. Retain only strict
arrival at that date, balance, the two bounds on $H$,
and positivity of the last $k$ reverse partial sums.

For a specified word of length $r$ with $i$ ones the
site $u$ at $n-r$ lies in one class modulo $2^r$.
The strict prefix imbalance is $r-2i$, so its reciprocal
cost is $O(1/(u\sqrt n))$ by (2). Its correction $\chi'$
gives
$$
       H=\ln u+i\ln 3-r\ln 2-\chi',\qquad 0\le\chi'\le8 .
$$
As $g=o(k)$, $u>e^{90k}$ for large $n$. The allowed
$\ln u$ lie in an interval of length at most
$\sqrt n\ln n+8$. Keeping the first term and comparing
the rest to the integral, the reciprocal sum in that
progression is at most
$$
       e^{-90k}+2^{-r}(\sqrt n\ln n+8).
$$
The qualifying fraction of words is
$2^{-k}\binom{k-1}{\lfloor(k-1)/2\rfloor}\ll k^{-1/2}$.
Indeed the first reversed sign is positive. In the
remaining $k-1$ signs one needs nonnegative partial sums.
Reflection up to the first negative sum subtracts
$\binom{k-1}{j+1}$ from $\binom{k-1}j$ at each final
nonnegative level with $j$ up steps, so the count
telescopes. Summing over words and $r$ costs
$O((g+1)\ln n/\sqrt k)=o(1)$, since
$2^{k+g}e^{-90k}$ decays exponentially in $k$.
This exhausts nonpermanent sites.

## 4. Permanent sites and record dates

For either selection and large $n$, the last two
departures are odd by strict positivity at lengths one
and two. Thus no departure can be from one, since
thereafter the orbit alternates and entry into one is
from two. An odd site greater than one grows by a factor
at most $5/3$. In particular $1\le T^s z\le
z2^{-s}(10/3)^{J_s(z)}$ gives
$$
 V_s(z)\ge \delta s-C\ln z,\qquad
 \delta=\frac{2\ln 2}{\ln(10/3)}-1>0,\qquad
 C=\frac2{\ln(10/3)} .                                        \tag{8}
$$
This bound holds for every age along any orbit missing one.

For fixed permanent $z$, ages $s\le2C\ln z/\delta$
cost $O((1+\ln z)/z)$ by (2). Beyond this, (8) gives
$V_s(z)\ge\delta s/2$, forcing $t\ge\delta s/2$ for
balance and hence $t\gg n$. Summing (2) now costs
$O(1/z)$ by the Gaussian tail. This gives summable
domination by (6). At fixed $z$ we can restrict to
$$
                  \rho\sqrt n\le s\le M\sqrt n                 \tag{9}
$$
for $0<\rho<M$, with errors tending to zero as first
$n\to\infty$, then $\rho\downarrow0$ and $M\to\infty$.
Indeed the short ages cost $O(\rho/z)+o_z(1)$, and the
large ages cost a Gaussian tail plus $o_z(1)$.

A permanent site is odd, since an even one drops at
date one. A multiple of three has only all-even inverse
paths, incompatible with balance when $t>s$ in (9).
A fixed site reaching one allows only bounded ages.
It remains to treat a permanent $z$ prime to three and
missing one.

Throughout (9), $s<m$ and $V_s(z)\gg_\rho\sqrt n$ for
large $n$. Remove the prefixes in (5), at total cost
$O_M(\sqrt n h^{-3}/z)=o(1)$. For each remaining prefix
with the correct imbalance,
$$
 D_r=V_s(z)+w_{r-s}>h\qquad(s<r\le m).
$$
Also $H\le\ln z+LM\sqrt n$ passes both upper cutoffs
eventually. The side of the split follows from (7),
since
$$
          H=\ln T^s z-\ln P_s(z)-\chi .
$$
On escape the terminal site tends to infinity, and
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds $P_s(z)$ by $29/20$ because all departures are
distinct and avoid one. Thus $H\to+\infty$. On entering
an extra cycle, the terminal site stays bounded and every
lap adds a fixed positive amount to $\ln P_s(z)$, so
$H\to-\infty$. Both conclusions are uniform in the
prefix marks.

Finally, positivity at lengths through $s$ is equivalent
to
$$
                   V_s(z)>\max_{0\le i<s} V_i(z).
$$
At each such date the prefix imbalance $-V_s(z)$ has
the parity of $t$ since $n$ is even. Formula (2) gives
the leading mass
$$
            \frac{2c\varpi(z)}{\sqrt n}\phi(V_s(z)/\sqrt n)
$$
with total error $o_{M,z}(1)$ over (9). Indeed $t/n\to1$
uniformly there and there are $O_M(\sqrt n)$ terms.
The walk $V_s(z)$ starts at zero, moves by unit steps,
and tends to infinity by (8). Its strict maxima therefore
visit every positive integer exactly once. Extending the
leading sum to all such dates changes it by $O_z(\rho)$
and a vanishing Gaussian tail by (8) and $V_s(z)\le s$.
The extended sum is
$$
 \frac{2c\varpi(z)}{\sqrt n}
           \sum_{i\ge1}\phi(i/\sqrt n)\longrightarrow c\varpi(z).
$$
Sum over $z$ by domination. L14130 identifies the masses
of the two invariant sets with their natural densities.
The incorrect assignments cost $o(1)$ by the same
domination and the sign of $H$ for each fixed exceptional
head. Any nonempty invariant set contains a site prime
to three after an odd step, then the earliest global
tilted minimum from that site. This minimum is permanent,
odd, and prime to three. L14130 gives it positive mass,
which proves both zero tests.
