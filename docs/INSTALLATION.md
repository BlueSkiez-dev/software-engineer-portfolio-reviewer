# Installation Guide

This repository follows the open Agent Skills structure. The core skill is in `SKILL.md`; supporting material is stored in `references/`. Platform integrations and available tools differ.

## Download the ready-to-install package

Use the [latest GitHub Release](https://github.com/BlueSkiez-dev/software-engineer-portfolio-reviewer/releases/latest) and download the versioned skill ZIP asset. The automated workflow packages only the skill instructions and required references. The repository's **Code → Download ZIP** option is a source archive, not necessarily the clean installation bundle.

## Claude Code

Use a supported skills directory for personal or project skills. With the Vercel Skills CLI, for example:

```bash
npx skills add BlueSkiez-dev/software-engineer-portfolio-reviewer --skill software-engineer-portfolio-reviewer --agent claude-code
```

Confirm the current CLI options and supported agent name in the [Skills CLI documentation](https://github.com/vercel-labs/skills). Alternatively, place the skill folder in a directory Claude Code scans for skills, as described in the [Claude Code skills documentation](https://docs.anthropic.com/en/docs/claude-code/skills).

## Claude Desktop / Claude.ai

Where custom Skills are available, use the Skills or Customize interface and upload the clean skill ZIP. Enable the skill for the conversation. Interface names and availability vary by plan and workspace. Consult [Claude's Skills help](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## OpenAI Codex

Install the skill in the supported Codex personal or repository-scoped skills directory. The optional `agents/openai.yaml` supplies Codex-specific display metadata. For current installation paths and discovery behaviour, consult the [Codex Skills documentation](https://developers.openai.com/codex/skills/).

A Vercel Skills CLI option is:

```bash
npx skills add BlueSkiez-dev/software-engineer-portfolio-reviewer --skill software-engineer-portfolio-reviewer --agent codex
```

## ChatGPT

The open Agent Skills folder is not automatically installed as a persistent native skill in every ChatGPT experience. For a manual review, attach `SKILL.md` and the relevant reference files to a conversation or Project, then instruct ChatGPT to follow them. The ability to browse repositories, visit websites, run code, or create downloads depends on the tools available in that environment.

## Other compatible Agent Skills platforms

Use the host's documented import or skills directory. Keep the folder name `software-engineer-portfolio-reviewer` and preserve the relative `references/` folder. The core instructions are platform-independent; repository access, browser support, terminal execution, and file export are host-dependent.

## Verify installation

Start a conversation and ask:

> Use Software Engineer Portfolio Reviewer to review my software engineering portfolio. Start immediately with this URL: [portfolio URL]. Assess me for a [role] at [level]. Begin with a comprehensive review and state what you can and cannot access.

A working setup should adapt the assessment to the role and level, cite evidence, identify access limitations, and avoid inventing test results.

## Troubleshooting

- **Skill not discovered:** Check the folder name and ensure `SKILL.md` is at the skill root.
- **References missing:** Preserve the complete `references/` directory alongside `SKILL.md`.
- **URL cannot be opened:** Provide a PDF, repository excerpts, screenshots, or the project narrative instead.
- **Private repository inaccessible:** Use the host's supported GitHub connection or provide approved, redacted materials. Never paste an access token into chat.
- **No terminal access:** The reviewer can perform only the inspections supported by the host; practical verification may be unavailable.
