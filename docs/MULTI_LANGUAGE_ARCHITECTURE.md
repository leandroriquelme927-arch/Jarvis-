# JARVIS — Multi-language Architecture

## Decision

JARVIS may use multiple languages, but each language must have a clear responsibility. The project remains Python-first because its current terminal application and Android/Termux workflow are Python-based.

## Language responsibilities

| Language | Responsibility | When to introduce |
| --- | --- | --- |
| Python | Assistant core, orchestration, providers, memory services, tools, voice adapters | Now; primary language |
| SQL | SQLite schema, indexes, migrations, and data queries | When persistent memory is implemented |
| JavaScript / TypeScript | Optional web interface, dashboard, or desktop UI | Only when a graphical interface is approved |
| HTML / CSS | Structure and styling for a web UI | Together with the web interface |
| PowerShell | Optional Windows setup and maintenance scripts | When Windows installation needs automation |
| Rust | Optional performance-sensitive native component | Only after profiling proves Python is insufficient |

## Architecture boundaries

- Python owns business rules and the assistant orchestration layer.
- Other languages communicate through documented, versioned interfaces.
- Prefer local HTTP APIs or JSON messages for process boundaries when a separate process is necessary.
- Keep the terminal interface functional without the optional UI.
- Avoid duplicating business logic in the UI.
- Do not introduce a language only for novelty; every dependency increases maintenance cost.

## Android and Windows

- Android: Python through Termux is the initial supported path. Native capabilities must be optional and checked at runtime.
- Windows: use the same Python core; PowerShell may assist installation but must not be required for core functionality.
- Cross-platform paths, audio devices, and process handling must be isolated behind platform adapters.

## Dependency and security policy

- Pin or constrain dependencies and document why each is needed.
- Review licenses, maintenance, platform support, and known vulnerabilities before adoption.
- Never embed API keys or credentials in source code.
- Validate all data crossing process or language boundaries.
- Do not expose arbitrary shell execution as an assistant tool.

## Acceptance criteria

A new language or service is accepted only when it has:
1. A documented responsibility and interface.
2. A reproducible setup path.
3. Tests for its boundary with the Python core.
4. A fallback or clear error when unavailable.
5. A maintenance and licensing rationale.
