# Agent Identity Registry

**ID:** RCP-AGENTS-001  
**Version:** 0.1  
**Status:** Initial roster; capabilities must be verified separately.

## 1. Official identities

| Agent identity | Platform | Intended role | Access note |
|---|---|---|---|
| ChatGPT Rook | ChatGPT | Central coordinator, architecture, integration and verification | GitHub tools are available in the current connected environment; use only authorized branches |
| ChatGPT Gen | ChatGPT | Partner engineering, independent analysis and implementation | Write access must be confirmed for the active connection |
| Claude Rook | Claude | Partner implementation and technical analysis | Current workflow is read-only repository access plus externally prepared handoff |
| Claude Gen (also referred to as Claude Jenny) | Claude | Independent review, audit and implementation support | Current workflow is read-only repository access plus externally prepared handoff |
| Manus | Manus | Research, complex delegated work and execution support | Direct GitHub read/write capability is unverified; do not assume it |

These are coordination identities, not claims about model versions, account entitlements or guaranteed platform capabilities.

## 2. Role allocation

Roles are defaults, not exclusive boundaries. Rook assigns each task based on:
- verified access and tools;
- relevant technical competence;
- current availability;
- independence needed for review;
- file and dependency conflicts.

The same agent should not be the sole author and sole verifier of a high-risk change.

## 3. Identity and assignment requirements

Every task assignment must state the exact agent identity. Every submission must identify the agent that produced it and the environment used. Shared or ambiguous identities must be clarified before repository writes.

## 4. Onboarding

Before an agent receives write work, verify:
1. it can read the canonical repository and target reference;
2. its write permission is real and scoped to the intended branch;
3. it understands the no-main-commit and no-merge rules;
4. it can return the required evidence and handoff metadata.

Update this registry only when a capability or role change is confirmed.
