# Application candidate v1.1.1 / candidato de aplicación v1.1.1

This technical release uses lossless column transport and on-demand shared columns.
Scientific values, original identifiers (including 1.1.0-rc.5), accepted definitions,
geography, qualifications and the ES/EN interface remain unchanged. Original
scientific files retain their filenames and bytes through compatible download
routes. This candidate is under Contract 16 validation; it is not a published or
human-accepted release.

Esta versión técnica usa columnas compactas sin pérdida y carga compartida bajo
demanda. Se conservan los valores, identificadores originales, definiciones,
geografía, salvedades e interfaz ES/EN. Las descargas científicas mantienen sus
nombres y bytes. Candidato del Contrato 16; publicación y aceptación pendientes.

- [Transport specification](SERIALIZATION_SPEC.md)
- [Versioned scientific download manifest](DOWNLOAD_MANIFEST_v1.1.1.json)
- [Compatible download routes](DOWNLOAD_ROUTE_MAP.csv)
- [Distribution, limits and cost assessment](DISTRIBUTION_AND_COST_ASSESSMENT.md)

The static deployment is separate from the complete academic resource. Planned
GitHub Release links require publication and anonymous verification before this
application may replace v1.1.0. The preserved v1.1.0 repository remains available
for rollback. No scientific reconstruction is required to build this application.

The historical README below documents the accepted scientific baseline.

---

## Estado del proyecto / Project status

**Proyecto / Project: ACTIVE. Contrato / Contract 15: CLOSED — ACCEPTED WITH QUALIFICATIONS.**

El supervisor acepta v1.1.0 y cierra exclusivamente el Contrato 15 con salvedades. El proyecto permanece ACTIVO como infraestructura científica permanente y evolutiva. No se inicia el Contrato 16 ni se autoriza desarrollo adicional. La publicación manual está autorizada bajo derechos de redistribución aplicables y requisitos de alojamiento verificados; T20 PASS: licencia SDSN CC BY 4.0 documentada.

Futuras extensiones contractuales podrán incorporar nuevos censos de población y vivienda, información censal histórica, indicadores, mejoras metodológicas, correcciones científicas, actualizaciones tecnológicas y colaboraciones académicas. Esta perspectiva no autoriza iniciar esos trabajos ahora.

The supervisor accepts v1.1.0 and closes Contract 15 only, with qualifications. The project remains ACTIVE as permanent, evolving scientific infrastructure. Contract 16 is not initiated and no additional development is authorized. Manual publication is authorized subject to applicable redistribution rights and verified hosting requirements; T20 is PASS: the SDSN CC BY 4.0 license is documented.

Future contractual extensions may address new population and housing censuses, historical census information, indicators, methodological improvements, scientific corrections, technological updates and academic collaborations. This perspective does not authorize starting that work now.

# Observatorio Censal de Bolivia / Bolivia Census Observatory

**v1.1.0 · 1976–2024 · Español / English**

## Español

El Observatorio Censal de Bolivia es un recurso académico independiente para explorar
el desarrollo demográfico, social y habitacional mediante los censos del INE de 1976,
1992, 2001, 2012 y 2024. Se entrega como contribución para el profesor Carlos Méndez,
orientada a investigación, docencia y análisis de políticas públicas. Conserva la
identidad artística original de Bolivia. Los observatorios satelital y agropecuario
son proyectos independientes y no forman parte de esta aplicación.

### Cobertura y catálogo

| Arquitectura | Unidades | Período público | Naturaleza |
|---|---:|---|---|
| Áreas municipales comunes (AMC) | 290 | 1976, 1992, 2001, 2012, 2024 | Áreas comunes; algunas reúnen municipios |
| Municipios | 339 | 1992, 2001, 2012, 2024 | Geografía de referencia municipal |
| Municipios y territorios | 343 | 1992, 2001, 2012, 2024 | Incluye territorios de la cartografía de referencia |

El catálogo contiene **297 conceptos/variables únicos de navegación**, agrupados en
34 módulos, con **520 modalidades estadísticas** (conteos, porcentajes, razones o
índices, según corresponda). El registro de investigación conserva **646 identificadores
de medida**, incluidos **124 alias internos** y dos medidas femeninas predecesoras
retiradas de la navegación. Estas cifras no equivalen a 646 conceptos independientes.
Se preservan íntegramente las **127 medidas C14** —72 originales y 55 adicionales—,
sus universos, componentes y calificaciones. La disponibilidad varía por variable,
censo, sexo y arquitectura; no se promete un panel completo para todas las combinaciones.

