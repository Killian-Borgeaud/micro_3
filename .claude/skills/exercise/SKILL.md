---
name: exercise
description: "Generate deep-understanding exercise sets with progressive hints and fully-detailed worked solutions. Use this skill whenever the user says '/exercise', asks for practice problems, wants to drill proofs/derivations, mentions wanting to prove things on paper, or requests worked examples. Also triggers on 'give me problems on [topic]', 'I need to practice deriving [topic]', 'proof exercises for [topic]', or any request for hands-on problem sets that go beyond MCQ. Exercises are 'I can derive it on paper, with depth' — distinct from /quiz (MCQ recognition) and /exam (scenario-chain simulation)."
---

# /exercise — Single-Block Exercise Generation

Generate **5 single-block exercises per set** on a load-bearing Micro III result, with progressive hints and a fully-worked solution each, then save to `outputs/exercises/`.

This is the **deep-derivation** mode for Microeconomics III (HSG 4,202, Müller-Itten) — a decision-theory / information-economics course. `/exercise` is where the user **derives the core result on paper, in full, once**, then practises it until it's fast. The exam (`docs/EXAM_PROFILE.md`) is objective + scenario-chains; exercises build the *underlying derivation fluency* that the chains assume. This skill does NOT mimic exam questions (that's `/exam`); it builds the engine those questions run on.

@docs/COGNITIVE_PREFS.md
@docs/OUTPUT_CONVENTIONS.md
@docs/EXAM_PROFILE.md

## Core shape — read this first

Two hard structural facts about this skill, both from the user's calibration:

1. **Single-block, no sub-parts.** Each exercise is ONE self-contained problem. No `a/b/c/d`, no anchor/variation/reflection/counterfactual scaffolding, no "(i) compute X, (ii) compute Y". One prompt, one question, one boxed answer. *(The old Macro version used a compound sub-move structure — it is retired. Sub-question scaffolding is now an anti-pattern.)*
2. **Insight > difficulty.** A non-trivial cross-concept link (8/10) beats a hard-but-standard drill (6/10). The best exercises reveal a relation the slides don't state outright, or force the student to connect two results. Standard drill is acceptable only as filler (1–2 per set).

Everything below operationalizes those two facts.

## Invocation

User says `/exercise [topic]`, optionally naming a module or a specific result. Set size is fixed at 5.

---

## Ration to the load-bearing core only

The user is time-constrained and wants **core, not satellite** (`docs/EXAM_PROFILE.md` `<solid_vs_acing>`). Only generate sets for these load-bearing results:

| Target result | Module | Why it's load-bearing |
|---|---|---|
| **Expected-utility representation** (vNM: independence → linear EU; EU as scalar product on the simplex) | M2 | Independence-axiom violation on both finals; the whole course rests on EU |
| **Arrow–Pratt / risk premium / certainty equivalent** (concavity ↔ risk aversion, the second-order Taylor expansion, CARA/DARA wealth effects) | M3 | The single heaviest numeric cluster on the exam |
| **Bayesian posterior updating** (Bayes rule, sequential updating, path-independence) | M5 | Powers cascades, value-of-information, signalling |
| **Value of information** (signal value ≥ 0; worthless iff no action change; costly signals / optimal precision) | M6 | WTP-for-signal appears in scenario chains |
| **Insurance / screening** (wealth-diagram FOC, indifference-curve slope `= p·u'(w₁)/(1−p)·u'(w₂)`, fair pricing ⇒ full insurance; the separating-equilibrium single-crossing condition) | M8 / M10 | Full insurance scenario + signalling scenario |

Supporting structural results that *serve* the above are fair game **inside** a set: FOSD/SOSD and the mean-preserving spread (M4) as the dominance machinery behind risk attitudes; the indifference-curve geometry on the simplex (M2) behind insurance.

**Do NOT generate exercise sets for satellite topics.** Specifically **persuasion / information design (M12)** is satellite (Part-I T/F only) — decline and redirect to `/quiz`. Moral hazard (M11) is recurring-but-light (concept-label, no scenario) and its deck is missing — don't build a derivation set for it; redirect to `/quiz`. If the user insists on a satellite topic, generate it but say once that it's low-yield for the time spent.

---

## Guidance-fading — the default progression (this is the point)

This skill delivers the user's stated need: **"give the full mechanical derivation once, then practise"** (`COGNITIVE_PREFS.md`). Implement it as **worked-example → faded** *within the set*:

