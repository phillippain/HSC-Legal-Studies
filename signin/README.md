# Microsoft sign-in for the writing tools

Lets a student sign in with their Department Microsoft account so their progress follows them between devices.
**It is off until both IDs are in `config.js`.** While it is off the tools make no request to Microsoft and show nothing new.

## Turning it on
1. Paste the application (client) ID and directory (tenant) ID into `config.js`.
2. Test with one staff account and one student account (list below), then commit and push.

To turn it off again, empty the two IDs. Work saved in browsers is not affected.

## What IT registers
| Setting | Value |
|---|---|
| Supported accounts | This organisation only (single tenant) |
| Platform | Single-page application (authorisation code flow with PKCE, no client secret) |
| Redirect URI | `https://phillippain.github.io/HSC-Legal-Studies/auth.html` |
| Microsoft Graph delegated permission | `Files.ReadWrite.AppFolder` |
| Standard sign-in scopes (requested by the MSAL library) | `openid`, `profile`, `offline_access` |

`User.Read` is not needed: the student's name comes from the sign-in itself.

## What is saved, and where
One JSON file for each tool, in the app's own folder in the student's OneDrive (`Apps/<app name>/`):
`paragraph-lab.json`, `question-lab.json`, `be-the-marker.json`, `response-builder.json`, `evidence-recall.json`, `rewrite-lab.json`, `counterpoint.json`, `intro-lab.json`.
Each holds everything that tool keeps in the browser: activities done, self-marks, plans, **and the writing itself**
(paragraphs, theses, reasons and any typed timed response). If a student chooses between two versions, the one they
did not keep may be saved beside it as `<tool>-replaced.json`.

The teacher cannot see any of it. A class view would need a separate, approved permission.
Fonts come from Google Fonts, as they do on every page of the site. Since 25 December 2026 the tools also carry the
site's Google Analytics tag. It is separate from the sign-in, and the tools do not pass student writing or account details to it.

## Shared computers
- Work done under one account is never sent to another. It is set aside on the device for its owner.
- Unlinked work already on the device is added to an account only if the student says it is theirs.
- Signing out saves first, then clears that student's work from the browser.
- A student who closes the page without signing out leaves their work visible in that browser, as happens now.

## Files
`config.js` the two IDs · `sync.js` all the logic · `msal-browser.min.js` Microsoft's sign-in library, v4.30.0, unmodified (MIT) ·
`../auth.html` the page Microsoft returns to. The tools load the first two with script tags at the end of each `template.html`.
A new tool needs an entry in `TOOLS` in `sync.js` and the same two tags.

## Check with real accounts before class use
Sign in, work, reload · open on a second device · change both and choose · sign out and sign in as someone else · go offline and return.
