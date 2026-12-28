---
name: theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_proof
desc: |
  Read the finite posterior as a partition by mergers. Compare
  stationary observations to words on either side of the
  effective length. The entropy bounds transfer the partition
  law and give the single-bit logarithmic loss.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_proof

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_index|statement]].
This page gives the information limits and the posterior law
for a positive fraction of the bits. The
[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/short_prefixes|short-prefix argument]]
then extracts the hard decision constants. All entropies are
in nats.

## 1. Words at an exact endpoint

Put $G=\mathbb R\times\mathbb Z_3$, $dm=dr\,dm_3$, with Haar
probability on the second coordinate. Apply a word $W$ of $N$
chronological bits to both coordinates by $g_e(x)=(3^e x+e)/2$.
Write $A_W$ for its integer offset numerator, so its action
is $(3^j x+A_W)/2^N$ for $j$ ones. Each step has volume
Jacobian $1/2$ on its image. Let $P$ apply one fair step to a
law or to its density. For $D=[0,1)\times\mathbb Z_3$ put
$$
 M_N=P^N\mathbf1_D=\sum_{|W|=N}\mathbf1_{W(D)} .
$$
For uniform seed on $D$ and uniform independent word, the
posterior given the exact endpoint is uniform on these
covering words. The first $k$ inverse bits are the last $k$
chronological letters reversed.

Here is the partner construction in
`paper/parts/p02_two_starts/word_values.tex`, “The affine maps
on two coordinates”, with the earlier date retained. Fix a
seed $X\in D$ and let $U$ be independent Haar on $\mathbb Z_2$.
For each $d\in\mathbb Z$ there is just one diagonal
$h_d\in\mathbb Z[1/3]$ with
$$
 X_d=3^dX+h_d\in D .
$$
The ternary coordinate fixes the translation modulo one
and the real one fixes its lift. Thus $h_0=0$,
$|h_d|\le1+3^d$, and $3^{\max(0,-d)} h_d$ is integral.
Put $U_d=3^dU+h_d$. For $T$ the shortcut on $\mathbb Z_2$,
follow the states
$$
             (d+J_i(U_d),T^i U_d),\qquad 0\le i\le N,
$$
where $J_i$ counts odd departures. Every track separately
has fair bits since $3^d$ is odd in $\mathbb Z_2$. The parity
bijection follows inductively by adding $2^i$ to the input.
It preserves $i$ parities and adds $3^{J_i}$ to the next site.

Use the parities of $U$ for $W$. A partner $w$ with $j-d$
ones taking some point of $D$ to $W(X)$ must start at $X_d$.
Indeed the input is forced to be
$3^d X+3^{d-j}(A_W-A_w)$. Hence
$$
                3^{j-d}h_d=A_W-A_w.
$$
It follows that $3^{j-d}U_d+A_w$ is zero modulo $2^N$.
This forces every parity of $w$ at $U_d$, since the final
numerator congruence forces each earlier one by oddness of
the remaining multiplier numerator. So the states at $d,0$
agree at $N$. Conversely such agreement gives this identity
and the partner. At a fixed count there is at most one.

Two partners have the same last $k$ letters exactly when
their states agree at $N-k$. Agreement persists. In the other
direction a common suffix is injective, and its count can be
subtracted from the common adjusted terminal count. Thus the
prefix probabilities are the sizes of the earlier classes
within the final class of zero divided by the size of that
final class.

## 2. Two dates in the coalescing family

We use two results on fair digits. For $u$ Haar on
$\mathbb Z_2$, the states at $u$ and $3^d u+I$ with initial
counts $0,d$ disagree at date $m$ with probability at most
$$
 C(1+|d|+\sqrt{\beta}+\sqrt{\ln(2+|I|/(1+3^d))})/\sqrt m,
 \qquad
 \beta=\max(0,\min(0,d)-\nu_3(I))
$$
for $I\in\mathbb Z[1/3]$, with $\beta=0$ at zero. When
$I=0$ and $|d|/\sqrt m\to a$ it tends to $\operatorname{erf}(a)$.
This is `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`,
including the trivial case of equal starts.
For finitely many labels with $d/\sqrt N\to x$, possibly
with coincident limits, the paths
$$
              (d+J_i(3^dU)-i/2)/\sqrt N