- **Exercise 1 on a result is FULLY WORKED** in the prompt itself — every algebraic step shown, with explicit type declarations for each object. The student reads it as a model derivation, not a problem to solve. Mark it `"worked": true`. (Its `solution` block then just adds commentary / the validity boundary / a sanity check — the derivation already lives in the prompt.)
- **Across the remaining exercises, progressively blank out steps.** Ex 2 might leave the setup but ask the student to fill the middle algebra; Ex 3 gives only the strategy; the **final exercise on that result is done entirely unaided** (`"worked": false`, hints only).

This is the worked-example effect followed by fading: copy a model once, then reconstruct with shrinking support. State the fade explicitly in the scope confirmation so the user sees the arc.

**Expertise-reversal caveat — say it when it applies.** Once a result is solid for the user (`LEARNING_STATE.json` level `mastered`, or the user says they've got it), re-deriving it is wasted effort — the worked example now *hurts*. At that point, tell the user to switch that topic to fast **`/quiz`** retrieval instead of another `/exercise` set. `/exercise` is for results that are still being built; `/quiz` is for results being maintained.

How `LEARNING_STATE.json` level maps to the fade:

| Level | Fade profile across the 5 |
|---|---|
| `seen` / `tested` | Open with a fully-worked anchor; fade gently; at most one fully-unaided exercise. Heavier hints throughout. |
| `practiced` | Brief or no worked anchor (the user has derived it before); most exercises unaided; emphasis shifts to connection-forcing compute. |
| `mastered` | Don't generate — redirect to `/quiz` (expertise reversal). If the user overrides, all-unaided, sparse hints, unusual starting points. |

---

## Per-set composition

Fixed mix per 5 exercises (from `[exercise_style]`):

| Kind (`kind` field) | Count / set | What it is |
|---|---|---|
| **`compute`** — connection-forcing | **2–3** | A computation that forces a *new link* between concepts (e.g. a Bayes update whose posterior then feeds a value-of-information comparison). Multi-step reasoning, clean-but-not-round numbers. The most valued kind. |
| **`drill`** — standard | **1–2** | A clean single derivation/computation of one result. Filler only — never the bulk of the set. |
| **`derive`** | **1–2** | Construct a proof/relation. Must test deep understanding — the student chooses intermediate steps or discovers a conceptual surprise. |

The fully-worked anchor (guidance-fading Ex 1) is usually a `derive` or `compute`.

---

## Workflow

### Step 1 — Read context

The three `@import`s above are already in context. Also read:
- `docs/LEARNING_STATE.json` — current level per topic (sets the fade profile + flags expertise reversal)
- The relevant module folder. Calibrate at the **topic level** — slide extraction may still be running, so do not deep-read slide `.md` files. Use `Material/modules/CLAUDE.md` (course overview) and the per-module `CLAUDE.md` if present; lean on `EXAM_PROFILE.md` + `LEARNING_STATE.json` subtopics for the result's structure.
- **Authentic problem structures:** the **homework(s) inside the relevant module folder** (e.g. `Material/modules/06-value-of-information/M3_HW3.*`, solution-backed) and `Material/mock-exams/` (the past finals) are the best source for *how problems are posed* in this course — mine them for realistic setups and numeric styles rather than inventing from scratch. Don't copy verbatim; adapt.
- If you do open a slide `.md` and an equation shows `<!-- formula-not-decoded -->` or scrambled OCR, read the sibling `.pages/p<NNN>.png` (root `CLAUDE.md` rule 1). These are decision-theory equations (Bayes, Arrow–Pratt, EU scalar product) — get them exactly right.

### Step 2 — Confirm scope (mandatory)

State the target result, the module, the 5 exercise slots (with their `kind`), and **the guidance-fade arc**. Wait for "go". Example:

> "Generating 5 single-block exercises on **Arrow–Pratt & the risk premium** (Module 3, `LEARNING_STATE` level *practiced*). Fade: Ex 1 fully worked, then progressively unaided through Ex 5.
> - Ex 1 — `derive`, **fully worked**: second-order Taylor expansion of the certainty equivalent ⇒ risk premium ≈ ½·R_A(w)·σ². Every step + the validity boundary.
> - Ex 2 — `compute`: given u(x)=√x and a clean two-outcome lottery, get the exact CE and risk premium, then the Arrow–Pratt approximation, and report the approximation error (connects exact ↔ approximate).
> - Ex 3 — `derive`: show CARA ⇒ the risk premium is wealth-independent; DARA ⇒ it falls in wealth (faded — strategy hint only).
> - Ex 4 — `compute`: recover the implied R_A from an elicited certainty equivalent (inversion, not plug-in).
> - Ex 5 — `derive`, unaided: Pratt's theorem direction — R_A^u ≥ R_A^v ⇔ u is a concave transform of v; and name one thing this does NOT imply.
>
> Together: exhaustive of the M3 risk-premium machinery; out of set: FOSD/SOSD (Module 4), narrow-bracketing numerics (→ `/quiz`).
> Ready?"

The exhaustive/mutually-exclusive constraint is settled here, not at audit. If you can't tile the result into 5 clean single-block slots, ask the user to narrow before generating.

### Step 3 — Generate JSON

Author the JSON per the schema below. Apply all Design Rules.

### Step 4 — Audit (mandatory, before building)

Print this checklist VERBATIM in chat. Every box must check or you patch and re-print.

```
## Exercise Set Audit

### Scope and rationing
- [ ] Set has exactly 5 exercises
- [ ] Target result is one of the load-bearing core (EU representation /
      Arrow-Pratt / Bayes posterior / value of information / insurance-screening).
      NOT a satellite topic (persuasion M12; moral-hazard derivation M11).
- [ ] coverage.topics_covered lists all 5 exercise_ids with explicit topic tags
- [ ] exhaustive_mutually_exclusive is true AND argued:
      - Union of the 5 covers the result's mechanics + key boundary/connection
      - No two exercises target the same sub-result
      - Deliberate exclusions listed in coverage.topics_excluded with reason
- [ ] Every exercise's `scope` cites the specific module/section it draws from
- [ ] No exercise drifts off the target result

### Single-block (NO sub-parts)
- [ ] Every exercise is ONE self-contained problem — no a/b/c/d, no (i)/(ii),
      no anchor/variation/reflection sub-moves. Read each prompt and confirm.
- [ ] No exercise is plug-and-chug (compute exercises force a connection or an
      inversion, never "plug numbers into the formula and report")
- [ ] No exercise is open-ended "figure out what to compute"

### Guidance-fading
- [ ] Exercise 1 on the result is worked=true and shows EVERY algebraic step
      in the prompt (a model derivation, not a problem)
- [ ] Support fades across the set: later exercises blank out steps; the last
      one on the result is worked=false (unaided, hints only)
- [ ] Not every exercise is worked=true
- [ ] If LEARNING_STATE level is `mastered`: flagged expertise reversal and
      offered /quiz instead (or user explicitly overrode)

### Composition
- [ ] kind distribution per 5: compute 2-3, drill 1-2, derive 1-2
- [ ] Insight > difficulty: at least one exercise forces a NON-TRIVIAL
      cross-concept link (not just a harder version of a standard drill)

### Hints (mandatory on EVERY exercise)
- [ ] Every exercise has >= 1 hint; every `derive` has >= 3
- [ ] Each hint scaffolds ONE conceptual or algebraic move (not a vague nudge)
- [ ] Hints are progressive: hint 1 orients, mid-hints unblock specific moves,
      final hint gives the load-bearing step but still leaves a step to do
- [ ] No `derive` has only 2 hints (two hints for a proof is never enough)

### Solution
- [ ] Every exercise has a solution showing EVERY algebraic step
      ("we get" / "rearranging gives" / "by similar reasoning" = audit fail)
- [ ] Final answer of each solution is BOXED (.key-result block)
- [ ] Every mathematical object is TYPE-DECLARED on first use
      (domain/codomain/type: "pi in Delta(X) is a belief vector over states",
       "u: R -> R is a vNM index", "R_A(w) = -u''(w)/u'(w) is a scalar")
- [ ] Any approximation states its validity boundary (where it holds / breaks)
- [ ] Notation matches the source module + COGNITIVE_PREFS conventions

### Numbers
- [ ] Clean-but-not-round (priors 0.4/0.6 not 0.45/0.55; q = 4/7, 3/4; ln, sqrt)
- [ ] No gratuitous long decimals; messy arithmetic only where realistic data
      is the point. Final numeric answers <= 3 significant figures.

### Notation & technical
- [ ] No symbol means two different things in the set
- [ ] JSON parses; LaTeX backslashes doubled in JSON source
- [ ] All exercise ids unique
- [ ] Figure specs (if any) use palette colors and have no `sliders`
```

### Step 5 — Build

```powershell
$tmp = Join-Path $env:TEMP "exercise_payload.json"
# (write JSON to $tmp via the Write tool)
python tools/build_exercise.py $tmp outputs/exercises/<slug>_<YYYY-MM-DD>.html
```

The builder prints `WARNINGS:` to stderr for: duplicate IDs, wrong set size (≠5), empty prompt/solution, an unknown `kind`, **a `derive` (or other kind) below its hint floor**, a stray `sub_moves` array (single-block violation), every-exercise-worked, coverage/id mismatch, and figure runtime issues. Treat any warning as an audit fail.

### Step 6 — Update LEARNING_STATE.json

For each covered topic: set level to at least `practiced` (never downgrade). When the user reports completing the set cleanly, advance to `mastered` — and remind them that result is now `/quiz`-maintenance, not `/exercise`-territory.

---

## Design Rules

### R-single-block: one problem per exercise

Each exercise is a single self-contained problem with one boxed answer. **Banned**: sub-question scaffolding (`a/b/c/d`, `(i)/(ii)/(iii)`), and the old compound sub-moves (anchor / method variation / methodology reflection / counterfactual / falsification). If a problem only works as a chain of sub-parts, it's two exercises — split it or cut it. A single prompt may of course contain several sentences and a "then …" continuation, as long as it builds to **one** result the student boxes.

### R-insight-over-difficulty: connection beats brute force

Rank candidate exercises by the *link* they force, not by algebraic length. A `compute` that makes the student carry a Bayes posterior into a value-of-information comparison is worth more than a longer but standalone derivation. Reserve at least one exercise per set for a non-trivial cross-concept connection. Hard-but-uninsightful problems are an anti-pattern.

### R-ration: core results only

Generate only for the load-bearing list above (EU representation, Arrow–Pratt / risk premium / CE, Bayesian posterior, value of information, insurance/screening). Decline satellite topics (persuasion; moral-hazard derivations) and redirect to `/quiz`.

### R-fade: worked-example → unaided

The guidance fade is the default structure, not an option. Exercise 1 on a result is a fully-worked model in the prompt; support shrinks across the set; the last exercise is unaided. Honour expertise-reversal: `mastered` results go to `/quiz`, not another worked example.

### R-types: declare every object

Every mathematical object gets an explicit type on first use — domain, codomain, and what it *is* — in both prompts and solutions. This is the single most reliable fix for the user's symbol-to-meaning gap (`COGNITIVE_PREFS.md`), and it matters constantly here: lotteries on the simplex (`p ∈ Δ(X)`), belief/posterior vectors (`π ∈ Δ(Ω)`), signal structures (`Pr(s∣ω)`), utility indices (`u: ℝ → ℝ`), risk measures (`R_A(w) ∈ ℝ`). No bare symbol without a type.

### R-validity-boundary: bound every approximation

Whenever a solution simplifies — drops higher-order terms, assumes a small risk, linearizes — it must state the exact condition under which the move is valid and where it breaks. The Arrow–Pratt risk-premium approximation `π ≈ ½ R_A σ²` versus the exact certainty equivalent is the canonical case: show both, and say when the approximation is trustworthy. The user *will* push back with "but what if it isn't small" — pre-empt it.

### R-hints-progressive: mandatory, kind-scaled, one-move-each

Hints are mandatory on every exercise. Floors: `compute` 1–3, `drill` 1–2, `derive` **3–4 minimum**. Each hint unblocks exactly one move:
- **Hint 1** orients the strategy ("Type the objects first: which space is the posterior in?"; "Taylor-expand the CE, not the utility").
- **Mid hints** unblock the specific algebraic step that stalls a reader.
- **Final hint** names the load-bearing substitution/assumption — but stops short of the result; the student still does the last step.

Two hints for a proof is never enough — that's an explicit anti-pattern.

### R-solution-depth: every step, typed, boxed

Every solution:
1. Shows EVERY algebraic step. No "we get", no "rearranging gives", no "by similar reasoning". Show the equation before and after each substitution. Use `<div class="step"><span class="step-label">Step N</span> …</div>`.
2. Type-declares each object the first time it appears.
3. Names assumptions in-line, exactly where used.
4. States the validity boundary of any approximation.
5. **Boxes the final answer** in a `<div class="key-result">…</div>` (dark HUD callout).
6. For a `worked=true` exercise, the full derivation lives in the *prompt*; the solution then adds the validity boundary, a sanity check, or the conceptual takeaway rather than repeating the algebra.

### R-numbers: clean-but-not-round

Use numbers that simplify cleanly and avoid the false precision of `0.45/0.55`-style values: priors `(0.4, 0.6)`, signal accuracy `q = 4/7` or `3/4`, `u(x)=√x` or `ln`. No gratuitous long decimals. Final numeric answers to ≤ 3 significant figures. Reserve messy arithmetic for the rare exercise where realistic data is the actual point.

### R-derivation-not-identity: test understanding, not bookkeeping

A derivation must make the student construct the argument, choose intermediate steps, or hit a conceptual surprise. "Apply the identity, simplify, sign the result" is too shallow — that's bookkeeping. Prefer derivations where the *choice* of method or the *interpretation* of the result is the hard part (e.g. why we expand around `E[π]` and not the certainty equivalent; why a worthless signal is exactly one that never changes the chosen action).

---

## JSON Schema

```json
{
  "title": "Exercises: <Result>",
  "meta": "Microeconomics III — Module N — YYYY-MM-DD — 5 exercises",
  "coverage": {
    "module_scope": "module 3 (Arrow–Pratt & risk premium)",
    "exhaustive_mutually_exclusive": true,
    "topics_covered": [
      {"exercise_id": 1, "topics": ["risk premium ≈ ½ R_A σ²", "second-order Taylor"]},
      {"exercise_id": 2, "topics": ["exact CE vs AP approximation", "approximation error"]},
      {"exercise_id": 3, "topics": ["CARA wealth-independence", "DARA"]},
      {"exercise_id": 4, "topics": ["recover R_A from elicited CE (inversion)"]},
      {"exercise_id": 5, "topics": ["Pratt's theorem", "what R_A^u ≥ R_A^v does NOT imply"]}
    ],
    "topics_excluded": [
      "FOSD/SOSD — Module 4, separate set",
      "narrow-bracketing numerics — handled by /quiz"
    ]
  },
  "exercises": [
    {
      "id": 1,
      "title": "Risk premium as a second-order object (worked)",
      "kind": "derive",
      "worked": true,
      "scope": "Module 3 §2 (certainty equivalent, risk premium, Arrow–Pratt)",
      "prompt": "<p>This one is fully worked — read it as the model derivation, then reproduce it from memory before moving on.</p><p>Setup. $w \\in \\mathbb{R}_{>0}$ is initial wealth; $\\tilde\\varepsilon$ is a zero-mean risk with $E[\\tilde\\varepsilon]=0$, $\\mathrm{Var}(\\tilde\\varepsilon)=\\sigma^2$; $u:\\mathbb{R}\\to\\mathbb{R}$ is a $C^2$ strictly increasing concave vNM index. The risk premium $\\pi \\in \\mathbb{R}$ solves $u(w-\\pi) = E[u(w+\\tilde\\varepsilon)]$. Derive $\\pi \\approx \\tfrac12 R_A(w)\\,\\sigma^2$ and state when the approximation is trustworthy.</p><div class=\"step\"><span class=\"step-label\">Step 1</span> Left side, first-order in $\\pi$: $u(w-\\pi) \\approx u(w) - \\pi\\,u'(w)$.</div><div class=\"step\"><span class=\"step-label\">Step 2</span> Right side, second-order in $\\tilde\\varepsilon$ around $w$: $u(w+\\tilde\\varepsilon) \\approx u(w) + \\tilde\\varepsilon\\,u'(w) + \\tfrac12\\tilde\\varepsilon^2 u''(w)$.</div><div class=\"step\"><span class=\"step-label\">Step 3</span> Take $E[\\cdot]$ using $E[\\tilde\\varepsilon]=0$, $E[\\tilde\\varepsilon^2]=\\sigma^2$: $E[u(w+\\tilde\\varepsilon)] \\approx u(w) + \\tfrac12\\sigma^2 u''(w)$.</div><div class=\"step\"><span class=\"step-label\">Step 4</span> Equate Steps 1 and 3, cancel $u(w)$: $-\\pi\\,u'(w) = \\tfrac12\\sigma^2 u''(w)$.</div><div class=\"step\"><span class=\"step-label\">Step 5</span> Solve for $\\pi$ and use $R_A(w) = -u''(w)/u'(w)$: $\\pi = \\tfrac12\\sigma^2\\big(-u''(w)/u'(w)\\big) = \\tfrac12 R_A(w)\\sigma^2$.</div>",
      "hints": [
        "It's worked — but try it covered first: which side gets the first-order expansion and which the second-order, and why?",
        "The asymmetry is the lesson: $\\pi$ is a small deterministic shift (first-order is enough), but the risk enters through its variance (you need the $\\tilde\\varepsilon^2$ term).",
        "Validity: the expansion drops $O(\\sigma^3)$ and $O(\\pi^2)$ terms — trustworthy only for small risks. For a large $\\sigma$, solve $u(w-\\pi)=E[u(w+\\tilde\\varepsilon)]$ exactly instead."
      ],
      "solution": "<h3>Why second-order, and where it breaks</h3><p>The derivation is in the prompt; here is what to remember. The risk premium is a <em>second-order</em> phenomenon: it is proportional to the variance $\\sigma^2$, not to any first moment (the mean risk is zero). That is why a risk-averse agent with locally-linear-looking utility still pays to avoid a fair bet — curvature $u''$ is the whole story.</p><div class=\"step\"><span class=\"step-label\">Sanity check</span> Units/sign: $u''<0$ (concave) and $u'>0$, so $R_A>0$ and $\\pi>0$ — the agent pays a positive premium. Good.</div><div class=\"key-result\"><strong>Risk premium (small-risk):</strong> $\\pi \\approx \\tfrac12\\,R_A(w)\\,\\sigma^2$, with $R_A(w) = -\\dfrac{u''(w)}{u'(w)}$.</div><p><strong>Validity boundary.</strong> Exact only in the limit $\\sigma\\to 0$; the dropped terms are $O(\\sigma^3)$. For a non-small risk the approximation can be off by a lot — the exact $\\pi$ comes from inverting $u(w-\\pi)=E[u(w+\\tilde\\varepsilon)]$, which for $u=\\ln$ or $u=\\sqrt{\\cdot}$ you can do in closed form. Exercise 2 measures exactly this error.</p>"
    }
  ]
}
```

### Notes on the schema

- **`kind`** is `compute` | `derive` | `drill`. Drives the badge and the hint floor (the builder warns if a `derive` has < 3 hints). Pick the kind that matches what the student actually *does*.
- **`worked`** — `true` marks a fully-worked guidance-fading anchor (the derivation is in the `prompt`). Default `false`. Not every exercise may be `true`; the builder warns if all are.
- **`prompt`** is HTML, one self-contained problem, LaTeX in `$…$` / `$$…$$` (double-backslash in JSON). For a `worked=true` exercise, include the full step-by-step derivation here using `<div class="step">…</div>`.
- **`hints`** — list of progressive hint strings (mandatory; ≥3 for `derive`). The HTML renders them hidden; one button reveals them one at a time.
- **`solution`** — one HTML block, hidden by default. Every algebraic step via `<div class="step"><span class="step-label">Step N</span> …</div>`; final answer boxed via `<div class="key-result">…</div>`. For `worked=true`, the solution carries the validity boundary / sanity check / takeaway, not a repeat of the algebra.
- **`figure`** (optional, per exercise): same spec as lecture/quiz figures; `sliders` stripped automatically. Rendered right after the prompt. Useful for wealth-diagram geometry (insurance) and simplex indifference curves — palette colors only.
- **No `sub_moves`.** The old compound array is gone; the builder warns if it reappears.

---

## Pre-Build Checklist

- [ ] Confirmed scope with user (Step 2 mandatory): target result + module + 5-slot plan + fade arc
- [ ] Target is a load-bearing core result (not a satellite topic)
- [ ] Read LEARNING_STATE.json; set the fade profile; checked for expertise reversal (`mastered` → redirect to /quiz)
- [ ] Calibrated at topic level (did not deep-read still-extracting slides); for any garbled formula read the sibling `.pages/p<NNN>.png`
- [ ] Exactly 5 exercises, each single-block (no sub-parts)
- [ ] Guidance fades: Ex 1 worked=true (full steps in prompt); last on the result worked=false
- [ ] kind mix: compute 2-3, drill 1-2, derive 1-2; at least one non-trivial connection (insight > difficulty)
- [ ] No plug-and-chug; no open-ended "figure out what to compute"
- [ ] Hints mandatory on all; ≥3 on every derive; each hint scaffolds one move
- [ ] Solutions show every step, type-declare every object, box the final answer, bound every approximation
- [ ] Clean-but-not-round numbers; ≤3 sig figs on numeric answers
- [ ] coverage.exhaustive_mutually_exclusive = true and defended
- [ ] JSON parses; LaTeX backslashes doubled; all IDs unique
- [ ] Audit printed verbatim in chat; every box checked
