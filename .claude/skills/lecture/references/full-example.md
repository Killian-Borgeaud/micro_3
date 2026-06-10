# Full Worked Lecture Example

A canonical, end-to-end illustration of what good `/lecture` output looks like for
this decision-theory course. Read this if you're mid-generation and feel uncertain
about the *shape* of a payload — density, voice, figure references, the closing
retrieval block.

It shows three things by example:
1. A full-density CORE **mechanics** section (Arrow–Pratt / risk premium) as a payload
   object — the target density per section.
2. The mandatory closing **Test Yourself** retrieval block (R15) — no answers shown.
3. How the pieces sit in the payload `sections` array.

Once your first real `outputs/lectures/*.html` passes the audit cleanly, prefer it as
the living reference; this file is the bootstrap.

---

## 1. A full-density CORE mechanics section (payload object)

Topic: **Risk Attitudes** (`03-risk-tolerance`), CORE mode. This is the §3 mechanics
section — type-first, every algebraic step shown, validity boundary stated, a figure
referenced inline. Copy this density.

```json
{
  "id": "sec-mechanics",
  "title": "How Curvature Becomes a Number",
  "html": "<p>We have an intuition — concave utility means risk aversion — and a picture of it. The task now is to compress that picture into a single number we can compute for a person and compare across people. Where would such a number come from?</p><p>Fix the objects. A twice-differentiable <strong>utility index</strong> $u:\\\\mathbb{R}\\\\to\\\\mathbb{R}$ over wealth, with $u'>0$ (more is better) and $u''<0$ (risk aversion). The <strong>certainty equivalent</strong> $\\\\mathrm{CE}\\\\in\\\\mathbb{R}$ of a money lottery $x$ is the sure wealth with the same utility, $u(\\\\mathrm{CE})=\\\\mathbb{E}[u(x)]$, and the <strong>risk premium</strong> is the scalar $\\\\rho=\\\\mathbb{E}[x]-\\\\mathrm{CE}$. We want $\\\\rho$ expressed through $u$.</p><p>Take a small risk: write $x = W + \\\\varepsilon$ where $W=\\\\mathbb{E}[x]$ and $\\\\varepsilon$ is mean-zero with variance $\\\\sigma^2$. Now Taylor-expand both sides of the defining equation around $W$. First the right-hand side, $\\\\mathbb{E}[u(W+\\\\varepsilon)]$, to second order, because the first-order term will vanish and we need the second to see the risk:</p><div class='key-concept'><strong>Expected utility, second order.</strong> $$\\\\mathbb{E}[u(W+\\\\varepsilon)] \\\\approx u(W) + u'(W)\\\\,\\\\mathbb{E}[\\\\varepsilon] + \\\\tfrac12 u''(W)\\\\,\\\\mathbb{E}[\\\\varepsilon^2] = u(W) + \\\\tfrac12 u''(W)\\\\,\\\\sigma^2.$$ The $u'(W)\\\\,\\\\mathbb{E}[\\\\varepsilon]$ term drops because $\\\\mathbb{E}[\\\\varepsilon]=0$; the curvature term keeps $\\\\mathbb{E}[\\\\varepsilon^2]=\\\\sigma^2$.</div><p>Now the left-hand side. By definition $u(\\\\mathrm{CE})=\\\\mathbb{E}[u(x)]$ and $\\\\mathrm{CE}=W-\\\\rho$, so expand $u(W-\\\\rho)$ — but only to <em>first</em> order in $\\\\rho$, since $\\\\rho$ turns out to be second-order small (it scales with $\\\\sigma^2$), making $\\\\rho^2$ negligible:</p><p>$$u(W-\\\\rho) \\\\approx u(W) - u'(W)\\\\,\\\\rho.$$</p><p>Both expansions equal the same thing, $\\\\mathbb{E}[u(x)]$, so set them equal:</p><p>$$u(W) - u'(W)\\\\,\\\\rho \\\\;=\\\\; u(W) + \\\\tfrac12 u''(W)\\\\,\\\\sigma^2.$$</p><p>The $u(W)$ cancels. To isolate $\\\\rho$, divide both sides by $-u'(W)$ (positive, so nothing flips):</p><div class='key-concept'><strong>Arrow–Pratt risk premium.</strong> $$\\\\rho \\\\;\\\\approx\\\\; \\\\tfrac12\\\\Big(\\\\!-\\\\frac{u''(W)}{u'(W)}\\\\Big)\\\\sigma^2 \\\\;=\\\\; \\\\tfrac12\\\\,R_A(W)\\\\,\\\\sigma^2.$$ The premium is half the Arrow–Pratt coefficient $R_A(W)=-u''(W)/u'(W)$ times the variance of the risk.</div><p>Reading this: $\\\\rho$ (what you'd pay to shed the gamble) factorizes into how curved your utility is at your wealth, $R_A(W)$, and how big the gamble is, $\\\\sigma^2$. As Figure 2 shows, the vertical gap between the chord and the curve <em>is</em> this premium, and it widens as the curve bends more sharply.</p><p><em>Validity boundary.</em> This is a second-order approximation: it holds for <em>small</em> risks (small $\\\\sigma^2$), where the dropped third-order term $\\\\tfrac16 u'''(W)\\\\,\\\\mathbb{E}[\\\\varepsilon^3]$ is negligible. For a large or skewed gamble it can be materially off; the exact statement, $u(\\\\mathrm{CE})=\\\\mathbb{E}[u(x)]$ solved directly for $\\\\mathrm{CE}$, carries no such restriction. When the exam says \"do not assume narrow bracketing\", it is asking for the exact $\\\\mathrm{CE}$, not this approximation.</p>"
}
```

