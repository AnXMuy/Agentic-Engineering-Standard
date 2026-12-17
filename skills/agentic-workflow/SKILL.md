---
name: agentic-workflow
description: "The repository-level meta skill for routing coding-agent work, controlling context, defining phase gates, and producing verifiable delivery evidence."
---

# Agentic Workflow

Use this skill for every task in this repository. It is the repository's meta skill.

## Phase 1: Intake

Before editing, write a compact task record with:

- desired result
- invariants and boundaries
- affected paths and callers
- completion checks

Read `AGENTS.md`, the target directory README, and the relevant document under `docs/`. Check the worktree before changing files.

## Phase 2: Route the work

Load only the skills required by the task. The vendored Matt Pocock skills are a toolbox, not a mandatory bundle.

| Request shape | Required skills |
| --- | --- |
| Understand or restructure a codebase | `codebase-design`, then `domain-modeling` when domain concepts or invariants change |
| Implement a clear feature | `implement`, `tdd`, and `code-review-style-guide` |
| Implement an approved specification with tickets | `implement-spec`, `tdd`, and `code-review-style-guide` |
| Diagnose a failure or regression | `diagnosing-bugs`, then `tdd` for the regression test |
| Research external facts or current tool behavior | `research`, plus the task's implementation skill if code changes follow |
| Write or revise agent instructions | `writing-for-agents` |
| Write Chinese technical documentation | `chinese-doc-writing`, and `writing-for-agents` when agents are readers |
| Review a branch or change set | `code-review`, `code-review-style-guide` |
| Prepare a PR | `pr`, after review and validation |

Do not load a broad skill collection when a narrower route is sufficient.

`setup-matt-pocock-skills` is a one-time repository configuration skill. Do not run it on every task or when this repository's issue and document layout already exists. `implement-spec` requires a real approved specification and traceable tickets. Without those inputs, use `implement` and record the missing traceability if it matters.

## Phase 3: Work loop

1. Map the entry point to the output and identify data formats, cache keys, concurrency, retries, and failure states.
2. Make the smallest change that satisfies the task and preserves existing user changes.
3. Keep orchestration in entrypoints and domain behavior in `src/`.
4. Add or update tests at the same seam callers use.
5. Make long-running work observable and resumable.

## Phase 4: Validation gate

Run checks from cheap to expensive:

1. syntax, formatting, and static checks
2. focused unit and regression tests
3. integration checks
4. a small real sample when external systems or data are involved
5. full or performance runs when requested

Every skipped check needs a reason. A completion claim must name the command and result, or name the remaining uncertainty.

## Phase 5: Delivery

Report changed files, validation evidence, assumptions, known limitations, and the state of processes, caches, temporary files, and generated artifacts. Do not report a plan as completed work.

## Context discipline

- Prefer links to the single source of truth over copied policy text.
- Read large files by relevant sections.
- Keep temporary findings in `tmp/` and remove them when the task is complete.
- Never include credentials or raw secrets in prompts, logs, tests, commits, or PRs.
