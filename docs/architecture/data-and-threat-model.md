# Data model and threat model

Status: proposed.

## Core records

All records have a UUID and UTC timestamps.

| Record | Owner | Key fields |
|---|---|---|
| Project | `core` | name, root_path, status |
| Note | `workspaces` | project_id, relative_path, title |
| Milestone | `workspaces` | project_id, title, status, target_date |
| Experiment | `research` | project_id, objective, observations, conclusion |
| Document | `documents` | project_id, format, current_revision_id |
| Revision | `documents` | document_id, content_hash, author |
| AuditEntry | `security` | actor, action, target, outcome |

SQLite holds metadata and relations; my content stays in ordinary files. The schema is versioned through migrations.

## Threats and controls

| Threat | Control | Lot |
|---|---|---|
| A crafted path writes outside the workspace | Resolve paths and reject escapes | 3 |
| Imported content runs code | No automatic execution | 3 |
| Git hooks or config in an untrusted repository run commands | Fixed arguments, hooks disabled, explicit trust per repository | 4 |
| Secrets leak into logs or project files | OS credential store and log redaction | 3 |
| A failed migration or restore destroys data | Backup first, transactions, restore to a new location | 3 |
| A model or tool output triggers actions | Treat as data; permission and confirmation required | 7 |
| A malicious extension or package | Manifest validation, isolation, manual install | 8 |

## Limits

These controls are design requirements, not verified protections. I have not decided on database encryption.
