---
name: exam
description: "Generate a full mock final matching Prof. Müller-Itten's Microeconomics III format: a Canvas-style, mixed-format, auto-graded exam (~38–42 questions, ~40 pts, 120 min, 4 parts) — a Part I run of standalone conceptual items (mostly True/False boundary traps + concept-label MCQ + a few numerics) followed by 2–3 named-agent scenario chains (Parts II–IV) with forward-dependent numeric / dropdown / MCQ / checkbox steps. Use whenever the user says '/exam', asks for an exam simulation, mock exam, mock final, or full exam-style practice. Also triggers on 'simulate the exam', 'exam practice on [topic]', 'mock test', 'full final'. Distinct from /quiz (single-topic MCQ recognition) and /exercise (deep proof drilling)."
---

# /exam — Exam Simulator (Microeconomics III)

Generate a full mock final matching **Prof. Müller-Itten's** real Canvas exam, then save to `outputs/exams/`.

This is **not** an essay exam. The real final (per `docs/EXAM_PROFILE.md`, distilled from the 2024 and 2025 finals) is a **digital, auto-graded, mixed-format** test:

- **~38–42 questions**, **~40 points**, **120 minutes**, **4 parts**, fine-grained weighting (0.2–3.5 pts; mostly 0.5/1 pt, a few 2–3.5 pt capstones; no item exceeds ~9% of the exam).
- **Part I** — ~15–17 **standalone** conceptual items: mostly **2-option True/False** definition-boundary traps, some 3–4-option MCQ, **concept-label MCQ** ("this is an example of [moral hazard]"), and a few one-shot numerics.
- **Parts II–IV** — **2–3 named-agent scenario chains**: one storyline set up once, then **5–10 forward-dependent** sub-questions that **reuse earlier numeric answers**, mixing numeric entry, dropdown comparative-statics, MCQ, and the occasional select-all checkbox.

Use it late in the study cycle for fluency under time pressure — it is a self-assessment tool, not a learning tool. The HTML uses **productive-failure reveals** (each item hides its answer surface until the user clicks *Reveal*), auto-grades on a tolerance band, and emits a self-scoring summary with a JSON blob for `LEARNING_STATE.json`.

@docs/COGNITIVE_PREFS.md
@docs/OUTPUT_CONVENTIONS.md
@docs/EXAM_PROFILE.md

## Invocation

- `/exam` — full mock final (~38–42 Q): a Part I block + 2–3 scenario chains, drawing on the `[core]` topics from `docs/EXAM_PROFILE.md` (risk attitudes, vNM/EU, social learning / cascades, Bayes + value of information, insurance, adverse selection, signalling).
- `/exam <topics>` — bias the content toward the named topics/modules (e.g. `/exam insurance signalling`), keeping the same mixed Part-I-plus-chains shape.
- `/exam L2` or `/exam L3` — set the **difficulty level** (see Design Rules → Difficulty). Default is **L1 (exam-level)**.
- A **focused drill** (`/exam <one topic> short`) may run fewer questions (e.g. one chain + ~8 Part I items); the builder will warn but still build.

---

## Workflow

### Phase 0 — Read context

The three `@import`s above are already in context. Also:
- `docs/LEARNING_STATE.json` — topic `level`s and `weak_spots`; use these to pick the **trickiest defensible angle** per topic (lean Part I traps and chain mid-steps on the recorded weak spots). The exam-frequency emphasis: **risk / EU / social-learning / insurance are heavy; persuasion is light**.
- For any topic in scope, calibrate at the **topic level** from EXAM_PROFILE + LEARNING_STATE. **Do not deep-read slides** — the profile's verbatim example items are your style anchors. Only open a specific `Material/modules/<N>/` file (with the PNG-fallback rule from the root `CLAUDE.md`) if you need to pin one exact numeric setup.
- **Past finals** live in `Material/mock-exams/` (2024 + 2025) and are distilled in `EXAM_PROFILE`; each module folder also holds its **graded homework(s)**. Use them as structure anchors for the Part-I traps and the scenario chains — **never copy a question verbatim**; reproduce the *shape*, not the content.

