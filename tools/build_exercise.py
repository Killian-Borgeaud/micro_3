#!/usr/bin/env python3
"""Build exercise HTML from JSON payload.

Usage: python build_exercise.py <input.json> <output.html>

Exercises are SINGLE-BLOCK: one self-contained problem each, NO sub-parts
(no a/b/c/d, no anchor/variation/reflection/counterfactual scaffolding). Five
per set. See .claude/skills/exercise/SKILL.md for the design rules.

Top-level payload:
  {
    "title": "...",
    "meta": "...",
    "coverage": {
      "module_scope": "module 3 (risk attitudes)",
      "exhaustive_mutually_exclusive": true,
      "topics_covered": [
        {"exercise_id": 1, "topics": ["topic A", "topic B"]},
        ...
      ],
      "topics_excluded": ["topic intentionally not covered + why"]
    },
    "exercises": [ <exercise>, ... ]
  }

An <exercise> is:
  {
    "id": 1,
    "title": "<short descriptive title>",
    "kind": "compute" | "derive" | "drill",   # for the badge + hint floor
    "worked": false,            # true => fully-worked anchor (guidance-fading)
    "scope": "Module 3 §2 (certainty equivalent, risk premium)",
    "prompt": "<html>",         # ONE self-contained problem, no sub-parts
    "hints": ["...", "..."],    # progressive; mandatory on every exercise
    "figure": {...},            # optional, build_figure spec; rendered after prompt
    "solution": "<html>"        # full worked solution, every algebraic step, boxed answer
  }

The builder renders one card per exercise: a kind badge, an optional "fully
worked" flag, the prompt, an optional figure, progressive hints, and a
collapsible solution. Hints reveal one at a time; the solution is hidden by
default.
"""
import json
import os
import sys

# Reuse figure runtime from build_figure (graphs in exercises are static —
# we strip sliders just like quiz graphs).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_figure import build_snippet, RUNTIME_CSS, RUNTIME_JS  # noqa: E402

PLOTLY_CDN = '<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>'

# Hint-count floor per kind (matches the [exercise_style] calibration:
# compute 1-3, derive 3-4 minimum, drill 1-2).
HINT_FLOOR = {"compute": 1, "derive": 3, "drill": 1}

KIND_LABEL = {
    "compute": "Connection-forcing compute",
    "derive": "Derive",
    "drill": "Drill",
}


def _build_hints_block(hints):
    """Render the hint area: hidden hint divs + a single progressive button.
    Button hides itself once all hints are shown."""
    if not hints:
        return ""
    total = len(hints)
    hint_divs = []
    for i, h in enumerate(hints, start=1):
        hint_divs.append(
            f'<div class="hint" data-idx="{i}"><strong>Hint {i}.</strong> {h}</div>'
        )
    return (
        '<div class="hints-area">'
        + "".join(hint_divs)
        + f'<button type="button" class="hint-btn" onclick="nextHint(this)">'
        f'Hint 1 / {total}</button>'
        + '</div>'
    )


def _build_exercise(ex):
    eid = ex["id"]
    title = ex.get("title", f"Exercise {eid}")
    kind = (ex.get("kind") or "").strip().lower()
    worked = bool(ex.get("worked"))
    scope = ex.get("scope", "")
    prompt = ex.get("prompt", "")
    hints = ex.get("hints", []) or []
    solution = ex.get("solution", "")
    fig_spec = ex.get("figure")

    # Build the figure snippet (if any); sliders stripped (static figure).
    figure_html = ""
    if fig_spec:
        spec = dict(fig_spec)
        spec.pop("sliders", None)
        spec.setdefault("id", f"fig-ex{eid}")
        figure_html = build_snippet(spec)

    hints_block = _build_hints_block(hints)

    scope_html = (
        f'<div class="exercise-scope"><strong>Scope:</strong> {scope}</div>'
        if scope else ''
    )

    # Tags row: kind badge + optional "fully worked" flag.
    tags = []
    if kind in KIND_LABEL:
        tags.append(f'<span class="kind-badge kind-{kind}">{KIND_LABEL[kind]}</span>')
    if worked:
        tags.append('<span class="worked-flag">Fully worked example</span>')
    tags_html = (
        f'<div class="exercise-tags">{"".join(tags)}</div>' if tags else ''
    )

    return (
        f'<div class="exercise" id="ex-{eid}">'
        f'<div class="exercise-header">'
        f'<span class="exercise-number">Exercise {eid}</span>'
        f'<span class="exercise-title">{title}</span>'
        f'</div>'
        f'{tags_html}'
        f'{scope_html}'
        f'<div class="exercise-prompt">{prompt}</div>'
        f'{figure_html}'
        f'{hints_block}'
        f'<div class="solution-toggle-row">'
        f'<button type="button" class="solution-btn" onclick="toggleSolution(this)">Show solution</button>'
        f'<span class="solution-hint-text">Solve on paper first.</span>'
        f'</div>'
        f'<div class="solution">{solution}</div>'
        f'</div>'
    )


