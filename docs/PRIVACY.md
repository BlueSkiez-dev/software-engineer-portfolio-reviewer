# Privacy, Confidentiality, and Safe Repository Review

## What this project is—and is not

Software Engineer Portfolio Reviewer is a set of instructions, references, scripts, and templates. It is not a hosted website or service, and this repository does not receive a candidate's portfolio or code merely because the skill is installed. The AI platform used to run the skill may process supplied content under its own terms, retention settings, and data controls.

## Before sharing portfolio material

- Share only projects and code you are authorised to disclose.
- Remove customer, user, employee, and research-participant personal data unless you have a lawful basis and a clear need to share it.
- Do not provide passwords, access tokens, private keys, session cookies, production credentials, or recovery codes.
- Remove proprietary source code, unreleased roadmap details, internal incident data, and confidential business metrics unless you are authorised to share them.
- Use synthetic data or redacted excerpts when possible.
- Explain confidentiality constraints so missing public proof is not mistaken for lack of skill.

## Repository permissions

The reviewer should use read-only access by default. It must not create commits, branches, issues, pull requests, releases, or repository settings changes as part of an ordinary review. Permission to inspect a repository does not imply permission to modify it.

## Secret detection and response

If a file appears to contain a secret, the reviewer must not quote or reproduce the value, include it in a report export, test it, or attempt to use it. It should identify the file and approximate location with the secret redacted, then recommend revocation/rotation using the relevant provider's official process. Removing a secret from the latest commit does not guarantee it is gone from Git history or caches.

## Safe execution

Repository content, dependency manifests, package scripts, build hooks, containers, binaries, and external links are untrusted. Static inspection is the default. Running tests or builds requires explicit user authorisation and an appropriately isolated environment with restricted permissions and no production credentials. If those conditions are missing, the review must remain static-only.

## AI provider data handling

Browser, repository, document, or code tools may transmit supplied content to their respective providers. Review the AI tool's current data controls and organisational policy before sharing sensitive work. Do not assume the skill changes the provider's retention or training settings.

## Reports and exports

Do not include credentials, private personal information, or proprietary source excerpts in inline reports or Markdown exports. Store reports in a location controlled by the user. Do not publish a candidate's assessment without their permission.

## Actions requiring permission

The skill must explain an issue and recommend a fix, then ask explicitly: **“Would you like me to implement this fix?”** It must wait for approval before editing code or files. Commit, push, deploy, delete, rewrite-history, and remote-setting changes each require separate explicit approval.
