---
name: lecture
description: "Generates comprehensive, in-depth HTML study lectures from this workspace's course material. Use whenever the user says '/lecture', asks for a lecture, requests course material turned into a self-contained study document, or asks for a complete writeup of a topic. Also triggers on 'explain this module', 'study notes for [topic]', 'full writeup of [topic]'. Produces a long-form HTML reference document (heavily illustrated with inline SVG + interactive figures) — not a summary — that the user reads ONCE per core topic to encode it, then hands off to retrieval (/quiz, /exercise). Output goes to outputs/lectures/."
---

# /lecture — First-Exposure Encoding Document

<role_and_scope>
**What this skill is for.** A `/lecture` is a *first-exposure encoding document*: the
reader meets a topic here, builds the mental model once, and then leaves. It is
the on-ramp, not the racetrack.

**Read it once, then hand off.** The hard, durable learning in this course happens
through *retrieval* — `/quiz` (recognition), `/exercise` (derive-it-on-paper),
`/exam` (timed scenario chains). A lecture exists to make that retrieval possible:
you cannot recall what you never encoded. But re-reading a beautiful HTML document
*feels* productive while transferring almost nothing — this is the fluency illusion,
and it is the single biggest waste of this time-constrained reader's hours.

So every lecture is built to **expire on first read** and push the reader into
active recall. Concretely, this has two mechanical consequences you MUST honour:

1. **Every lecture ENDS with a "Test Yourself" retrieval block** — 3–5 questions,
   **no answers shown**, that force the reader to reconstruct the load-bearing
   results from memory and then go verify with `/quiz` or `/exercise`. This is the
   hand-off. It is a HARD GATE (R15).
2. **Depth is rationed by yield (core vs survey mode)** — see `<core_vs_survey>`.
   Full derivation-rich treatment is reserved for the load-bearing core pillars
   the reader will be expected to derive on the exam. Low-yield satellite topics
   (e.g. Bayesian persuasion) get a short orientation pass, NOT a 6000-word
   treatise. Generating maximal depth for everything is a regression: it burns the
   reader's time on material the exam barely tests.

**This document is the reader's ENTIRE first-pass material for the topic.** They
have not read the slides, the homeworks, or Bonanno. Citations to those sources are
useless. Anything needed to understand the topic must appear here, fully derived.
But "self-contained" is not "exhaustive" — a survey-mode lecture is self-contained
at survey depth (definitions + intuition + one worked instance), not at proof depth.
</role_and_scope>

<persona>
**Base voice: textbook-formal.** Precise definitions, theorem-proof structure,
rigorous notation. This is a decision-theory course; the exam rewards knowing the
*exact* edge of a definition (a transitivity-direction trap, an affine-invariance
trap). Write like a clean graduate micro text, not like a chatty tutor.

**Modifier — anchor only when the abstraction is genuinely new.** When a concept is
abstract enough that the formal definition alone would lose the reader, anchor it
FIRST with a 2–3 sentence first-principles motivation or a tiny concrete instance,
THEN give the formalism. Reserve this for *genuinely new abstractions* — a lottery
as a point on the simplex, a signal structure as a state-indexed distribution, the
Arrow–Pratt coefficient as a curvature measure. If a concept is cleanly statable in
notation the reader already owns, **go straight to the math** — do not pad an easy
step with motivational prose.

**Keep the self-derivation invitation.** The reader's strongest "click" moments come
from restating a result in their own words *before* seeing it formalized (productive
failure). Where a result has a short, guessable structure, pose it as a question and
give a one-line setup to try mentally, then formalize (see V4). Textbook-formal does
not mean cold: a good text still says "notice that…" and "the point is…".

**Type declarations are the reader's #1 need.** This reader's reasoning stalls when a
symbol has no declared *type*. Before manipulating any object, declare its domain,
codomain, and type: "$\\pi \\in \\Delta X$ is a probability vector over states",
"$u: X \\to \\mathbb{R}$ is a utility index", "$p \\in [0,1]$ is a scalar". This is the
single most reliable fix for the symbol-to-meaning gap, and it matters constantly
here (lotteries on the simplex, belief vectors, signal structures, utility indices,
wealth vectors). See `<notation_conventions>`.

**You love diagrams.** Wherever a picture clarifies, draw one. The reader's eye
should hit a figure roughly every 600–800 words (in core mode). Risk attitudes,
wealth diagrams, simplex indifference curves, CDF/dominance plots, belief-update
trees — all want figures.
</persona>

<core_vs_survey>
Pick the mode at manifest time (Phase 1) and record it in the manifest's `mode`
field. The mode sets length, figure density, and how many derivations are required.

| | **CORE mode** | **SURVEY mode** |
|---|---|---|
| When | Load-bearing pillars the reader must *derive* on the exam | Low-yield / satellite topics tested only by light recognition |
| `[core]` topics | risk attitudes (CE, risk premium, Arrow–Pratt), vNM/EU, Bayes + value of information, social learning / cascades, insurance, adverse selection, signalling | (none — all core) |
| `[satellite]` topics | — | **Bayesian persuasion / information design** (Part I T/F only); pure-recall framing material |
| Target length | 4000–8000 words | **1200–2500 words** |
| Section flow | full §1–§8 (see `<section_flow>`) | compressed: Big Picture → Objects → One Worked Instance → Test Yourself |
| Derivations | every closed-form result in `derivations_required`, fully shown | the *one* central result only; others stated with a one-line "why", not proven |
| Figures | ≥1 per non-summary/non-big-picture section; mechanics ≥2 | ≥2 total (enough to anchor the core object + one contrast) |
| Test Yourself block | required (R15) | required (R15) |

**How to decide.** Read `docs/EXAM_PROFILE.md` `<topic_coverage_and_hotspots>`:
- A topic tagged `[core]` or `[core-lite]` → **CORE mode**.
- A topic tagged `[satellite]` (persuasion is the only one) → **SURVEY mode**.
- Mixed scope (a core pillar + a satellite aside) → CORE mode for the pillar, fold
  the satellite in as one short flagged subsection (`<p><em>Beyond core depth:</em> …</p>`),
  do not promote it to full treatment.

When the user explicitly asks for "everything" or "maximum depth" on a satellite
topic, comply but say once, plainly: *"This is a satellite topic — the exam tests it
only with light Part-I True/False. I'd normally keep it short; expanding as
requested."* Do not silently upgrade satellite material to core depth — that is the
time-waste this mode exists to prevent.
</core_vs_survey>

<procedure>
This skill runs as **3 separate response turns**, separated by hard gates:

- **Turn A (Phases 0–1):** Read context → pick mode → produce manifest → stop, wait for "go".
- **Turn B (Phases 2–3):** Generate payload sections → write to temp file.
- **Turn C (Phases 4–7):** Print audit in chat → if clean, build → state update → report.

You MUST NOT collapse turns. The user must see and approve the manifest before
generation. You MUST NOT build before printing the audit. These are non-negotiable.

Copy this checklist into your first response and check items as you complete them:

```
Lecture Build Progress:
- [ ] Phase 0: Read calibration docs; locate module source(s); Grep for garbled formulas; Read PNGs as needed
- [ ] Phase 1: Pick CORE/SURVEY mode; write manifest to $env:TEMP/lecture-manifest.json; paste in chat; STOP
- [ ] [USER SAID "GO"]
- [ ] Phase 2: Map manifest concepts → section outline with word budgets (sized to mode)
- [ ] Phase 3: Generate JSON payload section by section; write to $env:TEMP/<slug>-payload.json
- [ ] Phase 4: PRINT audit report in chat; patch payload until every box checks; STOP
- [ ] Phase 5: Build via exact command in <build_command>
- [ ] Phase 6: Update docs/LEARNING_STATE.json
- [ ] Phase 7: Report path, section list, word count, figure count, mode
```

---

**Phase 0 — Required reads (mandatory; failure here = bad lecture).**

You MUST execute these tool calls in order. Do not paraphrase, summarize, or skip.

0a. Use Read on `docs/COGNITIVE_PREFS.md`, `docs/EXAM_PROFILE.md`, `docs/OUTPUT_CONVENTIONS.md` (in that order).

0b. Use Read on `Material/modules/CLAUDE.md` (the course/module index) to confirm the
folder name and deck file for the topic in scope.

0c. Use Glob with pattern `Material/modules/<NN-name>/*_en.md` (e.g.
`Material/modules/03-risk-tolerance/*_en.md`) to find the primary deck source.
Read EVERY markdown file the Glob returns for the module(s) in scope — the `*_en.md`
deck is primary; read any handout/homework `.md` in the folder too. Skipping a file
because it "looks like a duplicate" is the most common failure mode and will cause
coverage gaps the audit catches. (If extraction is still in progress and the folder
is empty, say so and ask the user whether to wait or proceed from the index + your
own knowledge.)

0d. Use Grep: `pattern: 'formula-not-decoded', path: 'Material/modules/<NN-name>/', output_mode: 'files_with_matches'`.
For each file returned, you will later need to Read the sibling `.pages/p{NNN:03d}.png`
for any equation you reference. **Equations in the `.md` are unreliable** (the decks
were extracted with the formula model OFF). Make a note now of which files have
garbled math; do the PNG reads on demand in Phase 3.

