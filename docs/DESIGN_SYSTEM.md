# Project Forge — Design System & UX Foundation

**Status:** proposal for review  
**Purpose:** establish a coherent visual language and navigation before implementing screens.  
**Brand:** Beyond the Known.

> Keep learning. Keep building. Keep beauty beyond what is known.

This document describes a proposed foundation, not a claim that the interface has already been implemented. Tokens and screen details may be adjusted after a first prototype and usability review.

## 1. Design intent

Forge should feel like a carefully built personal engineering instrument: calm, precise, tactile, readable, and quietly distinctive.

- Prefer clarity and purposeful hierarchy over decoration.
- Make technical information approachable without making the product feel childish.
- Keep the interface lightweight and responsive on modest hardware.
- Use consistent patterns, but avoid making every screen look like the same generic dashboard.
- Do not imply that planned, experimental, or unavailable capabilities are already operational.

## 2. Visual direction

### Proposed palette

| Token | Proposed value | Use |
|---|---|---|
| Forge Graphite | `#20252B` | Primary dark surfaces, navigation |
| Carbon | `#303840` | Secondary dark surfaces |
| Paper | `#F4F2ED` | Main light background |
| Chalk | `#FFFFFF` | Cards and elevated content |
| Slate | `#68727C` | Secondary text and neutral icons |
| Signal Copper | `#B86E45` | Restrained primary accent, selected states |
| Success | `#347A58` | Confirmed successful states |
| Warning | `#9A6A20` | Caution and attention |
| Danger | `#B44747` | Destructive actions and errors |

Use the accent sparingly. Avoid neon gradients, excessive glow, rainbow status colors, and decorative gradients that reduce contrast or make Forge resemble a template.

### Theme strategy

- Begin with a light theme using Paper and Chalk.
- Keep token names semantic so a dark theme can be added without rewriting components.
- Dark theme is a later milestone, not a prerequisite for the first functional prototype.
- Never communicate state by color alone; pair color with text and/or a recognizable icon.

## 3. Typography

- Use a readable system sans-serif stack initially to avoid large font downloads and improve offline portability.
- Use a monospace face only for code, identifiers, hashes, and technical values.
- Establish a restrained scale: page title, section heading, component title, body, supporting text, and compact metadata.
- Prefer comfortable line height and clear labels over dense, tiny text.
- Avoid all-caps for long labels; reserve it for short category markers.

## 4. Layout and spacing

- Use a consistent spacing scale based on 4 px: 4, 8, 12, 16, 24, 32, 40, 48.
- Keep content aligned to a stable grid.
- Use panels and cards only when they clarify grouping or actions; avoid card-on-card nesting.
- Provide clear empty states with one useful next action.
- Keep important actions visible and secondary actions in contextual menus.
- Design for resizable desktop windows and lower-resolution displays; do not assume a large monitor.
- Respect keyboard navigation and sensible focus order.

## 5. Navigation model

Proposed primary areas:

1. **Home** — overview, recent activity, next milestones, and quick actions.
2. **Projects** — local project list, details, folders, status, and project-specific notes.
3. **Lab** — experiments, observations, and reproducible records.
4. **Learn** — learning plans, resources, and progress.
5. **Research** — references, questions, and structured investigation notes.
6. **Git** — repository status and explicit version-control actions.
7. **Settings** — storage, appearance, backup/export, and application preferences.

Collaboration, extensions, competitions, payments, and cloud services remain outside the initial MVP. They should not appear as active navigation destinations until there is a real, safe implementation.

## 6. Core components

### Buttons
- Primary: one clear action per view where possible.
- Secondary: non-destructive supporting action.
- Quiet: low-emphasis action such as opening details.
- Destructive: explicit label, confirmation, and no accidental default focus.

### Fields
- Persistent labels; placeholders are examples, not substitutes for labels.
- Show validation close to the field.
- Preserve user input when validation fails.
- Use plain language for errors and explain how to correct them.

### Status indicators
Use a consistent icon + label + optional color combination. Proposed statuses: Draft, Planned, Active, Paused, Complete, Failed, and Archived. Avoid ambiguous labels such as “live” when a feature is only simulated.

### Lists and tables
- Clear row hierarchy and predictable sorting.
- Keyboard-accessible selection.
- Empty, loading, error, and populated states.
- Avoid excessive columns on smaller windows.

### Dialogs
Use dialogs for focused confirmation or short tasks, not as a substitute for full-page workflows. Destructive confirmation must state what will happen.

## 7. Iconography

- Use a single coherent vector icon set or a curated custom SVG set.
- Icons must have consistent stroke weight, optical size, and alignment.
- Prefer SVG/vector assets for crisp scaling.
- Do not use emoji as interface icons.
- Give icon-only controls accessible names and tooltips.
- Pair unfamiliar icons with text until their meaning is established.

## 8. Motion and feedback

- Motion is functional: acknowledge selection, reveal hierarchy, or confirm an action.
- Keep transitions short and subtle; provide reduced-motion behavior where supported.
- Every operation that changes data should provide visible feedback.
- Do not use animation to disguise delays or imply background work that is not happening.

## 9. Accessibility and usability baseline

- Target WCAG 2.2 AA contrast where practical.
- Support keyboard-only navigation and visible focus.
- Do not rely solely on color, sound, or animation.
- Use understandable wording and consistent terminology.
- Make destructive actions reversible where feasible; provide backup/export before risky operations.
- Test at modest window sizes and with scaling enabled.

## 10. Screen map for the first prototype

### Home
- Welcome/header with current workspace
- Recent projects
- Next milestones
- Recent activity
- Quick action: create project

### Projects
- Search and filter
- Project list
- Create/open project
- Project detail: description, status, path, milestones, notes, activity

### Lab
- Experiment list
- Create experiment
- Record hypothesis, method, observations, outcome, and attachments/references
- Clearly mark incomplete or simulated records

### Git
- Repository detection and status
- Show changed files and current branch
- Explicit stage/commit/pull/push actions
- Confirmation and understandable error reporting
- Never silently commit, overwrite, or publish user files

### Settings
- Data location
- Backup/export and restore guidance
- Theme preference
- Application diagnostics
- About/version information

## 11. Implementation discipline

- Translate tokens into a small theme module rather than scattering literal colors and spacing throughout the code.
- Build reusable components only after at least two real screens demonstrate the same need.
- Keep UI logic separate from domain and persistence logic.
- Prefer local, offline-first behavior.
- Record accessibility and usability issues as tasks, not as informal notes.
- Validate the first prototype with actual workflows before adding visual polish.

## 12. Decisions still open

- Final framework and widget toolkit
- Exact font fallback list for supported systems
- Final icon library and licensing review
- Whether the sidebar is collapsible in MVP
- Dark theme timing
- Final palette after contrast and usability checks

## 13. First design validation

Before calling the design system stable, review:
- Can a beginner create and find a project without instruction?
- Are current, planned, and experimental features unmistakably distinct?
- Can all primary actions be completed with keyboard navigation?
- Is the UI legible on the target low-memory Windows machine?
- Does the interface feel coherent without gradients or decorative effects?

---

**Next document candidate:** detailed MVP screen specifications and interaction states, followed by a minimal runnable prototype plan.