La interfaz ofrece Total, Hombres, Mujeres y Mujeres menos Hombres cuando existen
observaciones válidas. Total puede incluir sexo no identificado. Las diferencias de
porcentajes se expresan en puntos porcentuales; las del índice educativo, en años
aproximados. Los faltantes, observaciones no aplicables y ceros genuinos se distinguen.
No se rellenan faltantes con cero ni se generan observaciones anuales interpoladas.

### Método territorial y estadístico

Cada arquitectura utiliza una concordancia operativa única: conserva correspondencias
previamente aceptadas, añade correspondencias exactas validadas y utiliza asignaciones
estimadas defendibles solo para unidades sin resolver. No se reasignan unidades ya
aceptadas. Los casos sin evidencia suficiente permanecen explícitos. Los productos
exact-only/STRICT y ampliados/EXTENDED se conservan para reproducibilidad y sensibilidad,
sin selector metodológico en la navegación principal. Los pesos se aplican a componentes
aditivos antes de calcular razones. Las reconstrucciones municipales experimentales
de 1976 están en los materiales de investigación, fuera de las vistas municipales públicas.

Se restauraron **36.036 celdas históricas** a partir de numeradores y denominadores
preservados, corrigiendo una restricción residencial ampliada indebidamente. Se mantienen
las cuatro exclusiones residenciales originales. Las correcciones semánticas se
documentan mediante artefactos sucesores; no se reescriben las fuentes ni sus identidades.
Las variantes equivalentes se reúnen en una variable pública, pero universos realmente
distintos siguen separados y documentados.

Las leyendas usan dominios conjuntos por concepto, modalidad, arquitectura y definición
comparable. Cambiar año o sexo no cambia el dominio comparable. Los conteos usan
log(1+x); los porcentajes ordinarios, escala lineal; las diferencias, una transformación
asinh simétrica calibrada con la distribución conjunta: azul negativo, blanco/gris cero,
dorado positivo y un color distinto para faltantes. La transformación afecta al color,
no a las cifras. Las series unen censos comparables, sin atravesar faltantes ni cambios
conceptuales demostrados. Las referencias nacionales se calculan agregando componentes,
nunca promediando porcentajes municipales. Las referencias de subconjuntos se identifican
como tales. Los conteos territoriales y nacionales usan paneles comparativos para no
aplanar la trayectoria local. Limpiar deselecciona sin mover el mapa; Restaurar reajusta
su encuadre. El explorador incluye ambos rankings completos de diez unidades.

### Indicadores y limitaciones específicas

**Índice educativo (15+, años aproximados).** Adaptación del índice por nivel educativo
del Observatorio del Perú a los sistemas bolivianos. Agrega sumas ponderadas y población
elegible clasificada antes de dividir. Utiliza pesos de nivel y anclas analíticas, no
años efectivamente aprobados: no es una media observada de cursos completados. Incluye
los cinco censos donde la información permite clasificación defendible; categorías
sin equivalencia respaldada se excluyen del numerador y denominador y quedan registradas.
Véase `public/SCHOOLING_METHODOLOGY.md`, sus mapas de categorías y fuentes originales.

**Inactivos no estudiantes: proxy de cuidado del hogar (14+).** Inactivos menos el agregado
conjunto de inactivos con asistencia educativa, por el mismo sexo; porcentaje sobre la
población de 14+ del sexo correspondiente. Es un proxy indirecto, no una medición del
trabajo doméstico o de cuidado no remunerado. Está disponible en 2001, 2012 y 2024;
1976/1992 carecen del agregado conjunto equivalente. El universo educativo más amplio
de 2024 se califica por separado; el complemento puede incluir asistencia no especificada.
Véase `public/HOUSEHOLD_CARE_PROXY.md`.

