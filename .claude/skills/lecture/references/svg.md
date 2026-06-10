# SVG Templates — Schematic Lecture Figures (Kind 1)

Reusable inline SVG patterns for **Kind 1 (schematic)** figures in this
decision-theory / information-economics course. Copy a template and adapt
labels/boxes.

**These are Kind 1 ONLY** — boxes, arrows, labels, conceptual splits. ZERO numeric
axes, ZERO curves, ZERO computed points. Anything with a utility curve $u(x)$, a CDF,
an iso-EU line, a wealth-diagram indifference curve, a belief path, or a marked
intersection is **Kind 2** (interactive plotly) — see `<figure_protocol>` and
`<interactive_figure_spec>` in `SKILL.md`. If you reach for an x-axis with tick marks,
stop: that figure does not belong in this file.

All templates assume:
- `viewBox='0 0 480 220'` for chains; `'0 0 400 260'` for splits/grids
- Single-quoted attributes (JSON-safe)
- Palette: `#2563eb` blue, `#dc2626` red, `#16a34a` green, `#333` lines, `#666` muted,
  `#111` text. Box fills: light tints `#dbeafe` (blue), `#fee2e2` (red), `#dcfce7` (green).
- Wrap in `<div class='figure' id='fig-...'>` + `<figcaption><strong>Figure N.</strong> …`

---

## Template 1: Sender → signal → receiver chain (signalling / persuasion / information design)

Useful for: the structure of a signalling or information-design problem — who holds the
information, what message travels, who acts. No numbers, just the pipeline.

```html
<svg viewBox='0 0 480 200' xmlns='http://www.w3.org/2000/svg' font-family='sans-serif' font-size='13'>
  <defs><marker id='ar' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='#333'/></marker></defs>
  <rect x='20' y='75' width='120' height='55' rx='8' fill='#dbeafe' stroke='#2563eb' stroke-width='1.5'/>
  <text x='80' y='98' text-anchor='middle'>Sender</text>
  <text x='80' y='116' text-anchor='middle' font-size='11' fill='#666'>knows type / state</text>
  <rect x='185' y='75' width='110' height='55' rx='8' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <text x='240' y='98' text-anchor='middle'>Signal s</text>
  <text x='240' y='116' text-anchor='middle' font-size='11' fill='#666'>costly message</text>
  <rect x='340' y='75' width='120' height='55' rx='8' fill='#dcfce7' stroke='#16a34a' stroke-width='1.5'/>
  <text x='400' y='98' text-anchor='middle'>Receiver</text>
  <text x='400' y='116' text-anchor='middle' font-size='11' fill='#666'>updates, then acts</text>
  <line x1='140' y1='102' x2='183' y2='102' stroke='#333' stroke-width='1.5' marker-end='url(#ar)'/>
  <line x1='295' y1='102' x2='338' y2='102' stroke='#333' stroke-width='1.5' marker-end='url(#ar)'/>
  <text x='162' y='92' text-anchor='middle' font-size='11' fill='#666'>emits</text>
  <text x='317' y='92' text-anchor='middle' font-size='11' fill='#666'>observes</text>
</svg>
```

Swap the box labels for the specific model: "Worker (ability)" → "Education" → "Firm (wage)";
or "Monopolist (quality)" → "Warranty" → "Consumer (willingness to pay)".

---

## Template 2: Conceptual split — adverse selection vs moral hazard (timing of the hidden thing)

Useful for: the two-way contrast the exam labels constantly. The discriminating idea is
*when* the hidden element is fixed relative to the contract — hidden type (before) vs
hidden action (after). Pure labels, no numbers.

