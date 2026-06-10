---
name: quiz
description: "Generate conceptual multiple-choice quizzes from course material. Use this skill whenever the user says '/quiz', asks for a quiz, wants to test their understanding, mentions wanting practice questions, or requests MCQ/multiple-choice questions on any topic. Also triggers on requests like 'test me on [topic]', 'quiz me', 'make practice questions', 'I want to check if I understand [topic]', or any request to create assessment questions from course material. Even if the user just says something like 'can you test me' or 'I need to practice', use this skill."
---

# /quiz — Quiz Generation Skill

Generate mixed-format retrieval-practice quizzes and save them to `outputs/quizzes/`.

**This quiz serves double duty.** The Micro III final's **Part I is itself objective** — independent 2-option True/False definition-boundary traps, 3–4-option MCQ, concept-label MCQ, one-shot numeric entry, and dropdown comparative-statics (see `docs/EXAM_PROFILE.md`). Parts II–IV are auto-graded numeric/dropdown/checkbox scenario chains. So a quiz is **both** a retrieval-practice tool **and** a rehearsal of the exact Part-I / scenario answer formats. Push for **format realism alongside difficulty and variety** — not difficulty alone. (`/exam` builds the full multi-part scenario simulation; `/quiz` drills the question-by-question formats and the boundary thinking.)

@docs/COGNITIVE_PREFS.md
@docs/OUTPUT_CONVENTIONS.md
@docs/EXAM_PROFILE.md

## Invocation

User says `/quiz [topic or module]` optionally with a question count (default: 15; range 10–20). A quiz may span multiple topics or focus on one.

---

## Workflow

### Step 1 — Read calibration + state

Before generating:
- The three `@import`s above are already in context.
- Read `docs/LEARNING_STATE.json` for the topic's current level (calibrates difficulty) and its `weak_spots` (these are *priority targets* — convert each weak spot into at least one question).
- Read the relevant `Material/modules/<N>/CLAUDE.md` to find which lecture/slide files cover the topic, then read those.

**Question budget is proportional to exam frequency** (EXAM_PROFILE hotspots). Spend heavily on the `[core]` clusters — **risk attitudes / certainty equivalent / Arrow-Pratt, expected utility & the vNM axioms, social learning & information cascades, Bayesian updating & value of information, insurance & deductibles, adverse selection / signalling**. Spend lightly on `[satellite]` — **Bayesian persuasion** appears only as one Part-I T/F, so at most one item. Don't over-test persuasion or under-test risk/EU.

### Step 2 — Module/topic confirmation (mandatory)

Before generating, **state which module(s) and which specific lecture/slide files you will draw from**, and ask the user to confirm. Example:

> "Generating 15 questions on **module 3 (Risk Attitudes)** from `M3_03_RiskTolerance` slides. Topics: certainty equivalent, risk premium, Arrow-Pratt ARA/RRA, DARA/CARA/IARA, affine invariance. Format mix leans Part-I-realistic (True/False clusters + concept-label MCQ + a numeric-entry). Ready?"

This catches the most damaging failure mode — silently drawing from the wrong module. If the user asked for "module 3" but the closest material is in module 4 (the deck/lecture numbering diverges around risk/elicitation — `M3_03_RiskTolerance`, `M3_04_elicitation` are authoritative), surface that mismatch *before* generating.

If the user says "go", proceed.

### Step 3 — Generate JSON

Author the JSON payload following the format in **JSON Schema** below. Apply every rule in **Question Design Rules** and **Distribution & Soft Constraints**.

### Step 4 — Answer-key self-verification (mandatory)

**AI-generated MCQ keys and distractors are confidently wrong often enough to corrupt a whole quiz.** Before building, re-derive every answer from the course material — do not trust the answer you wrote while drafting the stem.

