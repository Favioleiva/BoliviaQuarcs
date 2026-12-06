# Índice educativo / Educational attainment index — v1.1.0

**Años aproximados, población clasificada de 15 años o más. No es el promedio de años efectivamente aprobados.**
**Approximate years, classified population aged 15+. This is not mean observed completed schooling years.**

The supervisor explicitly selected the Peru-style attainment-weighted index. The
Peru implementation assigns 0/2/6/11/14/16 to none/initial/primary/secondary/technical/
university categories and divides the weighted sum by classified population. It
does not use observed completed grades. Bolivia's adaptation uses its original
census labels and distinct school systems, not Peru's eleven-year secondary cycle.

| Component / Componente | Approximate index weight / Peso aproximado |
|---|---:|
| None / literacy only · Ninguno / solo alfabetización | 0 |
| Initial · Inicial (where separately observed) | 2 |
| Historical basic · Básico histórico | 5 |
| Historical intermediate · Intermedio histórico | 8 |
| Six-year primary · Primaria de seis años | 6 |
| Eight-year primary · Primaria de ocho años | 8 |
| Secondary / medio / middle technical · Secundaria / medio / técnico medio | 12 |
| Classified non-university higher · Superior no universitario clasificado | 15 |
| University, including postgraduate · Universidad, incluido posgrado | 17 |

The 15/17 higher-education weights are analytic anchors (12+3 and 12+5), not a
claim that every program lasts three/five years or that each person graduated.
The index assigns a level weight even when the census identifies an incomplete
course within that level, following the authorized Peru methodology. Observed
grade fields are documented but are NOT substituted for the selected index.
All index observations are estimates of attainment; none are direct measurements
of completed schooling years. Postgraduate categories share the university anchor.

Los pesos 15/17 son anclas analíticas, no duraciones individuales observadas ni
certificados de titulación. No se afirma que todos hayan completado el nivel.
Los cursos aprobados se documentan, pero no intervienen en este índice autorizado.
Todos sus resultados son estimaciones por nivel; ninguno representa años observados.

1976 distinguishes basic 1–5, intermediate 1–3, medio 1–4, and old primary/secondary
1–6. Its original P14 labels identify 71–75 as university and 81–84 as Other. The
inherited C12 attainment grouping reverses those conceptual groups. This new index
uses original labels, excludes Other, and leaves every historical measure intact.
1992 uses P11 to distinguish never-attended from valid P12 levels; unspecified
technical education and Other are excluded because school-entry equivalence is
not established. 2001 non-university technical/normal/military categories enter
the 15 anchor only with documented secondary entry (P40NIV 15/17). In 2012, original
P37A distinguishes the 5+3+4, 8+4 and 6+6 systems; institute technical education
requires secondary-entry P38A 3/5/7, and Other is excluded. 2024 uses INE's current-
system P41A_NIVEL_ACT, with technical medio at 12 and technical superior at 15.
The exact category mapping and original labels are downloadable JSON records.

Eligibility: ages 15–98 through 2012 and 15–115 in 2024, as in accepted C12 age
eligibility. Unknown, inapplicable or unsupported attainment categories are excluded
from BOTH the weighted sum and classified denominator; their population counts
remain explicit. No missing category becomes zero. None/literacy is a genuine zero
weight. Total includes unidentified sex; Men and Women use their own eligible counts.

Fórmula / Formula: **sum(index weights) / sum(classified eligible persons)**.
Apply the preserved operational geographic weights to both additive components,
then divide. National references use native sums and denominators, never a municipal
mean. Women minus Men is the difference of the two sex-specific means, in approximate
years. The fixed conceptual index permits historical comparisons with explicit
classification/eligibility qualifications; it is not a certified invariant measure
of actual education duration. Geographic periods: AMC 1976–2024; municipalities
1992–2024. Experimental 1976 municipal values remain research artifacts.

No unrelated microdata extraction or geographic reconstruction was performed.
Only education/age/sex and existing geographic identifiers were read locally;
only additive aggregates were written. Source hashes and code accompany the research
package. See schooling_source_metadata.json, schooling_index_mappings.json and
schooling_input_pins.json. Original provider: INE Bolivia; Peru method reference:
Peru Observatory Contract 03, educ_attain_index_15plus.
