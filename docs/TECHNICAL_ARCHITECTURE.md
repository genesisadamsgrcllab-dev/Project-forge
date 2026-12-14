# Technical Architecture

**Project Forge — Beyond the Known**

Status: proposed architecture for discussion and prototyping. It is not a claim that these modules already exist in code.

## 1. Architectural goals

- Run locally on modest Windows hardware.
- Keep core workflows available offline.
- Separate interface, application logic and persistence.
- Make modules understandable and testable in isolation.
- Avoid premature microservices, cloud dependencies and plugin execution.
- Preserve user data in portable, documented formats.

## 2. Proposed application shape

Start as a **modular monolith**: one desktop application, internally separated into clear modules. This is simpler to develop and debug than a distributed system, while leaving room for later extraction if justified.

Candidate stack (not yet locked):
- Python for application logic.
- A lightweight desktop UI framework; PySide6 is a candidate to evaluate.
- SQLite for structured local metadata.
- Markdown and ordinary files for human-readable project notes.
- Git CLI integration, invoked explicitly and safely.
- Standard Python logging for diagnostic records.

Before committing to dependencies, compare installation size, offline installation options, RAM use, Windows compatibility and license terms.

## 3. Layer boundaries

### Presentation layer
Responsible for windows, navigation, forms, lists, status indicators and accessible interaction.

It must not issue SQL directly or run shell commands itself.

### Application layer
Contains user workflows and orchestration:
- create / open / archive project
- add and edit notes
- record an experiment
- update milestone state
- request Git status or a permitted Git action
- export or back up data

### Domain layer
Contains the concepts and rules:
- Project
- Workspace
- Note
- Experiment
- Milestone
- ActivityRecord

Keep domain objects independent of UI framework and database implementation.

### Infrastructure layer
Provides concrete implementations:
- SQLite repositories
- filesystem access
- backup / export
- Git adapter
- logging
- configuration

## 4. Proposed module map

```text
forge/
  app/
    main.py
    bootstrap.py
  presentation/
    windows/
    views/
    widgets/
    resources/
  application/
    services/
    commands/
    queries/
  domain/
    models/
    rules/
  infrastructure/
    persistence/
    filesystem/
    git/
    logging/
  shared/
    errors.py
    settings.py
tests/
  unit/
  integration/
docs/
  ...
```

This is a conceptual layout. Names and package boundaries should be refined after the first vertical slice.

## 5. Initial data model

### Project
- id: stable UUID
- name
- description
- root_path
- category
- status
- created_at
- updated_at

### Note
- id
- project_id
- title
- relative_path or content
- created_at
- updated_at

### Experiment
- id
- project_id
- title
- hypothesis / objective
- procedure summary
- observations
- conclusion
- created_at

### Milestone
- id
- project_id
- title
- status
- target_date (optional)
- completed_at (optional)

### ActivityRecord
- id
- project_id (optional)
- action
- summary
- timestamp

Use foreign keys, migrations and validation. Do not store passwords, access tokens or private keys in project metadata or logs.

## 6. Persistence strategy

- SQLite stores structured metadata and relationships.
- User documents remain ordinary Markdown or files where practical.
- Store paths as paths, not assumptions about one fixed drive.
- Use transactions for multi-step database changes.
- Provide explicit backup and restore workflows.
- Version the schema and maintain migrations.
- Never silently overwrite user files during restore.

## 7. Git integration boundary

Git operations are performed by a dedicated adapter:
- detect whether a project is a repository
- read status and current branch
- display pending changes
- offer explicit commit / pull / push actions only when configured
- show command outcome and errors

Do not execute arbitrary command strings supplied by project content. Do not store credentials. Do not auto-push, auto-merge or discard changes without confirmation.

## 8. Module communication

Presentation calls application services.
Application services use domain rules and infrastructure interfaces.
Infrastructure returns structured results or typed errors.
Domain logic never imports presentation or infrastructure modules.

Avoid a global event bus until a concrete need appears. Direct service calls are easier to understand for the MVP.

## 9. Error handling and observability

- Show concise, actionable messages to the user.
- Record technical details in a local rotating log.
- Redact secrets and sensitive paths where feasible.
- Separate expected validation errors from unexpected exceptions.
- Never silently swallow failures.

## 10. Security and data safety

- Treat imported project files as untrusted input.
- No automatic execution of scripts, macros or extensions.
- Validate paths and prevent unintended writes outside the selected workspace.
- Use least privilege and explicit confirmation for destructive operations.
- Keep backups separate from the primary data store.
- Document how to export and delete local Forge data.

## 11. Testing strategy

- Domain unit tests for validation and state transitions.
- Repository tests for persistence and migrations.
- Application-service tests using temporary directories and test databases.
- Git adapter tests using temporary local repositories.
- UI smoke tests for startup and core navigation.
- Manual verification on the actual Windows target.

## 12. First vertical slice

Build one complete, narrow workflow before adding many screens:

1. Launch Forge.
2. Create a project with name and location.
3. Persist it.
4. Show it in the project list.
5. Close and relaunch.
6. Reopen the project and add a Markdown note.
7. Verify files and metadata remain intact.
8. Run tests and record known limitations.

This validates the UI, application layer, domain model, filesystem and persistence together.

## 13. Decisions to validate before implementation

- PySide6 versus a smaller UI option
- SQLite versus filesystem-only metadata for the earliest prototype
- Portable folder layout and backup format
- Whether Git is detected through the installed CLI or a library
- Packaging approach for offline Windows installation
- Minimum supported Python version

## Related documents

- [Product Scope](PRODUCT_SCOPE.md)
- [Project Charter](../PROJECT_CHARTER.md)
- [Roadmap](../ROADMAP.md)
- [Brand direction](BRAND.md)
- [Security policy](../SECURITY.md)
