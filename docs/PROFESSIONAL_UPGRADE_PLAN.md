# JARVIS / CLEBINHO — Professional Upgrade Roadmap

## Project direction

JARVIS (Clebinho) is a personal assistant designed to run on Android through Termux and Python, with a compatible path to Windows. The project should remain modular, understandable, testable, privacy-conscious, and usable without paid services wherever practical.

## Product principles

1. **Local-first:** core features should work without an internet connection whenever possible.
2. **Optional online intelligence:** online providers must be adapters, not hard dependencies.
3. **Voice in Portuguese:** speech recognition and speech synthesis must be replaceable components.
4. **Persistent memory:** store only useful user-approved information, with clear controls to inspect and delete it.
5. **Safe tools:** never execute arbitrary shell text; expose narrow, allow-listed actions and confirm consequential operations.
6. **Cross-platform:** detect Android/Termux and Windows capabilities instead of assuming one operating system.
7. **Maintainability:** type hints, small modules, tests, documentation, and predictable configuration.

## Delivery phases

### Phase 1 — Reliability and project quality
- Establish a documented package structure and configuration contract.
- Add automated tests on supported Python versions.
- Add linting, formatting, and type-checking gradually.
- Keep secrets out of source control; provide an example environment file only when needed.
- Record supported platforms and known limitations.

### Phase 2 — Assistant core
- Separate conversation orchestration, command routing, providers, memory, voice, and tools.
- Add a provider interface for local and online language models.
- Add graceful fallback messages when a provider is unavailable.
- Keep the terminal interface usable without optional dependencies.

### Phase 3 — Memory
- Use a local, versioned storage layer (SQLite is a suitable default).
- Separate conversation history from durable user-approved memories.
- Provide commands to inspect, export, and delete stored data.
- Never store credentials or sensitive information as memory.

### Phase 4 — Voice
- Define speech-to-text and text-to-speech interfaces.
- Make Portuguese the default locale.
- Keep voice dependencies optional and document Android/Windows setup separately.
- Provide text-only fallback whenever microphone or audio access is unavailable.

### Phase 5 — Tools and automation
- Register tools through an explicit allow-list with schemas and permission levels.
- Require confirmation before external, destructive, financial, or otherwise consequential actions.
- Log tool name, time, and outcome without logging secrets or unnecessary personal content.
- Add timeouts, error handling, and cancellation.

### Phase 6 — Release readiness
- Complete installation guides for Android/Termux and Windows.
- Add architecture documentation, changelog, license review, and release checklist.
- Run tests on a clean environment before tagging a release.

## Acceptance criteria

A phase is complete only when:
- Its behavior is documented.
- Automated tests cover normal and failure paths.
- Optional dependencies fail gracefully.
- No secrets are committed.
- Existing working commands remain compatible or have a documented migration path.

## Current limitation

This roadmap is additive planning. Runtime modules should only be refactored after their current contents and tests have been inspected. Avoid replacing unknown files or making assumptions about existing interfaces.
