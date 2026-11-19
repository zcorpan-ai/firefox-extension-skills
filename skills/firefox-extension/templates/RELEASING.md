# Releasing to AMO

EDIT: listing URL and add-on ID. Every version is reviewed by AMO, and its source package is uploaded with it if the package has generated code (see [BUILD.md](BUILD.md)).

## One-time setup

AMO API keys from https://addons.mozilla.org/en-US/developers/addon/api/key/ (per account, so they serve every add-on). Either set `AMO_JWT_ISSUER` and `AMO_JWT_SECRET`, or store them in the keychain (each command prompts for the value):

```sh
security add-generic-password -U -s "$AMO_KEYCHAIN_SERVICE" -a jwt-issuer -w
security add-generic-password -U -s "$AMO_KEYCHAIN_SERVICE" -a jwt-secret -w
```

## Each release

On a clean, up-to-date `main`:

```sh
python3 -I scripts/release.py --dry-run   # checks and builds the source package, changes nothing
python3 -I scripts/release.py             # patch; or: minor, major
```

The script bumps the version, runs the checks, commits "Release X.Y.Z", writes the source package, submits to the listed channel with `web-ext sign`, tags, pushes, and creates a GitHub release. It doesn't wait for review. The version must be higher than any AMO has seen, including rejected ones; for a release in between, use a fourth component.

AMO throttles API writes, sometimes for many minutes. The scripts wait out short throttles and stop on long ones; rerun later.

Check the package contents before submitting: `npx web-ext build -s <package dir> --overwrite-dest` and `unzip -l web-ext-artifacts/*.zip`.

## Listing

`amo/listing.json` goes with every submission. The privacy policy, icon and screenshots are uploaded separately with `python3 -I scripts/amo_listing.py [--dry-run]`.

## Security review

Before each release, check the change against the threat model ([SECURITY-REVIEW.md](SECURITY-REVIEW.md) or the README's Security section). Report security bugs privately (see [SECURITY.md](SECURITY.md)).
