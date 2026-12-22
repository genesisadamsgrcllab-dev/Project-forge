# ROOK Coordination Protocol (RCP)

**Document set:** RCP 0.1  
**Status:** Working draft for coordinated use  
**Repository:** Project Forge  
**Branch:** `coordination/rook-protocol`  
**Scope:** Temporary coordination documentation; not a Forge runtime component.

## Purpose

RCP defines a consistent way for the owner and collaborating agents to plan, assign, execute, exchange, review and integrate work on Project Forge. It exists to reduce duplicated effort, preserve project context and make every contribution traceable.

## Governing principles

1. The repository and its reviewed history are the shared project source of truth.
2. The owner retains final authority over scope, architecture, security, legal matters, external commitments and merges into `main`.
3. No agent works outside an assigned or explicitly Ready task.
4. Work is isolated by branch or a clearly identified handoff package.
5. A claim of completion must be supported by inspectable artifacts and test evidence.
6. Rook coordinates and verifies; it does not replace the owner's decisions.
7. Agent capabilities are recorded as verified, unavailable or unverified—not assumed.
8. Every file-producing task uses the same ALF ZIP format, regardless of the agent's GitHub permissions.

## Document map

- [Protocol](PROTOCOL.md) — lifecycle and operating rules.
- [Governance](GOVERNANCE.md) — authority and decision rights.
- [Agent registry](AGENT_REGISTRY.md) — identities and intended responsibilities.
- [Capability registry](CAPABILITY_REGISTRY.md) — verified access and execution capabilities.
- [Task management](TASK_MANAGEMENT.md) — task states and assignment.
- [Workflows](WORKFLOWS.md) — branch, handoff and integration paths.
- [ALF specification](ALF_SPECIFICATION.md) — authoritative ZIP delivery format, manifest, integrity and acceptance requirements.
- [ALF ZIP guide](ALF_ZIP_GUIDE.md) — direct instructions for every contributing agent.
- [Handoff specification](HANDOFF_SPECIFICATION.md) — RCP handoff rules and relationship to ALF.
- [Review and quality](REVIEW_AND_QUALITY.md) — independent verification and acceptance.
- [Security](SECURITY.md) — safe handling of repository data and credentials.
- [Conflict and recovery](CONFLICT_AND_RECOVERY.md) — collisions, interruptions and recovery.
- [ALF manifest template](templates/ALF_MANIFEST_TEMPLATE.json) — machine-readable delivery manifest.
- [ALF report template](templates/ALF_REPORT_TEMPLATE.md) — standard delivery report.
- [Other templates](templates/) — reusable task, review and decision records.

## Lifecycle and removal

This branch is intentionally separate from `main`. RCP documents are temporary project-coordination material. When the owner confirms that RCP is no longer needed in this repository, export any desired archive first, then delete the temporary branch. Do not merge this branch into `main` as part of routine RCP retirement.

## Status discipline

This document set describes the proposed operating protocol and ALF delivery standard. It does not prove that every named agent has the required GitHub access, that an external agent has acknowledged the protocol, or that a workflow has been exercised successfully. Those facts must be verified separately. The first real ALF submission will serve as a pilot for validating the process.
