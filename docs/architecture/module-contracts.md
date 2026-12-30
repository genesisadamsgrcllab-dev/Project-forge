# Module contracts

Status: proposed. None of these modules is implemented yet.

## Rules

- A module owns its data. Others reach it only through its public ports.
- `domain` imports no framework. `application` never imports PySide6 or SQLite.
- Every consequential action passes a permission check in the application layer.
- Errors cross boundaries as typed Forge errors with a stable code.
- Direct calls come first. I add events only when a real workflow needs them.

## Modules

| Module | Owns | Main port operations | Lot |
|---|---|---|---|
| `core` | Projects, workspaces, settings, module registry | `create_project`, `open_project`, `register_module` | 2 |
| `security` | Permissions, secrets, audit log | `authorize`, `record_audit`, `get_secret` | 3 |
| `storage` | Migrations, transactions, backup | `migrate`, `backup`, `restore` | 3 |
| `desktop` | PySide6 views and navigation (inbound adapter) | calls application ports only | 4 |
| `workspaces` | Notes, milestones, explicit Git actions | `add_note`, `update_milestone`, `git_status` | 4 |
| `documents` (FDKA) | Documents, versions, sources, links, search | `save_revision`, `search`, `export` | 5 |
| `engineering` | Build tasks, embedded and robotics workbench | `run_task`, `cancel_task` | 6 |
| `research` | Experiments, observations, datasets | `record_experiment`, `add_observation` | 6 |
| `learning` | Challenges and progress | `start_challenge`, `record_progress` | 6 |
| `ai` | Providers, agents, tool permissions, MCP | `complete`, `invoke_tool` | 7 |
| `automation` | Workflows, schedules, bounded retries | `run_workflow`, `cancel_workflow` | 7 |
| `ecosystem` | Extensions, sharing, ALF validation | `validate_package`, `install_extension` | 8 |

## First user journeys

1. I create a project, close Forge, reopen it and find it unchanged.
2. I add a note offline and export it as Markdown.
3. I see the Git status and confirm a commit explicitly.
4. I back up my data and restore it without silently overwriting files.
