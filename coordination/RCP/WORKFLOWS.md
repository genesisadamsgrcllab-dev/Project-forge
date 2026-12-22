# Collaboration Workflows

**ID:** RCP-WF-001  
**Version:** 0.1  
**Status:** Working draft

## 1. Direct GitHub workflow

For an agent with verified write access:
1. Read the task and reference commit.
2. Confirm the task is Ready and assigned.
3. Create/use the task-specific branch; never work directly on `main`.
4. Reserve declared files and report In Progress.
5. Make scoped changes and run relevant tests.
6. Commit only to the authorized task branch.
7. Open or update a PR targeting the agreed integration branch.
8. Submit the report and test evidence.
9. Rook reviews the branch/PR independently.
10. Owner decides whether to merge into `main`.

A commit is not equivalent to review, acceptance or merge.

## 2. External handoff workflow

For an agent without repository write access:
1. Rook provides the task ID, reference SHA, scope and acceptance criteria.
2. Agent works in an isolated workspace.
3. Agent exports a complete ZIP or patch package using the handoff specification.
4. User transfers the package to Rook.
5. Rook checks provenance, file list, patch applicability, scope and tests.
6. Rook may request corrections from the original agent.
7. After review, Rook prepares authorized changes on a dedicated integration branch.
8. Owner reviews the resulting PR and controls merge.

## 3. Independent review workflow

Where practical, assign a reviewer who did not author the change. Reviewer receives the task, acceptance criteria, reference SHA and artifacts. Findings are recorded as blocking, major, minor or informational.

## 4. Branch naming

Recommended: `work/<task-id>-<short-description>`. Use a distinct branch for each task. Avoid shared mutable branches between agents.

## 5. Integration safeguards

Before integration:
- confirm the target branch and current head;
- inspect the complete diff;
- ensure no unrelated files changed;
- verify tests and dependency changes;
- resolve conflicts explicitly;
- confirm no secrets or generated noise were introduced.

## 6. RCP documentation branch

The current `coordination/rook-protocol` branch is a temporary documentation workspace. It is not a task branch for Forge product implementation and must not be merged into `main` by default.
