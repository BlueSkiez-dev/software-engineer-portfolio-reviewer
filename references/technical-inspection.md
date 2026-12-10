# Technical inspection protocol

## Progressive review levels

### Level 1: Surface inspection

Review repository description, default branch, directory structure, README, license, setup instructions, screenshots, demo links, release metadata, and visible project organisation. Record repository access and date.

### Level 2: Deep static inspection

Read relevant source files and configuration. Examine separation of concerns, naming, abstractions, error handling, data validation, trust boundaries, dependency manifests/lockfiles, test structure, CI workflows, accessibility patterns, and architecture. Cite exact file paths and line anchors where available. Do not infer behaviour from filenames alone.

### Level 3: Practical verification

Only when explicitly authorised and an appropriately isolated environment exists: inspect scripts before execution; use restricted permissions and network access; avoid production credentials; run narrowly scoped tests/builds; capture exact commands, environment, exit codes, and output. Do not run unknown scripts or install dependencies in a trusted host environment. If sandboxing or authorisation is absent, do not execute; report the limitation.

## Technical areas

- Structure and module boundaries
- Code clarity, consistency, and maintainability
- Architecture proportionate to constraints
- Dependencies, versions, maintenance, and license compatibility
- Unit, integration, end-to-end, and contract tests where appropriate
- Security: validation, auth boundaries, secret exposure, injection, unsafe deserialization, permissions, and data protection
- Performance: avoidable complexity, data access patterns, rendering/network/resource behaviour
- Reliability: retries, timeouts, idempotency, observability, graceful failure, and recovery
- Documentation and reproducible setup
- Git history, commit clarity, CI, review practices, and release discipline

## Evidence rules

A test directory is not proof tests pass. A workflow file is not proof CI is green. A demo link is not proof the app is functioning. Report the exact inspection performed and date. Avoid making sweeping security claims from static review; say “no issue observed in inspected files” rather than “secure.”