### Phase 1 — Plan the blueprint

Sketch the exam: the Part I item mix and the 2–3 scenario chains (named agent + topic each). Keep the chains drawn from the reliable scenario families (**insurance / information cascade / signalling** each recurred across years; vNM-calibration and value-of-information are also safe).

### Phase 2 — Confirm scope

State the blueprint and **wait for "go" or revisions**. Example:

> Generating a full mock final — Micro III format: ~40 questions, ~40 pts, 120 min, 4 parts.
> - **Part I** (~14 items): True/False boundary traps on relations/completeness, Arrow–Pratt affine-invariance, LLN-under-correlated-risk, FOSD/SOSD; concept-label MCQ (adverse selection vs moral hazard); 2 one-shot numerics (risk premium, power-set count).
> - **Part II — vNM calibration (Seraina):** elicit a utility index from indifferences → affine-invariance check → certainty-equivalent numeric.
> - **Part III — information cascade (Alex / Beth / Cade):** signal accuracy $q$ → WTP-for-signal → buy-or-not dropdowns → "probability a cascade has started" dropdown.
> - **Part IV — insurance / deductible (Edna):** wealth lottery → insurer profit → optimal deductible → DARA comparative-statics dropdown → moral-hazard label.
>
> Difficulty L1 (exam-level). Ready, or adjust?

### Phase 3 — Author the JSON

Write the payload per the **JSON Schema** below. Apply every Design Rule. Build the chains **answer-first**: fix the storyline's clean parameters, solve the whole chain yourself, and only then write the stems — this is the only way to guarantee forward-dependent steps stay consistent and intermediate numbers stay clean.

### Phase 4 — Self-audit (mandatory before build)

Print the audit **verbatim** in chat. Every box must check.

