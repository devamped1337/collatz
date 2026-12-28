---
name: theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_proof
desc: |
  Expose a fair prefix whose length is a fixed fraction of
  log_2 X and restart the classes present at its end. On the
  remaining window the restarted tracks follow coalescing
  Brownian motions, with independent labels on the clusters.
  A reflection identity gives the constant of the window.
tags: []
sources: []
created: 2026-12-26T10:34:20Z
updated: 2026-12-26T12:16:29Z
---

# theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_index|L14720]].
Put $\theta=\log_23$, so $\gamma=1-\theta/2$, and assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
throughout. Logarithms without a base are natural, and
$\operatorname{erf}(a)=(2/\sqrt\pi)\int_0^ae^{-u^2}\,du$.

**Inputs.** The following are used through their statements only.

* [[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]],
  clause (b): the limit (2) of that card for every bounded continuous
  $F$ on $\overline W$ and every partition with at least three blocks.
* [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]:
  a residue class modulo a power of $3$ disappears from the joint law
  of the counts and sites of a list of affine forms at a date.
* [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]:
  the upper bound and the limit $\operatorname{erf}(a)$ for the
  probability that two affine starts do not agree at a date.
* [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]:
  the probability that two affine starts never agree, on fair digits
  and on integers in a class modulo a power of $3$, and the last
  sentence of its statement on unequal labels.
* [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]:
  the law $\varpi$ of the site of the tilted minimum is a probability.
* In `paper/parts/p02_two_starts/several_tracks.tex` the statements
  `tracks_labels_and_marks`, `tracks_avoiding_finite_sets`,
  `tracks_label_densities`, `tracks_coalescing_rows` and
  `tracks_normal_averages`.
* In `paper/parts/p02_two_starts/shifts_and_residues.tex` the
  definition of the averages $\Xi_\ell$, the count experiment
  `shifts_and_residues_experiment`, and the statement
  `lem_shifts_normal_counts`.
* In `paper/parts/p07_machinery/two_paths_common_bits.tex` the
  statement `eng_pair_chain`, parts (iv) and (v), and in
  `paper/parts/front_matter/conventions_and_engines.tex` the statement
  `lemma_parity_bijection`.
* In `paper/parts/p02_two_starts/polynomial_samples.tex` the paragraph
  after `def_staged_partition`: the finite construction of coalescing
  Brownian motions and its consistency under deletion.

One input is used through a step of a proof.

