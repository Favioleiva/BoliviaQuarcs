# Hosting the complete v1.1.0 Observatory

The verified repository is Favioleiva/BoliviaQuarcs, branch main. Its current public main is eebc0fe2ce95b097a2506b92b72abb191a5e53f6. The public repository homepage is https://geo4boliviacensus2026.vercel.app and GitHub reports a successful Vercel deployment for that commit. Its README and tree explicitly use **docs/** as the publication directory. There was no tracked Vercel configuration in that tree. This candidate preserves docs and every old path, updating the application in place.

## Existing host configuration to confirm manually

The private Vercel dashboard was not accessible in this session. The supervisor has personally verified the project geo4boliviacensus2026, its connection to Favioleiva/BoliviaQuarcs and Git LFS ENABLED, saved successfully. Root Directory, Vercel Production Branch and available GitHub LFS capacity remain **not verified**. The local Git branch main is also confirmed by the supervisor. The public page could not be fetched in this environment; the previous published source commit is compared locally and its successful Vercel status is recorded, rather than claiming a new live deployment test.

Supported configuration:

- If Vercel Root Directory is the repository root: Framework Other, output **docs**, build **node docs/build-preflight.cjs**. Root vercel.json supplies these values.
- If the existing Root Directory is **docs**: retain it; output **.**, build **node build-preflight.cjs**. docs/vercel.json supplies these values.
- Enable **Settings → Git → Git Large File Storage** before the human publication/deployment. Confirm included GitHub LFS capacity is sufficient; no paid upgrade or cloud charge is authorized by this preparation.
- There is no npm install, framework dependency, scientific build or secret/environment variable required to run the site. The Node build checks complete local files and download hashes; it fails if an LFS pointer is deployed instead of its actual data.
- Applicable SDSN rights are documented (T20 PASS). After remaining hosting prerequisites are confirmed, the human push to main can trigger the existing Vercel integration. No config disables deployment or substitutes a documentation site. The local pre-push guard blocks redistribution until documented rights and host prerequisites are recorded. No agent push or deployment occurs.

## Large files and portability

Seven exact paths above 50 MiB are tracked in Git LFS, including the two files above GitHub's 100 MiB ordinary-Git limit. The working tree contains the complete original payloads, not placeholders; their URLs and file contents are unchanged. Remaining files use regular Git. `PUBLICATION_MANIFEST.json` lists LFS OIDs and byte counts. Local LFS cache payloads were checked against the application files.

GitHub Free/Pro LFS supports up to 2 GB per object; the largest candidate file is below that limit. Actual account storage/bandwidth availability is not inferred. GitHub Pages does not support LFS sites; the verified current host is Vercel. A new clone must have Git LFS installed and hydrate its files (`git lfs pull`) before local use or validation. An ordinary folder transfer of the fully materialized docs directory needs no Git service or developer account.

Vercel's documented 100 MB Hobby / 1 GB Pro limits concern CLI source uploads. This approximately 3.8 GB materialized site is prepared for the existing **Git integration with LFS**, not a CLI upload. The file count is below the documented 15,000 source-file limit and size below documented build disk capacity. Private plan/account settings and actual production acceptance remain pre-publication checks; no untested CLI deployment is recommended.

Sources checked during preparation:
- https://vercel.com/docs/project-configuration/git-settings
- https://vercel.com/docs/limits
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage

## Local use

From repository root: `python -m http.server 8000 --bind 127.0.0.1 --directory docs`. Open http://127.0.0.1:8000/ . Alternatively serve the repository root: its index redirects directly into docs/PanelAMC. Neither entry shows a review landing page. Keep the original folder structure for all maps, JSON blocks and downloads.


Seven unchanged LFS payloads require at most **1,399,502,599 bytes (1.303388364 GiB)** of new GitHub LFS storage if none is already uploaded; a full fresh hydration transfers the same amount. Available account capacity must be observed, not inferred from a plan name. Preserve the existing Root Directory: root uses `node docs/build-preflight.cjs` / output `docs`; `docs` uses `node build-preflight.cjs` / output `.`. Production Branch must be `main`. No autonomous push or deployment is authorized.