```html
<svg viewBox='0 0 400 260' xmlns='http://www.w3.org/2000/svg' font-family='sans-serif' font-size='12'>
  <rect x='20' y='30' width='170' height='200' rx='8' fill='#dbeafe' stroke='#2563eb' stroke-width='1.5'/>
  <rect x='210' y='30' width='170' height='200' rx='8' fill='#fee2e2' stroke='#dc2626' stroke-width='1.5'/>
  <text x='105' y='55' text-anchor='middle' font-size='13' font-weight='bold'>Adverse selection</text>
  <text x='295' y='55' text-anchor='middle' font-size='13' font-weight='bold'>Moral hazard</text>
  <text x='105' y='90' text-anchor='middle' font-size='11'>hidden TYPE</text>
  <text x='295' y='90' text-anchor='middle' font-size='11'>hidden ACTION</text>
  <text x='105' y='130' text-anchor='middle' font-size='11'>fixed BEFORE contract</text>
  <text x='295' y='130' text-anchor='middle' font-size='11'>chosen AFTER contract</text>
  <text x='105' y='170' text-anchor='middle' font-size='11'>response: screening /</text>
  <text x='105' y='186' text-anchor='middle' font-size='11'>signalling</text>
  <text x='295' y='170' text-anchor='middle' font-size='11'>response: incentives /</text>
  <text x='295' y='186' text-anchor='middle' font-size='11'>monitoring</text>
  <text x='105' y='216' text-anchor='middle' font-size='10' fill='#666'>"lemons", insurance pools</text>
  <text x='295' y='216' text-anchor='middle' font-size='10' fill='#666'>effort, deposit / rental care</text>
</svg>
```

Same two-column pattern works for any binary contrast (pooling vs separating; FOSD vs SOSD
as "everyone agrees" vs "only the risk-averse agree" — but if you ever add a CDF picture to
illustrate, that picture is Kind 2, separate figure).

---

## Template 3: Bayes pipeline — prior → likelihood → posterior

Useful for: the *structure* of belief updating as a pipeline of objects, before you plug
in any numbers. (The numeric posterior-vs-prior plot is Kind 2 — this is just the boxes.)

```html
<svg viewBox='0 0 480 200' xmlns='http://www.w3.org/2000/svg' font-family='sans-serif' font-size='13'>
  <defs><marker id='ar2' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='#333'/></marker></defs>
  <rect x='15' y='80' width='115' height='50' rx='8' fill='#dbeafe' stroke='#2563eb' stroke-width='1.5'/>
  <text x='72' y='100' text-anchor='middle'>Prior</text>
  <text x='72' y='118' text-anchor='middle' font-size='11' fill='#666'>P(θ)</text>
  <rect x='180' y='80' width='130' height='50' rx='8' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <text x='245' y='100' text-anchor='middle'>Likelihood</text>
  <text x='245' y='118' text-anchor='middle' font-size='11' fill='#666'>P(s | θ) — signal</text>
  <rect x='355' y='80' width='115' height='50' rx='8' fill='#dcfce7' stroke='#16a34a' stroke-width='1.5'/>
  <text x='412' y='100' text-anchor='middle'>Posterior</text>
  <text x='412' y='118' text-anchor='middle' font-size='11' fill='#666'>P(θ | s)</text>
  <line x1='130' y1='105' x2='178' y2='105' stroke='#333' stroke-width='1.5' marker-end='url(#ar2)'/>
  <line x1='310' y1='105' x2='353' y2='105' stroke='#333' stroke-width='1.5' marker-end='url(#ar2)'/>
  <text x='245' y='160' text-anchor='middle' font-size='11' fill='#666'>normalize by P(s) = Σ P(s|θ)P(θ)</text>
</svg>
```

---

## Template 4: Three-regime comparison — risk-averse / neutral / loving

Useful for: the risk-attitude trichotomy as labelled boxes (the *curves* themselves belong
in a Kind 2 figure; this is the at-a-glance summary card).

