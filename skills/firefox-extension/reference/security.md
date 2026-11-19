# Security

If the repo already has a written threat model, start from it: check it still matches the extension, update it, and reason about what the change adds. Otherwise reason from the ground up. A checklist from another extension may not apply; use the two examples below to see what the reasoning looks like, not what to conclude.

## Reason

1. List every input by who can write it: web pages (their DOM, scripts, URLs, network responses), other extensions, native hosts, remote APIs, files, the user. Anything an outsider can write is untrusted.
2. List what the extension holds that an outsider doesn't: permissions, host permissions, the page's JS world (`world`), native messaging, stored secrets, the user's logged-in sessions.
3. For each input, ask what an attacker who controls it could make the extension do that they couldn't do without it. Include attackers who only control content that ends up on a victim's page (user-generated content), and each browser state the extension runs in.
4. State the rule the extension must hold, in one sentence, and the properties that follow. Write them in the repo (`SECURITY-REVIEW.md`, or a README "Security" section) with how each is tested.
5. Add a test for each property, preferably one that fails on a known-bad build.
6. Repeat on every change that adds a permission, input, output or sink. Update the written model when a property changes.

Also ship `SECURITY.md` pointing at private vulnerability reporting.

## Examples (not templates)

- A content script injected into every page and frame, with no privileges beyond the page's own: the rule was "a page can't do anything through the extension that it couldn't do without it". Properties came from that: dormant when not needed, same inputs accepted as the native feature, content can't steer the extension's code (DOM clobbering of `document`/form members, text decoded twice by serialize-then-reparse).
- A content script on one site that sends page-controlled data to a model through a native host: PR text can contain prompt injection, so model output is untrusted too. Properties: output is only inserted as text, the model has no tools, the API key stays out of the browser, deterministic checks run on text that reaches the page, user clicks gate every paid request.