For each question:
1. **Re-derive the correct answer from scratch** against the source slides/lecture, ignoring the `correct` field you already wrote. If your fresh derivation disagrees with the stored key, the stem, the key, or a distractor is wrong — fix it.
2. **Equation-dependent items (numeric, numeric-entry, derivation, any stem citing a formula):** the extracted `.md` equations are unreliable. Read the source `.pages/p{NNN}.png` for that page and confirm the formula, then recompute. Recompute every numeric answer on a calculator-grade basis (real `ln`, `√`, division) — these are tolerance-banded irrational decimals, not clean numbers; set the tolerance to cover legitimate rounding (typically ±0.5–1% or one unit in the 3rd sig fig).
3. **True/False items:** state to yourself the exact definitional clause that makes each statement true or false, and confirm the polarity. Direction-of-implication and affine-invariance traps are the easiest to mislabel.
4. **Dropdown comparative-statics:** verify each blank by the *mechanism* (e.g. DARA ⇒ deductible falls as wealth rises), not by what "sounds right".

If any item cannot be verified from the material, cut it or rewrite it from a part of the material you can verify. A plausible-looking wrong key is worse than one fewer question.

### Step 5 — Length-bias, stem-bias, and format-realism verification (mandatory)

Before building, verify every question:
- **Length parity (±30%)**: the correct answer's word count is within ±30% of the shortest distractor; all four MCQ choices match in length, tone, and technicality.
- **Boundary-stem check**: the stem does NOT name the concept being tested. Stems describe scenarios/symptoms/objects; choices name concepts. Bad: "What is the certainty equivalent?" Good: "A risk-averse agent is offered a 50/50 lottery over 0 and 100. The sure amount that leaves her indifferent is..."
- **Type declarations honored** (COGNITIVE_PREFS): wherever a math object appears, its type is stated — "$\pi \in \Delta X$ is a belief vector over states", "$u:\mathbb{R}\to\mathbb{R}$ is a utility index", "$p\in[0,1]$ is a scalar probability". The user's reasoning stalls on untyped symbols; this matters constantly here (lotteries on the simplex, belief vectors, signal structures, utility indices).
- **Vocabulary testing** (COGNITIVE_PREFS): the user retains mechanics but forgets *names*. Include concept-label items — describe the mechanism, ask for the name (e.g. an unobservable post-contract action → "moral hazard"). This doubles as Part-I concept-label-MCQ rehearsal.
- **Distractor-defense field present** on every choice/statement/blank-rationale (correct included). If you cannot write a one-line "why a partial-understander picks this", that choice is filler — rewrite it.
- **No type used more than ~35% of the quiz** (MTF excepted, up to 40%).

### Step 6 — Build

```powershell
# Write payload to temp, then build:
$tmp = Join-Path $env:TEMP "quiz_payload.json"
# (write JSON to $tmp)
python tools/build_quiz.py $tmp outputs/quizzes/<slug>_<YYYY-MM-DD>.html
```

`<slug>` is lowercase-hyphenated (e.g. `risk-attitudes-arrow-pratt`, `information-cascades`). The builder prints `WARNINGS:` to stderr if anything looks off (duplicate IDs, type/correct mismatch, missing figure runtime, a dropdown blank with no `{{token}}` in its stem, a numeric-entry with no tolerance). Fix and rebuild before showing the user.

### Step 7 — Update LEARNING_STATE.json

Mark covered topics: if previously `seen`, advance to `tested`. Never downgrade.

### Step 8 — Process results (next conversation)

When the user pastes the quiz JSON export into chat, parse it and update `LEARNING_STATE.json` per `docs/OUTPUT_CONVENTIONS.md` thresholds (score ≥80% twice → `mastered`, ≥70% → `practiced`, ≥50% → at least `tested`, <50% → no downgrade). Note specific subtopics missed and add them to that topic's `weak_spots` for targeted follow-up.

---

## Question Type Catalogue

