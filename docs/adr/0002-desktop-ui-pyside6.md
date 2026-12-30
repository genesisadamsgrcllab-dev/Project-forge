# ADR-0002: PySide6 for the desktop interface

**Status:** accepted once I merge this change.

## Context

I want an offline-first desktop application for a modest machine (Windows 11, Intel Core i3, 4 GB RAM). My documents disagreed on whether the UI framework was settled.

## Decision

I will build the desktop interface with Python and PySide6 (Qt for Python).

## Consequences

- The domain and application layers must not import PySide6, so I can test them without a UI.
- I will use the Qt modules I need and justify heavy ones before adding them.
- I must preserve Qt and PySide6 license notices when I distribute builds.

## To verify

I have not yet measured startup time, memory use or installation size on my target machine. I will measure them with the first application shell and revisit this decision if they are unacceptable.