```
## Exam Audit

### Format fidelity (real Micro III exam, NOT essay)
- [ ] Total questions ≈ 38–42 (a declared focused drill may be fewer)
- [ ] Total points ≈ 40; per-item weights fine-grained (0.2–3.5 pts; mostly 0.5/1); no item > ~9%
- [ ] exam_info.total_points equals the sum of per-item points
- [ ] Exactly 4 parts: Part I standalone + Parts II–IV scenario chains
- [ ] Part I is ~15–17 STANDALONE items (no shared storyline between them)
- [ ] Part I is True/False-dominant, plus concept-label MCQ and a few numerics
- [ ] 2–3 named-agent scenario chains; each chain has 5–10 forward-dependent steps
- [ ] aids strip present: A4 handwritten sheet + TI-30 calculator + no formula sheet
- [ ] total_minutes = 120

### Item types (all five live and correctly typed)
- [ ] tf      → "answer" is exactly "True" or "False"
- [ ] mcq     → 3–4 choices, single "correct" letter, each choice has a "defense"
- [ ] numeric → clean inputs; "answer" + tolerance band; ≥3 sig-fig target
- [ ] dropdown→ every {{blank_id}} placeholder present in stem; each answer ∈ options
- [ ] checkbox→ "correct" is a list; used sparingly (≤2 across the exam)

### No-tells (answer key gives nothing away — **report** the value, don't just tick)
- [ ] **T/F balance** — count True vs False across all `tf` items and report the split (e.g. "4 True / 4 False = 50%"). Target ~40–55% True; never all-False.
- [ ] **Determiner balance** — confirm ≥1 TRUE statement uses an absolute determiner (always/never/only/any) and ≥1 FALSE uses a soft one (can/may/sometimes); report one example of each.
- [ ] **Length parity** — confirm no MCQ key is the longest/most-qualified option; report any item where the correct option is >~30% longer than the mean distractor (and fix it).
- [ ] **Distractor plausibility** — every distractor `defense` names a specific real misconception (≥15 chars, not generic); report any you rewrote.
- [ ] **Numeric-MCQ** — where options are numbers, the key is neither the roundest nor the median value; distractors are plausible-error values.
- [ ] **Position** — did NOT hand-place keys in a fixed slot (the builder shuffles non-numeric MCQ/checkbox and sorts numeric ones); marked any **non-numeric** ordered MCQ `"ordered": true`.

### Scenario chains (the defining feature)
- [ ] Each chain: ONE named agent, ALL parameters stated once in `setup`
- [ ] Later steps genuinely REUSE earlier numeric answers (forward-dependent)
- [ ] The setup carries a clean type declaration of every object (utility index,
      belief vector, wealth lottery, signal accuracy) per COGNITIVE_PREFS
- [ ] Early-step explanations flag the carried number in a <div class="carry">…</div>
- [ ] A mid-chain comparative-statics dropdown is answerable by economic reasoning
      (e.g. DARA → deductible falls) without redoing the algebra

### Numbers (clean in, tolerance out)
- [ ] Setups use tidy inputs (0.25, 0.75, 4/7; ln, √); NO ugly intermediates —
      if an intermediate is ugly, the setup was redesigned, not the band loosened
- [ ] Numeric answers reported to ≥3 sig figs; tolerance band is tight but real
- [ ] Every numeric is solvable on a TI-30 (ln / √ / division) — no matrix inversion,
      no calculus that needs more than a derivative set to zero

### Content scrub (decision theory / information economics ONLY)
- [ ] Zero Macro/growth content: no Solow, Cozzi, MRW, golden rule, efficiency
      wages, convergence, R&D, open-economy. No "essay / 25% / ~20 min per Q".
- [ ] Topics drawn from the 12-module Micro syllabus; weighting matches
      EXAM_PROFILE hotspots (risk/EU/social-learning/insurance heavy; persuasion light)
- [ ] Nothing requires material beyond the slides/modules/homeworks

### Anti-patterns (must all be ABSENT)
- [ ] No vague or unnamed agents ("a consumer", "an agent" in a chain) — chains name people
- [ ] No open-ended / essay / "discuss in detail" prompts
- [ ] No dirty intermediate numbers
- [ ] No "this resembles which concept?" loose-analogy items
- [ ] No question copied verbatim from the 2024/2025 finals — re-skin with fresh
      numbers and names (the profile examples are STYLE anchors, not a question bank)

### Technical
- [ ] JSON parses; LaTeX backslashes doubled
- [ ] All question IDs unique across the whole exam
- [ ] data-correct / tolerance values are internally consistent with the explanation
```

### Phase 5 — Build

```powershell
$tmp = Join-Path $env:TEMP "exam_payload.json"
# (write the JSON payload to $tmp)
python tools/build_exam.py $tmp outputs/exams/<slug>_<YYYY-MM-DD>.html
```

The builder prints **WARNINGS** for: duplicate IDs, fewer than ~32 questions (real final ~38–42), no scenario chains, empty stems/explanations, a checkbox whose `correct` isn't a list, an empty/inverted numeric band, a dropdown blank with no placeholder or an answer outside its options, a `total_points` mismatch, and the **no-tells** dimensions — T/F imbalance, an over-long correct option, a vague/missing distractor `defense`, a banned all/none option, a numeric-MCQ whose key is the median or roundest value, a trivial or over-frequent checkbox, and a numeric-light type mix. Resolve every warning (or justify it — e.g. a deliberately short focused drill).

### Phase 6 — Smoke-check the output

Confirm: the Part headers render, Part I shows standalone cards, each chain renders as one `chain-block` with its named setup and forward-dependent steps, and all item types that appear actually render their widget (T/F + MCQ choices, the numeric input box, the dropdown menus, the checkbox squares). Spot-check that a couple of numeric bands bracket the value stated in the explanation.

### Phase 7 — Update LEARNING_STATE.json

When the user reports having **completed** an `/exam` simulation (they paste back the summary JSON), advance every covered topic by one level (capped at `mastered`), via the planned `tools/state.py` helper — never read-modify-write the whole file into context. **Never downgrade.** Use the per-topic score to decide promotions: a topic the user aced advances; a topic they missed holds.

---

## Design Rules

### R-structure: Part I block, then named-agent chains

