# Operación y mantenimiento / Operation and maintenance

## Uso local / Local use

Python 3 y un navegador moderno bastan para el sitio estático. Desde la carpeta extraída:
`python -m http.server 8040 --bind 127.0.0.1 --directory .`
Abra / Open `http://127.0.0.1:8040/`. No credentials, developer account or external API
is required. Keep all relative directories together. Root redirects directly to the
original AMC explorer; the other two architecture pages remain available.

## Verificación / Verification

Run `python verify_release.py` before use or transfer. It verifies SHA-256 and byte counts
for every manifested file; it does not change any data. Check the outer archive with
`Get-FileHash -Algorithm SHA256 -LiteralPath .\Bolivia_Census_Observatory_v1.1.0.zip`.
The accompanying SHA256SUMS.txt supplies the expected hash.

## Reproducción / Reproduction

See REPRODUCIBILITY.md. Preserve component sums and eligible denominators, allocation
weights, original IDs and missingness. The final promotion changes presentation metadata
only. Do not replace historical scientific versions globally. Do not average territorial
percentages to construct national references. Do not interpolate missing censuses.

## Alojamiento / Hosting

The existing repository is Favioleiva/BoliviaQuarcs, branch main. Its declared host is
Vercel at https://geo4boliviacensus2026.vercel.app. Repository metadata was read; private
Vercel project settings, plan and domain ownership were not accessed. Prior source layout
uses docs/. Confirm project Root Directory and Output Directory manually before deployment.

The complete academic distribution exceeds the ordinary Git file limit through its
research ZIP and is unsuitable for a naive Vercel Hobby CLI upload. Keep large research
archives out of Git. After rights clearance, distribute authorized large downloads as
versioned release assets or another human-selected static file service, with checksums,
and configure their links explicitly. GitHub Release files must each stay below 2 GiB.
No paid storage, external hosting account or upload is provisioned by this handover.

The current complete offline publication candidate preserves docs/ and all application assets. Public redistribution remains blocked pending rights. See HOSTING.md and PUBLICATION.md for the Git LFS deployment configuration.
The full local application retains every download. Deployment after clearance requires
the complete geometry-bearing frontend, data blocks and approved download locations,
correct relative paths and browser smoke tests on all three architectures in ES/EN.

## Cambios futuros / Future changes

Keep accepted releases immutable. Work in a new directory/branch; version code separately
from statistical lineage. Before publishing: verify permission scope, secrets exclusions,
file sizes, manifest hashes, map joins, missing/zero behavior, pooled legends, temporal
definitions, native national references and downloads. Retain scholarly attributions.
Source dictionaries and audit matrices explain why apparently similar variables differ.
No future statistical recalculation is implied or authorized by this maintenance guide.
