# Building

EDIT: which shipped files are generated, by which tool, from which sources. Say if nothing is (then AMO needs no source package).

## Environment

EDIT: OS, architecture, Node and npm versions used (AMO's default if you don't say: Ubuntu 24.04 ARM64, Node 24, npm 11). Say if the build is OS-independent.

## Commands

```sh
git submodule update --init --recursive   # only if there are submodules
npm ci
npm run build
```

To compare with a submitted version, unzip its `.xpi` into a directory and run `diff -r <package dir> <that directory>`. Only `META-INF/`, which AMO's signing adds, should differ.

## Known gaps

EDIT: anything a rebuild won't reproduce exactly (unpinned toolchains, committed binaries), and why.

## Not part of the add-on

EDIT: tests, scripts, docs and anything else kept out of the package (`web-ext-config.mjs`).
