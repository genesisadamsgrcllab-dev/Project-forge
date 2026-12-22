# Standard Agent Handoff Specification

**ID:** RCP-HANDOFF-001  
**Version:** 0.1  
**Status:** Working draft

## 1. Purpose

A handoff package must allow Rook to identify exactly what was produced, reproduce or inspect the work, and determine whether it is safe to integrate.

## 2. Package layout

```text
RCP-HANDOFF/
├── manifest.json
├── REPORT.md
├── DECISIONS.md
├── TEST-RESULTS.md
├── LIMITATIONS.md
└── artifacts/
    ├── modified-files/
    └── patches/
```

Include only files relevant to the task. Preserve repository-relative paths under `modified-files/`.

## 3. Manifest fields

The manifest should contain:
- schema version;
- task ID and project/repository;
- agent identity and producing environment;
- reference branch and full reference commit SHA;
- source branch and commit SHA, if applicable;
- created/modified/deleted file lists;
- dependencies added, removed or changed;
- tests run and result references;
- known limitations;
- package creation timestamp in ISO 8601 UTC.

Do not include credentials, tokens, personal data or private environment dumps.

## 4. Patch requirements

Patches must be complete, text-based where possible, generated against the stated reference commit and include no unrelated changes. If binary artifacts are required, list their paths, formats, sizes and provenance. Include the full changed files when patch application is ambiguous.

## 5. Report requirements

`REPORT.md` states the objective, implementation summary, files changed, deviations, validation performed and outstanding work. `DECISIONS.md` records material choices and rejected alternatives. `TEST-RESULTS.md` records exact commands, environment and actual outcomes. `LIMITATIONS.md` records untested paths, assumptions and known defects.

## 6. Integrity and review

Rook verifies archive contents, path safety, reference SHA, patch applicability and file list before opening or applying changes. A report is evidence supplied by the contributor, not independent proof. Rook repeats critical checks where feasible.

## 7. Minimum acceptance

A package missing its task ID, reference SHA, exact change list or test status is incomplete and should be returned for completion unless the owner approves an exception.
