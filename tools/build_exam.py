#!/usr/bin/env python3
"""Build exam HTML from JSON payload.

Usage: python build_exam.py <input.json> <output.html>

Simulates the real Microeconomics III (HSG 4,202) final: a Canvas-style,
auto-graded, mixed-format exam — NOT an essay exam. Structure:

  Part I   : ~10-15 STANDALONE conceptual items (mostly 2-option True/False
             definition-boundary traps, plus concept-label MCQ and a few
             one-shot numerics).
  Parts II-IV: 2-3 NAMED-AGENT SCENARIO CHAINS. Each is one storyline set up
             once, then 5-10 forward-dependent sub-questions that reuse earlier
             numeric answers, mixing numeric entry / dropdown / MCQ / checkbox.

Top-level payload:
  {
    "title": "...",
    "meta":  "...",
    "exam_info": {
      "total_minutes": 120,
      "num_questions": 38,          # auto-derived if omitted
      "total_points": 40,           # auto-derived from per-item points if omitted
      "format_note": "Canvas, closed-book, auto-graded. 4 parts."
    },
    "aids": ["one double-sided handwritten A4 note sheet",
             "TI-30-series calculator", "no formula sheet"],
    "body": [ <part>, ... ]         # ordered list of parts
  }

A <part> is:
  {
    "part": "I",                    # label shown in the divider
    "name": "Conceptual",           # short title
    "blurb": "optional one-line description",
    "items": [ <item> | <chain>, ... ]
  }

An <item> is one question. Common fields: id (unique int), topic (label),
points (float, default 1), stem (html). The "type" field selects the widget:

  type "tf"        True/False boundary trap.
      "statement": "<the claim>"   (rendered into the stem if stem omitted)
      "answer": "True" | "False"
      Optional "choices" override the default ["True","False"] labels.

  type "mcq"       Single-answer multiple choice (3-4 options; concept labels,
                   risk-attitude classification, candidate CE/price, etc.).
      "choices": [{"letter":"A","text":"...","defense":"why a partial-
                   understander picks this"}, ...]
      "correct": "B"

  type "numeric"   Free-text number entry, tolerance-banded (>=3 sig figs).
      "answer": 0.0131            (the exact/target value, shown on reveal)
      "tolerance": 0.0001         (symmetric band; OR give "band":[lo,hi])
      "unit": "optional suffix shown after the box (e.g. 'CHF', '%')"

  type "dropdown"  One prompt with several inline [Select] menus — comparative
                   statics ("optimal deductible [increases/decreases/constant]
                   because [DARA/IARA/CARA]") or structured fill-ins. Put a
                   placeholder {{blank_id}} in the stem for each menu.
      "blanks": [{"id":"dir","options":["increases","decreases","constant"],
                  "answer":"decreases"}, ...]

  type "checkbox"  Select-all-that-apply (e.g. "the separating equilibrium
                   exists for which values of c?"). Partial selections are wrong.
      "choices": [{"letter":"A","text":"...","defense":"..."}, ...]
      "correct": ["A","C"]

Every item carries an "explanation" (html, revealed after answering). In a
scenario chain, the explanation of a step may include a <div class="carry">…
</div> note flagging the number later steps reuse.

A <chain> is a named-agent scenario:
  {
    "type": "chain",
    "scenario": "Insurance — Edna",        # short title on the chain block
    "setup": "<html storyline, named agent, all parameters stated once>",
    "carry_note": "optional reminder that later steps reuse earlier answers",
    "items": [ <item>, <item>, ... ]       # forward-dependent sub-questions
  }
"""
import hashlib
import json
import os
import random
import re
import sys
from collections import Counter


# ── Banners ──────────────────────────────────────────────────────────────
def _build_exam_info(info, n_questions, total_points):
    if info is None:
        info = {}
    n = info.get("num_questions", n_questions)
    total = info.get("total_minutes", 120)
    pts = info.get("total_points", total_points)
    note = info.get("format_note", "")
    cells = (
        f'<div class="exam-info-cell"><span class="val">{n}</span>'
        f'<span class="lbl">questions</span></div>'
        f'<div class="exam-info-cell"><span class="val">{pts} pts</span>'
        f'<span class="lbl">total</span></div>'
        f'<div class="exam-info-cell"><span class="val">{total} min</span>'
        f'<span class="lbl">duration</span></div>'
        f'<div class="exam-info-cell"><span class="val">4</span>'
        f'<span class="lbl">parts</span></div>'
    )
    note_html = f'<div class="exam-info-note">{note}</div>' if note else ''
    return (
        '<div class="exam-info">'
        '<span class="exam-info-label">Exam format</span>'
        f'{cells}{note_html}'
        '</div>'
    )