La revisión de etiquetas educativas originales de 1976 documentó una discrepancia en
cinco presentaciones heredadas: universidad y Otra formación estaban agrupadas de forma
distinta. Se conservan las cifras originales y se califican 25.305 registros; las
conexiones afectadas no afirman una equivalencia inexistente. El índice nuevo usa las
etiquetas originales. También permanecen las restricciones censales de población,
vivienda, registro residencial, denominadores y las calificaciones de las 127 medidas.
Los resultados no deben interpretarse como mediciones exactas cuando proceden de una
asignación estimada o de un universo parcial.

### Descargas, ejecución y reproducción

La distribución académica incluye paneles completos CSV, CSV individuales y por sexo,
datos históricos armonizados, variantes de investigación, GeoJSON y Shapefile,
concordancias y pesos, diccionarios bilingües, fuentes, fórmulas, calificaciones,
exportación de mapas SVG/PNG de 2400×3000 y el paquete reproducible completo.
`downloads.json` es el catálogo de archivos. Las versiones incrustadas en los datos
identifican su linaje científico: promover la aplicación no cambia esas versiones.

Extraiga la distribución en una carpeta y ejecute Python 3:

```powershell
python -m http.server 8040 --bind 127.0.0.1 --directory .
```

Abra `http://127.0.0.1:8040/`: accede directamente al Observatorio. No abra el HTML mediante
`file://`, porque el navegador restringe la carga de JSON. No se necesitan cuentas,
servicios de pago, conexión externa ni alojamiento propietario para el uso local.
Consulte `REPRODUCIBILITY.md` y `MAINTENANCE.md`. El paquete de investigación contiene
código, agregados, mapas de categorías y manifiestos; no contiene microdatos individuales.
La reproducción utiliza agregados validados. La interfaz y los datos pueden trasladarse
a cualquier servidor HTTP estático compatible y con capacidad suficiente.

### Autoría, atribución y cita

Autor del recurso y desarrollo: **Favio Leiva**. Destinatario académico: **Profesor
Carlos Méndez**. La infraestructura geográfica y el diseño de referencia reconocen
**geo4bolivia / Carlos Méndez / QUARCS Lab**. Esta atribución no implica coautoría ni
aval de cada resultado. Fuentes principales: **INE Bolivia**, **SDSN Bolivia**,
**GeoBolivia**, **CEPAL/REDATAM**, geo4bolivia y los restantes proveedores individualizados
en las referencias. Imagen Sentinel-2 cloudless 2016: **EOX IT Services GmbH**, CC BY 4.0;
se conservan los créditos visuales originales. La metodología educativa y los patrones
de interacción/cartografía toman como referencia los observatorios del Perú y Chile,
adaptados a las fuentes bolivianas.

Cita recomendada: **Leiva, F. (2026). Observatorio Censal de Bolivia, 1976–2024
(versión 1.1.0) [Software y agregados censales]. https://github.com/Favioleiva/BoliviaQuarcs.**
Use también las citas del INE y de las fuentes geográficas/estadísticas específicas.
`CITATION.cff` contiene la referencia legible por máquinas.

**T20 PASS — SDSN municipal geometry: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).** La licencia específica y su aplicabilidad están documentadas; se conservan la atribución a SDSN Bolivia, Carlos Méndez y QuaRCS Lab y las condiciones de las demás fuentes. / Source-specific licensing and applicability are documented; original-provider attribution and other source terms remain. See `RIGHTS.md` and the downloadable license notice. La entrega académica aceptada permanece intacta / The accepted academic release remains unchanged.

## English

The Bolivia Census Observatory is an independent academic resource for studying
demographic, social and housing development using INE censuses from **1976, 1992,
2001, 2012 and 2024**. Prepared for Professor Carlos Méndez, it supports research,
teaching and public-policy analysis while retaining Bolivia's original artwork and
visual identity. Satellite and agricultural observatories remain separate projects.

### Coverage and statistical catalog

**290 common municipal areas (AMC): 1976–2024, five census waves.** Some AMC units
combine municipalities. **339 municipalities and 343 municipalities/territories:
1992–2024, four census waves.** Their experimental 1976 reconstructions remain research
artifacts and are excluded from public maps, charts, rankings and pooled domains.

