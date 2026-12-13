<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Z-Pinch Core — README
-->

<div align="center">
  <img src="docs/assets/repo_header.png"
       alt="Axial current and circumferential field arcs identify a Z-pinch.">
</div>

# SCPN Z-Pinch Core

[![CI](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/ci.yml)
[![CodeQL](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/codeql.yml)
[![Pre-commit](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/pre-commit.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/pre-commit.yml)
[![Security audit](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/security-audit.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/security-audit.yml)
[![Docs](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-z-pinch-core/actions/workflows/docs.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/anulum/scpn-z-pinch-core/badge)](https://scorecard.dev/viewer/?uri=github.com/anulum/scpn-z-pinch-core)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24960227.svg)](https://doi.org/10.5281/zenodo.24960227)
[![License: AGPL-3.0-or-later](https://img.shields.io/badge/License-AGPL--3.0--or--later-blue.svg)](LICENSE)
[![Commercial license available](https://img.shields.io/badge/Commercial_license-available-success.svg)](mailto:protoscience@anulum.li?subject=SCPN%20Z-Pinch%20Core%20Commercial%20License)
[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/anulum)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-anulum-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/anulum)

Governed device-family repository for Z-pinch fusion systems within the
SCPN Reactor Systems Research Group. This repository is the designated
owner of device-level truth for the two Z-pinch configurations of the SCPN
Phase Orchestrator reactor registry: `z_pinch` (axial-current pinch) and
`sheared_flow_z_pinch` (flow-stabilised axial-current pinch).

**Evidence maturity: `computational_prototype`** (per-capability; ADR 0002).
Five capabilities are implemented: the device configuration model —
validated parameter objects with documented consistency estimates,
canonical serialisation, and a data-only SPO registry pin
(evidence: `VALIDATION.md#device-configuration-model`); the
diagnostic and clock semantics model — synthetic channel and clock
declarations aligned fail-closed with the pinned SPO observability
catalogue (ADR 0003, evidence:
`VALIDATION.md#diagnostic-and-clock-semantics`); and the level-0
device physics — four cited closed-form models (Bennett equilibrium,
ideal-MHD growth estimates with the Kadomtsev criterion, the
Shumlak-Hartman sheared-flow criterion, the Pease-Braginskii current)
evaluated on the validated configuration, with optional native kernels
proven bit-exact against the Python floor (ADR 0005, evidence:
`VALIDATION.md#level-0-device-physics`); the device 3D model — a
validated coaxial device geometry tessellated deterministically into
closed triangle meshes of six analytic bodies, exported as binary STL and
glTF 2.0 binary, composed on the shared geometry kernels of
`scpn-reactor-kernels` pinned by commit and inventory digest and proven
bit-exact against that library's native module (ADR 0006 and ADR 0007,
evidence: `VALIDATION.md#device-3d-model`); and the device CAD model —
the same six bodies as B-rep solids built by the pinned OpenCASCADE
kernel through the library's `cad` group, checked fail-closed against the
analytic closed forms, exported as a normalised deterministic STEP file
whose digest the model record carries with the back-end versions (ADR
0008, evidence: `VALIDATION.md#device-cad-model`, consumer contract
`docs/DEVICE_3D_MODEL_CONTRACT.md`). No parameter set or
channel describes any real machine or diagnostic; the claim inventory
is empty and verified by the domain validator.

## Scope

This repository owns, for the Z-pinch device family:

- the analytic device physics models: closed-form and 0-D models from the
  z-pinch literature evaluated on the validated configuration (no solver
  code, no FUSION seam);
- the device geometry and its 3D model: the coaxial mechanical envelope
  (electrodes, acceleration and assembly regions, chamber, end walls) and
  the deterministic analytic-surface model derived from it, with open-format
  exports, plus the B-rep CAD model of the same bodies with a
  normalised deterministic STEP export (no engineering property carried);
  the tessellation, mesh, export and CAD kernels themselves are the shared
  kernel library's, pinned here, not owned here;
- the device boundary: plant and experiment truth, shot lifecycle, and
  configuration policy for linear plasma columns confined by the azimuthal
  magnetic field of their own axial current, including the classical
  equilibrium (Bennett-type pressure balance), the dominant
  sausage/kink instability structure, and sheared-axial-flow
  stabilisation as the family's second registry configuration;
- pulsed-power driver semantics at device level (capacitor banks, pulse
  lines, electrode assemblies) as configuration facets;
- diagnostic semantics, reference frames, and clock identity declarations;
- actuator-response model boundaries and the declared safety envelope;
- the device-owned CONTROL adapter specification;
- the binding to the SCPN Phase Orchestrator reactor registry
  (version `1.0.0`, digest
  `786d9542ce76c56dd7748fa948b17efed6c073525e527ce90e6d5e29a2d00090`);
- the machine-readable domain manifest `reactor-domain.json` and the derived
  Studio portfolio descriptor (integration state `not_federated`).

## Explicit exclusions

- **Theta pinch** (azimuthal induced current, axial field compression):
  `SCPN-THETA-PINCH-CORE`.
- **Dense plasma focus** (coaxial-gun rundown and focus dynamics):
  `SCPN-DENSE-PLASMA-FOCUS-CORE`.
- **Magnetised liner inertial fusion** (MagLIF-class premagnetised,
  preheated liner implosion): `SCPN-MIF-MAGLIF-CORE`.
- **Reversed-field pinch** (toroidal relaxed-state confinement):
  `SCPN-RFP-CORE`.
- **Solver mathematics and validation evidence**: `SCPN-FUSION-CORE` until
  an exact surface passes the reactor family migration gate; no solver code
  exists in, or was copied into, this repository.
- **Typed signal semantics and comparability**: `SCPN-PHASE-ORCHESTRATOR`
  (review-only output; never actuation).
- **Control admission and action formation**: `SCPN-CONTROL` is the sole
  software authority that forms an admitted `ControlAction`.
- **Machine protection**: independent systems retain the final veto.
- **Portfolio presentation, identity, entitlement, and execution gating**:
  `SCPN-STUDIO`.

## Non-claims

This repository is not machine-ready, not safety-certified, and not
reactor-ready. It contains no implemented solver, no controller, no
experimental correlation, no dataset, and no published artefact; the
level-0 analytic models, the analytic-surface device 3D model, the B-rep
CAD model of the same synthetic design and their
timing benchmarks are computational prototypes, not validated performance,
confinement or engineering claims, and no parameter set describes or
validates any real machine. Electrode-geometry, driver-class, and fuel-cycle
choices are configuration facets, not separate claims. No capability has reached any
evidence-maturity state beyond `computational_prototype`.

## Installation

The package needs Python 3.12 or later. It is installed from this
repository; it is not on PyPI yet.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install "scpn-z-pinch-core @ git+https://github.com/anulum/scpn-z-pinch-core.git@v0.1.0"
```

The kernel library comes with its `cad` extra, so the B-rep geometry and
STEP export are part of every installation; they need the host's OpenGL
utility library (`libglu1-mesa` on Debian and Ubuntu).

For an environment whose every download is checked against a hash, install
from a checkout of the release tag. The build back-end comes from its own
hash-locked set first. The kernel library's `cad` closure is part of the
hash-locked development set CI installs, so that set comes next with the
kernel archive, and both packages are built without build isolation, so
pip fetches nothing unhashed:

```bash
git clone --branch v0.1.0 https://github.com/anulum/scpn-z-pinch-core.git
cd scpn-z-pinch-core
python -m pip install --require-hashes -r requirements-build.txt
python -m pip install --no-build-isolation --require-hashes -r requirements-dev.txt -r requirements-kernels.txt
python -m pip install --no-build-isolation --no-deps .
```

## Quick start

Validate a synthetic sheared-flow Z-pinch configuration and evaluate the
level-0 Bennett equilibrium of its deuterium column: the temperature at
which the pinch's own field balances the plasma pressure for the declared
current and line density, with equal ion and electron temperatures. The
parameter set describes no real machine; the registry pin is the one this
repository binds to.

```python
from scpn_z_pinch_core import configuration_from_record
from scpn_z_pinch_core.physics import DEUTERON_MASS_KG, bennett_equilibrium

record = {
    "identifier": "sheared_flow_z_pinch",
    "column": {"column_radius_m": 0.005, "column_length_m": 0.5},
    "discharge": {"peak_current_ma": 0.1, "ion_line_density_per_m": 1.0e18},
    "flow_shear_per_s": 1.0e6,
    "registry": {
        "version": "1.0.0",
        "digest_sha256": "786d9542ce76c56dd7748fa948b17efed6c073525e527ce90e6d5e29a2d00090",
    },
}
configuration = configuration_from_record(record)
print(configuration.digest_sha256())
equilibrium = bennett_equilibrium(
    configuration.column, configuration.discharge, ion_mass_kg=DEUTERON_MASS_KG
)
print(f"Bennett temperature {equilibrium.temperature_ev:.0f} eV")
```

It prints the configuration digest and the Bennett temperature:

```text
4db271bd559d26648b025cac3c3d24d89acd9e5891eb6fac6c1e3ebbe889beca
Bennett temperature 1560 eV
```

`tests/test_readme_quick_start.py` runs this example and compares its output
with the text above.

## Architecture

The five-surface boundary and the position of this repository in the SCPN
ecosystem are defined in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and
fixed by
[`docs/adr/0001-repository-boundary.md`](docs/adr/0001-repository-boundary.md).
The threat model is in [`docs/THREAT_MODEL.md`](docs/THREAT_MODEL.md); the
CONTROL adapter contract is in
[`docs/CONTROL_ADAPTER_SPECIFICATION.md`](docs/CONTROL_ADAPTER_SPECIFICATION.md).

## Validation

Every gate currently active in this repository is listed in
[`VALIDATION.md`](VALIDATION.md). For a local change, select the relevant
module tests and checks:

```bash
make lint        # ruff check + ruff format --check
make typecheck   # mypy --strict src tools tests benchmarks conftest.py
make validate    # domain manifest, descriptor, inventory, and workflow checks
make docs        # Markdown encoding and relative-link checks
.venv/bin/pytest -q tests/test_preflight.py
```

The full `make test` target measures `src/` and `tools/` at 100 % statement
and branch coverage, matching CI. Run the full suite and `make preflight`
before an explicitly requested push. Native changes also require the
applicable crate and parity checks listed in `VALIDATION.md`; `make rust`
runs formatting, Clippy with warnings denied, rustdoc and crate tests.

## Security

See [`SECURITY.md`](SECURITY.md) for the supported states and the private
reporting route (<protoscience@anulum.li>).

## Licensing

AGPL-3.0-or-later for the public repository, with a commercial licence
available (see [`NOTICE.md`](NOTICE.md)). Licence texts are under
[`LICENSES/`](LICENSES/); machine-readable licensing metadata follows
REUSE 3.x (`REUSE.toml`).

## Citation

Citation metadata is provided in [`CITATION.cff`](CITATION.cff). Every release
is archived on Zenodo under the concept DOI
[10.5281/zenodo.24960227](https://doi.org/10.5281/zenodo.24960227), which always
resolves to the latest version. The source archive of version 0.1.0 has the
version DOI [10.5281/zenodo.24960228](https://doi.org/10.5281/zenodo.24960228).

<p align="center">
  <a href="https://www.anulum.li">
    <img src="docs/assets/protoscience_logo.png" height="44" alt="PROTOSCIENCE">
  </a>
  <br><br>
  <a href="https://www.anulum.li">
    <img src="docs/assets/anulum_logo.png" height="70" alt="ANULUM">
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.anulum.li">
    <img src="docs/assets/fortis_studio_logo.jpg" height="70" alt="Fortis Studio">
  </a>
  <br>
  <em>Developed by <a href="https://www.anulum.li">ANULUM</a> / Fortis Studio under PROTOSCIENCE</em>
</p>

## Text and data mining reservation

The rightsholder, Miroslav Šotek (ANULUM), expressly reserves the use of the
works in this repository for text and data mining, including the collection of
this content for, and its use in, training, fine-tuning or evaluating machine
learning and artificial intelligence models, in accordance with Article 4(3) of
Directive (EU) 2019/790 and the national provisions transposing it.

No permission for such use has been granted beyond what the licence in
`LICENSE` grants. This reservation does not change that licence: uses the
licence permits remain permitted on its terms, including its attribution and
share-alike conditions.

Reservation made on 2026-10-19. Requests for permission: contact the
rightsholder through the contact listed in this repository.
