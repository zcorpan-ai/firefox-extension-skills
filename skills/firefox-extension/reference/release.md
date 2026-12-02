# Releasing

If the repo has its own release docs or scripts (RELEASING.md, SYNCING.md, `scripts/`), follow them; use this file and the templates to fill gaps, and diff against them rather than overwriting. For a repo without them, `templates/release.py` does this for an extension whose package is a directory (the repo root, or a build output such as `dist/`). Copy the `templates/` files into the repo (`release.py`, `source-zip.py`, `amo_api.py`, `amo_listing.py` into `scripts/`; `listing.json` into `amo/`; the docs and `web-ext-config.mjs` at the root; `gitignore.txt` lists lines for `.gitignore`), edit the constants at the top of each, and read the script before the first run.

1. Pre-checks: clean tree, on the default branch, not behind origin (being ahead is fine; pushing is the user's call).
2. Bump `version` (the first release from `release.py` is a bump too: set `version` one patch below the number you want, or pass `minor`/`major`) in `manifest.json` (and `package.json`/lockfile if present). Patch by default. A fork that tracks upstream's numbers has no bump after a sync merge, only for fork-only releases (fourth component).
3. Run the checks: the repo's tests and `web-ext lint` (0/0).
4. Commit `Release X.Y.Z`, so the source package and the reviewer notes name an exact commit.
5. Write the source package (`templates/source-zip.py`), and when there's a build, check that it rebuilds the submission: unzip the package in an empty directory, run the documented build commands, `diff -r` against the package directory.
6. Submit with `web-ext sign` (`reference/amo-rules.md`), without waiting for AMO's review (`--approval-timeout 0`). That's separate from the user's approval to submit, which comes first.
7. Tag, push, and create a GitHub release with notes from the commit titles.

Failure handling is in the script: if nothing reached AMO it undoes the commit and bump; if AMO has the version, it keeps them and prints the commands to finish by hand.

If `web-ext sign` fails with `Forbidden` and asks to accept the Firefox Add-on Distribution Agreement, AMO has new terms that only the account owner can accept, at https://addons.mozilla.org/en-US/developers/addon/api/key/. Nothing was submitted. Stop and tell the user; rerun once they've accepted. Before they do, it's worth checking the new terms and policies against the extension.

By hand (no script): `web-ext lint`, `web-ext build --overwrite-dest --artifacts-dir ../web-ext-artifacts`, list the zip, source package, `web-ext sign`.

Approval to sign, submit, tag and push is the user's, as in SKILL.md. A dry run (`--dry-run`) runs the checks and writes the source package into `web-ext-artifacts/` (overwriting a same-named file), needs no credentials and sends nothing; step 5's rebuild check isn't part of it, so do that by hand when there's a build.

When the repo has docs and a script for the same release, check that they agree (checks commented out, steps the docs claim but the script lacks) before trusting either.

`gitignore.txt` is the lines to add to `.gitignore`. Keep `RELEASING.md` and `BUILD.md` in the repo (skeletons in `templates/`) so a release is mechanical for the next person, and update them when a step changes.
