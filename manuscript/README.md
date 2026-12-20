# The sharp threshold in Hanna's positivity conjecture extends Su's sign analysis

Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`) or run
`pdflatex note.tex` twice. The bibliography is in `note.tex`.

Run `python3 check.py` (Python 3.8 or later; standard library only).
The integer recurrence in the note yields the coefficient signs through degree
720 at exponent 8/3 and reproduces the twenty terms listed in
[OEIS A281186](https://oeis.org/A281186/internal), revision 10. Rational arithmetic also checks the Example expansions of the logarithm and the power through degree 12 and the reduced fractions through degree 15.

The checker also compares three prime residues of the integer controlling the
sign of the degree-720 coefficient. For that comparison, set
\(H(u)=F_{8/3}(u)/u\) with \(F_t\) as in the note. Lagrange inversion gives
\([x^m]G=\tfrac1m[u^{m-1}]P(u)\), where \(P=\exp(u)H^{-m}\).
The checker obtains the coefficients of \(P\) from
\(HP'=(H-mH')P\), starting with \(P(0)=1\), and multiplies the degree-719
coefficient by \(719!3^{719}\). It works modulo primes larger than 720,
so all divisions in the truncated calculation are defined. This residue
comparison is separate from the exact integer sign calculation.
For the inversion formula see Ira M. Gessel, *Lagrange Inversion*,
Theorem 2.1.1, Eq. (2.1.1), [arXiv:1609.05988v1](https://arxiv.org/abs/1609.05988v1),
DOI `10.1016/j.jcta.2016.06.018`.

In the [Lean source](https://github.com/the-omega-institute/trureturing/blob/3edfd529a05b4ce8bd3ac066904fe2c56ad0035c/D5/S1/Recurrence/Algebraic/HannaRealExponentPositivityRefutation.lean),
`result` negates the quantified conjecture. `source_coefficient` gives the
ordinary coefficient identity for any solution at exponent 8/3 and `Q_negative`
gives the sign at degree 720. The written proof covers inversion, the sharp threshold for the logarithm and all positive powers, and the scaled equation. Minimality uses the finite sign check.

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
