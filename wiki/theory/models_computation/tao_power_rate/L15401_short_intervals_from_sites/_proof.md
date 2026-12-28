---
name: theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_proof
desc: |
  Control the count and additive offset along the descent.
  Recover the start up to a power error and compare smoothed
  prime counts. Overlapping intervals fix the normalization.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_index|L15401]]. Under the certificate and $D=1$,
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]] gives $1\Rightarrow2$. Take one partition cell and the
rows $x$ or $x,x+X$. The size bounds hold with $c=1$, $C=3$.
For each fixed $\alpha<b<1$ take $0<\eta<b-\alpha$. The date
in 3 exceeds the required lower bound eventually, and the cutoff
in 4 is within range. Projecting the joint record, with any allowed
unused cutoff or date, proves $2\Rightarrow3,4$.

Fix $0<b<a<1$ for the converse. We shall recover $x$ to within
$X^{b+o(1)}$ from either observation alone. The remaining proof
uses the map and strict drift but neither the certificate nor $D=1$.

## 1. Elementary bounds on primes

Write $P_X=\pi(2X)-\pi(X)$ and
$\psi(y)=\sum_{d\le y}\Lambda(d)$, with $\Lambda$ as in L15400.
We first show
$$
          P_X\asymp X/\ln X,\qquad
          \sum_{q\le y,\ q\ {\rm prime}}\frac{\ln q}{q}
                      =\ln y+O(1).                              \tag{1}
$$
For any positive integer $n$, the log of $\binom{2n}n$ is
$$
 \sum_{d\le2n}\Lambda(d)
       \left(\lfloor2n/d\rfloor-2\lfloor n/d\rfloor\right).
$$
The parenthesis is zero or one, and one for $n<d\le2n$.
Since the central binomial coefficient lies between
$4^n/(2n+1)$ and $4^n$, we get
$\psi(2n)-\psi(n)\le2n\ln 2$. Iterating over halves, with
the odd endpoint costing at most $\ln(2n+1)$, gives
$\psi(y)\le2y\ln 2+O(\ln^2(2y))$.

The parenthesis vanishes for $2n/3<d\le n$. Therefore
$$
 \psi(2n)-\psi(n)\ge 2n\ln 2-\ln(2n+1)-\psi(2n/3)
                  \ge (2n/3)\ln 2-O(\ln^2(2n)).
$$
Proper prime powers through $2n$ cost $O(\sqrt n\ln^2(2n))$.
This proves the first estimate in (1). For the second, sum
$\sum_{d\mid k}\Lambda(d)=\ln k$ over $k\le y$. Replacing
$\lfloor y/d\rfloor$ by $y/d$ costs $O(\psi(y))=O(y)$.
The sum of the logarithms is $y\ln y+O(y)$ by integration.
Divide by $y$ and remove higher prime powers, whose total
weighted contribution is at most
$\sum_{j\ge2}(\ln j)/(j(j-1))<\infty$.

## 2. Descent to any fixed fraction of the logarithmic scale

Choose $b<b'<1$. For $z=x,x+X$ the following hold jointly,
uniformly through $0\le t\le b'N/\gamma$, except on a set
of integer probability smaller than every inverse power of $N$,
$$
           J_t(z)=pt+o(N),\qquad
           T^tz=m^{J_t(z)}\ell^{-t}z+O(X^{o(1)}).              \tag{2}
$$
The error envelopes can be deterministic. By (1) this suffices
for probability $1-o(1)$ on primes as well.

For a word of residues up to date $t$ put
$D_t=\max_{i\le t}|J_i(z)-p i|$. Iterating the affine branches
as in (8) of the proof of L15400 bounds the absolute additive
offset by
$$
             \frac{R_0}{\ell}m^{2D_t}
                         \sum_{h\ge0}\ell^{-\gamma h}.
$$
Indeed the count on a suffix of length $h$ is at most $ph+2D_t$.
It remains to control the counts.

