---
name: theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence
desc: |
  Check the pair weights, sample finite groups, and the exponent
  arithmetic. The full check also verifies the ternary transfer
  inequality on 47,632,860 entries.
created: 2026-12-26T19:28:31Z
updated: 2026-12-26T19:28:31Z
---

# theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence

[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_index|..]]

[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/main.py|main.py]]: ...

***

From the repository root run the following command for full coverage.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/main.py
~~~

Use the repository Python environment and Clang with unsigned
128-bit integers and the undefined behavior sanitizer. Allow
a few minutes and at least 1 GiB for the full check. The
[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_proof|proof]]
gives the derivation of the operator and the implication of
the finite inequalities for arbitrarily long words.

## Small cases and parameters

Both modes make 47 preliminary checks, including five comparisons
of the folded polynomials against the unfurled sums on triples.
For this part alone run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/main.py --quick
~~~

It checks the cuts in (5), the allocation of the resulting
powers in (6), and the weight left for the supremum. On
the three-element field it uses the code
$(a,b,a+b,a-b)$ with each coordinate repeated 61 times.
Every nonzero vector has 61 zeros, so a combination vanishing
in 80 coordinates must vanish throughout. Test (6) for
all 27 choices of weights from $\{0,1,2\}$ at the three
points, with each finite input equal to those weights and
the last input equal to their maximum.

For each linked box check (7) on $\mathbb Z/9$ with the
subgroup of multiples of three. The three restrictions
are translates of $(1,1,0)$ scaled by $2,3,1$ respectively,
so raising to the volume gives an integer comparison.
On strict words of length eight compare the distribution
of pair differences after reading in reverse with the
folding modulo $3^8$ followed by scaling by $2^{-7}$.

The log bounds in Section 7 use 64 binary places, enclosing
numerator and denominator logarithms separately. They take
$2.658165218$ and $2.572223$ as inputs. The second comes
from the
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/_index|terminal graph bounds of L15362]].
The small checks do not establish either input.

## Full transfer check

The full run checks (11). It uses the supplied grid
witness in assets/trits.cert and builds util/boxes.c in a
temporary directory. The grid contains all 33153 pairs
$0\le j\le i\le256$, ordered by increasing $i$ and then
$j$. Each row supplies the six pairs $(a_k,b_k)$ in
Section 6, as nonnegative integers in units of $2^{-36}$.
The reader, the box values, and the vector used in (11)
are reconstructed during the check.

For a triple $v$ compute the linked polynomial by evaluating
$Q_B$ on its pointwise products with its three translates,
then applying $Q_C$ to the results. The two nonzero shifts
give equal values since their product functions are translates.
All powers in the grid upper bound can be cleared together.
For $s=2^{36}$, let $q_k$ be the integer box sum for
$(s,sa_k,sb_k)$. An upper entry $h$ in units of $2^{-32}$
must satisfy
$$
 h^{1952}s^{1224}\ge
 2^{32\cdot1952}q_0^{224}q_1^8q_2q_3^5q_4^2q_5^{32}.
$$
Indeed the powers on the right are $8w_k/V_{S_k}$, and
$\sum_{k=0}^5 8w_k=1224$.

The checker obtains this bound by upward rounding. Start with
$q_k/s^{V_{S_k}}$ rounded up at scale $2^{88}$. It is at
least one, from the zero configuration. Evaluate the power
$w_k/(244V_{S_k})$ by 52 binary places, taking successive
square roots rounded up at that scale, and rounding every
product upwards. If the exponent has a remaining tail,
multiply by one further copy of the last root. This increases
the exponent to the next multiple of $2^{-52}$ and therefore
bounds the exact power from above. Multiply the six results
with the same rounding and round up to scale $2^{32}$.

On the reversed reader through length 16, start with all
proper prefixes of the reversed forbidden strings. Reject a
completed string and otherwise retain the longest suffix that
is a prefix. Refine the partition by the two labeled successors,
distinguishing rejection, until stable. This gives 15 classes
before deleting unreachable ones. Transition multiplicities
come from all 16 ordered bit choices at a four-reader state.

For each input slot, sum the transitions for the three lifts
in (10). With their sorted values $x\ge y\ge z$ and $x>0$,
divide $256y,256z$ by $x$ with respective remainders $a,b$.
When $a\ge b$ use the lower left, lower right, and upper right
vertices with weights $x-a,a-b,b$. Otherwise use the lower
left, upper left, and upper right with weights $x-b,b-a,a$.
A zero remainder allows the adjacent index to coincide with
the original one. The weights sum to $x$. Divide by $2^{32}$
and round up after adding the three products.

The C calculation keeps two arrays of $7260\cdot6561$ unsigned
64-bit entries. For the first 47 passes choose the smallest
shift making the first output divided by the corresponding
power of two less than $2^{41}$, then round each division up.
The final pass checks against its input before rescaling.
There must be 35643131 positive output entries, zero output
at zero input, and no ratio greater than $2658165218/10^9$.

The input entries are below $2^{44}$, so at most 16 transitions
give a sum below $2^{48}$. Multiplying by 256 fits in 64 bits.
Grid heights are bounded by $4\cdot2^{32}$, so the weighted
sum before division is below $2^{82}$. The ratio comparison
after division also fits in 128 bits. Rescaling checks a
shift at most 12 and input bounds for the next pass. The
largest child offset before a possible sign change is
$2\cdot2186+2=4374$. Negation is modulo 6561 and adding
either lift offset then needs at most one subtraction.
These unsigned bounds are separate from the sanitizer checks.
