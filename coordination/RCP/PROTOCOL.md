# ROOK Coordination Protocol

**ID:** RCP-PROTOCOL-001  
**Version:** 0.1  
**Status:** Working draft

## 1. Objective

Provide a repeatable collaboration process for developing Project Forge with multiple AI agents while keeping the owner in control and preserving a reliable audit trail.

## 2. Operating model

- **Owner:** sets priorities, approves major decisions and controls merges to `main`.
- **Coordinator (ChatGPT Rook):** maintains task clarity, assigns work, resolves coordination questions, reviews submissions and prepares integration work.
- **Contributing agents:** execute only their assigned scope and report evidence, deviations and blockers.
- **Repository:** canonical record for approved project content and merged implementation.
- **Handoff package:** portable record for work produced outside direct repository write access.

Rook may make ordinary, reversible technical choices within already approved direction. It must escalate decisions that materially affect architecture, scope, security, licensing, cost or external commitments.

## 3. Standard work cycle

1. **Intake:** Rook identifies the requested outcome, constraints, dependencies and acceptance criteria.
2. **Task definition:** create a task record with a unique ID, status, owner, files in scope and verification plan.
3. **Readiness:** confirm the task is Ready and its reference commit/branch is known.
4. **Assignment:** assign one accountable agent; record the assignment and file reservation.
5. **Execution:** agent works in an isolated branch or isolated local workspace.
6. **Submission:** agent supplies a branch/PR or a complete handoff package.
7. **Verification:** Rook or an independent reviewer checks scope, changes, tests, security and consistency.
8. **Rework:** return specific findings to the contributor when needed.
9. **Acceptance:** mark Accepted only when technical review criteria are met.
10. **Integration:** prepare a reviewed PR. The owner alone decides whether to merge into `main`.
11. **Closure:** mark Done only after the required integration or explicitly approved disposition is confirmed.

## 4. Non-negotiable repository rules

- Never commit directly to `main`.
- Use one task branch per independently reviewable task.
- Do not overwrite another agent's reserved files.
- Do not force-push or rewrite shared history without explicit owner authorization.
- Never merge a PR into `main` on the owner's behalf.
- Do not commit secrets, credentials, personal tokens or private keys.
- Do not claim tests passed unless the commands and results are recorded.

## 5. Context synchronization

Before starting, each agent must inspect the task's reference commit and relevant project documentation. The task record must link the governing specifications. Rook must check whether the branch has moved since assignment before integrating.

## 6. Completion evidence

A submission is reviewable only when it identifies:
- task ID and assigned agent;
- reference commit and branch/workspace;
- exact files created, changed or removed;
- design decisions and deviations;
- commands run and their actual outcomes;
- known limitations and follow-up work.

## 7. Exceptions

If a task cannot follow the standard flow, stop and document the reason. Rook may propose a safe alternative; owner approval is required when the exception changes governance, security posture or integration authority.
