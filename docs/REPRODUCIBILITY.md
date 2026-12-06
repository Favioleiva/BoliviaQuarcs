# Reproducibilidad / Reproducibility — v1.1.0

La aplicación v1.1.0 conserva exactamente los resultados científicos aceptados de
1.1.0-rc.5 y sus versiones fuente. La promoción final cambia metadatos, nombres de
distribución y presentación de versión; no recalcula estadísticas ni geografía.

The research archive `downloads/research_package_v1.1.0.zip` contains the complete
validated aggregate pipeline, checkpoints, dictionaries, source hashes and the final
promotion code. Individual microdata is not included. Original source-version strings
and historical qualification records are provenance, not current acceptance status.

1. Verify this distribution with `python verify_release.py`.
2. Extract the research ZIP into a fresh directory.
3. Verify it with `python reproduce_v1_1_0.py --verify-only`.
4. To recreate the accepted application from a validated rc.5 site, use
   `python reproduce_v1_1_0.py --promote-validated-site PATH_TO_RC5 --output NEW_DIRECTORY --research-archive PATH_TO_RESEARCH_ZIP`.
5. For full aggregate regeneration, use
   `python reproduce_v1_1_0.py --rebuild-from-release PATH_TO_FINAL_SITE --output NEW_DIRECTORY --research-archive PATH_TO_RESEARCH_ZIP`.

The full rebuild restores original distribution names in a temporary verified view,
invokes the included accepted aggregate pipeline, then applies the same metadata-only
promotion. It requires Python 3.12, pandas, numpy and pyarrow; no raw extraction or
territorial reconstruction is needed. The optional targeted education source reader
requires separately held original INE files matching recorded hashes and is not part
of normal aggregate reproduction. Allow at least 10 GiB free RAM and output disk space;
run one aggregate regeneration at a time. The static application itself needs none of
these scientific Python packages. Runtime is ordinary HTML/CSS/JavaScript plus local JSON.

Two independent accepted aggregate builds and a fresh portable regeneration were
validated before human acceptance. Final-release checks reuse that evidence by exact
hashes and separately test metadata promotion, downloads, root access and rendering.
The final preparation performs no additional statistical calculations.


## Actualizaciones / Updates

La pestaña **Actualizaciones** permanece en la navegación superior, con versión, fecha y cambios en español e inglés. Antes de cada push deben actualizarse las notas y CHANGELOG. / The top navigation contains **Updates**, showing version, date and bilingual changes. Update the notes and CHANGELOG before each push.

Esta corrección de presentación es v1.1.0, revisión citation.2. Los datos y el ZIP de investigación previamente validados no cambian. Para reproducir esta presentación después de ejecutar el paquete de investigación original, aplique el parche complementario v1.1.0_citation.2 en una carpeta nueva, según su README. / This is presentation revision citation.2 of v1.1.0. Validated data and the research ZIP are unchanged. After reproducing the original release, apply the accompanying v1.1.0_citation.2 patch into a fresh folder as its README describes.


La cita APA 7 se muestra en un recuadro superior visible con botón Copiar cita. / The full APA 7 citation is displayed in a visible top box with a Copy citation button.


Publication packaging: the repository preserves the full application under docs/, plus legacy URLs, Git LFS rules and static build checks. These change distribution metadata only. The included research pipeline retains its validated scientific output versions; the tracked publication frontend/metadata supplies the final release presentation. No additional statistical reconstruction is required.
