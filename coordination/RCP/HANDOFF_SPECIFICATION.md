# Standard Agent Handoff Specification

**ID:** RCP-HANDOFF-001  
**Version:** 1.0  
**Status:** Working draft aligned with ALF 1.0

## 1. Purpose

This document defines how agent work is handed to Rook. The canonical package format is the **Agent Livraison Framework (ALF)**. The detailed archive layout, required files, manifest schema, path mapping, integrity rules and acceptance states are defined in [ALF Specification](ALF_SPECIFICATION.md).

This document must not be interpreted as a second, competing ZIP format.

## 2. Mandatory delivery format

Every file-producing task must be delivered as one ALF-compliant ZIP, even when the contributing agent also has GitHub write access.

Use [ALF ZIP Guide](ALF_ZIP_GUIDE.md) as the direct instruction sheet for preparing the archive.

The archive must:
- use the required versioned filename;
- contain one top-level directory;
- preserve repository-relative paths under `payload/repo/`;
- include the task reference, scope, manifest and four reports;
- declare all added, modified, deleted and renamed paths;
- record the exact reference branch and full commit SHA;
- include SHA-256 hashes for all payload files;
- record actual test commands and results;
- exclude secrets, unrelated files and repository internals.

## 3. Delivery modes

### 3.1 ZIP handoff

An agent without repository write access submits the ALF ZIP. Rook validates the package and, if accepted, stages the changes on an authorized task branch.

### 3.2 GitHub branch or Pull Request

An agent with repository write access works only on the assigned task branch. It submits the same ALF ZIP plus branch, commit and PR references. Rook checks that the branch content matches the manifest and ZIP payload.

A GitHub branch or PR does not waive the ZIP requirement.

## 4. Patch requirements

Patches are optional supporting artifacts under `patches/`. They must be generated against the exact baseline SHA recorded in the manifest, contain no unrelated changes and apply cleanly when tested. The repository-relative full files under `payload/repo/` remain the canonical payload for review; a patch does not replace them unless the task explicitly authorizes patch-only delivery.

Binary artifacts must be identified by path, format, size and provenance. Do not include executable outputs or binary build products unless the task explicitly requires them.

## 5. Review and integrity

Rook validates archive structure, safe paths, manifest syntax, baseline SHA, file inventory and SHA-256 hashes before technical review. Rook then inspects the actual content, compares it with the assigned task and independently repeats critical checks where feasible.

Contributor reports are claims and evidence, not independent proof. Receipt does not equal acceptance; acceptance does not equal integration; integration does not authorize a merge into `main`.

## 6. Exceptions

A report-only ALF package is permitted only when the task explicitly authorizes a research, review or analysis deliverable with no repository file changes. The manifest must set `delivery_kind` to `report_only` and explain the reason.

Any other deviation from ALF must be raised to Rook before submission. Changes to governance, security or integration authority require owner approval.
