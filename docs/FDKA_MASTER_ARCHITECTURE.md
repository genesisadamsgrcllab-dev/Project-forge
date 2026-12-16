# FDKA — Forge Documentation & Knowledge Architecture
## Master Architecture Specification

**Document ID:** FORGE-FDKA-MAS-001  
**Version:** 1.2  
**Status:** Architecture Approved  
**Date:** 16 December 2026  
**Project:** Project Forge  
**Document classification:** Technical Architecture Specification  
**Owner:** Project Forge

---

# 1. Purpose and Scope

## 1.1 Purpose

FDKA (Forge Documentation & Knowledge Architecture) defines the architecture responsible for the creation, organization, management, preservation, validation, retrieval, exchange and controlled evolution of documentary and knowledge resources within Project Forge.

FDKA provides a unified foundation for technical documentation, scientific research, engineering records, project knowledge, experimental results, simulations, datasets, references and structured technical information.

The architecture is designed to support both individual work and future collaborative research activities.

## 1.2 Architectural Objectives

FDKA has the following objectives:

- Establish a structured and reliable documentary environment.
- Maintain relationships between documents, projects, concepts, sources and technical components.
- Preserve document history, provenance and integrity.
- Support scientific and engineering documentation.
- Provide controlled import, export, conversion and publication mechanisms.
- Enable reliable recovery after interruptions, failures or data corruption.
- Protect information through consistent access-control mechanisms.
- Support offline-first operation and constrained hardware environments.
- Provide extensible services for current and future Forge modules.
- Maintain compatibility as document formats, schemas and extensions evolve.

## 1.3 Scope

FDKA covers:

1. Document management and editing.
2. Knowledge organization and relationships.
3. Document history and version management.
4. Validation and publication workflows.
5. Source and provenance management.
6. Knowledge Graph services.
7. Search and indexing.
8. Import and export.
9. Asset and media management.
10. Access control and permissions.
11. Backup and recovery.
12. Reliability and continuity.
13. Diagnostics and audit.
14. Schema and format evolution.
15. Testing and acceptance.

FDKA operates as an integrated Forge subsystem. It does not replace Forge Core, Forge Security, FACA, the Module System or the general application architecture.

---

# 2. Architectural Principles

FDKA follows the principles below.

### 2.1 Offline-first operation

Core documentary operations remain available without an internet connection.

External services, remote storage, remote collaboration and external semantic processing remain optional and subject to explicit authorization.

### 2.2 Modular architecture

FDKA uses independently defined services and components with controlled interfaces.

Each component owns its responsibilities and does not directly modify the internal data structures of another module.

### 2.3 Data integrity

Document content, metadata, assets, relationships and history must remain consistent.

Operations affecting several resources use controlled coordination mechanisms.

### 2.4 Non-destructive operations

Original documents, reference versions and historical information are preserved unless a controlled operation explicitly authorizes their removal.

### 2.5 Traceability

Significant modifications, validations, imports, exports, migrations, recovery operations and security events remain traceable.

### 2.6 Adaptive resource management

FDKA adapts its optional operations to available CPU, memory, storage and network resources.

Essential integrity and recovery operations retain priority.

### 2.7 Controlled evolution

Document schemas, formats, APIs and extensions evolve through versioned and verifiable compatibility mechanisms.

### 2.8 Separation of architectural and implementation status

Architectural approval, implementation verification and production readiness represent separate validation states.

An architectural specification does not constitute evidence that its mechanisms have been implemented or tested.

---

# 3. Global Architecture

FDKA is organized around a central knowledge foundation connected to project-specific documentary environments.

## 3.1 Central Knowledge Library

The central library stores reusable knowledge resources, reference documents, shared concepts, sources and other information intended for use across several projects.

## 3.2 Project Documentary Spaces

Each project maintains its own documentary environment.

Project spaces contain documents, research records, datasets, technical decisions, experiments and project-specific relationships.

## 3.3 Knowledge Graph Architecture

The central Knowledge Graph maintains global relationships.

Project-specific graphs maintain local relationships and connect to the central graph through controlled references.

## 3.4 Shared Document References

Documents shared between projects use direct references to the central document by default.

Independent adaptations are permitted when required. Adaptations remain linked to their original documents.

Changes to central documents generate notifications for dependent project spaces. Synchronization requires an explicit controlled operation.