```html
<svg viewBox='0 0 400 240' xmlns='http://www.w3.org/2000/svg' font-family='sans-serif' font-size='12'>
  <rect x='15'  y='40' width='115' height='180' rx='8' fill='#dcfce7' stroke='#16a34a' stroke-width='1.5'/>
  <rect x='142' y='40' width='115' height='180' rx='8' fill='#fff'    stroke='#333'    stroke-width='1.5'/>
  <rect x='269' y='40' width='115' height='180' rx='8' fill='#fee2e2' stroke='#dc2626' stroke-width='1.5'/>
  <text x='72'  y='62' text-anchor='middle' font-weight='bold'>Risk-averse</text>
  <text x='199' y='62' text-anchor='middle' font-weight='bold'>Risk-neutral</text>
  <text x='326' y='62' text-anchor='middle' font-weight='bold'>Risk-loving</text>
  <text x='72'  y='95'  text-anchor='middle' font-size='11'>u concave</text>
  <text x='199' y='95'  text-anchor='middle' font-size='11'>u linear</text>
  <text x='326' y='95'  text-anchor='middle' font-size='11'>u convex</text>
  <text x='72'  y='125' text-anchor='middle' font-size='11'>u'' &lt; 0</text>
  <text x='199' y='125' text-anchor='middle' font-size='11'>u'' = 0</text>
  <text x='326' y='125' text-anchor='middle' font-size='11'>u'' &gt; 0</text>
  <text x='72'  y='155' text-anchor='middle' font-size='11'>CE &lt; E[x]</text>
  <text x='199' y='155' text-anchor='middle' font-size='11'>CE = E[x]</text>
  <text x='326' y='155' text-anchor='middle' font-size='11'>CE &gt; E[x]</text>
  <text x='72'  y='185' text-anchor='middle' font-size='11'>ρ &gt; 0</text>
  <text x='199' y='185' text-anchor='middle' font-size='11'>ρ = 0</text>
  <text x='326' y='185' text-anchor='middle' font-size='11'>ρ &lt; 0</text>
  <text x='72'  y='208' text-anchor='middle' font-size='10' fill='#666'>R_A &gt; 0</text>
  <text x='199' y='208' text-anchor='middle' font-size='10' fill='#666'>R_A = 0</text>
  <text x='326' y='208' text-anchor='middle' font-size='10' fill='#666'>R_A &lt; 0</text>
</svg>
```

(Note: when writing this inside a JSON payload string, the literal `<` / `>` in the text
nodes must be `&lt;` / `&gt;` — see escape rule 3 in `<payload_schema>`.)

---

## Template 5: Decision matrix grid (states × actions → payoffs)

Useful for: the decision-problem framework (value of information, choice under uncertainty)
— a grid of actions against states. The grid is structural (labels in cells), so it stays
Kind 1; the moment you plot iso-EU lines over a belief axis, that is a separate Kind 2 figure.

```html
<svg viewBox='0 0 400 220' xmlns='http://www.w3.org/2000/svg' font-family='sans-serif' font-size='12'>
  <line x1='120' y1='30' x2='120' y2='190' stroke='#333' stroke-width='1.5'/>
  <line x1='40'  y1='70' x2='380' y2='70'  stroke='#333' stroke-width='1.5'/>
  <text x='80'  y='55'  text-anchor='middle' font-size='11' fill='#666'>action \ state</text>
  <text x='190' y='55'  text-anchor='middle'>θ₁</text>
  <text x='300' y='55'  text-anchor='middle'>θ₂</text>
  <text x='80'  y='110' text-anchor='middle'>a₁</text>
  <text x='80'  y='160' text-anchor='middle'>a₂</text>
  <text x='190' y='110' text-anchor='middle'>u(a₁,θ₁)</text>
  <text x='300' y='110' text-anchor='middle'>u(a₁,θ₂)</text>
  <text x='190' y='160' text-anchor='middle'>u(a₂,θ₁)</text>
  <text x='300' y='160' text-anchor='middle'>u(a₂,θ₂)</text>
</svg>
```

---

## Tips

- **Coordinates:** with `viewBox='0 0 480 200'`, the usable area is roughly x ∈ [15, 465],
  y ∈ [20, 190]. Origin is top-left; larger y is lower on screen.
- **Boxes:** `<rect x y width height rx='8'>` with a light fill + a palette-colored stroke.
  Use the green/blue/red tints to encode "good outcome / neutral / bad outcome" or the two
  sides of a contrast consistently.
- **Arrows:** define one `<marker>` in `<defs>` and reuse it via `marker-end='url(#id)'`.
- **Labels:** keep them inside the viewBox; estimate ~6px per character at font-size 12–13.
- **Literal `<` / `>`** inside text must be `&lt;` / `&gt;` when the SVG lives in a JSON string.
- **No JavaScript, no axes, no curves.** If the figure needs any of those, it is Kind 2 —
  build it with the interactive figure subsystem instead.
