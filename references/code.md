# Code, commits, READMEs

Contents: tells, fixes, repo and game-dev specifics, checks.

Code slop is code that looks written without having read the codebase: it works on the happy path, duplicates things that exist, and carries ceremony nobody asked for. Reviewers feel it as extra reading with no extra value.

## The tells

- **Comments that restate the code** (`// loop through players`), banner comments, a docstring on every trivial function, section dividers.
- **Defensive code for situations that can't happen**: null checks on values the type system or a caller already guarantees, `try/except` that swallows everything and prints, fallbacks that hide real failures.
- **Abstraction with one user**: a `Manager`, `Handler`, `Factory` or `Service` wrapping three lines; interfaces with one implementation; config for values that never change.
- **Generic naming**: `data`, `result`, `item`, `temp`, `utils`, `helper`, `process()`, `handle()`. Names that don't say what domain thing they are.
- **Parallel systems**: a new remote, module, or util that duplicates one already in the project because the existing one wasn't found.
- **Leftovers**: TODOs and stubs shipped as if done, `print` debugging, unused imports and parameters, dead branches, commented-out code, emojis in logs.
- **Placeholders presented as real**: fake data, hardcoded IDs and URLs, "example" values in production paths.
- **Drive-by rewrites**: reformatting and renaming unrelated code, "cleaning up" something that worked, changing public behavior in a bugfix.
- **Backwards-compatibility shims** for code that was never released.
- **README and PR text slop**: emoji headings, "Features" lists of the obvious, a table of contents on a 30-line file, claims of being "production-ready" without evidence.
- **Tests that assert nothing** or only mirror the implementation.

## Fixes

- **Read the neighbors first.** Match the repo's structure, naming, error handling, module boundaries and style. Search for an existing function, remote, module or constant before adding one.
- **Smallest change that solves the problem.** Touch only what the task needs. If something adjacent is wrong, mention it instead of silently rewriting it.
- **Names from the domain.** `possessionTeam`, `reboundWindow`, `ShotRequest`, not `data2` or `handleStuff`.
- **Comments say why**: the constraint, the surprising behavior, the bug a line prevents. If a comment says what, rename or restructure instead.
- **Errors**: handle what can be recovered from, surface what can't, and keep the error informative. Don't catch to silence.
- **Delete more than you add** when possible. Unused code is a liability.
- **Make behavior testable and test behavior**: inputs, outputs, edge cases, the failure that motivated the change.
- **Commit and PR text**: what changed and why in plain words, one logical change per commit, no hype.

## Roblox and Luau specifics (the user's standards)

- Keep rewards, purchases and progression server-authoritative; validate every client request on the server (types, ranges, cooldowns, ownership).
- Reuse existing remotes and modules before creating new ones; avoid duplicate systems.
- No `while true do` loops that could be events; disconnect connections and clean up instances to avoid leaks.
- Handle DataStore failures and rate limits (retry with backoff, don't overwrite on failed load).
- Strict typing where it helps; readable, modular Luau.
- Don't say it works because it compiles. Test in Studio, read Output, and report what was and wasn't tested.

## Checks before delivering

1. Read your own diff as a reviewer. Every added line should have a reason.
2. Search for duplicates of anything new you added.
3. Remove debug output, dead code and comments that restate code.
4. Run the project's tests, linter and typechecker if they exist, and say so (or say you couldn't).
5. Describe limitations and risks honestly in the summary.
