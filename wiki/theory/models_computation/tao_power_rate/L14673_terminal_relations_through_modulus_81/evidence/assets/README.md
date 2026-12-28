# L14673 evidence assets

`derivations.xz` holds the 121 derivations that clause (a) of L14673
rests on. The program `main.py` beside this folder reads it and checks
every step. The file is a certificate: a closure search under the rules
of the proof found the derivations, and the check does not depend on
that search.

The decompressed file has 1,819,960 bytes. Integers of more than one
byte are big-endian. The parts follow one another in this order.

1. One byte: the number of derivations, 121.
2. One record of 8 bytes for each derivation: `b`, `K`, the goal `b`, the
   goal `K`, and in 4 bytes the number of residue steps. The goal is an
   earlier terminal relation. A goal `b` of 255 stands for the relation
   (1,1) ~ (1,2).
3. All residue steps, in the order of the derivations, 7 bytes each: the
   modulus 2 or 3, then two label codes of 3 bytes. The code of the label
   (a, I) is 3^a + I.
4. One byte for each relation, its mask. Bit g of the mask asks for the
   relation after substitution number g in the order 3n, 3n+1, 3n+2, 2n,
   2n+1. The masks of a derivation are in preorder: first the tree under
   its hypothesis, then one tree after each residue step.
