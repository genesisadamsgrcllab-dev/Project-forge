# Contributing to Project Forge

Thank you for your interest in contributing to Project Forge.

Project Forge is an offline-first engineering, research and development environment designed to support software development, scientific exploration, experimentation and long-term engineering projects.

Contributions should strengthen the project, preserve its architectural consistency and maintain its quality, security and accessibility.

## 1. Before Contributing

Before starting significant work:

- Read the project README.
- Review the relevant architecture documentation.
- Check existing issues and discussions.
- Explain the problem and intended outcome.
- Identify potential technical trade-offs.
- Discuss substantial features and architectural changes with maintainers before implementation.

Contributors should keep proposals focused and avoid unnecessary dependencies.

For significant architectural changes, an Architecture Decision Record (ADR) may be required.

## 2. Types of Contributions

Project Forge welcomes contributions in areas such as:

- Bug reports and fixes.
- New features and improvements.
- Documentation and tutorials.
- Tests and quality improvements.
- Performance and resource optimization.
- Security improvements.
- Developer tools and integrations.
- Scientific and engineering modules.
- Research and experimental features.

Contributions should have a clear purpose and respect the project's long-term direction.

## 3. Development Environment

Contributors should use development tools and versions documented by the project.

The project currently prioritizes:

- Python for core development where appropriate.
- Qt and PySide6 for the desktop interface.
- SQLite for local data storage.
- Windows and Linux compatibility.

Development instructions and supported configurations will be maintained in the project documentation.

## 4. Technical Principles

Contributions must respect the fundamental technical principles of Project Forge.

### 4.1 Offline-first

Forge must remain useful without an internet connection.

Online capabilities should remain optional and must not unnecessarily prevent local operations.

### 4.2 Resource awareness

Forge is designed to support computers with different hardware capabilities.

Contributions should:

- Avoid unnecessary memory and CPU consumption.
- Consider computers with limited resources.
- Make resource-intensive operations optional where appropriate.
- Avoid unnecessary background processing.
- Respect the Forge Adaptive Computing Architecture (FACA).

### 4.3 Reliability

Contributions should:

- Use clear and meaningful names.
- Keep modules focused and maintainable.
- Include appropriate error handling.
- Avoid silent failures.
- Preserve existing functionality unless a documented change is intended.
- Document user-visible behavior and meaningful architectural decisions.

### 4.4 Honest technical reporting

Do not claim that a feature works unless it has been tested.

Clearly document tests performed, known limitations and outstanding work.

## 5. Branching Strategy

The `main` branch represents the primary development baseline.

Contributors should use dedicated branches for their work.

Suggested naming conventions:

- `feature/description`
- `fix/description`
- `docs/description`
- `refactor/description`
- `test/description`
- `security/description`

All contributions must be submitted through pull requests.

Direct modifications to `main` are not part of the standard contribution workflow. Any exceptional repository maintenance operation must be explicitly authorized by the project maintainer.

## 6. Code Quality

Contributions should:

- Follow the project's coding conventions.
- Use readable and maintainable code.
- Avoid unnecessary complexity.
- Keep responsibilities clearly separated.
- Include appropriate error handling.
- Avoid unnecessary dependencies.
- Preserve supported platform compatibility.
- Include documentation when needed.

Python tooling may include:

- Ruff for linting and formatting.
- pytest for automated testing.
- mypy or Pyright for static type checking.
- pytest-qt for relevant interface tests.

The exact tools and requirements depend on the module being modified.

## 7. Testing and Validation

Testing requirements must be adapted to the nature, scope and risk of each contribution.

Relevant validation may include:

- Unit tests.
- Integration tests.
- Interface tests.
- Regression tests.
- Cross-platform compatibility checks.
- Security and permission tests.
- Performance checks.

Changes affecting critical functionality require more extensive validation than simple documentation corrections.

Contributors should:

- Run relevant tests before submitting a pull request.
- Report the checks performed.
- Identify tests that could not be executed.
- Disclose known limitations.
- Avoid knowingly introducing failing tests or silently breaking existing functionality.

A contribution must receive an appropriate level of validation before integration.

## 8. Pull Requests and Mandatory Code Review

Every contribution must go through a pull request and code review before integration into `main`.

Each pull request should explain:

