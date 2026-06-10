# Microeconomics III — Exam Prep Workspace

Second-brain workspace for HSG Microeconomics III (Spring 2026, Prof. Michèle Müller-Itten). Generates HTML lectures, quizzes, deep-understanding exercise sets, and exam simulations from the extracted course material.

<workspace_identity>
- **Subject:** Microeconomics III (HSG, course 4,202, Spring 2026). Despite the name, this is a **decision-theory / information-economics** course — choice under uncertainty → learning → multi-agent interactions — *not* price-theory micro. Instructor: Prof. Michèle Müller-Itten (TA Pavel Ilinov).
- **Exam:** 2026-06-15. Central, digital (Canvas), closed-book, **120 min**, **mixed auto-graded format**: Part I = standalone conceptual questions (MCQ, True/False, numeric, dropdown, checkbox); Parts II–IV = named-agent multi-step scenario chains. Permitted: one double-sided handwritten A4 note sheet + TI-30 calculator; no formula sheet. Worth 75% of the grade. Full detail in `docs/EXAM_PROFILE.md`.
- **User:** Technically literate non-developer. Values collaborative teaching over black-boxed execution. Values honest analysis over confident-sounding answers. Cross-disciplinary thinker — connect to concepts from other fields when natural. **Time-constrained, targeting a solid (not perfect) score:** core understanding deep, satellite content light, exam-format fluency prioritized over exhaustive coverage.
- **Reuse model:** This whole folder is copied per subject. Subject-specific content lives in `Material/` plus `docs/EXAM_PROFILE.md` and `docs/LEARNING_STATE.json`. Everything else (skills, tools, COGNITIVE_PREFS, OUTPUT_CONVENTIONS) stays identical across subjects.
</workspace_identity>

<operating_principles>
Four non-negotiable principles. Violating them is a regression, not a tradeoff.

1. **Simple as possible but not simpler.** No speculative features. If a workflow is used <10% of the time, cut it. *Why: complexity compounds; every unused feature is dead weight that confuses future sessions.*
2. **Project-specific only.** Every skill, tool, and config lives in this workspace. Nothing depends on plugin skills. *Why: the user will eventually delete plugin skills; nothing here should break when that happens.*
3. **Minimize user manual work.** User runs scripts, spot-checks outputs, answers practice questions and works derivations by hand. Agent does the rest. *Why: the user explicitly opted out of per-page/per-module manual annotation.*
4. **Default to retrieval, not explanation.** Generate prompts and grade answers; explanations are a secondary mode. *Why: learning-science research on the fluency illusion — passively reading AI-generated explanations feels productive but isn't. The exam rewards format-matched retrieval, so practising in the exam's formats beats re-reading.*
</operating_principles>

<on_session_start>
At the start of any session in this workspace:

1. Note the cwd. If it's inside `Material/modules/<N>/`, that module's CLAUDE.md is already in context — use it.
2. Identify the task type:
   - **Exploration / Q&A:** answer from in-context CLAUDE.mds + on-demand Reads of `Material/`.
   - **Skill invocation** (`/lecture`, `/quiz`, `/exercise`, `/exam`): the skill's SKILL.md handles loading via `@import`s.
   - **Architectural / workspace changes:** read the relevant `docs/` files first.
3. If math content is involved at any point, follow the **PNG fallback rule** below.
</on_session_start>

<global_rules>

## 1. PNG fallback for broken math

Every extracted slide deck (`Material/modules/<N>/<deck>_en.md`) has a sibling `<deck>_en.pages/p{NNN}.png` folder at ~200dpi. The PDFs were extracted **without** the formula model (it would have taken ~48h on the user's CPU), so **equations are unreliable across all decks** — they come out garbled or missing.

**Three signals that you must read the PNG before generating content that references an equation:**

<example_broken_math>
1. The extractor's own markers in the `.md`:
   `*[empty text — see .pages/p012.png]*`  or  `*[high visual content — prefer .pages/p012.png]*`
2. Scrambled / garbled tokens where an equation should be — the real equation is gone, replaced by spaced OCR fragments like
   `u ( w ) = - e x p ( - ρ w ) ... α ϕ ---=`
3. Any time the content you are generating must quote, derive, or manipulate a specific equation from the slides.
</example_broken_math>

In all three cases, Read `Material/modules/<N>/<deck>_en.pages/p{NNN:03d}.png` for that page (e.g. `Material/modules/03-risk-tolerance/M3_03_RiskTolerance_en.pages/p012.png`) before writing. Decision-theory math (Arrow-Pratt expansions, Bayes computations, insurance FOCs, simplex geometry) is exactly where this bites — never trust a scrambled equation in the `.md`.

## 2. Never write directly to `outputs/`

All study material goes through the build scripts in `tools/`. Skills generate a JSON payload describing content; Python scripts (`tools/build_<type>.py`) merge it with `tools/templates/*.html` to produce the final HTML.

*Why: the template + JSON pattern keeps token use low (no HTML boilerplate regeneration), keeps output consistent across runs, and lets templates evolve without touching past outputs.* Skills enforce this via `docs/OUTPUT_CONVENTIONS.md` — this is a discipline rule.

## 3. Read calibration before generating

Every skill that produces output `@import`s these from its SKILL.md body:
- `docs/COGNITIVE_PREFS.md` — how the user learns (subject-agnostic)
- `docs/OUTPUT_CONVENTIONS.md` — pipeline + filename/folder rules
- `docs/EXAM_PROFILE.md` — the exam's format, topics, and emphasis (Müller-Itten's mixed Canvas exam)