What to copy from this:
- **Type declared before manipulation** — $u:\mathbb{R}\to\mathbb{R}$, $\mathrm{CE}\in\mathbb{R}$,
  $\rho$ a scalar — (R1, V1).
- **Prior definitions restated** at the point of use, not assumed in memory (R14).
- **Every algebraic line shown and narrated** with a "because/so" connective (R4, V2).
- **Validity boundary** of the approximation stated at both ends (R7) — this reader
  always pushes back on un-bounded approximations.
- **Figure referenced inline** ("As Figure 2 shows").
- **Voice** opens with a question, stays textbook-formal, never cold.
- **LaTeX double-backslashed** for JSON (`\\\\mathbb{E}`, `\\\\rho`, `\\\\sigma`).

A companion **interactive figure** for this section (Kind 2 — a curve with a marked
point, so it must be plotly, not SVG) would be an inline spec: a concave $u(x)=\sqrt{x}$
with $\mathrm{CE}$ and the risk premium gap marked, and a curvature slider. See the inline
spec example in `<interactive_figure_spec>` in `SKILL.md`.

---

## 2. The mandatory closing Test Yourself block (R15)

Every lecture, both modes, ends with this — a `.example` box, 3–5 retrieval questions,
**no answers**, and an explicit hand-off to `/quiz` and `/exercise`. This is the
one-pass mechanism: the document expires on first read and pushes the reader into active
recall. Full template and rationale in `<retrieval_block>` in `SKILL.md`. As a payload
section it looks like:

```json
{
  "id": "sec-test-yourself",
  "title": "Test Yourself",
  "html": "<div class='example'><strong>Test Yourself — close the document and answer from memory.</strong><p>Re-reading this lecture will feel productive and teach you almost nothing. The transfer happens when you <em>retrieve</em>. Try these with the page scrolled away:</p><ol><li>Define the certainty equivalent $\\\\mathrm{CE}$ and derive $\\\\mathrm{CE}=u^{-1}(\\\\mathbb{E}[u(x)])$; state why $u$ must be increasing for this step.</li><li>Derive $\\\\rho\\\\approx\\\\tfrac12 R_A(W)\\\\sigma^2$ from the second-order expansion. Name the dropped term and the exact validity boundary.</li><li>True or false: if $u$ and $v$ represent the same preferences, they have the same $R_A$. Justify the affine edge case that makes this a trap.</li><li>For $u(x)=\\\\sqrt{x+100}$ and a 50/50 lottery on $\\\\{0,100\\\\}$, compute the risk premium to 3 significant figures.</li><li>Under DARA, does a richer agent's optimal insurance deductible rise or fall? Give the one-line reason.</li></ol><p><strong>Now verify, don't re-read.</strong> Run <code>/quiz risk attitudes</code> for the boundary traps and <code>/exercise risk attitudes</code> to derive these on paper. If a question above stumped you, that gap is what to drill — not this document.</p></div>"
}
```

Hard rule: **no answers anywhere in this block** — not in a `<details>`, not inline. If
you show the answer you have rebuilt the fluency trap the block exists to break.

---

## 3. SURVEY-mode shape (satellite topics)

For a `[satellite]` topic (only **Bayesian persuasion** in this course), the whole lecture
is ~1200–2500 words across four sections — Big Picture → Object Definitions → One Worked
Instance → Test Yourself — proving only the single central result (e.g. that commitment to
a signalling scheme lets the sender move the receiver's posterior in the sender's favour,
shown once on the prosecutor–judge example) and stating the rest with one-line reasons. Do
NOT expand a satellite topic to CORE depth: that wastes the reader's limited time on
material the exam tests with one Part-I True/False (R16). The Test Yourself block is still
mandatory.

If unsure about end-to-end shape during a real run, ask the user for a quick check rather
than guess.
