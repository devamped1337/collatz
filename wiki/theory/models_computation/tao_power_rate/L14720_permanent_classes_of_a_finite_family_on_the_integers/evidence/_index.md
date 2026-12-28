---
name: theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/evidence
desc: |
  Exact checks of the restart, of the intercepts of the count
  experiment, of the reflection and moment identities and of two
  controls. Seeded samples compare three permanent classes on
  integers with fair digits at the date (log_2 X)/gamma. The
  samples are far from the limit and prove nothing.
tags: []
sources: []
created: 2026-12-26T10:34:20Z
updated: 2026-12-26T10:34:20Z
---

# theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/evidence

[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_index|..]]

[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/evidence/main.py
~~~

Allow three minutes. With `--quick` the samples and the enumerations
are smaller and the run takes about half a minute. The program uses
the standard library only. The exact checks use integers and
fractions. The samples and one estimate of an integral use random
numbers from fixed seeds, so every run prints the same numbers.

**Exact checks.** Each is a finite step of the
[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_proof|proof]].

* The translation rule (1) of the proof, and that agreement of the
  starts $x$ and $3^dx+I$ at date $m$ depends on $x$ modulo $2^m$.
  The proof uses the second fact to apply L14135 to rows that are not
  consecutive integers. Tested on random arguments.
* The identity (7) for the intercepts of the rows
  $3^eu+\lfloor3^e\phi\rfloor$, on a grid of rational $\phi$, and the
  identity behind the proxies in Theorem 7.
* The restart of Section 8 for the family $x$, $x+1$, $x+3$, $3x+2$,
  $3x-1$ from every residue modulo $2^7$: the sites at that date are
  $c+3^Ph=3^gy+I$, and the restarted tracks have the partition of the
  family twelve steps later.
* For $v$, $3v+1$, $9v+4$ the middle map agrees with a neighbour at
  date one, so the partition into single maps and one of the two-block
  partitions never occur. This is a family with $\Lambda(Q)=0$ for the
  partition into single maps.
* For the shortcut map of $3x+5$ the paths keep the residue of
  $2^tT^tx\cdot3^{-J_t(x)}$ modulo $5$, and the starts $n,n+1,n+2$
  never agree, for $2000$ values of $n$ through date $300$. This is
  the control behind the sentence on $3x+5$ on the card.
* The reflection identity of Lemma 1 in its exact form for three
  simple random walks: the number of walks with no meeting equals the
  signed sum over all walks.
* The moment determinant in (3) of the card for a law on four points.
* A first entry into $[1,32]$ from above is at a site above $16$, and
  the first site in a subset is a function of the first site in
  $[1,32]$, as in (L4) of the proof.

**Checks of the constant.** Lemma 2 of the proof says that the mean
of $|\Delta(Z)|\Phi(aZ)$ over the mean of $|\Delta(Z)|$ is
$(a^2/(1+a^2))^{p/2}$. For two classes the program checks this by
quadrature at three values of $a$, to nine decimal places, and checks
$c_2=1/\sqrt\pi$. For three classes it estimates the mean of
$\Delta(Z)\operatorname{sgn}\Delta(aZ+G)$ from $200000$ seeded draws at
two values of $a$ and asks for agreement within $1/50$; the same draws
give the mean of $|\Delta(Z)|$, which is $3/\sqrt\pi$ when
$c_3=1/(4\sqrt\pi)$. The estimate for three classes uses the
reflection formula for $\Phi$ and so does not test that formula; the
exact check for random walks above does.

**Samples on integers.** For the families $n,n+1,n+2$ and
$n,3n+1,3n+2$ and $b=48,96,160$ the program draws $40000$ integers
$n$ in $[2^b,2^{b+1})$, follows every orbit exactly to the cycle
through $1$ and reads the partition into permanent classes there. It
draws as many fair words and reads the partition at the date nearest
$b/\gamma$ and at the date $b$. The checks ask that

* every sampled orbit reaches $1$;
* the number of samples with three permanent classes is between
  $17/20$ and $6/5$ of the number with three classes at the date
  $b/\gamma$;
* the number with three classes at the date $b$ is more than $17/10$
  of the number with three permanent classes;
* on the samples with three permanent classes, the number of pairs,
  and of triples, of classes whose site of first entry into $[1,64]$
  is at most $48$ is within four times the square root of the count
  expected for independent sites.

**What the samples do not show.** The theorem says that the ratio in
the second check tends to one and that the factor in the third check
tends to $\gamma^{-3/2}$, which exceeds ten. In the full run the
ratio lies between $1$ and $11/10$, and the factor is about two at
$b=48$ and about three at $b=160$. The scaled frequencies
$b^{3/2}\Pr$ still grow with $b$ on both sides, so the samples do not
show a limit, and the bounds in the checks were chosen after the first
runs. The check of the entry sites is coarse: it uses one event of
probability about one third, on between several hundred and a few
thousand samples. In the full run the six counts of triples are all
below the count expected for independent sites, by between two fifths
of its square root and about twice its square root, and the shortfall
is largest at $b=48$. The samples say nothing about four or more
classes, about clause (b) directly, or about any map other than
$3x+1$.
