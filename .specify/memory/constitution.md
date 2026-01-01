<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles: Added specific AI/SDK focused principles
- Added sections: AI Ethics and Security Requirements
- Templates requiring updates: ✅ Updated / ⚠ pending
- Follow-up TODOs: None
-->

# Agentic-AI-SDK Constitution

## Core Principles

### I. Agent-First Architecture
Every feature starts as a standalone, reusable agent component; Agents must be self-contained, independently testable, and well-documented; Clear purpose required - no organizational-only components that don't serve a specific agent function.

### II. Spec-Driven Development
All development follows the active specification provided separately; Strict separation between phases must be maintained; Never implement features outside the specified phase; Use `/sp.specify` as the single source of truth for scope.

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced; All agent behaviors must be covered by tests before implementation.

### IV. AI Safety and Ethics
All AI components must include safety checks and ethical considerations; Bias detection and mitigation required for all ML models; Privacy-first design: no PII stored without explicit consent and encryption; Transparency in AI decision-making processes.

### V. Observability and Debuggability
Structured logging required for all agent interactions; Clear audit trails for AI decision paths; Performance metrics and error tracking for all agent operations; Text-based protocols for easy debugging and integration.

### VI. Phase-Governed Implementation

All work follows the defined project phases with strict boundaries:
- Phase I: In-Memory Python Console App
- Phase II: Full-Stack Web Application
- Phase III: AI-Powered Todo Chatbot
- Phase IV: Local Kubernetes Deployment
- Phase V: Advanced Cloud Deployment

## AI Ethics and Security Requirements

Technology stack requirements: Python, TypeScript, modern AI frameworks; Compliance with data protection standards; Secure deployment policies with proper authentication; AI model security including adversarial attack protection.

## Development Workflow and Quality Gates

Code review requirements: All changes require peer review; Testing gates: All tests must pass before merge; Deployment approval process follows phase boundaries; All AI components require safety validation before integration.

## Governance

Constitution supersedes all other practices; Amendments require documentation and approval; All development must follow the active specification; Strict phase boundaries enforced to prevent scope leakage.

All PRs/reviews must verify compliance with active specification; Complexity must be justified within current phase scope; Use CLAUDE.md for runtime development guidance and MCP tooling requirements.

**Version**: 1.1.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
