---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/spectral
desc: |
  A logarithmic bound for the low Fourier frequencies of any
  event in a fixed tuple of odd counts, relative to its mass
  above a chosen logarithmic floor.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/spectral

***

The [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|real comparison]] for
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]] uses the following estimate. It
allows arbitrary integral translations. All constants below
are uniform in these translations and in the indicated powers
of three.

## The frequency window

Let $n$ be even, $L=\ln n$, $N=2^n$. On the cyclic group
of order $N$ use probability measure and centered frequencies,
with Fourier coefficients
$\widehat G(r)=\mathbb E_y G(y)\exp(-2\pi\mathrm i ry/N)$.
Let $G$ be the indicator of any event in the tuple
$$
  (J_n(\alpha_i3^{e_i}y+I_i))_{i=1}^k,\qquad
  0\le e_i\le n^{.65},\quad I_i\in\mathbb Z,
$$
where $k$ and the positive odd integers $\alpha_i$ are fixed.
The exponents are integers. With $p=\mathbb EG$, put
$$
 E(D)=\sum_{0<|r|\le 3^{n/2}2^{-D}}|\widehat G(r)|^2.
$$
For any fixed $A,C>0$ and $D_0=n/L^C$ we have
$$
 E(D_0)^{1/2}\ll L^{-.30}(p+L^{-A}).                 \tag{1}
$$

## Detecting the frequencies

Take $D$ between $2^{-a}D_0$ and $D_0$ for any fixed
integer $a\ge1$. Write $a_t=(4/3)^t$ modulo $N$ and
$q_t=[r a_t]^\pm_N/N$, using the centered representative.
Set $c_t=4q_t-3q_{t+1}\in\mathbb Z$. For a frequency in
$E(D)$ let $j=\nu_3(r)$ and $R=n/2-j$. Thus
$\theta R\ge D$, with $\theta=\log_2 3$, $\gamma=1-\theta/2$.
For $t\le j$ the ordinary value $(4/3)^tr/N$ has magnitude
at most $2^{-D-2\gamma R}$, so gives $q_t$ exactly. Thus
$c_t=0$ for $t<j$. We have $c_j=\pm1$, since $4q_j/3$
has a factor three in its reduced denominator and $q_j$ is
small.

For $1\le l\le R/100$,
$$
 3^l q_{j+l}=4^lq_j
   -\sum_{i=0}^{l-1}4^{l-1-i}3^ic_{j+i}.
$$
The sum is an integer prime to three and $4^l|q_j|\le1/2$.
Thus $|q_{j+l}|\ge1/(2\cdot3^l)$. Some digit $c_t$ with
$j+l\le t<j+8l$ is nonzero, as otherwise
$|q_{j+8l}|\ge(4/3)^{7l}/(2\cdot3^l)>1/2$.

Group the possible $j$ into successive bands starting at
the first unused $J$, from zero, and ending at
$J+\lfloor R_0/250\rfloor$ or the last allowed index,
where $R_0=n/2-J$. There are $O(1+\ln(n/D))=O(\ln L)$
bands. In one band put
$$
 u=\lceil n^{.7}\rceil,\quad
 m=\lceil R_0/(50u)\rceil,\quad
 s=2J+\lfloor R_0/10\rfloor .
$$
Use $m$ consecutive cells $[b_i,t_i]$ of $u$ integer
positions each starting at $J$. For every frequency of
the band at least $cL$ distinct cells contain a nonzero
digit, for some $c>0$. Indeed use $l=2u\cdot10^v$ for
$v\ge0$ through $l\le R_0/1000$. The intervals above
fit in the cells' union, their mutual gaps exceed a cell
length, and $\ln(R_0/u)\gg L$.

## Several failures on the same word

For each cell choose any
$$
 V_i=\sum_{t=b_i}^{t_i+1}\xi_{it}(4/3)^t,\qquad
 \xi_{it}\in\{0,1\}.
$$
Let $F_i^\pm$ mean that in some row the two paths from $y$
and $y\pm V_i$ fail to agree by time $s$ in site and count.
Use the exact rational shifts in the paths and reduce them
modulo $N$ in characters. Agreement uses a common lift of
$y$. Changing it by a multiple of $2^s$ in $\mathbb Z_2$
preserves both words, and at equal counts changes the sites
by equal amounts. Thus the event depends only on the first
$s$ bits. Success preserves $G$.

For one sign and distinct $i_1<\cdots<i_d$,
$$
 \Pr\Big(\bigcap_{a=1}^d F_{i_a}^{\pm}\Big)
  \ll_d m^{-1/2}\prod_{a<d}(i_{a+1}-i_a)^{-1/2}
     +O_d(\exp(-c n^{.12})).                              \tag{2}
