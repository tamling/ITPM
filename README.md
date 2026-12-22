# BU5300 IT Project Management - course script (Quarto)

Quarto book for BU5300 (Høyskolen Kristiania), modelled on the GRC1100,
SKY2100 and IKT448 course-script repositories. One chapter per lecture,
written from the Spring 2027 slide decks.

```
_quarto.yml               project config; annotations flag (ON); answers/ excluded
index.qmd, how-to-use.qmd preface; sessions, milestones, objectives
chapters/                 NN-name.qmd, _NN-interactive.qmd, figures/*.svg
_tikz/                    TikZ sources of the figures + build.sh
answers/                  answer keys - source-only, never rendered
canvas-export/            the self-check questions as Canvas quizzes
appendix/                 how-to-annotate
includes/                 Hypothesis, noindex, exercise engine, AI note
references.yaml, apa.csl  all sources; Quarto prints them in APA 7
tools/                    deck_figures.py, check_tables.py, annotation audit trail
```

Render: `quarto render`. Before a push also run
`python3 tools/check_tables.py chapters appendix`.

Figures: `python3 tools/deck_figures.py <deck.tex> NN`, then
`sh _tikz/build.sh NN`.

**The slide decks are not in this repository.** It is public, and the decks
carry internal speaker notes.
