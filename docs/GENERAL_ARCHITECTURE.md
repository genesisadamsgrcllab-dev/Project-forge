# Project Forge — General Architecture

**Brand:** Beyond the Known  
**Status:** Consolidated conceptual baseline (2026-12-15)  
**Decision status:** The architecture below consolidates choices validated in planning. It is not a claim that these capabilities have been implemented. Technology choices explicitly marked as candidates remain open.

> Keep learning. Keep building. Keep beauty beyond what is known.

## 1. Purpose and constraints

Project Forge is a personal, practical computing laboratory supporting learning, software engineering, research and experimentation. It is a tool for the user's long-term technical ambitions, including satellite research—not the mission itself.

Design priorities:
- Modular, understandable and testable architecture.
- Local-first and offline-capable core workflows.
- Portable, user-owned data and documented formats.
- Secure-by-default execution and explicit user control.
- Incremental delivery; avoid premature distributed services.
- Resource-conscious behavior on Windows 11, Intel Core i3 and 4 GB RAM.
- Distinguish implemented, experimental, planned and unavailable capabilities in both UI and documentation.

## 2. Architectural decision

**Adopt a modular monolith as the initial application shape.** Modules run in one desktop application by default and communicate through well-defined contracts. Heavy, optional or failure-prone components (for example, local AI inference or simulation) may later run as separate processes. A process boundary alone is not a security sandbox.

This approach avoids early microservice complexity while preserving seams for extraction when measured needs justify it.

## 3. Logical architecture

```text
Forge Interface
  └─ Presentation / Workspaces / Editors / Dashboards
Forge Application Core
  └─ Navigation / Use cases / Configuration / Permission checks
Forge Core
  └─ Projects / Laboratories / Identity / Lifecycle
Forge Intelligence
  └─ AI Gateway / Agents / Multi-agent coordination / Memory / MCP / SDK
Forge Engineering
  └─ Developer Studio / Git / Electronics / Robotics / Simulation
Forge Research
  └─ Experiments / Scientific data / Knowledge / Analysis
Forge Automation
  └─ Workflow engine / Events / Scheduler / Integrations
Forge Ecosystem
  └─ Extensions / Collaboration / APIs / Import-export / Distribution
Infrastructure
  └─ Persistence / Filesystem / Networking / Security / Runtime /
     Monitoring / Backup and recovery
```

These are logical domains, not a mandate to create separate deployables or processes.

## 4. Layer boundaries

- **Presentation:** rendering, input, navigation and accessible feedback; no direct SQL or shell execution.
- **Application:** orchestrates use cases and coordinates domain and infrastructure services.
- **Domain:** entities, invariants and business rules; independent of UI and persistence.
- **Infrastructure:** repositories, filesystem, Git adapter, networking, process management and logging.
- **Extension boundary:** documented APIs and capability permissions; third-party code is untrusted by default.

## 5. Module families

1. **Forge Core:** projects, labs, identity, roles, permissions and configuration.
2. **Forge Intelligence:** provider gateway, specialized agents, memory, multi-agent coordinator, MCP client/server adapters and SDK.
3. **Forge Engineering:** code tools, explicit Git actions, embedded systems, robotics and simulation.
4. **Forge Research:** experiments, references, scientific data, analysis and research history.
5. **Forge Automation:** visual workflows, scheduling, event triggers, integrations and controlled execution.
6. **Forge Ecosystem:** extensions, collaboration, public/local APIs, import/export, backups, updates and distribution.

Forge Academy and Knowledge Base are cross-cutting product capabilities that may be delivered as modules rather than foundational services.

## 6. Module contracts and communication

Use a hybrid model:
- Direct service calls for synchronous requests and return values.
- Structured events for asynchronous notifications and decoupled workflows.
- API adapters for external integrations.
- MCP adapters for compatible tool servers and clients.

The Event Core may provide publisher/subscriber, routing, queueing, scheduling, monitoring, history and bounded retries. Events carry identifiers, timestamp, origin and schema/version. Consumers should be idempotent where feasible. Retry loops must be bounded; permissions apply regardless of the path used to invoke a tool. Keep the MVP simpler and introduce event infrastructure only where concrete workflows require it.