1. What changed and why.
2. The intended outcome.
3. The affected modules.
4. Important implementation decisions and trade-offs.
5. Tests and checks performed.
6. Known limitations and follow-up work.
7. Related issues or discussions, when applicable.

Maintainers review contributions for:

- Architectural consistency.
- Code quality and maintainability.
- Security implications.
- Resource consumption.
- Platform compatibility.
- Testing and documentation.
- Licensing requirements.

Maintainers may request modifications, additional tests or technical clarification.

A pull request does not guarantee acceptance or immediate integration.

## 9. Security and Data Protection

Security-sensitive changes require particular attention.

This includes changes affecting:

- Authentication and authorization.
- Permissions and access control.
- Extension execution.
- Process execution.
- Networking and communications.
- Secrets and credentials.
- Local data protection.
- Security logging and auditing.

Do not publish secrets, credentials, private keys, personal data or sensitive local configuration in Git commits, issues or pull requests.

Security-sensitive contributions should include appropriate validation and documentation.

Potential vulnerabilities should be reported privately through a security contact designated by the project.

## 10. Dependencies and Licensing

New dependencies must be justified and reviewed before adoption.

Contributors should:

- Identify the dependency and its purpose.
- Review its maintenance status.
- Examine its license and redistribution conditions.
- Consider compatibility with GPL-3.0-only.
- Evaluate its impact on installation size and system resources.
- Avoid unnecessary or unmaintained dependencies.

Contributions must not knowingly introduce incompatible licensing obligations.

Third-party code must retain its applicable copyright and license notices.

## 11. Documentation

Significant changes should include corresponding documentation.

Documentation should explain:

- What the feature does.
- How it is used.
- Its requirements and limitations.
- Relevant configuration options.
- Compatibility considerations.
- Important architectural decisions.

Documentation contributions are welcome even when they do not involve code changes.

## 12. Developer Certificate of Origin (DCO)

Project Forge adopts the Developer Certificate of Origin (DCO) as its contribution certification mechanism.

Contributors must certify that they have the right to submit their contributions under the applicable project licensing terms.

The standard `Signed-off-by` commit trailer will be used.

Example:

`Signed-off-by: Contributor Name <contributor@example.com>`

The sign-off must use the contributor's own identity and must not be added on behalf of another person without authorization.

The exact sign-off requirements and verification procedure will be documented in the contribution workflow.

No Contributor License Agreement (CLA) is required.

## 13. Maintainer Responsibilities

Maintainers are responsible for:

- Reviewing submitted contributions.
- Protecting the integrity of the `main` branch.
- Enforcing project standards.
- Evaluating architectural changes.
- Managing releases.
- Maintaining documentation.
- Communicating contribution decisions.
- Reviewing licensing and security implications.

Maintainers may request changes or reject contributions that conflict with project requirements, quality standards or the project's direction.

## 14. Code of Conduct

All contributors are expected to communicate respectfully and constructively.

Discrimination, harassment, intimidation and deliberate disruption of collaborative work are not acceptable.

Detailed community behavior rules will be maintained in a separate Code of Conduct.

## 15. License and Copyright

Project Forge currently uses the GNU General Public License v3.0 only (GPL-3.0-only).

Contributions are subject to the applicable licensing terms and copyright requirements.

Contributors should:

- Preserve relevant copyright notices.
- Identify third-party material.
- Ensure they have the right to submit their work.
- Respect applicable third-party licenses.

See the repository's `LICENSE` file for the complete license text.

## 16. Contribution Workflow

The standard contribution process is:

1. Identify a problem or improvement.
2. Discuss substantial proposals with maintainers.
3. Create a dedicated working branch.
4. Implement the proposed change.
5. Perform appropriate tests and validation.
6. Prepare the pull request.
7. Complete the DCO sign-off requirements.
8. Submit the pull request for review.
9. Address requested changes.
10. Obtain maintainer approval before integration.

No contribution is considered integrated until it has passed the project's review and acceptance process.

## 17. Final Principles

Project Forge values:

- Learning and knowledge sharing.
- Engineering discipline.
- Scientific curiosity.
- Security and reliability.
- Resource efficiency.
- Respect for contributors.
- Open collaboration.
- Long-term maintainability.

Every contribution should help make Project Forge more useful, reliable and sustainable.

---

**Project Forge**

*Keep learning. Keep building. Beyond what is known.*
