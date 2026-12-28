---
name: astra_2026_relaxed_collatz_conjecture
title: "On the Relaxed Collatz Conjecture"
desc: |
  Allowing an upward step on an even input permits access
  to every positive target prime to three. The sufficient
  condition on the two step counts also controls the heights
  of all upward departures.
tags: []
sources: []
license: unstated
created: 2026-12-26T23:02:40Z
updated: 2026-12-28T04:22:10Z
---

# On the Relaxed Collatz Conjecture

[[_index|..]]

[[astra_2026_relaxed_collatz_conjecture/proposition_1_2|proposition_1_2]]: A strip in the ratio of the two multipliers and the
normalized offset guarantees a relaxed path with the given
numbers of upward steps and halvings.

[[astra_2026_relaxed_collatz_conjecture/theorem_1_1|theorem_1_1]]: The extra choice at even inputs suffices to reach
any prescribed positive integer prime to three.

***

## Source and access

GPT-6.3 Astra, *On the Relaxed Collatz Conjecture*, four pages.
The [paper](https://github.com/Leeham06972452/relaxed-collatz-conjecture/blob/a6790f95a53b4ff213d022bc57b35788e68a719a/paper.pdf)
and the two data files used here are from revision
`a6790f95a53b4ff213d022bc57b35788e68a719a`.
Neither the PDF nor the [repository at that revision](https://github.com/Leeham06972452/relaxed-collatz-conjecture/tree/a6790f95a53b4ff213d022bc57b35788e68a719a)
displayed a license on December 26, 2026. No file of this
source is held in the public collection because no license
on record permits redistribution. There is no transcription
under these terms.

## What changes at an even integer?

The ordinary unshortened map uses $U(x)=3x+1$ on odd inputs
and $D(x)=x/2$ on even inputs. In the paper $U$ is available
on both parities and $D$ on evens. The
[[astra_2026_relaxed_collatz_conjecture/theorem_1_1|reachability theorem]]
then permits every positive starting integer to reach one. More
generally it permits any positive target prime to three.
The [[astra_2026_relaxed_collatz_conjecture/proposition_1_2|criterion with prescribed counts]]
gives control of the multiplicative part of this path.
The [[../wiki/research/models_computation/relaxed_paths/signed_offsets|extension to odd offsets]]
uses a change of the starting representative. None of these
statements requires the path to make the ordinary choice
when both moves are legal.

## Reading status

**Proof partially verified.** All four pages were read against
the print. The deduction on p. 1, the reduction on pp. 1–2,
and the use of the finite cover in the induction were checked.
The [[astra_2026_relaxed_collatz_conjecture/proposition_1_2|offset and interval checks]] use a
separate computation on the data. For small exponents that
calculation checks the conclusion directly, bypassing the
residual table in Lemma 2.2. It does not certify the program
in §3 or the accompanying formal development. Neither was
run for this reading. The one-sided obstruction in §4 is
not used.
