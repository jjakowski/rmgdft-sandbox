# Paper 2 — Status File
# RMG Periodic RT-TDDFT Manuscript

## How to use this file
Fetch this file at the START of every new session before doing any work.
Update the "Current state" and "Last action" fields at the END of every session.
Push to GitHub immediately after updating.

---

## Current state

**Active files:** `paper2/paper2_main.tex` and its `\input` files (47 → 43 pages)
**Active section:** whole manuscript; revision in three batches (A, B, C)
**Last action:** Batch A (structure and corrections) written by Claude, 2026-11-18;
  awaiting review and commit by Jacek
**Next task:** Batch B (cleanup)
**Session date:** 2026-11-18

Primary code reference for implementation statements: upstream
`RMGDFT/rmgdft` develop `de216c0`; internal theory-to-code manual in
`docs/manual/` (not cited in the paper).

---

## Revision plan (agreed 2026-11-18)

### Batch A — structure and corrections (done, awaiting review)
- Appendix A (gauge rules) merged into Sec. 2.2: kernel rule + Table of
  operator classes; `appendix_gauge-rules.tex` no longer input (can be deleted).
- Sec. 2.1: finite-q / IXS / EELS / INS / ARPES material behind a switch
  `\longprobestrue` / `\longprobesfalse` in `paper2_main.tex` (long version is
  the default for collaborators); full text frozen in
  `notes/sec2_1_full_2026-11-18.tex`, standalone `notes/probes_finite_q.tex`.
  Not moved to SI, to keep it publishable later.
- Eq. (1): symmetric Fourier transform kept; rules and the e^{-iwt} sign note added.
- Sec. 2.3: trapezoidal (not midpoint) rule; P complex at Gamma.
- Sec. 2.5: n, R, alpha_abs kept (principal root, sheet conductivity for 2D);
  new paragraphs: macroscopic field (G = 0), Kramers-Kronig and the IPA/LOPTICS
  limit (Eq. sigma_ipa); dipole/current statement stated once (here).
- Sec. 3 shortened: duplicates of Sec. 2 replaced by references; Algorithm 1
  corrected; A0 = c kappa dt / 2 stated; kinetic-only kick described in one
  paragraph (positions unaffected, intensities affected); Table (step-A vs
  impulse-A) moved to Sec. 3.3 and revised with sqrt(2 pi); four-step
  procedure, time-label shift, what is plotted.
- Sec. 6: tone fix. NV section: LOPTICS pointer to Eq. sigma_ipa.
- New bib entry: Yabana-2012-transverse.

### Batch B — cleanup (next)
- Remaining broken refs: sec:current, sec:current-nlpp, sec:benchmarks,
  sec:nv-centers, tab:external-field-map; broken citations.
- Done 2026-11-18: the 9 cited entries of `references_to_verify.bib` (and
  theo-comp-chem-DBL-2022 from ../source/references.bib) moved to
  references-pap2.bib; duplicate keys Hanasaki-2023 -> Hanasaki2023 and
  JCTC-2020 -> JCTC-2020-ebeam; \bibliography now uses references-pap2 only.
- Blue text, reviewer notes (to comments), typos, notation (I, sigma, d/mu,
  k_A/k(t)), bibliography fixes, structural slips.

### Batch C — later (needs input)
- Benchmark parameter table, benzene section, NV text (vertical vs ZPL,
  active-space shift, 8-NV vs NV-x4), figure consistency; absolute results
  and kick code fix only if referees ask.

---

## Blocking questions / open issues

- Production-run settings (CPU/GPU build, tddft_tiledMM, commit) for the
  benchmarks and the NV runs; NV input file not in the repository.

---

## Recently completed sessions

### Session 2026-11-18
- Theory-to-code manual (docs/manual/, batches 1-4b) completed.
- Manuscript batch A written (see plan above).

### Session 1 (2026-04-07)
- Read and understood full project context from CLAUDE.md files
- Established theory-to-code map (see CONTEXT.md)
- Agreed manuscript structure; created restart files

---

## Files to fetch at session start

### Every session (mandatory, in this order)
```
python3 /home/claude/fetch_github.py "Manuscript/STATUS.md" explore
python3 /home/claude/fetch_github.py "Manuscript/CONTEXT.md" explore
python3 /home/claude/fetch_github.py "Manuscript/DECISIONS.md" explore
python3 /home/claude/fetch_github.py "Manuscript/notation.tex" explore
python3 /home/claude/fetch_github.py "Manuscript/paper2/[active section file]" explore
```

### Manuscript writing session (add to mandatory list above)
```
# If working on style or structure questions, also fetch paper 1 as style reference:
python3 /home/claude/fetch_github.py "Manuscript/source/paper1_main.tex" explore
```

### Code inspection session (add to mandatory list above)
```
# Fetch CLAUDE.md files for full worktree and branch context:
python3 /home/claude/fetch_github.py "CLAUDE.md" explore

# Fetch specific TDDFT source files from develop (canonical implementation):
python3 /home/claude/fetch_github.py "TDDFT/RMG_TDDFT/RmgTddft.cpp" develop
python3 /home/claude/fetch_github.py "TDDFT/RMG_TDDFT/CurrentNlpp.cpp" develop
python3 /home/claude/fetch_github.py "TDDFT/RMG_TDDFT/VecPmatrix.cpp" develop
python3 /home/claude/fetch_github.py "TDDFT/RMG_TDDFT/HmatrixUpdate.cpp" develop
python3 /home/claude/fetch_github.py "TDDFT/ELDYN/Magnus.cpp" develop
python3 /home/claude/fetch_github.py "Headers/rmg_tddft.h" develop

# IMPORTANT: use develop branch for code verification, not explore.
# explore may contain Jacek's annotations and exploratory changes.
# Always check: git diff origin/develop  before using explore code as reference.
```

### Restart prompt template
Paste this at the start of a new session:

  I am continuing work on the RMG periodic RT-TDDFT manuscript (paper 2,
  follow-up to Jakowski et al. JCTC 2025). Please fetch and read these files
  from GitHub repo jjakowski/rmgdft-sandbox, branch explore, using the
  fetch_github.py script:
    Manuscript/STATUS.md
    Manuscript/CONTEXT.md
    Manuscript/DECISIONS.md
    Manuscript/notation.tex
    Manuscript/paper2/[active section file]
  After reading, summarize in 3-4 sentences: what the project is, where we
  are, and what the immediate next task is. Then we will proceed.
  Today we are working on: [specific section/task].

  For code inspection sessions, also add:
    CLAUDE.md  (explore branch)
    TDDFT/RMG_TDDFT/[relevant file]  (develop branch)