$$
on time $i/N$ converge jointly to coalescing Brownian motions
of variance rate $1/4$ from the corresponding $x$. Apply
`tracks_coalescing_rows` in
`paper/parts/p02_two_starts/several_tracks.tex` with one input,
rows $(1)$, word length $N$, size parameter asymptotic to
$\gamma N$, and shifts $d$. Absorb the common power of three
into $U$ and halve the spatial scaling. The path limit permits
moving dates tending to fixed positive times.

At each such date the indicators of equal states converge
jointly with the positions. Indeed in a subsequential limit
the indicator for each pair is bounded above by equality
of the limiting positions. The nonmeeting probability from
the pair lemma is $\operatorname{erf}(|x-y|/\sqrt t)$,
exactly the one from reflection of a Brownian difference at
time $t$. Hence all these indicator bounds are equalities.
Restoring $h_d$ costs $O(\sqrt{(1+|d|)/N})$ per track at a
positive limiting time by the pair bound with zero initial
gap, uniformly in the seed.

The continuous partitions may be formed on the rational
starting points first. The finite laws are consistent by
independence until meeting and fresh increments at stopping
times. They preserve order. On a finite grid in a length $B$
interval the expected number of different positions at time
$t$ is at most $1+2B/\sqrt{\pi t}$ by summing the adjacent
nonmeeting probabilities. Exhaust the rationals by finite
grids. Almost surely only finitely many classes meet each
compact interval at either positive date. Each fixed point
is almost surely interior to a class, by the same bound for
two points bracketing it at distance tending to zero. Endpoints
can be assigned consistently without changing lengths. These
partitions are translation and reflection invariant, and
$$
           \Pr(x\in C_t(0))=\operatorname{erfc}(|x|/\sqrt t)
$$
gives finite length for the class of zero almost surely.

For $k/N\to t\in(0,1)$ put $s=1-t$. Truncate to
$|d|\le A\sqrt N$ and divide the class sizes at $N-k$
inside the final class of zero by $\sqrt N$. For these
lengths $l_i$ every joint moment of the power sums
$\sum_i l_i^j$, $j\ge1$ integral, converges to its continuum
counterpart at $s,1$ inside $[-A,A]$. Expand into mesh
$1/\sqrt N$ sums. They test equality with zero at $N$ and
equality within each specified group at $N-k$. The finite
label convergence along every converging choice of labels
gives convergence by bounded integration on this compact box.

The sums are bounded at fixed $A,j$, so their joint moments
determine their law. Take a coordinatewise subsequential limit
of the ranked lengths together with their total. For $j\ge2$
the sums are continuous for this convergence since the $i$th
length is at most $(2A+1)/i$. They determine all positive
lengths with multiplicities by moments of
$\sum_i l_i^2\delta_{l_i}$. The joint law with the total
therefore forces equality of the sum of the limiting lengths
and the limiting total, as in the continuum. Coordinatewise
convergence of nonnegative sequences with convergence of
their sums implies convergence in $\ell^1$.

A partner at $d$ requires one of the two marginal binomial
counts to deviate from $N/2$ by at least $|d|/2$. Its
probability is at most $4e^{-d^2/(2N)}$. Thus the expected
omitted length is $O(e^{-c A^2})$ for $A\ge1$, and the
continuum has the same tail bound. Sorting cannot increase
$\ell^1$ distance, by pairing in order. Remove the truncation
and divide by the strictly positive limiting total. This
proves the stated ranked law in the finite endpoint model,
uniformly in the fixed seed when evaluating the class
fractions along its random word.

In particular $M_N(W(X))/\sqrt N$ tends in law to
$|C_1(0)|$. Its moments of positive integer order $j$ tend
to
$$
 j(j+1)\int_0^\infty r^{j-1}\operatorname{erfc}(r)\,dr
           =2\Gamma((j+3)/2)/\sqrt\pi .
$$
Indeed the binomial bound at the largest absolute label
dominates the expanded moment integrals. A common class
depends only on the two extremes including zero. The volume
of tuples with range at most $r$ including zero is
$(j+1)r^j$ by selecting the minimum. The moments identify
the density $4r^2 e^{-r^2}/\sqrt\pi$ on $r>0$, which has
finite exponential moments.