No shared document may be silently overwritten.

## 3.5 Main Architectural Components

FDKA is structured around the following components:

- Forge Document Studio.
- Document Management Service.
- Document Model Engine.
- Document Version Service.
- Validation and Publication Service.
- Source and Provenance Manager.
- Knowledge Graph Service.
- Search and Indexing Service.
- Import and Export Service.
- Asset and Media Manager.
- Access Control Service.
- Event Reliability Framework.
- Backup and Recovery Manager.
- Risk and Integrity Manager.
- Continuity and Degraded Operations Manager.
- Observability and Audit Framework.
- Schema and Compatibility Manager.
- Validation and Resilience Testing Framework.

---

# 4. Forge Document Studio

## 4.1 Purpose

Forge Document Studio (FDS) provides the primary interface for creating, editing, reviewing and managing documents.

It uses a modular design with a lightweight core and specialized editing capabilities.

## 4.2 Editing Modes

FDS provides three editing modes:

- **Visual Mode:** structured visual document editing.
- **Source Mode:** direct editing of supported source representations.
- **Split Mode:** synchronized visual and source editing.

## 4.3 Core Editing Capabilities

The Studio supports:

- Automatic saving.
- Document history.
- Controlled restoration.
- Document comparison.
- Export and conversion.
- Asset management.
- Contextual tools.
- Document navigation.
- Recovery of interrupted work.
- Protection against accidental overwriting.

## 4.4 Editing Modules

The initial modular editing architecture includes:

| Module | Responsibility |
|---|---|
| Mathematical Editor | Mathematical expressions and structured equations |
| Scientific Editor | Scientific notation and technical structures |
| Code Editor | Source code and code blocks |
| Diagram Editor | Technical and architectural diagrams |
| Citation Manager | References and bibliographic information |
| Table Editor | Structured tables and datasets |
| Image/Media Manager | Images and other documentary assets |
| Technical Report Builder | Structured technical reports |

## 4.5 Future Specialized Extensions

The architecture allows future extensions for:

- Scientific publications.
- Laboratory notebooks.
- Engineering reports.
- Research papers.
- Technical manuals.
- Collaborative documentation.

These extensions are architectural provisions, not currently implemented capabilities.

## 4.6 User Interface Organization

The Studio interface is organized into:

1. Header.
2. Navigator.
3. Editor.
4. Inspector.
5. Contextual tools.
6. Status area.

Panels may be moved, resized, hidden and restored.

Predefined layouts are supported. Layout adaptation may be suggested, but the interface must not rearrange itself unpredictably.

---

# 5. Document Model and Format Architecture

## 5.1 Internal Document Model

FDKA uses a structured Document Model as its internal reference representation.

External formats are handled through specialized adapters.

The internal model separates:

- Metadata.
- Content.
- Assets.
- References.
- Relationships.
- History.
- Validation information.

## 5.2 Supported Content Blocks

The model supports typed blocks, including:

- Text.
- Mathematical expressions.
- Programming code.
- Structured data.
- Tables.
- Images and media.
- Diagrams.
- Scientific information.
- Research records.

## 5.3 Supported Formats

The architecture provides adapters for:

- Markdown.
- LaTeX.
- PDF rendering.
- HTML.
- DOCX.
- JSON.
- CSV.
- PNG.
- SVG.
- TXT.

Support for a format depends on the corresponding adapter and its verified capabilities.

## 5.4 Conversion Rules

Conversions are controlled and documented.

When a conversion may remove, simplify or alter information, FDKA must:

1. Identify the potential loss.
2. Inform the user.
3. Preserve the original.
4. Generate a conversion report.
5. Require authorization when the operation presents significant risk.

Conversions that cannot preserve required integrity must be blocked.

## 5.5 Schema Management

The Document Model uses versioned schemas.

Schema migrations are handled by the Schema and Compatibility Manager.

Historical schemas remain identifiable and supported according to the compatibility policy.

---

# 6. Document History and Version Management

## 6.1 Hybrid History Architecture

FDKA uses a combination of:

- Automatic saving.
- Persistent intermediate states.
- Snapshots.
- Differential history.
- Named versions.
- Reference versions.

## 6.2 Version Metadata

Each version records, where applicable:

- Unique version identifier.
- Timestamp.
- Author or originating process.
- Document identity.
- Parent version.
- Integrity hash.
- Modification information.
- Associated assets.
- Validation status.

## 6.3 Restoration

Restoration is non-destructive.

The system preserves the current state and creates a controlled restoration candidate.

The candidate is verified before activation.

Reference versions cannot be silently replaced by automatic saving or restoration.

## 6.4 Concurrent Modifications

FDKA uses Optimistic Concurrency Control with a recorded base version.

A Document Lock Manager provides temporary locking for sensitive operations.

Compatible modifications may be merged automatically when safety can be established.

Overlapping or incompatible modifications require human resolution.

Equations, scientific structures and other sensitive blocks use stricter conflict rules.

Conflicting proposals remain preserved until resolution.

No incompatible modification may silently overwrite another.

---

# 7. Validation and Publication

## 7.1 Adaptive Validation

Validation requirements depend on document type, purpose and risk.

| Document category | Validation approach |
|---|---|
| Personal notes | Lightweight validation |
| General documentation | Consistency checks and recommended review |
| Technical documentation | Structured technical review |
| Scientific documentation | Methodological and scientific review |
| Critical documentation | Reinforced review and authorization |

## 7.2 Validation Dimensions

FDKA distinguishes:

- Editorial validation.
- Technical validation.
- Scientific validation.
- Procedural validation.
- Publication authorization.

Procedural approval does not establish scientific truth.

## 7.3 Validation Authority

Validation authority depends on:

- User responsibilities.
- Assigned roles.
- Document classification.
- Risk level.
- Applicable permissions.

Forge Security provides the underlying RBAC and ABAC mechanisms.

## 7.4 Publication States

Drafting, scientific validation and publication remain separate states.

A document requiring validation cannot be published while the required validation service is unavailable or its required checks remain incomplete.

---

# 8. Source and Provenance Management

## 8.1 Source Categories

FDKA supports multiple source categories:

- Scientific publications.
- Institutional documents.
- Technical documentation.
- Books and reference works.
- Experimental results.
- Simulation outputs.
- Observations.
- Secondary sources.
- Unverified information.

## 8.2 Source Metadata

Source records may contain:

- Title.
- Authors.
- Institution or organization.
- Publication date.
- DOI or URL.
- Source type.
- Consultation date.
- Relevant passage.
- Documents using the source.
- Known limitations.
- Verification status.

## 8.3 Verification States

Source verification states include:

1. Not reviewed.
2. Metadata verified.
3. Content reviewed.
4. Corroborated.
5. Contested.
6. Obsolete.
7. Retracted.

## 8.4 Evaluation Dimensions

Source assessment remains multidimensional.

The system distinguishes:

- Institutional or publication authority.
- Evidence quality.
- Methodological quality.
- Reproducibility.
- Independence.
- Currency.
- Relevance.

FDKA does not reduce these dimensions to an artificial universal numerical score.

Source provenance must remain distinct from the scientific validity of conclusions derived from it.

---

# 9. Knowledge Graph

## 9.1 Architecture

The Knowledge Graph combines a central graph with project-specific graphs.

It provides traceable relationships between documents, concepts, projects and technical resources.

## 9.2 Node Types

The initial node model includes:

- Project.
- Document.
- Concept.
- Discipline.
- Source.
- Experiment.
- Simulation.
- Dataset.
- Component.
- Decision.
- Person.
- Institution.

## 9.3 Relationship Types

Supported relationship categories include:

- REFERENCES.
- USES.
- DEPENDS_ON.
- PART_OF.
- DERIVED_FROM.
- VALIDATES.
- CONTRADICTS.
- IMPLEMENTS.
- RELATED_TO.

Relationships remain traceable and may include metadata describing their origin, validity and context.

## 9.4 Initial Storage

The initial implementation architecture uses SQLite with:

- \`knowledge_nodes\`.
- \`knowledge_edges\`.
- Indexed relationships.
- Recursive queries.
- A storage-independent service interface.

A specialized graph database may be considered later if justified by actual performance and scale requirements.

---

# 10. Search and Indexing

## 10.1 Search Architecture

FDKA uses a hybrid search system.

Its initial foundation includes:

- SQLite FTS5.
- Metadata search.
- Structured filters.
- Knowledge Graph queries.
- Optional local semantic search.
- Optional remote semantic services.

Remote processing requires explicit authorization.

## 10.2 Index Management

Indexes are progressively constructed and remain reconstructible from authoritative data.

Index corruption must not compromise original documents.

Search results must respect document permissions and access restrictions.

## 10.3 Resource Adaptation

Classical text and metadata search must remain useful on constrained hardware without requiring local AI models.

Semantic indexing is optional and may be reduced, suspended or deferred under resource pressure.

---

# 11. Import, Export and Processing Security

## 11.1 Import Pipeline

All external imports follow a controlled pipeline:

1. File Intake.
2. Validation.
3. Security Inspection.
4. Isolated Processing.
5. Import Report.
6. Controlled Integration.

## 11.2 File Validation

The processing pipeline verifies:

- Actual file format.
- Internal structure.
- File size.
- Integrity.
- Supported features.
- Processing constraints.

## 11.3 Security Controls

Imported content is treated as untrusted until its inspection is complete.

The system must not automatically execute imported scripts or macros.

Processing uses controlled isolation and quotas for:

- CPU.
- Memory.
- Storage.
- Processing duration.

Suspicious resources may be quarantined.

When adequate security cannot be established, integration is refused.

## 11.4 Export Controls

Exports use versioned adapters and generate reports when conversion limitations exist.

The original document remains preserved.

---

# 12. Asset and Media Management

## 12.1 Asset Model

FDKA manages:

- Original assets.
- Metadata.
- Derived assets.
- Previews.
- External references.
- Embedded resources.
- Generated resources.

## 12.2 Storage

SQLite stores asset metadata and relationships.

The filesystem stores original files and large resources.

Preview caches remain reconstructible.

## 12.3 Integrity

Assets use SHA-256 integrity hashes and controlled reference tracking.

The Asset & Reference Integrity Manager maintains:

- Asset registry.
- Hash records.
- Reference relationships.
- Dependency information.
- Orphan detection.
- Controlled cleanup.
- Integrity reports.

## 12.4 Deduplication

Deduplication is adaptive and security-aware.

Physical resource sharing is permitted only when security domains, permissions and retention policies are compatible.

Otherwise, resources remain physically separated.

Logical references, provenance, permissions, histories and lifecycle states remain independent even when physical storage is shared.

Deleting one reference must not remove an asset still used elsewhere.

An identical hash alone does not authorize resource sharing.

## 12.5 Transformations

Asset transformations are non-destructive.

Original assets remain preserved.

External downloads require user authorization.

Dependency reports identify resources required by documents and exports.

---

# 13. Storage, Transactions and Cross-Module Coordination

## 13.1 Storage Architecture

FDKA uses a hybrid storage model:

- SQLite for metadata, relationships, indexes and structured records.
- Filesystem storage for original documents and large assets.
- Reconstructible caches for derived information.

## 13.2 SQLite and Filesystem Consistency

Operations affecting both SQLite and filesystem resources require controlled coordination.

The architecture includes:

- Persistent operation registry.
- Isolated temporary workspace.
- File format and size verification.
- Hash and integrity verification.
- Controlled file activation.
- SQLite transaction validation.
- Transactional Outbox integration.
- Recovery and compensation procedures.

## 13.3 Atomicity Constraints

Atomic movement between different filesystems cannot be assumed.

The implementation must verify the relevant filesystem conditions and use a safe replacement strategy where required.

## 13.4 Interrupted Operations

Interrupted operations use persistent state and controlled recovery.

The system identifies completed, pending and uncertain steps.

Idempotent operations may be resumed when their preconditions remain valid.

Partially completed operations may require compensation.

When consistency cannot be established, the operation remains blocked for controlled intervention.

---

# 14. Event Reliability Framework

## 14.1 Event Architecture

FDKA uses adaptive event handling based on event criticality.

Ordinary events use lightweight transmission.

Important events receive persistent journal records.

Critical events require persistent records, processing acknowledgements and consistency verification.

## 14.2 Delivery Model

The delivery model is At-least-once with idempotent processing and reconciliation.

FDKA does not promise universal exactly-once delivery.

## 14.3 Reliability Components

The Event Reliability Framework includes:

- Event Registry.
- Event Journal.
- Delivery Manager.
- Deduplication Manager.
- Event Reconciliation.
- Event Security.
- Transactional Outbox.
- Transactional Inbox.

## 14.4 Delivery Controls

The framework provides:

- Unique event identifiers.
- Duplicate detection.
- Idempotent processing.
- Controlled retransmission.
- Processing acknowledgements.
- Monotonic sequence identifiers where ordering is required.
- Quarantine for events that cannot be safely processed.
- Retry limits.
- Reconciliation against authoritative data.

Critical events cannot be considered complete until their required acknowledgements and consistency checks are satisfied.

## 14.5 Event Categories

Representative events include:

- \`document.created\`
- \`document.updated\`
- \`version.created\`
- \`validation.requested\`
- \`validation.completed\`
- \`document.published\`
- \`document.archived\`
- \`knowledge.node.created\`
- \`knowledge.edge.created\`
- \`search.index.updated\`

---

# 15. Access Control and Security

## 15.1 Permission Architecture

FDKA integrates with Forge Security.

Permissions may be inherited from documentary spaces or restricted at document level.

Specific exceptions require justification and audit records.

## 15.2 Access Rules

The system prevents:

- Silent privilege escalation.
- Unauthorized document access.
- Unauthorized publication.
- Unauthorized restoration.
- Unauthorized resource deletion.
- Disclosure of the existence of resources outside the user's permissions.

## 15.3 Permission Re-evaluation

Permissions are checked at the relevant access boundaries.

Changes to access rights trigger appropriate re-evaluation of affected operations.

## 15.4 Extension Security

Extensions operate under controlled permissions.

The framework supports isolation, resource limits, monitoring and controlled deactivation.

Deactivating an extension must not silently destroy its associated data.

---

# 16. Backup, Recovery and Data Preservation

## 16.1 Backup Architecture

FDKA uses a multilayer backup architecture.

| Level | Purpose |
|---|---|
| Level 1 | Primary storage |
| Level 2 | Independent local backup |
| Level 3 | Optional external backup |
| Level 4 | Integrity verification and recovery |

A backup stored only on the same physical disk is insufficient protection against disk failure.

External or remote backup remains disabled by default and requires explicit authorization.

## 16.2 Backup Consistency

SQLite backups must preserve transactional consistency.

A simple copy of an actively modified database is not considered a sufficient backup procedure.

Snapshots and backup generations must remain identifiable and verifiable.

## 16.3 Backup Retention

The Backup Retention & Recovery Policy Manager governs retention according to:

- Document criticality.
- Scientific and documentary value.
- Dependencies.
- Required retention period.
- Available storage.
- Recovery objectives.

Reference versions and backups required for recovery cannot be silently removed by automatic retention.

Storage pressure triggers warnings and controlled policy evaluation rather than silent deletion.

## 16.4 Restoration

Restoration uses an isolated preparation environment.

The procedure includes:

1. Backup identification.
2. Integrity verification.
3. Schema verification.
4. File verification.
5. Relationship verification.
6. Hash verification.
7. Preparation of the restoration candidate.
8. Validation.
9. Controlled activation.
10. Recovery report.

The current state remains preserved until all required controls succeed.

Unverified restoration is blocked.

## 16.5 Recovery Kernel

FDKA includes a minimal Recovery Kernel intended to support essential recovery functions independently of non-essential services.

Its responsibilities include:

- State inspection.
- Integrity verification.
- Safe recovery preparation.
- Minimal recovery journaling.
- Coordination with the recovery system.

Recovery requires an exploitable and sufficiently verified recovery source.

The Recovery Kernel does not guarantee recovery when no reliable backup or valid recovery state exists.

---

# 17. Continuity and Degraded Operations

## 17.1 Continuity Manager

The FDKA Continuity & Degraded Operations Manager coordinates service availability and controlled degradation.

Each module remains responsible for protecting its own data and essential functions.

The central manager coordinates dependencies, isolation, priorities and recovery.

## 17.2 Operational States

The framework defines four states:

- Operational.
- Degraded.
- Isolated.
- Recovery.

## 17.3 Continuity Rules

Representative cases:

| Failure | Expected behavior |
|---|---|
| Search unavailable | Direct document access remains available where possible |
| Knowledge Graph unavailable | Document access continues without graph services |
| Export unavailable | Original documents remain preserved |
| Validation unavailable | Publication is blocked when validation is mandatory |
| Extension failure | Affected extension is isolated |
| Main database unavailable | Unsafe writes are blocked and recovery is initiated |

## 17.4 Recovery

Recovery is progressive.

Healthy services remain operational when their dependencies allow it.

Services relying on uncertain data remain restricted until consistency is established.

No degraded state may silently compromise data integrity or security.

---

# 18. Risk and Integrity Management

## 18.1 FDKA Risk & Integrity Manager

The FDKA Risk & Integrity Manager centralizes risk registration, incident coordination, integrity monitoring and recovery oversight.

Each module remains responsible for identifying and managing risks within its own operational scope.

## 18.2 Risk Management Lifecycle

Every significant risk must include:

1. Risk description.
2. Affected components.
3. Causes and conditions.
4. Preventive measures.
5. Detection mechanisms.
6. Response procedures.
7. Recovery procedures.
8. Residual risk.
9. Responsible authority.
10. Verification evidence.

A risk cannot be considered eliminated merely because a mitigation has been designed.

## 18.3 Residual Risk Classification

| Level | Meaning |
|---|---|
| R0 | Unacceptable; blocks the affected validation |
| R1 | Mandatory mitigation or exceptional documented derogation |
| R2 | Reduced and subject to monitoring |
| R3 | Documented and explicitly accepted |
| R4 | Controlled and accepted with supporting evidence and known limitations |

Derogations require justification, an assigned responsible authority, an expiry or review date and revocation conditions.

## 18.4 Incident Coordination

Combined incidents use coordinated recovery.

The framework isolates unstable components, preserves healthy resources, repairs locally when safe and coordinates recovery across interdependent modules when necessary.

If consistency remains uncertain, affected operations are blocked.

---

# 19. Observability, Diagnostics and Audit

## 19.1 Observability Framework

FDKA provides an integrated Observability & Audit Framework.

Its components include:

- Diagnostic Manager.
- Event Logger.
- Audit Trail Manager.
- Performance Monitor.
- Integrity Monitor.
- Incident Correlation Engine.
- Diagnostic Report Generator.

## 19.2 Log Categories

The framework distinguishes:

- Operational logs.
- Security logs.
- Integrity and recovery logs.

## 19.3 Severity Levels

Incidents use the following severity levels:

- Informational.
- Low.
- Moderate.
- High.
- Critical.

## 19.4 Audit Records

Significant events include, where applicable:

- Incident identifier.
- Timestamp.
- Affected component.
- Context.
- Severity.
- Response.
- Resolution state.

## 19.5 Journal Protection

Important events use protected local journals and cryptographic chaining.

Access rights are separated from operational permissions.

Journal integrity checks and backup procedures are provided.

Cryptographic chaining helps detect certain modifications but does not independently prove the truth or authenticity of every recorded statement.

## 19.6 Metrics and Telemetry

Essential operational metrics are collected locally.

Advanced metrics remain optional and configurable.

No external telemetry is transmitted without explicit authorization.

Collection frequency and retention adapt to available resources and configured policies.

---

# 20. Schema Evolution and Compatibility

## 20.1 Compatibility Architecture

The Compatibility & Evolution Manager governs changes to schemas, formats, adapters and extension contracts.

## 20.2 Components

The architecture includes:

- Schema Registry.
- Migration Manager.
- Compatibility Checker.
- Schema Validator.
- Backup Coordinator.
- Migration History.

## 20.3 Migration Controls

Migrations must be:

- Versioned.
- Traceable.
- Validated.
- Recoverable.
- Compatible with applicable historical data.

Simple and verifiable migrations may be automated according to policy.

Complex migrations require confirmation.

Dangerous or unverifiable migrations are blocked.

## 20.4 Format and Extension Evolution

Historical document formats remain identifiable.

Deprecation must be announced and documented.

Original documents remain preserved.

Extension compatibility is evaluated before activation.

Schema migration and document-content conversion remain distinct operations.

---

# 21. Collaboration and Document Dependencies

## 21.1 Collaboration Architecture

FDKA uses hybrid collaboration mechanisms.

Temporary locking protects sensitive documents and operations.

Document branches or independent workspaces support other collaboration scenarios.

## 21.2 Conflict Management

Automatic merging is permitted only when compatibility and safety can be established.

Incompatible changes require human resolution.

Both proposals remain preserved until resolution.

All significant conflict-resolution operations are traceable.

## 21.3 Dependency Management System

The Dependency Management System maintains typed and versioned dependencies.

It supports:

- Direct dependency analysis.
- Transitive dependency analysis.
- Impact analysis.
- Provenance tracking.
- Criticality evaluation.
- Controlled propagation.

## 21.4 Dependency Categories

Dependencies are classified as:

- Mandatory.
- Optional.
- Historical.
- Informational.

A source-document modification may trigger notifications and re-evaluation of dependent documents.

It does not automatically modify their content.

---

# 22. Internationalization

FDKA is designed for French and English from the initial architecture.

The system supports:

- UTF-8 and Unicode.
- Potential right-to-left language support.
- Separate interface and document languages.
- Regional formatting.
- Normalized scientific values.
- Multilingual search.

Original source content is not automatically translated.

Translations are maintained as distinct versions linked to their original documents.

Automatically generated translations must be identified as such and cannot be considered scientifically validated by default.

---

# 23. Performance and Resource Management

## 23.1 FACA Integration

FDKA integrates with FACA resource-management modes:

- Economy.
- Balanced.
- Performance.
- Custom.

## 23.2 Operation Priorities

| Priority | Operations |
|---|---|
| Critical | Saving, integrity and essential recovery |
| High | Direct user-requested operations |
| Normal | Indexing and routine processing |
| Low | Index reconstruction |
| Deferred | Optional semantic processing |

## 23.3 Resource Pressure

When resource pressure occurs, FDKA must:

1. Protect essential operations.
2. Reduce optional workloads.
3. Suspend non-essential operations where necessary.
4. Inform the user of significant limitations.
5. Resume suspended work progressively when resources permit.

Essential data-integrity operations cannot be silently sacrificed to improve performance.

---

# 24. APIs and Intermodule Contracts

## 24.1 API Architecture

FDKA uses a hybrid API architecture.

It includes:

- Native internal APIs.
- Stable public extension APIs.
- Specialized interfaces for sensitive operations.

## 24.2 Service Contracts

The initial service architecture includes:

- DocumentService.
- DocumentVersionService.
- ValidationService.
- PublicationService.
- SourceService.
- KnowledgeGraphService.
- SearchService.
- ImportExportService.
- AccessControlService.

## 24.3 Interface Requirements

Interfaces must use typed and versioned contracts.

Modules must not directly access the internal database tables of other modules.

Common result and error structures use ForgeResult and ForgeError conventions.

Intermodule communication uses defined events and service contracts.

---

# 25. Quality Assurance and Resilience Testing

## 25.1 Validation Framework

FDKA includes a Validation & Resilience Testing Framework supported by FDTL.

Testing adapts to component criticality and operational risk.

## 25.2 Test Categories

The testing architecture covers:

- Unit tests.
- Integration tests.
- Data-integrity tests.
- Conversion tests.
- History and restoration tests.
- Security tests.
- Permission tests.
- Search tests.
- Performance tests.
- Compatibility tests.
- Interruption and recovery tests.
- Cross-module consistency tests.
- Non-regression tests.

## 25.3 Critical Test Scenarios

The test framework must cover:

- SQLite corruption.
- Missing or altered files.
- Duplicate or lost events.
- Interrupted multi-module operations.
- Concurrent document conflicts.
- Backup restoration.
- Revoked permissions.
- Suspicious imports.
- Memory pressure.
- Incompatible extensions.
- Schema migrations.
- Asset reference inconsistencies.
- Recovery after partial processing.

## 25.4 FDTL

FDTL maintains test corpora, datasets, document formats, difficult conversion cases, recovery scenarios and reproducible test reports.

## 25.5 Tooling

The implementation may use:

- pytest.
- pytest-qt.
- coverage.
- mypy or Pyright.
- Ruff.

Tool selection remains dependent on the actual implementation architecture and project constraints.

---

# 26. Acceptance Criteria and Governance

## 26.1 Progressive Validation

FDKA uses three distinct validation gates.

### Gate 1 — Architecture Approved

The architecture, interfaces, responsibilities, dependencies and risk controls have been reviewed and formally approved.

### Gate 2 — Implementation Verified

The corresponding implementation has been tested against its requirements and applicable acceptance criteria.

### Gate 3 — Production Ready

The integrated system has satisfied the required operational, security, resilience, compatibility and recovery conditions.

Passing one gate does not automatically imply passing the next.

## 26.2 Module-Level Acceptance

Validation proceeds module by module.

Dependencies are reviewed before integrated acceptance.

Critical functions receive global integration tests.

Unresolved high-risk issues block the corresponding validation.

Non-critical issues may be deferred when documented and accepted under the risk policy.

## 26.3 Evidence

Acceptance requires verifiable evidence appropriate to the validation level.

Architectural documents provide design evidence.

Implementation tests provide implementation evidence.

Operational tests and reports provide production-readiness evidence.

---

# 27. Technical Diagrams

The FDKA documentation set includes the following architectural diagrams:

1. System Context Diagram.
2. Component Architecture Diagram.
3. Data Architecture Diagram.
4. Workflow Diagram.
5. Knowledge Graph Diagram.
6. Security Architecture Diagram.
7. Deployment & Runtime Diagram.
8. Sequence & Interaction Diagrams.

The diagram architecture supports UML 2.x, C4, ERD, BPMN, activity diagrams, Mermaid and SVG.

Textual diagram sources remain version-controlled alongside rendered outputs.

The source representation and its rendered form are preserved as separate related resources.

---

# 28. Implementation Constraints and Dependencies

FDKA implementation must respect the general Project Forge architecture.

The principal dependencies are:

| Forge subsystem | FDKA dependency |
|---|---|
| Forge Core | Core services and application lifecycle |
| Forge Security | Authentication, authorization and security policies |
| FACA | Resource management and workload adaptation |
| Module System | Module registration and lifecycle |
| Data Architecture | Storage coordination and persistence conventions |
| Runtime | Execution and processing environment |
| UI Framework | Document Studio integration |
| Integration Architecture | Intermodule contracts and event communication |
| Testing Architecture | Shared test infrastructure |
| Deployment Architecture | Installation, compatibility and update environment |

FDKA does not duplicate these responsibilities.

Its internal services integrate with the relevant Forge interfaces.

Implementation sequencing must respect these dependencies.

---

# 29. Principal Architectural Risks

The following risks require explicit implementation and verification controls.

| Risk | Principal control |
|---|---|
| Document loss | Persistent history, backup and controlled recovery |
| Database/filesystem inconsistency | Transaction coordination and reconciliation |
| Corrupted assets | Integrity verification and quarantine |
| Unsafe deduplication | Security-domain checks and independent logical references |
| Duplicate or lost events | Outbox, Inbox, idempotence and reconciliation |
| Interrupted operations | Persistent state and adaptive recovery |
| Concurrent modification | Version checks, locking and conflict resolution |
| Unauthorized access | Forge Security integration and permission re-evaluation |
| Unsafe imported content | Inspection, isolation and resource limits |
| Incompatible migrations | Schema registry, validation and controlled activation |
| Service failure | Continuity management and degraded operation |
| Resource exhaustion | FACA priorities and optional-workload reduction |
| Unreliable backups | Independent backup generations and restoration tests |
| Incomplete audit records | Protected journals and integrity checks |

Each risk must receive a detailed module-level treatment during implementation planning, including prevention, detection, response, recovery and residual-risk assessment.

The existence of an architectural control does not establish that the associated risk has already been eliminated.

---

# 30. Architecture Status and Document Governance

## 30.1 Architectural Status

The FDKA architecture and its complementary technical review have been consolidated into this specification.

The architectural decisions described here reflect the validated design direction for FDKA.

## 30.2 Implementation Status

The mechanisms described in this specification are architectural requirements and planned implementation capabilities unless separately verified.

No implementation, test campaign or production-readiness result is claimed by this document.

## 30.3 Approval Status

This version has received formal owner approval.

Its architectural status is **Architecture Approved**.

## 30.4 Change Management

Subsequent changes must:

- Identify the affected sections.
- Explain the reason for modification.
- Evaluate architectural consequences.
- Identify affected dependencies.
- Review associated risks.
- Preserve the document history.
- Receive the required approval.

## 30.5 Document Control

**Document:** FDKA — Master Architecture Specification  
**Identifier:** FORGE-FDKA-MAS-001  
**Version:** 1.2  
**Status:** Architecture Approved  
**Owner:** Project Forge

**End of document.**