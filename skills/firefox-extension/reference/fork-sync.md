# Maintaining a fork of a Chrome extension

For a Firefox fork of an upstream (usually Chrome) extension. Keep the fork's difference from upstream as small as possible, and send fixes upstream first.

- Write down, in the fork's `SYNCING.md`, the fork-only changes that must survive every sync (typically the `browser_specific_settings` block, README wording, release docs and scripts) and everything that should match upstream exactly. After a merge, `git diff --cached upstream/main` must show only the fork-only files.
- Sync by merge (`git merge --no-ff --no-commit upstream/main`) so the fork's `main` never needs a force push. A linear history needs a rebase and a force push; choose with the user.
- Expect conflicts in the manifest `version` (take upstream's, keep the fork block) and in generated files (regenerate, or take upstream's).
- Verify generated files without the full toolchain when possible, e.g. a bundle that is two committed files in a wrapper can be recomputed and compared byte for byte.
- Review what changed between the old and new upstream pins (submodules, dependencies, content scripts, manifest) for new reach, sinks, network targets and permissions before releasing; `reference/security.md` has the reasoning.
- Version: match upstream's number; a release between upstream versions gets a fourth component.
- Fixes found in the fork go upstream as PRs (documented limitations are fine fixes for hard cases). Don't keep local patches unless upstream declines.
- Test the active state, not only the dormant one: if the extension only acts when the browser lacks a feature, force that state (a pref or flag) and compare with the browser's native behavior.
