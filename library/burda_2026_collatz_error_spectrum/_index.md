---
name: burda_2026_collatz_error_spectrum
title: "The Collatz error spectrum and a dichotomy for positive cycles"
desc: |
  Burda proves that the errors on segments without repeats
  form a null set even after closure. With repetitions allowed,
  density in the positive half-line detects infinitely many cycles.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-12-25T19:39:54Z
updated: 2026-12-25T19:39:54Z
---

# The Collatz error spectrum and a dichotomy for positive cycles

[[_index|..]]

[[burda_2026_collatz_error_spectrum/burda_2026_collatz_error_spectrum.pdf|burda_2026_collatz_error_spectrum.pdf]]: ...

[[burda_2026_collatz_error_spectrum/lemma_4|lemma_4]]: Shortest witnesses survive only where adjacent starts have yet to synchronize.

[[burda_2026_collatz_error_spectrum/theorem_1|theorem_1]]: A missing positive interval detects finiteness of the positive cycles.

[[burda_2026_collatz_error_spectrum/theorem_2|theorem_2]]: At a fixed odd target both lengths are at most of order log H divided by the square root of H.

***

## Edition and license

Ronen Burda, *The Collatz error spectrum and a dichotomy for positive
cycles*, [version 1.1](https://doi.org/10.5281/zenodo.25636306),
December 25, 2026, 10 pages. The [deposit](https://zenodo.org/records/25636306),
read December 25, 2026, licenses the paper under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The PDF is unchanged. The transcription resets the mathematics and
references in Markdown and omits running heads and page numbers.

## Reading status

**Proof partially verified.** The statements of Theorems 1 and 2
were compared with pp. 1–2. The checks cover the
[[burda_2026_collatz_error_spectrum/theorem_1|least-site split and cycle alternatives]],
[[burda_2026_collatz_error_spectrum/lemma_4|synchronized cover]], and
[[burda_2026_collatz_error_spectrum/theorem_2|transfer of increments and separated odd starts]].
The reading also covered the inverse construction and Appendix A.
The proposed outside input for (6.2) in Section 6.1 and any
supplementary computations were not verified.

The variable that follows the integer path in (3.2) and the
shortest covering word in Lemma 4 give the starting point for
[[../wiki/theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|the local estimate]].
The distinction between simple and unrestricted segments
in Theorem 1 persists in
[[../wiki/theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|the circle of errors]].
