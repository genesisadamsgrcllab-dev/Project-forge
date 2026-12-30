# Project Forge

**Beyond the Known.**

> Keep learning. Keep building. Keep beauty beyond what is known.

Project Forge is my offline-first desktop platform for software engineering, research, learning and practical experimentation. I am building it to be modular and light enough for modest hardware.

## Status

**Foundation stage.** A minimal application core runs from the command line. There is no desktop interface or user feature yet. See the [development guide](docs/DEVELOPMENT.md).

## Planned areas

| Area | Purpose |
|---|---|
| BUILD | Software engineering |
| LAB | Practical experiments |
| LEARN | Learning and challenges |
| RESEARCH | Exploration and documentation |
| COLLABORATE | Teamwork |
| EXTENSIONS | Modular capabilities |

These areas are planned, not implemented.

## Principles

- **Offline-first:** core work should not depend on a network.
- **Resource-aware:** my primary target is Windows 11 on an Intel Core i3 with 4 GB of RAM.
- **Secure by default:** nothing downloaded or imported runs automatically.
- **Honest status:** I call a feature implemented only when its code exists, and verified only when it is tested.

## Technology

I use Python and PySide6 for the desktop application ([ADR-0002](docs/adr/0002-desktop-ui-pyside6.md)). SQLite is my candidate for local storage.

## Documentation

- [Roadmap](ROADMAP.md)
- [Project charter](PROJECT_CHARTER.md)
- [Product scope](docs/PRODUCT_SCOPE.md)
- [General architecture](docs/GENERAL_ARCHITECTURE.md)
- [Technical architecture](docs/TECHNICAL_ARCHITECTURE.md)
- [Knowledge architecture (FDKA)](docs/FDKA_MASTER_ARCHITECTURE.md)
- [Design system](docs/DESIGN_SYSTEM.md)

## Contributing and security

Please read the [contribution guide](CONTRIBUTING.md) before proposing a change, and the [security policy](SECURITY.md) before reporting a vulnerability.

## License and trademarks

Project Forge is licensed under [GPL-3.0-only](LICENSE). The license does not permit presenting unofficial forks or modified builds as official Project Forge releases. See my [trademark policy](TRADEMARK_POLICY.md).
