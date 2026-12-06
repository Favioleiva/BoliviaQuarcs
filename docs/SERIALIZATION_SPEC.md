# Bolivia C16 lossless transport, version 1

Application candidate: 1.1.1. Scientific data: unchanged original identifiers,
including 1.1.0-rc.5. Input: the public v1.1.0 tag at
`9e7f0d1b3b241271a770cdf6e1aecc9af8690934`.

The loader requests `runtime/v1/index.json`, whose schema is
`bolivia-c16-index-v1`. Each original operational block route maps to a new,
content-addressed block filename, SHA-256, byte count and row count. Original
research routes continue to identify the original files, never this new format.

A `bolivia-c16-columns-v1` block contains unchanged top-level `metadata`, the
original ordered `columns`, retained row `length`, and one vector per column.
For a vector, exactly one of these representations applies:

| Representation | Meaning |
| --- | --- |
| `{"c": value}` | Repeat an identical typed value for every row. |
| `{"v": [values...]}` | Original values in row order. |
| `{"d": [dictionary...], "i": [indices...]}` | Zero-based indices into an exactly typed value dictionary. |
| `{"r": [[length,value],...]}` | Consecutive exact repetitions; lengths must be positive integers. |
| `{"p": [period...]}` | Repeat an exactly observed sequence to the declared row count; no arithmetic inference. |
| `{"s": "sha256"}` | Read that vector from `columns/{sha256}.json`; verify its SHA-256 before decoding. |

The encoder selects the shortest canonical JSON representation, with serialized
bytes as the deterministic tie breaker. Shared vectors must have identical full
serialized bytes; equality of statistical meaning is insufficient. The decoder
checks schema, column dimensions, dictionary presence/index bounds, periods,
run lengths, SHA-256 and final row counts. Unsupported or corrupt input throws an
explicit error. Shared columns are fetched on demand and retained in a bounded
128-entry cache. The accepted frontend retains its eight-block cache.

No numeric conversion, rounding, float32 storage, recalculated rates, inferred
zeros or new observations occur. JSON numbers retain their original Python numeric
type during encoding; JavaScript consumes binary64 numbers exactly as before.
The independent verifier checks binary64 bit patterns, including negative zero,
and recursively checks metadata, keys, row order and field types. The actual
browser verifier uses `Object.is` for scalar equality. Original fixed-width
geographic IDs remain strings. Source data arrays have explicitly checked arity;
no missing key is manufactured from a shorter row.

Runtime projection retains EXTENDED territorial rows (all public years for
290 AMC; 1992 onward for 339/343), NATIVE national rows, and all original
historical-supported-reference metadata. STRICT, native research blocks,
non-selectable blocks and 1976 municipal research rows remain byte-identical
scientific downloads. The preservation matrix records their original route and
hash. Public catalog, availability, geography, scientific formulas, scales,
color calculations, rankings and charts are unchanged.

The frontend changes are confined to the data loader, application version,
explicit absolute/relative download URL handling, decoder script inclusion,
release notes and deployment preflight/manifests. New transport files are additive
to the original research distribution. SHA-256 pins establish integrity; a
versioned GitHub URL becomes immutable only when the published release is verified
as immutable. Planned URLs remain unverified until public HTTP checks finish.