There are **297 unique public concepts/variables in 34 themes**, exposing **520
statistical modalities** where supported. The research registry retains **646 measure
identifiers**, including **124 aliases** and two retired female-only predecessor
measures. These are not 646 independent concepts. All **127 C14 measures**—72 original
and 55 additional—retain their definitions, native coverage, components and scientific
qualifications. Availability depends on variable, census, sex and architecture.

Total, Men, Women and Women minus Men are provided when supported. Total can include
unidentified sex. Percentage differences use percentage points; educational-index
differences use approximate years. Missing, unavailable, inapplicable and genuine zero
observations remain distinct. No missing observation becomes zero and no annual values
are interpolated between censuses.

### Harmonization, visualization and interpretation

Each architecture has one operational crosswalk: preserve accepted correspondences,
add validated exact matches, use defensible estimates only for unresolved assignments,
and retain unresolved cases without sufficient evidence. Existing accepted units are
not reassigned. Exact-only/STRICT and extended research products remain available for
sensitivity analysis and reproducibility, without competing matching controls in the
main interface. Allocation weights apply to additive numerators and denominators
before division. **36,036 historical cells were restored** from preserved components
after correcting an overextended residential restriction; four original exclusions
remain. Versioned successor definitions preserve source identities and provenance.
Equivalent aliases share one navigation entry; genuinely different universes remain
distinct. Counts and percentages share controls when appropriate.

Comparable observations share a pooled color domain across years and sexes. Counts use
log(1+x), ordinary percentages linear scales, and signed differences a symmetric
distribution-calibrated asinh transformation: blue negative, neutral zero, gold positive,
separate missing color. Colors never change statistical values. Temporal lines connect
valid comparable censuses, not missing or incompatible definitions. National rates use
aggregate numerators/denominators, not unweighted municipal means; supported subsets
are explicitly labeled. Territorial and national count panels preserve local readability.
The compact explorer contains the map, chart, Top 10 and Bottom 10; mobile uses natural
scrolling. Clear deselects while preserving zoom/pan/scroll; Reset restores the map view.

**Educational attainment index (15+, approximate years):** a Peru-style attainment
index adapted to Bolivia's census categories and educational systems. Weighted sums
and classified eligible populations are aggregated before division. Level weights and
analytic higher-education anchors estimate attainment, not observed completed grades.
All five censuses are evaluated; unsupported categories are excluded from both components
and documented. This must not be cited as mean observed completed schooling years.
See `public/SCHOOLING_METHODOLOGY.md` and the original category mappings.

**Economically inactive non-students: proxy for household care (14+):** inactive
population minus the joint inactive/educational-attendance aggregate, with consistent
sex-specific 14+ denominators. Counts, percentages and signed differences are available
for 2001, 2012 and 2024. This is an indirect proxy, not measured unpaid care. Equivalent
joint aggregates are unavailable for 1976/1992. Broader 2024 attendance and resident-response
coverage are qualified separately; unspecified attendance may enter the complement.
See `public/HOUSEHOLD_CARE_PROXY.md`.

Original 1976 education labels reveal a mismatch in five inherited presentations:
university and Other education were grouped differently. Original values are retained,
25,305 records receive versioned qualifications, and affected temporal links do not
assert false equivalence. The new index follows original labels. Census-specific
residential, population, dwelling and denominator restrictions remain documented.
Estimated allocations and supported subsets must not be described as exact or national
without their qualifications.

### Downloads, reproducibility and maintenance

The complete academic distribution includes full CSV panels, individual indicator and
sex-disaggregated CSVs, harmonized historical data, exact/extended research variants,
GeoJSON and Shapefile boundaries, crosswalks and weights, bilingual dictionaries,
formulas, provenance, SVG/2400×3000 PNG map exports and the complete reproducible research
package. `downloads.json` lists the files. Embedded scientific versions remain unchanged;
application version **1.1.0** retains validated data lineage **1.1.0-rc.5** and its earlier
source versions. Historical version labels in research records describe provenance,
not an unfinished public interface.

Extract the academic distribution, run the Python local-server command above, and open
`http://127.0.0.1:8040/`. The root opens the Observatory directly. Static JSON loading
requires HTTP rather than `file://`. Local use requires no account, proprietary host,
paid service or external connection. `REPRODUCIBILITY.md` documents verification and
aggregate-based regeneration; `MAINTENANCE.md` covers deployment and updates. Research
archives contain code and aggregate checkpoints, not individual microdata. The resource
is transferable to an ordinary static server with sufficient capacity.

