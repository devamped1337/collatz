---
name: theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof
desc: |
  Move one row onto a string of even steps. Reduce the other
  rows to a short ordered list and subtract directed changes
  along it. Inverse odd steps realize the unit rows on
  binary inputs.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof

***

For [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|L15549]]
use the [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|directed pair estimate]]
and the family lemma `short_intervals_family` in
`paper/parts/p02_two_starts/short_intervals.tex`.
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, and
$J_h(y)$ for the number of odd departures before $h$.

## 1. Separating the chosen row

First take $1\le k=o(\sqrt B)$. Write $M=3^k$, $h=Ck$,
and $U=B-h$. We will take $C$ a large fixed integer.
Given $s\in[0,M)$ choose the unique $0\le a<2^h$ with
$$
                    Ma+s=2^h q,\qquad 0\le q<M.
$$
Restrict to columns $n=2^h u+a$. Up to at most two endpoint
terms $u$ runs over the integers in $[2^U,2^{U+1})$. This
restriction has mass $(1+o(1))2^{-h}$.

For a row $t$ run the shortcut formula on the signed integer
$z=t-s$ through $h$ steps. With $j=J_h(z)$ we have
$$
 T^h(Mn+t)=3^{k+j}u+b,\qquad
 b=3^j q+T^h(z)=T^h(Ma+t).
$$
Indeed $Mn+t=2^h(Mu+q)+z$, and adding $2^h$ times an
integer preserves the first $h$ parities and adds $3^j$
times that integer to the result. The strict bound
$Ma+t<2^h3^k$ gives $0\le b<3^{k+j}$ by the same update
as in §3 of the pair estimate. Only the parity calculation
uses signed starts.

For $t=s$ both $j$ and $T^h(z)$ are zero. Otherwise the
signed integer never reaches zero. On odd integers
$|T(y)|\le2|y|$, so
$$
 1\le|T^h(z)|\le |z|\,2^{2j-h}<3^k2^{2j-h},\qquad
 j>(h-\theta k)/2 .
$$

## 2. A short list with small offsets

Run the rows $3^{k+j}u+b$ for $\ell=Dh$ more steps on
common fair low bits of $u$, where $D$ is a fixed even
integer. At time $i$ write a site as
$$
               3^p2^{-i}u+w,
$$
where $p$ is its adjusted count, starting at $k+j$ and
increasing on each odd departure. Keep one of each distinct
pair $(p,w)$. These determine the same classes as the site
and adjusted count, for every continuation. Let $N_i$ be
their number, $\Sigma_i$ the sum of $\sqrt{|w|}$ over
them, and $R_i$ the range of $p$.

Initially $N_0\le 3^k$, $\Sigma_0\le3^k3^{(k+h)/2}$,
and $R_0\le h$. The family lemma with $\zeta=0$ has
$i_0=O(\ln(2+N_0+\Sigma_0))=O(h)$ and
$A_0=1+R_0+i_0=O(h)$, uniformly for $C\ge1$.
Choose $D$ so that $i_0\le\ell/4$. Its estimates
$\mathbb E N_{i_0+j}\le1+O(A_0/\sqrt j)$ and
$\mathbb E\Sigma_{i_0+j}\ll A_0$ for $j\ge1$ give
$$
 \mathbb E N_{\ell/2}+\mathbb E N_\ell\ll\sqrt h,\qquad
 \mathbb E\Sigma_{\ell/2}\ll h .
$$
Its conditional offset estimate over the last half gives
$$
 \mathbb E\Sigma_\ell
 \le\kappa^{\ell/2}\mathbb E\Sigma_{\ell/2}
       +O(\mathbb E N_{\ell/2})\ll\sqrt h,\qquad
 \kappa=\frac{1+\sqrt3}{2\sqrt2}<1 .
$$
For an absolute $K$ the event $N_\ell+\Sigma_\ell\le K\sqrt h$
therefore has probability at least $3/4$.

Each row has a fair parity word by its odd slope. The chance
that any of the additional counts differs from $\ell/2$ by
more than $h/20$ is at most
$2\cdot3^k\exp(-h/(200D))$ by the binomial tail bound.
Take $C$ sufficiently large after $D$ to make this at most
$1/4$ for all $k\ge1$. On the intersection of the two good
events, of probability at least $1/2$, the count of row $s$
is below every other count by at least $h/3$, by §1.

## 3. A directed change at the two ends

