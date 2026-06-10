# Microeconomics III — Course Overview

HSG 4,202, Prof. Michèle Müller-Itten (TA Pavel Ilinov), Spring 2026. A continuation of Micro I & II; **the focus is information economics**, in three arcs: **A. choice under uncertainty → B. learning → C. multi-agent interactions**. Exam 2026-06-15 — see `docs/EXAM_PROFILE.md`.

**Each module folder is self-contained by content:** slide deck + its review quiz (`<N>_ Review_*.htm`) + the homework(s), tutorial, and reading centered on that topic + a `CLAUDE.md`. So "do a lecture / quiz / exercise on module N" finds everything in `modules/<NN>-*/`.

## The 12 lectures → module folders

| Module folder | Deck | Topic | Also holds (by content) | Exam role |
|---|---|---|---|---|
| `01-foundations` | M3_01 | sets, relations, preferences, rationality, utility representation | quiz 1 | core — Part I T/F traps |
| `02-expected-utility` | M3_02 | vNM axioms, lotteries/simplex, EU as scalar product, Allais | quiz 2, **HW1**, **tutorial wk1**, **Gilboa vNM + independence** | **core (heavy)** |
| `03-risk-tolerance` | M3_03 | risk aversion, CE, risk premium, Arrow-Pratt, CARA/DARA | quiz 3, **HW2**, **tutorial wk2** | **core (heaviest numeric)** |
| `04-elicitation` | M3_04 | estimation/elicitation + FOSD/SOSD, MPS | quiz 4, **tutorial wk3** | core |
| `05-bayesian-learning` | M3_05 | Bayes rule, sequential updating, Monty Hall | quiz 5 | core |
| `06-value-of-information` | M3_06 | value of information, costly learning | quiz 6, **HW3** | core |
| `07-social-learning` | M3_07 | social learning, information cascades | quiz 7, **HW4 + HW4_extra** | **core — on both finals** |
| `08-insurance` | M3_08 | risk sharing & insurance: wealth diagrams, deductibles | quiz 8 | core |
| `09-adverse-selection` | M3_09 | adverse selection: lemons, screening | quiz 9, **HW5** | core |
| `10-signalling` | M3_10 | signalling: warranty, separating equilibria | quiz 10 | core |
| `11-moral-hazard` | *(no deck)* | moral hazard: hidden action, principal-agent contracts | quiz 11, **HW5_extra** | core-lite (concept label + insurance scenario) |
| `12-persuasion` | M3_12 | information design / Bayesian persuasion | — | satellite (Part I only) |

## Arc / dependencies
- **A. Choice under uncertainty (M1–4):** foundations → EU → risk → elicitation/dominance. Risk (M3) builds on EU (M2); stochastic dominance (M4) builds on both.
- **B. Learning (M5–6):** Bayes (M5) → value of information (M6, which uses M5 posteriors + M2 expected utility).
- **C. Multi-agent (M7–12):** social learning (M5+M6), insurance (M3+M2), and the asymmetric-information block — adverse selection, signalling, moral hazard, persuasion — all building on Bayes + EU.

## Cross-cutting material (NOT per-module — one level up in `Material/`)
- **`../mock-exams/`** — the real 2024 & 2025 finals (span all content; the exam-format source).
- **`../M3_syllabus.pdf`** — course syllabus.

## Known gaps & quirks
- **Moral hazard (lecture 11) has no slide deck** — `11-moral-hazard/` holds its review quiz + homework only; lecture content comes from Bonanno + the adverse-selection/insurance decks.
- Folder numbers follow the **slide-deck** filenames (`M3_0X`); they diverge slightly from the lecture-plan numbering around risk vs elicitation. Each deck has an `_en.pdf` (primary, extracted) + a `_handout.pdf` (condensed, not separately extracted).
- Homeworks/tutorials span ~2-3 lectures each → filed under the dominant module with cross-references (see each module's `CLAUDE.md`).
