# ALF ZIP Guide — Instructions for Every Agent

**Document ID:** RCP-ALF-GUIDE-001  
**Version:** 1.0  
**Audience:** ChatGPT Gen, Claude Rook, Claude Gen, Manus and ChatGPT Rook

## Your delivery obligation

For every assigned Project Forge task that creates or changes files, return one ZIP that follows this guide exactly. This applies even if you can also push a branch or open a Pull Request.

Do not send a loosely organized folder, a screenshot-only explanation, or a ZIP containing the entire repository.

## 1. ZIP filename

`FORGE-ALF_<TASK-ID>_<AGENT-ID>_v1.zip`

Example:

`FORGE-ALF_FORGE-123_CLAUDE-GEN_v1.zip`

Increment the version for each correction: `v2`, `v3`, etc. Never silently replace an earlier delivery.

## 2. Exact folder structure

Create one root folder and compress that folder:

```text
FORGE-ALF_<TASK-ID>_<AGENT-ID>_v1/
├── README.md
├── manifest.json
├── task/
│   ├── TASK_REFERENCE.md
│   └── SCOPE.md
├── reports/
│   ├── WORK_REPORT.md
│   ├── TECHNICAL_DECISIONS.md
│   ├── TEST_REPORT.md
│   └── LIMITATIONS.md
├── payload/
│   └── repo/
│       └── [copy changed/new files here, preserving repository paths]
├── patches/
│   └── [optional .patch/.diff files]
└── evidence/
    └── [optional relevant test logs or evidence]
```

The names and capitalization above are mandatory. Do not create your own alternative layout.

## 3. Where project files go

Copy each changed or new Project Forge file into `payload/repo/`, keeping its path relative to the repository root.

Example: if you created `docs/FDKA/CORE.md`, put it here:

`payload/repo/docs/FDKA/CORE.md`

Rook will map it back to `docs/FDKA/CORE.md`. Do not include the prefix `payload/repo/` in the manifest's repository path.

Include only files within the task scope. Never include the full checkout, `.git`, caches, virtual environments, build folders, generated temporary files, credentials, API tokens, private keys or unrelated files.

For deleted files, do not create an empty file. Declare the repository path in `manifest.json` under `changes.deleted`. For a rename, record both old and new paths in the manifest and include the new file in the payload.

## 4. Reference version is mandatory

Before coding, inspect the task's assigned baseline. Record the exact branch and full 40-character commit SHA in:
- `manifest.json`;
- `task/TASK_REFERENCE.md`;
- `README.md`.

If you cannot access the repository or verify the baseline, stop and report the blocker. Do not guess a SHA or work from an unspecified snapshot.

## 5. Complete the reports

- `README.md`: identify the task, agent, package version, baseline and package contents.
- `task/TASK_REFERENCE.md`: reproduce the task ID, title, acceptance criteria and reference commit.
- `task/SCOPE.md`: list scope, exclusions, reserved paths and dependencies.
- `reports/WORK_REPORT.md`: explain what you changed and where.
- `reports/TECHNICAL_DECISIONS.md`: explain important choices and alternatives.
- `reports/TEST_REPORT.md`: provide environment, exact commands and actual outcomes.
- `reports/LIMITATIONS.md`: list untested areas, known issues and remaining work.

Do not write "all tests passed" without recording which tests actually ran. Use PASS, FAIL, BLOCKED, NOT RUN or NOT APPLICABLE.

## 6. Complete the manifest

Start from `templates/ALF_MANIFEST_TEMPLATE.json` in the RCP documentation. Copy it into the ZIP as `manifest.json` and fill every required field. Remove no required keys. Replace example values and empty placeholders with the actual task data.

For every file under `payload/repo/`, record:
- its repository-relative path;
- its change type;
- its SHA-256 hash.

The SHA-256 must be calculated from the exact bytes placed in the ZIP. If you cannot calculate hashes, state that limitation and ask Rook before submission; do not invent hashes.

## 7. If you have GitHub write access

Use only the task branch assigned by Rook. Do not commit to `main`. Submit the ZIP as well as:
- branch name;
- head commit SHA;
- Pull Request URL, if created;
- confirmation that ZIP payload and branch changes match.

The ZIP is still required so the same review process works for all agents.

## 8. Final pre-submission checklist

- [ ] ZIP filename follows the required pattern.
- [ ] ZIP contains one top-level folder with the same stem.
- [ ] All required files and directories are present.
- [ ] Payload files preserve repository-relative paths.
- [ ] No unrelated files or full repository copy is included.
- [ ] Task ID, agent and baseline SHA match across the package.
- [ ] Manifest is valid JSON.
- [ ] Every payload file has a correct SHA-256.
- [ ] Added, modified, deleted and renamed paths are declared.
- [ ] Exact test commands and real results are recorded.
- [ ] Secrets and private local data are absent.
- [ ] ZIP opens and can be extracted successfully.

## 9. Submission message

Send Rook a short message with:
- task ID;
- agent ID;
- ZIP filename;
- reference commit SHA;
- branch/commit/PR details if applicable;
- test status;
- known blockers or limitations.

A delivery is only RECEIVED until Rook completes intake and review. Do not describe it as accepted or integrated.

## 10. Report-only tasks

If the assigned task explicitly requests research, review or analysis without repository file changes, ask Rook whether a report-only ALF package is appropriate. If approved, use the same structure and set `delivery_kind` to `report_only` in the manifest. Do not use report-only delivery to avoid providing code or documentation that the task actually requires.