def _build_aids(aids):
    if not aids:
        return ""
    chips = "".join(f'<span>{a}</span>' for a in aids)
    return (
        f'<div class="aids-strip"><strong>Permitted:</strong>{chips}</div>'
    )


# ── Item widgets ─────────────────────────────────────────────────────────
def _tags(q):
    style = q.get("type", "")
    label = _STYLE_LABELS.get(style, style)
    pts = q.get("points", 1)
    pts_str = (f"{pts:g}").rstrip()
    return (
        f'<div class="q-meta-tags">'
        f'<span class="q-points">{pts_str} pt{"s" if pts != 1 else ""}</span>'
        f'<span class="question-style">{label}</span>'
        f'</div>'
    )


_STYLE_LABELS = {
    "tf": "True / False",
    "mcq": "Multiple choice",
    "numeric": "Numeric entry",
    "dropdown": "Dropdown",
    "checkbox": "Select all",
}


def _topic_attr(q):
    return q.get("topic", "").replace('"', '&quot;')


def _explanation_html(q):
    expl = q.get("explanation", "")
    return f'<div class="explanation">{expl}</div>'


def _choice_html(c, onclick):
    letter = c["letter"]
    text = c["text"]
    defense = c.get("defense", "")
    def_html = f'<div class="choice-defense">{defense}</div>' if defense else ""
    chip = f'<span class="choice-letter"><span>{letter}</span></span>'
    return (
        f'<div class="choice" data-letter="{letter}" onclick="{onclick}">'
        f'{chip}<div class="choice-body">{text}{def_html}</div>'
        f'</div>'
    )


def _wrap_card(qid, q, inner, card_classes, data_attrs):
    topic = _topic_attr(q)
    pts = q.get("points", 1)
    attrs = " ".join(f'{k}="{v}"' for k, v in data_attrs.items())
    cls = " ".join(card_classes)
    return (
        f'<div class="{cls}" id="q-{qid}" data-topic="{topic}" '
        f'data-points="{pts}" data-done="0" {attrs}>'
        f'<div class="question-header">'
        f'<span class="question-number">Q{qid}</span>'
        f'{_tags(q)}'
        f'</div>'
        f'{inner}'
        f'</div>'
    )


def _reveal_block(qid, hint="Answer in your head first."):
    return (
        f'<button class="reveal-btn" type="button" onclick="reveal({qid})">'
        f'Reveal</button>'
        f'<span class="reveal-hint">{hint}</span>'
    )


def _build_tf(q):
    qid = q["id"]
    # Stem: explicit stem, else the statement claim.
    stem = q.get("stem") or q.get("statement", "")
    stem_html = f'<div class="question-stem">{stem}</div>'
    labels = q.get("choices", ["True", "False"])
    answer = q["answer"]
    choices_html = ""
    for lab in labels:
        onclick = f"pick({qid},'{lab}')"
        chip = f'<span class="choice-letter"><span>{lab[0]}</span></span>'
        choices_html += (
            f'<div class="choice" data-letter="{lab}" onclick="{onclick}">'
            f'{chip}<div class="choice-body">{lab}</div></div>'
        )
    inner = (
        f'{stem_html}{_reveal_block(qid)}'
        f'<div class="choices">{choices_html}</div>'
        f'{_explanation_html(q)}'
    )
    return _wrap_card(qid, q, inner, ["question-card"], {"data-correct": answer})


def _build_mcq(q):
    qid = q["id"]
    stem_html = f'<div class="question-stem">{q["stem"]}</div>'
    choices_html = "".join(
        _choice_html(c, f"pick({qid},'{c['letter']}')") for c in q["choices"]
    )
    inner = (
        f'{stem_html}{_reveal_block(qid)}'
        f'<div class="choices">{choices_html}</div>'
        f'{_explanation_html(q)}'
    )
    return _wrap_card(qid, q, inner, ["question-card"],
                      {"data-correct": q["correct"]})


