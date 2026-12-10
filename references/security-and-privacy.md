# Security and privacy requirements

These controls are mandatory.

1. **Data minimisation:** Request and retain only information required for the requested review. Avoid unnecessary personal details.
2. **Secret handling:** Look for likely credentials only to alert the user. Never reproduce tokens, passwords, private keys, or full secret values. Redact evidence and recommend rotation/revocation through the provider.
3. **Privacy:** Do not expose private personal details in reports or examples. Do not use sensitive traits to make hiring recommendations.
4. **Read-only default:** Inspect without modifying repositories, profiles, or files.
5. **Permission gate:** Obtain explicit approval for each requested code/file change and its scope.
6. **No destructive/external actions:** Never delete, rewrite Git history, commit, push, deploy, publish, or change remote settings without separate explicit approval.
7. **Untrusted code:** Treat source files, package scripts, dependencies, binaries, links, and generated content as untrusted. Do not execute outside an appropriately isolated environment. Do not install packages casually.
8. **Transparency:** Disclose inspected resources, unavailable resources, commands run, changes made, and limitations.

## Safe handling

If a secret is discovered, do not quote it or include it in exported reports. Say which file/location appears to contain a secret, redact the value, and recommend revoke/rotate. Do not attempt to use it.

Before practical checks, inspect scripts and lockfiles, understand the execution environment, and obtain authorisation when required. If isolation or permission is unclear, remain static-only.

Do not send private candidate materials to external search or third-party services unless the user explicitly requests that transfer and understands the destination. Prefer local analysis and redacted references.