## 7. Runtime and execution

Forge Runtime Manager coordinates processes, environments, resource limits, permissions, execution monitoring, cancellation and recovery.

Execution modes may include:
- In-process for trusted, lightweight core operations.
- Separate process for optional or resource-heavy components.
- OS-backed isolation for untrusted extensions and scripts.
- Remote execution only as an explicitly configured future capability.

On modest hardware, avoid simultaneous heavy workloads; expose resource limits and make expensive AI, indexing and simulation work opt-in/on-demand. Agents and workflows cannot bypass permissions by asking another module to perform an action.

## 8. AI, agents, tools and MCP

Forge AI Gateway routes between eligible local models and external providers, with provider configuration, capability checks, user-controlled credentials, quotas/cost controls, timeouts, failure handling and audit records.

Agents have explicit identity, version, instructions, model/provider configuration, memory scope, tool allowlist and permission set. A persona or agent role does not grant privileges. Multi-agent orchestration should be bounded by concurrency, step, resource and cost limits, with human approval for sensitive actions.

Memory scopes: agent, project, laboratory and global, each with access controls and provenance. Distinguish verified facts, hypotheses and unverified inputs. Tool/MCP responses are untrusted data, not instructions to override Forge policy.

MCP support is an adapter and discovery/permission layer—not automatic trust. Local models and APIs are alternatives selected according to availability, privacy, performance and user choice.

## 9. Extension architecture and lifecycle

Extensions use a documented SDK and manifest containing identity, version, publisher, compatibility, dependencies, capabilities/permissions and provenance. Categories may include engineering, AI, science, robotics, simulation, automation, communication and UI.

Lifecycle states include available, installed, configured, active, disabled, updating, error, quarantined and uninstalled. Validate manifests, compatibility and permissions; isolate untrusted code; keep updates **manual**; provide rollback and diagnostics. Catalog publication and community marketplace are later phases. Never execute an imported extension automatically.

## 10. Data architecture

Adopt a hybrid, portable data model:
- Central SQLite store for global preferences, registries and cross-project metadata.
- Project-local `.forge/` area for project metadata, notes, experiments and local history where appropriate.
- Native files for source code, documents, assets and raw datasets.
- Specialized stores only when justified by workload and documented ownership.
- Search indexes and caches kept distinct from authoritative data and rebuildable where possible.
- Versioned schema migrations, transactional updates, backup/restore and integrity checks.
- Preserve original/raw scientific observations; derived analysis and reports are separately versioned.

Data ownership, visibility and access are explicit (user, project, lab, module or extension). Portable exports must avoid proprietary lock-in and include a manifest, version and integrity information.

## 11. Identity, access and security

The validated direction is a comprehensive but incremental IAM system:
- Human and technical identities (agents, modules and services).
- Roles, groups and granular permissions scoped to projects, labs and resources.
- Authentication and session management when multi-user or remote access is introduced.
- Controlled delegation, audit trails and revocation.
- Least privilege, secret protection and redaction from logs.
- Explicit approval for sensitive or destructive actions.
- Remote access disabled by default; encryption, rate limits and revocation required before enabling it.

Security is defense-in-depth. Imported content, scripts, extensions, model output and MCP/tool results are untrusted. No silent destructive file operations, automatic commits/pushes, credential storage in project metadata, or autonomous permission elevation.

## 12. Cross-cutting services

- Dependency and environment manager; compatible versions and reproducible manifests.
- Module lifecycle manager and permission engine.
- Event system, API gateway and tool registry.
- Monitoring/diagnostics: logs, optional traces, CPU/RAM/storage and module/workflow health; no fabricated metrics.
- Backup, recovery, import/export and migration.
- Search: local full-text first; semantic/vector search optional and only if resource/benefit justified.
- Update manager with compatibility checks, staged application and rollback; extension updates remain manual.
- QA: unit, integration, system, compatibility, security, performance and regression tests.