def _build_coverage(coverage):
    if not coverage:
        return ""
    module_scope = coverage.get("module_scope", "")
    em = coverage.get("exhaustive_mutually_exclusive")
    topics_covered = coverage.get("topics_covered", [])
    topics_excluded = coverage.get("topics_excluded", [])

    scope_line = ""
    if module_scope or em is not None:
        em_text = "exhaustive · mutually exclusive" if em else ""
        scope_line = (
            f'<div class="coverage-scope">'
            f'<strong>Scope:</strong> {module_scope}'
            f'{" — " + em_text if em_text else ""}'
            f'</div>'
        )

    items = []
    for entry in topics_covered:
        ex_id = entry.get("exercise_id", "")
        topics = entry.get("topics", [])
        topics_text = " · ".join(topics) if topics else ""
        items.append(
            f'<li><span class="cov-num">Ex {ex_id}</span>'
            f'<span>{topics_text}</span></li>'
        )
    covered_html = (
        f'<ul class="coverage-list">{"".join(items)}</ul>' if items else ""
    )

    excluded_html = ""
    if topics_excluded:
        excluded_text = "; ".join(topics_excluded)
        excluded_html = (
            f'<div class="coverage-excluded">'
            f'<strong>Out of set</strong> (handled elsewhere or out of scope): {excluded_text}'
            f'</div>'
        )

    return (
        f'<div class="coverage">'
        f'<span class="coverage-label">Coverage</span>'
        f'{scope_line}'
        f'{covered_html}'
        f'{excluded_html}'
        f'</div>'
    )


def _has_any_figure(exercises):
    return any(ex.get("figure") for ex in exercises)


def build(input_path, output_path):
    tpl_dir = os.path.join(os.path.dirname(__file__), "templates")
    with open(os.path.join(tpl_dir, "exercise.html"), "r", encoding="utf-8") as f:
        tpl = f.read()
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    exercises = data.get("exercises", [])
    coverage_html = _build_coverage(data.get("coverage", {}))
    exercises_html = "\n".join(_build_exercise(ex) for ex in exercises)

    has_fig = _has_any_figure(exercises)
    plotly_script = PLOTLY_CDN if has_fig else ""
    figure_css = RUNTIME_CSS if has_fig else ""
    figure_js = f"<script>{RUNTIME_JS}</script>" if has_fig else ""

    html = (tpl
            .replace("{{TITLE}}", data.get("title", "Exercises"))
            .replace("{{META}}", data.get("meta", ""))
            .replace("{{COVERAGE}}", coverage_html)
            .replace("{{EXERCISES}}", exercises_html)
            .replace("{{PLOTLY_SCRIPT}}", plotly_script)
            .replace("{{FIGURE_CSS}}", figure_css)
            .replace("{{FIGURE_JS}}", figure_js))

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    # ── Smoke checks ────────────────────────────────────────────────────
    warnings = []
    ids = [ex["id"] for ex in exercises]
    if len(set(ids)) != len(ids):
        dupes = [i for i in ids if ids.count(i) > 1]
        warnings.append(f"duplicate exercise ids: {sorted(set(dupes))}")
    if len(exercises) != 5:
        warnings.append(
            f"exercise set has {len(exercises)} exercises (expected 5 per the skill spec)"
        )
    for ex in exercises:
        eid = ex.get("id")
        if not ex.get("prompt"):
            warnings.append(f"Ex {eid}: empty prompt")
        if not ex.get("solution"):
            warnings.append(f"Ex {eid}: empty solution")
        kind = (ex.get("kind") or "").strip().lower()
        if kind not in KIND_LABEL:
            warnings.append(
                f"Ex {eid}: kind '{ex.get('kind')}' not one of {sorted(KIND_LABEL)}"
            )
        # Hints are mandatory on every exercise; derive needs >= 3.
        n_hints = len(ex.get("hints", []) or [])
        floor = HINT_FLOOR.get(kind, 1)
        if n_hints < floor:
            warnings.append(
                f"Ex {eid}: {n_hints} hint(s) but kind '{kind}' requires >= {floor}"
            )
        # Single-block guard: catch sub-part scaffolding leaking back in.
        if isinstance(ex.get("sub_moves"), list):
            warnings.append(
                f"Ex {eid}: has a 'sub_moves' array — exercises are single-block now; "
                f"merge into one 'prompt' (no a/b/c/d sub-parts)"
            )
    # At most one fully-worked anchor at the top of the set is the norm; flag if
    # the whole set is worked (defeats the guidance-fading progression).
    n_worked = sum(1 for ex in exercises if ex.get("worked"))
    if exercises and n_worked == len(exercises):
        warnings.append(
            "every exercise is marked worked=true — guidance should FADE across the "
            "set (worked anchor first, then progressively unaided)"
        )
    cov = data.get("coverage", {})
    covered_ids = {entry.get("exercise_id") for entry in cov.get("topics_covered", [])}
    if cov and covered_ids != set(ids):
        warnings.append(
            f"coverage.topics_covered ids {sorted(covered_ids)} != exercise ids {sorted(ids)}"
        )
    if has_fig:
        runtime_pos = html.find("window.MacroFigures = window.MacroFigures")
        first_call_pos = html.find("window.MacroFigures.renderFigure")
        if runtime_pos == -1:
            warnings.append("figures present but FIGURE_JS runtime missing")
        elif first_call_pos != -1 and runtime_pos > first_call_pos:
            warnings.append("script ordering bug: runtime after first renderFigure call")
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
