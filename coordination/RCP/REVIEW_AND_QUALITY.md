# Review and Quality Assurance

**ID:** RCP-QA-001  
**Version:** 0.1  
**Status:** Working draft

## 1. Review objectives

Confirm that each contribution is within scope, consistent with approved architecture, secure, maintainable and supported by truthful verification evidence.

## 2. Review dimensions

1. **Scope:** only authorized task outcomes and files changed.
2. **Correctness:** behavior and edge cases match requirements.
3. **Architecture:** interfaces, dependencies and module boundaries remain coherent.
4. **Security:** no secret exposure, unsafe trust assumptions or permission escalation.
5. **Reliability:** errors, retries, persistence and recovery are handled appropriately.
6. **Compatibility:** supported platforms and resource constraints are respected.
7. **Documentation:** claims, status and instructions match actual implementation.
8. **Testing:** appropriate automated/manual checks were executed and results recorded.
9. **Provenance:** author, reference SHA and artifact origin are clear.

## 3. Finding severity

- **BLOCKING:** unsafe, out of scope, breaks core behavior or prevents valid integration.
- **MAJOR:** significant correctness, architecture, reliability or test gap.
- **MINOR:** localized defect or maintainability/documentation issue.
- **INFO:** non-blocking observation or future improvement.

## 4. Verification rules

- Read the complete diff, not only the contributor's summary.
- Re-run critical tests when the environment permits.
- Distinguish tests not run, tests failed, tests passed and tests not applicable.
- Record environment limitations, especially hardware, OS and offline constraints.
- Do not infer production readiness from unit tests or a successful build alone.
- Do not mark Accepted while blocking findings remain.

## 5. Reviewer independence

High-risk changes should receive an independent review from an agent other than the primary author. Rook coordinates the review and consolidates findings. Owner approval remains required for major decisions and merge.

## 6. Acceptance record

The review record identifies the reviewed commit, scope, checks performed, findings, unresolved risks and recommendation: Accept, Rework or Reject.
