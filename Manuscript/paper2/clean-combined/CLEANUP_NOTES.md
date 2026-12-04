# Clean combined manuscript — cleanup notes (session 1, 2026-12-04)

## 1. What was built, and how

| | |
|---|---|
| Master | `RTTDDFT_Combined_Clean.tex` (copy of the working `paper2/paper2_main.tex`) |
| Build | `cd clean-combined && make` (pdflatex → bibtex → pdflatex ×2, then reruns until labels are stable); `make clean` removes only this master's aux files |
| Output | `RTTDDFT_Combined_Clean.pdf`: 45 pages; the Dec 3 proof has 44 |
| Toolchain | TeX Live 2024, `achemso` 3.13g class with `journal=jctcce, manuscript=article, layout=onecolumn`, plus `\singlespacing` |
| Source state | parent commit `2a5a123a4` ("Manual and code repo audit"). The only uncommitted change in `paper2_main.tex` is the switch from two-column + `\footnotesize` to one-column. All 11 section files and the bib are committed versions. |
| Dependencies | 13 `.tex` files (the master, `notation.tex` and 11 section/appendix files), `references-pap2.bib`, and the 13 figures in `Figs/`. Apart from the edits listed below, all are byte-identical copies of the originals; the figures are unchanged. Confirmed with the `.fls` recorder. There are no absolute paths and no `../` paths. A fresh build from a standalone temporary copy succeeds with 0 undefined references, 0 undefined citations and 0 BibTeX warnings. |

**Baseline check.** I rebuilt the unmodified working tree in a scratch copy. Its PDF text is identical to `paper2_main-1column.pdf` (SHA-256 prefix `20977d63e7f91b54`; this is also the current `paper2_main.pdf`), and its `.bbl` is identical too. The Dec 3 proof therefore is the working tree, and nothing later needed to be reconciled.

The Makefile in `paper2/` runs only one pdflatex pass after bibtex. From a clean state that leaves every citation as "?". The Dec 3 proof converged only because old `.aux` files were present.

