# Scientific distribution and hosting assessment

Checked 2026-12-06. Candidate only; no upload, new remote tag, deployment,
subscription or payment has been performed. Production v1.1.0 remains unchanged.

The proposed provider is GitHub Releases in `Favioleiva/BoliviaQuarcs`.
There are 2,264 preserved scientific/legacy files in 20 directory-based release
groups. The largest groups have 643 assets. Original basenames are retained,
including standalone CSV, GeoJSON and Parquet routes. Files are not redirected to
replacement ZIPs. Existing ZIP bytes and archive members are preserved.

GitHub documents a maximum of 1,000 assets per release, each smaller than 2 GiB,
without a total release-size or bandwidth quota. The proposed groups and files
fit those limits. This is a documented service policy, not a guarantee of account
availability, reliability or future pricing. [GitHub release limits](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

The release manifest gives versioned URLs, SHA-256 values and exact local paths.
Use draft releases for preparation, then publish the scientific releases with
immutability enabled and verify the resulting `immutable` property. Draft links
require authentication and cannot pass anonymous-download tests. Immutability
locks assets and tags after publication; prepare all assets before publishing.
The repository setting has not been verified or changed by the agent.
[Immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases).

The candidate uses 206 redirect rules plus one cache-header rule, below the
documented 2,048 route limit. The static runtime contains about 2,590 files,
below the CLI limit of 15,000 source files. Its approximately 71 MB source/output
is below the documented 100 MB Hobby CLI upload limit. Git-integrated deployment
is distinct from CLI upload; the selected project's account configuration and
isolated deployment still require verification. No functions or paid storage
service are introduced. [Vercel limits](https://vercel.com/docs/limits).

Existing Git history and seven LFS payloads remain protected. Externalizing the
working-tree downloads does not delete historical LFS storage or prior usage.
GitHub documents metered LFS storage/bandwidth and plan allowances; the owner's
other repositories, remaining allowance and spending settings are unverified.
Do not infer that the existing LFS charges disappear or activate overage billing.
[Git LFS billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs).

Failure modes: missing/unpublished releases; wrong asset names or content types;
changed assets in a mutable release; rate limiting; provider outages; incorrect
Vercel Root Directory or redirects; a browser returning an HTML login/error page;
or scientific URLs resolving to mixed versions. These require actual anonymous
HTTP, hash and browser checks before production switching. CORS is not required
for ordinary navigated anchor downloads; any cross-origin JavaScript fetch would
need a separate CORS test. Cross-origin filename and Content-Disposition behavior
remain a real-host validation item.

The offline assembler uses the original public release and the versioned manifest.
It needs no GitHub, Vercel or other proprietary account. A scientific release still
occupies storage and consumes transfer at its new host: the small runtime is not
a claim that the complete scientific resource shrank to 71 MB.

No-cost assessment: the design uses documented unmetered Release asset distribution
and a small static deployment within the public limits. It activates no paid
feature. Private plan settings, current aggregate usage, release-immutability
setting and any account-specific billing exposure remain PENDING_EXTERNAL.
