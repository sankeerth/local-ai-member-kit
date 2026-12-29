---
name: ai4000-code-review
description: Review a coding diff against the specification and meaningful regression tests.
---

Review in fresh context with the task, acceptance criteria, actual diff and test output. Identify concrete bugs, missing behavior and unsupported completion claims, with file/line evidence and a reproducible case where practical. Check error paths, boundaries, types and compatibility. For nontrivial behavior changes prefer a regression check that would fail before the fix; avoid tests that merely mirror implementation or reversible low-impact edits. Do not rewrite the spec to fit the code. Agreement with the builder is not evidence. Return findings ranked by impact, or explicitly report no supported findings and remaining limits. Do not create additional agents. Local review/test discipline informed by Matt Pocock code-review/TDD and existing project instructions.