Two families: **format-realism types** (mirror the exam's auto-graded inputs — lean on these for Part-I rehearsal) and **depth types** (push understanding past recognition). Pick what fits the topic — do not force one of each.

### Format-realism types (Part-I & scenario mirrors)

| Type | Mirrors | When to use |
|---|---|---|
| `mtf-cluster` | **Part-I 2-option True/False** | A shared 1–3-sentence setup + 4 statements, each independently T/F. **The single best fit for this exam** — each statement *is* a Part-I definition-boundary trap, and you get four for one stem. Use heavily. |
| `dropdown` | **Parts II–IV comparative-statics / cloze** | One stem with inline `[Select]` menus — "optimal deductible {{b1}} because utility exhibits {{b2}}". All-or-nothing scored. The exam's signature comparative-statics format. |
| `numeric-entry` | **Part-I one-shot numbers + scenario chains** | Free-text box, **tolerance-banded** (no choices). For genuinely-computed answers reported to ≥3 sig figs (risk premium, posterior, WTP). The stem must require *conceptual setup*, not arithmetic. |
| `numeric` (MCQ) | numeric, predict-then-reveal flavor | Compute a clean-number answer; choices are 4 numbers in JetBrains Mono. Use when you want the productive-failure *predict* step to bite, or when the natural distractors are revealing wrong-formula values. Otherwise prefer `numeric-entry` for realism. |

### Depth types (single-MCQ; `correct: "B"`, four choices)

| Type | When to use |
|---|---|
| `boundary` | **Highest-value.** Concept has a precise scope; test what does **NOT** follow. *"$R_A^u(x)\ge R_A^v(x)$ for all $x$. Which does NOT follow?"* (Pratt-theorem boundary.) |
| `flaw` | **Highest-value.** A plausible student argument with a subtle error; identify the wrong step. *"A student says 'an insurer covering pandemic cancellations is safe by the Law of Large Numbers' — what's wrong?"* |
| `deep-short` | One-line setup (often a small symbolic clue) whose correct interpretation requires real understanding. *"$\,\mathbb{E}[u(\tilde w)] = u(\mathbb{E}[\tilde w]) - 0.01$. What can you conclude about the agent?"* |
| `measure` | Formula/symbol shown; ask what it *represents* (not what it equals). *"In $RP \approx \tfrac12 \sigma^2 R_A(w)$, the factor $R_A(w)=-u''/u'$ is..."* |
| `bridge` | Two concepts from different modules connect **mechanically**. Always include `connection`. **The bridge must have one unambiguous answer derivable from the mechanics — never "this resembles which concept?"** |
| `graph` | Static Plotly chart in the stem with labeled points/curves (a wealth diagram with the 45° line; a statewise-utility plot with iso-EU lines; CDFs for FOSD/SOSD). Identify ("which point is full insurance?") or predict ("if $p$ rises, the zero-profit line rotates which way?"). Requires `figure`. |
| `derivation-justify` | Show a 3–5 step derivation with one step highlighted; ask which rule/assumption justifies it. Requires `derivation` + `highlight`. |
| `derivation-source` | Show a final identity; ask which derivation produces it. Choices are alternative derivation paths. |
| `derivation-why` | Show an identity; ask which mechanism makes it true (separates definitional identities from behavioral conditions). |

---

## Distribution & Soft Constraints

Calibrated to the Micro III exam shape (Part I is objective). Targets are **per 10 questions**; scale to the chosen count (default 15).

### Per-10 distribution (depth-type backbone)

| Bucket | Per 10 | Why |
|---|---|---|
| `boundary` | 2–3 | Highest-value; "what does NOT follow" is the Part-I trap. |
| `flaw` | 2–3 | Highest-value; "spot the error" trains the same precision. |
| `deep-short` | 2–3 | Symbolic-clue interpretation. |
| `measure` | 1–2 | What a formula/symbol *represents* (type-declaration practice). |
| `bridge` | 1–2 | Mechanical cross-module link, single unambiguous answer. |

These five are the conceptual backbone. **Layer format realism on top**, replacing/recasting where the topic supports it:

### Format-realism floors

1. **MTF clusters carry the quiz** — aim for **25–40%** of questions to be `mtf-cluster`. Each statement is a Part-I True/False trap; it's the user's preferred format and the highest signal-per-stem type. Don't drop below 25% unless the topic genuinely doesn't support T/F clusters.
2. **At least 1 `dropdown`** on any topic with comparative statics or a structured fill-in (insurance, risk attitudes, cascades, signalling) — it's the exam's signature scenario format.
3. **At least 1 `numeric-entry`** on any computational topic (certainty equivalent, risk premium, posterior, WTP, deductible) — rehearses the tolerance-banded answer box. Make it inversion/setup-heavy, not arithmetic.
4. **At least 1 `bridge`** — cross-topic mechanical connections are non-negotiable.
5. **At least 1 `derivation-*`** on any topic with formal results.
6. **No single type exceeds ~35%** (MTF excepted, up to 40%).
7. **1 scenario `chain`** when the topic supports forward-dependent steps (insurance, cascade, signalling, calibration) — this is the closest single-question mirror of Parts II–IV. Skip if forced.

Beyond these floors, let the topic drive the mix. **Default total: 15 questions** (range 10–20). User can override.

### Productive-failure mode (default ON)

All quizzes ship with answer surfaces hidden by default — the user sees the stem, thinks/derives, then clicks **Reveal** to expose the choices (or the input box / the dropdown menus). This is baked into the template; no JSON flag controls it. **Implication for stem writing**: every stem must be self-sufficient enough to be answered mentally or on paper *before* the options appear. Never write a stem whose meaning only resolves once the options are visible (e.g. "Which of the following best describes…" — bad; "An agent's $u$ is concave and her ARA rises with wealth. As she gets richer, her risk premium for a fixed small gamble..." — good).

---

## Question Design Rules

Every question must satisfy all rules.

### Rule 1 — Boundary, not center

Test where understanding breaks down. Instead of "What is risk aversion?", ask "An agent rejects a 50/50 win-110/lose-100 gamble at *every* wealth level. Which utility property does this pin down — and which does it NOT?"

### Rule 2 — Every distractor independently plausible

Each wrong answer is a misconception a partial-understander would pick. The mandatory `defense` field per choice documents this. Good distractor families: **sign errors** (sign of $u''$, of a covariance); **scope errors** (theorem overreach — applying Pratt's theorem globally, or LLN to correlated risks); **condition swap** (right result, wrong assumption set — FOSD conclusion stated under SOSD premises); **partial truth** (true only in a special case — "full insurance is optimal" without the fair-pricing premise); **plausible-but-flawed chain** (Bayes update that swaps prior and likelihood).

**The cross-topic-filler failure mode (don't repeat):** every distractor must live inside the topic's conceptual neighborhood — same module, related family of misconceptions. A distractor pulled from an unrelated topic (e.g. a *persuasion* term dropped into a *risk-premium* question) is filler — no one conflates them, and the question collapses to trivial elimination. Keep all four inside the family of confusions the topic actually generates.

**Never use**: obviously absurd options, joke answers, **"all of the above", "none of the above"**, "less correct" alternatives, or distractors from a different topic family.

### Rule 3 — No giveaway patterns

- **Length parity**: all choices within ±30% word count.
- **Tone/technicality parity**: same register across choices. If the correct answer carries a formula, ≥2 distractors should too.
- **Position distribution**: correct letters spread roughly evenly across the quiz; never 3+ of the same letter in a row.
- **Hedging parity**: don't make the correct answer the only one hedged ("may/under certain conditions") or the only absolute ("always/never").

### Rule 4 — Boundary-stem

Stems describe symptoms/scenarios/objects; concepts are named only in the choices. Bad: *"Define a mean-preserving spread."* Good: *"Lottery $\tilde y$ has the same mean as $\tilde x$ but every risk-averse agent prefers $\tilde x$. The relationship between them is..."* — forces recognition, not recall.

### Rule 5 — Distractor-defense field

Every choice (including the correct one) carries a `defense`. If you cannot write a one-line plausibility argument, the distractor is filler.

### Rule 6 — Conceptual default + computed answers that need setup

Default mode is conceptual. **Computed items (`numeric`, `numeric-entry`) are encouraged for format realism**, but they must require *conceptual setup*, not arithmetic.

**Banned pattern (calculator test):**
> *"With $u(x)=\sqrt{x}$, wealth 100, a 50/50 lottery over +44 and −44, compute $\mathbb{E}[u]$."* — one substitution; no understanding tested.

**Required patterns (setup / inversion):**
- *Solve-backwards*: "An agent with $u(x)=\ln x$ has certainty equivalent 96 for a 50/50 lottery over 80 and $W$. Find $W$." (Must invert the CE definition.)
- *Recover a parameter from an outcome*: "Her risk premium for a small gamble of variance 4 is 0.10. What is her absolute risk aversion $R_A$ at that wealth?"
- *Identify the dependency*: "A claimed posterior of 0.94 — which single input must it depend on that the naive 'just use the likelihood' answer ignores?" (the base rate).

The Micro exam's own numerics are tolerance-banded irrational decimals (risk premium ≈ 0.0131; posterior ≈ 0.941) computed from clean setups — mirror that: clean inputs, a real `ln`/`√`/Bayes step, a 3-sig-fig answer. **Rule of thumb**: if it can be solved by typing into a calculator without thinking, it fails.

### Rule 7 — Cross-topic connections (bridges with a single answer)

At least 1 `bridge` per quiz (more for longer ones). Bridges require a **mechanical** link — a concrete algebraic or logical connection between two modules. **The answer must be uniquely derivable from the mechanics, not from resemblance.** Forbidden: "Information cascades resemble which other concept?" Required: "In a cascade, agent 3's action is uninformative once the first two agents agreed — which *Bayesian-updating* fact makes her private signal unable to move the public posterior?" (one correct mechanism). Good Micro bridges: Jensen's inequality ↔ risk aversion ↔ SOSD; affine invariance of the utility index ↔ vNM uniqueness; DARA ↔ wealth-dependence of the deductible; LLN failure under correlation ↔ why pooling defeats independent but not aggregate risk.

### Rule 8 — Difficulty targeting

A well-prepared student should get **60–75%** on first attempt. 90%+ means too easy; <50% means it tests unseen material. Calibrate with `LEARNING_STATE.json` (escalation table below). Convert each listed `weak_spot` for the topic into at least one question.

### Difficulty escalation by LEARNING_STATE level

| Level | Style emphasis | Target score |
|---|---|---|
| `seen` | `boundary`, `measure`, easy `deep-short`, one `mtf-cluster`, easy `numeric-entry` | 65–75% |
| `tested` | Harder `boundary` + `flaw`, first `bridge`, first `dropdown`, first `multi-select` | 55–65% |
| `practiced` | Heavy `bridge`, scenario `chain`, `derivation-*`, prediction `graph`, multi-blank `dropdown` | 50–60% |
| `mastered` | Adversarial distractors, edge cases, `multi-select` with 3 correct, chains 3-deep, tight tolerance bands | 45–55% |

---

## JSON Schema

```json
{
  "title": "Quiz: <Topic>",
  "meta": "Micro III — <module> — YYYY-MM-DD",
  "questions": [
    { /* single question */ },
    { "type": "chain", "setup": "<html>", "questions": [ /* questions */ ] }
  ]
}
```

### Single-MCQ question (boundary, flaw, deep-short, measure, bridge, numeric)

```json
{
  "id": 1,
  "style": "boundary",
  "topic": "Arrow-Pratt / Pratt theorem",
  "stem": "<p>HTML with KaTeX. Declare types: $u:\\mathbb{R}\\to\\mathbb{R}$ a utility index, $R_A(x)=-u''(x)/u'(x)$.</p>",
  "choices": [
    {"letter": "A", "text": "...", "defense": "why a partial-understander picks this"},
    {"letter": "B", "text": "...", "defense": "..."},
    {"letter": "C", "text": "...", "defense": "..."},
    {"letter": "D", "text": "...", "defense": "..."}
  ],
  "correct": "B",
  "explanation": "<p>Why B is right. Why each distractor fails.</p>",
  "connection": "Optional — required for style=bridge"
}
```

### Multi-select question

```json
{
  "id": 6,
  "style": "multi-select",
  "topic": "vNM axioms",
  "stem": "<p>Which of these are implied by the Independence axiom? <strong>Select all that apply.</strong></p>",
  "choices": [ ... 4 choices each with defense ... ],
  "correct": ["A", "B"],
  "explanation": "<p>...</p>"
}
```

### Numeric-entry question (free-text, tolerance-banded)

```json
{
  "id": 7,
  "style": "numeric-entry",
  "topic": "Certainty equivalent",
  "stem": "<p>An agent with $u(x)=\\sqrt{x}$ faces a 50/50 lottery over final wealth 64 and 144. Report her certainty equivalent (3 sig figs).</p>",
  "answer": 100,
  "tolerance": 0.5,
  "unit": "",
  "placeholder": "e.g. 100",
  "explanation": "<p>$CE = (\\tfrac12\\sqrt{64}+\\tfrac12\\sqrt{144})^2 = (\\tfrac12\\cdot 8 + \\tfrac12\\cdot 12)^2 = 10^2 = 100$. The risk premium is $\\mathbb{E}[\\tilde w]-CE = 104-100 = 4$.</p>"
}
```

- `answer`: the canonical value. `tolerance`: absolute half-width of the accepted band (`[answer−tol, answer+tol]`). Alternatively `"tol_pct": 1.0` for ±1% relative. Default if omitted: ±1%.
- Set the band to cover legitimate rounding only — tight enough that a wrong *method* fails. No `choices` field.

### Dropdown / cloze question (inline selects)

```json
{
  "id": 8,
  "style": "dropdown",
  "topic": "Insurance comparative statics",
  "stem": "<p>Edna has $u(m)=\\ln m$ (so DARA). If her initial wealth rises, her optimal deductible {{b1}}, because her utility exhibits {{b2}} absolute risk aversion.</p>",
  "blanks": [
    {"id": "b1", "options": ["increases", "decreases", "stays constant"], "correct": "increases",
     "defense": "Richer DARA agent is locally less risk-averse, so she self-insures more (higher deductible)."},
    {"id": "b2", "options": ["decreasing", "increasing", "constant"], "correct": "decreasing",
     "defense": "$u=\\ln m$ has $R_A=1/m$, falling in $m$ — the definition of DARA."}
  ],
  "explanation": "<p>DARA means $R_A(m)=1/m$ falls as wealth rises, so a wealthier Edna tolerates more retained risk and chooses a larger deductible. Picking 'decreases' confuses DARA with IARA.</p>"
}
```

- Each blank's `id` must appear as a `{{id}}` token in the stem (the builder warns if not).
- `correct` must be one of that blank's `options` (builder warns if not).
- `defense` per blank is optional but recommended — surface it in the `explanation`.
- Scored all-or-nothing across blanks. KaTeX is safe inside the stem prose; `<option>` text is left un-rendered (KaTeX skips it), so keep option labels plain (no `$…$`).

### Graph question

```json
{
  "id": 9,
  "style": "graph",
  "topic": "Insurance wealth diagram",
  "stem": "<p>The wealth diagram below plots states (loss, no-loss) with the 45° certainty line. Which marked point is <strong>full insurance</strong>?</p>",
  "figure": {
    "id": "fig-q9",
    "params": {"W0": 300, "L": 240, "p": 0.25},
    "x_range": [0, 300], "n_points": 2,
    "x_label": "wealth if loss, w_1", "y_label": "wealth if no loss, w_2",
    "curves": [
      {"name": "45° certainty line", "expr": "k", "color": "#024950"},
      {"name": "fair-odds line",     "expr": "W0 - (p/(1-p))*(k - (W0 - L))", "color": "#964734"}
    ],
    "markers": [
      {"type": "label_point", "x": "W0 - L", "y": "W0", "label": "A", "color": "#003135"},
      {"type": "intersection", "curves": [0, 1], "label": "B", "color": "#003135"}
    ]
  },
  "choices": [ ... ],
  "correct": "B",
  "explanation": "<p>...</p>"
}
```

Figure spec uses the same format as lecture figures (see `tools/build_figure.py`), but **the builder strips any `sliders` field** — quiz graphs are static. Palette: `#024950` (accent), `#0FA4AF` (cyan), `#964734` (key), `#003135` (text).

**Gotcha:** in a curve `expr`, the horizontal-axis variable is always named **`k`** (not `x`), and `params` are referenced by name — e.g. `"expr": "Math.pow(k, 0.5)"`, `"expr": "W0 - (p/(1-p))*(k - (W0 - L))"`. Marker `x`/`y` (for `label_point`) are scalar exprs that see only the params (no `k`). Using a bare `x` in a curve expr produces a silent blank figure.

### Derivation question

```json
{
  "id": 10,
  "style": "derivation-justify",
  "topic": "Arrow-Pratt approximation",
  "stem": "<p>The risk-premium approximation is derived below. Which step justifies line (3)?</p>",
  "derivation": [
    "\\mathbb{E}[u(w+\\tilde\\varepsilon)] = u(w - RP)",
    "\\mathbb{E}[u(w+\\tilde\\varepsilon)] \\approx u(w) + \\tfrac12 \\sigma^2 u''(w)",
    "u(w) - RP\\,u'(w) \\approx u(w) + \\tfrac12 \\sigma^2 u''(w)",
    "RP \\approx -\\tfrac12 \\sigma^2 \\frac{u''(w)}{u'(w)} = \\tfrac12 \\sigma^2 R_A(w)"
  ],
  "highlight": 3,
  "choices": [ ... ],
  "correct": "A",
  "explanation": "<p>...</p>"
}
```

- `derivation` strings are LaTeX (no `$`) — rendered in JetBrains Mono with KaTeX.
- `highlight` is 1-indexed; only used by `derivation-justify` (the other two ask about the *result*, not a step).

### MTF cluster (multiple true-false) — the Part-I True/False mirror

```json
{
  "id": 4,
  "style": "mtf-cluster",
  "topic": "Risk attitudes",
  "setup": "<p>An agent has a twice-differentiable utility index $u:\\mathbb{R}\\to\\mathbb{R}$ with $u'>0$ and $u''<0$. Evaluate each statement.</p>",
  "statements": [
    {"letter": "A", "text": "She prefers the expected value of any non-degenerate lottery to the lottery itself.", "true": true,
     "defense": "Concavity + Jensen: $u(\\mathbb{E}[\\tilde x]) > \\mathbb{E}[u(\\tilde x)]$. This is exactly risk aversion."},
    {"letter": "B", "text": "Her risk premium for a fixed gamble is the same at every wealth level.", "true": false,
     "defense": "Only true under CARA. $u''<0$ alone says nothing about how $R_A$ moves with wealth. Picked by students who conflate risk aversion with constant ARA."},
    {"letter": "C", "text": "Replacing $u$ by $a\\,u+b$ with $a>0$ leaves her Arrow-Pratt measure unchanged.", "true": true,
     "defense": "Affine transforms cancel in $-u''/u'$; the vNM index is unique up to positive affine maps."},
    {"letter": "D", "text": "She prefers a mean-preserving spread of her wealth.", "true": false,
     "defense": "A risk-averse agent *dislikes* MPS (SOSD-dominated). Direction-of-preference trap."}
  ],
  "explanation": "<p>The cluster targets four risk-aversion confusions: (i) risk aversion = Jensen on a concave $u$; (ii) $u''<0$ does not pin down CARA; (iii) affine-invariance of Arrow-Pratt and vNM uniqueness; (iv) the sign of preference over a mean-preserving spread.</p>"
}
```

- **Always 4 statements.** Each independently true or false. Mix at least 1 true and 1 false (all-true or all-false is too easy to spot).
- Statements share the setup but are **logically independent** — solving A must not commit you on B.
- Each statement gets a `defense` (shown under it on reveal). For false statements, explain *who picks this and why they're wrong*. For true statements, why a doubter rejects it.
- The cluster's `explanation` is the meta-takeaway — the *family* of misconceptions it targets.
- Scoring: all-or-nothing per cluster.

### Chain (scenario) block — the Parts II–IV mirror

```json
{
  "type": "chain",
  "setup": "<p><strong>Setup.</strong> Edna has $u(m)=\\ln m$, wealth 300, faces a loss of 240 with probability 0.25...</p>",
  "questions": [
    { /* question with id 12 */ },
    { /* question with id 13, reuses Q12's number */ }
  ]
}
```

- Chains contain 2–3 questions. IDs are globally sequential (chain doesn't reset).
- Mirror the exam: later questions **reuse earlier numeric results** (an early slip cascades). E.g. Q1 builds the wealth lottery via a `dropdown`, Q2 computes insurer profit via `numeric-entry`, Q3 reads off a comparative static via `dropdown`.
- Chains count toward total question count and toward type quotas.

---

## Explanation Quality

Every `explanation` field must:
1. State why the correct answer is right (1–2 sentences), grounded in the *mechanism* (COGNITIVE_PREFS: concrete intuition, not restated formalism).
2. State why each distractor is wrong (1 sentence each, specific).
3. For `bridge`: explain the cross-topic mechanism in `connection`.

Per-choice/statement `defense` fields are also rendered on reveal — they teach why each option was tempting. Treat them as part of the explanation, not metadata.

---

## Pre-Build Checklist

- [ ] Confirmed module/topic with user before generating (Step 2 mandatory)
- [ ] Read `LEARNING_STATE.json`; calibrated difficulty; converted each topic `weak_spot` into ≥1 question
- [ ] Read relevant `Material/modules/<N>/CLAUDE.md` + lecture/slide files **from the confirmed module**
- [ ] Budget proportional to exam frequency (risk/EU/social-learning/insurance heavy; persuasion ≤1 item)
- [ ] **Answer-key self-verification done (Step 4): every key re-derived from material; equation-dependent items checked against `.pages/p<NNN>.png`; numeric answers recomputed with realistic tolerance bands**
- [ ] If lecture files have `<!-- formula-not-decoded -->` or scrambled tokens on a referenced equation, read the corresponding `.pages/p<NNN>.png`
- [ ] ≥25% of questions are `mtf-cluster` (the Part-I True/False mirror), unless topic genuinely doesn't support it
- [ ] ≥1 `dropdown`, ≥1 `numeric-entry`, ≥1 `bridge`, ≥1 `derivation-*`
- [ ] Optional scenario `chain` if topic supports forward-dependent steps (mirrors Parts II–IV)
- [ ] Every choice / statement / blank has a `defense` (or per-blank rationale folded into `explanation`)
- [ ] Type declarations stated for every math object (COGNITIVE_PREFS); ≥1 concept-label item (name-after-mechanism vocabulary test)
- [ ] Every stem describes a scenario/object, not a concept name; answerable without seeing options (productive-failure compatible)
- [ ] All distractors live inside the topic's conceptual neighborhood — no cross-topic filler
- [ ] No `numeric`/`numeric-entry` solvable by typing into a calculator (inversion/setup rule)
- [ ] `bridge` has a single mechanically-derivable answer — NOT "this resembles which concept?"
- [ ] Length parity within ±30%; tone/technicality parity; correct-letter positions spread evenly
- [ ] No "all of the above", no "none of the above"
- [ ] Multi-select: `correct` is an array; MTF: exactly 4 statements, mixed T/F, each with `defense`
- [ ] Numeric-entry: `answer` + `tolerance`/`tol_pct` present; no `choices`
- [ ] Dropdown: every blank `id` has a `{{id}}` token in the stem; each `correct` is among that blank's `options`; option labels are plain text (no `$…$`)
- [ ] Graph: `figure.markers` use palette colors, no `sliders`; `label_point` markers render labels (verified in preview)
- [ ] Derivation: `derivation` is a list of LaTeX strings (no `$`)
- [ ] All IDs unique across the flattened question list (including inside chains)
