# Conflict Management and Recovery

**ID:** RCP-REC-001  
**Version:** 0.1  
**Status:** Working draft

## 1. Conflict classes

- **File conflict:** two agents need to modify the same path.
- **Interface conflict:** independently developed changes disagree on a contract.
- **Branch conflict:** target branch moved or diverged from the task reference.
- **Decision conflict:** instructions or design assumptions disagree.
- **Capability conflict:** an expected tool or permission is unavailable.
- **Handoff conflict:** package is incomplete, corrupt or based on the wrong commit.

## 2. Prevention

Use task-specific branches, explicit file reservations, stable reference SHAs, narrow scopes and documented interfaces. Rook checks active reservations before assignment.

## 3. Resolution

1. Pause the affected work; do not overwrite another contribution.
2. Preserve both versions and record the conflict.
3. Identify the authoritative requirement and the affected interfaces.
4. Ask the owner when the resolution changes an approved decision or scope.
5. Agree on a single integration owner and a sequence.
6. Rebase or reapply changes only after inspecting the new base and diff.
7. Re-run relevant tests and update the task record.

## 4. Interrupted work

When an agent becomes unavailable, preserve its branch or handoff, record the last verified commit, list unfinished work and release file reservations only after the state is understood.

## 5. Failed integration

Do not force-push or discard work as a shortcut. Create a recovery branch or retain the original task branch, isolate the failing change, document the failure and restore the last known-good state using a reviewed procedure.

## 6. Recovery record

Record incident/task ID, affected branches and files, last known-good SHA, observed failure, preserved artifacts, recovery steps, verification results and owner decisions.
