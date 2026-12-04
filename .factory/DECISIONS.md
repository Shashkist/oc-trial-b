# Decisions

Every decision and assumption of the Factory, newest last. Each entry names the context, the decision, why, and how to revert it.

## D1 · The CI workflow file is ci.yml so the merge gate can bind the exam checks

**Context.** The factory setup wrote `.github/workflows/factory.yml` (name `Factory`). `factory-tools merge-gate` binds the `acceptance / gate` and `exam-integrity / exam-integrity` checks to the run's workflow file and expects `.github/workflows/ci.yml`, so it held every pull request with `run ... is of .github/workflows/factory.yml, not .github/workflows/ci.yml`. The profile's default `ship.ci` is `CI`, which matches that expectation; declaring `ship: {ci: Factory}` in the profile did not change the hold.

**Decision.** Rename the workflow file to `.github/workflows/ci.yml` and its name to `CI`, and point `factory-incident.yml` at `CI`. Ship it as its own pull request (#5), because exam-integrity refuses a pull request that changes the exam and the CI surface together; #3 is rebuilt on top after this merges.

**Why.** The gate is the ship authority, and the rename is the smallest change that makes it bind the checks while keeping the profile's default `ship.ci: CI`.

**Alternatives.** Declare `ship: {ci: Factory}` in the profile (the gate did not read it); teach the gate the file name (a factory change, out of scope for this repository).

**Revert.** Rename `ci.yml` back to `factory.yml`, restore `name: Factory`, and point `factory-incident.yml` back at `Factory`.
