<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Z-Pinch Core — CHANGELOG
-->

# Changelog

## [Unreleased]

### Changed

- Workflow commands longer than the YAML line limit are split with a line
  continuation; what runs is unchanged.
- Markdown and TOML files follow the new linters: table separator rows carry
  spaces; e-mail addresses are autolinked; the NOTICE title is a heading;
  repeated `Added` and `Changed` lists within a release section are one list (no
  entry changed); TOML comments are aligned (`pyproject.toml`; the data are
  unchanged).
- The brand marks are those of the owner's 2026-12-08 brand kit: their
  metadata is the shared house set (title, author, description, copyright
  and licence, and the kit's name) instead of the editing tool's entries;
  the image data is unchanged, and every digest pin follows the new bytes.
- The XMP sidecar of the README artwork (`docs/assets/repo_header.xmp`)
  drops one subject entry and the source digests of the private master
  illustration and emblem; it keeps the title, the description, the
  remaining subjects, the image digest, the type and the format.
- The generated header figures (`docs/assets/repo_header_*.png`) carry the
  house metadata set (title, author, description, copyright and licence, and
  a comment naming the collection and the repository) instead of the
  plotting library's name; the pixel data and every other chunk are
  unchanged. `docs/assets/generate_header.py` writes the same set and drops
  that name.
- The metadata of `docs/assets/repo_header.png` is the house set (title,
  author, description, copyright and licence, and a comment naming the
  collection and the repository) instead of the tool and provenance text it
  carried; the pixel data and every other chunk are unchanged.

### Added

- Supply-chain and CI hardening: every workflow job starts with the pinned
  egress-hardening step; the security audit scans every requirements lock
  with osv-scanner and runs the repository's own Semgrep rules
  (`.semgrep.yml`) in a digest-pinned container without network; pull
  requests get a dependency review. `tests/test_ci_hardening.py` keeps the
  arrangement in place.
- Lint hooks for YAML (yamllint), Markdown (markdownlint-cli2) and TOML
  (taplo), and a conventional-commit form check at commit-msg beside the
  trailer check.
- `SECURITY-INSIGHTS.yml`, an OpenSSF Security Insights 2.2.0 document of the
  reporting route, the owner, the licence, the linked policies, the security
  tools the workflows run and the release distribution points, and
  `MAINTAINERS.md` with the bus factor (one).
  `tests/test_security_insights.py` binds every fact the document states to
  the repository, and the surface table enrols the new file.
- The Zenodo archive of release 0.1.0 in the README and the citation file:
  a DOI badge for the concept DOI `10.5281/zenodo.24960227`, a citation paragraph naming
  the concept and version DOIs, and both DOIs in `CITATION.cff` (`doi` holds
  the concept DOI, as in the group's other cores).
- The OpenSSF Scorecard badge, now that the Scorecard workflow publishes its
  result.

## [0.1.0] - 2026-12-08

### Fixed

- `build_device_cad` raises `CadUnavailableError` when the CAD back-end is
  missing, as documented; it previously re-raised it as `DeviceGeometryError`.

### Added

- Installation and quick-start sections in the README; a test runs the
  example, compares its output with the README text, checks that every
  install command names the tag of the declared version and that the
  hash-locked install builds without build isolation after the build lock.
- `tools/check_commit_trailers.py --audit-range REV_RANGE` checks the
  messages of existing commits read-only with the commit-msg rules; exit `2`
  when the range cannot be read.
- README badge block for the evidence this repository has earned: the CI,
  CodeQL, pre-commit, security-audit and docs workflows on `main`, the
  AGPL-3.0-or-later licence, the commercial licence route and GitHub
  Sponsors, bound by a contract test; unearned services stay forbidden.
- An installed-wheel job in the required CI gate: the wheel is built
  without build isolation from hash-locked `setuptools` and `wheel`
  (`requirements-build.txt`), installed into a clean environment with the
  locked dependencies and exercised from outside the checkout by
  `tools/installed_package_check.py`.

- Device CAD model (`src/scpn_z_pinch_core/geometry/cad.py`, capability
  `device_cad_model`, ADR 0008): the six device bodies as B-rep solids
  built by the pinned OpenCASCADE kernel through the shared library's
  `cad` group (kernels `cad_brep_solids`, `cad_step_export`,
  `cad_faceting`), a canonical `DeviceModelCAD` record
  (`scpn.z-pinch-cad-model.v1`) with per-body fail-closed evidence
  (B-rep against analytic closed forms within `1e-9`, faceting within the
  declared deflection and polygon-deficit bounds against the analytic
  reference mesh), a normalised deterministic STEP export written by
  `write_step` and digested into the record with the back-end versions,
  and a standard-conformant benchmark
  (`benchmarks/device_model_cad.py`). The kernel-library pin moves to the
  commit carrying the `cad` group; the dependency gains the `cad` extra;
  the CI gains a `cad` job.
- Native surface documentation gate: the crate denies `missing_docs`,
  `missing_debug_implementations` and `unsafe_code` plus the rustdoc
  link and code-block lints, and `cargo doc --no-deps --features python`
  runs in the local `rust` gate and the hosted `rust` job; the two
  public constants carry their rustdoc.

- Device 3D model (`src/scpn_z_pinch_core/geometry/`), the fourth
  implemented capability at `computational_prototype` (ADR 0006): a
  validated coaxial `DeviceGeometry` (electrodes, acceleration and
  assembly regions, chamber, end walls) with canonical digest and strict
  parser; a vendored deterministic unit circle (polynomial sine/cosine
  with exact symmetry) so every vertex is bit-exact across backends;
  solid-cylinder and annular-tube tessellation; a closed-mesh contract
  (`TriangleMesh`: closure and orientation validation, signed volume,
  surface area, canonical bytes, SHA-256); the composed `DeviceModel3D`
  record (`scpn.z-pinch-3d-model.v1`) with a pinned reference digest;
  binary STL and glTF 2.0 binary exports with the consumer contract
  `docs/DEVICE_3D_MODEL_CONTRACT.md`. Native kernels in `rust/src/geometry/`
  reproduce every vertex, face and measure bit for bit, proven by parity
  tests; a standard-conformant benchmark (`benchmarks/device_model_3d.py`)
  with a committed local artefact and a `docs/benchmarks.md` section. The
  manifest declares the capability and the owned domain
  `device_geometry_and_3d_model` with the non-claims reworded; descriptor
  and inventory regenerated; the envelope fixture regenerated for the new
  `manifest_sha256` (plan bytes unchanged). Gates: the `rust` CI job runs
  the geometry parity file and a second benchmark smoke; `mypy` resolves
  the shared test fixtures module.

- Level-0 device physics (`src/scpn_z_pinch_core/physics/`), the third
  implemented capability at `computational_prototype` (ADR 0005): the
  Bennett equilibrium with its profiles, field, enclosed current and
  Alfvén quantities; ideal-MHD growth-rate estimates with the Kadomtsev
  m=0 criterion in closed form on the Bennett profile; the
  Shumlak-Hartman sheared-flow criterion; the Pease-Braginskii current
  in the published closed form with NRL formulary coefficients; and a
  canonical `Level0PhysicsRecord` with explicit `ModelInputs`. Native
  kernels (`rust/`, crate `scpn-z-pinch-rs`, optional distribution
  `scpn-z-pinch-native`) reproduce every value bit for bit, proven by
  parity tests; a standard-conformant benchmark
  (`benchmarks/level0_physics.py`) with a committed local artefact and
  `docs/benchmarks.md`. The manifest declares the capability and the
  owned domain `analytic_device_physics_models`; descriptor and
  inventory regenerated; the envelope fixture regenerated for the new
  `manifest_sha256` (plan bytes unchanged). Gates extended: `mypy` scope
  includes `benchmarks/`, a `rust` CI job runs the crate gates, parity
  and a benchmark smoke, `make rust` locally.

- Diagnostic-plan depth: per-channel signal inventories, frame
  transformations with a fixed kind-admissibility table and connectivity
  rule, and a clock topology partitioning the physical clocks into rooted
  domains with a star of relations to the reference root. Envelope
  `scpn.reactor-diagnostic-plan-envelope.v1` bumped to `1.2.0`; the
  fixture is regenerated from the public surface and re-pinned. All new
  members are declarations: no observation, phase, mapping, or control
  authority is created.
- Local gate parity with the wider ecosystem: the pre-commit chain now
  also runs REUSE licensing compliance and a typographical checker
  (`_typos.toml` carries the deliberate reactor vocabulary), and adds
  the upstream YAML, TOML, large-file and private-key guards. Licensing
  and spelling were previously verified only in hosted CI, so a broken
  REUSE annotation — including the aggregate annotation that covers the
  binary header images — could reach a push before being caught.
- Generated repository header artwork: `docs/assets/generate_header.py`
  renders three deterministic 1280x640 images from the repository's own
  domain surface (the pinch column used by the README, the
  static-versus-sheared class split, and the Bennett window gate).
- Modular hosted-workflow surface per the ecosystem workflow-modularity
  standard: `ci.yml` reduced to a coordinator with a stable fail-closed
  `gate` job, single-responsibility reusable workflows for static
  analysis/repository policy and for tests, a versioned machine-readable
  inventory (`.github/workflow-inventory.json`,
  `scpn.workflow-inventory.v1` `1.0.0`), and a fail-closed modularity
  guard (`tools/audit_workflows.py`) enforced locally (preflight gate,
  pre-commit hook) and in hosted CI. The duplicate documentation-links
  step was removed from the CI chain; `docs.yml` remains the single
  owner of documentation validation.

- Typed reference frames, clock synchronisation relations (synthetic
  bounds only; no correlation evidence claimed), and per-channel
  acquisition windows and element counts in the diagnostic model;
  hardened decoders (recursive exact-key, duplicate-member, and
  byte-canonical refusal in both codecs); envelope `1.1.0` adding
  `manifest_sha256` over the committed canonical `reactor-domain.json`
  (fixture regenerated; byte hash re-pinned in tests).

- Portable diagnostic-plan envelope
  (`src/scpn_z_pinch_core/plan_envelope.py`,
  `scpn.reactor-diagnostic-plan-envelope.v1` version `1.0.0`): a
  producer-owned, canonically serialised wrapper carrying project
  identity, exact owned configurations, capability and maturity,
  synthetic/review-only/non-actuating statements, both SPO registry
  pins, the inner plan's SHA-256, the producer revision, and fixed
  no-observation/no-control non-claims; strict parsers refuse unknown,
  duplicate, and non-finite members, and an immutable committed fixture
  exercises the exchange end to end.

- Diagnostic and clock semantics model
  (`src/scpn_z_pinch_core/observability.py`), the second implemented
  capability at `computational_prototype`: frozen clock, channel,
  deferral, and plan objects aligned fail-closed with the pinned SPO
  observability-profile catalogue (candidate applicability, carrier
  admissibility, exact class-fixed evidence vocabularies, clock-kind
  compatibility, Nyquist and event-timing bounds); cited advisory band
  and timing checks; canonical serialisation with SHA-256 digests and
  strict NaN-rejecting round-trip parsing (design record
  `docs/adr/0003-diagnostic-clock-semantics.md`).

- Device configuration model (`src/scpn_z_pinch_core/`), the first implemented
  capability at `computational_prototype`: validated frozen parameter
  objects with device-specific invariants and documented, cited
  consistency estimates; canonical serialisation with SHA-256 digests
  and strict NaN-rejecting round-trip parsing; a data-only pin to the
  SPO reactor registry; and the reactor-domain validator branch
  enforcing populated capability inventories with the ADR 0002
  evidence-maturity ceiling rule (design record
  `docs/adr/0002-device-configuration-model.md`).

- Architecture-only repository scaffold: governance, security, licensing,
  REUSE metadata, contribution and support policies, and citation metadata.
- Machine-readable domain manifest `reactor-domain.json` binding the project
  to SCPN Phase Orchestrator reactor registry `1.0.0`
  (configurations `sheared_flow_z_pinch`, `z_pinch`).
- Device-owned CONTROL adapter specification and threat model.
- Derived Studio portfolio descriptor (`not_federated`) and generated
  capability inventory (zero implemented capabilities).
- Validation tooling: domain-manifest validator, descriptor derivation and
  inventory generation with drift checks, and a fail-closed preflight
  orchestrator, each with statement- and branch-complete tests.
- Continuous-integration, code-scanning, security-audit, documentation,
  SBOM, pre-commit, and Scorecard workflow definitions (read-only
  permissions; no publication or deployment workflows).

### Security

- `configuration_from_bytes` and `geometry_from_bytes` refuse duplicate JSON
  members and any document that is not byte-for-byte the canonical
  serialisation, as the diagnostic-plan and plan-envelope parsers already
  did; a duplicate member was resolved last-wins.
- All four public parsers report JSON nested deeper than the decoder can
  follow as their own error type; a `RecursionError` previously escaped
  them. Property and fuzz tests cover arbitrary bytes, single-byte
  mutations, field substitutions and overflowing number literals.

### Changed

- The README opens with the group's illustrated header image, described by
  `docs/assets/repo_header.xmp`, carries the Buy Me a Coffee badge beside
  GitHub Sponsors and closes with the PROTOSCIENCE, ANULUM and Fortis Studio
  logos. The owner's brand marks are in `docs/assets/brand/` under
  `LicenseRef-Owner-Supplied-Emblem`, each pinned by SHA-256 in
  `tests/test_brand_marks.py`. `docs/assets/generate_header.py` no longer
  writes `repo_header.png`.
- The development and audit tools move to cyclonedx-bom 9.0.2, reuse 6.3.0,
  ruff 0.17.6, mypy 2.4.1, pytest 9.2.0, coverage 7.18.0, hypothesis
  6.170.29, PyYAML 6.0.4, types-PyYAML 6.0.12.20261206 and maturin 1.16.0,
  with every lock regenerated; the code-scanning, Scorecard and Go set-up
  actions and the reuse and typos hooks move to their newest releases, and
  the Scorecard workflow publishes its result.
- The Pease-Braginskii coefficients name what the 2019 NRL Plasma Formulary
  prints: `1.03e-2 Z ln Lambda T^-3/2` ohm centimetre is the transverse
  Spitzer resistivity (page 29), the right one for an axial current across
  the azimuthal self-field, not the parallel one the docstrings named; the
  bremsstrahlung coefficient is equation 30 on page 58 and the closed form is
  Klir's equation 2.20 on printed page 29. No value changes.
- `MU0` documents its convention: the pre-2019 SI value `4 pi x 10^-7` H/m
  used by the cited pinch literature, about `5.4 x 10^-10` relative below
  CODATA 2018 and `1.3 x 10^-10` above CODATA 2022; the native crate no longer
  calls it exact in today's SI. The proton and deuteron masses name their
  edition, CODATA 2018, and the offset to CODATA 2022. No value changes;
  tests bind each convention.
- `scpn_z_pinch_core.observability` is now a package with one module per
  responsibility — vocabulary, catalogue binding, frames, clocks, signals and
  channels, plan composition, record parsing — behind the unchanged public
  import path. The 34 public names, canonical plan bytes and refusal
  behaviour are unchanged.
- The documentation gate reads only files git would publish, so a
  git-ignored private tree is never link-checked. Hooks without their own
  stage list run before a commit and before a push only; commit-msg runs the
  trailer guard alone.
- Local and hosted gates check the same cohorts: `conftest.py` joins the
  typed cohort everywhere and `make validate` runs the workflow audit. A parity
  test binds the make targets and the preflight plan to the hosted workflows,
  and an enrollment test maps every tracked file — including the native crate
  and the benchmarks — to exactly one gated surface.
- Install every CI dependency from hash-locked requirement sets with
  `--require-hashes`: the development toolchain, the audit and inventory
  tools, and the first-party kernel library by source-archive digest at the
  commit pinned in `pyproject.toml`. `make lock` regenerates the sets; the
  package itself installs with `--no-deps`. Toolchain, action and
  interpreter pins move to their newest releases.

- Describe the analytic triangle-mesh and B-rep CAD device models
  consistently across API documentation and consumer contracts.
- The device 3D model consumes the shared geometry kernels of
  `scpn-reactor-kernels` instead of carrying copies (ADR 0007): the unit
  circle, the tessellation primitives, the closed-mesh contract and the
  STL/GLB serialisers with their native mirrors are removed from
  `src/scpn_z_pinch_core/geometry/` and `rust/src/`; `model.py` composes
  the six bodies on the library's primitives (the mesh type of every body
  is the library's `TriangleMesh`; the library's segment refusal is
  re-raised as `DeviceGeometryError`) and `export.py` keeps only the
  device-side provenance (`glb_extras`) handed to the library serialisers.
  The library is the one runtime dependency, pinned to a commit object in
  `pyproject.toml`; the manifest records the same commit, the library's
  kernel-inventory digest and the consumed kernel identifiers in a new
  optional `kernel_library` block enforced by the validator, and declares
  the excluded domain `shared_physics_geometry_and_numerics_kernels`
  (owner `SCPN-REACTOR-KERNELS`). Parity of the device model is proven
  body by body against the library's native module; the crate
  `scpn-z-pinch-rs` carries physics only; the 3D-model benchmark measures
  the library's floor against the library's native kernels with a
  regenerated local artefact. Public surface: the library symbols
  (`TriangleMesh`, `unit_circle`, `MIN_SEGMENTS`, `SEGMENT_MULTIPLE`) are
  no longer re-exported; `glb_extras` is added. Exported bytes change in
  the binary STL header and the glTF `asset.generator` only; model and
  mesh digests are unchanged. Descriptor and inventory regenerated; the
  envelope fixture regenerated for the new `manifest_sha256` (plan bytes
  unchanged). CI installs the package with its pinned dependency and
  builds both native modules for the parity job.

- Studio portfolio descriptor schema ratified at version 1.1.0 after
  downstream review, before any consumer adoption (1.0.0 superseded
  unconsumed): canonical JSON Schema published in-repository with a strict
  unknown-field policy, explicit source repository, nullable lifecycle
  evidence pointer, nullable versioned control-intent reference, ratified
  capability item shape, and a machine-protection object (independent
  final-veto owner with availability `not_assessed`) replacing the former
  boolean flag.
