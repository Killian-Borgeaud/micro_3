# Interactive Figure Spec Format

Specs are JSON files in `tools/figures/library/` (reusable) or inline in a lecture payload's `interactive_figures` array. `tools/build_figure.py` renders them to plotly HTML snippets. `tools/build_lecture.py` embeds those snippets where a `<div data-figure='ID'></div>` placeholder appears.

Examples below are decision-theory figures (concave utility / certainty equivalent, CDF dominance, insurance wealth diagram, belief updating) — the figure *mechanics* are subject-agnostic.

## Contents
- Top-level spec fields
- Panels (single or linked side-by-side)
- Curve types (expr, time_series, piecewise)
- Marker types (9 kinds)
- Sliders
- Style conventions
- Common patterns / mistakes

---

## Top-level fields

```jsonc
{
  "id": "fig-certainty-equivalent",         // kebab-case, "fig-" prefix
  "title": "Figure. Title",                 // shown above plot
  "caption": "What to NOTICE.",             // shown below plot, in callout
  "params": {"gamma": 0.5, "p": 0.5},       // initial parameter values
  "sliders": [...],                          // parameters made interactive
  "panels": [...]                            // 1 or 2 panels
}
```

Either `panels` (preferred) or the legacy single-panel fields (`curves`, `markers`, `x_range`, `x_label`, `y_label`, `n_points`) at the top level. Always prefer `panels`.

---

## Panels

```jsonc
"panels": [
  {
    "id": "panel-1",                        // optional, kebab-case
    "title": "Optional small title above panel",
    "x_range": [0.1, 100],                  // required for `expr` and `piecewise` curves
    "n_points": 200,                        // default 200
    "x_label": "wealth, w",
    "y_label": "utility, u(w)",
    "curves": [...],
    "markers": [...]
  }
]
```

**Linked panels** (side-by-side): put two panel objects in `panels`. They share sliders and re-render together on any slider change. Use only when the two views genuinely complement each other (utility curve + wealth diagram; prior + posterior; before + after). Don't pad with a second panel for symmetry.

---

## Curve types

The x-axis variable is always called `k` inside expressions (regardless of what it conceptually represents — here it may stand for wealth `w`, a belief `π`, or `t` in a time series).

### `expr` — continuous function

```jsonc
{
  "type": "expr",
  "name": "u(w) = w^γ",                      // legend label
  "expr": "Math.pow(k, gamma)",              // JS expression in `k` and params
  "color": "#2563eb",
  "width": 3,                                // optional, default 2
  "dash": "solid"                            // "solid" | "dash" | "dot"
}
```

The expression has access to `k` (the x-axis value) and all params by name. Uses JavaScript syntax (`Math.pow`, `Math.exp`, `Math.log`, `Math.sqrt`, etc.). A second `expr` curve like `"p * gamma_low + (1 - p) * gamma_high"` (a chord) gives the expected utility line whose crossing with `u` locates the certainty equivalent.

### `time_series` — discrete iteration

```jsonc
{
  "type": "time_series",
  "name": "posterior π_t",
  "initial": "pi0",                          // scalar expr in params (no `k`)
  "recursion": "(q * k) / (q * k + (1 - q) * (1 - k))",
  "t_range": [0, 20],                        // [t_start, t_end], step 1
  "color": "#2563eb",
  "width": 3
}
```

The recursion expression: given current `k` (the current belief), returns the next value — here one Bayesian update after observing the favourable signal, accuracy `q`. Initial value is computed once from params (`k` is not available in `initial`).

`x_range` on the panel is ignored for time_series — t_range governs the x-axis.

### `piecewise` — different expr per x-range

A CDF (for FOSD/SOSD) is the natural piecewise figure:

```jsonc
{
  "type": "piecewise",
  "name": "F(x)",
  "pieces": [
    {"when": "k < 10", "expr": "0"},
    {"when": "k < 50", "expr": "0.5"},
    {"expr": "1"}                            // final piece, no `when`, is the fallthrough
  ],
  "color": "#dc2626"
}
```

---

## Marker types

All markers can have `label` (string shown in legend/annotation) and `color` (hex).

### `intersection` — where two curves cross

