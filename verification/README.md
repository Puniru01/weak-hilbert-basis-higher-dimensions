# Verification notes · v1.1

## A finite reduction for the weak Hilbert basis conjecture in dimension six

[Paper](../papers/dimension-six/paper.pdf) · [Source](../papers/dimension-six/paper.tex) · [Proof supplement](../papers/dimension-six/proofs/README.md) · [SHA-256](../PROVENANCE.json)

- Section 2 selects a row-minimal witness and a maximizing atom. The parity count applies to pairs of inequalities in the atom box.
- Section 3 uses the five-dimensional theorem in the earlier paper. Check the contact decomposition and the successive projected lattice bases before rounding the first five test entries.
- For Section 4 read F50 with F49, F48 and the pivot conventions in F43. The split into cases I and II and the endpoint estimates are essential to the cutoff. The earlier arguments in the supplement use different constants.
- Section 5 describes a finite test for each matrix. The example checker in the earlier release concerns only the five-dimensional examples.

The PDF and supplement together give the argument. Earlier intermediate statements use their own hypotheses. The supplement guide identifies which estimates are used. Internal checks cover selected proof steps and do not certify every lemma.

Build from the repository root with the same packages listed below.

~~~sh
cd papers/dimension-six
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
~~~

Expect 6 pages. The release check compares rendered pages after rebuilding from the staged sources. PDF timestamps can differ.

---

## Earlier paper · dimension five

[Paper](../papers/dimension-five/paper.pdf) · [Source](../papers/dimension-five/paper.tex) · [File hashes](../PROVENANCE.json)

### Proof dependencies

- Theorem 1 uses the [three- and four-dimensional preprint, version 1.0](https://github.com/Puniru01/weak-hilbert-basis-3d-4d/tree/v1.0). Check the change of matrix in the comparison with the weak conjecture in §1. The reduction there permits adding a row.
- §2 and Appendix A give the determinant estimates, including the joint line and plane bound in Proposition 3. In §3, distinguish deletion with a rank drop from deletion at full rank. In §4, the excess is measured on the old rows. §5.1 treats unit capacities.
- For Theorem 2, retain strict positivity and normalized equality throughout §§5.2–5.4. The nine rows form a necessary subsystem. Extra positive-capacity rows are allowed if they preserve the determinant bound.

### Checking the examples

From the repository root, run Python 3.9 or later with assertions enabled. Only the standard library is used.

```sh
python -I -B checks/check_E5.py
```

Compare with the [recorded output](example-output.txt). For each of the first two lines the program prints the row count, then a tuple containing the histogram of absolute full minors, their gcd, the histogram of absolute test minors with **3c**, and the integral points of the box. Histogram key order is immaterial.

| Rows | gcd | Value 0 | Value 1 | Value 2 | Value 3 |
|---|---:|---:|---:|---:|---:|
| 9 | 3 | 45 | 0 | 0 | 81 |
| 10 | 1 | 55 | 48 | 24 | 83 |

The four value columns refer to test minors. Dividing the maximum by three gives one. Every row has capacity one. An invertible subsystem of five rows maps every possible box point to one of 32 binary vectors. The checker solves these systems exactly and tests the remaining rows. Only zero and h survive. The final lines enumerate full-rank subsets of five through nine of the displayed ten rows that retain exactly these two points. This finite check does not prove the classification. Neither theorem depends on an enumerative certificate.

### Building the PDF

Run these commands from the repository root in a TeX distribution with pdfLaTeX, Latin Modern, AMS packages, mathtools, microtype, geometry, xcolor and hyperref.

```sh
cd papers/dimension-five
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
```

References are embedded. Check the last log for unresolved references. The release has 14 pages. Timestamps and TeX versions can change the PDF bytes. The SHA-256 entries under `published_files_sha256` identify the distributed files, excluding the manifest itself. Internal hashes identify source notes from the research archive. They are not build inputs.

### Review status

AI tools assisted with research, literature comparisons, writing and separate internal proof checks. The manuscript has not been externally peer reviewed or formally verified. The literature comparison does not establish priority. Corrections and references are welcome in Issues.