For $1\le b\le\sqrt N$ integral, fewer than $b$ partners
forces at least $b$ failures among $d=0,\ldots,2b$. Each costs
$O(b/\sqrt N)$ by the pair bound since $h_d$ is integral
there. Markov's inequality gives failure of the size bound
with probability $O(b/\sqrt N)$. This and the positive
moments give uniform integrability of the centered logarithm.
Its mean tends to
$$
 c_M=\int_0^\infty \ln r\,4r^2e^{-r^2}\,dr/\sqrt\pi
       =1-\ln2-\gamma_{\rm E}/2
$$
by the gamma recursion and duplication formula. Only this
weaker small-class bound is needed here.

## 3. An absolutely continuous input

Write $f,R$ for the stationary marginal densities. We use
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
for $f(r)\ll(1+r)^{-2}$ on the positive half-line and
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
for $R\in L^{3/2}(m_3)$. The gaps between successive ones,
including the wait for the first one, have the independent
laws $2^{-g}$ on $g\ge1$ required by both results. Let
$g=fR$ be the product density. Each marginal of $P^N g$ is
unchanged, by splitting off a first bit of the series.

For every probability density $h$ on $G$,
$$
                     \|P^N h-M_N\|_1\longrightarrow0.       \tag{1}
$$
For either diagonal map $S(X)=X+1$ or $S(X)=3X$, couple the words
at $X,S(X)$ by fair binary tracks with initial data $(d,I)$
equal to $(0,1)$ or $(1,0)$. Merger implies equality of
the two affine expressions in $X$, since both the slopes and
the offsets agree. This holds in both coordinates. Failure
costs $O(N^{-1/2})$. Thus $P^N$ sends every difference
$h-S_*h$ to zero in norm, also for signed $h\in L^1$.

These differences span a dense subspace of the functions of
integral zero. A bounded annihilator is invariant almost
everywhere under both maps. Translation invariance puts it
on the quotient by diagonal integers with domain $D$. The
characters there are
$$
 e^{2\pi i a(r-[v]_{3^l})/3^l},
        \qquad a\in\mathbb Z,\quad l\ge0,
$$
indexed without repeats by $a/3^l$, with $[v]_{3^l}$ the least
nonnegative residue. At each finite depth $l$ this is the
ordinary Fourier basis in the $3^l$ residues, with the
integer Fourier basis on $[0,1)$ multiplied by a fixed phase
function for each residue frequency. These depths exhaust
$L^2(D)$. Multiplication by three permutes the basis with
infinite orbits off zero. Square summability leaves only
the constant coefficient. Duality and $L^1$ contraction now
give (1).

For some $p>1$ we have
$$
              \int (P^N g/\sqrt N)^{p-1} P^N g\,dm\ll1.    \tag{2}
$$
To see this put $D_b=[b,b+1)\times\mathbb Z_3$ for integers
$b\ge0$, $M_{N,b}=P^N\mathbf1_{D_b}$. Still
$\int M_{N,b}^2\,dm\ll\sqrt N$ uniformly in $b$. The unique
lift in Section 1 now uses $D_b$. Each translated track is
still marginally fair, so the sum of the binomial bounds
for partners gives the estimate without any bound on its
translation.

Under $M_{N,b}\,dm$, let $L$ be the conditional mean of
$R$ of the original ternary seed given the endpoint.
Then $P^N(R\mathbf1_{D_b})=M_{N,b} L$ and
$\mathbb E L^{3/2}\ll1$ by Jensen's inequality. For
$p=11/10$, Hölder's inequality with $p-1+2p/3<1$ bounds
$$
              \mathbb E[(M_{N,b}/\sqrt N)^{p-1}L^p]\ll1.
$$
Sum the resulting $L^p$ norm bounds with coefficients
$O((1+b)^{-2})$ from $f$ to obtain (2).

It follows from (1) that $P^N g/\sqrt N$ under $P^Ng\,dm$
has the Maxwell limit of Section 2. Indeed the set where
it differs from $M_N/\sqrt N$ by any fixed positive amount
has volume $o(1/\sqrt N)$ and hence $M_N$-mass $o(1)$ by the
second moment. The positive logarithm is uniformly integrable
by (2). Truncate the negative logarithm from below and then
remove the truncation to get
$$
 \limsup_N\left(\int P^Ng\ln(P^Ng)\,dm-\tfrac12\ln N\right)
                  \le c_M .                               \tag{3}
$$
The uncentered negative parts are finite. For example compare
with $a(r)=1/(2(1+|r|)^2)$ using $u\ln(u/a)\ge-a/e$ and
the fixed real marginal.

## 4. The longer word