def _build_checkbox(q):
    qid = q["id"]
    stem_html = f'<div class="question-stem">{q["stem"]}</div>'
    choices_html = "".join(
        _choice_html(c, f"toggle({qid},'{c['letter']}')") for c in q["choices"]
    )
    correct_attr = json.dumps(sorted(q["correct"])).replace('"', '&quot;')
    submit = (
        f'<div class="submit-row">'
        f'<button type="button" class="submit-btn" disabled '
        f'onclick="submitMulti({qid})">Submit</button>'
        f'<span>Select every option that applies — partial answers score 0.</span>'
        f'</div>'
    )
    inner = (
        f'{stem_html}{_reveal_block(qid)}'
        f'<div class="choices">{choices_html}</div>{submit}'
        f'{_explanation_html(q)}'
    )
    return _wrap_card(qid, q, inner, ["question-card", "multi"],
                      {"data-correct": correct_attr})


def _band(q):
    if "band" in q:
        lo, hi = q["band"]
    else:
        ans = float(q["answer"])
        tol = float(q.get("tolerance", abs(ans) * 0.01 if ans else 0.01))
        lo, hi = ans - tol, ans + tol
    return float(lo), float(hi)


def _fmt_num(x):
    s = f"{x:g}"
    return s


def _build_numeric(q):
    qid = q["id"]
    stem_html = f'<div class="question-stem">{q["stem"]}</div>'
    lo, hi = _band(q)
    target = q.get("answer", "")
    target_str = _fmt_num(target) if isinstance(target, (int, float)) else str(target)
    unit = q.get("unit", "")
    unit_html = f'<span class="unit">{unit}</span>' if unit else ""
    calc_html = (
        '<details class="calc-box"><summary>Optional — show your calculation '
        '(ungraded; partial-credit aid only)</summary>'
        '<textarea rows="2" placeholder="paste the formula / a one-line working"></textarea>'
        '</details>'
    ) if q.get("calc_box") else ""
    zone = (
        f'<div class="answer-zone">'
        f'<div class="numeric-entry">'
        f'<input type="text" inputmode="decimal" placeholder="your answer" '
        f'autocomplete="off">{unit_html}'
        f'</div>'
        f'<div class="numeric-feedback"></div>'
        f'{calc_html}'
        f'</div>'
    )
    submit = (
        f'<div class="submit-row">'
        f'<button type="button" class="submit-btn" '
        f'onclick="submitNumeric({qid})">Submit</button>'
        f'<span>Enter a number (≥3 significant figures).</span>'
        f'</div>'
    )
    inner = (
        f'{stem_html}{_reveal_block(qid)}'
        f'{zone}{submit}'
        f'{_explanation_html(q)}'
    )
    return _wrap_card(qid, q, inner, ["question-card"], {
        "data-lo": _fmt_num(lo),
        "data-hi": _fmt_num(hi),
        "data-target": target_str,
    })


def _build_dropdown(q):
    qid = q["id"]
    stem = q["stem"]
    blanks = q.get("blanks", [])
    for b in blanks:
        bid = b["id"]
        opts = "".join(f'<option value="{o}">{o}</option>' for o in b["options"])
        select = (
            f'<select data-blank="{bid}" data-answer="{b["answer"]}" '
            f'onchange="checkDropdownReady({qid})">'
            f'<option value="" selected disabled>—</option>{opts}'
            f'</select>'
        )
        stem = stem.replace("{{" + bid + "}}", select)
    stem_html = f'<div class="question-stem dropdown-stem">{stem}</div>'
    submit = (
        f'<div class="submit-row">'
        f'<button type="button" class="submit-btn" disabled '
        f'onclick="submitDropdown({qid})">Submit</button>'
        f'<span>Fill every menu, then submit.</span>'
        f'</div>'
    )
    # Dropdown puts its menus directly in the (revealed) stem-style answer zone.
    inner = (
        f'{_reveal_block(qid)}'
        f'<div class="answer-zone">{stem_html}{submit}</div>'
        f'{_explanation_html(q)}'
    )
    return _wrap_card(qid, q, inner, ["question-card"], {})