Split the horizon into a fixed number of almost equal runs of
length at most $(1-b')N/4$, each proportional to $N$. At the
start of run $i+1$, indexed from zero, maintain
$D_t=O(N^{1-3^{-i}})$. This holds at time zero.
For each allowed integer count $j$ at the start put
$d=m^j\ell^{-t}$. The actual site has the form
$$
         \lfloor dz\rfloor+v,\qquad
         v\in\mathbb Z,\quad |v|\le\exp(O(N^{1-3^{-i}})).
$$
For each fixed $j,v$ its residue modulo $\ell^u$, for run length
$u$, is within $\exp(-cN)$ of uniform for some $c>0$ under the
original integer law of $x$. At $t=0$ this follows from complete
periods. At $t>0$ we have $d=\ell^{-\gamma t+o(N)}$, $t\gg N$,
and $Xd\ge\ell^{(1-b')N+o(N)}$. Perturb $z$ by a uniform
fraction in $[0,1)$. The resulting scaled interval has length
$Xd$, with incomplete periods costing $O(\ell^u/(Xd))$. Undoing
the perturbation can change a floor only within $d$ of an integer,
giving total error $O(d+\ell^u/(Xd))$.

Under the uniform law the word bijection in Section 4 of the
proof of [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]] gives independent Bernoulli increments of mean
$p$. For a prefix of length $v'$ the chance of centered count of
absolute size greater than $B$ is at most $2\exp(-2B^2/v')$.
Indeed the centered Bernoulli log moment generating function
has value and slope zero at zero and second derivative at most
$1/4$ as a Bernoulli variance under tilting. Apply exponential
Markov bounds of both signs. Taking $B=N^{1-3^{-i-1}}$ and
summing over prefixes gives failure probability at most
$$
 O(N)\exp(-c' N^{1-2\cdot3^{-i-1}})+\exp(-cN)
$$
for each $j,v$. Sum over all possible $j,v$ without conditioning
on the preceding runs. Their log count is
$O(\ln N+N^{1-3^{-i}})$, and $1-2\cdot3^{-i-1}>1-3^{-i}$.
Thus the bound still beats every inverse power of $N$.
The enlarged envelope proves the next induction step. The
number of steps is fixed, so this proves (2) for both rows.

## 3. Recovery from one site

At $n=\lfloor bN/\gamma\rfloor$, the true multiplier
$d=m^{J_n(x)}\ell^{-n}$ is $X^{-b+o(1)}$ on (2).
Hence dividing the observed site by $d$ gives $x$ within a
deterministic $E=X^{b+o(1)}$. Although the count is hidden, try
the integers $0\le j\le n$ in the count window in (2), keeping
$\ell^n m^{-j}T^nx$ in
$$
       [X-W,2X+W],\qquad W=X^{(1+b)/2}.
$$
The true choice qualifies since $E=o(W)$. Distinct estimates
have ratio at least $m\ge2$ in the larger-to-smaller direction.
If two qualify, the smaller is at most $X+W/2$ and the larger
is at least $2X-2W$. Three cannot qualify for large $X$.
Thus any ambiguity puts $x$ within $O(W)$ of an endpoint,
an event of probability $O(W\ln X/X)=o(1)$ under either law.
This includes $m=2$. Use a fixed ordering of candidates and
a fixed default if none qualify.

## 4. Recovery from two first entrance sites

Put $K=\lfloor X^{1-b}\rfloor$. On (2) each site up to the
stated horizon has base-$\ell$ logarithm $N-\gamma t+o(N)$
uniformly. The leading term is at least $X^{1-b'+o(1)}$,
so the additive error is negligible even for signed offsets.
Consequently both rows first enter at times $bN/\gamma+o(N)$
with counts $pt+o(N)$. Indeed for a deterministic error bound
$q_X=o(N)$ on these logarithms, all times below
$(bN-q_X-2)/\gamma$ are too early, and at
$\lceil(bN+q_X+2)/\gamma\rceil$ the site is below the cutoff.
This uses no monotonicity.

For each $i=0,1$ try the integer pairs $(t_i,j_i)$ in these
deterministic time and count windows, putting $d_i=m^{j_i}\ell^{-t_i}$.
For the true choices the estimates
$$
                    Y_K(x+iX)/d_i-iX
$$
differ from $x$ by at most some deterministic $E=X^{b+o(1)}$
by (2). Keep the pairs of choices for which the two estimates
agree within $2E$. Use the first estimate for any such pair in
a fixed order, with a fixed default for absent data or no match.

To check false matches, fix the true and candidate choices and
write $r_i=d_i^{\rm true}/d_i$. Each ratio has numerator and
denominator at most $X^{o(1)}$ since the differences of the
time and count indices are $o(N)$. Acceptance implies
$$
             |(r_0-r_1)x+(1-r_1)X|
               \le (2+r_0+r_1)E=X^{b+o(1)}.                    \tag{3}
$$
Unequal ratios differ by at least $X^{-o(1)}$. Thus (3) confines
$x$ to an interval of length at most $X^{b+o(1)}$. There are
only $O(N^8)$ choices of all true and candidate indices, so even
their union has probability $o(1)$ under either input law by (1).
Equal ratios other than one give left side at least $X^{1-o(1)}$,
impossible for large $X$. The remaining candidates have both
true multipliers, which is sufficient for recovery.

## 5. Fixing the prime normalization

Round the chosen estimate to an integer and clamp to $D_X$,
calling the result $\widehat x$. For every $|G|\le1$ on the
integers and $L=\lfloor X^a\rfloor$, write
$A_LG(x)=L^{-1}\sum_{h=0}^{L-1}G(x+h)$. Then
$$
          |A_LG(x)-A_LG(\widehat x)|
               \le 2\min(1,|x-\widehat x|/L).
$$
Its mean tends to zero under either law since $b<a$.
The estimate is a common function of the observed data.
Consequently either total variation hypothesis gives
$$
       \sup_{|G|\le1}|(\mathbb E_P-\mathbb E_I)A_LG|=o(1),     \tag{4}
$$
where $\mathbb E_P,\mathbb E_I$ denote the two expectations.

For $G$ the indicator of any interval in $D_X$, replacing
$A_LG$ by $G$ costs $O(L\ln X/X)$ in expectation by (1),
since only the ends contribute. Thus both samples give each
subinterval the same mass up to $o(1)$ uniformly. Put
$C_X=P_X\ln X/X$, bounded above and below by (1).
Compare $D_X$ to $D_Y$ for $Y=\lfloor3X/2\rfloor$ using their
intersection. This interval has length comparable to $X$, so
its prime count is both $(2X-Y)P_X/X+o(X/\ln X)$ and
$(2X-Y)P_Y/Y+o(X/\ln X)$. Therefore $C_X-C_Y=o(1)$.
The overlap of $D_Y$ and $D_{2X}$ gives $C_Y-C_{2X}=o(1)$.

Uniform comparison on subintervals also applies to the bounded
monotone weight $X/q$ on $D_X$ by integration over its level
sets. Since its integer mean tends to $\ln 2$,
$$
 \sum_{\substack{X<q\le2X\\q\ {\rm prime}}}\frac{\ln q}{q}
     = C_X\ln 2+o(1).
$$
Here $\ln q=\ln X+O(1)$ uniformly. Summing over any fixed $k$
successive scales $X,2X,\ldots,2^{k-1}X$ gives
$k C_X\ln 2+o_k(1)$. By (1) this equals $k\ln 2+O(1)$ with
absolute bounded error independent of $k$. Let $X\to\infty$
first and then $k\to\infty$ to get $C_X\to1$.

Finally (4) bounds the sum of absolute mass differences of
the two forward-shifted laws, by choosing the signs as $G$.
For $X+L\le z\le2X$ their masses are
$(\pi(z)-\pi(z-L))/(LP_X)$ and $1/X$. Multiply the first
by $C_X=1+o(1)$ at total cost $o(1)$. Setting $y=z-L$ gives
the required mean absolute deviation, except for the final
$L$ starting points which cost $O(L\ln X/X)$ even by trivial
counting. This proves the assertion for each $a>b$. Choosing
$\alpha<b<a$ gives both converses.