On such a prefix write $u=2^\ell v+r$. The representatives
are now $3^{p_i}v+b_i$ with $0\le b_i<3^{p_i}$ by the
strict bound of §1. Order them by increasing $p_i$ as
$0,1,\ldots,m$, with $0$ the chosen row and $m\ge1$.
For $i<j$ set
$$
 g=p_j-p_i,\qquad I=b_j-3^g b_i=w_j-3^g w_i,\qquad
 L_{ij}=L(g,I).
$$
The equality for $I$ follows by canceling the term involving
$r$. The bound of §1 of the pair estimate gives
$$
 0\le L_{ij}-g\ll1+\sqrt{|w_i|}+\sqrt{|w_j|}.
$$
Thus
$$
 \begin{aligned}
 L_{0m}-\sum_{i=1}^{m-1}L_{i,i+1}
 &\ge p_1-p_0-O(N_\ell+\Sigma_\ell)\\
 &\ge h/3-O(\sqrt h)\ge h/4 .
 \end{aligned}
$$
The last inequality holds even at $k=1$ by increasing $C$
once more. The sum with a plus sign is $O(h)$, since
$p_m-p_0\le h+\ell$.

Fix either bit $e$. Ask for the directed change $e\to1-e$
from row $0$ to row $m$. If this occurs but some other row
also has bit $e$, a directed change $e\to1-e$ occurs at
least once along the list from $1$ to $m$. Subtracting
the latter edge probabilities from the first therefore
bounds the probability of the desired column from below.

Here $v$ is uniform on an octave of log height $U-\ell$
up to endpoint error $O(2^{\ell-U})$. The original paths
stay above all defects since the first $h+\ell$ steps
cannot divide by more than $2^{h+\ell}$. Every $p_i$ is
$O(h)=o(\sqrt B)$, so the relative estimate for each
directed edge is
$$
           (2V\sqrt{\gamma/\pi}+o(1))L_{ij}/\sqrt B .
$$
The error is uniform over the prefix and edge by the
sequence formulation of the estimate. The sum with a plus
sign bounds the total error by $o(h/\sqrt B)$. The lower
bound is therefore a positive multiple of $h/\sqrt B$
on each good prefix. Fair sampling of the $\ell$ bits
costs another $O(2^{\ell-U})$ on the octave. Averaging and
restoring the mass of the initial residue proves the
claimed frequency with a fixed $c'>0$ along every sequence
$k=o(\sqrt B)$.

If there were no $c>0$ giving this same bound eventually
for $k\le c\sqrt B$, taking $c=1/i$ would give failures
with $B\to\infty$ and $k/\sqrt B\to0$. This proves the
uniform assertion. The columns $e_s$ give full row rank
over every field.

## 4. Binary suffixes

For any $k\ge1$ and $0<t<3^k$ prime to three there is
a suffix $0<r<2^{6k}$ with
$$
       T^{6k}(2^{6k}n+r)=3^k n+t\qquad(n\ge0).
$$
Start at $y=t$. Choose $1\le j\le6$ with
$2^j y\equiv4$ or $7\pmod9$. The powers of two run
through the six units. Replace $y$ by $(2^j y-1)/3$,
a positive odd integer prime to three that reaches $y$
in $j$ steps with one odd departure. After $k$ replacements
of total length $A\le6k$ the resulting integer is strictly
less than $2^A t/3^k<2^A$. Multiply it by $2^{6k-A}$ to
obtain $r$. This inserts initial halvings. The lift formula
of §1 now gives the display since the total odd count is
$k$. The suffixes are distinct by evaluation at $n=0$.

The intermediate sites for a positive $n$ are all at least
$n$, so the formula preserves the mark when $n$ exceeds
all defects. Thus $D$ contains the $2M/3$ unit rows of
$A$ and has at least that rank.

## 5. Passes and states

For $N$ digits choose $k=\lfloor c_1\sqrt N\rfloor$ with
$c_1>0$ small. In base two take $B=N-1-6k$. In base
three take $B=(N-k-1)\theta$, so the high block $n$
lies in $[3^{N-k-1},2\cdot3^{N-k-1})$. In either case
$k\le c\sqrt B$ eventually. The matrices use canonical
$N$-digit inputs split into the high block and a fixed
number of low digits.

On each pass record the state on leaving each block.
For a fixed record, the entry states are known, so each
block test is on the row alone or the column alone.
The set of inputs yielding that record is a rectangle.
The answer matrix is the sum of the indicators of the
disjoint accepting rectangles, each of rank at most one.
There are at most $q^{2d}$ records. Comparing with either
rank bound proves the result.
