# Exam Profile — Microeconomics III (HSG 4,202)

Distilled from the two most recent finals — `Material/mock-exams/2024_final_exam.html` (38 graded Q, 40 pts) and `Material/mock-exams/Quiz_ 2025 final exam.html` (Canvas export; 42 graded Q, 41 pts, with `2025_final_supplementary.pdf` as the printed scenario handout) — plus the 11 weekly Canvas review quizzes (now distributed one per module under `Material/modules/`) and the course handout (`Material/modules/01-foundations/M3_01_course_handout.md`). This file describes the exam itself; how each skill *uses* it lives in each skill's own `SKILL.md`.

<course_identity>
- **Course:** Microeconomics III, code 4,202 (HSG) — a **decision-theory / information-economics** course ("continuation of Micro I & II; focus is on information economics"), organized in three arcs: **A. choice under uncertainty → B. learning → C. multi-agent interactions**. The "Micro III" name is misleading — there is *no* price-theory / consumer-producer microeconomics on the exam.
- **Instructor:** Prof. Michèle Müller-Itten (michele.mueller-itten@unisg.ch); TA Pavel Ilinov.
- **Term:** Spring 2026. **Exam date: 2026-06-15.**
- **Exam logistics** (course handout p6 + the 2025 exam's own instructions): **central, digital (Canvas / learning.unisg.ch), closed-book, 120 minutes.** Permitted aids: **one double-sided, handwritten A4 note sheet** + a **TI-30-series calculator**. **No formula sheet is provided.** Scratch paper is supplied on site and destroyed after. The final is **75%** of the course grade (graded homeworks 15%, course-prep modules 10%).
- **Source material:** "No compulsory textbook; the exam is based entirely on the lectures and self-study material (slides, modules, homeworks, in-class discussions)." Closest external reference: **Bonanno, *Decision Making* and *Uncertainty, Risk and Information: An Economic Analysis*** (free on the author's website, with video lectures and worked exercise solutions) — the best single supplement for this course's exact treatment. Kreps, *Microeconomic Foundations I & II* and MWG for depth.
- **Scope (12 lectures → 11 slide decks in `Material/modules/`):** 1 intro/foundations · 2 lotteries & expected utility · 3 estimation/elicitation & stochastic dominance · 4 preference over risk (risk attitudes) · 5 belief updating (Bayes) · 6 value of information · 7 social learning · 8 risk sharing & insurance · 9 adverse selection · 10 signalling · 11 moral hazard · 12 information design (persuasion). **NOTE:** the moral-hazard deck (lecture 11) is **not present** in the workspace — see the modules index. Slide-deck numbering and lecture numbering diverge slightly around risk/elicitation; the deck files (`M3_03_RiskTolerance`, `M3_04_elicitation`) are authoritative for folder mapping.
</course_identity>

<the_exam_in_one_paragraph>
A **Canvas, computer-administered, auto-graded** exam of ~**38–42 questions** worth ~**40 points**, **120 minutes**, in **4 parts**. **Part I** (~15–17 Q) is a run of **independent conceptual questions** — mostly **True/False** definition-boundary traps, some 3–4-option MCQ, concept-label MCQs ("this is an example of [moral hazard]"), and a few one-shot numeric items. **Parts II–IV** are **named-agent scenario chains**: a storyline is set up once (and reproduced on a printed handout), then 6–15 questions build on it **sequentially, reusing earlier numeric results**, mixing numeric entry, dropdown comparative-statics, MCQ, and the occasional "select all that apply" checkbox. Weighting is fine-grained (0.2–3.5 pts/question); no single item exceeds ~9% of the exam. **This is not an essay exam** (the previous profile, which described four essay questions at 25% each, was carried over from a different course and is void).
</the_exam_in_one_paragraph>

<the_past_exams>
The two most recent finals are near-identical in shape — use them as the primary templates.

| | 2024 final | 2025 final |
|---|---|---|
| Graded questions | 38 | 42 (+ 18 optional "show calculation" boxes) |
| Total points | 40.0 | 41.0 |
| Part I (independent) | Q1–Q15 conceptual | Q1–Q17 conceptual |
| Part II | Seraina — vNM utility calibration (dancing) | Monopolist — product quality, warranty signalling |
| Part III | Information cascade — *Fabio* | Information cascade w/ costly signals — *Alex / Beth / Cade* |
| Part IV | Grading policy — moral hazard / mechanism design | Insurance — deductible choice — *Edna / Seymour* |

Point buckets (2025 graded): 0.5 pt ×13, 1 pt ×23, 1.5 pt ×1, 2 pt ×5.
</the_past_exams>

<question_structure>
**Part I — standalone "definition-boundary" probes.** Independent, terse, ~1 pt, each testing the *exact edge* of a definition or theorem, phrased to trap a plausible misconception. The single most common type is **2-option True/False**. Real examples (verbatim, trimmed):
- *"If ⋆ is a transitive binary relation over X, then x⋆y and z⋆y implies x⋆z."* → **False** (direction-of-transitivity trap). [2024 Q1]
- *"A complete binary relation ⋆ over X is one where there exists some x∈X such that x⋆y for all y∈X."* → **False** (completeness ≠ existence of a maximal element). [2024 Q2]
- *"If E[u(x)] and E[v(x)] represent the same preferences, the Arrow-Pratt measure of absolute risk-aversion under u equals that under v."* → affine-invariance trap. [2025 Q4]
- *"An insurance company covers travel cancellations in a pandemic. By the Law of Large Numbers their yearly payouts are close to the average…"* → **False** (LLN fails under correlated/aggregate risk). [2024 Q14]
- Concept-label MCQ: *"Which is the most direct example of Asymmetric Information?"*; *"…this is an example of [Moral Hazard]."*
- A few numeric one-offs: risk premium of a two-outcome lottery under u(x)=√(x+100); the number of elements in the power set of A={a,{b,c},d}; risk premium under ln utility with the explicit instruction *"do not assume narrow bracketing."*

**Parts II–IV — named-agent scenario chains.** One scenario, then a forward-dependent chain. The defining feature: **later questions reuse earlier numeric answers**, so an early slip cascades. Representative chains:
- *Insurance (2025 Part IV):* Edna, u(m)=ln(m), wealth 300, loss 240 w.p. 0.25, premium h, deductible d → build the wealth lottery (dropdowns) → insurer profit (MCQ) → optimal deductible for h=60−0.25d (numeric) → risk-loving friend Seymour's optimal deductible → re-solve for h=120−0.5d → *"if Edna's wealth rises, her optimal deductible [increases / decreases / constant], because her utility exhibits [decreasing / increasing / constant] absolute risk aversion"* (dropdown) → moral-hazard label (MCQ).
- *Information cascade (2025 Part III):* two states, signal accuracy q=4/7, signal cost c=0.01 → willingness-to-pay for a signal → Beth / Cade buy-or-not (dropdowns) → *"the probability a cascade has started by the third agent is [0 / 3/7 / 4/7 / (4/7)²+(3/7)² / 1]"* (dropdown).
- *Signalling (2025 Part II):* monopolist, reliable vs unreliable product → customer valuations (numeric) → price under observable vs unobservable type (MCQ) → "asymmetric information" label → separating warranty prices → *"a separating signalling equilibrium exists for these values of c"* (checkbox, 7 options) → consumer-surplus comparison (dropdown).
</question_structure>

<question_types>
Approximate frequency (pooled across the two finals): **~40% numeric entry · ~40% MCQ / True-False · ~15% dropdown · ~5% checkbox.**
- **True/False (2-option):** the workhorse of Part I — definition-boundary traps. No "all/none of the above."
- **MCQ (3–4 options):** risk-attitude classification; candidate prices / certainty-equivalents; concept labels.
- **Numeric entry:** a single number, **≥3 significant figures**, graded on a **tolerance band** (e.g. accepts [0.0130, 0.0132]). Each is shadowed by an **optional free-text "show your calculation" box** that earns **no direct credit** — partial credit only if the number is wrong, so don't over-invest in it.
- **Dropdown (multi-blank):** comparative statics ("optimal deductible [increases/decreases/constant] because [DARA/IARA/CARA]") and structured fill-ins — one prompt, several inline `[Select]` menus.
- **Checkbox (select-all):** "the equilibrium exists for which values of c?" — partial-correct selections are penalized, so these are deceptively costly.
- **Not used:** matching, essay, long free-response.
</question_types>

<topic_coverage_and_hotspots>
Decision theory + information economics. Emphasis (pooled finals + the 11 review quizzes); `[core]` = high-frequency, must be solid; `[satellite]` = low-yield, safe to economize:
- **Risk attitudes** — risk aversion, certainty equivalent, risk premium, Arrow-Pratt, FOSD, mean-preserving spread, wealth-diagram indifference curves: **the single heaviest numeric cluster.** `[core]`
- **vNM expected utility** — the three axioms (completeness / continuity / independence), utility-index calibration, affine invariance; an **independence-axiom violation appears on both finals.** `[core]`
- **Preferences & relations** — transitivity, completeness, power sets: Part I staple (~3–4 T/F), cheap points. `[core]`
- **Social learning / information cascades** — a **full scenario on *both* finals**: high-weight and reliable. `[core]`
- **Bayesian updating + value of information** — willingness-to-pay for a signal, posteriors: 2024 III + 2025 III + review quiz 6. `[core]`
- **Insurance** — full vs partial, deductibles, menus, profitability: 2025 IV + review quiz 9. `[core]`
- **Asymmetric information / adverse selection ("lemons")** — one scenario + several Part-I labels. `[core]`
- **Signalling** — warranty as signal, separating equilibria: 2025 II. `[core]`
- **Moral hazard** — concept-label MCQ on both finals + the insurance-precaution question. Recurring but **light** (labelling, not a full scenario). `[core-lite]`
- **Mechanism design / optimal contracts** — grading-policy scenario: 2024 IV (appears once). `[core-lite]`
- **Bayesian persuasion (information design)** — only light Part-I conceptual T/F (2024 Q13). `[satellite]`
</topic_coverage_and_hotspots>

<answer_mechanics>
- **Clean inputs, messy intermediates, tolerance-graded outputs.** Setups use tidy numbers (0.25, 0.75, 4/7; ln, √); answers are genuinely irrational decimals reported to 3 sig-figs (risk premium ≈ 0.0131; posterior ≈ 0.941; WTP ≈ 0.450). A **TI-30 calculator is required** (real ln / √ / division).
- The **A4 handwritten note sheet must carry the working formulas** — Bayes rule, certainty-equivalent / risk-premium definitions, Arrow-Pratt, FOSD / MPS conditions, insurance FOC, separating-equilibrium conditions. There is no provided formula sheet.
- **Forward-dependent chains:** guard the early steps of each Part II–IV scenario; later items reuse those numbers.
</answer_mechanics>

<grading_rubric>
Objective and auto-graded — **no essay / intuition component.** Numeric answers are tolerance-banded; checkbox "select-all" penalizes wrong inclusions; the optional calc boxes give partial credit only when the numeric answer is wrong. Fine-grained per-question weighting (0.2–3.5 pts) means a single stumble is cheap, but the long scenario chains mean an early arithmetic error can propagate through several later questions.
</grading_rubric>

<solid_vs_acing>
For a **solid (not perfect), time-constrained** result — the user's stated goal:
- **Must-bank (~40% floor):** Part I definition T/F + concept-label MCQs (fast, 1 pt, pure precision), and the opening computations of each scenario (certainty equivalent, risk premium, Arrow-Pratt, wealth lottery). Lock these down first.
- **Where the hard points live:** the *middle* of each scenario chain — Bayesian updating, WTP-for-signal, insurance FOC / optimal deductible — and the end-of-chain cumulative items (overall expected utility; "probability a cascade has started"). Errors propagate here, so accuracy matters most.
- **Where to economize:** the optional "show your calculation" boxes; the 0.2–0.5 pt tail follow-ups; and Bayesian-persuasion depth (it appears only as light Part-I T/F). Comparative-statics dropdowns are usually answerable by economic reasoning (DARA → deductible falls) without redoing the algebra — high return per minute.
</solid_vs_acing>

<what_we_dont_know>
- Exact 2026 question count (2024–2025 ran 38–42; assume ~40) and whether the scenarios reuse the same named-agent families (insurance / cascade / signalling are the safe bets — each appeared across multiple years).
- The **moral-hazard lecture-11 slide deck is missing** from the workspace (the moral-hazard review quiz + homework live in `Material/modules/11-moral-hazard/`); prepare moral-hazard exam items from those, the adverse-selection / insurance material, and Bonanno.
</what_we_dont_know>
