# Setting up the workspace for a new subject

This workspace (lectures, quizzes, exercises, exam simulations) is designed to be cloned per subject. The pipeline, templates, and skill scaffolding are subject-agnostic; only the course content, exam profile, and a few CLAUDE.md files are subject-specific.

Budget: **~1-2 hours for the first migration**, ~30 min for subsequent ones once you have the rhythm.

---

## TL;DR — three categories of files

### Copy wholesale (no edits needed)

These work identically across subjects. Just paste them into the new workspace.

- `tools/` — the entire folder (build scripts, templates, styling, setup)
- `docs/COGNITIVE_PREFS.md` — describes how *you* learn; subject-independent
- `docs/OUTPUT_CONVENTIONS.md` — pipeline + filename rules
- `.claude/skills/` — the entire folder (skill scaffolding); calibration paragraphs *inside* may need light edits later
- `.claude/settings.json` — permissions allowlist
- `.gitignore`

### Copy and edit (structure stays, content changes)

These have a fixed shape but subject-specific content. Copy them as a starting point, then rewrite the content.

- `CLAUDE.md` (root) — swap subject name, instructor, module count, file conventions
- `docs/EXAM_PROFILE.md` — rewrite from the new course's past exams

### Do NOT copy (create fresh)

These are entirely subject-specific and would mislead the agent if carried over.

- `Material/` — all of it. The new subject has different PDFs, modules, slides
- `docs/LEARNING_STATE.json` — reset to `{ "subject": "...", "term": "...", "topics": [], "quiz_attempts": [] }`
- `outputs/` — wipe contents; keep the four empty subfolders (`lectures/`, `quizzes/`, `exercises/`, `exams/`)
- `memory/` — this lives at `~/.claude/projects/<project-path>/memory/`, automatically isolated per project. Don't touch.
- `.git/` — `git init` fresh in the new workspace

---

## Step-by-step procedure

### Step 1 — Create the new workspace folder

```powershell
$NEW = "C:\Users\killian\Documents\Books Uni\Bachelor\S4\HSG\<NewSubject>"
New-Item -ItemType Directory -Path $NEW
```

Pick a short, clear folder name — it appears in the Claude Code project path.

### Step 2 — Copy the subject-agnostic files

From inside the current Macro workspace, in PowerShell:

```powershell
$SRC = "C:\Users\killian\Documents\Books Uni\Bachelor\S4\HSG\Macro"
$DST = $NEW   # set in step 1

# Wholesale copies
Copy-Item -Recurse "$SRC\tools" "$DST\tools"
Copy-Item -Recurse "$SRC\.claude" "$DST\.claude"
Copy-Item "$SRC\.gitignore" "$DST\.gitignore"

# Two of the three docs files are reusable as-is
New-Item -ItemType Directory -Path "$DST\docs" | Out-Null
Copy-Item "$SRC\docs\COGNITIVE_PREFS.md" "$DST\docs\COGNITIVE_PREFS.md"
Copy-Item "$SRC\docs\OUTPUT_CONVENTIONS.md" "$DST\docs\OUTPUT_CONVENTIONS.md"
```

### Step 3 — Create the empty subject-specific structure

```powershell
# Empty Material/ folder structure
New-Item -ItemType Directory -Path "$DST\Material"
New-Item -ItemType Directory -Path "$DST\Material\modules"
New-Item -ItemType Directory -Path "$DST\Material\mock exam"   # only if applicable

# Empty outputs/ structure with the four subfolders
foreach ($sub in @('lectures', 'quizzes', 'exercises', 'exams')) {
  New-Item -ItemType Directory -Path "$DST\outputs\$sub" | Out-Null
}

# Empty LEARNING_STATE.json
@'
{
  "subject": "<NewSubjectName>",
  "term": "<Term Year>",
  "topics": [],
  "quiz_attempts": []
}
'@ | Out-File -Encoding utf8 "$DST\docs\LEARNING_STATE.json"
```

### Step 4 — Drop in the course materials

Put PDFs into the right places under `Material/`:

```
Material/
├── modules/
│   ├── module 1/
│   │   ├── Lecture 1a.pdf
│   │   ├── Lecture 1b.pdf
│   │   ├── Slides_Session1.pdf       (if applicable)
│   │   └── textbook_chN.pdf          (if the subject has a textbook)
│   ├── module 2/
│   │   └── ...
│   └── module N/
└── mock exam/
    └── Exam compilation.pdf          (or whatever past-exams document)
```

The folder naming convention is whatever fits the subject — keep it consistent and human-readable. The skill scaffolding doesn't hard-code module counts; it walks whatever's there.

Then run the extractor from the **new** workspace:

```powershell
cd $DST
python tools/setup/extract_all.py Material/
```