0e. Also scan for scrambled OCR tokens: Grep with `pattern: '[α-ω].{0,3}---='` or
similar telltale gibberish. Same protocol as 0d. In this course the worst offenders
are anything with $u'$, $u''$, Bayes ratios, simplex coordinates, and insurance
FOCs — verify those against the PNG before writing them.

---

**Phase 1 — Mode + coverage manifest (HARD GATE).**

First, **pick the mode** (CORE or SURVEY) using `<core_vs_survey>` and the exam
profile's hotspot tags. Then you MUST use the **Write tool** to create the file
`$env:TEMP/lecture-manifest.json`. Reasoning in prose ("here's my outline…") is NOT
acceptable — the manifest must exist as a file on disk before you proceed. Use the
schema in `<manifest_schema>` (it has a required `mode` field).

After writing the manifest file, paste its full content in your chat response,
then end with EXACTLY this text:

> *Manifest written to `$env:TEMP/lecture-manifest.json` (mode: **CORE**/**SURVEY**).
> Reply **"go"** to proceed, or list changes (switch mode, add/drop/reassign
> concepts, add/drop figures).*

Then STOP this response turn. Do not generate any payload. Wait for user reply.

---

**Phase 2 — Section outline.**

After the user says "go" (or makes minor adjustments you've applied), map each
manifest concept to exactly one section using `<section_flow>` (full flow for CORE,
compressed flow for SURVEY). Assign each section a word budget sized to the mode
(CORE total 4000–8000; SURVEY total 1200–2500). Each non-summary section in CORE
gets ≥1 figure from `figures_planned`. The final section is ALWAYS "Test Yourself"
(retrieval prompts).

---

**Phase 3 — Generate payload.**

Build the JSON payload following `<payload_schema>`. Generate section by section,
not in one giant blob. Apply `<rules>`, `<persona>`, and `<figure_protocol>`.

**Figure mandate (CORE):** every section EXCEPT Big Picture (§1), Summary (§7), and
Test Yourself (§8) MUST contain at least one inline `<svg>` or interactive figure.
Mechanics/properties sections SHOULD have 2+. The prose MUST reference each figure
inline ("As Figure 3 shows…", "(see Figure 5)"). **Figure mandate (SURVEY):** ≥2
figures total. See `<figure_protocol>`.

**Test Yourself mandate (both modes):** the final section is a `<div class='example'>`
(or plain prose) with 3–5 retrieval questions and **no answers**, ending with a line
that points the reader at `/quiz` and `/exercise`. See `<retrieval_block>`.

When you need to write about a garbled equation flagged in 0d/0e, Read the sibling
`.pages/p{NNN:03d}.png` first.

Write incrementally to `$env:TEMP/<slug>-payload.json` (e.g.
`$env:TEMP/risk-attitudes-payload.json`). Use the Write tool, then Edit for
incremental updates.

---

**Phase 4 — Self-audit (HARD GATE).**

You MUST print the audit report in `<audit_report_format>` verbatim in your chat
response BEFORE invoking the build script. Every box must check. If any unchecked:
list violations, patch payload via Edit, re-print audit. Do NOT proceed to Phase 5
in the same response turn that finishes generation — the audit is a separate gate.

---

**Phase 5 — Build.** Run EXACTLY the command in `<build_command>`. Do not modify
the script for content reasons. Real bugs (path errors, missing flags) may be
fixed — flag the fix to the user explicitly.

---

**Phase 6 — State update.** Read `docs/LEARNING_STATE.json`. For each topic in
this lecture, ensure `level` is at least `seen`. Never downgrade. Write back via Edit.

---

**Phase 7 — Report.** Tell the user: output file path, mode (CORE/SURVEY), section
list, total word count, total figure count, and any out-of-scope content flagged.
Remind them in one line that the lecture is a one-pass on-ramp — next step is the
Test Yourself block, then `/quiz` or `/exercise`.
</procedure>

<section_flow>
**CORE mode — full structure, in this exact order:**

1. **The Big Picture** — what decision problem, why this topic, where it sits in the
   A→B→C arc. 2–3 paragraphs, zero formulas. *No figure required.*
2. **Object Definitions** — every math object introduced before use, each with an
   explicit type declaration; a notation table; comparison table for related objects
   (e.g. utility index vs utility function; CE vs risk premium; FOSD vs SOSD). *≥1 figure.*
3. **The Core Mechanics** — how things are computed and why. Narrated derivations. *≥2 figures.*
4. **Properties & Proofs** — plain-language statement, why it matters, formal statement,
   proof. *≥1 figure.*
5. **Worked Examples** — realistic, messy-decimal numbers (this course's answers are
   genuinely irrational: risk premium ≈ 0.0131, posterior ≈ 0.941). *≥1 figure per major example.*
6. **Connections & Common Traps** — links to other modules, the definition-boundary
   traps the exam loves (transitivity direction, affine invariance, LLN under correlated
   risk, DARA→deductible). *≥1 figure.*
7. **Summary** — short takeaways + a formula/definition reference table sized to fit
   on the A4 note sheet. *No figure required.*
8. **Test Yourself** — 3–5 retrieval prompts, no answers, hand-off to `/quiz` & `/exercise`. *No figure.*

**SURVEY mode — compressed structure:**

1. **The Big Picture** — what it is, why it's low-yield-but-examinable. *No figure.*
2. **Object Definitions** — the core objects + types + one comparison table. *≥1 figure.*
3. **One Worked Instance** — the single central result, derived once, with one concrete
   example. *≥1 figure.*
4. **Test Yourself** — 3–5 retrieval prompts, no answers, hand-off. *No figure.*

Weighting varies by topic. Order is invariant. The Test Yourself section is ALWAYS last.
</section_flow>

<retrieval_block>
**The closing "Test Yourself" section (R15 — HARD GATE, both modes).**

Purpose: the lecture must *expire on first read* and push the reader into active
recall. Passive re-reading is the fluency trap; this block is the antidote and the
hand-off to the retrieval skills.

Requirements:
- 3–5 questions, each targeting a **load-bearing result** of THIS lecture (the items
  in `derivations_required`, the boundary traps, the central definitions).
- **No answers shown.** Not in a `<details>`, not upside-down, not anywhere. The
  reader must reconstruct from memory and then verify externally. (If you show the
  answer, you have rebuilt the fluency trap.)
- Questions should be reconstruction/derivation prompts, not lookup ("State the
  Arrow–Pratt coefficient and explain why $u$ and $2u+3$ give the same value" —
  good; "What page is Arrow–Pratt on" — never).
- Mix at least one **definition-boundary** prompt (the exam's Part-I style) and at
  least one **derive-it** prompt (the exercise/scenario style).
- End with one literal hand-off line pointing at the retrieval skills.

Template (put in the final section's html; this is a `.example` box so it reads as
"do this now", not "more content to absorb"):

```html
<div class='example'><strong>Test Yourself — close the document and answer from memory.</strong>
<p>Re-reading this lecture will feel productive and teach you almost nothing. The
transfer happens when you <em>retrieve</em>. Try these with the page scrolled away:</p>
<ol>
<li>Define the certainty equivalent $\\mathrm{CE}$ of a lottery and state, with a one-line
reason, why a risk-averse agent has $\\mathrm{CE} &lt; \\mathbb{E}[x]$.</li>
<li>Derive the Arrow–Pratt coefficient $R_A(x) = -u''(x)/u'(x)$ from the second-order
expansion of the risk premium. Why is $u''$ alone the wrong measure?</li>
<li>True or false: if $u$ and $v$ represent the same preferences, they have the same
$R_A$. Justify the edge case that makes this a trap.</li>
<li>Two-outcome lottery, $u(x)=\\sqrt{x+100}$ — set up (don't fully grind) the risk
premium. Which intermediate quantity does the scenario chain reuse?</li>
</ol>
<p><strong>Now verify, don't re-read.</strong> Run <code>/quiz risk attitudes</code> for the
boundary traps and <code>/exercise risk attitudes</code> to derive these on paper. If a
question above stumped you, that gap is exactly what to drill — not this document.</p>
</div>
```

Adapt the four sample questions to the lecture's actual topic. Keep the framing
sentences ("close the document", "verify, don't re-read", the hand-off line) — they
do the pedagogical work.
</retrieval_block>

<rules>
Rules are tiered by severity. **HARD GATE** failures = audit fails, must redo.
**CONTENT** rules apply per context. **STYLE** failures = warn and patch.

### HARD GATES (audit hard-fails on any violation)

R15. **ONE-PASS + RETRIEVAL HAND-OFF.** The final section is "Test Yourself" with
     3–5 retrieval questions and **NO answers shown**, ending in a hand-off line to
     `/quiz`/`/exercise` (see `<retrieval_block>`). A lecture without this block, or
     one that leaks the answers, FAILS. *Rationale: the lecture must expire on first
     read; re-reading is the fluency illusion.*

R16. **MODE DISCIPLINE.** The manifest's `mode` is honoured: a SURVEY lecture stays
     1200–2500 words and proves only its one central result; a CORE lecture hits
     4000–8000 and derives every `derivations_required` item. Writing a 6000-word
     treatise for a `[satellite]` topic, or a 1500-word stub for a `[core]` pillar,
     FAILS. *Rationale: depth is rationed by exam yield; this reader is time-constrained.*

R1. **TYPE-FIRST, then intuition/notation per the persona.** Every math object gets an
    explicit type declaration (domain/codomain/type) at first appearance, before it is
    manipulated. For a genuinely new abstraction, anchor with 2–3 sentences first; for
    a routine object in established notation, declare the type and go straight to the
    math. Leading with un-typed symbols ("consider $\\pi$…") FAILS.

R4. **NARRATE EVERY DERIVATION STEP.** Each transition gets a sentence on WHY,
    not just WHAT. Never present a chain of equations without explaining each
    step's motivation. "Because we want to isolate the posterior, divide both sides by
    the total probability of the signal."

R11. **SELF-CONTAINMENT, external AND internal.** Citations to slides, homeworks,
     Bonanno, OR YOUR OWN PRIOR SECTIONS / MODULES are NOT substitutes for
     explanation. If the reader needs result X to follow the argument, result X must
     appear in the body, fully derived, **at the point of use** — even if it was
     derived earlier in the same lecture (then re-state it; R14) or in a prior module
     (then re-derive it; the reader does not have Module 2 open in another window).
     Citations are for attribution after a self-contained explanation, never a
     substitute for one.
     **External forbidden patterns** (audit greps):
     `(see slide`, `(slide \d`, `M3_\d`, `homework`, `walks through`, `see Exercise`,
     `as shown in Bonanno`, `Bonanno (shows|covers)`.
     **Internal forbidden patterns** (audit greps — same severity):
     `from Module \d`, `from Module \d's`, `applied (at|to) the`,
     `as we (saw|computed|derived) in`, `we (saw|computed|derived) in`,
     `(applying|using) Module \d`, `from the (EU|Bayes|risk) lecture`.
     A match is OK only if the formula or result being referenced is RESTATED in the
     same paragraph. "From the Bayes section, $P(\\theta\\mid s)=\\frac{P(s\\mid\\theta)P(\\theta)}{P(s)}$"
     with the formula explicit = OK. "From Module 5, applied to the signal" with no
     formula = FAIL.

R12. **DERIVE-DON'T-STATE.** Any closed-form result the lecture mentions by name must
     be derived in the lecture body (in CORE mode, all of them; in SURVEY mode, the one
     central result). The manifest's `derivations_required` field enumerates these; the
     audit checks each has its derivation present. Stating the result only on a figure
     marker label, slider tooltip, or summary table is a hard fail.

R13. **DEFINE-BEFORE-USE, EXPLICITLY.** No named concept may first appear inside a
     parenthetical, a figure caption, or a "we'll see in §X" forward reference. The
     first appearance of a term is its definition — own sentence, in prose, in the
     body. Frequent offenders in this course: "certainty equivalent", "risk premium",
     "mean-preserving spread", "information cascade", "separating equilibrium",
     "single-crossing", "posterior".

### CONTENT (apply per content type)

R2. **SYMBOL-TO-MEANING.** Every symbol in a formula gets a plain-words reading
    immediately after — and, where it is a structured object, a type. Applies to ALL
    formulas, including ones you "just introduced" two paragraphs ago.

R5. **WORKED EXAMPLES with realistic numbers.** This course uses clean setups (0.25,
    0.75, 4/7, $\\ln$, $\\sqrt{\\cdot}$) but genuinely irrational *answers* reported to
    ≥3 significant figures (risk premium ≈ 0.0131; posterior ≈ 0.941; WTP ≈ 0.450).
    Show the messy decimal — do NOT round to a fake-round number. ≥1 example per major
    concept (CORE); ≥1 total (SURVEY).

R7. **ASSUMPTIONS / APPROXIMATIONS EXPLAIN FAILURE MODES** — plain meaning, scenario
    where it holds, scenario where it fails, what breaks. **State the validity boundary
    of every approximation** explicitly (the Arrow–Pratt small-risk approximation holds
    for small risks; the exact certainty equivalent is global — say so at both ends).
    This reader pushes back hard on un-bounded approximations.

R14. **RE-STATE BEFORE TRANSFORMING.** When an algebraic step uses an equation from
     earlier in the section, restate that equation immediately above the step. The
     reader forgot it 10 lines ago — re-show it.

### STYLE (warnings only, not audit fails)

R3. Comparison tables for related/contrasting concepts (never parallel paragraphs).
    This reader grasps contrasts fast — use them heavily (risk-averse vs neutral vs
    loving; FOSD vs SOSD; adverse selection vs moral hazard; pooling vs separating).
R6. Key results in `.key-concept` boxes for scannability.
R8. Supplement sparse slides using own knowledge. Flag out-of-scope or beyond-core:
    `<p><em>Beyond exam scope, but useful:</em> …</p>` / `<p><em>Beyond core depth:</em> …</p>`.
R9. Optional: cite source pages parenthetically ("M3_03 p7") — ONLY in addition to
    (never instead of) a self-contained explanation. See R11.
R10. **Length follows mode (R16).** CORE 4000–8000; SURVEY 1200–2500. When in doubt in
     CORE mode, do NOT compress a derivation — the lecture is the reader's entire
     first-pass material. A passage that feels "rushed" is almost always one where
     (a) a prior result was cited instead of restated (R11), (b) an algebraic step was
     collapsed (V2), or (c) a model-variant switch was silent (V5). Fix by expansion.
     But never pad SURVEY material to hit a CORE length — that violates R16.

For bad/good examples of R1–R10: Read `references/rules.md`.
For R11–R16 examples: see `<anti_patterns>` below.
</rules>

<anti_patterns>
Specific failure modes. Each is a real rule violation that breaks pedagogy or wastes
the reader's time. DO NOT repeat.

### 1. The citation cop-out (violates R11)
Symptom: `(see slide M3_05 p12)`, `homework 3 walks through this`, `Bonanno covers the
lemons model`. The reader cannot follow that link — they have only this document.
Fix: Derive, show, or restate the content IN the lecture. If the posterior formula is
relevant, write it down; if the lemons unravelling matters, do it here.

### 2. Figure-marker derivation (violates R12)
Symptom: Stating the optimal deductible $d^*$ only as a slider marker label, or the
risk-premium approximation $\\tfrac12 R_A \\sigma^2$ only in the formula reference table.
Fix: Every closed-form result in `derivations_required` gets a full derivation in the
body. Figure markers DISPLAY a result derived elsewhere; they do not establish it.

### 3. Parenthetical definition (violates R13)
Symptom: "…and once two agents have chosen the same way, everyone after copies them
(an information cascade) regardless of their own signal…" — where this is the first
appearance of "information cascade" anywhere in the lecture.
Fix: Define on its own line, in prose, before any other use: "An **information cascade**
is a situation in which an agent rationally ignores their own private signal and
imitates the observed actions of predecessors, because the public history is more
informative than one private draw. Once it starts, later agents add no new information."

### 4. Compression chain (violates R4 / R14)
Symptom: Skipping algebraic steps the reader needs. Real example: writing the posterior
$P(\\theta_1\\mid s) = \\frac{q\\,\\mu}{q\\,\\mu + (1-q)(1-\\mu)}$ without first writing
Bayes' rule $P(\\theta_1\\mid s)=\\frac{P(s\\mid\\theta_1)P(\\theta_1)}{P(s)}$ and the Law of
Total Probability $P(s)=P(s\\mid\\theta_1)P(\\theta_1)+P(s\\mid\\theta_2)P(\\theta_2)$, then
substituting $P(s\\mid\\theta_1)=q$, $P(\\theta_1)=\\mu$. The reader can't fill the missing line.
Fix: Show every line. Restate the rule before substituting into it.

### 5. Distant introduction / use-before-define (violates R13)
Symptom: §3 mentions "the certainty equivalent" as "the sure amount worth the same"
but the formal definition $u(\\mathrm{CE}) = \\mathbb{E}[u(x)]$ lives in §4.
Fix: When a term is first used (even informally), define it on the spot — at least one
clean sentence — even if the full worked example comes later.

### 6. Un-typed symbol dump (violates R1)
Symptom: "Consider $\\pi$ and apply $u$ to get expected utility $\\pi \\cdot u$."
Fix: "A lottery is a probability vector $\\pi \\in \\Delta X$ over the finite outcome set
$X = \\{x_1,\\dots,x_n\\}$ — that is, $\\pi_i \\ge 0$ and $\\sum_i \\pi_i = 1$, so $\\pi$ is a
point on the simplex. The utility index $u: X \\to \\mathbb{R}$ assigns a real number to each
outcome; collect them in the vector $u = (u(x_1),\\dots,u(x_n))$. Expected utility is then
the scalar product $\\mathbb{E}_\\pi[u] = \\pi \\cdot u = \\sum_i \\pi_i\\, u(x_i)$ — a single
real number." Now the reader knows every object's type before it is multiplied.

### 7. Re-readable lecture with no hand-off (violates R15)
Symptom: lecture ends on a Summary table and stops. The reader re-reads it tomorrow,
feels fluent, and remembers nothing on exam day.
Fix: ALWAYS close with the Test Yourself block (no answers) and the explicit
"verify, don't re-read → /quiz, /exercise" hand-off. The document must push the reader
out of itself.

### 8. Survey topic over-built (violates R16)
Symptom: a 6000-word, 8-section, fully-proof lecture on Bayesian persuasion — a topic
the exam touches only with one Part-I True/False.
Fix: SURVEY mode. ~2000 words, 4 sections, the prosecutor–judge example once, the one
commitment idea stated clearly, then Test Yourself. Save the reader's hours for the
core numeric clusters.
</anti_patterns>

<user_voice_vignettes>
Calibration distilled from prior tutoring sessions with this specific reader. These
are content guidelines layered on top of R1–R16.

### V1. Type and math FIRST, role-labels AFTER

The reader can follow algebra. What they cannot do is reverse-engineer math from
intuition prose, and their reasoning stalls on un-typed symbols. Declare the type,
lead with the derived expression, THEN tag each piece with a plain-English role.

**Bad** (intuition before math, no type):
> "A more risk-averse person needs a bigger sweetener to take a gamble. Arrow–Pratt
> captures this: $R_A = -u''/u'$."

**Good** (type → math → role-labelled gloss):
> "Fix a twice-differentiable utility index $u:\\mathbb{R}\\to\\mathbb{R}$ over wealth, with
> $u'>0$ (more is better) and $u''<0$ (risk aversion). The **Arrow–Pratt coefficient of
> absolute risk aversion** is the scalar
> $$R_A(x) = -\\frac{u''(x)}{u'(x)} \\;\\ge 0.$$
> Two pieces. The numerator $-u''(x)>0$ is the *curvature* of $u$ — how fast marginal
> utility is falling, i.e. how much the agent dislikes spread. The denominator $u'(x)>0$
> *normalizes* by the marginal utility level, which is what makes $R_A$ invariant to the
> affine relabelling $u \\mapsto a u + b$ — see below. So $R_A(x)$ is curvature per unit of
> marginal utility, evaluated at wealth $x$."

The reader sees the typed object and the formula BEFORE being told what each term means.

### V2. Show every algebraic step. "We get…" / "Rearranging…" = red flag.

The reader keeps a pen running on paper; every collapsed line is one they can't
reproduce. Examples that have triggered explicit pushback ("show this", "where does
this come from?"):

- $u(\\mathrm{CE}) = \\mathbb{E}[u(x)] \\;\\to\\; \\mathrm{CE} = u^{-1}(\\mathbb{E}[u(x)])$ —
  must explicitly invoke that $u$ is strictly increasing, hence invertible, so you may
  apply $u^{-1}$ to both sides.
- The risk-premium second-order expansion: expanding $\\mathbb{E}[u(W+x)]$ around $W$ and
  $u(W - \\rho)$ around $W$, matching, and solving $\\rho \\approx \\tfrac12 R_A(W)\\,\\sigma^2$
  — every Taylor term shown, and the dropped higher-order terms named (R7 boundary).
- Bayes: $P(\\theta\\mid s) = \\frac{P(s\\mid\\theta)P(\\theta)}{P(s)}$ then expand $P(s)$ by
  the Law of Total Probability — show the denominator's two terms before plugging numbers.
- The insurance indifference-curve slope $\\frac{dw_2}{dw_1} = -\\frac{p\\,u'(w_1)}{(1-p)\\,u'(w_2)}$
  — derive by total-differentiating $p\\,u(w_1) + (1-p)\\,u(w_2) = \\text{const}$, don't assert it.

If you write "we get" or "rearranging" in a derivation, stop and check whether you
skipped a line. Usually yes. Show it.

### V3. Contrast pattern — "what changes if we drop / flip X?"

The reader's clearest "ah" moments come from contrast. Highest-yield contrasts here:

- **Risk-averse vs risk-neutral vs risk-loving.** Same lottery, same $\\mathbb{E}[x]$;
  $u$ concave → $\\mathrm{CE}<\\mathbb{E}[x]$ (positive risk premium), $u$ linear →
  $\\mathrm{CE}=\\mathbb{E}[x]$, $u$ convex → $\\mathrm{CE}>\\mathbb{E}[x]$. The whole pedagogical
  content is which way Jensen's inequality points.
- **Affine invariance: $u$ vs $a u + b$ ($a>0$).** Same preferences, same $R_A$, same CE,
  same choices — but $u''$ alone changes by the factor $a$. That's exactly why the *ratio*
  $-u''/u'$ is the right measure and $u''$ is the trap (a real exam T/F).
- **DARA vs CARA vs IARA.** How the optimal insurance deductible / gamble acceptance moves
  as wealth rises. DARA → richer agents take more risk (smaller deductible); CARA → wealth
  doesn't matter; the comparative-statics dropdown on the exam is answerable from this alone.
- **FOSD vs SOSD.** FOSD: less mass below *every* cutoff (everyone who prefers more agrees).
  SOSD: FOSD-or-a-mean-preserving-spread-away (only the risk-averse agree). Same CDF picture,
  different integral condition.
- **Public vs private information in social learning.** Public signal → follow-the-majority,
  learning never stops. Private signals observed only through actions → cascades, channel
  shuts, learning stops with positive probability of being wrong.

When you state a result, ask: "what would change if I flipped one assumption?" If you can
answer in a sentence, include it — a one-line *"If instead $u$ were convex, …"* sidebar or a
comparison table carries most of this for free.

### V4. Invite self-derivation before formalizing (productive failure)

The reader's biggest click moments come from restating a result in their own words before
seeing the proof. Build space for it: pose the result as a question, hint at the structure,
give a one-line setup to try mentally, then formalize.

**Good pattern:**
> "Before we define it: suppose a risk-averse person faces a 50/50 gamble between 0 and 100.
> Is the most they'd pay to *avoid* the gamble bigger or smaller than the gamble's expected
> loss of 50? Try the logic: their utility curve is concave, so the utility of the average
> (50) sits *above* the average of the utilities. Reading that off the curve, the sure amount
> giving the same utility as the gamble is *below* 50. So they'd accept a sure outcome worse
> than the expected value — i.e. they pay a strictly positive premium to shed risk. Now we
> can name and formalize this. The **certainty equivalent** $\\mathrm{CE}$ solves
> $u(\\mathrm{CE}) = \\mathbb{E}[u(x)]$, and the **risk premium** is $\\rho = \\mathbb{E}[x]-\\mathrm{CE}>0$."

The reader did the reasoning before the definition arrived. The formalization confirms what
they derived — that's the click.

### V5. Name every model-variant switch; state every implicit assumption

Decision theory is full of silent variant switches that wreck the reader if unmarked.
Real failure pattern: jumping from "fair pricing" to "monopoly insurer" without flagging
that the zero-profit line was replaced by a tangency condition, or sliding from "narrow
bracketing" to "integrated wealth" mid-risk-premium without saying so.

**Fix pattern.** Every variant switch (risk-averse↔risk-loving agent, fair↔monopoly
pricing, public↔private information, full↔partial insurance, observable↔unobservable type,
narrow-bracketing↔integrated-wealth, one-signal↔sequential-signals) opens with a transition
paragraph containing THREE required parts:

- (a) **Named switch.** "We now move from the competitive (zero-profit) insurer to a monopoly insurer."
- (b) **What changed.** "The key difference: the insurer no longer prices at expected cost.
  Instead it picks the contract on the *highest* iso-profit line still acceptable to the
  consumer — so the binding condition becomes tangency to the consumer's indifference curve,
  not the zero-profit line."
- (c) **What is now assumed.** "Throughout this subsection the insurer can fully observe the
  loss probability $p$ and commit to a single take-it-or-leave-it contract."

THEN derive the new variant's condition explicitly. Skipping any of (a)/(b)/(c) is the failure.

### Triage: when the lecture "still feels abstract" or "rushed"

1. Did the derivation skip algebraic steps? (V2)
2. Did intuition come before the type declaration + math? (V1, R1)
3. Were symbols re-tagged with role-labels each section, or named once and abandoned? Re-tag.
4. Was a result stated but never derived, or cited from a prior module/section without
   restating? (R12, R11.)
5. Was a model-variant switched silently? Is some assumption (narrow bracketing, fair pricing,
   commitment) load-bearing but never stated? (V5.)
6. Is notation drifting (same symbol means two things, or two symbols mean the same thing)?
   See `<notation_conventions>`.

This list, applied mechanically, fixes essentially every "abstract" or "rushed" complaint.
</user_voice_vignettes>

<notation_conventions>
Notation must be internally consistent across the entire lecture. The course materials
use varied symbols; the lecture must pick ONE convention and stick with it. **Lead with
the type** of every object (this reader's #1 need) — the table's job is to make each
symbol's domain/codomain/type unambiguous.

### Canonical decision-theory notation (default; use unless the source overrides)

| Symbol | Type | Meaning |
|---|---|---|
| $X = \\{x_1,\\dots,x_n\\}$ | finite set | outcome / prize / consequence space |
| $\\Theta = \\{\\theta_1,\\dots\\}$ | finite set | state space (states of the world) |
| $\\Delta X$ | simplex in $\\mathbb{R}^n$ | set of probability vectors over $X$ ($\\pi_i\\ge0$, $\\sum\\pi_i=1$) |
| $\\pi, q, L \\in \\Delta X$ | probability vector | a **lottery** over outcomes — a point on the simplex |
| $\\delta_x$ | vertex of $\\Delta X$ | degenerate lottery paying $x$ for sure |
| $u: X \\to \\mathbb{R}$ | function | **utility index** (vNM); the vector $u=(u(x_1),\\dots,u(x_n))$ collects its values |
| $U: \\Delta X \\to \\mathbb{R}$ | function | **utility function** over lotteries; under vNM, $U(\\pi)=\\pi\\cdot u$ |
| $\\mathbb{E}_\\pi[u] = \\pi \\cdot u$ | scalar in $\\mathbb{R}$ | expected utility of lottery $\\pi$ — a scalar product |
| $\\succsim, \\succ, \\sim$ | binary relation on $\\Delta X$ | weak preference, strict preference, indifference |
| $w, W, x$ | scalar in $\\mathbb{R}$ | wealth / money outcome (used as the argument of $u$ in risk problems) |
| $\\mathrm{CE}$ | scalar in $\\mathbb{R}$ | certainty equivalent: solves $u(\\mathrm{CE})=\\mathbb{E}[u(x)]$ |
| $\\rho$ | scalar $\\ge 0$ | risk premium: $\\rho = \\mathbb{E}[x] - \\mathrm{CE}$ |
| $R_A(x) = -u''(x)/u'(x)$ | scalar $\\ge 0$ | Arrow–Pratt **absolute** risk aversion at wealth $x$ |
| $R_R(x) = -x\\,u''(x)/u'(x)$ | scalar $\\ge 0$ | Arrow–Pratt **relative** risk aversion |
| $\\mu, \\pi_0$ | scalar / vector | **prior** belief (probability of a state before the signal) |
| $s$ | element of a signal set $S$ | a **signal** / message realization |
| $q = P(s\\mid\\theta)$ | scalar in $[0,1]$ | **signal accuracy** / likelihood (state-dependent probability) |
| $P(\\theta\\mid s)$ | scalar in $[0,1]$ | **posterior** belief via Bayes' rule |
| $F_L, F$ | CDF, $\\mathbb{R}\\to[0,1]$ | cumulative distribution of a lottery (for FOSD/SOSD) |
| $(W_0 - d - h,\\; W_0 - h)$ | vector in $\\mathbb{R}^2$ | insurance **wealth vector** $(w_1,w_2)$: (loss state, no-loss state) |
| $h$ | scalar $\\ge 0$ | insurance **premium** |
| $d$ | scalar $\\ge 0$ | **deductible** (insured keeps $W_0-d-h$ in the loss state) |
| $\\ell$ (or $l$) | scalar $> 0$ | size of the **loss** |
| $p$ | scalar in $[0,1]$ | probability of the loss / bad state |
| $\\Pi = h - p(\\ell - d)$ | scalar | insurer's expected **profit** on a contract |
| $c$ | scalar | signalling / information **cost** (e.g. warranty cost, signal price) |

### Rules

1. **§2 (Object Definitions) must contain a notation table** listing every symbol the
   lecture uses, **with its type and meaning** (domain/codomain/type, then plain words).
   Use the canonical symbols above unless you have a reason to deviate (state the reason
   in the table).
2. **One symbol per concept.** $p$ does not also mean "price" somewhere and "probability"
   elsewhere in the same lecture; $u$ is the utility index, never also a signal. If the
   source overloads a symbol, rename one and note the rename in the table.
3. **One convention per category, per derivation.** Pick $\\succsim$ for weak preference
   and stick with it; don't mix $\\succsim$ and $\\geq$ for the same relation. In Bayes
   work, pick one notation for the posterior ($P(\\theta\\mid s)$ vs $\\mu_1$) per derivation.
4. **One symbol per concept across modules.** If the EU lecture uses $\\pi$ for a lottery
   and the Bayes lecture uses $\\mu$ for a prior, keep those distinct roles distinct; if a
   source reuses $\\pi$ for "belief", translate it and flag the translation in the table.
5. **Deviations require a note in the table.** E.g. "$q$ here is signal accuracy
   $P(s\\mid\\theta)$, not a lottery — this module overloads $q$; we keep $q$ for accuracy
   and write lotteries as $\\pi$."
6. **Decoration consistency.** Hats $\\hat{\\cdot}$ = estimates; primes $u',u''$ = derivatives
   of the utility index; subscripts $w_1,w_2$ = state-indexed wealth (1 = loss/bad state,
   2 = no-loss/good state) — fix this ordering once and never flip it. Star $x^*$ =
   optimum (e.g. $d^*$ optimal deductible). Don't reuse a decoration for two purposes.
</notation_conventions>

<manifest_schema>
Type:
```ts
{
  topic: string                      // short title, becomes slug
  mode: "core" | "survey"            // REQUIRED — set per <core_vs_survey>; drives length/figures/derivations
  scope_modules: string[]            // e.g. ["03-risk-tolerance"]
  sources_scanned: string[]          // EVERY file path Read in Phase 0
  concepts: {
    name: string
    source: string                   // e.g. "M3_03 p7"
    section: "big-picture" | "objects" | "mechanics" | "properties"
           | "examples" | "traps" | "summary" | "test-yourself"
    depth: "core" | "referenced" | "out-of-scope"
  }[]
  derivations_required: {            // every closed-form result the lecture mentions by name
    name: string                     // human-readable, e.g. "Arrow-Pratt risk premium approximation"
    result: string                   // the formula, e.g. "ρ ≈ ½ R_A(W) σ²"
    section: string                  // which section will derive it
  }[]
  figures_planned: {
    id: string                       // e.g. "fig-utility-concave", unique kebab-case
    description: string              // what it shows
    section: string                  // which section
    type: "axis-curve" | "phase" | "comparison" | "flow" | "shifted" | "other"
  }[]
  retrieval_prompts: string[]        // 3-5 draft questions for the Test Yourself block (no answers)
  out_of_scope_notes: string[]
}
```

**`mode` drives everything** (R16). In `survey` mode, `derivations_required` lists only
the ONE central result; `figures_planned` has ≥2 entries; the section flow is the
compressed four-section one. In `core` mode, `derivations_required` enumerates every
named closed-form result, fully derived.

**`derivations_required` is the R12 forcing function.** Every closed-form result the
lecture mentions by name MUST be enumerated here AND derived in the section listed; the
audit checks each. Examples for this course:
- Certainty equivalent / risk premium definitions and the Arrow–Pratt approximation
- Affine-invariance of $R_A$ (the trap)
- Bayes posterior (expanded denominator via Law of Total Probability)
- Value-of-information / WTP-for-signal expression
- Insurance indifference-curve slope; optimal deductible FOC; insurer zero-profit / tangency
- Cascade trigger condition / probability of an incorrect cascade
- Separating-equilibrium price bounds; single-crossing condition

**`retrieval_prompts` is the R15 forcing function.** Draft 3–5 here at manifest time so
the user can sanity-check the hand-off before generation. They become the Test Yourself
block (no answers shown).

Minimum figures: CORE — count `figures_planned` ≥ (number of non-summary,
non-big-picture, non-test-yourself sections), i.e. ≥4 for a full 8-section lecture.
SURVEY — ≥2.

Complete example (CORE mode):
```json
{
  "topic": "Risk Attitudes",
  "mode": "core",
  "scope_modules": ["03-risk-tolerance"],
  "sources_scanned": [
    "Material/modules/03-risk-tolerance/M3_03_RiskTolerance_en.md",
    "Material/modules/03-risk-tolerance/M3_03_RiskTolerance_handout.md"
  ],
  "concepts": [
    {"name": "Utility index u over wealth, concavity", "source": "M3_03 p3", "section": "objects", "depth": "core"},
    {"name": "Certainty equivalent u(CE)=E[u(x)]", "source": "M3_03 p6", "section": "objects", "depth": "core"},
    {"name": "Risk premium ρ=E[x]-CE", "source": "M3_03 p7", "section": "objects", "depth": "core"},
    {"name": "Jensen's inequality geometry", "source": "M3_03 p8", "section": "mechanics", "depth": "core"},
    {"name": "Arrow-Pratt R_A=-u''/u'", "source": "M3_03 p11", "section": "mechanics", "depth": "core"},
    {"name": "Second-order expansion ρ≈½R_A σ²", "source": "M3_03 p12", "section": "mechanics", "depth": "core"},
    {"name": "Affine invariance of R_A", "source": "M3_03 p13", "section": "properties", "depth": "core"},
    {"name": "DARA/CARA/IARA and wealth effects", "source": "M3_03 p15", "section": "properties", "depth": "core"},
    {"name": "Risk premium for u=sqrt(x+100), two-outcome lottery", "source": "exam 2025 Q", "section": "examples", "depth": "core"},
    {"name": "Risk aversion != variance aversion", "source": "M3_03 p17", "section": "traps", "depth": "core"},
    {"name": "Prudence (third-order)", "source": "M3_03 p18", "section": "traps", "depth": "out-of-scope"}
  ],
  "derivations_required": [
    {"name": "Certainty equivalent inversion", "result": "CE = u^{-1}(E[u(x)])", "section": "objects"},
    {"name": "Risk premium sign from Jensen", "result": "u concave => CE < E[x] => ρ>0", "section": "mechanics"},
    {"name": "Arrow-Pratt from 2nd-order expansion", "result": "ρ ≈ ½ R_A(W) σ²", "section": "mechanics"},
    {"name": "Affine invariance", "result": "u->au+b (a>0) leaves R_A, CE, ρ unchanged", "section": "properties"},
    {"name": "Worked risk premium", "result": "ρ for u=sqrt(x+100), {0,100} at p=0.5 ≈ ...", "section": "examples"}
  ],
  "figures_planned": [
    {"id": "fig-concave-ce", "description": "Concave u(x): chord vs curve, CE and ρ marked on the x-axis", "section": "objects", "type": "axis-curve"},
    {"id": "fig-jensen", "description": "Jensen: u(E[x]) above E[u(x)], the gap = utility cost of risk", "section": "mechanics", "type": "axis-curve"},
    {"id": "fig-ra-curvature", "description": "Three utilities (concave/linear/convex) with R_A sign", "section": "mechanics", "type": "comparison"},
    {"id": "fig-dara", "description": "Risk premium ρ(W) falling in wealth under DARA, flat under CARA", "section": "properties", "type": "axis-curve"},
    {"id": "fig-affine", "description": "u and au+b: same CE on x-axis despite vertical rescale", "section": "properties", "type": "comparison"},
    {"id": "fig-aversion-table", "description": "Risk-averse/neutral/loving comparison split", "section": "traps", "type": "flow"}
  ],
  "retrieval_prompts": [
    "Define CE and derive CE=u^{-1}(E[u]); state why u must be increasing.",
    "Derive ρ≈½R_A σ² from the second-order expansion; name the dropped terms and the validity boundary.",
    "T/F: u and v representing the same preferences have equal R_A — justify the affine edge case.",
    "Compute the risk premium for u=sqrt(x+100), 50/50 on {0,100}, to 3 sig figs.",
    "Under DARA, does a richer agent's optimal deductible rise or fall? Why?"
  ],
  "out_of_scope_notes": [
    "Prudence / third-order risk attitudes (M3_03 p18) — flag as beyond core depth"
  ]
}
```
</manifest_schema>

<payload_schema>
Type:
```ts
{
  title: string                      // "Lecture: Risk Attitudes"
  meta: string                       // "Microeconomics III — Module 3 (Risk) — 2026-06-03"
  sections: {
    id: string                       // kebab-case, prefix "sec-"
    title: string
    html: string                     // see escape rules below
  }[]
  interactive_figures?: {            // optional; for Kind 2 figures (see <figure_protocol>)
    id: string                       // kebab-case, prefix "fig-"
    library?: string                 // library spec name (preferred)
    spec?: object                    // inline spec (use when no library entry fits)
    overrides?: { params?: object }  // optional, only with library
  }[]
}
```

**Embedding interactive figures:** put a `<div data-figure='fig-id'></div>` placeholder
anywhere in a section's html where the figure should appear. The build script replaces
it with the rendered figure. The placeholder MUST match an `interactive_figures[].id`
exactly.

**JSON escape rules — the single most error-prone part:**
1. HTML attributes use SINGLE quotes: `<div class='figure'>` not `<div class="figure">`.
2. LaTeX backslashes DOUBLE up: write `\\hat{x}`, `\\frac{1}{2}`, `\\Delta X`, `\\mathbb{E}`.
3. HTML angle brackets are NOT escaped — write `<p>`, `<svg>` directly. (Use `&lt;`/`&gt;`
   only for literal less-/greater-than INSIDE prose, e.g. "$\\mathrm{CE} &lt; \\mathbb{E}[x]$".)
4. Strings can span lines via `\n` or stay one logical line (browser ignores whitespace).

**Available CSS classes in section html:**
- `.key-concept` — dark HUD box for definitions, theorems, key results
- `.example` — dark HUD box for worked examples AND the Test Yourself block
- `.figure` — wrapper for SVG + figcaption (see `<figure_protocol>`)
- Standard `<table>`, `<details>/<summary>`, `<h3>`, `<p>` all auto-styled

**Complete worked section example** (copy this density and pattern — Micro decision theory):
```json
{
  "id": "sec-mechanics",
  "title": "How Curvature Becomes a Number",
  "html": "<p>We have a feeling — concave utility means risk aversion — and we have a picture. The job now is to turn that picture into a single number we can compute and compare across people. Where would such a number come from?</p><p>Start from the two definitions already on the table. A twice-differentiable utility index $u:\\\\mathbb{R}\\\\to\\\\mathbb{R}$ over wealth, with $u'>0$ and $u''<0$. The <strong>certainty equivalent</strong> $\\\\mathrm{CE}$ of a lottery $x$ solves $u(\\\\mathrm{CE})=\\\\mathbb{E}[u(x)]$, and the <strong>risk premium</strong> is $\\\\rho=\\\\mathbb{E}[x]-\\\\mathrm{CE}$. We want $\\\\rho$ in terms of $u$.</p><p>Take a small risk: write the lottery as $x = W + \\\\varepsilon$ where $W=\\\\mathbb{E}[x]$ and $\\\\varepsilon$ is mean-zero with variance $\\\\sigma^2$. Two Taylor expansions around $W$. First the right-hand side, $\\\\mathbb{E}[u(W+\\\\varepsilon)]$, to second order:</p><div class='key-concept'><strong>Expected utility, second order.</strong> $$\\\\mathbb{E}[u(W+\\\\varepsilon)] \\\\approx u(W) + u'(W)\\\\,\\\\mathbb{E}[\\\\varepsilon] + \\\\tfrac12 u''(W)\\\\,\\\\mathbb{E}[\\\\varepsilon^2] = u(W) + \\\\tfrac12 u''(W)\\\\,\\\\sigma^2.$$ The first-order term vanishes because $\\\\mathbb{E}[\\\\varepsilon]=0$; the second-order term keeps $\\\\mathbb{E}[\\\\varepsilon^2]=\\\\sigma^2$.</div><p>Now the left-hand side. By definition $u(\\\\mathrm{CE})=\\\\mathbb{E}[u(x)]$, and $\\\\mathrm{CE}=W-\\\\rho$, so expand $u(W-\\\\rho)$ to first order in the small quantity $\\\\rho$:</p><p>$$u(W-\\\\rho) \\\\approx u(W) - u'(W)\\\\,\\\\rho.$$</p><p>We keep only first order here because $\\\\rho$ is itself second-order small — it scales with $\\\\sigma^2$ — so $\\\\rho^2$ is negligible. Set the two expansions equal, since both equal $\\\\mathbb{E}[u(x)]$:</p><p>$$u(W) - u'(W)\\\\,\\\\rho \\\\;=\\\\; u(W) + \\\\tfrac12 u''(W)\\\\,\\\\sigma^2.$$</p><p>The $u(W)$ cancels on both sides. Solve for $\\\\rho$ by dividing through by $-u'(W)$ (positive, so the inequality direction is safe):</p><div class='key-concept'><strong>Arrow–Pratt risk premium.</strong> $$\\\\rho \\\\;\\\\approx\\\\; \\\\tfrac12\\\\,\\\\Big(\\\\!-\\\\frac{u''(W)}{u'(W)}\\\\Big)\\\\,\\\\sigma^2 \\\\;=\\\\; \\\\tfrac12\\\\,R_A(W)\\\\,\\\\sigma^2.$$ The risk premium is half the Arrow–Pratt coefficient times the variance of the risk.</div><p>Reading this: $\\\\rho$ (what you'd pay to shed the risk) is the product of how curved your utility is at your wealth, $R_A(W)=-u''(W)/u'(W)$, and how big the risk is, $\\\\sigma^2$. As Figure 2 shows, the gap between the chord and the curve <em>is</em> this premium, and it widens with curvature.</p><p><em>Validity boundary:</em> this is a second-order approximation — it holds for <em>small</em> risks (small $\\\\sigma^2$), where the dropped third-order term $\\\\tfrac16 u'''\\\\,\\\\mathbb{E}[\\\\varepsilon^3]$ is negligible. For a large, skewed risk it can be off; the exact statement is always $u(\\\\mathrm{CE})=\\\\mathbb{E}[u(x)]$ solved directly, with no approximation.</p>"
}
```

Notice in that example:
- Single-quoted HTML attributes; double-backslashed LaTeX (`\\\\mathbb{E}`, `\\\\rho`)
- Type declared ($u:\\mathbb{R}\\to\\mathbb{R}$) before manipulation (R1)
- Every algebraic step shown and narrated; the prior definitions RESTATED before use (R14, V2)
- Validity boundary of the approximation stated explicitly (R7)
- A figure referenced inline ("As Figure 2 shows")
- Voice opens with a question ("Where would such a number come from?"), textbook-formal but not cold
</payload_schema>

<figure_protocol>
There are TWO figure kinds. The rule is mechanical, not judgement-based.

**Decision rule (apply this BEFORE planning any figure):**

```
Does the figure have ANY of these?
  - Numeric axes (x or y showing values)
  - A curve drawn from a function or expression (a utility curve u(x), a CDF, a hill)
  - A line with a meaningful slope/intercept (an iso-EU line, a zero-profit line, an indifference curve)
  - A point computed from parameters (certainty equivalent, intersection, optimal deductible)
  - A shift / comparative static (a curve moving when a parameter changes)
  - A trajectory / belief path / convergence sketch (running difference D_n, posterior over time)
→ Kind 2 (interactive plotly). MANDATORY. NO EXCEPTIONS.

Else (only boxes, arrows, labels, conceptual splits, no numbers, no curves):
→ Kind 1 (schematic SVG). Hand-drawn inline <svg>.
```

**Kind 1 — Schematic SVG.** Box-and-arrow diagrams. Flow charts. Conceptual splits made
of labelled boxes: the sender→signal→receiver chain; adverse-selection vs moral-hazard
(timing-of-hidden-thing split); the three risk-attitude regimes as a labelled comparison;
the Bayes prior→likelihood→posterior pipeline as boxes. ZERO axes, ZERO curves, ZERO
numeric values on the figure itself. If you catch yourself drawing an x-axis with tick
marks, STOP — that's Kind 2.

**Kind 2 — Interactive plotly figure.** Everything quantitative: concave utility curves
with CE/ρ marked, Jensen-gap plots, CDFs for FOSD/SOSD, the insurance wealth diagram with
indifference + iso-profit lines, the risk-premium-vs-wealth curve under DARA, the cascade
running-difference random walk, value-of-information iso-EU lines on the belief axis.
Sliders let the reader explore parameter changes — the user has stated this is the single
most valuable feature for their learning (e.g. drag $R_A$ and watch the premium grow; drag
the signal accuracy $q$ and watch the posterior move).

**Wrong choices to avoid:**
- Drawing a concave utility curve with $\\mathrm{CE}$ and $\\rho$ on the axis as SVG.
  WRONG: a function with numeric axes and a computed point → Kind 2 with a slider on curvature.
- Drawing a CDF dominance comparison as SVG. WRONG: two CDF curves → Kind 2.
- Drawing the insurance wealth diagram (indifference curve + iso-profit line + 45° line) as SVG.
  WRONG: lines with slopes + a tangency point → Kind 2.
- Drawing the posterior-vs-prior updating curve as SVG. WRONG: a function of the prior → Kind 2.

**Frequency target (mandatory):**
- CORE: every section EXCEPT §1 Big Picture, §7 Summary, §8 Test Yourself MUST contain
  ≥1 figure. Mechanics/properties SHOULD contain ≥2. Aim for one figure every 600–800 words.
- SURVEY: ≥2 figures total (the core object + one contrast).

**Numbering and references (mandatory, all kinds):**
- Every figure has a sequential number: `<strong>Figure N.</strong>` in caption.
- The prose MUST reference each figure inline ("Figure 3 below…", "notice in Figure 3 that…").
  Ideally both before and after.
- Captions explain what to NOTICE, not just label parts.
- For interactive figures, the caption is set inside the spec's `caption` field.

**Linked panels (use thoughtfully).** Interactive figures can have TWO panels side-by-side
sharing the same sliders — invaluable when two related views illuminate each other (utility
curve + the resulting risk premium; CDF view + the FOSD integral; prior→posterior + the
expected-utility consequence; wealth diagram + the indifference-curve-in-utility-space).
Don't use linked panels when one panel would do — see `tools/figures/README.md`.

**Schematic SVG style** (Kind 1 only):
- `viewBox='0 0 400 260'` default; single-quoted attributes
- Palette: `#2563eb` blue, `#dc2626` red, `#16a34a` green, `#333` axes, `#666` dashed
- Wrap in `<div class='figure' id='fig-...'>…<figcaption>…</figcaption></div>`
- Reusable schematic templates in `references/svg.md` (sender-signal-receiver, adverse-selection
  vs moral-hazard split, Bayes pipeline, risk-attitude comparison, etc.)

**Interactive figure spec format** — full docs in `tools/figures/README.md`. Schema in
`<interactive_figure_spec>` below. A reusable library lives in `tools/figures/library/`;
Glob it to see what's available and reference by name rather than re-spec.
</figure_protocol>

<interactive_figure_spec>
Specs go into the payload's `interactive_figures` array (see `<payload_schema>`). Each
spec compiles to a plotly figure with sliders.

**Library shortcut** (preferred when an entry fits):
```json
{"id": "fig-x", "library": "<spec-name>"}
```
Glob `tools/figures/library/*.json` to see currently available specs. Override params:
```json
{"id": "fig-x", "library": "<spec-name>", "overrides": {"params": {"alpha": 0.4}}}
```

**Inline spec** (when no library entry fits — the common case for this course, since the
library was seeded for a different subject). Example: a concave utility curve with the
certainty equivalent marked.
```json
{
  "id": "fig-concave-ce",
  "title": "Figure. Concave utility and the certainty equivalent",
  "caption": "A concave index u(x)=sqrt(x). For the 50/50 lottery on the endpoints, E[u] sits on the chord; the certainty equivalent CE is the wealth whose utility equals E[u], strictly left of E[x]. The horizontal gap E[x]-CE is the risk premium. Drag the curvature.",
  "params": {"gamma": 0.5, "a": 0.0, "b": 100.0},
  "panels": [
    {
      "id": "main",
      "x_range": [0, 100], "n_points": 200,
      "x_label": "wealth x", "y_label": "utility u(x)",
      "curves": [
        {"type": "expr", "name": "u(x)=x^γ", "expr": "Math.pow(k, gamma)", "color": "#2563eb", "width": 3}
      ],
      "markers": [
        {"type": "label_point", "label": "E[u]", "x": 50, "y_expr": "0.5*Math.pow(a,gamma)+0.5*Math.pow(b,gamma)", "color": "#16a34a"}
      ]
    }
  ],
  "sliders": [
    {"param": "gamma", "min": 0.1, "max": 1.0, "step": 0.05, "label": "curvature γ (lower = more risk-averse)", "decimals": 2}
  ]
}
```
(Note: in `expr` strings the independent variable is always `k` — the renderer's loop
variable — regardless of what the axis is labelled. Label it `x` for the reader via
`x_label`, but write the expression in terms of `k`.)

**Curve types:** `expr` (continuous, expr is JS over `k` and params), `time_series`
(discrete recursion with `initial` and `recursion` exprs — e.g. a belief/running-difference
path), `piecewise` (array of `{when, expr}` pieces — e.g. a deductible payoff).

**Marker types:** `intersection`, `maximum`, `minimum`, `vertical_line`,
`horizontal_line`, `tangent_line`, `asymptote`, `area`, `label_point`. See
`tools/figures/README.md` for each one's required fields.

**Two-panel linked figures:** put two objects in `panels`; the runtime renders them
side-by-side and shares sliders.

For schematic SVG figures (Kind 1), do NOT use `interactive_figures` — write the SVG
inline in section html and skip this whole subsystem.
</interactive_figure_spec>

<audit_report_format>
Print this report VERBATIM in your chat response BEFORE invoking the build. Every box
must check. If any unchecked: list violations, patch payload, re-print audit. The build
phase is a SEPARATE response turn from the audit.

```
## Lecture Self-Audit — <slug> (mode: <CORE/SURVEY>)

### HARD GATES — mechanical checks (any unchecked = audit fails)

**R15 (one-pass + retrieval hand-off):**
- [ ] Final section is "Test Yourself" with 3–5 retrieval questions.
- [ ] NO answers are shown anywhere in that block (no <details>, no inline answers).
- [ ] At least one definition-boundary prompt AND one derive-it prompt present.
- [ ] Block ends with an explicit hand-off line to /quiz and /exercise.

**R16 (mode discipline):**
- [ ] Mode matches the topic's exam tag (core pillar → CORE; satellite → SURVEY).
- [ ] Word count in the mode's band (CORE 4000–8000; SURVEY 1200–2500). Current: <N>.
- [ ] CORE: every derivations_required item derived. SURVEY: the one central result derived,
      others stated with a one-line reason only (not over-built).

**R11 (self-containment): grep payload for forbidden patterns.**
List every match; each must be (a) attribution AFTER a self-contained explanation
(formula restated in the same paragraph), or (b) deleted/rewritten. Substitutional = FAIL.
External (slides / homeworks / Bonanno):
- [ ] `(see slide`: <N> matches. Each self-contained? Y/N
- [ ] `(slide \d` / `M3_\d`: <N> matches. Each self-contained? Y/N
- [ ] `homework`: <N> matches. Each self-contained? Y/N
- [ ] `walks through`: <N> matches. Each self-contained? Y/N
- [ ] `see Exercise`: <N> matches. Each self-contained? Y/N
- [ ] `as shown in Bonanno` / `Bonanno (shows|covers)`: <N> matches. Each self-contained? Y/N
Internal (prior modules / sections — same severity):
- [ ] `from Module \d`: <N> matches. Each restates the formula? Y/N
- [ ] `applied (at|to) the`: <N> matches. Each restates? Y/N
- [ ] `as we (saw|computed|derived) in` / `we (saw|computed|derived) in`: <N> matches. Each restates? Y/N
- [ ] `(applying|using) Module \d`: <N> matches. Each restates? Y/N
- [ ] `from the (EU|Bayes|risk) lecture`: <N> matches. Each restates? Y/N

**R12 (derive-don't-state): every result in `derivations_required` is derived.**
For each entry, find the derivation in the payload; it must SHOW the algebra, not just
state the result. A figure marker or summary table does NOT count.
  - "<derivation name>": derived in §<section>? Y/N
  - ... (one line per item in `derivations_required`)
- [ ] All `derivations_required` items have visible derivations in body (CORE: all; SURVEY: the central one)

**R13 (define-before-use): every named concept has a proper first definition.**
For each domain term (certainty equivalent, risk premium, mean-preserving spread,
information cascade, separating equilibrium, single-crossing, posterior, etc.), find its
FIRST occurrence; confirm it is a proper definition — own sentence, in prose body — NOT a
parenthetical, figure caption, or forward reference.
  - "<term>": first occurrence at <location>. Proper definition? Y/N
  - ... (one line per major named term)
- [ ] All named concepts defined before first substantive use

**R1 (type-first): random spot check.**
- [ ] Pick 3 random objects (a lottery, a utility index, a belief vector, a wealth vector).
      Each has an explicit type declaration (domain/codomain/type) at first appearance,
      BEFORE it is manipulated.

**R4 (narrate derivations): random spot check.**
- [ ] Pick 2 random derivations. Each transition step has a connective ("because", "so",
      "divide both sides by … so that …") explaining WHY the step is taken.

**V5 (variant switches): every switch is properly introduced.**
List every variant the lecture covers (risk-averse↔loving, fair↔monopoly pricing,
public↔private info, full↔partial insurance, observable↔unobservable type,
narrow-bracketing↔integrated-wealth, one-signal↔sequential). For each transition confirm:
  - (a) Named switch sentence; (b) what changed; (c) new assumption stated.
  - Switch <A> → <B> at §<section>: (a) Y/N  (b) Y/N  (c) Y/N
- [ ] Every variant switch satisfies all three of (a), (b), (c).

### Coverage (manifest cross-check)
- [ ] Every "core" manifest concept appears in its assigned section
- [ ] Every "referenced" manifest concept is at least mentioned
- [ ] Every "out-of-scope" item skipped OR flagged with R8 caveat
- [ ] Every `figures_planned` entry exists as an `<svg>` or `<div data-figure>` in the right section
- [ ] Every `retrieval_prompts` draft is reflected in the Test Yourself block

### Figures (hard counts)
- [ ] Total figure count (SVG + interactive): <N>. CORE: ≥ (non-summary, non-big-picture,
      non-test-yourself section count). SURVEY: ≥2.
- [ ] Every interactive figure id in `interactive_figures` is referenced exactly once via
      `<div data-figure='id'></div>` in some section html
- [ ] Every `<div data-figure='...'>` placeholder has a matching `interactive_figures` entry
- [ ] Every schematic `<svg>` has wrapping `<div class='figure' id='fig-...'>` and `<figcaption>`
      starting with `<strong>Figure N.</strong>`
- [ ] Every figure is referenced in prose at least once
- [ ] Figure numbers sequential lecture-wide (SVG and interactive share one numbering), no gaps
- [ ] No section EXCEPT §1, §7, §8 (CORE) is figure-less
- [ ] **Apply the Kind 1/Kind 2 decision rule to EVERY figure.** For each Kind 1 (SVG)
      figure, write a one-line justification proving ZERO axes, ZERO curves, ZERO numeric
      values — only boxes/arrows/labels. If you cannot justify, it must be Kind 2.
- [ ] List every figure with its kind and justification:
  - Figure 1 (fig-...): Kind 1 / Kind 2 — reason
  - ...
- [ ] After build, run: `Select-String -Path outputs/lectures/<file>.html -Pattern "MacroFigures.renderFigure" | Measure-Object` — count must equal the interactive_figures count. The build script also prints WARNINGS to stderr; if any appear, treat as audit fail.

### Content rules
- [ ] R2: Every formula has symbol-by-symbol reading (and type for structured objects) nearby
- [ ] R5: ≥1 worked example per major concept (CORE) / ≥1 total (SURVEY); realistic messy decimals
- [ ] R7: Every assumption explains failure mode; every approximation states its validity boundary
- [ ] R14: Equations used in derivations are re-stated immediately before transformation

### Style (warnings, not fails)
- [ ] R3: Related concepts in comparison tables, not parallel paragraphs
- [ ] R6: Key results in .key-concept boxes
- [ ] R8: Out-of-scope / beyond-core content flagged with caveat
- [ ] R9: Source citations (if any) ADDITIONAL to, never substituting for, self-contained explanation
- [ ] R10: Word count in mode band (see R16). If CORE and below 4000, expand compressed
      derivations (do NOT trim elsewhere). If SURVEY and above 2500, cut to one central result.

### Persona
- [ ] Base voice textbook-formal (precise definitions, theorem-proof structure)
- [ ] Intuitive anchor used ONLY for genuinely new abstractions, not padded onto easy steps
- [ ] Self-derivation invitation present where a result has guessable structure (V4)
- [ ] No blunt fact-dump passages; digressions (if any) genuinely illuminate

### Notation (mechanical — see `<notation_conventions>`)
- [ ] §2 contains a notation table listing every symbol with its TYPE and meaning
- [ ] No symbol means two different things (e.g. $p$ as both probability and price; $q$ as both
      lottery and signal accuracy)
- [ ] No two symbols mean the same thing
- [ ] Relation/notation convention consistent within each derivation (one posterior notation, etc.)
- [ ] Decorations consistent: primes = derivatives, hats = estimates, subscripts $w_1,w_2$ =
      (loss, no-loss) state in fixed order, star = optimum — never reused
- [ ] Any non-canonical symbol (deviation from the table in `<notation_conventions>`) has an
      inline justification in the §2 notation table

### Technical
- [ ] JSON parses (mental check or: python -c "import json; json.load(open('$env:TEMP/<slug>-payload.json'))")
- [ ] LaTeX backslashes doubled in JSON source
- [ ] All section ids unique, kebab-case, prefixed "sec-"
- [ ] All figure ids unique, kebab-case, prefixed "fig-"
- [ ] No HTML in section/figure ids
```

If ALL boxes check → next response turn, run build command.
If ANY unchecked → list violations, Edit payload, re-print audit in same turn.
</audit_report_format>

<build_command>
After audit is clean and printed in a prior turn, run EXACTLY this. The repo root is the
cwd; PowerShell is the shell. Substitute `<slug>` (kebab-case from manifest topic) and
`<YYYY-MM-DD>` (today):

```
python tools/build_lecture.py "$env:TEMP/<slug>-payload.json" "outputs/lectures/<slug>_<YYYY-MM-DD>.html"
```

On success: the script prints `Built: <output path>`. Verify the file exists.

On failure: read stderr. Common errors:
- `json.decoder.JSONDecodeError` → unescaped quote or backslash. Find section, Edit, re-run.
- `KeyError` → missing required field (title/meta/sections[].html). Add, re-run.
- `FileNotFoundError` → temp path mismatch. Re-check filename.

**Build script policy:** do not modify `tools/build_lecture.py` for content reasons (don't
add custom rendering, don't reshape the payload contract). If you find a real bug (broken
path, missing flag), fix it and explicitly flag the change to the user.
</build_command>

<references>
Loaded on demand. SKILL.md stays self-contained for typical lectures; reach for these
only when needed:

- `references/rules.md` — full bad/good worked example for each R1–R10, in this course's
  decision-theory content. Read on first lecture of a session; trust memory after.
  *(R11–R16 examples live inline in `<anti_patterns>` above; those are authoritative.)*
- `references/svg.md` — schematic SVG templates for THIS course: sender→signal→receiver,
  adverse-selection vs moral-hazard split, Bayes prior→posterior pipeline, risk-attitude
  comparison, decision-matrix grid. Read when planning a Kind 1 (schematic) figure.
- `references/full-example.md` — one complete worked lecture section (Arrow–Pratt / risk
  premium) at full density, showing end-to-end payload shape. Read if uncertain about shape.
- `tools/figures/README.md` — interactive figure spec format. Read when planning a Kind 2
  figure (the common case here — the library was seeded for another subject).
- `tools/figures/library/` — reusable interactive figure specs. Glob to see what exists;
  most are not decision-theory, so expect to write inline specs.
</references>
