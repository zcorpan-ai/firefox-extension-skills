# firefox-extension-skills

An agent skill, `firefox-extension`, also packaged as a Claude Code plugin, for creating, releasing and syncing Firefox extensions that are published on addons.mozilla.org (AMO). It covers:
- AMO's source-code, policy and versioning rules
- a scripted release (version bump, checks, source package, `web-ext sign`, tag, GitHub release)
- listing metadata and uploads
- how to reason about an extension's threat model
- keeping a fork of a Chrome extension in sync with upstream

It only applies to extensions published, or about to be published, on AMO. Templates for the release scripts and docs are in [`skills/firefox-extension/templates/`](skills/firefox-extension/templates/).

## Install

From Claude Code:

```
/plugin marketplace add zcorpan/firefox-extension-skills
/plugin install firefox-extension-skills@firefox-extension-skills
```

Or clone it and symlink it into your skills directory:

```
git clone git@github.com:zcorpan/firefox-extension-skills ~/git/zcorpan/firefox-extension-skills
ln -s ~/git/zcorpan/firefox-extension-skills ~/.claude/skills/firefox-extension-skills
```
