---
name: theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/evidence
desc: |
  Exhaust the possible zero lists for the first match,
  compute the signed anchor paths and check the residue
  laws and first landings on finite blocks.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/evidence

[[theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/_index|..]]

[[theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. Both modes take under a second on the recording host.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/evidence/main.py --quick
~~~

## Finite steps in the proof

Both modes include the complete calculations in Sections
5 and 6 of the
[[theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/_proof|proof]].
For each zero count from one through six, the recursive
search stores the residual at position $i$ scaled by
$3^{i+4}$. The next term at zero number $j$ then costs
$2^i3^{j+3}$. The cutoff comes from packing all remaining
zeros consecutively. Require no solutions and respectively
$1,1,4,14,15,6$ calls including the root.

Run the five signed absolute paths until repetition.
Require the two hits at one with three and four halvings
and the other cycle minima $17,17,5$. Compute both shifted
words of length thirteen from the rational test input
and its triple. Check all prefix inequalities, the two
final donor sums and the geometric bound for the source.

## Sample checks

For $1,110,1110$ compare the literal repetitions and their
exits with the affine formula on a full block in each
parity. Check the residues with the low bits fixed by the
valuation formula. Use sixteen terms per block, four in
quick mode.

For $k=0,\ldots,4$ use the respective successful residues
$7,1,13,53,37$ modulo $2^{k+3}$. Start five such periods
later and advance by $2^{k+2}$. Take $2^n$ terms with
$n=6$ or three in quick mode. Check the words, both sites,
the parity alternating within the class and the success
count against the full fair experiment. Check the first
equal date of the two indicated suffixes on each initial
member. For $h=6,\ldots,10$ check a full period of the
ternary guard and follow the smaller visitor through its
meeting at the first landing. These samples establish
neither the general exclusion nor the asymptotic laws.