_BUILDERS = {
    "tf": _build_tf,
    "mcq": _build_mcq,
    "numeric": _build_numeric,
    "dropdown": _build_dropdown,
    "checkbox": _build_checkbox,
}


def _build_item(q):
    t = q.get("type", "")
    builder = _BUILDERS.get(t)
    if builder is None:
        raise ValueError(f"Q{q.get('id')}: unknown item type {t!r}")
    return builder(q)


def _build_chain(chain):
    title = chain.get("scenario", "")
    setup = chain.get("setup", "")
    title_html = f'<div class="chain-title">{title}</div>' if title else ""
    inner = "".join(_build_item(q) for q in chain["items"])
    note = chain.get("carry_note", "")
    note_html = f'<div class="chain-note">{note}</div>' if note else ""
    return (
        f'<div class="chain-block">'
        f'<span class="chain-label">Scenario</span>'
        f'{title_html}'
        f'<div class="chain-setup">{setup}</div>'
        f'{inner}{note_html}'
        f'</div>'
    )


def _build_part(part):
    label = part.get("part", "")
    name = part.get("name", "")
    blurb = part.get("blurb", "")
    items = part.get("items", [])
    n = len(list(_flatten(items)))
    header = (
        f'<div class="part-header">'
        f'<span class="part-name">Part {label}{" — " + name if name else ""}</span>'
        f'<span class="part-meta">{n} question{"s" if n != 1 else ""}</span>'
        f'</div>'
    )
    blurb_html = f'<div class="part-blurb">{blurb}</div>' if blurb else ""
    blocks = []
    for it in items:
        if it.get("type") == "chain":
            blocks.append(_build_chain(it))
        else:
            blocks.append(_build_item(it))
    return header + blurb_html + "\n".join(blocks)


# ── Flatten helpers ──────────────────────────────────────────────────────
def _flatten(items):
    """Yield each leaf item (chain-aware) from a part's item list."""
    for it in items:
        if it.get("type") == "chain":
            yield from it["items"]
        else:
            yield it


def _all_items(body):
    for part in body:
        yield from _flatten(part.get("items", []))


# ── No-tells layer: kill answer-key "tells" (Haladyna-Downing item-writing) ─
# Statistical tells (position, length, T/F ratio, determiner) are handled here
# MECHANICALLY: neither a human nor an LLM can reliably self-randomize, so the
# position fix is a deterministic shuffle, and the rest are build-time warnings.

_TAG_RE = re.compile(r"<[^>]+>")
_MATH_RE = re.compile(r"\$\$?.*?\$\$?", re.S)
_ENT_RE = re.compile(r"&[a-zA-Z]+;|&#\d+;")
_NUM_RE = re.compile(r"-?\d+\.?\d*")
_HARD_DET = {"always", "never", "none", "only", "must", "impossible",
             "cannot", "every", "any"}
_SOFT_DET = {"sometimes", "usually", "often", "can", "may", "generally",
             "most", "some", "might", "could"}
_BANNED_OPT = ("all of the above", "none of the above", "all of these",
               "none of these", "both a and", "a and b", "b and c", "a & b")


def _visible(s):
    """Visible characters of a stem/option: strip LaTeX math, tags, entities."""
    s = _MATH_RE.sub(" ", s or "")
    s = _TAG_RE.sub(" ", s)
    s = _ENT_RE.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def _vlen(s):
    return len(_visible(s))


def _parse_num(s):
    m = _NUM_RE.search(_visible(str(s)).replace(",", ""))
    return float(m.group()) if m else None


def _numeric_choices(choices):
    vals = [_parse_num(c.get("text", "")) for c in choices]
    return len(vals) >= 2 and all(v is not None for v in vals)


