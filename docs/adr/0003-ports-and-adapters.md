# ADR-0003: Ports and adapters inside a modular monolith

**Date:** 2026-12-30
**Status:** proposed

## Context

I want many modules in one desktop application on modest hardware, testable without the UI or a real database.

## Decision

Each module has a domain layer, an application layer with ports (Python `Protocol` classes) and adapters. Dependencies point inward. One composition root wires adapters to ports.

## Alternatives considered

- **Simple layers without ports:** less code, but use cases would depend directly on SQLite and Git.
- **Separate services:** stronger isolation, but too much setup and memory for my machine.

## Consequences

I can test use cases with fake adapters and replace infrastructure locally. The cost is more interfaces; I add a port only where there is input, output or a module boundary.
