---
name: theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_proof
desc: |
  A binary crossing tests powers of nine. Sparse windows of
  crossings give the weighted forms in L15365. Integer spacing
  then transfers the Fourier bound to ternary digits while
  retaining two gap totals.
tags: []
sources: []
created: 2026-12-26T09:46:27Z
updated: 2026-12-26T09:46:27Z
---

# theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_index|L15366]]
using [[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|L15365 (8) to count sparse windows]].
The rest of the argument, including the transfer to digits, is given
here. Positive absolute constants $c,C$ may change between estimates.
Write $\sigma=\log_2 3<8/5$ and $e_m(x)=\exp(2\pi i[x]_{3^m}/3^m)$.
Here $[x]_{3^m}$ is a residue, with powers of two inverted.
Size bounds on $Y_j$ use its ordinary positive rational value.

## Prefix phases

Set $Y_0=L_0=0$. If $r=n-t$, splitting off $r$ gaps gives
$$
 Y_n=Y_r+3^r2^{-L_r}Y'_t,\qquad
 \phi_n(a)=\sum_l C_{n,r}(a,l)\phi_t(a2^{-l}),
$$
where the prime denotes an independent copy and $\phi_0=1$.
Replacing the last factor by an arbitrary complex function of $l$
of modulus at most one gives maximum absolute value $B_{n,r}(a)$.
Indeed we can cancel the argument of each nonzero coefficient.
The series is absolutely convergent by the gap probabilities.

This also explains how the bounds combine. Start at $n_1=n$ and
take finitely many consecutive blocks of lengths $1\le r_j\le n_j$
with $n_{j+1}=n_j-r_j$. Given the totals $l_j$ and primitive $a$, use
$a_j=a2^{-\sum_{i<j}l_i}\bmod 3^{n_j}$. These frequencies remain
primitive. The internal gap lists are independent conditional on
their respective totals. Thus the maximum absolute expectation of
the phase of the concatenated prefix against a freely chosen
weight of modulus at most one on the vector of totals equals
$$
 \sum_{(l_j)}\prod_j |C_{n_j,r_j}(a_j,l_j)|
 \ \le\ \prod_j\max_{3\nmid b} B_{n_j,r_j}(b).
$$
Sum out the last total first for the inequality. A prescribed
terminal factor bounded by one gives only the upper bound.

## Pairs and predictable tests

Fix $n,t,r,K,H,a$ as in the prefix estimate. Use $N=\lfloor r/2\rfloor$
pairs with totals $\ell_i=g_{2i+1}+g_{2i+2}$, $0\le i<N$.
We may continue the independent totals beyond $N$. Before pair $i$
the walk has level $m=n-2i$ and height $A=L_{2i}$. Define
$$
 R\equiv a2^{-A-2}\pmod{3^m},\qquad
 |R|<3^m/2,\qquad z=R/3^m .
$$
The representative is nonzero. Call the site white if
$|z|>\varepsilon$, black otherwise. We choose a sufficiently
small fixed positive $\varepsilon$ below.

Conditional on all the pair totals and the possible singleton
(the information $\mathcal F_r$), each composition of a pair
is equally likely, independently between pairs. In the phase
the pair contributes
$$
 e_m\big(a2^{-A}(2^{-g_{2i+1}}+3\cdot2^{-\ell_i})\big).