def canonicalize_choices(flat, rng):
    """Remove position bias before render. Non-numeric mcq/checkbox options are
    shuffled to a uniform-random position (then re-lettered A.. and the key
    remapped); numeric-option mcqs are sorted ascending (out-of-order numbers
    would themselves be a tell). Items marked "ordered": true are left as-is
    (e.g. increases/decreases/constant comparative-statics menus)."""
    for q in flat:
        t = q.get("type")
        if t not in ("mcq", "checkbox") or q.get("ordered"):
            continue
        choices = q.get("choices", [])
        if len(choices) < 3:
            continue
        letters = [c.get("letter") for c in choices]
        if len(set(letters)) != len(letters):
            continue  # duplicate option letters: remapping would corrupt the key
        if t == "checkbox" and not isinstance(q.get("correct"), list):
            continue  # malformed checkbox key (not a list): leave it for the smoke-check
        if t == "mcq" and _numeric_choices(choices):
            order = sorted(choices, key=lambda c: _parse_num(c["text"]))
        else:
            order = choices[:]
            rng.shuffle(order)
        remap = {}
        for new_letter, c in zip((chr(ord("A") + i) for i in range(len(order))), order):
            remap[c["letter"]] = new_letter
            c["letter"] = new_letter
        q["choices"] = order
        if t == "checkbox":
            q["correct"] = sorted(remap.get(L, L) for L in q.get("correct", []))
        else:
            q["correct"] = remap.get(q.get("correct"), q.get("correct"))


def _check_position_balance(flat):
    # The shuffle above makes correct-answer position uniform-random by
    # construction, so this only catches an EGREGIOUS residual skew (a shuffle
    # bug, or a paper whose MCQs are nearly all `ordered`). A fair shuffle of a
    # normal paper never trips it — checking a fair draw against *perfect*
    # uniformity would just false-positive on the randomness itself.
    mcqs = [q for q in flat if q.get("type") == "mcq" and not q.get("ordered")
            and not _numeric_choices(q.get("choices", []))]
    n = len(mcqs)
    if n < 6:
        return []
    counts = Counter(q.get("correct") for q in mcqs)
    return [f"correct-answer position {pos} is keyed {c}/{n} times ({c / n:.0%}) — an "
            f"egregious skew; check the shuffle / mark fewer items 'ordered'"
            for pos, c in counts.items() if c / n > 0.6]


def _check_length_parity(q):
    if q.get("type") not in ("mcq", "checkbox") or len(q.get("choices", [])) < 3:
        return []
    correct = q["correct"] if isinstance(q.get("correct"), list) else [q.get("correct")]
    lens = {c["letter"]: _vlen(c.get("text", "")) for c in q["choices"]}
    distr = [v for L, v in lens.items() if L not in correct]
    out = []
    if distr:
        mean_d = sum(distr) / len(distr)
        for L in correct:
            # Ratio AND an absolute gap, so a 3-char "Separating" vs "Hybrid"
            # doesn't trip; a genuinely padded correct option does.
            if mean_d and lens.get(L, 0) > 1.3 * mean_d and lens[L] - mean_d >= 12:
                out.append(f"Q{q['id']}: correct option {L} is {lens[L] / mean_d:.0%} of "
                           f"mean distractor length — the longest-answer tell")
    longest = max(lens, key=lambda L: lens[L])
    short = min(lens.values()) or 1
    if longest in correct and lens[longest] > 2.0 * short:
        out.append(f"Q{q['id']}: the correct option is also the longest (>2x shortest) — "
                   f"equalize option lengths so length carries no signal")
    return out


def _check_tf_balance(flat):
    tfs = [q for q in flat if q.get("type") == "tf"]
    n = len(tfs)
    if n < 4:
        return []
    n_true = sum(1 for q in tfs if str(q.get("answer", "")).strip().lower() == "true")
    share = n_true / n
    if 0.35 <= share <= 0.60:
        return []
    return [f"True/False key is {n_true}/{n} True ({share:.0%}); target ~40-55% True "
            f"(a slight-False lean is fine, all-False is itself a tell — a student who "
            f"always guesses the majority value would score {max(share, 1 - share):.0%})"]


def _check_determiner_balance(flat):
    rows = []
    for q in (x for x in flat if x.get("type") == "tf"):
        toks = set(re.findall(r"[a-z]+",
                              _visible(q.get("statement") or q.get("stem", "")).lower()))
        rows.append((bool(toks & _HARD_DET), bool(toks & _SOFT_DET),
                     str(q.get("answer", "")).strip().lower() == "true"))
    out = []
    hard = [r for r in rows if r[0]]
    if len(hard) >= 3 and sum(r[2] for r in hard) / len(hard) <= 0.15:
        out.append(f"{len(hard)} T/F statements use an absolute determiner "
                   f"(always/never/only/any) and almost all are False — the specific-"
                   f"determiner tell; make at least one absolute-determiner statement TRUE")
    soft = [r for r in rows if r[1] and not r[0]]
    if len(soft) >= 3 and sum(r[2] for r in soft) / len(soft) >= 0.85:
        out.append(f"{len(soft)} T/F statements use a soft determiner (can/sometimes/may) "
                   f"and almost all are True — make some of them FALSE")
    return out


