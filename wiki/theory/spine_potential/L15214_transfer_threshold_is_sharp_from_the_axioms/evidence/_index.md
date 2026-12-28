---
name: theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/evidence
desc: |
  Exact checks of the finite steps of the proof in the chain model: the
  chain, the preimages and the axioms, the zero-charge runs, the chain
  list, the predecessor input, the two sums of the count, the two
  length bounds for lists off the chain, and the set of counted starts
  on small shells. No exponent is tested.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/evidence

[[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/_index|..]]

[[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/evidence/main.py

Exit status 0 means that every check passed. All arithmetic is in
integers and fractions, and nothing is random. The run takes about
twenty seconds of computing, and longer on a loaded machine. With
`--quick` the ranges are smaller and it takes a few seconds.

1. **The chain.** On the first 3200 chain elements: each is more than
   $3/2$ times and at most twice the one before, and the gaps are at
   least 9.
2. **The preimages and the axioms.** For every $u<2^{15}$, the
   preimages from a full table of $S$ below $3\cdot2^{15}+3$ are those
   listed in (2) of the proof; (G) with $c_1=1$, (Br) with $c_2=2$, and
   (M) with $c_3=2$ at every $H$. The element 1 has five preimages and
   no element has more. A list that leaves out the chain predecessor is
   caught, as a control.
3. **The zero-charge runs.** For $i<2000$ the run at $z_i$ has at most
   $\max(2n,1)$ terms, with $n=\lfloor\sqrt i\rfloor$, and fewer than
   $b(z_i)$ terms; the largest ratio of the run to $b(z_i)$ is printed.
   Elements off the chain below 5000 have charge 1.
4. **The chain list.** The inner charge of the list at $z_0$ is zero
   for $j=1,2$ and $\lfloor\sqrt{j-2}\rfloor$ for $3\le j\le3000$.
   At each tested slope $a=1,7/3,10,30$ the largest score through
   $j=3000$ exceeds $10a+100$.
5. **The input.** For $4\le H\le18$ and every $v\le2^H/9$, at least
   $2^H/(9v)$ integers $x<2^H$ reach $v$ within $H$ steps; the least
   value of $9v\,N/2^H$ is printed. The same at about a dozen integer
   thresholds $X\ge9v$ for each of 157 targets: the integers below 150
   and the first ten chain elements and their successors. For
   $v\le40$ and $k\le8$, every start of the interval
   $[v3^k,(v+1)3^k)$ not lost reaches $v$ after $k$ steps, and the
   losses are at most $(3^k-1)/2$, or $3^{k-1}-1$ at $v=1$.
6. **The two sums.** The sum of $1/z$ over the chain elements
   $z\ge2^t$ is below $3/2^t$ for $t\le60$, and the sum of $3^q$ over
   the $q$ with $z3^q<2^h$ is below $\tfrac32\,2^h/z$.
7. **Lists off the chain.** For the 19 pairs of six slopes and four
   margins with $A+\varepsilon>1$, the margin forces
   $j\le A/(A+\varepsilon-1)$. At $A=1/2$, $\varepsilon=1/4$ a list of
   500 terms has the margin, as a control. For $4\le h\le14$, every
   $y$ of $h$ bits and every $2\le t<h$, the run of terms from $y$ that
   stay off the chain and at least $2^t$ has a length $j$ with
   $3^{j-1}<2^{h-t}$.
8. **The count.** At nine choices of $(A,\varepsilon,L,\tau)$, six with
   $A+\varepsilon>1$, among them $(9/4,1/64,16,1/2)$, and three with
   $A+\varepsilon\le1$ and $L>(1-\tau)/\log_23$, among them
   $(1/10,1/10,1,1/2)$, and for $6\le h\le18$, the set of starts of $h$
   bits that divide by 3 down to a chain element above the floor, with
   every term on the way above it, is smaller than
   $\tfrac92\,2^{h-\lfloor\tau h\rfloor}$. For $h\le14$ beyond the
   threshold of clause (d), every start counted through a list of at
   most $\lceil Lh\rceil+2h+40$ terms lies in that set, and there is at
   least one. In the second case the threshold is tested with the
   lower bound $19/12<\log_23$, from $2^{19}<3^{12}$, and the step
   $3^{\lceil Lh\rceil-1}\ge2^{h-\lfloor\tau h\rfloor}$ that the proof
   draws from it is checked. As a control, at $(1/2,1/4,1/4,1/2)$,
   which is in neither case, every start of 12 bits is counted, and
   some counted starts never meet the chain above the floor.

**What the run does not show.** The exponents in (c) and (d) are
limits and are proved on paper only. The lower bound $d_\tau\ge1-\tau$
is clause (a) of L15213 and is not tested. The count of item 8 uses
lists of bounded length, so it is a lower count of $D_\tau(h)$; the
bound (4) of the proof is checked on the larger set that contains every
counted start.