$$
For an upper bound truncate each comparison at the
beginning $2b_{i_{a+1}}$ of the next one, leaving the
last endpoint at $s$. This makes all preceding failures
measurable when the next comparison starts. Through
$2b_i$ steps both paths of a row have the same word.
Their count $H$ satisfies $|H-b_i|\le n^{.56}$ outside the
displayed tail by its fair marginal. Their displacement in
row $l$ is then
$$
 \pm\alpha_l 3^{H-b_i+e_l}
    \sum_{t=b_i}^{t_i+1}\xi_{it}(4/3)^{t-b_i}=a'/3^v,
 \qquad v+\log_2(2+|a'|)\ll u,\quad v\ge0.
$$
The unread bits in that row are uniform by its odd slope.
Apply `eng_pair_lemma` of
`paper/parts/p07_machinery/two_paths_common_bits.tex` at
zero count offset. Both the denominator exponent and the
logarithmic height contribute $O(\sqrt u)$ in its numerator.
The successive remaining durations are $2u(i_{a+1}-i_a)$
and at least $cR_0$ on the last cell. Union over the rows,
then condition successively, charging the bad prefixes by
their unconditional tails. This proves (2).

For each fixed integer $h\ge2$ and $z_i\ge0$ with
$\sum_i z_i^2\le1$, it follows that
$$
 \Big\|\sum_i z_i\mathbf1_{F_i^\pm}\Big\|_h\ll_h1.        \tag{3}
$$
Expand the moment, grouping terms by the $d\le h$ distinct
indices. Repeated powers can be reduced to one and the
exponential error absorbs polynomial factors. For the main
term use probability measure on the cyclic group of size $m$.
Take $A(i)=\sqrt m\,z_i$, $K(0)=0$, $K(j)=\sqrt{m/j}$
for $1\le j<m$. Dropping the ordering constraint bounds the
sum with the main weight in (2) by
$\mathbb E[A H_{d-1}]$ with $H_0=1$ and $H_j=K*(A H_{j-1})$.
Indeed the $d$ averages, $d$ factors of $\sqrt m$ and
$d-1$ more from $K$ give $m^{-1/2}$. For
$1/q=1/2+1/(2h)$ we have $\|K\|_q\ll_h1$. Young's and
Hölder's inequalities give $\|H_j\|_{2h/j}\ll_h1$ up to
$j=h-1$, proving (3).

## Smoothing separately in each band

Put $B=3^{R_0}2^{-D}\ge1$, $H=\lceil2B\rceil$ and
$$
 K_H(v)=H^{-1}\left|\sum_{j=0}^{H-1}
           \exp(2\pi\mathrm i jv/N)\right|^2.
$$
Use $\mathbb E_z$ for expectation with density
$K_H(z-3^Jy)$ relative to uniform $y$. This is a probability
law with exactly uniform low $s$ bits for every $z$. Indeed
$H<2^{n-s}$ since $n-s\ge1.9R_0$ and $\theta<1.6$, so all
nonconstant harmonics vanish on averaging in a fixed
residue class modulo $2^s$. Write $P(z)=\mathbb E_zG$.
By (3), duality in Euclidean space and Hölder,
$$
 \Big(\sum_i|\mathbb E_z[G\mathbf1_{F_i^\pm}]|^2\Big)^{1/2}
 \ll_h P(z)^{1-1/h}.
$$
Changing variables,
$P(z+3^J V_i)-P(z)=\mathbb E_z[G(y+V_i)-G(y)]$.
Restrict both terms on the right to $F_i^+$. In the first
term change to $y+V_i$, reversing the failure to $F_i^-$.
Squaring the resulting bound, integrating in $z$ separately
for each $i$, then summing gives
$$
 \sum_i\|P(\cdot+3^JV_i)-P\|_2^2
   \ll_h \mathbb E P^{2-2/h}\le\|P\|_2^{2-2/h}.           \tag{4}
$$

Choose the $\xi_{it}$ independently and fairly. Write
$r=3^J\lambda$ for each frequency in the band. We have
$|\lambda|\le B$, so the Fejér multiplier there is at least
$1/2$. A nonzero $c_t$ forces
$\max(|q_t|,|q_{t+1}|)\ge1/7$. Including the extra bit at
$t_i+1$, the expected character at $rV_i$ has modulus at
most $\cos(\pi/7)$ in each detecting cell. Thus the mean
squared translation multiplier there is at least
$2(1-\cos(\pi/7))$. By Parseval the expected left side in
(4) dominates $cL$ times the energy in the band. Also
$$
 \widehat P(\lambda)=(1-|\lambda|/H)_+\widehat G(3^J\lambda),
 \qquad \|P\|_2^2\le p^2+E(D/2),
$$
since $3^JH\le3\cdot3^{n/2}2^{-D}\le3^{n/2}2^{-D/2}$.
Summing over bands gives
$$
 E(D)\ll_h\frac{\ln L}{L}(p^2+E(D/2))^{1-1/h}.
$$
Take $p_*=\max(p,L^{-A})$ and $h>10A+2$. After division
by $p_*^2$ the bound is at most
$L^{-.6}(1+E(D/2)/p_*^2)$ for large $n$. Iterate from $D_0$
for a fixed integer $a>4A+10$. The final ratio is bounded by
$L^{2A}$ by Parseval. This proves (1).