$$
A total of three gives two choices whose phases differ by $z$
in turns. At a white site the modulus of their average is at
most $q=\cos(\pi\varepsilon)<1$. Let $W$ count white sites and
$V$ count those white sites with total three. The total law is
$\Pr(\ell_i=l)=(l-1)2^{-l}$ for $l\ge2$. In particular the
chance of three is $1/4$ even after the color is known. With
$q'=1-(1-q)/4$, the product of the factors
$q^{\Delta V}(q')^{-\Delta W}$ has expectation one by successive
conditioning on the past. Since $L_r$ is known from $\mathcal F_r$,
for every $u>0$ we obtain
$$
 \begin{aligned}
 B_{n,r}(a)&\le
 \mathbb E|\mathbb E(e_n(aY_r)\mid\mathcal F_r)|\\
 &\le \mathbb E q^V\le(q')^u+\Pr(W<u).
 \end{aligned}                                                \tag{1}
$$
The last step splits at $W=u$ before using the mean-one product.

For $S_h$ the sum of $h\ge1$ fresh pair totals and $v>0$ we have
$$
 \Pr(|S_h-4h|\ge v)\le 2\exp(-c\min(v^2/h,v)),\qquad
 \sup_b\Pr(S_h=b)\le C/\sqrt h.                               \tag{2}
$$
The probability generating function of a pair total is $(z/(2-z))^2$.
The centered log moment generating function is $O(x^2)$ near
zero, so exponential Markov at both signs of a small constant
times $\min(v/h,1)$ proves the first inequality. The modulus of
the characteristic function at $2\pi x$ equals
$1/(5-4\cos(2\pi x))\le \exp(-cx^2)$ for $|x|\le1/2$.
Integrating its $h$-th power gives the second by finite interval
Fourier inversion.

At a white site advance one pair. At a black site write
$$
 s=v_2(R),\qquad y=2^{-s}R,\qquad b=A+s .
$$
Use fresh sums $S_j$ from here, $S_0=0$, and put
$d=\min\{j:S_j>s\}$ and $o=S_d-s$. Take a group of $d$ sites,
including the entry and excluding the crossing site, then resume
at the crossing. Stop at $N$ even if the group extends farther.
Internal whites still count in $W$. The overshoot satisfies
$$
 \Pr(o>v\mid\text{entry history})\le (1+v)2^{-v}
 \qquad(v=0,1,\ldots).
$$
Indeed $\Pr(\ell_i\ge h)=h2^{1-h}$ for $h\ge1$. Given the history
before the final step, compare the tails at the required increment
$h=s+1-S_{d-1}$ and at $h+v$, then sum over all crossing histories.

Choose $L$ so that $\Pr(o\le L\mid\text{entry history})\ge1/2$,
and take $\varepsilon<2^{-L-4}$. If all sites through step $j<d$
are black, the numerator at step $j$ is $R/2^{S_j}$. Indeed at
each integral division the unwrapped real phase changes by a
factor $9\,2^{-\ell_i}\le9/4$, too small to need recentering
after a black site. At the crossing, if no prior white occurred,
the real term is still of magnitude at most $9\varepsilon/4$.
To divide the odd remaining numerator by $2^o$ modulo the new
ternary modulus we add an odd multiple of that modulus before
division. This adds an odd multiple of $2^{-o}$ to the phase.
For $o\le L$ the resulting distance from the nearest integer
is greater than $\varepsilon$.

Count a black group as successful if it reaches the end or has
a white site through its crossing. Its conditional chance of
success is at least half. A white at the crossing is treated
singly, so different successful groups use different whites or
the one end. Pad the trials by successes after stopping. For
$j$ trials the expectation of the exponential of minus the
success count is at most $((1+e^{-1})/2)^j$ by conditioning.
At $j=\lceil C(u+1)\rceil$ with $C$ large enough, Markov gives
$$
 \Pr(W<u,\ \text{at least }j\text{ black groups})\le e^{-cu}.
                                                               \tag{3}
$$
Indeed at most $u+1$ of those real groups can have succeeded.

## A long group tests powers of nine

Call a group long if $s\ge n^{1/5}$ and eligible if it is long and
$$
 m\ge\max(\sqrt n/20,20(t+1)).
$$
Put $P=\lfloor(\log_2 n)/100\rfloor$. At an eligible entry observe
the crossing and the next $P$ sites. We claim that, uniformly given
the entry history, with probability at least $1-Cn^{-c}$ all
these sites lie before $N$ and at least $\alpha P$ of them are
white, for some fixed $\alpha>0$.

By (2) applied at the two end dates, with integer rounding, and
the overshoot tail, we may impose
$$
 |d-s/4|\le\sqrt s\ln n,\qquad 1\le o\le P
$$
at the stated cost. In fact the date error alone costs
$O(\exp(-c\ln^2 n))$ since $s\ge n^{1/5}$. Now $s\le\sigma m$
gives $m-2(d+P)>m/6>t+1$ for large $n$. The final level at $N$
is $t$ or $t+1$, so the observation fits.

Write $S'_p$ for the sum of the first $p$ totals after the crossing
increment, $d_p=o+S'_p$, and $D=d_P$. These totals are fresh by
independence on each history reaching the crossing. Except at
cost $O(\exp(-cP))$, we have $D\le7P$ and the sum of those $P$
totals exceeding a fixed $L'$ is at most $P/4$. For the first use
(2) and $o\le P$. For the second, at a fixed small $x>0$ choose
$L'$ so that
$\mathbb E\exp(x\ell_i1_{\ell_i>L'})<\exp(x/8)$,
possible by the geometric tail. Apply exponential Markov.
Take also $\varepsilon<2^{-L'-6}$.

Choose the odd residue $w=-y/3^m\bmod 2^D$. The phase at step
$d+p$ from the entry, for $0\le p\le P$, is
$$
 \frac{9^{d+p}w}{2^{d_p}}
 +\frac{9^{d+p}y}{3^m2^{d_p}}\pmod1 .                         \tag{4}
$$
Indeed $y+3^m w$ is divisible by $2^{d_p}$. The second term is
$O(\exp(-cs))$ since $|y|\le3^m2^{-s}$ and
$(\log_2 9)/4<1$. Thus a black site requires
$$
 \left\|\frac{9^p v}{2^{d_p}}\right\|_{\mathbb R/\mathbb Z}
 \le2\varepsilon,\qquad v=9^d w\bmod 2^D .
$$

Fix the overshoot and the $P$ subsequent increments. Count the
possible residues $v$ if fewer than $\alpha P$ sites are white.
Start with at most $2^o$ choices. At a black step $p\ge1$ with
increment $l\le L'$, the $2^l$ lifts have phase spacing $2^{-l}$,
as $9^p$ is odd, so at most one qualifies. Allow every lift at
the larger steps, costing a factor at most $2^{P/4}$. Allow every
lift at the exceptional white steps of size at most $L'$ as well,
costing at most $2^{P/4}$ if $\alpha L'\le1/4$. The number of
exceptional sets among steps 1 through $P$ is at most
$x^{-\alpha P}(1+x)^P\le2^{P/4}$ by choosing a small $x\in(0,1)$
and then decreasing $\alpha$. This leaves at most $2^{o+3P/4}$
candidates.

For $D\ge4$ the order of nine modulo $2^D$ is $2^{D-3}$.
Each squaring adds one to the valuation of the difference from
one, starting at three, and odd powers preserve it. Since $w$ is
odd and fixed for these data, each candidate allows at most
$O(1+\sqrt s\ln n/2^D)$ dates $d$. We use the joint mass
$$
 \Pr(d=j,o=h)\le\Pr(S_j=s+h)\ll s^{-1/2}
$$
in the retained range of dates. The fresh increments multiply
this mass by their ordinary probability. Summing over them and
then over $o$, using $D\ge o+2P$, gives a failure cost at most
$$
 C\sum_{o=1}^P 2^{o+3P/4}
 \left(s^{-1/2}+2^{-o-2P}\ln n\right)
 \ll 2^{7P/4}n^{-1/10}+P2^{-5P/4}\ln n .
$$
Both terms save a fixed power of $n$. This proves the claim,
including the cost of a possible shortage of sites.

## Producing the forms at a sparse scale

Assume $0<u\le(\ln n)^3$, $W<u$, and the group count outside
the exceptional event of (3). With an additional exceptional
probability $O(\exp(-c(\ln n)^5))$ we may require the following
bounds on the first $n$ pair totals, extended if necessary.
Each is at most $B=(\ln n)^5$. Every segment of length
$h\ge n^{1/10}$ has sum in $[3.99h,4.01h]$. This follows by
(2), the geometric tail, and a union bound. Consequently all
segments of arbitrary length $h$ have sum between $3.99h-F$
and $4.01h+F$ with $F=2n^{1/10}B$.

For each of the $H$ scales $T=n20^{-j}$ use the disjoint
window of sites $T/20<m\le T$. Every group starting at level
$m\ge T/20$ crosses before the end and retains at least $m/6$
levels at its crossing. Indeed for $h$ steps up to the crossing
or the end, whichever comes first,
$$
 3.99(h-1)-F\le s\le\sigma m,\qquad m-2h>m/6
$$
for large $n$, since $m\ge\sqrt n/20$. Reaching the end this
way would contradict $m\ge20(t+1)$.

A window is sparse if fewer than $K$ long groups start there.
In a sparse window retain every long group meeting it with
length at least $\eta T/K$, where $\eta=10^{-5}$. There are at
most $K$ including a possible group entering from higher levels.
The singles and the groups that are not long take
$O((u+1)(1+n^{1/5}))=o(\sqrt n)$ sites altogether since each
increment is at least two. The omitted long groups meeting
the window cost at most $\eta T$ sites. Thus at most $2\eta T$
sites in the window are omitted.

Write $\mu$ for the first retained entry level and $m'$ for
the last retained crossing level. There are retained groups
since the window contains $19T/40+O(1)$ sites. Its endpoints
and the bound on the level at a crossing give
$$
 T-4\eta T-4\le\mu\le6T,\qquad
 m'\le T/20+4\eta T+4.                                       \tag{5}
$$
In particular a single group cannot suffice. Number the retained
groups $i=1,\ldots,d$ in order. Use $m_i,A_i,b_i,s_i,y_i$ for
their entry data and $h_i$ for their lengths. All omitted sites
between them are in the window, so
$$
 \sum_i h_i\ge(\mu-m')/2-2\eta T .
$$
The crossing overshoot is at most $B$. Uniformly in the windows
we have $K(F+B)=o(T)$ by the condition on $\ln n$. Hence
$$
 s_i\ge3.99h_i-F-B\ge3\eta T/K,\qquad
 b_{i+1}-b_i\ge s_{i+1}.
$$
The second inequality holds because the next retained group
starts at or after the crossing, when the height exceeds $b_i$.

Put $\beta_i=b_i-b_1$, $c_i=\sigma m_i$, and
$x_i=2^{\beta_i}y_i$. Then
$$
 \begin{aligned}
 v_2(x_i)&=\beta_i,\qquad \log_2|x_i|\le \beta_i+c_i-s_i,\\
 x_i&\equiv a2^{-b_1-2}\pmod{3^{m_i}} .
 \end{aligned}
$$
Every nonzero integral relation on $x$ has log base two of
its maximum absolute coefficient at least $\eta T/K$. Otherwise
the first nonzero summand would have uniquely smallest binary
valuation. With $e_i$ denoting the coordinate forms, use the
following three bases and weights, dividing every displayed
weight by $T$.
$$
 \begin{array}{c|c|c}
 \text{place}&\text{form}&\text{weight before division}\\ \hline
 2&e_i&\beta_i\\
 3&e_i-e_{i+1}\ (i<d)&c_{i+1}\\
 3&e_d&0\\
 \infty&e_i&s_i-\beta_i-c_i
 \end{array}
$$
For each form the base-two logarithm of its local absolute value
is at most minus the displayed weight. The sizes are within
$30T$ since $s_i\le c_i\le(8/5)\mu$ and
$\beta_d\le4.01\mu/2+F$ by measuring the climb through the last
crossing. All coefficients are in $\{0,1,-1\}$. The total before
division is
$$
 \begin{aligned}
 \sum_i s_i-c_1
 &\ge(3.99/2-\sigma)\mu-(3.99/2)m'\\
 &\qquad -7.98\eta T-d(F+B)>T/8 .
 \end{aligned}                                                \tag{6}
$$
Indeed (5) gives $\mu\ge0.99T$ and $m'\le0.06T$ for large $n$.
This proves all the hypotheses of
[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|L15365 (8) for the grid]]
with the fixed $\eta$ above. The point, dimension, and weights
can depend on the window. Thus there are at most $C_0K^3\ln K$
sparse windows on the same path. The lower bound on $H$ leaves
at least half the windows outside this list.

## Selecting observations without looking ahead

Select the first eligible entry. Read through its crossing and
the following $P$ sites, continuing to parse all groups. Select
the next eligible entry strictly after the last observed site,
and repeat until the prefix ends. Count running out of sites
during an observation as failure. Eligibility and selection
are known at entry, without checking whether the window is
sparse. Each conditional failure probability is at most $Cn^{-c}$
by the observation estimate.

On the paths with $W<u$ satisfying the group and increment
bounds there are at least $KH/2$ eligible entries, since every
long group starting in one of the windows qualifies. The bound
$B$ forces each eligible group to last more than $P+1$ steps.
Thus at most one eligible entry is skipped per observation.
In particular at least $J_*=\lfloor KH/4\rfloor$ observations start.

Take $u=c_1KH\ln n$. This is at most $(\ln n)^3$ for large $n$
by $H=O(\ln n)$ and $K=O((\ln n)^{1/4})$. Choose $c_1>0$ small
enough that $u<\alpha P J_*/2$. Since the observations use
disjoint sites, $W<u$ forces at least half of the first $J_*$
observations to fail. For any prescribed subset of $k$ indices
the probability that those observations exist and fail is at
most $(Cn^{-c})^k$. Condition at the last prescribed entry,
drop the requirement that it exists after applying the bound,
and repeat backwards. The preceding failures are known by
that entry. No restriction on later increments, group counts,
or window counts enters this multiplication.

Consequently
$$
 \Pr(W<u)\ll e^{-cu}+e^{-c(\ln n)^5}
       +2^{J_*}(Cn^{-c})^{\lceil J_*/2\rceil}
 \ll \exp(-cKH\ln n).
$$
Together with (1) and a decrease of $c$, this proves the prefix
estimate. In particular, for $t=0$ we have
$H=(\ln n)/(2\ln20)+O(1)$. Take
$$
 K=\left\lfloor c_0(\ln n/\ln\ln n)^{1/4}\right\rfloor .
$$
Then $K^4\ln K\sim c_0^4\ln n/4$ and $K^3\ln K=o(\ln n)$.
A sufficiently small $c_0>0$ gives both hypotheses and
$KH\ln n\asymp\Phi(n)$. The same conclusion holds with constants
depending on $\delta$ if $0\le t\le n^{1-\delta}$ for fixed
$0<\delta<1$, since $H\gg_\delta\ln n$.

## From primitive frequencies to a digit with two totals

For any finite positive measure on residues modulo $N=3^k$,
the density relative to uniform probability is $N$ times
the mass function. Write $U$ for averaging the density over
the three lifts of each parent. With Fourier coefficients
$\widehat f(a)=N^{-1}\sum_x f(x)e_k(ax)$, the difference
$f-Uf$ has precisely the primitive coefficients of $f$ and
all others zero. This follows by summing three roots of unity.
Summing $h_{n,l}$ over $l$ gives $\rho_n-\rho_{n-1}$ since
$Y_n\equiv Y_{n-1}\bmod 3^{n-1}$. A coefficient is bounded
by the first norm, so $M_n\le D_n\le J_n$ for every $n\ge1$.

For the upper bound take $k=n+v$, with $0\le v\le n^{1-\delta}$.
Put $t=\lfloor n/10\rfloor$, $r=n-t$. Use the first $r$ gaps
and final $t$ gaps, retaining their **separate** totals $l,j$.
For a pair $l,j$, let $f_{l,j}$ be the density of $Y_n\bmod N$
with those totals, of mass $\Pr(L_r=l)\Pr(L_t=j)$.
Set $F_l(a)=C_{k,r}(a,l)$. By the prefix split, at each
primitive frequency,
$$
 \widehat{f_{l,j}-Uf_{l,j}}(a)
   =F_l(a)C_{t+v,t}(a2^{-l},j).                              \tag{7}
$$

We give the integer spacing argument explicitly. For a word
$w$ of $r$ gaps of total $l$, the integer $V_w=2^lY_r$ together
with $l$ determines $w$. Its final term is $3^{r-1}$. If $r>1$,
subtracting this leaves $2^{g_r}$ times the odd numerator of
the preceding word. Strip off that power and repeat, recovering
the first gap from the total. Within a residue cell for $Y_r$
the positive numerators are spaced by at least $N$. If the
cell contains $b$ words, ordering them gives
$b^2\le\sum_w(1+2V_w/N)$ there. Each word has mass $2^{-l}$.
By Fourier orthogonality,
$$
 \begin{aligned}
 \sum_{a\bmod N}|F_l(a)|^2
 &=N\sum_x\Pr(L_r=l,Y_r\equiv x\bmod N)^2\\
 &\le N2^{-l}\Pr(L_r=l)+2\mathbb E[Y_r1_{L_r=l}].
 \end{aligned}                                                \tag{8}
$$
Here $\mathbb E Y_r=r/3$ by $\mathbb E 2^{-g_1}=1/3$.

Retain $9r/5\le l\le8r$ and $j\le8t$. The remaining cells
cost $O(\exp(-cn))$ in summed first norm of the differences,
since each costs at most twice its mass. Use exponential
Markov as in (2) with the single-gap generating function
$z/(2-z)$ of mean two. For retained $l$, $N2^{-l}\le1$ for
large $n$ since $\sigma(n+v)<(9/5)(9/10)n$. Thus (8) summed
over these $l$ costs $O(n)$. Let $B_*=\max_{3\nmid a} B_{t+v,t}(a)$.
For each $a,l$ in (7) the sum over $j$ of the squared moduli
of the suffix coefficients is at most $B_*^2$. Parseval gives
$$
 \sum_{l,j\ \mathrm{retained}}
       \|f_{l,j}-Uf_{l,j}\|_2^2\ll n B_*^2 .
$$
The first norm is at most the second. Cauchy over $O(n^2)$
retained cells therefore gives
$$
 \sum_{l,j}\|f_{l,j}-Uf_{l,j}\|_1
 \ll n^{3/2}B_*+\exp(-cn).                                   \tag{9}
$$
For large $n$ the deficit $v$ is at most $(t+v)^{1-\delta/2}$,
so the prefix estimate bounds $B_*$ by $\exp(-c_\delta\Phi(n))$
using $\Phi(t+v)/\Phi(n)\to1$ uniformly. The polynomial cost
is absorbed on decreasing $c_\delta$. Replacing the two labels
by $l+j$ only decreases the first norm. This proves the bound
on $J_n$ by taking $v=0$.

For digit $k\le n$ the later $n-k$ gaps do not affect the
residue at that precision. They add an independent amount
to the total, so the corresponding difference at fixed
$L_n$, summed over its values, costs at most $J_k$. Uniform
lifting to higher precision preserves the first norm. Telescope
the successive differences for $q<k\le n+u$ to get the asserted
extra-digit bound. Indeed for any fixed $b>0$,
$$
 \sum_{k>q}\exp(-b\Phi(k))\le\exp(-b\Phi(q)/2)
$$
for large $q$, since $\Phi$ is eventually increasing and
$\exp(-b\Phi(k)/2)\le k^{-2}$ eventually.

## Other norms and the limit

Apply (8) directly at $r=k=n$, summing over all $l$. As
$\mathbb E2^{-L_n}=3^{-n}$, the summed squared second norms
of the densities $\rho_{n,l}$ are at most $1+2n/3$.
Cauchy over $l\le8n$ costs $O(n)$ in the sum of their second
norms. For $l>8n$ the sum is at most
$$
 3^{n/2}\Pr(L_n>8n)
 \le 3^{n/2}\big(3(2/3)^8\big)^n
$$
by Markov at $3/2$. Parent averaging contracts the second norm,
so $\sum_l\|h_{n,l}\|_2=O(n)$. For $1<p<2$ put
$\theta=2/p-1$. Hölder on residues and then on totals gives
$$
 \sum_l\|h_{n,l}\|_p
 \le J_n^\theta\left(\sum_l\|h_{n,l}\|_2\right)^{1-\theta}
 \le\exp(-c_p\Phi(n))
$$
for large $n$. The case $p=1$ is the first norm bound.

On the ternary integers with uniform independent digits,
the series of successive marginal differences has summable
first norms, hence converges absolutely almost everywhere.
Adding $\rho_0$ gives a nonnegative density $\rho$ of integral
one. Its cylinder masses are those of the random sum by
consistency at each finite depth. For each fixed $1\le p<2$,
the triangle inequality and the same tail estimate as above
give $\|\rho-\rho_n\|_p\le\exp(-c_p\Phi(n))$ for large $n$,
decreasing the constant as needed to bound the sum in A.

## Limits of separate shift estimates

These calculations explain the role of the joint phase.
They are independent of the sparse-scale argument.

### Polynomial degree on a progression

Consider $e_m(a2^x)$ on $0\le x<N$ for $3\nmid a$. On a
progression $x=x_0+2\cdot3^{h-1}y$, $h\ge1$, $0\le y<L$,
write $4^{3^{h-1}}=1+3^h u$. Here $3\nmid u$, since cubing
increases the valuation of the difference from one by exactly
one starting at $4$. This also proves that the order of two
modulo $3^m$ is $P_m=2\cdot3^{m-1}$, since raising to powers
prime to three preserves that valuation.

With $d=\lfloor(m-1)/h\rfloor$, the phase in turns equals
$$
 \frac{a2^{x_0}}{3^m}
       \sum_{j=0}^d 3^{hj}u^j\binom yj\pmod1 .
$$
Its degree on a nonempty progression is exactly
$\min(d,L-1)$ among real polynomial representatives modulo
one. For the upper bound terms $j\ge L$ vanish on the
progression. The forward difference of order $j\le d$ at
zero is $a2^{x_0}3^{hj-m}u^j$, nonintegral, proving the
lower bound whenever $j<L$. The full degree leading
coefficient has denominator of ternary valuation
$m-hd+v_3(d!)$ after reduction.

For example, a factor of the form
$(q^{-1}+L^{-1}+qL^{-j})^{1/(d(d-1))}$ with $q>0$, $d\ge3$
can save at most $\ln L/(d(d-1))$ in the negative logarithm.
Using the full degree, as $\ln N\to\infty$ and $m/\ln N\to\infty$,
the maximum of this last expression over progression classes
and $h$ with $d\ge3$ is
$$
 \left(\frac4{27}+o(1)\right)\frac{(\ln N)^3}{(m\ln3)^2}.
$$
Indeed for at least two terms we need $h\le\log_3 N+O(1)$.
Then $d\sim m/h$ uniformly, and the longest class has
$\ln L=\ln N-h\ln3+O(1)$. Maximize $z^2(1-z)$ at $2/3$ with
$z=h\ln3/\ln N$, taking $h$ nearest to $(2/3)\log_3 N$ for
the lower bound. This computes only a formal ceiling for that
factor. It makes no assertion that an interval sum attains it.

### Resonances and moments

At $a=1$ the real part of the interval average is at least
$1-2\pi^2(2^{N-1}/3^m)^2$ by the cosine inequality. Likewise,
put $F_{r,m}(b)=\mathbb E e_m(b2^{-L_r})$. At $b=2^{2r+v}$,
$v\ge1$ integral, on $|L_r-2r|\le v$ the phase has ordinary
numerator at most $2^{2v}$. The gap tails therefore give
$$
 \operatorname{Re}F_{r,m}(b)
 \ge1-2\pi^2(2^{2v}/3^m)^2-C\exp(-c\min(v^2/r,v)).
$$
Taking $v=\lfloor m/4\rfloor$ gives a supremum tending to one
if $m/\sqrt r\to\infty$. Even the whole prefix at $n=3r$,
$a=2^{3r}$ can have $B_{3r,r}(a)\ge1-C\exp(-cr)$.
On $L_r\le3r$ the numerator $aY_r$ is integral and
$aY_r/3^{3r}\le(8/9)^r/2$ by summing the powers of three.
Take real parts and bound the omitted tail. Here $H=0$.

For integers $r,m,s\ge1$ write
$$
 E_m=\sum_{a\bmod 3^m,\ 3\nmid a}|\phi_m(a)|^2,\qquad
 A_s(a)=\mathbb E|\phi_m(a2^{-L_r})|^{2s}.
$$
Dropping the prefix phase and applying Hölder gives
$|\phi_{r+m}(a)|\le A_s(a)^{1/(2s)}$. Expanding the moment
gives $\mathbb E F_{r,m}(aZ)$, where $Z$ is the difference
of two independent sums of $s$ independent copies of $Y_m$.
The following comparisons use only primitive $a$.
$$
 \begin{aligned}
 \max_a A_s(a)^{1/(2s)}
 &\ge \max\left\{(c/\sqrt r)^{1/(2s)}M_m,\sqrt{E_m/P_m}\right\},\\
 \max_a A_1(a)&\le E_m(1/P_m+C/\sqrt r).
 \end{aligned}                                                \tag{10}
$$
Indeed $\operatorname{Var}(L_r)=2r$, so some total has mass
at least $c/\sqrt r$ by Chebyshev. Choose $a$ so this shift
hits a maximizer. For the second lower bound average $A_1$
over units, each shift a permutation, and use monotonicity
of probability norms. Finally the shifts run through all
units as the total runs modulo $P_m$. The largest residue
mass of $L_r$ is at most $1/P_m+C/\sqrt r$ by Fourier
inversion. In fact $|\mathbb E\exp(2\pi ixg_1)|\le\exp(-cx^2)$
on $|x|\le1/2$ by the pair formula. The nonconstant terms
are bounded by twice the integral of
$\exp(-cr(x/P_m)^2)$ over $x\ge0$, divided by $P_m$.

To see the size of the obstruction without further inputs let
$h_m=\rho_m-\rho_{m-1}$. Then $E_m=\|h_m\|_2^2=O(m^2)$ by
Parseval and the second norm estimate above. For $m\ge2$,
prepending a gap to the difference at level $m-1$ gives
$$
 h_m(x)=\sum_{\substack{g\ge1\\2^g x\equiv1\bmod3}}
       3\cdot 2^{-g}h_{m-1}((2^g x-1)/3).
$$
Indeed the same substitution gives $\rho_m$ from $\rho_{m-1}$
by counting lifts, and commutes with lifting the parent.
At $x=(1+3z)/2,(1+3z)/4$ its respective values are $b(z)$
and $b(z)/2$, where
$$
 4b(z)=6h_{m-1}(z)+b(4z+1).                                   \tag{11}
$$
The two classes use the odd and even gaps respectively. Remove
the first odd gap term and shift the remaining gap indices by
two to get (11). The class divisible by three has value zero.
Since $z\mapsto4z+1$ preserves uniform probability,
$\|b\|_2\ge(6/5)\|h_{m-1}\|_2$, so
$$
 E_m=(5/12)\|b\|_2^2\ge(3/5)E_{m-1}.
$$
At level one $h_1$ takes the values $-1,0,1$ in residue order,
giving $E_1=2/3$. Hence the right side of the relaxed moment
bound, maximized over units, is at least
$3^{-1/2}5^{-(m-1)/2}$. For $m=O((\ln r)^{3/2})$ that cost
alone precludes the rate in the claim from this bound.
Conversely at $m=\lceil(\log_3 r)/2\rceil$ for large $r$,
(10) does give $M_{r+m}\ll (1+\ln r)r^{-1/4}$.

## Finite enclosures

The finite values in the claim use integer computations only.
The [[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/_index|replay of both recurrences]]
checks the table below. Here $a$ is the smaller representative
of the unique maximizing primitive pair $\pm a\bmod 3^k$.

| $k$ | $\lfloor10^{10}D_k\rfloor$ | $a$ | $\lfloor10^{10}M_k\rfloor$ |
|---:|---:|---:|---:|
| 1 | 6666666666 | 1 | 5773502691 |
| 2 | 4761904761 | 4 | 3779236318 |
| 3 | 4057403783 | 8 | 2522368376 |
| 4 | 3425128104 | 16 | 1769988763 |
| 5 | 2972143455 | 32 | 1292735713 |
| 6 | 2626778209 | 64 | 961063914 |
| 7 | 2348518613 | 256 | 758700380 |
| 8 | 2127335691 | 512 | 608907392 |
| 9 | 1942495974 | 1024 | 480261536 |
| 10 | 1782512565 | 4096 | 382783171 |
| 11 | 1640464235 | 8192 | 319441890 |
| 12 | 1513413788 | 16384 | 264581692 |
| 13 | 1399073985 | 65536 | 220524263 |
| 14 | 1295954066 | 131072 | 191279906 |
| 15 | 1202493195 | 262144 | 162844842 |
| 16 | 1117486636 | 1048576 | 144094931 |

For $D_k$ with $k\ge2$, use (11) backwards around the permutation $4z+1$
modulo $3^{k-1}$. It is one cycle since the orbit of zero is
$(4^j-1)/3$ of period $3^{k-1}$ by the cubing calculation.
Start at zero value and discard 100 iterations before summing
$|b|+|b/2|$ over one cycle. At scale $2^{64}$ use truncation
toward zero. The true supremum of $|h_k|$ is at most $2^{k-1}$
by induction in (11), so the initial error after 100 steps
is below one scaled unit. With previous error $E$, the
contraction by $1/4$ gives error at most $1+2E+4/3$ in the
first class, since one division costs at most one unit.
Including halving, the error bound $R_1=0$, $R_k=2R_{k-1}+4$
suffices for all classes. Divide the absolute sum by $3^k$
after restoring the scale and allow this pointwise error
in the mean.

For $M_k$, split on $g_1=1$. In that case $2Y_k=1+3Y'_{k-1}$.
Conditional on $g_1>1$, reducing that gap by one restores
the original law and doubles $Y_k$. Thus
$$
 2\phi_k(2a)=\phi_k(a)+e_k(a)\phi_{k-1}(a).                    \tag{12}
$$
Run (12) from zero value at $a=2^{-100}$ and start retaining
at $a=1$. Read one half period, as the remaining values are
conjugates. At scale $Q=2^{60}$, use three phase factors for
the three digits of $a$ in base 512. Each has complex error
below three scaled units. To obtain them, enclose the cosine
of $2\pi/3^k$ at scale $2^{224}$ by inverting $4x^3-3x$ on
$[1/2,1]$ by bisection, starting from $-1/2$ at level one.
Use the positive square root for the sine and multiply complex
intervals outwards for the powers. Check each coordinate width
below $1/Q$ before flooring its lower endpoint at scale $Q$.
This costs less than two units per coordinate.

Each of the three multiplications on a lower-level coefficient
adds less than six scaled units of error. For incoming error
$E$ the additional cost is at most $3+3E/Q+2$, including
truncation. Use $E\le20000(k-1)+18$ for $k\le16$. Averaging
in (12) costs less than two more units of rounding and halves
the running error. Thus after the discarded steps and throughout
the retained half period the error is at most
$Q2^{-100}+20000(k-1)+18+4<20000k$ by induction. Compare the
largest and second largest computed squared moduli with integer
square roots, allowing one unit for the root and $20000k$ for
the error on each side. The winning lower endpoint exceeds
the next upper endpoint. For both columns, the two enclosing
endpoints have the same floor at the displayed precision.