Coarsening a density means averaging on the cells, leaving
any exact coordinate untouched. In particular write $f_H,R_q$
for the observed marginals. The observed stationary law has
a density $Q$ with respect to observed volume, lifted to $G$.
At least one reading is discrete, and the other marginal has
a density. We have $Q\le3^q f_H$ for finite $q$ and
$Q\le2^H R_q$ for finite $H$. Thus $\Delta=\int Q\ln Q\,dm$
is finite by the marginal bounds and comparison with $a$.
The same applies to conditional observations given fixed
prefixes, whose densities are at most $2^k Q$.

Take $N=\lceil n+n^{3/5}\rceil$. The stationary pair is a
uniform word applied to an independent stationary tail.
Replace the tail by one with independent coordinates and
the same marginals. If $2q\le H/\gamma$, keep the real
coordinate unchanged. The output trits agree once the word
has $q$ ones. Failure has probability $O(e^{-c n^{1/5}})$
by the binomial tail. Otherwise keep the ternary coordinate.
With the same error bound the real multiplier is at most
$2^{-H-c n^{3/5}}$ and both real inputs are smaller than
$2^{c n^{3/5}/2}$, using the bound on $f$. Hence the grid
indices agree unless the true output is within
$2^{-H-c' n^{3/5}}$ of a boundary. Summing the real density
bound over unit intervals bounds this probability by
$O(2^{-c'n^{3/5}})$ uniformly in the origin.

Their mutual informations differ by $o(1)$. In either
direction the difference is bounded above by the conditional
entropy of one discrete reading given its coupled version.
Give the disagreement flag first. The ternary cost on error
is at most $q\ln3$. For the real reading give the integer part
and then the cell at cost $H\ln2+O(1)$ beyond that part.
In these two cases respectively $q$ and $H$ are $O(n)$.
The weighted entropy of the integer part on error is $o(1)$
by comparison with probabilities proportional to $(1+j)^{-2}$
on integers $j\ge0$ and integrability of $\ln(2+Y)$ under
their common marginal.

Since the marginals agree, the observed relative entropies
against volume differ by $o(1)$ too. Averaging $P^Ng$ on
the cells decreases its relative entropy by convexity. By (3),
$$
                     \Delta\le\tfrac12\ln n+c_M+o(1).       \tag{4}
$$

## 5. The shorter word

Take an integer $N$ with $n-N$ between fixed positive
multiples of $n^{3/5}$. Average $M_N$ on the observation
cells to get $\overline M_N$. Let $a_H$ be the corresponding
average of $a(r)$ from Section 3 and put
$$
                 A=(\overline M_N+n^{-1}a_H)/(1+n^{-1}).
$$
This is a strictly positive probability density. We claim
that at the true stationary sample
$$
 \liminf\mathbb E\ln(A/\sqrt n)\ge c_M,\qquad
                  A/\sqrt n\ \Longrightarrow\ |C_1(0)|.     \tag{5}
$$

Take the true input $X=(x,v)$ independent of the word. Couple
to $X^0=X-\lfloor x\rfloor\in D$ by common binary tracks,
subtracting the integer diagonally. The words are fair
conditional on $X$. By the pair estimate the two outputs agree
except with probability at most
$$
      C\,\mathbb E[1+\sqrt{\ln(2+\lfloor x\rfloor)}]/\sqrt N
                            =O(N^{-1/2}).
$$
Denote the coupled output from $D$ by $Z^0$. The centered
logarithm $\ln(M_N(Z^0)/\sqrt N)$ is uniformly integrable
and has limiting mean $c_M$ by Section 2.

Off a further event of superpolynomially small probability
the count of this coupled word and all its partners are within
$2N^{.54}$ of $N/2$. Use the binomial bound on the word and
sum the partner bound beyond $|d|>N^{.54}$. At these counts
$j\le q$, and the real length $3^j2^{-N}$ of each rectangle
is at least $2^{-H+c n^{3/5}}$ for finite $H$. Thus the
ternary reading stays wholly in the required class and the
real reading also stays inside provided the possible initial
real coordinate has distance at least $2^{-c n^{3/5}}$ from
either edge of $[0,1)$. An exact real reading has no such
restriction.

For $d\ge0$ this initial coordinate is $\{3^d\{x\}\}$. For
$d<0$ it is $(\{x\}+j')/3^{|d|}$ for some integer
$0\le j'<3^{|d|}$. The fractional part of $x$ has bounded
density by summing the real marginal bound. Integer
multiplication modulo one preserves that bound. In the second
case an edge distance below $u$ forces $\{x\}$ within
$3^{|d|}u$ of an edge. Sum over $|d|\le4N^{.54}$ with
$u=2^{-c n^{3/5}}$. The cost is superpolynomially small,
without conditioning on any ternary digits.

On the retained event every partner rectangle contains the
entire observed cell, so $\overline M_N\ge M_N(Z^0)$ there.
On the omitted event we have
$\ln(A/\sqrt n)\ge-C(\ln n+\ln(2+Y))$ from the second term
of $A$. Its negative contribution is $o(1)$ by the probability
bound and real marginal integrability. Uniform integrability
of the coupled logarithm now gives the first assertion of
(5). Conversely relative entropy is nonnegative, so by (4)
$$
 \mathbb E\ln(A/\sqrt n)\le\Delta-\tfrac12\ln n\le c_M+o(1).
$$
The negative part of the difference from the coupled
logarithm has expectation $o(1)$ by the same retained and
omitted event bounds. Therefore the positive part also has
expectation $o(1)$. This proves the second assertion of (5),
including possible extra rectangles brought in by averaging.

We obtain $\Delta=\frac12\ln n+c_M+o(1)$ and
$\int Q\ln(Q/A)\,dm=o(1)$. In particular
$\|Q-A\|_1=o(1)$ by the relative entropy bound on variation,
or by integrating
$u\ln u-u+1\ge(\sqrt u-1)^2$ against $A$.
Hence $A/Q\to1$ in probability under $Q\,dm$ and under the
true sample since the ratio is observation measurable.
This gives the density limit. We also have
$$
                    \|Q-\overline M_N\|_1=o(1).             \tag{6}
$$
For mutual information subtract the relative entropies of
$f_H,R_q$. The former tends to that of $f$ by differentiation
along shrinking intervals and the integrable envelope for
$f_H\ln f_H$ from $f_H\ll(1+|r|)^{-2}$ for $H\ge1$.
The latter tends to that of $R$ by convergence of conditional
means and the uniform $L^{3/2}$ bound. All these comparisons
are uniform over the origins and relative precisions.

## 6. Entropy of the inverse bits

Write $B_k=(b_1,\ldots,b_k)$ and $K_i=\sum_{a\le i}b_a$.
Conditional on $B_i$ with $K_i\le q$ the observed grid on the
image pulls back to a grid with a translated origin and
precisions
$$
                 H_i=H-i+\theta K_i,\qquad q_i=q-K_i.         \tag{7}
$$
The ternary image is a union of observed cells. The real
coordinate ranges over the whole line before restricting to
the actual input law. The conditional density on the image
therefore has relative entropy against volume
$i\ln2+\Delta(H_i,q_i)$ by the Jacobian. Exact coordinates
remain exact. If $K_k\le q$ is automatic, the chain rule gives
$$
     {\bf H}(B_k\mid\mathcal O)
               =\Delta(H,q)-\mathbb E\Delta(H_k,q_k).        \tag{8}
$$

Suppose $k/n\to t<1$. Outside an event of probability
$O(e^{-c n^{.08}})$ the count satisfies $|K_k-k/2|\le n^{.54}$.
There $K_k\le q$ and $\min(H_k/\gamma,2q_k)=n-k+O(n^{.54})$.
The exceptional contribution to (8) is negligible when on
those prefixes we use the actual conditional relative entropy
minus $k\ln2$ in place of $\Delta(H_k,q_k)$. Here is a bound
uniform even for one exact coordinate. For each prefix this
conditional relative entropy is at most $k\ln2$ plus its
conditional expectation of $\ln^+Q$ by the density ratio bound.
When $2q\le H/\gamma$ use $Q\le3^q f_H$, otherwise
$Q\le2^H R_q$. The first factors cost $O(n)$ in logarithms.
The remaining positive logarithms are uniformly integrable
under the unconditional readings by the marginal bounds,
including $R_\infty=R$. A lower bound on the conditional
relative entropy is $-O(1+k)$ by comparison with $a_H$,
since each real step multiplies $1+|x|$ by at most two.
These estimates give the claimed negligible contribution.
Inserting the result of Section 5 proves
$$
                {\bf H}(B_k\mid\mathcal O)
                       =-\tfrac12\ln(1-t)+o(1).              \tag{9}
$$

We record how to compare different origins. A grid with
at least $b\ge1$ extra real bits and no fewer trits can
reconstruct the coarser reading except on a set of probability
$O(2^{-b})$ for real precisions at least one. Only cells
crossing a coarser boundary matter, by the real density bound
from Section 4. At most two coarse cells are possible given a
fine one. The one-bit conditional entropy for the finer grid
is therefore at most that for the coarser grid plus
$O((1+b)2^{-b})$ by the binary entropy of the disagreement
flag. Any minimum decision risk for loss between zero and one
satisfies this comparison with error $O(2^{-b})$ by using the
reconstructed reading. With both real coordinates exact there
is zero error.

Fix small $\delta>0$ and put $k=\lfloor\delta n\rfloor$.
Start either at the finer precisions $(H+2k,q+k)$ or at
the coarser ones $(H-2k,q)$, keeping infinite entries fixed.
After any $i<k$ true bits, (7) gives at least $k$ extra
or fewer real bits respectively when finite, since
$0\le K_i\le i$ and $\theta<2$. The trit counts stay on
the required side of $q$. For $h={\bf H}(b_1\mid\mathcal O)$
at the original precisions, the chain rule now gives
$$
 {\bf H}_+(B_k\mid\mathcal O_+)-o(1)
         \le k h \le {\bf H}_-(B_k\mid\mathcal O_-)+o(1).
$$
Both outside effective lengths are $n(1+O(\delta))$. Take
subsequences on which their ratios to $n$ converge. Both
outside entropies equal $\delta/2+O(\delta^2)+o(1)$ by (9).
Divide by $k/n$ and then let $\delta$ decrease to zero.
This gives $nh\to1/2$.

## 7. Transfer of the ranked posterior

Take $k/n\to t\in(0,1)$ and $N=\lfloor n-n^{3/5}\rfloor$.
The true observation together with $B_k$ differs by $o(1)$
in total variation from the corresponding pair in the length
$N$ model with uniform seed on $D$. Indeed both priors on
$B_k$ are fair. Conditional on a prefix with
$|K_k-k/2|\le n^{.54}$ the effective length $n'$ after (7)
satisfies $n'=n-k+O(n^{.54})$. Thus $n'-(N-k)$ lies between
positive constant multiples of $(n')^{3/5}$. Apply (6)
conditional on that prefix to the remaining word of length
$N-k$, average, and discard the binomial exception.

Now fill each observed cell by normalized volume, keeping
any exact coordinates. This preserves the posterior on the
cell. In the finite model the lifted joint law of endpoint
and word differs by $o(1)$ in total variation from the exact
endpoint model. Conditional on a full word with $j$ ones the
latter endpoint is uniform on a rectangle of real length
$3^j2^{-N}$ and ternary depth $j$. If $|j-N/2|\le2N^{.54}$,
the trits suffice and the two boundary strips occupy at most
a fraction $O(2^{-c n^{3/5}})$ of that rectangle. Only the
cells meeting the strips can contribute, and the $L^1$ change
is at most twice their mass. Average over the word and use
the binomial tail for omitted counts.

For joint densities $g_i,h_i$ indexed by a discrete label
and marginals $g,h$, the integrated $\ell^1$ distance of their
posterior vectors under $g$ is bounded by
$\sum_i\|g_i-h_i\|_1+\|g-h\|_1$. Insert $h_i$ between $g_i$
and $g h_i/h$, taking arbitrary posteriors at zero marginals.
Ranking contracts that distance. The variation comparisons
thus transfer the law of Section 2, including the limiting
expectation of the largest fraction. For the mass assigned
to the true prefix one may retain the class of label zero
in the moment proof, testing merger with zero also at
$1-t$. Its distribution transfers because
$\sum_i p_i\phi(p_i)$ is continuous on ranked probability
vectors in $\ell^1$ for every continuous $\phi$ on $[0,1]$.

Finally, as $s\downarrow0$, the maximum length of the time
$s$ intervals intersected with a fixed compact interval
tends to zero in probability. A length of at least $\eta$
would contain two points of a fixed finite mesh separated by
at least $\eta/2$, whose meeting probability tends to zero.
The interval $C_1(0)$ is almost surely bounded with positive
length. Thus the limiting largest fraction tends to zero as
$t\uparrow1$. Monotonicity of whole-prefix error in $k$
gives $e_k\to1$ for $\liminf k/n\ge1$.
