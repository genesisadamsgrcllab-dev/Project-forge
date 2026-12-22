# Agent Capability and Connection Registry

**ID:** RCP-CAP-001  
**Version:** 0.1  
**Status:** Initial; verification required

## 1. Purpose

Prevent task assignment based on assumed platform access. Capability is evaluated per connected account, repository and workflow—not inferred from an agent's brand or intended role.

## 2. Status vocabulary

- **VERIFIED:** successfully exercised in the relevant environment.
- **UNVERIFIED:** desired or reported, but not demonstrated in the current workflow.
- **UNAVAILABLE:** explicitly not supported or access denied.
- **CONDITIONAL:** available only with stated prerequisites or user action.

## 3. Initial capability matrix

| Agent | Read Project-forge | Write task branch | Submit external package | Current operating assumption |
|---|---|---|---|---|
| ChatGPT Rook | VERIFIED through connected GitHub tools | VERIFIED capability; still requires task authorization | Supported | Direct branch workflow |
| ChatGPT Gen | UNVERIFIED for current active connection | UNVERIFIED | Supported by user-mediated transfer | Confirm before assignment |
| Claude Rook | Reported read access; re-check branch visibility | UNAVAILABLE in current stated setup | Supported | ZIP/patch handoff |
| Claude Gen | Reported read access; re-check branch visibility | UNAVAILABLE in current stated setup | Supported | ZIP/patch handoff |
| Manus | UNVERIFIED | UNVERIFIED | Depends on available export/download workflow | Confirm before assignment |

## 4. Verification procedure

For each capability, record:
- date and environment;
- account/connection identity where safe to disclose;
- repository and branch tested;
- operation attempted;
- observable result;
- limitations and expiry/revalidation condition.

Never store access tokens, passwords, private keys or other secrets in this registry.

## 5. Branch visibility

Repository read access does not by itself prove that a specific newly created branch is visible through every external agent's integration. Verify the exact branch name and reference commit with each agent before relying on it.

## 6. Revalidation

Revalidate after account changes, permission changes, connector changes, repository transfer, authentication expiry or repeated access failures. Until verified, assign a handoff-based task rather than assuming direct write access.