The exam body is an ordered list of **parts**. Part I holds standalone items; Parts II–IV each hold (typically) one scenario chain. Match the real shape:

| Part | Content | Count | Item mix |
|---|---|---|---|
| I | Standalone conceptual probes | ~15–17 | True/False-dominant + concept-label MCQ + 2–3 numerics |
| II | Named-agent chain | 5–10 steps | numeric / dropdown / MCQ, forward-dependent |
| III | Named-agent chain | 5–10 steps | "    |
| IV | Named-agent chain | 5–10 steps | "    |

Aim for ~15 Part I items + three ~8-step chains ≈ 39 questions, ~40 pts. **Type mix** (match the real paper, exam-wide): ≈ 40% numeric, 17% True/False (still the plurality *within* Part I), 24% MCQ, 14% dropdown, 2% checkbox — the real final is **numeric-heavy**, so don't under-produce computational items.

### R-partI: standalone definition-boundary probes

Part I items are **independent** (no shared storyline), terse, ~1 pt, each testing the **exact edge** of a definition or theorem and phrased to trap a plausible misconception. The workhorse is the **2-option True/False**. Style anchors (re-skin, never copy):

- Direction-of-transitivity trap: "$x\succsim y$ and $z\succsim y$ implies $x\succsim z$." → **False**.
- Completeness ≠ existence of a maximal element. → **False**.
- Arrow–Pratt is **not** affine-invariant across two indices representing the same preferences only if you forget the second derivative scales — phrase the trap precisely. (Affine-invariance of $R_A$ across *positive affine transforms of the same index* **holds**; across two *different* representing indices it need not.)
- LLN fails under **correlated / aggregate** risk (pandemic travel-cancellation insurer). → **False**.
- Concept-label MCQ: "Which is the most direct example of **adverse selection** / **moral hazard** / **asymmetric information**?"
- One-shot numerics: risk premium of a two-outcome lottery under $u(x)=\sqrt{x+100}$ or $\ln$; size of the power set of $A=\{a,\{b,c\},d\}$.

### R-chain: named agent, forward-dependent, clean carry

Every Part II–IV scenario is **one named agent** with **all parameters stated once** in `setup`, then a chain of steps where **later steps reuse earlier numeric answers**. The defining risk is *propagation*: guard the early steps. Use the proven families:

- **vNM calibration (e.g. Seraina):** normalise an index → elicit from indifferences → affine-invariance check → certainty-equivalent / candidate-price MCQ.
- **Information cascade (e.g. Alex / Beth / Cade):** two states, signal accuracy $q$ (clean fraction like $4/7$), signal cost $c$ → WTP-for-signal numeric → per-agent buy-or-not dropdowns → "the probability a cascade has started by the third agent is [ … ]" dropdown.
- **Insurance / deductible (e.g. Edna / Seymour):** $u(m)=\ln m$, wealth $W_0$, loss $\ell$ w.p. $p$, premium $h$, deductible $d$ → build the wealth lottery (numeric/dropdown) → insurer profit $\Pi=h-p(\ell-d)$ (MCQ) → optimal deductible for a given $h(d)$ (numeric) → re-solve for a re-loaded $h(d)$ or a risk-loving friend → DARA comparative-statics dropdown → moral-hazard label MCQ.
- **Signalling (e.g. a monopolist):** reliable vs unreliable product → valuations (numeric) → price under observable vs unobservable type (MCQ) → asymmetric-information label → separating warranty prices → "a separating equilibrium exists for these $c$" (checkbox) → consumer-surplus comparison (dropdown).

In each early step's `explanation`, flag the carried number with `<div class="carry"><strong>Carry forward:</strong> …</div>` so the user can self-check the cascade.

### R-types: the five item widgets

| `type` | Use | Key fields |
|---|---|---|
| `tf` | Part I boundary traps (dominant) | `statement`, `answer:"True"|"False"` |
| `mcq` | Concept labels, risk-attitude class, candidate CE/price | `choices[]` (each with `defense`), `correct` letter |
| `numeric` | One-shot numerics; every quantitative chain step | `answer`, `tolerance` or `band:[lo,hi]`, optional `unit` |
| `dropdown` | Comparative-statics & structured fill-ins | `stem` with `{{id}}` placeholders, `blanks[]` |
| `checkbox` | "exists for which values?" select-all | `choices[]`, `correct` list — use **sparingly** |

