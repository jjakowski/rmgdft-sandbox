# ORNL technical-review copy: cleanup notes (2026-12-04)

These notes are for Jacek only. They are not part of the PDF.

## 1. Source and output

| | |
|---|---|
| Source | `paper2/clean-combined/`, consisting of `RTTDDFT_Combined_Clean.tex`, its 12 input `.tex` files, `references-pap2.bib` and `Figs/` (13 files). The current `notation.tex` (edited Dec 4 10:07) is used; it differs from the session-1 copy only in comments. |
| Not used | `paper-2A-Tutorial/`, `paper-2B-RMG/`, and the original `paper2/` sources. |
| Output | `paper2/ORNL-technical-review/RTTDDFT_Combined_ORNL_Technical_Review.pdf` |
| Pages | 45. The cleaned combined PDF is also 45. |
| Build | `cd ORNL-technical-review && make`, which runs pdflatex, bibtex, two more pdflatex passes, then reruns until stable. `make clean` removes the auxiliary files. TeX Live 2024 with achemso 3.13g. |

## 2. Internal communications removed (visible in the PDF)

| Location (final PDF) | Removed text | Treatment |
|---|---|---|
| §1, 4th paragraph (p. 2) | "[JERRY comment:] Replace the blanket near-linear-scaling wording … await comparable timings from Jacek, Liangbo, Emil, and Wenchang." | Removed in full. The preceding sentence stays: "Neither is quantified for the periodic implementation in the present work." |
| Fig. 2 caption (p. 26) | "[JERRY comment:] Make panel (d) … legible on its own …" | Removed in full. |
| Fig. 2 caption (p. 26) | "[Cleanup note: the plotting script labels the blue traces 'TDDFT' and the red traces 'DFT'; which code produced each trace is not recorded and must be confirmed (Liangbo/Jacek).]" | Removed in full. **See concern 4.1.** |
| §2.2, Kleinman–Bylander paragraph (p. 12) | "[WENCHANG or JERRY, check this]" | Tag removed; the paragraph is kept in black. |
| §2.2, Periodic Bloch representation (p. 13) | "[JERRY or WENCHANG, please check this:]" | Tag removed; the paragraph and Eqs. (37)–(38) are kept in black. |
| §3.2, after Eq. (72) (p. 22) | "[COMMENT: the non-local contribution to PERTURBATION is NOT IMPLEMEMNTED ]" | Tag removed. The scientific statement that follows is kept: the nonlocal term linear in **A** "is not included in Eq. (72)". |
| §3.3, Parallel and GPU Implementation (p. 24) | "[WENCHANG, EMIL check this:]" | Tag removed; the paragraph is kept in black. |
| Appendix B, opening (p. 36) | "[WENCHANG and JERRY, please check Secs. B.2 and B.3.]" | Removed in full. |

There were no visible TODO, FIXME or "??" items, no footnotes or margin notes, and no table annotations of this kind. The only footnote is the UT-Battelle copyright notice, which is kept.

**LaTeX source comments.** I removed all `%` comments from every `.tex` file, and the top-level `%` lines from the `.bib` file (BibTeX ignores them). This took out invisible internal notes such as "CHECK WITH LIANGBO …", "TODO: add citation to Liangbo companion hBN manuscript", "NOTE: Author list to be confirmed" and the "Blue text marks revised wording" header. It also removed commented-out alternatives: the title candidates, the long copyright notice and superseded derivations. All of these remain in `clean-combined/`.

## 3. Blue text and other color

- **Kept as black text:** all 44 `\myblue{…}` spans in §2.1 and in Table 1. This is the revised wording, the finite-**q** and magnon text, and the table entries, and it is all scientific content. The 4 tagged paragraphs in §2.2 and §3 were also kept as black text once their tags were removed. In total, 48 spans were converted by removing the macro wrapper only; the wording is unchanged.
- **Macros removed:** the annotation color macros `\myred`, `\myblue`, `\mygrey` and `\mygreen` are removed from the preamble, and none is used anywhere.
- **Hyperlinks:** I changed hyperref from `colorlinks, allcolors=blue` to `hidelinks`. Links still work, but citation numbers and cross-references are now black instead of blue. This is a presentation change only; revert it by restoring the old option.
- **Figures:** colors inside the figures are unchanged (plots, structures, NV panels). The Fig. 2 caption still refers to "the blue and red curves", which is scientific text.

## 4. Concerns needing your attention before submission

### 4.1 CrI₃ attribution: possibly misleading (high priority)

The removed cleanup note was the only disclosure that the provenance of the Fig. 2(d) curves is unknown. Without it, the following statements attribute panel (d) to Octopus:

- the caption's first sentence ("RMG and independent Octopus reference calculations … (d) spin-polarized CrI₃");
- §4.2;
- the abstract ("We validate the method … spin-polarized CrI₃");
- the Summary ("validated against independent Octopus RT-TDDFT calculations … and spin-polarized CrI₃").

The plotting script (`gnuscript-CrI3`) labels the red traces "DFT" and scales them by 1.6. If red is not an Octopus RT-TDDFT calculation, these statements are wrong for (d). A related point, whether Octopus used the same U = 3 eV, is also unconfirmed. Per your instructions I did not change the wording. Either confirm the provenance, or qualify the (d) attribution before submission.

### 4.2 Kick and nonlocal drive (medium)

