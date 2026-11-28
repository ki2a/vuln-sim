# vuln-sim

**Intentionally vulnerable. Do not deploy, do not copy code from here.**

A tiny public repo that exists only to generate findings for every GitHub
security feature, so scanner integrations can be tested end to end.

| GitHub feature | Where it comes from |
|---|---|
| Code scanning (CodeQL, SAST) | `app/server.py`, `web/app.js`, `.github/workflows/injection.yml` |
| Code scanning (OpenSSF Scorecard) | `.github/workflows/scorecard.yml` |
| Dependabot alerts / security updates | `requirements.txt`, `web/package.json` |
| Dependabot version updates | `.github/dependabot.yml` |
| Dependency review (PR check) | `.github/workflows/dependency-review.yml` |
| Secret scanning | `app/config_secrets.py` (fake, pattern-shaped values) |
| IaC / container misconfig (for 3rd-party scanners) | `Dockerfile`, `infra/main.tf` |

All secrets are fake. Vulnerable dependency versions are pinned on purpose.

## Enable in repo settings
Settings > Advanced Security: enable Code scanning (default setup is fine, the
workflow in `.github/workflows/codeql.yml` also works), Dependabot alerts,
Dependabot security updates, Secret scanning. Turn **push protection off** if
the secret fixtures get blocked on push.

## Finding categories in the code
SQL injection, command injection, XSS, path traversal, SSRF, unsafe
deserialization (pickle, yaml), weak hashing, insecure randomness, hardcoded
credentials, debug mode, disabled TLS verification, eval, open redirect,
ReDoS, GitHub Actions script injection.