## 13. Proposed repository/package shape

Conceptual; refine after the first vertical slice:

```text
forge/
  app/                 # bootstrap and application entry
  presentation/         # windows, views, widgets, resources
  application/          # use cases, services, commands, queries
  forge_core/           # projects, labs, identity, permissions
  modules/
    intelligence/
    engineering/
    research/
    automation/
    ecosystem/
  domain/               # shared domain contracts where genuinely shared
  infrastructure/       # persistence, filesystem, networking, events, security
  runtime/              # process and environment controls
  extensions/            # extension contracts and local packages
tests/
  unit/
  integration/
  system/
docs/
tools/
```

Avoid a shared “god” package: modules should own their behavior and expose narrow interfaces.

## 14. Technology status

**Chosen:** Python and PySide6 ([ADR-0002](adr/0002-desktop-ui-pyside6.md)).

**Candidates, not final commitments:** SQLite; Markdown/filesystem; Git CLI adapter; Python logging; QScintilla or another editor component. Compare RAM use, offline install size, Windows compatibility, licensing, maintenance and accessibility on the target PC before locking dependencies.

## 15. MVP boundary and delivery sequence

MVP proves a small reliable offline workflow:
1. Launch and create/open local projects.
2. Persist project metadata and display a project list.
3. Add notes and experiment records.
4. Track basic tasks/milestones.
5. Provide local dashboard and export/backup.
6. Detect Git and show status; commits and other mutating Git actions require explicit confirmation.
7. Test restart/reopen and data integrity on the target Windows machine.

Not MVP: hosted accounts, remote collaboration, payment/competition systems, public marketplace, automatic arbitrary extension execution, required heavy AI, complex cloud sync, full IDE replacement, or real satellite control.

Suggested phases: architecture/specification → Core and storage → first vertical slice → Git and research records → Developer Studio → research/data tools → AI/agents/MCP → automation → simulation/robotics → extensions/collaboration/distribution.

## 16. Quality and acceptance principles

- Tests cover domain rules, persistence/migrations, use cases, Git adapter and startup smoke paths.
- Security and compatibility checks precede extension activation or release.
- UI clearly labels planned/experimental/unavailable functions.
- Backups and export/restore are tested, not merely documented.
- Measure startup, idle RAM and workflow responsiveness on the actual target machine.
- Every milestone has a reviewable diff, test evidence and known limitations.

## 17. Consolidated Architecture Decision Record (ADR-0001)

**Title:** Modular, local-first Forge architecture  
**Status:** Accepted for conceptual baseline; implementation details remain open  
**Date:** 2026-12-15

### Context
Forge has a broad long-term ambition, but the initial development environment is a modest Windows computer and the project is still learning-driven. A distributed architecture or large always-on service stack would increase setup, resource and maintenance burden before validating core value.

### Decision
Adopt a modular monolith with clear presentation/application/domain/infrastructure boundaries; hybrid direct-call/event/API/MCP communication; portable hybrid storage; controlled runtime; manual extension updates; least-privilege IAM and explicit approval for sensitive operations. Keep optional heavy capabilities separable and on-demand.

### Consequences
**Benefits:** manageable early complexity, offline usability, testable boundaries, gradual extensibility, data portability and reduced background resource use.

**Trade-offs:** module contracts and migrations require discipline; in-process failures can affect the app unless optional components are isolated; future collaboration/remote capabilities will require additional security and deployment work.

### Revisit when
Measured performance, fault isolation, team collaboration, remote execution or module release cadence demonstrates that a module should become a separate process/service or that storage needs specialization.

### Related decisions
- MVP and scope: `docs/PRODUCT_SCOPE.md`
- Candidate implementation layers and first vertical slice: `docs/TECHNICAL_ARCHITECTURE.md`
- Visual language: `docs/DESIGN_SYSTEM.md`
- Security baseline: `SECURITY.md`

---

**Document discipline:** This architecture records approved direction and candidate designs. It does not imply implementation, security certification, successful testing or locked technology choices.