def _check_distractor_defense(q):
    if q.get("type") not in ("mcq", "checkbox"):
        return []
    correct = q["correct"] if isinstance(q.get("correct"), list) else [q.get("correct")]
    out = []
    for c in q.get("choices", []):
        if c.get("letter") in correct:
            continue
        d = _visible(c.get("defense", ""))
        if len(d) < 15:
            out.append(f"Q{q['id']} distractor {c.get('letter')}: defense "
                       f"{'missing' if not d else 'too vague'} — name the specific "
                       f"misconception a partial-understander holds")
    return out


def _check_banned_options(q):
    if q.get("type") not in ("mcq", "checkbox"):
        return []
    return [f"Q{q['id']} option {c.get('letter')}: "
            f"'{_visible(c.get('text', ''))[:40]}' is a banned all/none/compound-logic "
            f"option — replace with a substantive distractor"
            for c in q.get("choices", [])
            if any(b in _visible(c.get("text", "")).lower() for b in _BANNED_OPT)]


def _check_numeric_mcq(q):
    if (q.get("type") != "mcq" or not _numeric_choices(q.get("choices", []))
            or len(q["choices"]) < 3):
        return []
    pairs = [(c["letter"], _parse_num(c["text"])) for c in q["choices"]]
    cval = dict(pairs).get(q.get("correct"))
    vals = sorted(pairs, key=lambda t: t[1])
    out = []
    if len(vals) % 2 == 1 and vals[len(vals) // 2][0] == q.get("correct"):
        out.append(f"Q{q['id']}: the correct value is the median option — 'pick the middle "
                   f"number' beats chance; let a plausible-error distractor overshoot it")

    def _round(x):
        return (float(x).is_integer(), x % 10 == 0, x % 5 == 0)

    others = [v for L, v in pairs if L != q.get("correct")]
    if cval is not None and others and _round(cval) > max(_round(v) for v in others):
        out.append(f"Q{q['id']}: the correct value {cval:g} is the roundest option — "
                   f"roundness signals the key; round a distractor instead")
    return out


def _check_checkbox_structure(q):
    if q.get("type") != "checkbox":
        return []
    correct = set(q.get("correct", []))
    allopts = {c.get("letter") for c in q.get("choices", [])}
    out = []
    if allopts and correct == allopts:
        out.append(f"Q{q['id']}: every option is correct — 'select all' is the trivial "
                   f"answer; add a strong wrong option")
    if not correct:
        out.append(f"Q{q['id']}: no correct option — 'select none' is the trivial answer")
    if len(q.get("choices", [])) < 4:
        out.append(f"Q{q['id']}: <4 options makes the correct subset guessable")
    return out


# ── Main build ───────────────────────────────────────────────────────────
def build(input_path, output_path):
    tpl_dir = os.path.join(os.path.dirname(__file__), "templates")
    with open(os.path.join(tpl_dir, "exam.html"), "r", encoding="utf-8") as f:
        tpl = f.read()
    with open(input_path, "r", encoding="utf-8-sig") as f:
        data = json.load(f)

    body = data.get("body", [])
    flat = list(_all_items(body))
    # Kill correct-answer position bias MECHANICALLY before rendering. Seeded
    # from the payload so a given exam shuffles identically on every rebuild.
    seed = int(hashlib.md5(
        (data.get("title", "") + str(len(flat))).encode("utf-8")).hexdigest(), 16
    ) & 0xFFFFFFFF
    canonicalize_choices(flat, random.Random(seed))
    count = len(flat)
    max_points = round(sum(q.get("points", 1) for q in flat), 2)
    # Keep an int if it is whole, for clean display.
    if max_points == int(max_points):
        max_points = int(max_points)

    exam_info_html = _build_exam_info(data.get("exam_info"), count, max_points)
    aids_html = _build_aids(data.get("aids", []))
    body_html = "\n".join(_build_part(p) for p in body)

    exam_file = os.path.splitext(os.path.basename(output_path))[0]

    html = (tpl
            .replace("{{TITLE}}", data.get("title", "Exam Simulation"))
            .replace("{{META}}", data.get("meta", ""))
            .replace("{{EXAM_INFO}}", exam_info_html)
            .replace("{{AIDS_STRIP}}", aids_html)
            .replace("{{QUESTION_COUNT}}", str(count))
            .replace("{{MAX_POINTS}}", str(max_points))
            .replace("{{EXAM_FILE}}", exam_file)
            .replace("{{BODY}}", body_html))

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    # ── Smoke checks ────────────────────────────────────────────────────
    warnings = []
    ids = [q["id"] for q in flat]
    if len(set(ids)) != len(ids):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        warnings.append(f"duplicate question ids: {dupes}")
    if count < 32:
        warnings.append(
            f"exam has {count} questions; the real final runs ~38-42 — "
            "check this is intentional (a declared focused drill may be fewer)"
        )
    n_chains = sum(
        1 for p in body for it in p.get("items", []) if it.get("type") == "chain"
    )
    if n_chains < 1:
        warnings.append(
            "no scenario chains found — the real Parts II-IV are named-agent "
            "chains; an exam with only standalone items is mis-shaped"
        )
    for q in flat:
        t = q.get("type", "")
        if t not in _BUILDERS:
            warnings.append(f"Q{q.get('id')}: unknown type {t!r}")
            continue
        if not (q.get("stem") or q.get("statement")):
            warnings.append(f"Q{q['id']}: empty stem")
        if not q.get("explanation"):
            warnings.append(f"Q{q['id']}: no explanation")
        if t == "checkbox" and not isinstance(q.get("correct"), list):
            warnings.append(f"Q{q['id']} is checkbox but 'correct' is not a list")
        if t == "numeric":
            lo, hi = _band(q)
            if lo >= hi:
                warnings.append(f"Q{q['id']} numeric band is empty/inverted [{lo},{hi}]")
        if t == "dropdown":
            for b in q.get("blanks", []):
                if ("{{" + b["id"] + "}}") not in q.get("stem", ""):
                    warnings.append(
                        f"Q{q['id']} dropdown blank '{b['id']}' has no "
                        f"{{{{{b['id']}}}}} placeholder in the stem"
                    )
                if b["answer"] not in b["options"]:
                    warnings.append(
                        f"Q{q['id']} dropdown blank '{b['id']}': answer "
                        f"'{b['answer']}' not among options"
                    )
        # No-tells per-item checks (length parity, distractor plausibility,
        # banned options, numeric-MCQ central/round, checkbox structure).
        warnings.extend(_check_length_parity(q))
        warnings.extend(_check_distractor_defense(q))
        warnings.extend(_check_banned_options(q))
        warnings.extend(_check_numeric_mcq(q))
        warnings.extend(_check_checkbox_structure(q))
    # No-tells exam-level checks (position uniformity is enforced by the shuffle
    # above; this is the residual backstop). Plus T/F balance, determiner balance,
    # checkbox frequency, and the numeric-heavy type mix.
    warnings.extend(_check_position_balance(flat))
    warnings.extend(_check_tf_balance(flat))
    warnings.extend(_check_determiner_balance(flat))
    n_checkbox = sum(1 for q in flat if q.get("type") == "checkbox")
    if n_checkbox > 2:
        warnings.append(
            f"{n_checkbox} checkbox items — the real exam uses select-all sparingly "
            "(≤2); convert some to MCQ"
        )
    numeric_share = (sum(1 for q in flat if q.get("type") == "numeric") / count) if count else 0
    if count >= 20 and numeric_share < 0.25:
        warnings.append(
            f"only {numeric_share:.0%} of items are numeric; the real final is ~40% "
            "numeric — add computational items"
        )
    info_total = (data.get("exam_info") or {}).get("total_points")
    if info_total is not None and abs(info_total - max_points) > 0.5:
        warnings.append(
            f"exam_info.total_points={info_total} but per-item points sum to {max_points}"
        )
    if warnings:
        print("WARNINGS:", file=sys.stderr)
        for w in warnings:
            print(f"  - {w}", file=sys.stderr)

    return output_path


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    print(f"Built: {build(sys.argv[1], sys.argv[2])}")