Each skill's own `SKILL.md` contains its style calibration (lecture format, quiz distribution, exercise hint depth, exam structure) inline — no separate config file.

*Why: shared docs cover what applies across all skills; per-skill calibration lives with the skill it calibrates.*
</global_rules>

<folder_map>
```
Micro III/
├── CLAUDE.md                    ← this file (always loaded)
├── Material/                    ← course content (PDFs + extracted .md + .pages PNGs)
│   ├── CLAUDE.md                ← pointer: modules, exams, how material is organized
│   ├── M3_syllabus.pdf
│   ├── modules/
│   │   ├── CLAUDE.md            ← course overview + 12-lecture plan + module table
│   │   ├── 01-foundations/      ← per module: slides + quiz + homework + tutorial + reading + CLAUDE.md
│   │   ├── 02-expected-utility/
│   │   ├── 03-risk-tolerance/
│   │   ├── 04-elicitation/
│   │   ├── 05-bayesian-learning/
│   │   ├── 06-value-of-information/
│   │   ├── 07-social-learning/
│   │   ├── 08-insurance/
│   │   ├── 09-adverse-selection/
│   │   ├── 10-signalling/
│   │   ├── 11-moral-hazard/     ← quiz + homework only (no slide deck — lecture 11 not provided)
│   │   └── 12-persuasion/
│   └── mock-exams/              ← real 2024 + 2025 finals (span all content; the exam-format gold)
│   (M3_syllabus.pdf — course-wide, at Material/ root)
├── docs/                        ← reference docs (loaded via @import from skills)
│   ├── COGNITIVE_PREFS.md       ← how the user learns (subject-agnostic)
│   ├── OUTPUT_CONVENTIONS.md    ← pipeline + filename/folder rules
│   ├── EXAM_PROFILE.md          ← Müller-Itten's exam format + course metadata
│   └── LEARNING_STATE.json      ← topic progression tracking (data)
├── tools/
│   ├── setup/                   ← one-time (extract_all.py, slice_textbook.py)
│   ├── build_<type>.py          ← build scripts: lecture, quiz, exercise, exam, figure
│   ├── templates/               ← HTML templates merged with JSON payloads
│   ├── figures/                 ← figure presets + library
│   └── styling/                 ← visual-test fixtures (one per skill)
├── outputs/                     ← generated material (only via tools/build_*.py)
│   ├── {lectures, quizzes, exercises, exams}/
│   └── legacy/                  ← archived pre-migration output (old .claude/output)
└── .claude/
    ├── settings.json            ← permissions
    └── skills/                  ← /lecture, /quiz, /exercise, /exam
```
</folder_map>

<skills>
Four skills live in `.claude/skills/`, each with a template + builder + fixture pipeline. All four produce HTML via `tools/build_<type>.py` into `outputs/<type>/`:

- **`/lecture`** — long-form HTML study document for a topic or module (read once as a first-pass on-ramp, then hand off to retrieval). Replaces slides + self-study modules.
- **`/quiz`** — mixed-format conceptual questions matching the exam's Part I (MCQ, True/False, numeric entry, dropdown/cloze, checkbox), with a productive-failure reveal UI.
- **`/exercise`** — deep derivation drills with progressive hints and fully-worked → faded solutions, rationed to the load-bearing core results.
- **`/exam`** — full mock exam in the **real mixed Canvas format**: a Part I block of standalone conceptual items, then named-agent multi-step scenario chains (Parts II–IV) with forward-dependent numeric / dropdown / MCQ questions.
</skills>

<navigation>
- **What the course covers:** `Material/modules/CLAUDE.md`
- **What's in a specific module:** `Material/modules/<N>/CLAUDE.md`
- **How to write output:** `docs/OUTPUT_CONVENTIONS.md`
- **How the user learns:** `docs/COGNITIVE_PREFS.md`
- **How the exam tests (and course metadata):** `docs/EXAM_PROFILE.md`
- **Per-skill style calibration:** inline in each `.claude/skills/<name>/SKILL.md`
</navigation>