This produces, for every `<name>.pdf`, a sibling `<name>.md` (Docling text extraction with `## Page N` headers) and a `<name>.pages/p{NNN}.png` folder (per-page renders at ~200dpi). The extraction takes 5-30 min depending on PDF count and CPU.

If the subject has a single big textbook PDF that needs slicing into per-chapter slices, use `tools/setup/slice_textbook.py` (read its docstring for arguments).

**Formula model.** By default the extractor skips formula recognition (would take ~48h on CPU). Equations show up as `<!-- formula-not-decoded -->` markers in the .md. The skills already know about this and fall back to the per-page PNG when needed. If you want clean equations for a specific lecture (e.g. a math-heavy lecture you'll quote often), re-run with `--formula` on that PDF only.

### Step 5 — Write the four subject-specific files

These four are the *heart* of the per-subject configuration. Spend real time here — the better these are, the less you have to babysit the skills.

#### 5a. Root `CLAUDE.md`

Open `Macro/CLAUDE.md` as a reference. Keep the section structure intact (`<workspace_identity>`, `<operating_principles>`, `<on_session_start>`, `<global_rules>`, `<folder_map>`, `<skills>`, `<navigation>`). Swap:

- Subject name, code, instructor, term, exam date
- Module count and topic summaries inside `<workspace_identity>`
- The PNG-fallback rule's note about which files have clean math vs. need PNG fallback — re-check after extraction
- The skill list under `<skills>` — only keep skills that actually apply (see Step 6)

The `<operating_principles>` section is universal; do not edit.

#### 5b. `docs/EXAM_PROFILE.md`

This is the highest-leverage file in the whole workspace. The skills read it to calibrate question types, verb-pair patterns, grading scale, and topic emphasis.

Compile (or obtain) **at least 2-3 past exams** for the new subject. For each:

- What's the format? (essay, MCQ, problems, mixed)
- How many questions, what point distribution, what time limit
- What verb pairs recur? ("Describe + critique", "Derive + interpret", "Compute + explain", etc.)
- Which topics appear and in what frequency
- What does the grading scale look like (out of 6, out of 100, letter grades?)
- What separates passing from acing? (often: intuition over math, diagram included, application beyond the model)

The current `docs/EXAM_PROFILE.md` is structured around 8 named sections inside `<>` tags. Keep that structure (the skills grep for those tags); rewrite the content.

#### 5c. `docs/LEARNING_STATE.json`

Already created empty in step 3. Will populate organically as you generate content. Don't pre-fill.

#### 5d. Per-module `CLAUDE.md` files

Inside each `Material/modules/<N>/`, write a small `CLAUDE.md` that:

- Lists the files in the module with a one-line summary each
- Maps to textbook chapters if applicable
- Notes cross-module connections (which earlier topics this builds on, which later ones extend it)
- Flags known extraction issues if you find any while reading the .md files

These get loaded automatically when you `cd` into the module folder. They're what let the agent answer "what's in module 3?" instantly without rescanning files. ~30 lines each is the right size.

Also write `Material/CLAUDE.md` (pointer to mock exam + modules folder) and `Material/modules/CLAUDE.md` (course overview, module table, summary of each module). Copy the current Macro versions as templates and rewrite.

### Step 6 — Calibrate the skills (only the ones that apply)

The skill **infrastructure** (Phase 0-7 procedure, JSON payload schemas, build commands, audit rules) is fully reusable. What may need tuning is the **content calibration** inside each `SKILL.md` — question types, depth, format.

Per-skill triage:

- **`/lecture`** — most generic of the four. Almost always works unchanged. The only edit you might need: if the new subject is purely computational (no narrative content), drop the "discovery voice" persona section. Otherwise leave alone.

- **`/quiz`** — moderate edits. The current quiz skill uses 11 question types calibrated for Cozzi's essay-style exam (testing intuition, naming, common traps). For an MCQ-heavy exam, that's the right shape; for a problem-set exam, you'll want more numeric-answer questions. Re-read the question-type distribution in the skill and adjust.

- **`/exercise`** — moderate-to-heavy edits. The "5 exercises, compound sub-moves, ~1500-word solutions" structure was specifically built for proof-drilling on Cozzi's derivation-style exam. For a subject where exercises are case studies or empirical analysis, the compound structure may not fit. Read the current skill and decide whether to keep the 5-exercise scaffold or rewrite.

- **`/exam`** — heaviest edits if the format changes. The current skill produces 4 essays at 25% each because that's Cozzi's format. If the new subject is 90-minute MCQ + short-answer, this skill needs rewriting from scratch (or dropping). The `EXAM_PROFILE.md` you wrote in step 5b is the input that drives this.

Rule of thumb: **don't pre-calibrate**. Run each skill once on a topic you know well, look at the output, and edit the SKILL.md only for the things that came out wrong. The audit-gate pattern (Phase 4 in every skill) means most errors are visible.

### Step 7 — Git init + smoke test

```powershell
cd $DST
git init
git add .
git commit -m "Initial setup from Macro III template"
```

Then smoke-test each skill on the smallest unit:

```
/lecture     <pick the simplest module/topic>
/quiz        <same topic>
/exercise    <same topic>
/exam        <full module>
```

If a skill's output looks wrong, the fix is almost always in its SKILL.md, not in the build scripts or templates. Don't touch `tools/` unless you find a genuine bug.

---

## Appendix A — file-by-file inventory

Reference table. ✓ = copy directly; ✏ = copy then edit; ✗ = do not copy; ○ = create fresh.

| Path | Action | Notes |
|---|---|---|
| `tools/` (entire folder) | ✓ | Build scripts, templates, styling — never edit for content reasons |
| `tools/SETUP.md` | ✓ | This file |
| `.claude/skills/` | ✓ | Skill scaffolding stays; calibration paragraphs *inside* may need light edits later (Step 6) |
| `.claude/settings.json` | ✓ | Permissions allowlist |
| `.claude/settings.local.json` | ✗ | Personal local settings; let it regenerate |
| `.gitignore` | ✓ | Already excludes outputs/, .pages/, etc. |
| `docs/COGNITIVE_PREFS.md` | ✓ | How *you* learn; subject-agnostic |
| `docs/OUTPUT_CONVENTIONS.md` | ✓ | Pipeline + filename rules |
| `docs/EXAM_PROFILE.md` | ✏ | Same structure, new content |
| `docs/LEARNING_STATE.json` | ○ | Reset to empty (Step 3) |
| `CLAUDE.md` (root) | ✏ | Same structure, new subject metadata |
| `Material/` | ○ | Fresh PDFs + new module structure |
| `Material/CLAUDE.md` | ✏ | Pointer file — short, rewrite |
| `Material/modules/CLAUDE.md` | ✏ | Course overview — rewrite |
| `Material/modules/<N>/CLAUDE.md` | ○ | Per-module index — write fresh after extraction |
| `Material/modules/<N>/*.md` | ○ | Generated by `tools/setup/extract_all.py` |
| `Material/modules/<N>/*.pages/*.png` | ○ | Generated by `tools/setup/extract_all.py` |
| `outputs/lectures/` etc. | ○ | Empty subfolders; content generated by skills |
| `memory/` | ✗ | Lives outside the repo at `~/.claude/projects/...`; auto-isolated per project |
| `.git/` | ✗ | `git init` fresh |

---

## Appendix B — subject-format edge cases

Some configurations diverge enough from this template that the standard skills don't apply cleanly. Notes on what to do:

### MCQ-only exam (no essays)

- `/exam` is probably unnecessary — drop the skill or repurpose it
- `/quiz` becomes the centerpiece — expand it with more question types
- `/exercise` may still apply for computation-heavy subjects, drop otherwise

### Problem-set exam (calculations, derivations)

- `/exercise` is the centerpiece — already structured for derivation drilling
- `/quiz` shrinks (less use for MCQ recognition)
- `/lecture` still applies, with more worked examples

### Case-study / qualitative exam

- The compound-exercise structure won't fit; rewrite `/exercise` around case analysis
- `/lecture` shifts toward concept-mapping and applied frameworks
- `/exam` may need to model long-form analytical writing

### No textbook, lecture notes only

- Drop the `textbook_chN.pdf` slots in the Material/ structure
- Per-module CLAUDE.mds shrink (no "Textbook chapters" section)
- The `/lecture` skill's R8 ("supplement with own knowledge") gets more weight

### Multiple instructors / mixed lecture styles

- `docs/EXAM_PROFILE.md` should note who teaches what; their styles may differ
- Skill calibration may need to be split (e.g. one quiz style for instructor A, another for instructor B). Usually overkill — pick the dominant style.

---

## Appendix C — when to rewrite a skill vs. tweak it

If you find yourself editing more than ~30% of a SKILL.md to fit the new subject, **scrap that skill and write a new one from scratch.** The skill scaffolding (Phase 0-7, audit gates, JSON-payload pattern) is reusable; the content rules are not. Mixing partial-edit skills with their original calibration paragraphs produces confused, half-aligned output.

Signs you should rewrite:

- Exam format is fundamentally different (essay → MCQ, or vice versa)
- Question types in the calibration paragraph no longer apply to this subject
- The "verb pairs" or grading rubric have nothing in common with the new subject
- More than half the rules in `<rules>` are misaligned

Rewriting a skill from scratch takes 1-2 hours. Edit-creep takes the same time and produces worse output.
