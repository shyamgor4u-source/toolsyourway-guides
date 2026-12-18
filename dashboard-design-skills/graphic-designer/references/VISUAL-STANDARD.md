# HR ivory/navy reference specification
This is the current HR profile, not the only permitted dashboard design. See [the full library](DESIGN-LIBRARY.md) for other directions.

Approved HR references: repository files `dashboard-studio/design-gallery/revision-2/previews/R2-01.png` and `R2-02.png`; inspect these before design. Their matching HTML studies explain composition but contain illustrative metrics and nonfunctional controls. Visual approval does not approve their sample numbers.

## Theme tokens
| Role | Ivory R2-01 | Navy R2-02 |
| --- | --- | --- |
| Canvas | #F4F1EB | #0C202C |
| Panel | #FFFDF9 | #132D3B |
| Main text | #193648 | #EEF3F1 |
| Secondary text, accessible adaptation | #56656D | #9AAFB9 |
| Border | #E8E4DC | #24404D |
| Navigation/header | #173C4D | #091B26 |
| Primary accent | #2F7187 | #74BDCA |
| Sand accent | #D9B786 | #E3BA80 |
| Soft fill | #ECE9E1 | #203F4D |

Ivory's original muted #75828A is darkened here for small-text readability. Sand is a chart/decoration fill; never use it for small text on ivory. Check contrast of the actual foreground/background pair; a palette does not guarantee accessibility.

## Composition
Navy navigation or brand rail; warm ivory content; concise company heading; reporting date and visible department selector; five equally sized KPI cards; middle row with department mix and attendance; detail table and operational summary; compact training/PTO/compliance footer.
Use Segoe UI or a readable available sans serif. Suggested native typography: page title 26–30 pt, KPI values 26–32 pt, section titles 13–16 pt, labels 11–12 pt, footnotes 10–11 pt at intended desktop scale. Never shrink all labels to make the page fit.
Use an 8 px spacing base, approximately 24–32 px outer margin, 16–24 px panel gutters, 16–24 px internal padding, 10–14 px corner radii where supported. Establish consistent alignment before adding decoration. Minimal shadows, thin borders, no glow.
Native dimensions may differ from the study. Adapt the composition to the viewport; do not stretch a screenshot. Do not add a fake navigation rail with dead buttons: use functional page navigation or a compact brand header.
Compare the actual native screenshot to both the reference and this specification. A mostly blank canvas with default bordered scorecards fails this standard.
