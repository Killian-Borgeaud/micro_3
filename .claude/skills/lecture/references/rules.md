# Lecture Rules — Full Bad/Good Examples

Worked examples for each rule R1–R10 from `SKILL.md`, in this course's
decision-theory / information-economics content. Read on the first lecture of a
session. (R11–R16 examples live inline in `<anti_patterns>` in `SKILL.md`; those
are authoritative.)

## Contents
- R1: Type declaration first, then intuition/notation
- R2: Symbol-to-meaning bridge
- R3: Comparison tables for related concepts
- R4: Narrate every derivation step
- R5: Worked examples with realistic numbers
- R6: Key concepts in callout boxes
- R7: Assumptions / approximations explain what breaks (and their validity boundary)
- R8: Supplement sparse slides
- R9: Source citations
- R10: Length and depth (by mode)

---

## R1: Type declaration FIRST, then the formula, then role-labels

This reader's reasoning stalls on un-typed symbols. Before manipulating any object,
declare its domain, codomain, and type. Anchor a *genuinely new* abstraction with
2–3 sentences first; for a routine object, declare the type and go straight to math.

**Bad** (un-typed symbol dump):
> Expected utility is $\pi \cdot u$, so a risk-averse agent prefers the certain outcome.

**Good:**
> A **lottery** is a probability vector $\pi \in \Delta X$ over the finite outcome set
> $X = \{x_1,\dots,x_n\}$: each $\pi_i \ge 0$ and $\sum_i \pi_i = 1$, so $\pi$ is a point
> on the simplex. A **utility index** is a function $u: X \to \mathbb{R}$; collect its
> values in the vector $u = (u(x_1),\dots,u(x_n))$.
>
> **Expected utility** is then the scalar product
> $$\mathbb{E}_\pi[u] \;=\; \pi \cdot u \;=\; \sum_{i} \pi_i\, u(x_i) \;\in\; \mathbb{R}.$$
>
> Reading this: $\pi \cdot u$ is "weight each outcome's utility by its probability and add."
> A single real number — the height of the EU functional at the point $\pi$ on the simplex.

The reader knows every object's type before it is multiplied.

---

## R2: Symbol-to-meaning bridge for every formula

Every symbol gets a plain-words reading immediately after; structured objects also get
a type. Use the "reading this" pattern.

**Good:**
> $$P(\theta_1 \mid s) = \frac{P(s \mid \theta_1)\,P(\theta_1)}{P(s)}.$$
>
> Reading this: the **posterior** $P(\theta_1 \mid s) \in [0,1]$ is the updated probability
> of state $\theta_1$ after seeing signal $s$. The numerator multiplies the **likelihood**
> $P(s \mid \theta_1)$ (how often signal $s$ shows up when the state really is $\theta_1$) by
> the **prior** $P(\theta_1)$ (your belief before the signal). The denominator $P(s)$ is the
> total probability of seeing $s$ at all — it just rescales so the posterior is a valid
> probability.

---

## R3: Comparison tables for related concepts

When two or more concepts are related or easily confused, use a table. This reader grasps
contrasts fast.

**Good (HTML):**
```html
<table>
<tr><th>Object</th><th>Type</th><th>What it is</th><th>Sign for risk-averse agent</th></tr>
<tr><td>$\mathbb{E}[x]$</td><td>scalar</td><td>Expected money payoff of the lottery</td><td>—</td></tr>
<tr><td>$\mathrm{CE}$</td><td>scalar</td><td>Sure wealth with the same utility: $u(\mathrm{CE})=\mathbb{E}[u(x)]$</td><td>$\mathrm{CE}<\mathbb{E}[x]$</td></tr>
<tr><td>$\rho$</td><td>scalar $\ge 0$</td><td>Risk premium $\rho=\mathbb{E}[x]-\mathrm{CE}$</td><td>$\rho>0$</td></tr>
<tr><td>$R_A(x)$</td><td>scalar $\ge 0$</td><td>Arrow–Pratt curvature $-u''/u'$</td><td>$R_A>0$</td></tr>
</table>
```

Other high-yield contrasts to table: risk-averse / neutral / loving; FOSD vs SOSD;
adverse selection vs moral hazard; pooling vs separating equilibrium; public vs private
information; CARA vs DARA vs IARA.

---

## R4: Derivations must be narrated

Each transition gets a short sentence on WHY, not just WHAT.

**Bad:**
> $P(s) = P(s\mid\theta_1)P(\theta_1) + P(s\mid\theta_2)P(\theta_2)$, so
> $P(\theta_1\mid s) = \frac{q\mu}{q\mu+(1-q)(1-\mu)}$.

**Good:**
> Start from Bayes' rule, which we restate so it's in front of us:
> $$P(\theta_1 \mid s) = \frac{P(s\mid\theta_1)\,P(\theta_1)}{P(s)}.$$
> The denominator $P(s)$ isn't given directly, so expand it with the Law of Total
> Probability — sum the ways signal $s$ can occur, across the two states:
> $$P(s) = P(s\mid\theta_1)\,P(\theta_1) + P(s\mid\theta_2)\,P(\theta_2).$$
> Now substitute the model's numbers: the signal is accurate with probability $q$, so
> $P(s\mid\theta_1)=q$ and $P(s\mid\theta_2)=1-q$; the prior on $\theta_1$ is $\mu$, so
> $P(\theta_1)=\mu$ and $P(\theta_2)=1-\mu$. Plugging in:
> $$P(\theta_1\mid s) = \frac{q\,\mu}{q\,\mu + (1-q)(1-\mu)}.$$
> The posterior is the share of "signal $s$ from the true state $\theta_1$" out of all
> the ways $s$ could have appeared.

