---
name: theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/evidence
desc: |
  Exact integer checks of the growth bound, the congruence of
  repeated factors and clauses (a) and (b) on random signed
  rationals, on small rationals that follow long mechanical
  prefixes and on 3x-1 and 5x+1, with the two constants
  bracketed and controls that show which parts are sharp.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/evidence

[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index|..]]

[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/evidence/main.py
~~~

Allow up to about three minutes on a loaded machine. With `--quick`
the program uses 40 random orbits of each map in place of 400,
mechanical prefixes of lengths 24 and 48 only and a smaller follower
search, and takes a few seconds. It uses Python integers and
fractions and the repository's `tools` package, and needs no external
data.

A rational $r/q$ is followed through its numerators, which obey
$n\mapsto n/2$ and $n\mapsto(3n+q)/2$. Every inequality of the
claim is decided by comparing integer powers of 2 and 3. The program
checks:

* $1.7095<1/(\log_2 3-1)<1.7096$ and
  $0.7564<1/(\log_2 5-1)<0.7565$;
* the growth bound $2^t(|n_t|+q)\le3^t(|r|+q)$ at every date of
  seeded random orbits with signed numerators up to $2^{80}$ and
  twelve odd denominators up to 1001, computed for 160 steps;
* clause (a) at every start $s<20$ and shift $1\le v<20$ of those
  orbits, with $L$ the agreement length, cut off at the end of the
  computed prefix: $2^L$ divides $n_{s+v}-n_s$, and either the
  two numerators are equal and the word has period $v$ from $s$ on,
  or the inequality of (a) holds;
* clause (b) in the form the proof uses: at each length the first
  repeated factor starts its second copy at a position $s'$ that is
  at most the number of factors, and the inequality holds with $s'$
  in place of $p_w(m)$ unless the two numerators are equal;
* the same three for the map $3x-1$, on numerators $(3n-q)/2$, and
  for $5x+1$, on numerators $(5n+q)/2$ with the constants of the
  proof's Section 7: growth
  $2^t(3|n_t|+q)\le5^t(3|r|+q)$, and in (a) and (b) the inequality
  with $\log_2 5-1$ and $|r|+q/3$;
* growth, (a) and (b) for small followers of mechanical prefixes of
  lengths up to 160, at the slope $\log_3 2$ and six quadratic
  irrational slopes from $0.414...$ to $0.905...$, at intercepts
  $0$, $1/3$ and $5/7$, for floor and ceiling words. Here the orbit
  is computed 40 steps past the prefix and the starts and shifts in
  (a) are below 12. The followers are small combinations of a reduced
  basis of the lattice of pairs $(r,q)$ with $r\equiv qc\pmod{2^N}$,
  $c$ the residue of the prefix. They have small height for their
  prefix, though the search does not certify the least height. The
  program requires that the alternative of (a) occurs among them;
* that every computed mechanical prefix has at most $m+1$ factors
  of each length $m$, with floors of irrational numbers computed
  exactly;
* controls. $x=-1$ breaks the inequality of (a) at $L=3$, $s=0$,
  $v=1$, where the alternative holds, and the cycle of $3x-1$
  through 5 returns. At $x=2^{22}-1$ the first difference is exactly
  $2^{21}$ with $L=21$, so the exponent in the congruence cannot be
  raised. At $x=1/(2^{22}-1)$, with $L=21$, $s=0$ and $v=1$, the
  inequality holds with $|r|+q$ and fails with $|r|+1$, so the
  denominator is needed. On the odd stretch of $2^{30}-1$ the growth
  bound is an equality, so the base $3/2$ cannot be lowered.

Not checked: the infinite statements. Clause (c), the aperiodicity
of the words and the irrationality of the seeds of mechanical words
are limits that no finite run reaches; the proof derives them from
(b). The program also does not test whether the leading 1 of the
inequality is needed.
