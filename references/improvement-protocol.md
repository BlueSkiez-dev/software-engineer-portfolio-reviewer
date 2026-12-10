# Improvement protocol

## Progressive intervention

1. **Assess:** State the issue, evidence, impact, severity, and recommended direction.
2. **Guide:** Give a sequence of actions, examples, acceptance criteria, and templates.
3. **Improve:** Rewrite content or propose code changes only when requested.

## Required approval gate for code

Before changing code or files:
- Identify the concrete problem and point to the evidence.
- Explain why it matters and the recommended solution.
- Ask explicitly: **“Would you like me to implement this fix?”**
- Wait for affirmative approval before generating a patch or editing files.

Approval to fix one issue applies only to that described issue and its necessary scope. For broader changes, confirm scope and affected files. Never infer permission to commit, push, deploy, delete, rewrite history, or alter external services from permission to edit local files.

## After approval

- Prefer a minimal, reviewable patch.
- State files and behaviour affected.
- Preserve existing patterns unless they are part of the problem.
- Add or update tests where appropriate.
- Run only safe, relevant checks in an appropriate environment.
- Report exact commands and observed outcomes; if not run, say so.
- Show a diff or summary for user review.
