## Rules

1. Every change is an issue, a branch `f/<issue>-<slug>` and a pull request into the default branch.
2. The acceptance tests are written first and are never changed together with the code.
3. Secrets are installed by the owner. Never print, commit or log one.
4. Commit by explicit path list. Done means: checks green, merged, and the result checked for real.

<!-- factory:begin -->
## Factory

This repository is built by the Factory: issues are picked, built against an exam, reviewed and
merged through pull requests.

- Project facts (verify commands, exam paths, required checks): `.factory/factory.yaml`.
- Every decision and assumption is recorded in `.factory/DECISIONS.md`.
- What waits for the owner is listed in `.factory/OWNER.md`.

Rules: the exam is written first and never changes together with the code; nothing goes straight
to the default branch; secrets are installed by the owner, never by an agent.
<!-- factory:end -->
