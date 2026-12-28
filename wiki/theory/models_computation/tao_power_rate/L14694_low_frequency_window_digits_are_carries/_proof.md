---
name: theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_proof
desc: |
  Telescoping turns the window digits into the balanced residues
  of one unit times powers of four. A size bound identifies them
  with its carries, and every unit is realized by a frequency.
  The paper's low-frequency argument then uses carries alone.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
created: 2026-12-24T10:37:05Z
updated: 2026-12-24T10:37:05Z
---

# theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]].
Sections 1 to 4 are elementary. Section 5 uses the proofs of
`prop_low_frequency_mass` and `lem_occupied_cells` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`. For odd $m$
every residue class modulo $m$ has exactly one representative $x$
with $|x|<m/2$, and $|x|\le(m-1)/2$. The bound $\theta<8/5$ is used
below. It is $3^5<2^8$.

## 1. The carries

Fix a 3-adic unit $u$ and write $S_p,c_p$. Modulo $3^p$,
$S_{p+1}\equiv u4^{p+1}\equiv4S_p$, so $c_p$ is an integer. For
$p\ge1$
$$
 |3^pc_p|\le|S_{p+1}|+4|S_p|<\tfrac12 3^{p+1}+2\cdot3^p
     =\tfrac72\,3^p ,
$$
so $|c_p|\le3$. For $p=0$, $c_0=S_1$, which is an integer
of absolute value less than $3/2$ congruent to $4u\not\equiv0$
modulo 3. So $c_0=\pm1$.

The recursion $S_{p+1}=4S_p+3^pc_p$ with $S_0=0$ gives
$$
 S_L=\sum_{i=0}^{L-1}4^{L-1-i}3^ic_i,\qquad
 4^{-L}S_L=\sum_{i=0}^{L-1}\frac{3^ic_i}{4^{i+1}}.             \tag{4}
$$
Since $S_L\equiv u4^L$ modulo $3^L$, the second sum is congruent to
$u$ modulo $3^L$. Letting $L\to\infty$ proves the expansion of $u$.
By (4) the list $c_0,\ldots,c_{L-1}$ determines $u$ modulo $3^L$.
Conversely $c_0,\ldots,c_{L-1}$ are formed from $S_1,\ldots,S_L$,
which depend only on $u$ modulo $3^L$. This proves (a).

## 2. Low frequencies

Let $r$ be an integer with $0<|r|<2^{n-1}$ and put $Q_p=2^nq_p$.
These are integers in $[-2^{n-1},2^{n-1})$ with $Q_0=r$ and
$3Q_{p+1}\equiv4Q_p$ modulo $2^n$. So $\delta_p(r)$ is an integer.

Now let $r$ be low, $j=\nu_3(r)$ and $r=3^jr'$.

**A size bound.** For $0\le p\le j$, $3^p\le|r|$ and
$4^p=(3^p)^{2/\theta}$. Hence
$$
 (4/3)^p|r|\le|r|^{2/\theta-1}|r|=|r|^{2/\theta}
   \le2^{\,n-(2/\theta)n^{4/5}} .                              \tag{5}
$$
Since $2/\theta>5/4$ and $n\ge1$, the right side is less than
$2^{n-1}$.

**The first digit.** For $p\le j$ the number $(4/3)^pr$ is an
integer, it is congruent to $r4^p3^{-p}$ modulo $2^n$, and by (5)
its absolute value is less than $2^{n-1}$. So
$$
 Q_p=(4/3)^pr\quad(0\le p\le j),\qquad Q_j=4^jr',\qquad
 |q_j|\le2^{-(2/\theta)n^{4/5}} .                              \tag{6}
$$
Thus $\delta_p(r)=0$ for $p<j$. If $\delta_j(r)=0$, then
$Q_{j+1}=\frac43Q_j=4^{j+1}r'/3$, which is not an integer since
$3\nmid r'$. So $\delta_j(r)\ne0$.

**Telescoping.** For $p\ge0$ put $A_p=4^pq_j-3^pq_{j+p}$. Then
$A_0=0$ and
$$
 A_{p+1}-4A_p=3^p(4q_{j+p}-3q_{j+p+1})=3^p\delta_{j+p}(r).     \tag{7}
$$
So every $A_p$ is an integer. Since
$2^nA_p=4^pQ_j-3^pQ_{j+p}\equiv4^{p}4^jr'$ modulo $3^p$, it follows that
$$
 A_p\equiv u4^p\pmod{3^p},\qquad u=2^{-n}4^jr'\in\mathbb Z_3^\times .
$$

**The size condition.** Let $L\ge1$ with $4^L|q_j|<1/2$ and let
$1\le p\le L$. Then
$$
 |A_p|\le4^p|q_j|+3^p|q_{j+p}|<\tfrac12+\tfrac12 3^p .
$$
The right side is an integer, so $|A_p|\le(3^p-1)/2$. Hence
$A_p=S_p(u)$ for $0\le p\le L$. For $0\le p<L$ the equations (1)
and (7) both read at $p$ and $p+1\le L$, and they give
$\delta_{j+p}(r)=c_p(u)$. The condition is needed at the end $p+1$
of each step: the evidence program finds frequencies for
which $4^{L}|q_j|<1/2$ but $\delta_{j+L}(r)\ne c_L(u)$.

By (6) the condition $4^L|q_j|<1/2$ holds if
$2L+1<(2/\theta)n^{4/5}$. If $1\le L\le n^{4/5}/10$, then
$n^{4/5}\ge10$ and
$2L+1\le n^{4/5}/5+1<\frac54n^{4/5}<(2/\theta)n^{4/5}$.

**The value of the first digit.** There is no low $r$ for $n\le3$.
Indeed the exponent $\theta n/2-n^{4/5}$ is less than
$\frac45n-n^{4/5}=n^{4/5}(\frac45n^{1/5}-1)$, which is at most zero
when $n\le(5/4)^5$, that is for $n\le3$. For $n\ge4$,
$n^{4/5}\ge4^{4/5}>12/5$, since $4^4\cdot5^5>12^5$. So
$(2/\theta)n^{4/5}>\frac54\cdot\frac{12}5=3$ and the case $L=1$ applies.
It gives $\delta_j(r)=c_0(u)=\pm1$. This completes (b).

## 3. Every unit occurs

Let $L,j,n,u,r'$ be as in (c). Since $u$, $2$ and $4$ are units
modulo 3 and $L\ge1$, $3\nmid r'$. So $r=3^jr'\ne0$ and
$\nu_3(r)=j$. Also
$$
 |r|<\tfrac12 3^{j+L}\le2^{\theta n/2-n^{4/5}},
$$
so $r$ is low. In particular $|r|<2^{n-1}$: the bound is less than
$2^{\frac45n-n^{4/5}}$, and $\frac45n-n^{4/5}\le n-1$ because
$n^{4/5}\ge1$. By (6), $Q_j=4^jr'$ and
$$
 4^L|q_j|=\frac{4^{j+L}|r'|}{2^n}<\frac{4^{j+L}3^L}{2\cdot2^n}
      \le\frac12 .
$$
Clause (b) applies with the unit $2^{-n}4^jr'$. It is congruent to
$u$ modulo $3^L$, so by (a) its first $L$ carries are those of $u$.
This proves (c).

## 4. The equivalence

All positions $p$ in the cells of (d) satisfy $0\le p<L$. The cells
depend only on $P$ and $L$.

**(i) implies (ii).** Let $n$ be even, $r$ low and
$L_0\le L\le n^{4/5}/10$. By (b), $\delta_{j+p}(r)=c_p(u)$ for all
$0\le p<L$ with one unit $u$. So (i) for $u$ and $L$ is the
assertion of (ii) for $r$ and $L$.

**(ii) implies (i).** Let $L\ge L_0$ and let $u$ be a 3-adic unit.
Since $\theta n/2-n^{4/5}\to\infty$, there is an even $n$ with
$L\le n^{4/5}/10$, $3^L\le2^{1+\theta n/2-n^{4/5}}$ and
$12^L\le2^n$. Clause (c) with $j=0$ gives a low $r$ with
$\nu_3(r)=0$ and $\delta_p(r)=c_p(u)$ for $0\le p<L$. Then (ii) for
$r$ and $L$ is the assertion of (i) for $u$ and $L$. This proves (d)
with the same $P,L_0,\kappa$.

## 5. The low-frequency estimate

**The estimate from CD(P).** The argument is the paper's proof of
`prop_low_frequency_mass`. The steps below list what it uses. The
range of frequencies there is $0<|r|/2^n\le2^{-\gamma n-n^{0.8}}$ with
$\gamma=1-\theta/2$. This is the set of low $r$. Its digits $c_p$
are the $\delta_p(r)$, and its index $j$ of the first nonzero digit
is $\nu_3(r)$ by (b).

1. *Scales.* The proof fixes $j$, takes as scales $L_1<\cdots<L_m$
   the powers of $10^5$ in $[n^{0.7},n^{0.8}/10]$, so $m$ is
   comparable to $\log n$, and fixes an integer $P$.
2. *Cells.* At each $L_i$ it draws one cell uniformly from the cells
   of (d) for $L=L_i$, shifted by $j$, and forms a random
   translation from the powers $(4/3)^p$ with $p$ in the cell or just after
   it. **Occupied cells** is quoted once, for the following fact:
   for each low $r$ with $\nu_3(r)=j$ and each $i$, the drawn cell
   contains a nonzero digit with probability at least $1/12000$.
3. *Fourier side.* A nonzero digit at $p$ forces
   $\max(|q_p|,|q_{p+1}|)\ge1/7$. So each scale contributes at least
   an absolute constant $c_0>0$ to the mean square of the mixed
   difference at frequency $r$. Parseval's identity bounds the mass
   of the group $j$ by $c_0^{-m}$ times the mean square of an
   $m$-fold mixed difference of $G$.
4. *Path side.* The pair estimate `eng_pair_lemma`, the binomial
   bounds of `lem_binomial_estimates` and conditioning on the
   successive intervals bound that mean square by
   $8^m\bigl((c_1\ell/\sqrt P)^m+O(\ell m\exp(-c_2n^{0.12}))\bigr)$
   with absolute $c_1,c_2>0$, for $n$ large at fixed $P$. This side
   uses the cells only through their length and position.
5. *Choice of $P$.* Take $P_0(c,\ell)\ge10^5$ so large that for
   $P\ge P_0$ the product $(8c_1\ell/(c_0\sqrt P))^m$ is
   $O(n^{-c-1})$. The other term is smaller than every power of
   $n$. There are at most $n$ values of $j$, and the sum over $j$
   is $O(n^{-c})$.

Suppose CD(P) holds for one $P\ge P_0(c,\ell)$, with threshold
$L_0$. For $n$ so large that $n^{0.7}\ge L_0$, every scale satisfies
$L_0\le L_i\le n^{4/5}/10$. By (d) the statement (ii) holds with
$\kappa=1/12000$, and this is the fact quoted in step 2. No other
step uses the digits of $r$ or the Subspace Theorem. For the
remaining finitely many $n$ the sum in (3) is at most one by
Parseval. This proves (3) from CD(P).

**CD(P) from the Subspace Theorem.** Assume the finite-place
rational Subspace Theorem and let $P\ge10^5$. Let $u$ be a 3-adic
unit and $L\ge1$. The integers $c_0(u),\ldots,c_{L-1}(u)$ have
absolute value at most three and $c_0(u)\ne0$. By (4)
$$
 \left|\sum_{i=0}^{L-1}4^{L-1-i}3^ic_i(u)\right|=|S_L(u)|
       <\tfrac12 3^L\le2\cdot3^L .
$$
These are the hypotheses of `lem_occupied_cells` with $j=0$. Its
proof shows that for $L\ge L_0(P)$ at least $P/12000$ of the at most
$P$ cells contain a nonzero digit. So the proportion is at least
$1/12000$, and CD(P) holds. The same proof is written out in Section
2 of the proof of
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121]].
It takes a sequence of counterexamples with $L\to\infty$ and
excludes it through finitely many subspaces, on which the theorem
gives no bound. So it yields no computable $L_0$. This proves (e).
