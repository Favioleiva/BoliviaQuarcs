# Complete publication candidate — v1.1.0

**Complete application present. T20 PASS: source-specific SDSN CC BY 4.0 license documented.**

This replaces the earlier code/documentation-only publication preparation. Do not use that older directory or its staging commands. This repository contains docs/ with the approved Census Observatory, all three architectures, original artwork, validated statistics, full downloads, reproducibility materials, bilingual UI, visible APA citation and Updates. All previously published docs paths are retained; updated application files have verified successors, and old standalone downloads remain accessible at their existing paths.

The accepted academic release and its corrections are unchanged. This candidate only adapts publication metadata/documentation, retains legacy files, declares Git LFS paths and supplies hosting/verification code. No statistics, geography, interfaces or scientific definitions are reconstructed or redesigned. The root opens the Observatory directly.

## Rights distinction

See rights/FILES.csv for every app path, prior-publication status, SHA-256 and specific SDSN relationship. Direct polygons, mixed archives, mapping scope and statistical facts are distinct categories. See rights/ARCHIVE_MEMBERS.csv for exact mixed-package members and rights/EVIDENCE.csv for documented evidence and its limits. Prior publication is not proof of authorization. All assets remain in the offline candidate; unrelated 339/AMC data, code, art and functions were not removed because of T20.

Applicable SDSN redistribution rights and the supervisor's publication authorization are documented. Before the human push, confirm the remaining private hosting settings in HOSTING.md. The permission record belongs outside the public Git tree, in the local handover Work directory; never commit private correspondence, credentials or tokens. The pre-push check does not adjudicate a license: it requires actual evidence references and the supervisor's recorded decision. No self-generated technical PASS clears T20.

## Publication workflow

1. The source-license evidence and supervisor release authorization are recorded. Confirm only the remaining Vercel Root Directory, production branch and GitHub LFS capacity before the human push. See HOSTING.md.
2. Update docs/release_history.json in ES/EN and docs/CHANGELOG.md with each outgoing change. Run `python -B tools/sync_release_notes.py`; this regenerates the embedded history and refreshes existing manifests. New assets or scientific scope require explicit inventory review.
3. Run `python -B tools/check_updates.py` and `python -B tools/verify_publication.py`. These technical checks do not publish anything.
4. Stage the explicit release paths, preserve the executable hook bit, and run both verifiers with --staged. Check `git lfs ls-files`, staged sizes and pending changes. The .githooks/pre-push hook checks rights first, then notes, and finally delegates authorized payload uploading to `git lfs pre-push`.
5. Only the human creates the release commit/tag and pushes main and v1.1.0. No force push, reset, clean, repository reinitialization or history rewriting is used. Exact verified-path PowerShell commands are supplied in the external handover.

After a human push, check remote commit/tag refs and the Vercel build result. Reopen all three architectures, citation/Updates, maps and downloads on the public domain. Do not claim deployment success from a Git push alone.