### Attribution, citation and redistribution

Author/developer: **Favio Leiva**. Academic recipient: **Professor Carlos Méndez**.
Geographic infrastructure and design acknowledge **geo4bolivia / Carlos Méndez / QUARCS
Lab**, without implying coauthorship or endorsement of every result. Primary providers:
**INE Bolivia, SDSN Bolivia, GeoBolivia, CEPAL/REDATAM**, geo4bolivia and the individually
cited original sources. Sentinel-2 cloudless 2016 imagery: **EOX IT Services GmbH,
CC BY 4.0**; original visual credits remain. Peru and Chile observatories inform the
education methodology and interaction/cartographic patterns, adapted to Bolivia.

Recommended citation: **Leiva, F. (2026). Bolivia Census Observatory, 1976–2024
(version 1.1.0) [Software and census aggregates]. https://github.com/Favioleiva/BoliviaQuarcs.**
Also cite INE and the specific source datasets/boundaries. See `CITATION.cff`.

**T20 PASS — SDSN municipal geometry: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).** La licencia específica y su aplicabilidad están documentadas; se conservan la atribución a SDSN Bolivia, Carlos Méndez y QuaRCS Lab y las condiciones de las demás fuentes. / Source-specific licensing and applicability are documented; original-provider attribution and other source terms remain. See `RIGHTS.md` and the downloadable license notice. La entrega académica aceptada permanece intacta / The accepted academic release remains unchanged.


## Actualizaciones / Updates

La pestaña **Actualizaciones** permanece en la navegación superior, con versión, fecha y cambios en español e inglés. Antes de cada push deben actualizarse las notas y CHANGELOG. / The top navigation contains **Updates**, showing version, date and bilingual changes. Update the notes and CHANGELOG before each push.

Esta corrección de presentación es v1.1.0, revisión citation.2. Los datos y el ZIP de investigación previamente validados no cambian. Para reproducir esta presentación después de ejecutar el paquete de investigación original, aplique el parche complementario v1.1.0_citation.2 en una carpeta nueva, según su README. / This is presentation revision citation.2 of v1.1.0. Validated data and the research ZIP are unchanged. After reproducing the original release, apply the accompanying v1.1.0_citation.2 patch into a fresh folder as its README describes.


La cita APA 7 se muestra en un recuadro superior visible con botón Copiar cita. / The full APA 7 citation is displayed in a visible top box with a Copy citation button.


## Referencia cartográfica principal / Primary cartographic reference

Reconocemos al **profesor Carlos Méndez y QuaRCS Lab** por la infraestructura de investigación geográfica **[Geo4Bolivia](https://quarcs-lab.github.io/geo4bolivia/)**. / We acknowledge **Professor Carlos Méndez and QuaRCS Lab** for their geographic research infrastructure.

**Cita oficial / Official citation:** Mendez, C. (2026). *GeoDevelopment Observatory of Bolivia*. <https://quarcs-lab.github.io/geo4bolivia/>

**Proveedor original de la capa de 343 unidades / Original 343-unit layer provider:** SDSN Bolivia (2025). Límites Municipales Bolivia 2025 [Archivo shapefile]. https://sdsnbolivia.org/datos-espaciales/

**T20 PASS — SDSN municipal geometry: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).** La licencia específica y su aplicabilidad están documentadas; se conservan la atribución a SDSN Bolivia, Carlos Méndez y QuaRCS Lab y las condiciones de las demás fuentes. / Source-specific licensing and applicability are documented; original-provider attribution and other source terms remain. See `RIGHTS.md` and the downloadable license notice. La entrega académica aceptada permanece intacta / The accepted academic release remains unchanged.

[Nota y documentación descargable / Downloadable note](CARTOGRAPHIC_REFERENCES.md) · [BibTeX](cartographic_references.bib) · [Metadatos cartográficos / Cartographic metadata](data/Geography/PROVENANCE.json).


Actualización documental / Documentary update: 2026-12-06 — licencia SDSN verificada, T20 PASS. Evidencia y modificaciones: SDSN_LICENSE_NOTICE.md.