Each `mcq`/`checkbox` choice carries a `defense` — *why a partial-understander picks it* — revealed after answering (this is the diagnostic value). Each item carries an `explanation` (HTML, shown on commit), and may use `<div class="key-result">…</div>` for a final formula/answer.

### R-numbers: clean in, tolerance-banded out

Setups use **tidy** numbers (0.25, 0.75, $4/7$; $\ln$, $\sqrt{\cdot}$). Outputs are genuinely irrational decimals reported to **≥3 sig figs** with a **tight tolerance band** (risk premium ≈ 0.0131 band [0.0130, 0.0132]; posterior ≈ 0.941). The student has a **TI-30 and an A4 handwritten sheet but no formula sheet** — so every item must be solvable with `ln / √ / ÷` and a remembered formula. **If an intermediate result is ugly, redesign the setup — never just widen the band.** Bake these constraints into the prompts implicitly (clean parameters), not as instructions to the student.

### R-difficulty: L1 / L2 / L3 (twist, not dirt)

| Level | What changes | What never changes |
|---|---|---|
| **L1** (default) | Exam-level: the mix and difficulty of the real finals. | — |
| **L2** | More edge cases and conceptual twists — subtler Part I traps, an extra "why" turn in a chain, a comparative-static that reverses under a regime change. | **NOT dirtier numbers.** Inputs stay clean. |
| **L3** | Simpler setups, more stem guidance (state the relevant formula's name, give an intermediate), shorter chains. | Still real exam *types* and tolerance grading. |

Difficulty is a **conceptual** dial, never an arithmetic-mess dial.

### R-anti-patterns: forbidden

- **Vague / unnamed agents** in a chain ("a consumer", "an agent") — chains name people.
- **Open-ended / essay / "discuss" prompts** — every item is auto-gradable.
- **Dirty intermediate numbers.**
- **Material beyond the slides / modules / homeworks.**
- **Verbatim reuse** of any 2024/2025 final question — re-skin with fresh names and numbers.
- **"Resembles which concept?" loose analogies** — concept-label MCQs name a concrete scenario and ask for the *exact* term, never a fuzzy resemblance.

### R-no-tells: the answer key gives nothing away

A mock is useless for practice if a test-wise student can pick answers from *form* instead of *content*. The builder removes the one tell a model cannot reliably self-fix: it **deterministically shuffles non-numeric `mcq`/`checkbox` options (≥3 of them) and remaps the key, and sorts numeric-option MCQs ascending** (`dropdown` menus stay in your order). So **never hand-place the correct answer in a fixed slot** — author options in any natural order and let the build step neutralize position. Use `"ordered": true` only on a **non-numeric MCQ/checkbox whose choices have an intrinsic order** (e.g. low / medium / high) to stop the shuffle; you do *not* need it on dropdown comparative-statics menus (never shuffled) or numeric ladders (always sorted). You own the rest, and the builder *warns* on each:

- **R-no-tells-tf** — across all True/False items, keep True at ~40–55%. A slight-False lean is fine; **all-False is itself a tell** (a student who always guesses "False" aces an all-False paper). Author a genuine mix of true and false claims.
- **R-no-tells-determiner** — the over-strong quantifier is the trap mechanism ("…it **always** also is transitive"), which is good style. But write **at least one absolute-determiner statement that is TRUE** and **one soft-determiner statement that is FALSE**, so "always/only ⇒ False, can/may ⇒ True" never predicts the answer. *(True example: "A continuous preference over a compact set of lotteries **always** admits a certainty equivalent.")*
- **R-no-tells-length** — write every option to comparable length and specificity; the correct one must not be the longest or the only carefully-hedged one. If the key needs a caveat to be true, give a distractor an equally-specific caveat. *(Why: "pick the longest / most-qualified option" is the cheapest test-wiseness heuristic and the easiest detector.)*
- **R-no-tells-distractors** — every distractor's `defense` names a *specific, real misconception* a Micro-III student holds ("reads completeness as guaranteeing a maximal element"; "confuses absolute with relative risk aversion"). A generic defense ("a plausible-looking option") signals a throwaway distractor — rewrite the **distractor**, not the defense.
- **R-no-tells-numeric** — build numeric-MCQ distractors as outputs of *named* errors (sign flip, factor-of-2, a dropped term, variance-for-SD). The correct value must be neither the roundest option nor reliably the middle of the spread.

Resolve every no-tells warning the builder prints. Position is the one tell you *cannot* reintroduce — it is fixed mechanically.

### R-no-hints / reveal model

Like `/quiz`, the exam uses **productive-failure reveals**: each card hides its choices/input behind a *Reveal* button so the user commits to thinking first; on answering, the explanation and per-choice defenses surface. There is **no progressive hint chain** (that is `/exercise`). The self-scoring summary at the end mirrors the real exam's objective, tolerance-graded feedback.

---

## JSON Schema

```json
{
  "title": "Mock Final — Risk, Learning & Insurance",
  "meta": "Microeconomics III (4,202) — full mixed-format simulation — 2026-06-03",
  "exam_info": {
    "total_minutes": 120,
    "total_points": 40,
    "format_note": "Canvas-style, closed-book, auto-graded. 4 parts: standalone conceptual items, then named-agent scenario chains with forward-dependent steps."
  },
  "aids": [
    "one double-sided handwritten A4 note sheet",
    "TI-30-series calculator",
    "no formula sheet provided"
  ],
  "body": [
    {
      "part": "I",
      "name": "Conceptual",
      "blurb": "Standalone definition-boundary probes and concept labels.",
      "items": [
        {
          "id": 1,
          "type": "tf",
          "topic": "binary relations",
          "points": 1,
          "statement": "If $\\succsim$ is a complete binary relation over $X$, then there exists $x\\in X$ with $x\\succsim y$ for all $y$.",
          "answer": "False",
          "explanation": "<p><strong>False.</strong> Completeness only makes every pair comparable; a maximal element also needs transitivity (finite $X$) or a compactness argument.</p>"
        },
        {
          "id": 2,
          "type": "mcq",
          "topic": "asymmetric information",
          "points": 1,
          "stem": "Only sellers of bad used cars trade at the pooled price. This is most directly an example of:",
          "choices": [
            {"letter": "A", "text": "Moral hazard", "defense": "conflates hidden type with hidden post-contract action"},
            {"letter": "B", "text": "Adverse selection", "defense": "correct — bad types self-select pre-trade"},
            {"letter": "C", "text": "Signalling", "defense": "that is the informed party's response, not the failure"}
          ],
          "correct": "B",
          "explanation": "<p><strong>B.</strong> Hidden pre-trade type + unfavourable self-selection = adverse selection.</p>"
        },
        {
          "id": 3,
          "type": "numeric",
          "topic": "risk premium",
          "points": 1,
          "stem": "With $u(x)=\\sqrt{x+100}$ and a 50/50 lottery over $\\{0,100\\}$ (no narrow bracketing, outside wealth 0), compute the risk premium $\\pi$ to 3 sig figs.",
          "answer": 4.29,
          "tolerance": 0.05,
          "explanation": "<p>$\\mathbb{E}u=\\tfrac12\\sqrt{100}+\\tfrac12\\sqrt{200}=12.071$; CE$=12.071^2-100=45.71$; $\\pi=50-45.71=\\mathbf{4.29}$.</p>"
        }
      ]
    },
    {
      "part": "IV",
      "name": "Insurance",
      "items": [
        {
          "type": "chain",
          "scenario": "Insurance — Edna",
          "setup": "<p><strong>Edna</strong> has $u(m)=\\ln m$ and wealth $W_0=300$. With prob $p=0.25$ she loses $\\ell=240$. A contract has premium $h$, deductible $d$: end wealth is the lottery $w=(W_0-h-d,\\;W_0-h)$.</p>",
          "carry_note": "Later steps reuse the wealth lottery and the optimal deductible — an early slip propagates.",
          "items": [
            {
              "id": 30,
              "type": "numeric",
              "topic": "insurance — wealth lottery",
              "points": 1,
              "stem": "With $h=60-0.25d$ and full insurance ($d=0$), what is Edna's certain wealth?",
              "answer": 240,
              "tolerance": 0.5,
              "explanation": "<p>$h=60$, $w=300-60=\\mathbf{240}$ on the 45° line.</p><div class=\"carry\"><strong>Carry forward:</strong> 240 and $h=60-0.25d$ reappear below.</div>"
            },
            {
              "id": 31,
              "type": "dropdown",
              "topic": "insurance — DARA comparative statics",
              "points": 1,
              "stem": "Under strict loading ($d^\\ast>0$): if $W_0$ rises, the optimal deductible {{dir}}, because $\\ln$ exhibits {{ara}} absolute risk aversion.",
              "blanks": [
                {"id": "dir", "options": ["increases", "decreases", "stays constant"], "answer": "increases"},
                {"id": "ara", "options": ["decreasing", "increasing", "constant"], "answer": "decreasing"}
              ],
              "explanation": "<p>$R_A(m)=1/m$ falls in wealth (DARA): a wealthier agent self-insures more, so the deductible <strong>increases</strong>.</p>"
            }
          ]
        }
      ]
    }
  ]
}
```

### Field notes

- **`body`** is an ordered list of parts; each part has `part` (label), optional `name`/`blurb`, and `items`.
- An `item` is one of the five `type`s; a chain is `{"type":"chain","scenario":…,"setup":…,"carry_note":…,"items":[…]}`.
- **`points`** is per item (float ok); `exam_info.total_points` must equal their sum (the builder warns otherwise) and the score banner is points-based.
- **`numeric`**: give either `tolerance` (symmetric) or an explicit `band:[lo,hi]`; the reveal shows the accepted value and the band. `unit` is an optional suffix. Set `"calc_box": true` to render the real 2025 exam's optional **0-pt "show your calculation" scratch box** beneath the answer (ungraded — a partial-credit aid only; include it on the chain's load-bearing numerics).
- **`dropdown`**: put a `{{blank_id}}` token in the `stem` for each entry in `blanks`; every `answer` must be one of that blank's `options` (the builder warns otherwise).
- **`checkbox`**: `correct` is a list; partial selections score 0.
- **All `id`s unique across the whole exam.** LaTeX in `$…$` / `$$…$$` with double-backslashes in JSON.
- **No essay / `verb_pair` / `skeleton` / `model_answer` fields** — those belonged to the old Macro essay format and are gone.