**Overleaf (Jerry #1).** Upload the whole `clean-combined/` folder and set the main document to `RTTDDFT_Combined_Clean.tex`. Overleaf runs latexmk and bibtex on its own. `achemso` is part of Overleaf's TeX Live, so no template files need uploading. The ACS template is this class, so the project needs no change to fit it.

Outstanding ACS-specific items, none of which block compiling:
- the table-of-contents graphic (`\begin{tocentry}`);
- the final author list;
- removing `\AtBeginDocument{\singlespacing}` for submission spacing (it is a review choice).

Uploading the project and sharing it are author actions; I did not do either.

## 2. Jerry Bernholc's nine comments

Page numbers refer to the Dec 3 proof.

| # | Status | Where (clean PDF) | What was done |
|---|---|---|---|
| 1 | applied | whole document | Compiles locally with the stock ACS `achemso`/JCTC class. Layout is the Dec 3 one-column review layout, so pagination is comparable. Outstanding template items are listed in §1. |
| 2 | applied | §1, 2nd paragraph | First Berry-phase mention now reads "…the Berry-phase formulation of King-Smith and Vanderbilt [19] reviewed by Resta [20]". The two later co-citations (§2.1, §2.5) were reordered to match. The compiled reference list confirms 19 = King-Smith & Vanderbilt 1993, 20 = Resta 1994. |
| 3 | **partly** | §1, 4th paragraph (blue JERRY note) | "Near-linear scaling" is gone. The paragraph now describes the parallel design: domain decomposition, plus k-point, spin and distributed-matrix parallelism, with GPU support (cross-reference to §3.3). It gives the demonstrated workload (paper 1: up to 24,000 electrons; here: the 4095-atom single-NV cell). It distinguishes fixed-size parallel speedup from cost growth with system size, and states that neither is quantified here. Evidence: paper 1's Frontier table runs a different system at each node count (16/32/64), so it is not a fixed-workload scaling test. **Open:** hBN scaling regimes, size ranges and crossovers need comparable timings from Jacek, Liangbo, Emil and Wenchang. |
| 4 | applied | §1 roadmap; §2 intro; §2.2; §2.4; §6 | Five undefined labels fixed: `sec:benchmarks`→`sec:results` (§4), `sec:nv-centers`→`sec:nv` (§5), `sec:current`→§2.5 + App. B, `sec:current-nlpp`→§2.5, `tab:external-field-map`→Table 1. The §2 intro had hard-coded "Sections 2.5 and 2.6" (there is no §2.6); it now uses `\ref` and names §2.5. The §1 roadmap order now matches the section order. `Eq.~(1)` in §4 is now an `\eqref`. Final log and PDF contain no "??". |
| 5 | applied | §2.1, §2.2, §3.2, App. A | Table 1 is introduced by subject ("Representative electromagnetic and spin-dependent perturbations … are summarized in Table 1"). §2.2 now points only to Appendix A; the appendix's own text introduces Table 3. Table 2 is introduced by subject ("The step and impulse realizations … are compared in Table 2"). First mentions now run Table 1 → 2 → 3, and captions and labels are unchanged. |
| 6 | applied (one question remains) | §2.5, paragraph on field spectra | "FIX this" removed. The ideal comparison stays. The δ-kick in A is described as idealizing "the impulsive perturbation used in this work (its discrete-time realization in RMG is described in Sec. 3.2)". No pulse area or nonlocal drive is asserted in §2.5. The question for Wenchang is in §3 below. |
| 7 | applied | §4.2, hBN paragraph | Zhang et al., PRL 128, 047402 (2022) is cited for the excitonic response of monolayer hBN (GW–BSE). Its BibTeX was checked against Crossref (key `Zhang-hBN-monolayer-2022`). Wirtz–Marini–Rubio is kept for a separate claim: long-range electron–hole effects across low-dimensional BN, "from the single sheet to nanotubes". Its metadata also matches Crossref. The RMG–Octopus benchmark scope is unchanged. |
| 8 | **partly** | Fig. 2(d) and caption (blue JERRY note and cleanup note) | Direct "spin ↑"/"spin ↓" labels are overlaid in LaTeX; the artwork is unchanged. The caption now states that the upper pair is spin-up (offset), the lower pair spin-down, and the red curves are rescaled by a constant factor. Evidence: `…/Midyear-2026-03-06/Figures/data/gnuscript-CrI3` (Dropbox) regenerates `out-CrI3.pdf` pixel-identically. Spin-up data carry a built-in +500 offset, red = `*_dft.dat` × 1.6, and spin-down is not sign-flipped. **Open:** the script labels blue = "TDDFT" and red = "DFT", and nothing records which code produced each, or whether red is Octopus at all. Panels (a)–(c) use blue = RMG and red = Octopus, but I did not assume the same for (d). Liangbo/Jacek to confirm, then adjust caption/§4.2 ("independent Octopus reference" may not hold for (d)). |
| 9 | applied | §5.1, §5.2, Figs. 4–5 | "NV-x4" is replaced by "NV-512" in all 5 places. It is defined once: "a 512-site parent diamond supercell containing one NV⁻ center (511 atoms), which is distinct from the 4096-site series of Sec. 5.3". No figure artwork contained "NV-x4". File names (`Figs/out-nv-x4_*.pdf`) and data identifiers are unchanged. |

Jerry's message did not check the equations. Existing coauthor-check notes still render and were left as they were:
- §2.2 Kleinman–Bylander projector phase (WENCHANG or JERRY);
- §2.2 periodic Bloch paragraph (JERRY or WENCHANG);
- §3.2 "non-local contribution to PERTURBATION is NOT IMPLEMENTED";
- §3.3 parallel implementation (WENCHANG, EMIL);
- Appendix B.2–B.3 (WENCHANG and JERRY).

## 3. Open formula / data questions

1. **Kick waveform (Wenchang).** In upstream `RmgTddft.cpp`, κ·M^kin is added once to `Hmatrix_m1` and `Hmatrix_0`. The step-1 self-consistent rebuild of H(Δt) has no kick, so the midpoint Magnus step carries κ/2 over Δt. That is consistent with §3.2's "triangular pulse, area A₀ = cκΔt/2" and with Algorithm 1.
   - Confirm that the code version used for the reported runs behaves the same way.
   - Confirm κ ≡ A/c during the kick. Active §3.2 says so, but the older `sec_implementation.tex` L389 says κ is "not identified uniquely".
   - The nonlocal drive is absent, so the kick (M^kin) and the measured current (M^kin + M^NL) differ. The intensity caveat for this is commented out at `sec_implementation_new.tex` (block starting "Since the kick contains M^kin…"), although the rendered §3.2 note says "discussed below". Decide whether to restore it.
2. **Shifted wave vector notation.** Eq. `shifted_k` defines k_A(t), but the following lines use k(t) (§2.2, Bloch paragraph).
3. **CrI₃ provenance.** See #8. A related unconfirmed point is whether Octopus used the same U = 3 eV (commented note "CHECK WITH LIANGBO" at the Fig. 2 source).
4. **Fourier convention.** `paper2_merge_plan.md` specified a non-symmetric transform; the manuscript uses the symmetric one (Eq. 1). The resulting ε = 1 − 4πiσ/ω is consistent, but no `DECISIONS.md` entry records the change.
5. **Spectral processing.** §4 describes "subtract ground state, damp, Fourier transform the current". The removed `sec_implementation.tex` §3.5 described a different workflow (cumulative summation of the current, arbitrary units). Confirm which one produced the figures.
6. **Rendered typos, not fixed** (to keep the diff limited to the scoped items):
   - abstract: "validate the method  a one-dimensional…" and "demonstrating … and establishes";
   - §2.1: "rt-TDDFT", "hamiltonian transfromation";
   - §2.2: "disscuss", "pseudpotential", stray "]" in "$\hat O]$";
   - §2.4: "collinear spis spin-polarized extention", "two seperate each spin channel,that";
   - §2.5: stray ")" after `\eqref{eq:J_polarization}`, "with with";
   - §3.1: "A simulations", "matrices matrices", "IMPLEMEMNTED".

## 4. Cleanup of the copies

**Removed** (the originals in `paper2/` are untouched):
- §2.1: the AI review-draft header (the "CONSERVATIVE REVIEW DRAFT…", "REVIEW NOTES" and "MERGE NOTES" lines, plus four BibTeX blocks already merged into the bib), the `%-----CUT-----` old caption and two duplicate commented derivations.
- §2.2: the merge header (its TODO is now resolved) and about 20 commented duplicates of active derivations.
- §2.2: the commented operator-class summary and table, which now live in App. A.
- §2.5: the stale merge header, which claimed labels `sec:current` and `sec:optical-response` that do not exist.
- §2.4: the commented duplicate spin-current block.
- §3: the commented `\section` and the duplicate conductivity line.
- App. A: the edit-history header.
- Master: commented `\input`s of files not in this project, commented bibliography alternatives (one used `../source/`), and the stale "missing refs" list after `\end{document}` (all those keys now resolve).
- Duplicate `\columnwidth` figure lines.

**Kept on purpose:**
- every rendered `\myblue{…}` (the §2.1 blue revision markup and all coauthor notes);
- commented `\myblue` lines;
- title candidates and the long copyright notice;
- the layout switch comments;
- the "CHECK WITH LIANGBO" and "TODO: Liangbo companion hBN" comments;
- the `cp` provenance line for the benzene figure;
- the commented intensity caveat in §3.2;
- the commented `<H>` gauge-dependence paragraph in §2.2;
- the Fock-exchange explanation in App. A;
- the commented spin-motivation paragraph in §1.

The last four are omitted content rather than duplicates of active text.

**Verification.**
- Word-level PDF text comparison of baseline vs. clean, ignoring order, line wrapping and reference numbers: every removed token traces to an intended edit (the five "??", "FIX this", "NV-x4"×5, the near-linear-scaling sentence, the hBN sentence, the forward Table 3 mention) or to equation-extraction artifacts.
- Every added token is the new text or the Zhang reference.
- Nothing was restored from inactive files.
- Inventory: Figures 1–7 and Tables 1–3 are present in both builds; all 84 equation labels keep their numbers.
- There are no genuine scientific or numerical changes beyond the items above.
- One new harmless log note: Algorithm 1's `[h!]` became `!ht` after reflow.

## 5. Tutorial recovery list (inactive material; not added to the paper)

Paths are relative to `paper2/`. Class: **(i)** omitted pedagogy, **(iv)** needs a sign or unit fix before reuse.

1. `sec_theory_2_2_current_nlpp_v2.tex` L87–185, "Current operator / Linear perturbation / Bloch representation" (`_bak0` is identical). Class (i), **top priority.**
   - Adds Î = −c∂Ĥ_V/∂A, Ĥ_V = Ĥ₀ − (1/c)A·Î⁽⁰⁾ (the same operator perturbs and measures), and Î_k = (q_e/ħ)∇_kĤ_k.
   - Signs agree with the active text and App. B.
   - Fix the typos at L64–67 and L88–89.
   - Duplicate variant: `sec_theory_2_2_current_nlpp.tex`.
2. `app_gauge_nlpp.tex` parts B–E (L127–420): worked Kleinman–Bylander commutator algebra, multiple projectors, the nonlocal current density, and the code mapping AppNls → CurrentNlpp with a J_NL(0) = 0 test. Class (i), but (iv) in part A.
   - Part A uses χ = −r·A and ħ = c = 1, which flips the sign of A relative to the active text.
   - Verify the "one projector per l" claim (ONCV uses two).
3. `sec_theory_current.tex` L224–314 (continuity route), L499–565 (hypervirial diagnostic) and L566–641 (i-factor ↔ code mapping). Class (i)/(iv).
   - c is absorbed into A.
   - The hypervirial relation drops a factor of i.
   - L606–631 wrongly call −i∇ and (1/i)[r,V] anti-Hermitian.
4. `EM_derivation_pedagogical.tex` and `_v2.tex`. Class (i)/(iv).
   - Content: multipole hierarchy with a 400 nm estimate (§3), crystal-momentum conservation (§4), Coulomb kick as a 1/q² superposition (§5), step-by-step Göppert-Mayer transform (§7), and in `_v2` the "two tracks" table plus a spin-resolved scalar probe (L679–710).
   - Fixes needed: Gaussian units; the nonlocal sign (+i should be −i for p + A); the kick e^{+iA₀ε·p} should be e^{−iA₀ε·p}; "|B| = |E|/c in Gaussian" is wrong; and "scalar probes involve no gauge" conflicts with §2.1.
   - Same sign issue in `sec_theory_EM.tex` and `sec_theory_EM_v2.tex`; the latter also has `\mathbf{RH_HLG` text corruption.
5. `sec_theory_optical_response_current.tex-bak1` L415–470 (repeated in `-bak2` L505–560): passivity, impedance analogy, and finite propagation time / damping as evaluation at ω − iη. Class (i).
   - Absent from the active §2.5.
   - Check the "capacitive" sign statement under the e^{−iωt} convention.
6. `sec_2_2_EM_interaction.tex` L309–608 and `sec_theory.tex` L358–415: Berry-phase polarization vs ∫J, the polarization quantum, and the RMG Berry-phase hook. Class (i)/(iv).
   - Fix Φ = +E·r and χ = −r·A, ε = 1 + 4πiσ/ω, SI ε₀, and the "Tr[PX]" Berry formula.
   - Relevant if the Berry-phase decision (Jerry #2 context) grows into a section.
7. `sec_implementation.tex` §3.2 L377–527 (first-step action (Δt/2)κM^kin, code order) and §3.5 L802–886 (normalization chain of the raw current trace). Reconcile with active §3 and §4 (see §3.1 and §3.5 of these notes).
8. `sec_benchmarks-cla.tex` L319–466: NV convergence matrix (64/512/4096 sites × Γ/MP) and LOPTICS notes. Useful for SI. Its 512-site row is a placeholder, and the file contains an AI remnant heading at L650.
9. Minor items:
   - `Wenchang/temp.tex` L278–447: Bloch gradient, Berry P(t), and J = dP/dt with projector terms; attribution comes only from the folder name.
   - `paper2_merge_plan.md` App. B: a kernel-form derivation of the shifted k, cleaner than the active §2.2.

**Do not recover:**
- `sec_theory_EM-jj_remaining.tex`, whose sign chain gives E = −E;
- `appendix_gauge-rules.tex`, `sec_theory_gauge.tex-bak0`, the untracked file `2`, `sec_em_interaction_blue_review*.tex` (older versions), `main-tmp*.tex`, `tmp-new/` and `paper2_main_before_merge.tex`, all of which are superseded duplicates.

**Archives**, left in place and not extracted: `paper2-bak0.tgz` and `tmp-new/paper2-new.tgz`, both Nov 18 snapshots of 8 active files.

**Discussion files.**
- `DECISIONS.md` (2026-09-24, "Approved by the author") is the only author decision. Its unit conventions are followed.
- `paper2_merge_plan.md` (Oct 29) and `paper2_jctc_review.md` (Oct 29) are unattributed AI notes; treat them as historical.
- `README.md` contains AI-editing instructions plus the PRB 77, 165104 long-wavelength quote, which is not cited.
- Suggestions from the AI notes that are still unadopted and may be worth considering:
  - the ∇_kĤ_k current (item 1);
  - a computational-details table;
  - timing data (see #3);
  - convergence/linearity checks;
  - a consistent kick including the nonlocal drive;
  - reporting NV peak energies;
  - condensing §2.1 (finite-q/magnon material);
  - abstract grammar.

## 6. What Jacek should inspect

1. **§1, fourth paragraph:** the new parallelization wording and its blue JERRY note.
2. **Fig. 2(d):** labels and caption. Decide the TDDFT/DFT ↔ RMG/Octopus attribution, then update the caption and remove the blue notes.
3. **§2.5:** the neutral kick sentence. Also take question §3.1 to Wenchang.
4. **§4.2 hBN:** the reworded Zhang/Wirtz sentence.
5. **§5.1:** the NV-512 definition.
6. **§1 roadmap and §2 intro:** the corrected section references.
7. Decide whether to fix the typo list in §3.6 now or in the split session.