* [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552, proof, Section 4]],
  second and third paragraphs: the largest atom of the law of the site
  of first entry into $[1,R]$ tends to zero as $R\to\infty$. That
  passage rests on the statement of
  [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
  and on (4) and (8) in the
  [[theory/g2_divergence/L14006_first_entry_clocks/_proof|proof of L14006]].

Several of these inputs are statements about the map $T$ on integers
drawn from intervals, not about fair digits:
`tracks_label_densities`, `tracks_normal_averages` (with
`tracks_restart_labels` behind it), `lem_shifts_normal_counts` (with
the restart `prop_real_interval_restart` behind it), the parts of
L14401 and L14125 on integers, L14130 and the passage of L14552. None
of them is on file for the map of $3x-1$.

## 1. Tracks, agreement and labels

For integers $x,H$ and $p\ge0$,
$$
 J_p(x+2^pH)=J_p(x),\qquad T^p(x+2^pH)=T^px+3^{J_p(x)}H.         \tag{1}
$$
This is `lemma_parity_bijection`. By the same lemma, for odd $q>0$
and any integer $x_0$ the parity word of length $p$ of $x_0+qu$ is
uniform when $u$ is uniform modulo $2^p$. So $J_p(x_0+qu)$ is then a
binomial variable with $p$ fair trials. For $x\ge1$ one has
$Tx\ge x/2$.

A *track* is a pair $(x,g)$ of a positive integer and an integer, the
*initial count*. Its *state* at date $t$ is $(T^tx,\ g+J_t(x))$. Two
tracks *agree at date $t$* if their states at $t$ are equal. They then
agree at every later date. Two tracks are in one *permanent class* if
they agree at some date. This is an equivalence relation, since three
tracks that agree in pairs at two dates all agree at the later one. For
a map $\alpha(x)=3^ax+b$ the track of $\alpha$ at $n$ is
$(\alpha(n),a)$, and $\pi_\infty(n)$ is the partition of $S$ into
permanent classes.

**Agreement is read on residues.** Let $d\ge0$ and $I$ be integers,
$m\ge1$, and let $x'=x+2^mH$. By (1) the tracks $(x,0)$ and
$(3^dx+I,d)$ have the same counts at date $m$ as $(x',0)$ and
$(3^dx'+I,d)$. If the counts of the first pair agree at $m$, say both
are $c$, then both sites of the second pair exceed those of the first
by $3^cH$. So the first pair agrees at date $m$ exactly when the second
does. The probability that $(x,0)$ and $(3^dx+I,d)$ do not agree at
date $m$ is therefore the same for $x$ uniform on any complete system
of residues modulo $2^m$. For $(d,I)\ne(0,0)$ it is the number
$p_m=p_m(d,I)$ of L14135, which says that
$$
 p_m\le c'\,\frac{1+d+\sqrt h}{\sqrt m},\qquad
 h=\ln\Bigl(2+\frac{|I|}{1+3^d}\Bigr),                         \tag{2}
$$
and that $p_m\to\operatorname{erf}(a)$ along every sequence with
$m\to\infty$, $d/\sqrt m\to a\in[0,\infty)$ and $h=o(m)$. For odd
$q>0$ the value $x=qu+x_0$ runs over a complete system of residues
modulo $2^m$ when $u$ does. So (2) and the limit hold for the tracks
$(3^eu+c,e)$ and $(3^{e+d}u+c',e+d)$ with $u$ uniform modulo $2^m$,
where $I=c'-3^dc$.

**Labels.** Fix a finite set $F$ of positive integers and write
$\lambda=\lambda_F$ for the completed label, with values in the set
$\mathbb L_F$ of the sites of $F$ and the components. By
`tracks_label_densities` the law of $\lambda(x)$ for $x$ uniform on the
integers of $[1,X]$ tends in total variation to a probability
$\varpi_F$ on $\mathbb L_F$. For fixed $0<a<b$ the same holds for $x$
uniform on the integers of $[aX,bX)$, since the counts on $[1,bX)$ and
$[1,aX)$ are subtracted. The following facts are
`tracks_labels_and_marks` (1), `tracks_avoiding_finite_sets` (1) and
`tracks_labels_and_marks` (2) and (3).

* **(L0)** For $x\notin F$ one has $\lambda(Tx)=\lambda(x)$.
* **(L1)** If $x>2^s\max F$, the sites $x,Tx,\dots,T^sx$ avoid $F$.
* **(L2)** If two tracks agree at date $t$ and neither visits $F$
  before $t$, their starts have the same label.
* **(L3)** A bounded $f$ on the positive integers has $f(Tx)=f(x)$
  outside $F$ exactly when $f=\bar f\circ\lambda_F$ for a bounded
  $\bar f$ on $\mathbb L_F$.

**(L4)** For $F'\subseteq F$ there is a map
$\phi:\mathbb L_F\to\mathbb L_{F'}$ with
$\lambda_{F'}=\phi\circ\lambda_F$ and $\phi_*\varpi_F=\varpi_{F'}$.
Indeed, an orbit that misses $F$ misses $F'$, and $\phi$ is the
identity on components. An orbit whose first site in $F$ is $z$ has
not met $F'$ before, so its label for $F'$ is that of $z$; put
$\phi(z)=\lambda_{F'}(z)$. The second assertion follows by taking
limits of the laws.

**(L5)** Let $s_F=\sum_{\ell\in\mathbb L_F}\varpi_F(\ell)^2$. Then
$s_{[1,R]}\to0$ as $R\to\infty$. Indeed $s_F$ is at most the largest
mass of a site plus the total mass of the components. For $F=[1,R]$
an orbit that misses $F$ stays above $R$, so the site of its tilted
minimum in L14130 exceeds $R$. The mass of the components is thus at
most $\varpi((R,\infty))$ for the probability $\varpi$ of L14130, and
tends to zero. The largest mass of a site tends to zero by the
passage of the proof of L14552 named above.

## 2. Coalescing motions and the constant of a window

For $x\in\mathbb R^j$ let $(B_1,\dots,B_j)$ be *coalescing Brownian
motions from $x$*: standard Brownian motions with $B_i(0)=x_i$ that
move independently until two of them meet and move as one from then
on, also when they meet at time zero. The finite construction and the
following two properties are in the paragraph after
`def_staged_partition`. A subfamily of coalescing motions is a family
of coalescing motions from the corresponding points. Given the paths
up to a time $t$, the motions after $t$ are coalescing motions from
$B(t)$. Let $\Pi_s$ be the partition of the indices into *clusters* at
time $s$, the sets of indices whose motions have met by time $s$.
Almost surely $B_i(s)=B_k(s)$ exactly when $i$ and $k$ are in one
cluster at time $s$, for every fixed $s>0$.

Before they meet, $B_k-B_i$ is a Brownian motion of variance $2t$. By
the reflection principle
$$
 \Pr(i,k\text{ not in one cluster at time }s)
   =\operatorname{erf}\Bigl(\frac{|x_k-x_i|}{2\sqrt s}\Bigr),    \tag{3}
$$
and for $\rho>0$ and $t\ge1/2$ the density of $B_k(t)-B_i(t)$ on the
event that the two have not met is at most $(4\pi t)^{-1/2}$, so
$$
 \Pr\bigl(i,k\text{ not in one cluster at }t,\;
        |B_k(t)-B_i(t)|\le\rho\bigr)\le\rho.                     \tag{4}
$$
By (3), $\Pr(\Pi_{1-\delta}\ne\Pi_1)\to0$ as $\delta\to0$.

Write $W=\{z\in\mathbb R^j:z_1<\dots<z_j\}$,
$\Delta(z)=\prod_{i<k}(z_k-z_i)$ and $p=\binom j2$. For
$x\in\overline W$ put
$$
 \Phi(x)=\Pr_x(\Pi_1\text{ consists of single indices}).
$$
For $x\in W$ this is the probability that $j$ independent Brownian
motions from $x$ have no meeting by time $1$.

**Lemma 1 (reflection).** Let $G$ be a standard normal vector in
$\mathbb R^j$. For $x\in W$ and $s>0$ the probability that $j$
independent Brownian motions from $x$ have no meeting by time $s$ is
$\mathbb E\,\operatorname{sgn}\Delta(x+\sqrt s\,G)$. Hence $\Phi$ is
continuous on $\overline W$, zero on its boundary, and
$\Phi(ax)=\mathbb E\,\operatorname{sgn}\Delta(x+G/a)$ for $a>0$.

*Proof.* Let $B$ be the independent motions and $\tau$ the first time
two of them meet. On $\{\tau>s\}$ the point $B(s)$ is in $W$ and
$\operatorname{sgn}\Delta(B(s))=1$. On $\{\tau\le s\}$ let $\sigma$
exchange the least pair of indices, in lexicographic order, that meet
at $\tau$. It is determined by the path up to $\tau$, and it fixes
$B(\tau)$. By the strong Markov property and the symmetry of the
increments, given the path up to $\tau$ the processes $B(\tau+\cdot)$
and $\sigma B(\tau+\cdot)$ have the same law. Since
$\Delta(\sigma y)=-\Delta(y)$, the conditional mean of
$\operatorname{sgn}\Delta(B(s))$ is zero on $\{\tau\le s\}$. This gives
the formula. The function
$x\mapsto\mathbb E\,\operatorname{sgn}\Delta(x+G)$ is continuous on
$\mathbb R^j$ by dominated convergence and changes sign when two
coordinates are exchanged, so it vanishes on the boundary of $W$,
where $\Phi$ vanishes too. The last formula is Brownian scaling: a
meeting by time $1$ from $ax$ is a meeting by time $a^{-2}$ from $x$.
$\square$

**Lemma 2 (the constant).** With $I_j$ and $c_j$ as in (1) of L14676,
for every $a>0$,
$$
 I_j\bigl(\Phi(a\,\cdot\,)\bigr)
     =c_j\Bigl(\frac{a^2}{1+a^2}\Bigr)^{p/2}.                    \tag{5}
$$

*Proof.* Let $Z,G$ be independent standard normal vectors and
$Y=Z+G/a$. By Lemma 1,
$$
 \prod_{i=0}^{j-1}i!\ \cdot I_j(\Phi(a\,\cdot\,))
   =\int_W\Delta(z)\prod_i\varphi(z_i)\,
        \mathbb E\,\operatorname{sgn}\Delta(z+G/a)\,dz
   =\frac{\mathbb E[\Delta(Z)\operatorname{sgn}\Delta(Y)]}{j!}.
$$
The second step holds because both $\Delta(z)$ and
$\mathbb E\,\operatorname{sgn}\Delta(z+G/a)$ change sign under a
transposition of the coordinates of $z$, so their product is symmetric
and the $j!$ images of $W$ cover $\mathbb R^j$ up to a null set. Put
$\kappa=a^2/(1+a^2)$. Given $Y$, the coordinates of $Z$ are independent
normal variables with means $\kappa Y_i$ and a common variance. The
product $\Delta(Z)$ is the determinant of the matrix $(Z_i^{k-1})$,
whose rows are then independent, so its conditional mean is the
determinant of the conditional means. The conditional mean of
$Z_i^{k-1}$ is a monic polynomial of degree $k-1$ in $\kappa Y_i$,
the same for every $i$, and column operations reduce the determinant
to $\Delta(\kappa Y)=\kappa^p\Delta(Y)$. Hence
$$
 \mathbb E\bigl[\Delta(Z)\operatorname{sgn}\Delta(Y)\bigr]
   =\kappa^p\,\mathbb E|\Delta(Y)|
   =\kappa^p(1+a^{-2})^{p/2}\,\mathbb E|\Delta(Z)|
   =\kappa^{p/2}\,\mathbb E|\Delta(Z)|,
$$
because $Y$ is $\sqrt{1+a^{-2}}$ times a standard normal vector and
$\Delta$ is homogeneous of degree $p$. Division by
$j!\prod_{i<j}i!$ gives (5), by the formula for $c_j$ in L14676 (b).
$\square$

## 3. One block of the count experiment

The count experiment `shifts_and_residues_experiment` with all shifts
$b_i$ equal to zero is the following. For integers $e_1,\dots,e_k\ge0$,
a length $l$ and $\phi\in[0,1)$, take $u$ uniform modulo $2^l$ and run
the *rows*
$$
 x_i=3^{e_i}u+\lfloor3^{e_i}\phi\rfloor\qquad(1\le i\le k)       \tag{6}
$$
as tracks $(x_i,e_i)$. Rows with equal $e_i$ are equal.

**Lemma 3.** Let $N\to\infty$ through the reals and let $l=l(N)$ be
integers with $\gamma l/N\to s\in(0,\infty)$. Let $e_i=e_i(N)\ge0$ be
integers with $2\sqrt{\gamma/N}\,e_i\to z_i\in\mathbb R$ and let
$\phi=\phi(N)\in[0,1)$ be arbitrary. At the times $\gamma v/N$,
$0\le v\le l$, put
$$
 X_i^N(\gamma v/N)=2\sqrt{\gamma/N}\,\bigl(e_i+J_v(x_i)-v/2\bigr),
$$
interpolate linearly and rescale time linearly to $[0,s]$. Let $\Pi^N$
be the partition of the indices in which $i,k$ are together when
$e_i+J_l(x_i)=e_k+J_l(x_k)$. Then $(X^N,\Pi^N)$ converges in law, in
the uniform topology on paths, to $(B,\Pi_s)$ for coalescing Brownian
motions $B$ from $z$ on $[0,s]$.

*Proof.* *The rows without intercepts.* Let $x_i^0=3^{e_i}u$ and let
$X^{0,N}$ be the paths formed from them. With
$r_0=\lceil N^{2/3}\rceil$ the residue $u'=3^{-r_0}u$ modulo $2^l$ is
uniform, and $x_i^0\equiv3^{r_0+e_i}u'$ modulo $2^l$. By (1) the counts
$J_v$, $v\le l$, depend on the residue modulo $2^l$ only. So
`tracks_coalescing_rows`, with one word, the rows $a_i=(1)$ and
$j_i=e_i$, gives that $X^{0,N}$ converges in law to coalescing
Brownian motions from $z$. All rows are in one group there, and
particles that meet at time zero move together.

*The intercepts.* Fix $i$ and put $I=\lfloor3^{e_i}\phi\rfloor$. If
$I=0$ the rows $x_i$ and $x_i^0$ are equal. Otherwise apply (2) to the
tracks $(x_i^0,e_i)$ and $(x_i,e_i)$, with $d=0$ and
$h\le1+e_i\ln3=O(\sqrt N)$, at the date $m'=\lceil N^{4/5}\rceil\le l$.
They agree at date $m'$ except with probability $O(N^{-3/20})$, and
from then on their counts are equal. By `eng_pair_chain` (iv) the
difference $D_v=J_v(x_i)-J_v(x_i^0)$ is a martingale with increments
in $\{-1,0,1\}$, so Doob's inequality gives
$\Pr(\max_{v\le m'}|D_v|\ge N^{9/20})\le m'N^{-9/10}=O(N^{-1/10})$.
Hence $\sup|X_i^N-X_i^{0,N}|\le2\sqrt\gamma\,N^{-1/20}$ except with
probability $O(N^{-1/10})$, and $X^N$ converges in law to the same
limit $B$. The bounds do not depend on $\phi$.

*The partition.* Pass to a subsequence on which the weak order of
the $e_i$ is fixed. There are only finitely many such orders, so it
suffices to obtain the same limit for each. When $e_i=e_k$ the rows
are equal and so are $z_i$ and $z_k$. Suppose $e_i<e_k$ and put
$d=e_k-e_i$. Since
$3^{e_k}\phi=3^d\lfloor3^{e_i}\phi\rfloor+3^d\{3^{e_i}\phi\}$,
$$
 x_k=3^dx_i+I_{ik},\qquad
 I_{ik}=\lfloor3^d\{3^{e_i}\phi\}\rfloor\in[0,3^d-1].            \tag{7}
$$
So $h\le\ln3$ in (2), and $d/\sqrt l\to(z_k-z_i)/(2\sqrt s)$. By the
limit in L14135, read on residues as in Section 1, the probability
that the tracks $(x_i,e_i)$ and $(x_k,e_k)$ agree at date $l$ tends to
$1-\operatorname{erf}((z_k-z_i)/(2\sqrt s))$. By (3) this is the
probability that $i,k$ are in one cluster of $\Pi_s$. Tracks that
agree at date $l$ have equal counts there, so
$$
 \liminf_N\Pr(i,k\text{ together in }\Pi^N)
    \ge\Pr(i,k\text{ in one cluster of }\Pi_s).                  \tag{8}
$$
The laws of $(X^N,\Pi^N)$ are tight. Let $(B,\Pi')$ be a limit in law
along a subsequence. The set of pairs $(x,\pi)$ for which every
pair of indices in the same block of $\pi$ has equal endpoints in
$x$ is closed. It has probability one for every $(X^N,\Pi^N)$,
so by the Portmanteau theorem it has probability one for $(B,\Pi')$.
Thus indices together in $\Pi'$ are together in $\Pi_s$ almost
surely. The partition coordinate has the discrete topology, so (8)
gives equality of these two probabilities for each pair. There are
only finitely many pairs.
Thus $\Pi'=\Pi_s$ almost surely, and the limit does not depend on the
subsequence. $\square$

## 4. Several blocks

Let $m\ge1$ and $\ell\ge1$ be fixed, let $n_1,\dots,n_m$ be positive
integers and $\mathbf d\in\mathbb Z^\ell$. The *block experiment* is
the following chain. Put $S^{(0)}=\mathbf d$. For $1\le q\le m$, given
$S^{(q-1)}$, put $e_i=S_i^{(q-1)}-\min_kS_k^{(q-1)}$, draw $u$
uniform modulo $2^{n_q}$ and $\phi$ uniform on $[0,1)$, independent of
each other and of the earlier blocks, run the rows (6) and put
$$
 S_i^{(q)}=S_i^{(q-1)}+J_{n_q}(x_i)-n_q/2 .
$$
Let $A_i=S_i^{(m)}-d_i$ and let $\Pi^{(q)}$ be the partition in which
$i,k$ are together when $S_i^{(q)}=S_k^{(q)}$. Rows that are together
after a block are equal in every later block. This is the experiment
of `lem_shifts_normal_counts` with $\mathbf b=\mathbf 0$: in the
notation there the exponents in block $q$ are
$d_i^{(q)}=S_i^{(q-1)}-S_1^{(q-1)}$, the update is
$d_i'=d_i+J_i-J_1$, and $A_i$ is the sum of the counts of row $i$ less
$\frac12\sum_qn_q$.

**Lemma 4.** Let $w\to\infty$ and suppose
$\gamma n_q/w\to s_q\in[0,\infty)$ for each $q$ and
$2\sqrt{\gamma/w}\,d_i\to x_i$, with the $x_i$ pairwise distinct. Put
$t_q=s_1+\dots+s_q$. Then
$\bigl(2\sqrt{\gamma/w}\,S^{(m)},\Pi^{(m)}\bigr)$ converges in law to
$(B(t_m),\Pi_{t_m})$ for coalescing Brownian motions $B$ from $x$.

*Proof.* By induction on $q$ the pair
$(2\sqrt{\gamma/w}\,S^{(q)},\Pi^{(q)})$ converges in law to
$(B(t_q),\Pi_{t_q})$. For $q=0$ this holds because the $d_i$ are
distinct for large $w$. Let $q\ge1$ and let $K_w(\sigma,\cdot)$ be the
law of $(2\sqrt{\gamma/w}\,S^{(q)},\Pi^{(q)})$ given
$S^{(q-1)}=\sigma$. Since a block subtracts the same $n_q/2$ from
all rows, coordinate differences remain integral. Consider vectors
$\sigma=\sigma(w)$ with integral coordinate differences,
$2\sqrt{\gamma/w}\,\sigma\to\zeta$ and with $\sigma_i=\sigma_k$
whenever $\zeta_i=\zeta_k$. Then $K_w(\sigma,\cdot)$ converges weakly
to the law $K(\zeta,\cdot)$ of $(B'(s_q),\Pi'_{s_q})$ for coalescing
motions $B'$ from $\zeta$. For $s_q>0$ this is Lemma 3 with $N=w$ and
$l=n_q$, after a common translation of the positions, applied for
each value of $\phi$ with its uniformity in $\phi$. For $s_q=0$ the
counts $J_{n_q}(x_i)-n_q/2$ have variance $n_q/4=o(w)$, by Section 1,
so the scaled positions move by $o(1)$ in probability. Equal rows
stay equal. For $\zeta_i\ne\zeta_k$ the difference of the two counts
is a martingale with increments of size at most one, by
`eng_pair_chain` (iv), so it changes by less than
$|\sigma_i-\sigma_k|$ except with probability $O(n_q/w)$, and the two
rows are not together after the block. This is the assertion for
$s_q=0$, where $K(\zeta,\cdot)$ is the point mass at $\zeta$ and the
partition by equal coordinates of $\zeta$.

By the induction hypothesis and the Skorokhod representation there
are copies of $S^{(q-1)}$ and $\Pi^{(q-1)}$ and a copy of
$(B(t_{q-1}),\Pi_{t_{q-1}})$ on one probability space such that
$2\sqrt{\gamma/w}\,S^{(q-1)}\to B(t_{q-1})$ almost surely and
$\Pi^{(q-1)}=\Pi_{t_{q-1}}$ for all large $w$ almost surely. Almost
surely two coordinates of $B(t_{q-1})$ are equal exactly when their
indices are in one cluster, that is, for large $w$, exactly when the
two coordinates of $S^{(q-1)}$ are equal. So for every bounded
continuous $f$ the integrals $\int f\,dK_w(S^{(q-1)},\cdot)$ converge
almost surely to $\int f\,dK(B(t_{q-1}),\cdot)$. By bounded convergence
the mean of $f$ at step $q$ tends to
$\mathbb E\int f\,dK(B(t_{q-1}),\cdot)$. This is the mean of
$f(B(t_q),\Pi_{t_q})$, since the motions after $t_{q-1}$ are coalescing
motions from $B(t_{q-1})$. $\square$

## 5. Rows at separated exponents

Fix $F$, a compact interval $I_0\subset(0,\infty)$ of positive length
and $\ell\ge2$. For sets $\mathcal S_i\subseteq\mathbb L_F$ let
$f_i(x)$ be the indicator of $\lambda(x)\in\mathcal S_i$ and put
$\tilde f_i=f_i-\varpi_F(\mathcal S_i)$ for $x\ge1$. Give zero any
fixed label to define these functions on all nonnegative integers.
In the limits below a zero argument occurs only on discarded tails.
For real $w$,
$\mathbf d\in\mathbb Z^\ell$ with $d_1=0$ and $z$ uniform on $I_0$ let
$$
 \Xi_\ell(w,\mathbf d)=\mathbb E_z\prod_{i=1}^\ell
     \tilde f_i\bigl(\lfloor2^w3^{d_i}z\rfloor\bigr),\qquad
 D(\mathbf d)=\max_id_i-\min_id_i .
$$
This is the average $\Xi_\ell(w,\mathbf d,\mathbf 0)$ of
`shifts_and_residues_real`. The statement `lem_shifts_normal_counts`
says the following. Let $w\to\infty$ with
$D(\mathbf d)=o(w^{0.62})$ and fix a sufficiently small $\delta>0$.
There are even block lengths $n_1,\dots,n_m$, with $m$ fixed for this
$\delta$, such that $w_*=w-\gamma\sum_qn_q=\delta w+O_\delta(1)$ and,
for the block experiment of Section 4,
$$
 \Xi_\ell(w,\mathbf d)=\mathbb E\,\Xi_\ell\bigl(w_*+\theta A_1,
      (d_i+A_i-A_1)_i\bigr)+o(1).                               \tag{9}
$$
On a set of rows with $|d_i-d_k|/\sqrt w\to\infty$ for all distinct
$i,k$ in the set, the $A_i/\sqrt w$ converge jointly to independent
centred normal variables of variance
$v_\delta=(1-\delta)/(4\gamma)$. If $\mathbf A/\sqrt w$ converges in
law to $\mathbf Z$ along a subsequence, each $A_i$ in (9) may be
replaced by $\lfloor Z_i\sqrt w\rfloor$ with error $o(1)$.

**Lemma 5.** For fixed sets $\mathcal S_1,\dots,\mathcal S_\ell$,
$$
 \lim_{M\to\infty}\ \limsup_{w\to\infty}\;
 \sup\bigl\{|\Xi_\ell(w,\mathbf d)|:\ |d_i-d_k|\ge M\sqrt w
   \ (i\ne k),\ D(\mathbf d)\le2w^{3/5}\bigr\}=0 .
$$

*Proof.* If not, there are $\epsilon>0$ and a sequence $w\to\infty$
with vectors $\mathbf d$ such that $|d_i-d_k|/\sqrt w\to\infty$ for
$i\ne k$, $D(\mathbf d)\le2w^{3/5}$ and
$|\Xi_\ell(w,\mathbf d)|\ge\epsilon$. Fix a small $\delta$. By the
statement above with all rows, and since $2^\theta=3$,
$$
 \Xi_\ell(w,\mathbf d)=\mathbb E_z\prod_{i=1}^\ell
   \mathbb E_{Z_i}\tilde f_i\bigl(\lfloor2^{w_*}
       3^{d_i+\lfloor Z_i\sqrt w\rfloor}z\rfloor\bigr)+o(1)
$$
with independent $Z_i$ of law $N(0,v_\delta)$. Every factor is at
most one in modulus. The first factor is the function of $z$
$$
 \int\psi_\delta(y)\,F_{w_*+\theta\lfloor y\sqrt w\rfloor}(z)\,dy
       -\varpi_F(\mathcal S_1),\qquad
 F_b(z)=\mathbf 1_{\{\lambda(\lfloor2^bz\rfloor)\in\mathcal S_1\}},
$$
where $\psi_\delta$ is the density of $N(0,v_\delta)$. Replacing
$\psi_\delta$ by the density of $N(0,1/(4\gamma))$ costs $O(\delta)$.
By `tracks_normal_averages`, with $N=w$, the height $w_*$ and the mark
$\mathbf 1_{\{\lambda\in\mathcal S_1\}}$, the root mean square on $I_0$
of the resulting function has an upper limit, as $w\to\infty$, that
tends to zero as $\delta\to0$. By the Cauchy-Schwarz inequality
$\limsup_w|\Xi_\ell(w,\mathbf d)|$ is at most a quantity that tends to
zero with $\delta$. The left side does not depend on $\delta$, so it
is zero, a contradiction. $\square$

For $\ell=2$ this is `lem_separated_scales` of the same file, and the
proof is the one given there.

## 6. The labels of several rows

For pairwise distinct reals $x_1,\dots,x_j$ let
$\operatorname{Col}_F(x)$ be the law of the vector
$(\ell_{c(i)})_{i\le j}$, where $c(i)$ is the cluster of $i$ in
$\Pi_1$ for coalescing Brownian motions from $x$ and the $\ell_c$ are
independent of law $\varpi_F$, one for each cluster.

**Proposition 6.** Fix $F$, $I_0$ as in Section 5 and $j\ge1$. Let
$w\to\infty$ through the reals and let $g_i=g_i(w)$ be integers with
$2\sqrt{\gamma/w}\,g_i\to x_i$, the $x_i$ pairwise distinct. For $z$
uniform on $I_0$ the law of
$\bigl(\lambda(\lfloor2^w3^{g_i}z\rfloor)\bigr)_{i\le j}$ tends to
$\operatorname{Col}_F(x)$ in total variation.

*Proof.* Both are laws on a countable set, and the limit is a
probability. So it suffices to prove convergence of the mass of each
point: for single labels $\mathcal S_i=\{\ell_i\}$, with $f_i$ the
indicator of $\{\lambda\in\mathcal S_i\}$ and
$\tilde f_i=f_i-\varpi_F(\mathcal S_i)$,
$$
 \mathbb E_z\prod_{i\le j}f_i(\lfloor2^w3^{g_i}z\rfloor)
   \longrightarrow\mathbb E\prod_{c\in\Pi_1}
      \varpi_F\Bigl(\bigcap_{i\in c}\mathcal S_i\Bigr).         \tag{10}
$$
For a bounded function $G$ on $\mathbb L_F$ write
$\varpi_F(G)=\int G\,d\varpi_F$, and regard $f_i,\tilde f_i$ as
functions of the label. Expanding
$f_i=\tilde f_i+\varpi_F(\mathcal S_i)$ on both sides of (10), it
suffices to prove for every set $K$ of indices that
$$
 \mathbb E_z\prod_{i\in K}\tilde f_i(\lfloor2^w3^{g_i}z\rfloor)
   \longrightarrow\mathbb E\prod_{c\in\Pi_1|K}
      \varpi_F\Bigl(\prod_{i\in c}\tilde f_i\Bigr),             \tag{11}
$$
where $\Pi_1|K$ is the restriction of $\Pi_1$ to $K$. Indeed the right
side of (10) is the sum over $K$ of
$\prod_{i\notin K}\varpi_F(\mathcal S_i)$ times the right side of
(11), because on each cluster the product of the
$\tilde f_i+\varpi_F(\mathcal S_i)$ is expanded and integrated
separately.

For empty $K$ both sides of (11) are one. For $K=\{i\}$ the right side
is $\varpi_F(\tilde f_i)=0$, and the left side tends to zero: the
integer $\lfloor2^hz\rfloor$, $h=w+\theta g_i$, is uniform on the
integers of $2^hI_0$ up to an error $O(2^{-h})$ in total variation,
and the labels of these integers have the limit law $\varpi_F$ by
Section 1.

Let $|K|\ge2$ and let $i_0$ be its least element. With
$\tilde w=w+\theta g_{i_0}$ and $d_i=g_i-g_{i_0}$ the left side of
(11) is $\Xi_{|K|}(\tilde w,\mathbf d)$ of Section 5, and
$2\sqrt{\gamma/\tilde w}\,d_i\to x_i-x_{i_0}$. Fix a small $\delta$
and apply (9). Along a subsequence $\gamma n_q/\tilde w\to s_q$ for
every $q$, with $\sum_qs_q=1-\delta$. By Lemma 4 and the translation
by $x_{i_0}$, the pair
$(2\sqrt{\gamma/\tilde w}\,(d_i+A_i)_i+x_{i_0},\Pi^{(m)})$ converges
in law to $(B(1-\delta),\Pi_{1-\delta})$ for coalescing motions from
$(x_i)_{i\in K}$. These are the motions of the indices in $K$ among
coalescing motions from $x$, by consistency under deletion.

In the inner average of (9) the rows in one block $c$ of $\Pi^{(m)}$
have the same exponent $d_c''=d_i+A_i-A_1$, hence are the same row.
With $w''=w_*+\theta A_1$ and $G_c=\prod_{i\in c}\tilde f_i$ the inner
average is
$$
 \mathbb E_z\prod_{c\in\Pi^{(m)}}G_c\bigl(\lfloor2^{w''}3^{d_c''}z
     \rfloor\bigr),\qquad G_c=\tilde G_c+\varpi_F(G_c).
$$
Each $\tilde G_c$ is a combination, with at most $2^{|c|}$
coefficients of modulus at most one, of functions
$\mathbf 1_{\{\lambda\in\mathcal S\}}-\varpi_F(\mathcal S)$ for the
sets $\mathcal S=\bigcap_{i\in J}\mathcal S_i$, $J\subseteq c$. Expand
the product over $c$. The term without any $\tilde G_c$ is
$\prod_c\varpi_F(G_c)$. A term with exactly one factor $\tilde G_c$
is an average of one centred row at a height of at least
$\delta\tilde w/2$, on the event that all $|A_i|\le\tilde w^{11/20}$;
it tends to zero uniformly, as for $|K|=1$. A term with two or more
factors $\tilde G_c$ is a combination of averages $\Xi_{\ell'}$ with
$\ell'\ge2$ rows at pairwise distinct exponents $d_c''$, at a height
$h''=w''+\theta d''_{c_0}$ for the first of these rows. For $M>0$ let
$E_M$ be the event that all $|A_i|\le\tilde w^{11/20}$ and that the
exponents of distinct blocks of $\Pi^{(m)}$ differ by at least
$M\sqrt{2\delta\tilde w}$. On $E_M$, for large $\tilde w$, one has
$h''\le2\delta\tilde w$ and $D\le2(h'')^{3/5}$, so by Lemma 5 these
terms are at most $C\rho(M)+o(1)$, where $C$ depends on $j$ only,
$\rho(M)$ is the upper limit in Lemma 5 for the finitely many sets
$\mathcal S$, and $\rho(M)\to0$ as $M\to\infty$. Every term is at
most a constant in modulus, and by Lemma 4 and (4)
$$
 \limsup_{\tilde w\to\infty}\Pr(E_M^c)
   \le\binom j2\cdot2M\sqrt{2\gamma\delta}.
$$
Together with the convergence of $\Pi^{(m)}$ to $\Pi_{1-\delta}$,
$$
 \limsup_{\tilde w\to\infty}\Bigl|\Xi_{|K|}(\tilde w,\mathbf d)
   -\mathbb E\prod_{c\in\Pi_{1-\delta}|K}\varpi_F(G_c)\Bigr|
   \le C\rho(M)+C'M\sqrt\delta .
$$
This holds along a further subsequence of any subsequence, hence
along the whole sequence. Let $\delta\to0$ with $M$ fixed. The first
term on the left does not depend on $\delta$, and
$\Pr(\Pi_{1-\delta}\ne\Pi_1)\to0$. Then let $M\to\infty$. This is
(11). $\square$

## 7. A window of integers

**Theorem 7 (clause (b)).** Let $A>0$, $j\ge1$ and a finite set $F$
be fixed. Let $L\to\infty$ through the integers, $W=\log_2L$, and let
$y_0$ be integers with $0\le y_0\le L$. Let $g_1=0\le g_i$ be integers
with $2\sqrt{\gamma/W}\,g_i\to x_i$, the $x_i$ pairwise distinct, and
let $I_i$ be integers with $I_1=0$ and $|I_i|\le3^{g_i}W^A$. Suppose
every $Y_i=3^{g_i}y+I_i$ is positive for $y_0\le y<y_0+L$. For $y$
uniform on the integers of $[y_0,y_0+L)$ let $\rho$ be the partition of
the indices into permanent classes of the tracks $(Y_i,g_i)$ and
$\lambda_i=\lambda_F(Y_i)$. Then the law of
$(\rho,\lambda_1,\dots,\lambda_j)$ tends in total variation to the law
of $(\Pi_1,(\ell_{c(i)})_i)$: coalescing Brownian motions from $x$,
their clusters at time $1$, and independent labels of law $\varpi_F$
on the clusters.

*Proof.* It suffices to prove the theorem for $F=[1,R]$ with $R$
large, in the following form: the total variation distance between
the two laws is at most $2\binom j2s_F+o(1)$. Indeed, for a given
$F'$ and $R\ge\max F'$ apply the map $\phi$ of (L4) to the labels on
both sides. This does not increase the distance, it gives the two
laws of the theorem for $F'$, which do not depend on $R$, and
$s_{[1,R]}\to0$ by (L5). So let $F=[1,R]$.

*Step 1: proxies.* Let $U$ be uniform on $[0,1)$, independent of $y$,
and $Y_i'=\lfloor3^{g_i}(y+U)\rfloor=3^{g_i}y+\lfloor3^{g_i}U\rfloor$.
The tracks $(Y_i',g_i)$ and $(Y_i,g_i)$ have $d=0$ and an intercept of
modulus at most $3^{g_i}(W^A+1)$, so $h=O(\sqrt W)$ in (2). Take
$m=\lfloor W/4\rfloor$. The residue of $y$ modulo $2^m$ is uniform up
to $O(2^m/L)$ in total variation, so by Section 1 the two tracks agree
at date $m$ except with probability $O(W^{-1/4})$. Discard the $y$
below $R\,2^{m+2}+2W^A$, a proportion $o(1)$. For the others
$Y_i,Y_i'\ge y/2>2^mR$, so neither track visits $F$ before $m$, by
(L1). When the two tracks agree at date $m$ they have the same label,
by (L2). So the vectors $(\lambda(Y_i))_i$ and $(\lambda(Y_i'))_i$ are
equal except with probability $o(1)$.

*Step 2: the labels.* The point $y+U$ is uniform on the real interval
$[y_0,y_0+L)$. Fix an integer $K\ge2$. The sets
$2^k[1+q/K,1+(q+1)/K)$, for integers $k$ and $0\le q<K$, tile
$(0,\infty)$. Keep those that lie in $[y_0,y_0+L)$ and have
$2^k\ge L/K^2$. The rest of $[y_0,y_0+L)$ has length at most $4L/K$: one
tile at each end, of length at most $L/K$ and $2L/K$, and the part
below $2L/K^2$. There are at most $K(2\log_2K+2)$ tiles kept. On a
kept tile $y+U=2^k\zeta$ with $\zeta$ uniform on
$[1+q/K,1+(q+1)/K)$, and $Y_i'=\lfloor2^k3^{g_i}\zeta\rfloor$, with
$|k-W|\le2\log_2K+1$. For each of the finitely many pairs $(q,k-\lfloor
W\rfloor)$ Proposition 6 applies with $w=k$. Summing over the tiles
and letting $K\to\infty$, the law of $(\lambda(Y_i'))_i$ tends to
$\operatorname{Col}_F(x)$ in total variation. By Step 1 so does the
law of $(\lambda_i)_i$.

*Step 3: pairs.* Order the indices so that $g_i\le g_k$ for $i<k$. For
$i<k$ let $\tau_{ik}$ be the first date at which the tracks
$(Y_i,g_i)$ and $(Y_k,g_k)$ agree. Put $d=g_k-g_i$ and
$I_{ik}=I_k-3^dI_i$, so $Y_k=3^dY_i+I_{ik}$, with
$|I_{ik}|\le2\cdot3^{g_k}W^A$ and $d\sqrt{\gamma/W}\to(x_k-x_i)/2>0$.
The start $Y_i$ runs over the integers of one class modulo $3^{g_i}$
in $[X_0,X_1)$, $X_0=3^{g_i}y_0+I_i$, $X_1=3^{g_i}(y_0+L)+I_i$, and
$g_i=O(\sqrt W)$. Let $L_{ik}$ be the constant $L$ of L14401 for
$(d,I_{ik})$. By L14401 on fair digits and the limit in L14135, both
at the date $m=\lfloor\log_2X_1\rfloor$,
$$
 \operatorname{erf}(L_{ik}/\sqrt m)\,(1+o(1))=p_m(d,I_{ik})
   \longrightarrow\operatorname{erf}(a),\qquad
 a=\lim d/\sqrt m=\frac{x_k-x_i}{2\sqrt\gamma}>0 ,
$$
so $L_{ik}/\sqrt m\to a$. By L14401 on the integers up to $X_1$ in
the class, and up to $X_0$ when $y_0>L/W$, the probability of
$\tau_{ik}=\infty$ tends to $\operatorname{erf}((x_k-x_i)/2)$ on each
of these samples, with the same limit, hence on their difference.
When $y_0\le L/W$ the starts below $X_0$ are a proportion $o(1)$. By
(3),
$$
 \Pr(\tau_{ik}<\infty)\longrightarrow
     \Pr(i,k\text{ in one cluster of }\Pi_1),\qquad
 \Pr(\tau_{ik}<\infty,\ \lambda_i\ne\lambda_k)\longrightarrow0, \tag{12}
$$
the second by the last sentence of the statement of L14401.

*Step 4: the partition.* Under $\operatorname{Col}_F(x)$ two indices
have equal labels with probability
$\Pr(\text{one cluster})+\Pr(\text{two clusters})\,s_F$. By Step 2
and (12),
$$
 \Pr(\lambda_i=\lambda_k,\ \tau_{ik}=\infty)
  =\Pr(\lambda_i=\lambda_k)-\Pr(\tau_{ik}<\infty)
     +\Pr(\tau_{ik}<\infty,\ \lambda_i\ne\lambda_k)\le s_F+o(1).
$$
Let $\rho^\lambda$ be the partition of the indices by equal labels.
Then $\Pr(\rho\ne\rho^\lambda)\le\binom j2s_F+o(1)$. The law of
$(\rho^\lambda,\lambda)$ is the image of the law of $\lambda$, which
tends to $\operatorname{Col}_F(x)$. Under the limit law the partition
by equal labels is $\Pi_1$ except with probability at most
$\binom j2s_F$. So the law of $(\rho,\lambda)$ is within
$2\binom j2s_F+o(1)$ of the law of $(\Pi_1,(\ell_{c(i)})_i)$.
$\square$

## 8. The fair prefix: clause (a)

Fix $\eta=1/10$ and $\eta'=1/10$, put $T=\lfloor\eta B\rfloor$ and
$A=p/2+1$. Write $n=r+2^Th$ with $0\le r<2^T$. Each residue $r$ has
probability $2^{-T}(1+O(2^T/X))$, and given $r$ the quotient $h$ is
uniform on $M_r$ consecutive integers, $|M_r-X/2^T|\le1$. Let $\pi_T$
be the partition of L14676 at date $T$, read on $r$. Maps in one
block of $\pi_T$ are in one permanent class, so on $\{\pi_\infty=Q\}$
either $\pi_T=Q$ or $\pi_T$ has at least $j+1$ blocks. By L14676 (b),
applied to each of the finitely many partitions with at least $j+1$
blocks,
$$
 \Pr(\pi_T\text{ has at least }j+1\text{ blocks})
     =O\bigl(T^{-(p+j)/2}\bigr)=O\bigl(B^{-(p+j)/2}\bigr).      \tag{13}
$$

**Restart.** Let $r\ge1$ be a residue with $\pi_T(r)=Q$ and all
$\alpha(r)>0$. For a block $P$ of $Q$ and $\alpha\in P$ put
$e_P=a+J_T(\alpha(r))$ and $c_P=T^T\alpha(r)$; these do not depend on
$\alpha\in P$. By (1), $T^T\alpha(n)=c_P+3^{e_P}h$. Number the blocks
so that $e_1\le\dots\le e_j$, and put
$$
 g_i=e_i-e_1,\qquad y=c_1+3^{e_1}h,\qquad
 Y_i=c_i+3^{e_i}h=3^{g_i}y+I_i,\qquad I_i=c_i-3^{g_i}c_1 .
$$
The state of a map of block $i$ at date $T+t$ is the state of the
track $(Y_i,g_i)$ at date $t$, with $e_1$ added to the count. So the
permanent classes of the blocks are those of the tracks $(Y_i,g_i)$;
let $\rho(n)$ be this partition of the blocks. Given $r$, the site $y$
is uniform on the class of $c_1$ modulo $3^{e_1}$ in an interval of
$3^{e_1}M_r$ consecutive integers that begins at $c_1\ge1$.

**Good residues.** For $\epsilon>0$ and $K>0$ call $r$ *good* if, in
addition,

* $\epsilon\sqrt T\le e_{i+1}-e_i\le K\sqrt T$ for $1\le i<j$;
* $|e_1-T/2|\le T^{3/5}$;
* $|I|\le(1+3^d)B^{2A}$ for the pair state $(d,I)$ at date $T$ of
  every two maps of $S$, in the sense of `def_pair_chain`.

For two maps in the blocks $1$ and $i$ the pair state at date $T$ is
$(d,I)=(g_i,I_i)$, so $|I_i|\le2\cdot3^{g_i}B^{2A}$ for good $r$. The
residues with $\pi_T=Q$ that are not good have small mass, as follows.
Let $\chi$ be continuous on $\overline W$ with $0\le\chi\le1$, equal
to one where all gaps $z_{i+1}-z_i$ lie in $[4\epsilon,K]$ and zero
unless all lie in $[2\epsilon,2K]$. The gaps of $Y^Q(T)/\sqrt T$ are
$2(e_{i+1}-e_i)/\sqrt T$. By L14676 (b),
$$
 \limsup_{B\to\infty}T^{p/2}\Pr(\pi_T=Q,\text{ first condition fails})
   \le\Lambda(Q)\,I_j(1-\chi)=:\Lambda(Q)\,\omega(\epsilon,K),  \tag{14}
$$
and $\omega(\epsilon,K)\to0$ as $\epsilon\to0$ and $K\to\infty$, by
dominated convergence in (1) of L14676. The count $J_T(\alpha(r))$ is
binomial with $T$ fair trials, by Section 1, so the second condition
fails with probability at most $2|S|\exp(-T^{1/5}/2)$ for large $T$.
By `eng_pair_chain` (v) the mean of $\Gamma=\sqrt{|I|/(1+3^d)}$ at
date $T$ is at most $\Gamma_0+1/(1-\kappa_0)$ for each pair of maps,
so by Markov's inequality the third condition fails with probability
$O(B^{-A})=o(B^{-p/2})$. The residues $r$ with $r=0$ or some
$\alpha(r)\le0$ are bounded in number.

**The law given a good residue.** For points $x$ with distinct
coordinates let $H(x)$ be the law of $(\Pi_1,(\ell_{c(i)})_i)$ of
Theorem 7. Let $\mathcal G$ be the set of pairs $(G,g)$ of a function
$G$ of a partition of the blocks and of $j$ labels and a function $g$
of $j$ labels, both of modulus at most one, such that the mean of $G$
under $H(x)$ is $\Phi(x)\int g\,d\varpi_F^{\otimes j}$ for every such
$x$. For a residue $r$ as in the restart put
$$
 x_i(r)=2\sqrt{\gamma/W_r}\,g_i,\qquad W_r=\log_2(3^{e_1}M_r).
$$

*Claim.* As $X\to\infty$, uniformly over the good residues $r$ and
over $(G,g)\in\mathcal G$,
$$
 \mathbb E\bigl[G(\rho(n),(\lambda(\alpha_P(n)))_P)\bigm|r\bigr]
   =\Phi(x(r))\int g\,d\varpi_F^{\otimes j}+o(1).
$$
The $o(1)$ depends on $S,Q,F,\epsilon,K$ only.

*Proof of the claim.* If the claim fails there are
$\epsilon_0>0$, a sequence $X\to\infty$, good residues $r=r(X)$ and
pairs in $\mathcal G$ for which the two sides differ by at least
$\epsilon_0$. For good $r$ one has
$W_r=\theta T/2+(1-\eta)B+O(T^{3/5})$, so $W_r/B\to1-\gamma\eta$, and
the gaps of $x(r)$ lie in a compact subset of $(0,\infty)$. Pass to a
subsequence along which $x(r)$ converges to a point $x$ with distinct
coordinates. Then $\Phi(x(r))\to\Phi(x)$ by Lemma 1. So it suffices to
show that the law of $(\rho,\lambda)$ given $r$ tends to $H(x)$ in
total variation: the mean of $G$ then tends to
$\Phi(x)\int g\,d\varpi_F^{\otimes j}$ uniformly over $\mathcal G$.

Discard the $h$ among the first $\lceil M_r/B\rceil$, a proportion
$o(1)$. The remaining $n$ exceed $X/(2B)$, so by (L1) no map of $S$
visits $F$ before date $T$, and by (L0)
$\lambda(\alpha_P(n))=\lambda(Y_i)$ for the block $P$ numbered $i$.
The remaining $y$ are the integers of the class of $c_1$ modulo
$q=3^{e_1}$ in an interval $[c',c'+L')$ with
$L'=q(M_r-\lceil M_r/B\rceil)$ and $c'=c_1+q\lceil M_r/B\rceil$. By
induction on $t$ one has $T^tx\le3^{J_t(x)}(x2^{-t}+1)$ for $x\ge1$,
so $c_1\le Cq$ with $C$ depending on $S$ only, and
$qM_r/B\le c'\le L'$ for large $X$. On this interval
$Y_i\ge3^{g_i}(y-2B^{2A})>0$ for every integer $y$.

Let $N'=\log_2L'$ and $p_0=\lceil(\log_2q)/\gamma+\eta'N'\rceil$. Here
$(\log_2q)/N'\to\beta_0=\theta\eta/(2(1-\gamma\eta))<1$, the slopes
$3^{g_i}$ have logarithms $O(\sqrt B)=o(N')$, and the forms $Y_i$ are
positive on the interval. By L14125 with the modulus $q$, any
$\beta\in(\beta_0,1)$ and the date $p_0$, the joint law of the counts
and sites $(J_{p_0}(Y_i),T^{p_0}Y_i)_i$ for $y$ uniform on the class is
within $o(1)$ of that law for $y$ uniform on all integers of
$[c',c'+L')$. Its estimates are uniform for a given bound on the
slopes. Now $p_0/N'\to\beta_0/\gamma+\eta'<1/2$ for $\eta=\eta'=1/10$,
since $\beta_0/\gamma<2/5$, while $Y_i\ge y/2\ge2^{N'}/(2B)$. So by
(L1) no track visits $F$ before date $p_0$, for every $y$ of the
interval. Then the partition into permanent classes of the tracks
$(Y_i,g_i)$ is a function of the counts and sites at date $p_0$:
tracks that agree by $p_0$ agree at $p_0$, and later agreement
depends on the states at $p_0$. So are the labels $\lambda(Y_i)$, by
(L0). Hence the law of
$(\rho,(\lambda(Y_i))_i)$ on the class is within $o(1)$ of the law on
all integers of the interval.

On all integers of $[c',c'+L')$ Theorem 7 applies with $L=L'$,
$y_0=c'$, $W=N'$ and the exponent $2A+1$: one has $W_r-N'\to0$,
$|I_i|\le2\cdot3^{g_i}B^{2A}\le3^{g_i}W^{2A+1}$ for large $B$, and
$2\sqrt{\gamma/N'}\,g_i\to x_i$. So the law tends to $H(x)$. This
proves the claim. $\square$

**Assembly.** Let $\mathcal A=\prod_PA_P$ and let $E_{\mathcal A}$
be the event that $\pi_\infty=Q$ and $\lambda(\alpha_P(n))\in A_P$
for every block $P$. On $\{\pi_T=Q\}$ the event $\pi_\infty=Q$ is
that $\rho$ consists of single blocks. By (13),
$$
 \Pr(E_{\mathcal A})=\sum_{r:\ \pi_T(r)=Q}\Pr(n\equiv r)\,
    \Pr\bigl(\rho\text{ single},\ \lambda\in\mathcal A\mid r\bigr)
    +O\bigl(B^{-(p+j)/2}\bigr).
$$
Under $H(x)$ the labels of single blocks are independent of law
$\varpi_F$, so the indicator of $\{\rho\text{ single},
\lambda\in\mathcal A\}$ with $g=\mathbf 1_{\mathcal A}$ is in
$\mathcal G$. For good $r$ the claim gives
$\Pr(\rho\text{ single},\lambda\in\mathcal A\mid r)
=\Phi(x(r))\prod_P\varpi_F(A_P)+o(1)$, uniformly in $r$ and
$\mathcal A$. The other residues contribute at most their mass. By
L14676 (b) with $F=1$ the total mass of $\{\pi_T=Q\}$ is
$O(T^{-p/2})$. With the bounds for the residues that are not good,
$$
 \Bigl|T^{p/2}\Pr(E_{\mathcal A})
   -\prod_P\varpi_F(A_P)\ T^{p/2}\,\mathbb E_{\rm fair}\bigl[
     \mathbf 1_{\{\pi_T=Q\}}\Phi(x(r))\bigr]\Bigr|
   \le C\Lambda(Q)\,\omega(\epsilon,K)+o(1),                    \tag{15}
$$
where $x(r)$ is defined by the same formula for every residue with
$\pi_T=Q$, $r\ge1$, and all $\alpha(r)>0$. Define $x(r)$ arbitrarily
on the remaining exceptional residues with $\pi_T=Q$. They have
total mass $O(2^{-T})$. The error is uniform in $\mathcal A$.
The function $\Phi$ is invariant under a common translation of the
points, and $x_i(r)-x_1(r)=a_r(z_i-z_1)$ with $z=Y^Q(T)/\sqrt T$ and
$a_r=\sqrt{\gamma T/W_r}$. On good residues $a_r\to a$ uniformly,
where
$$
 a^2=\frac{\gamma\eta}{1-\gamma\eta},\qquad
 \frac{a^2}{1+a^2}=\gamma\eta ,
$$
and the points $z-z_1$ stay in a compact set, on which $\Phi$ is
uniformly continuous by Lemma 1. So $\Phi(x(r))$ may be replaced by
$\Phi(az)$ in (15), at the cost of $o(1)$ on good residues and of the
mass of the others. By L14676 (b) for the bounded continuous function
$\Phi(a\,\cdot\,)$, and by Lemma 2,
$$
 T^{p/2}\,\mathbb E_{\rm fair}\bigl[\mathbf 1_{\{\pi_T=Q\}}
     \Phi(aY^Q(T)/\sqrt T)\bigr]\longrightarrow
 \Lambda(Q)\,I_j(\Phi(a\,\cdot\,))=c_j\Lambda(Q)(\gamma\eta)^{p/2}.
$$
Since $T^{p/2}=(\eta B)^{p/2}(1+o(1))$,
$$
 \limsup_{B\to\infty}\ \sup_{\mathcal A}\Bigl|B^{p/2}
   \Pr(E_{\mathcal A})-c_j\Lambda(Q)\gamma^{p/2}
   \prod_P\varpi_F(A_P)\Bigr|\le C'\Lambda(Q)\,\omega(\epsilon,K).
$$
The left side does not depend on $\epsilon$ and $K$. Let
$\epsilon\to0$ and $K\to\infty$. This is the first assertion of
clause (a). The order of the limits is: $X\to\infty$ with
$\eta,\eta',\epsilon,K$ fixed; inside Theorem 7, $W\to\infty$, then
$\delta\to0$, then $M\to\infty$ in Proposition 6, then the tiling
parameter and $R$ to infinity; last $\epsilon\to0$ and $K\to\infty$.

**Equal labels in a block.** For $n>X/B^{p+1}$ no map of $S$ visits
$F$ before date $T$, by (L1), so by (L2) all maps of a block of
$\pi_T$ have the same label. The event $\pi_\infty=Q$ lies in
$\{\pi_T=Q\}$ up to the event of (13). So on $\{\pi_\infty=Q\}$ the
maps of a block have one label except on an event of probability
$O(B^{-p-1})+O(B^{-(p+j)/2})=o(B^{-p/2})$, and the choice of
$\alpha_P$ in the block does not matter.

## 9. Marks: clause (c)

Let $f$ be a mark and $F$ a finite set containing its exceptional
sites, so $f=\bar f\circ\lambda_F$ on the positive integers by (L3),
and let $\nu$ be the image of $\varpi_F$ under $\bar f$. Let $\Psi$ be
bounded on $\mathbb R^S$ and zero at every vector with fewer than $j$
distinct coordinates. Discard the $n\le X/B^{p+1}$ and the event of
(13). For the remaining $n$ the labels are constant on the blocks of
$\pi_T$, which has at most $j$ blocks, so $\Psi$ of the values of $f$
is zero unless $\pi_T$ has exactly $j$ blocks. Let $Q$ have $j$
blocks. On $\{\pi_T=Q\}$ the vector of values is constant on the
blocks, and $\Psi$ of it is a bounded function $\tilde\Psi$ of the
labels of the $j$ blocks that vanishes unless these labels are
pairwise distinct. Under the law $H(x)$ of Section 8 labels in one
cluster are equal, so the mean of $\tilde\Psi$ under $H(x)$ is
$\Phi(x)$ times its mean under independent labels of law $\varpi_F$,
which is $\mathbb E\,\Psi(V_Q)$. So $\tilde\Psi/\sup|\Psi|$, as a
function of the labels alone, is in $\mathcal G$ with $g$ equal to
itself. By the claim of Section 8 the mean of $\tilde\Psi$ given a
good residue $r$ is $\Phi(x(r))\,\mathbb E\,\Psi(V_Q)+o(1)$, and the
assembly of Section 8 with this function in place of the indicator
gives
$$
 B^{p/2}\,\mathbb E\bigl[\mathbf 1_{\{\pi_T=Q\}}
    \Psi\bigl((f(\alpha(n)))_\alpha\bigr)\bigr]\longrightarrow
 c_j\Lambda(Q)\gamma^{p/2}\,\mathbb E\,\Psi(V_Q).
$$
Summing over the partitions $Q$ with $j$ blocks gives the first
formula of clause (c).

Let $|S|=j$ and $\Psi(v)=\prod_{\alpha<\beta}(v_\alpha-v_\beta)^2$
for some order of $S$, bounded on the bounded range of $f$. It
vanishes when two coordinates are equal, and only the partition into
single maps has $j$ blocks. Its constant is the constant $L$ of
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
for $S$, by L14676 (c). For independent $V_1,\dots,V_j$ of law $\nu$,
expanding the two determinants in
$\Delta(V)^2=\det(V_i^{k-1})^2$ and using independence,
$$
 \mathbb E\,\Delta(V)^2=\sum_{\sigma,\tau}\operatorname{sgn}(\sigma\tau)
    \prod_im_{\sigma(i)+\tau(i)-2}=j!\,\det(m_{a+b})_{0\le a,b<j},
$$
with $m_k$ the $k$-th moment of $\nu$. This is the second formula.
$\square$
