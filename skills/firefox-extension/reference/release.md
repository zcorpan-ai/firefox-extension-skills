# Releasing

`templates/release.py` does this for an extension whose package is a directory (the repo root, or a build output such as `dist/`). Copy the `templates/` files into the repo (`release.py`, `source-zip.py`, `amo_api.py`, `amo_listing.py` into `scripts/`; `listing.json` into `amo/`; the docs and `web-ext-config.mjs` at the root; `gitignore.txt` lists lines for `.gitignore`), edit the constants at the top of each, and read the script before the first run.

1. Pre-checks: clean tree, on the default branch, up to date with origin.
2. Bump `version` in `manifest.json` (and `package.json`/lockfile if present). Patch by default.
3. Run the checks: the repo's tests and `web-ext lint` (0/0).
4. Commit `Release X.Y.Z`, so the source package and the reviewer notes name an exact commit.
5. Write the source package (`templates/source-zip.py`), and when there's a build, check that it rebuilds the submission: unzip the package in an empty directory, run the documented build commands, `diff -r` against the package directory.
6. Submit with `web-ext sign` (`reference/amo-rules.md`). Don't wait for approval.
7. Tag, push, and create a GitHub release with notes from the commit titles.

Failure handling is in the script: if nothing reached AMO it undoes the commit and bump; if AMO has the version, it keeps them and prints the commands to finish by hand.

By hand (no script): `web-ext lint`, `web-ext build --overwrite-dest --artifacts-dir ../web-ext-artifacts`, list the zip, source package, `web-ext sign`.

Ask the user before running the real submission unless the repo's CLAUDE.md authorizes it. A dry run (`--dry-run`) must not need credentials or send anything.

Keep `RELEASING.md` and `BUILD.md` in the repo (skeletons in `templates/`) so a release is mechanical for the next person, and update them when a step changes.
