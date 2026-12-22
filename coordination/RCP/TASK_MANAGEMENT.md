# Task Management

**ID:** RCP-TASK-001  
**Version:** 0.1  
**Status:** Working draft

## 1. Task identity

Use stable IDs such as `FORGE-RCP-0001` or the project's established task-ID convention. IDs must be unique and never silently reused.

Each task defines one accountable agent, one clear outcome and a reviewable scope.

## 2. Status model

| Status | Meaning |
|---|---|
| BACKLOG | Captured but not prepared for execution |
| READY | Scope, dependencies and acceptance criteria are clear |
| ASSIGNED | Agent and task reference are recorded; work has not yet begun |
| IN PROGRESS | Agent has started and reserved the declared files |
| BLOCKED | Progress requires a decision, dependency or access fix |
| SUBMITTED | Contributor has supplied a branch/PR or handoff package |
| REVIEW | Verification is underway |
| REWORK | Findings require correction or clarification |
| ACCEPTED | Technical review criteria are satisfied |
| DONE | Owner-approved disposition/integration is complete and recorded |

Accepted is not Done. A PR awaiting owner merge remains Accepted or in the repository's integration state, not Done.

## 3. Ready criteria

A task may become Ready only when it has:
- a measurable outcome;
- in-scope and out-of-scope boundaries;
- reference branch and commit;
- files or modules expected to change;
- dependencies and decision gates;
- acceptance criteria;
- test and evidence requirements;
- a rollback or recovery note when relevant.

## 4. Assignment and file reservation

Rook records the agent, assignment time, reference SHA, working branch/workspace and reserved paths. Avoid overlapping reservations. If overlap is necessary, define ownership by file or interface and obtain agreement from affected agents.

## 5. Progress and blockers

Agents report meaningful status changes, not continuous narration. A blocker report must state the cause, impact, attempted resolution and decision or input required.

## 6. Closing a task

Rook verifies the submission and records findings. The owner controls merge to `main`. A task is Done only when the specified integration or approved non-integration disposition is confirmed.
