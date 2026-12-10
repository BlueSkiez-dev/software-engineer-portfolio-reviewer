# Troubleshooting

## The agent does not discover the skill

Check that the folder is named `software-engineer-portfolio-reviewer`, that `SKILL.md` is at the folder root, and that `references/` remains beside it. Reload or restart the host if required.

## The agent cannot open a portfolio URL

The host may not have browser access, or the site may block automated requests. Provide a PDF, screenshots, or pasted case-study content. The reviewer must state the limitation rather than infer what the site contains.

## A GitHub repository is inaccessible

It may be private, outside the connected account's permissions, or unsupported by the host. Do not paste personal access tokens into a prompt. Provide an approved sanitized archive or relevant excerpts instead.

## The reviewer did not run tests

That may be the correct behaviour. Practical checks require authorisation and an appropriately isolated environment. Static inspection can still identify code structure and visible test design, but cannot establish that tests pass.

## The reviewer withheld the overall score

The assessable evidence coverage may be below the minimum threshold. Provide additional role-relevant evidence rather than asking the reviewer to turn missing items into zeroes or guesses.

## The score seems unexpectedly high or low

Ask for the full scorecard, effective weights, evidence coverage, and calculation. Confirm that role and seniority aliases were interpreted correctly. Report calculation bugs with a synthetic input fixture.

## The reviewer made an unsupported claim

Capture the response, identify the missing evidence anchor, and open a bug report. Do not post private candidate data or code.

## The reviewer wants to edit code

It must first explain the issue, show evidence, recommend a solution, and ask for explicit approval. Permission to edit one issue does not grant permission to commit, push, deploy, or change unrelated files.