```jsonc
{"type": "intersection", "label": "CE", "curves": [0, 1], "guide": "vertical"}
```
- `curves`: indices into the panel's `curves` array.
- `guide`: `"vertical"`, `"horizontal"`, `"both"`, or omit for no guide line.
- Numerically finds the first sign-change of `curves[0] - curves[1]`. (Utility curve vs the expected-utility chord → the certainty equivalent.)

### `maximum` / `minimum` — extremum of a curve

```jsonc
{"type": "maximum", "label": "optimal precision", "curve": 0, "guide": "vertical"}
```
- `curve`: single index. Searches the curve's sampled points. (E.g. value of information vs signal precision, or expected payoff vs deductible.)

### `vertical_line` / `horizontal_line` — at a value

```jsonc
{"type": "vertical_line", "label": "loss L", "at": "20", "dash": "dash"}
{"type": "horizontal_line", "label": "E[w]", "at": "p * w1 + (1 - p) * w2"}
```
- `at`: scalar expression in params (no `k`). Number or string both OK.

### `tangent_line` — line tangent to a curve at a point

```jsonc
{"type": "tangent_line", "label": "u'(w) at w0", "curve": 0, "at": "w0", "color": "#16a34a"}
```
- Numerically slope at the point. Drawn across panel x_range.
- Useful for marginal-utility / first-order-condition diagrams.

### `asymptote` — horizontal line at the curve's limit value

```jsonc
{"type": "asymptote", "label": "→ 1", "curve": 0}
```
- Evaluates curve at `k = 1e9`. (E.g. a CDF approaching 1.)

### `area` — shaded region between two curves

```jsonc
{"type": "area", "label": "risk premium", "curves": [0, 1], "color": "rgba(37,99,235,0.15)"}
```
- Spans the panel's x_range.

### `label_point` — annotated dot at a specific (x, y)

```jsonc
{"type": "label_point", "label": "no-insurance point", "x": "w1", "y": "w2"}
```
- `x`, `y`: scalar expressions in params.

---

## Sliders

```jsonc
"sliders": [
  {
    "param": "p",                            // must exist in `params`
    "min": 0.05, "max": 0.95, "step": 0.01,
    "label": "loss probability p",
    "decimals": 2                            // for value display
  }
]
```

Sliders mutate the params object and trigger a full re-render of all panels. A "Reset to defaults" button is always rendered when sliders are present.

---

## Style conventions

- **Palette:** `#2563eb` blue (primary curve), `#dc2626` red (counter / break-even), `#16a34a` green (third / 45°-style), `#666` (axes/guides), `#111` (points), `#94a3b8` (asymptotes).
- **Widths:** `3` for important curves, `2` for secondary, `1` for guides.
- **Dashes:** `solid` (default), `dash` (45° certainty line, asymptotes), `dot` (tangents).
- **Captions** explain what to NOTICE, not just label axes ("Drag p and watch the optimal deductible move" beats "wealth diagram").

---

## Common patterns

| Pattern | When | How |
|---|---|---|
| Curve-and-chord intersection | Certainty equivalent: utility vs its expected-utility chord | 1 panel, 2 `expr` curves, 1 `intersection` marker (with the gap shaded as `area` = risk premium) |
| Comparative statics (shift) | Show what changes when a param moves | 1 panel, 2 curves, slider on the shifting param — the curve moves and the marker re-finds itself |
| Linked geometric views | Utility curve + insurance wealth diagram | 2 panels, shared sliders |
| Convergence of a belief | Sequential Bayesian updating | 1 panel, 1 `time_series` curve, 1 `horizontal_line` at the true state |
| Hill-shaped optimum | Value of information vs precision; payoff vs deductible | 1 panel, 1 `expr` curve, 1 `maximum` marker with guide |
| Dominance comparison | FOSD/SOSD: two CDFs | 2 `piecewise` curves on one panel (or 2 panels for before/after) |

## Common mistakes

- Using `k` as the x-axis but writing the conceptual name (`w`, `p`, `π`) in the expression — the runtime only knows `k` as the axis variable and everything else as a param. Always write `k` for the x-axis even if it represents wealth or a probability.
- Putting JS bigger than a one-liner inside an `expr` — split into multiple curves or use a piecewise.
- Forgetting `Math.` prefix on `pow`, `log`, `exp`, `sqrt` — JS requires it.
- Slider `step` too small for a long range (e.g. 100 steps across [0, 1]) → laggy re-renders. Aim for ~50 discrete positions.
- Two panels that show essentially the same thing — defeats the purpose of linked panels.