---

## Pre-Build Checklist

- [ ] Confirmed the blueprint with the user (Phase 2 mandatory): Part I mix + the 2–3 named chains
- [ ] Calibrated from EXAM_PROFILE + LEARNING_STATE at the topic level (did **not** deep-read slides)
- [ ] ~38–42 questions across 4 parts; ~40 pts; `total_points` = sum of item points
- [ ] Part I standalone (~15–17, True/False-dominant + concept MCQ + a few numerics)
- [ ] 2–3 named-agent chains, each 5–10 forward-dependent steps that reuse earlier answers
- [ ] All five item types correctly typed; checkbox used sparingly; clean inputs, ≥3-sig-fig tolerance numerics
- [ ] Difficulty dial applied as a conceptual twist, not dirtier numbers
- [ ] Content is decision-theory / information-economics only — Macro scrub clean
- [ ] No anti-patterns (unnamed agents, open-ended prompts, dirty intermediates, verbatim old-exam reuse, loose analogies)
- [ ] Type declarations stated for every math object in setups (per COGNITIVE_PREFS)
- [ ] Audit printed verbatim; every box checked
- [ ] JSON parses; built via `python tools/build_exam.py <tmp.json> outputs/exams/<slug>_<YYYY-MM-DD>.html`; all builder warnings resolved
