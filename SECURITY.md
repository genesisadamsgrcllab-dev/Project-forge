# Security

Project Forge is in an early foundation stage. Security practices will evolve as executable components are introduced.

## Reporting a concern
Please use GitHub's private vulnerability reporting feature for this repository if it is enabled. If it is unavailable, contact the maintainer privately through a channel listed on their GitHub profile. Avoid publishing exploit details before a fix is available.

## Baseline
- Never commit passwords, tokens, private keys, or personal records.
- Use least privilege for integrations and permissions.
- Review dependencies and keep their purpose documented.
- Treat imported projects and extensions as untrusted.
- Do not execute imported code automatically.
- Require clear user confirmation for consequential system commands.
- Keep logs useful while avoiding secrets and sensitive content.

No response-time or remediation SLA is promised at this stage.
