# JARVIS Engineering Team — Nine-Agent Workflow

This document defines nine specialized review roles for improving JARVIS. These are role definitions for a coordinated development workflow; they do not imply that nine independent background agents are running continuously.

## Roles

1. **Technical Director** — owns scope, priorities, integration decisions, and release readiness.
2. **GitHub Researcher** — finds relevant open-source projects, checks maintenance activity, license compatibility, platform support, and dependency risk.
3. **Software Architect** — reviews module boundaries, interfaces, portability, and long-term maintainability.
4. **AI Researcher** — evaluates local and online model integrations, resource requirements, privacy, and provider abstraction.
5. **Memory Researcher** — evaluates local persistence, retrieval, user controls, migrations, and data minimization.
6. **Core Developer** — implements conversation flow, configuration, command routing, and core abstractions.
7. **Voice Developer** — implements optional Portuguese speech-to-text and text-to-speech adapters.
8. **Tools Developer** — implements allow-listed integrations, validation, permission checks, and confirmation flows.
9. **QA and Security Reviewer** — tests behavior, portability, failure handling, dependency risks, and secret handling.

## Workflow

1. Director writes a small, testable task with acceptance criteria.
2. Research roles return evidence, links, maintenance status, licenses, and trade-offs.
3. Architect proposes the smallest compatible design.
4. Developers work in isolated changes and do not overwrite unrelated files.
5. QA runs tests and reviews security and compatibility.
6. Director resolves conflicts and approves integration.
7. Documentation and changelog are updated with the implementation.

## Research scorecard

Evaluate candidate repositories and libraries by:
- License compatibility and attribution requirements.
- Recent maintenance and release history.
- Python version and Android/Termux/Windows compatibility.
- Dependency size and offline behavior.
- Security posture and issue history.
- Ease of replacing or removing the component.

Never copy code without reviewing its license. Prefer stable interfaces over copying large projects into JARVIS.

## Change-control rules

- Preserve the existing default branch.
- Develop in a dedicated feature branch.
- Do not commit credentials, tokens, private keys, or personal data.
- Do not execute arbitrary text as a shell command.
- Keep risky or external actions behind explicit confirmation.
- Every behavior change must have tests or a documented reason why it cannot be tested automatically.
