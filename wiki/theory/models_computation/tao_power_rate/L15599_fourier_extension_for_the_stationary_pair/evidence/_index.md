---
name: theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/evidence
desc: |
  Check the strict lift with ties, count all translated
  intervals at each admissible cut, and test diagonal
  characters for five periods.
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/evidence

[[theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/_index|..]]

[[theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and repository
tools. Both modes run 15 checks in under a second here.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/evidence/main.py --quick
~~~

**Strict rows.** For the lift in the
[[theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/_proof|proof, §1]],
use $s=1-3\log_2(3)/5$ so that strictness reads
$5k_i<3i$. The word 00111 reaches equality. The full
run tests all 8,191 words through length twelve.
There are 643 words whose first failure is an equality.
Quick mode checks 255 words through length seven with
14 such ties.

Write $d=2^l$, $m=3^h$, $f=dU_l$. Take
$a=2^{128}m+(fd^{-1}\bmod m)$. Start at $(da-f)/m$,
recover the reversed word and endpoint by forward steps,
and check strictness at every distance $i$ by
$27^i x_i^5>32^i a^5$. The test compares the resulting
strict indicator with the word inequalities including ties.

**Common integer lift.** In §3 the necessary cut condition
is $3l\le5h<3(l+1)$. Enlarge the suffix interval to
$[0,10]$, justified by $32\cdot30^5>27\cdot31^5$.
Enumerate all integers $r$ from $\lfloor f/d\rfloor$
through $\lfloor(f+10m)/d\rfloor$. Group by length,
count and $z=(fd^{-1}-r)\bmod m$. With common lift
$z_0=z+2m$ verify integrality, the interval bound,
the reversed word and the endpoint for each start
$(d(z_0+r)-f)/m$. Check distinctness within each group.
There are 6,500 pairs in full mode and 361 in quick mode.
The largest group has 11 pairs in either mode, attained
already at length zero.

**Characters.** Take $L=1,2,3,5,9$ and every
$\xi=k/3^a\in[0,1)$ with $a=4$ in full mode and $2$
in quick mode. For $-L\le n<L$ write $n=jL+b$ with
$0\le b<L$. Test the character at $t=\xi+n/L$ against
the reduced coordinates with period one and the extra
real shift $b/L$ on three rational pairs. Check
triviality on $(L,L)$ and count the distinct characters
at real frequency zero. There is just one at $L=1,2,5$,
three at $L=3$ and nine at $L=9$.

All tests use exact arithmetic. They do not certify
the infinite norm bounds or singularity.