---

## R5: Worked examples with realistic numbers

This course uses clean setups but genuinely irrational *answers*, reported to ≥3 sig figs.
Show the messy decimal; never round to a fake-round number.

```html
<div class='example'>
<strong>Example: risk premium under square-root utility.</strong>
<p>An agent with $u(x)=\sqrt{x+100}$ faces a 50/50 lottery on $\{0, 100\}$.
Expected payoff $\mathbb{E}[x]=50$. Expected utility:</p>
<p>$$\mathbb{E}[u(x)] = \tfrac12\sqrt{0+100} + \tfrac12\sqrt{100+100}
= \tfrac12(10) + \tfrac12(14.142\ldots) = 12.071.$$</p>
<p>The certainty equivalent solves $\sqrt{\mathrm{CE}+100}=12.071$, so
$\mathrm{CE}+100 = 12.071^2 = 145.71$, giving $\mathrm{CE}=45.71$.</p>
<p>Risk premium $\rho = \mathbb{E}[x]-\mathrm{CE} = 50 - 45.71 = 4.29$. The agent would
pay up to $4.29 to swap the gamble for its expected value.</p>
</div>
```

Use realistic decimals (12.071, 45.71). Never invent a round answer the math doesn't give.

---

## R6: Key concepts in callout boxes

```html
<div class='key-concept'>
<strong>Affine invariance of Arrow–Pratt.</strong> If $v(x)=a\,u(x)+b$ with $a>0$, then
$v'=a u'$ and $v''=a u''$, so $R_A^v = -v''/v' = -u''/u' = R_A^u$. Positive affine
transformations of the utility index leave absolute risk aversion — and hence every
choice — unchanged. This is why $u''$ alone is NOT a valid risk measure.
</div>
```

Every theorem, definition, or named result the reader might want to find later.

---

## R7: Assumptions / approximations explain what breaks (and their validity boundary)

Never just state. Always: (1) plain meaning, (2) where it holds, (3) where it fails,
(4) what breaks. For an approximation, also state the exact validity boundary.

**Bad:** "By the Law of Large Numbers, the insurer's average payout is predictable."

**Good:**
> **Law of Large Numbers (as used here):** if an insurer writes many *independent* policies,
> the realized average payout converges to the expected payout, so aggregate risk per policy
> vanishes.
>
> **Plain meaning:** pooling many independent risks lets the insurer act almost risk-neutrally.
> **Holds:** car accidents across unrelated drivers — one crash says nothing about the next.
> **Fails:** a pandemic travel-cancellation policy — losses are *correlated*; everyone claims
> at once, so the draws are not independent and the average does NOT settle down.
> **What breaks:** the insurer's payout has irreducible aggregate variance; treating it as
> risk-neutral is wrong, and a naive "premium ≈ expected loss" pricing under-reserves
> catastrophically. (This exact trap is a recurring Part-I True/False.)

**Approximation-boundary example:** the Arrow–Pratt risk premium $\rho \approx \tfrac12
R_A(W)\sigma^2$ is a *second-order* result — it holds for **small** risks (small $\sigma^2$),
where the dropped third-order term $\tfrac16 u'''\,\mathbb{E}[\varepsilon^3]$ is negligible.
For a large or skewed risk it can be materially off; the exact statement,
$u(\mathrm{CE})=\mathbb{E}[u(x)]$ solved directly, carries no such restriction. State both ends.

---

## R8: Supplement sparse slides, flag out-of-scope / beyond-core

If a slide says only "$R_A=-u''/u'$" with one bullet, the lecture should spend 2–3
paragraphs unpacking what the ratio means, why the denominator is there, and the affine
trap.

Out-of-scope or beyond-core content gets flagged:
```html
<p><em>Beyond exam scope, but useful:</em> The third derivative $u'''>0$ measures
<strong>prudence</strong> — precautionary saving against future risk — but the exam tests
only first- and second-order risk attitudes.</p>
```

---

## R9: Source citations parenthetically

End a paragraph or formula with the source page in parens: "(M3_03 p11)". Don't over-cite —
once per major concept is enough — and NEVER let a citation replace a self-contained
explanation (R11). The reader has only this document; "see the slide" points at nothing.

---

## R10: Length and depth — by mode

Length follows the manifest's `mode` (R16). **CORE** pillars: 4000–8000 words, every
named result derived, a figure every 600–800 words. **SURVEY** satellites (persuasion):
1200–2500 words, the one central result derived, the rest stated with a one-line reason.

When in doubt in CORE mode: do NOT compress a derivation — this is the reader's entire
first pass. When in doubt in SURVEY mode: do NOT pad — the exam barely tests it, and the
reader is time-constrained. Both directions are real failures.

Every lecture, both modes, ends with the **Test Yourself** retrieval block (no answers) —
see `<retrieval_block>` in `SKILL.md`. The lecture is a one-pass on-ramp; its job is to
push the reader into `/quiz` and `/exercise`, not to be re-read.
