# Repository audit (Lot 0)

I audited `main` at `80f3a4a` and `coordination/rook-protocol` at `99fde8b`. I prepared this audit with AI assistance.

## Observed state

- `main` contains governance and architecture documents, a `.gitignore` and the GPL-3.0 license text.
- It contains no application code, tests or CI configuration. Nothing described in my architecture documents is implemented yet.
- `coordination/rook-protocol` adds coordination and ALF delivery files that are not merged into `main`.
- My project documents consistently state GPL-3.0-only.

## Inconsistencies I found

| Topic | Finding | Resolution |
|---|---|---|
| Desktop UI | `CONTRIBUTING.md` names PySide6; the scope and architecture documents call it a candidate. | [ADR-0002](../adr/0002-desktop-ui-pyside6.md) |
| Scope | The roadmap stops at a narrow MVP, while I now intend to build the whole platform. | `ROADMAP.md` reorganised into lots |
| Platforms | The documented target is Windows 11; `CONTRIBUTING.md` also names Linux. | Windows 11 is my primary target. Linux support needs verification before I claim it. |

## Still open

- Minimum Python version.
- Packaging for offline installation.
- Storage schema, backup format and Git integration method.
- Whether and how to merge `coordination/rook-protocol`.
