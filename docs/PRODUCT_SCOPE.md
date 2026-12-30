# Product Scope

**Project Forge — Beyond the Known**

This document separates the long-term ambition from the first practical, maintainable release.

## Product purpose

Project Forge is a personal computing laboratory: a place to learn, build, investigate and document technical work. It should help its creator develop real skills and progressively support research projects, including the long-term satellite ambition.

Forge is a tool and environment—not the final mission itself.

## Product principles

- **Useful before impressive:** prioritize working tools and repeatable workflows over spectacle.
- **Lightweight:** respect modest hardware and avoid unnecessary background services.
- **Offline-first:** core workflows should remain usable without a network where practical.
- **Modular:** keep capabilities separable so features can be added or removed safely.
- **Transparent:** clearly distinguish implemented, experimental, planned and unavailable features.
- **User-owned:** keep project data portable and accessible; avoid lock-in.
- **Secure by default:** do not run downloaded extensions or scripts automatically.
- **Craft:** coherent visual language, deliberate typography, consistent vector icons and purposeful interaction.

## Intended users

Initial user: one learner and maker working on a modest Windows computer.

Future possibility: trusted collaborators joining selected projects. Collaboration is not a requirement for the first milestone.

## Initial MVP

The first release should prove a small set of workflows end to end:

1. Create and organize local projects.
2. Open project folders and track basic metadata.
3. Keep notes, experiment records and decisions alongside project files.
4. Provide a lightweight task / milestone view.
5. Integrate with Git through safe, explicit user actions.
6. Offer a simple local dashboard for project status.
7. Store essential metadata locally using a documented format.

The MVP should be small enough to build, test and maintain by a beginner while learning.

## Explicitly out of scope for the first MVP

- Hosted accounts and multi-user collaboration
- Payment processing, donations and paid competitions
- Public plugin marketplace
- Automatic execution of arbitrary extensions
- Heavy AI services as a required dependency
- Complex cloud synchronization
- Full IDE replacement
- Satellite flight control or safety-critical systems

These may be reconsidered only after the core product is useful and security, cost, and maintenance implications are assessed.

## Platform constraints

The current development target is a Windows 11 computer with an Intel Core i3 and 4 GB RAM. Keep dependencies modest, document installation sizes, and avoid assuming continuous internet access.

## Success criteria for the first milestone

- A user can create, reopen and organize a project without network access.
- Project metadata persists after restart.
- Notes and experiment records are easy to export or back up.
- Git operations are visible and user-confirmed.
- The application starts reliably on the target machine.
- Setup and usage instructions are understandable to a learner.
- No planned feature is presented as already implemented.

## Decisions still open

The packaging strategy, storage schema, Git integration approach and first supported workflow must be evaluated before implementation. PySide6 is chosen for the UI ([ADR-0002](adr/0002-desktop-ui-pyside6.md)); SQLite remains a candidate.

## Relationship to other documents

- [Project Charter](../PROJECT_CHARTER.md)
- [Roadmap](../ROADMAP.md)
- [Brand direction](BRAND.md)
- [Contribution guide](../CONTRIBUTING.md)
- [Security policy](../SECURITY.md)
