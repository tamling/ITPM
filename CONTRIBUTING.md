# Contributing to the course script

## Mapping (slide deck → Quarto)

| Slide deck (Beamer)                | Script (.qmd)                                               |
|------------------------------------|-------------------------------------------------------------|
| part divider                       | `## T {#sec-NN-slug}`                                       |
| one or more frames                 | connected text, partly under a `###` heading                |
| `\kw{term}` with its definition    | `::: {#def-NN-slug}` (numbered Definition)                  |
| course example (STN)               | `::: {#exm-NN-slug}` (numbered Example)                     |
| large case                         | section *In practice*                                       |
| `tikzpicture`                      | `_tikz/fig-NN-slug.tikz`, unchanged, built to SVG           |
| `tabular`                          | pipe table inside `::: {#tbl-NN-slug}`                      |
| `\src{…}`                          | citation in the text, page numbers kept                     |
| `\note{…}`                         | background for the text; internal remarks are left out      |
| milestone frame                    | section *Related milestone*                                 |

Students and colleagues can become contributors — and, with sustained
substantive contributions, credited co-authors — of this script. Smaller
in-place suggestions go through annotations (see the *How to annotate*
appendix); everything larger goes through this flow.

## Contribution types

- **Glossary entry** — a precise definition (2–5 sentences) of a term used
  in the script, with the chapter/section it belongs to and, if the term is
  contested, the competing usages.
- **Worked example** — a step-by-step example illustrating one concept from
  a chapter, complete enough to follow without the contributor present.
- **Exercise scenario** — an applied scenario with a task statement, the
  chapter sections it exercises, and a model answer for the answer key
  (`answers/`, never shown in the chapter).

Submit as a pull request against the chapter file (plus `answers/` where an
exercise adds self-check material), or — if you don't work with git — as a
document to the course lead, who will turn it into a PR crediting you.

## Review rubric

Every contribution is reviewed against four criteria; all four must pass:

1. **Technical correctness** — factually and technically accurate;
   verifiable claims are sourced.
2. **Fit** — belongs in the chapter it targets, matches the script's scope
   and level, and doesn't duplicate existing content.
3. **Clarity** — understandable to a fellow student on first reading;
   terminology consistent with the rest of the script.
4. **Sources** — external material is cited, licence-compatible, and not
   copied beyond quotation; examples drawn from real organisations are
   anonymised where appropriate.

The reviewer (course lead) may edit for style and integration. Accepted
contributions are credited in `CHANGELOG.md` (contributor name or chosen
handle + what was merged).

## Licence and contributor statement

By submitting a contribution you confirm that:

- the contribution is your own work (or clearly attributed and
  licence-compatible), and
- you licence it under the script's licence — **placeholder: CC BY-NC-SA
  4.0, pending the institutional decision on the script's final licence** —
  so it can be published, revised, and redistributed as part of the script.

If the institution settles on a different licence, contributors will be
asked to re-confirm before relicensing anything they authored.

The repository has no `LICENSE` file yet; add one once the decision is made.