The disclosure that the nonlocal term is missing from the kick stays visible (§3.2, after Eq. 72). However, the next sentence, "The consequences of this approximation are discussed below, together with the current", points to a discussion that does not appear in the rendered text: the intensity caveat is commented out in `clean-combined`. This was already the case in the cleaned manuscript and was not caused by this cleanup. You could restore the caveat or drop "discussed below". The pulse area A₀ = cκΔt/2 is also not verified for the production code version (handoff H1).

### 4.3 Passages the coauthors were asked to check, now shown without a flag (medium)

These are the Kleinman–Bylander projector phase (§2.2), the periodic Bloch paragraph (§2.2), the parallel implementation (§3.3), and Appendix B.2–B.3. I know of no error in them, but nobody has confirmed the check. In the Bloch paragraph, Eq. (38) defines **k**_A(t) but then writes Ĥ_{**k**(t)}, and the next line uses **k**(t). This notation is inconsistent; it was not fixed.

### 4.4 Scalability (low)

The removed JERRY note asked for timing evidence. The manuscript itself still says that neither the parallel speedup nor the cost growth is quantified, so the PDF makes no unsupported scaling claim.

### 4.5 Benzene sign (low to medium; visible in the figure)

The Fig. 1 legend reads "VG: +1/w² *Imag[FFT(j)]", while the caption states −Im ΔJ(ω)/ω². The plotting script also adds 0.0037/ω. This was already the case and is not editorial, so it was left unchanged (handoff H2).

### 4.6 Typos left as they were

These were outside the scope ("not necessary to repair a removed comment"). The one exception is "IMPLEMEMNTED", which disappeared with its comment.

- Abstract: "We validate the method a one-dimensional…" (missing "using") and "demonstrating … and establishes".
- §2.1: "rt-TDDFT"; "hamiltonian transfromation".
- §2.2: "disscuss"; "pseudpotential"; stray "]" in "observable Ô]"; a double period after the Kleinman–Bylander citation.
- §2.4: "collinear spis spin-polarized extention"; "two seperate each spin channel".
- §2.5: "with with".
- §3.1: "A simulations"; "matrices matrices".

I can fix these in a few minutes if you want them corrected for ORNL.

## 5. Changes beyond removing annotations

1. **File renames:**
   - `sec_em_interaction_blue_review-v3.tex` → `sec_em_interaction.tex`
   - `sec_implementation_new.tex` → `sec_implementation.tex`
   - `appendix_gauge-rules_slimmed.tex` → `appendix_gauge_rules.tex`

   The master file renamed to `RTTDDFT_Combined_ORNL_Technical_Review.tex`, with a two-line neutral header.
2. **hyperref:** changed to `hidelinks` (§3).
3. **Whitespace:** one whitespace-only line, created when the blue wrapper around Eq. (13) was removed, was deleted. Otherwise it would have ended the equation.
4. **Unchanged:** wording, equations, numbers, references, figures, tables, author list, affiliations and acknowledgments.

## 6. Verification

- **Build:** compiles independently. A fresh copy in an empty directory builds with 0 LaTeX warnings, 0 undefined references or citations, and 0 BibTeX warnings. The `.fls` recorder shows only local inputs.
- **Labels:** all 122 labels keep the same numbers as in the cleaned combined manuscript. These are 84 equations, 7 figures, 3 tables, 1 algorithm and 27 section or appendix labels. All figures and tables are present.
- **Text:** I compared the PDF text with the cleaned combined PDF, counting words regardless of order, line wrap and page numbers. The only net removals are the words of the 8 removed messages; everything else in the comparison is line-break and hyphenation noise.
- **Comment stripping:** the PDF built before stripping comments and the PDF built after are pixel-identical on all 45 pages, with identical text and an identical `.bbl`.
- **Color:** I rendered a build with figures replaced by boxes and scanned it for colored pixels; there were none on any of the 45 pages. As a check that the scan works, the same scan finds blue on every page tested of the cleaned combined PDF.
- **Names and editorial words:** I searched the PDF text for author names, without regard to case. They appear only in the byline, the e-mail line and the reference list. Searching for TODO, FIXME, ??, please, check, comment, cleanup, confirm, verify, draft and pending found only scientific usage, such as "can be verified by application of Eqs. (5) and (6)" and the title of Ref. 26, "Comment on …".
- **Visual inspection:** I looked at the title page, p. 2, p. 7, pp. 12–13, p. 22, pp. 25–26, pp. 27–34 (NV figures) and p. 36.
- **Existing projects unchanged:** the SHA-256 checksums of all 245 files in `paper2/` outside `ORNL-technical-review/` are identical before and after. This includes `clean-combined/`, `paper-2A-Tutorial/` and `paper-2B-RMG/`. `git status` shows only the existing modification to `paper2_main.tex`. Nothing was committed or pushed.

## 7. Later update: two-column formatting (2026-12-04)

Jacek switched the master to two-column, so the current PDF has 28 pages; the 45-page count in §1 applies to the one-column layout. Long display equations were broken over several lines so that nothing runs into the adjacent column. These are Eqs. 2, 13, 37, 50, 55, 58, 67 and 90, plus two unnumbered displays (§2.2 and §3.1). The long Algorithm 1 comment now wraps. Every label keeps its number. Removing the layout tokens (`split`, `aligned`, `&`, `\\`, delimiter sizing, `\parbox`) leaves the sources identical to the previous version. No color or author text was added.
