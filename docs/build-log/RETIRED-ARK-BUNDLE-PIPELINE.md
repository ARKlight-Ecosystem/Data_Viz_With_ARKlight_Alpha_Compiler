# Retired: the `.ark` single-file bundle pipeline

This project used to ship a second build artifact alongside the real
`ARK/` output: a sealed, single-file `arklight-vs-frontend.ark` bundle,
produced by `arklight pack ARK -o arklight-vs-frontend.ark` as the last
step of the old `build.sh`. Both the bundle and `build.sh` have since
been removed. This page exists so the reasoning behind it isn't lost,
not because any of it still runs.

## The problem it solved

Distributing the raw `.ark` file for someone to download and
double-click relies on their OS recognizing the `.ark` extension and
handing it to a browser. Desktop OSes are often permissive enough for
this to work; Android has no registered app for an unrecognized
extension, so the download just sits there with no "Open with Browser"
option.

## How it was fixed

Not a workaround on the phone -- not relying on file association at all.
The old `build.sh`:

1. Copied the packed bundle into `ARK/arklight-vs-frontend.ark`, so it
   was served over HTTP once deployed, instead of handed to the OS as a
   downloaded file.
2. Wrote `ARK/_headers` (Cloudflare's custom-headers convention) forcing
   `Content-Type: text/html` and `Content-Disposition: inline`
   specifically on that path. This worked because the `.ark` polyglot's
   front matter is real, valid HTML from byte zero by design --
   Wrangler would otherwise have guessed `application/octet-stream` for
   an unrecognized extension, which is exactly what triggers the
   download-with-no-viewer behavior on Android. Forcing `text/html` made
   any browser render it directly in-tab over HTTP, no OS file-type
   association involved.
3. Linked to it from the site's footer ("Download offline bundle
   (.ark)").

**Graceful degradation:** if `arklight pack` failed, `build.sh` skipped
steps 1-2 entirely -- no `_headers`, no copied bundle -- but the rest of
the site still built and deployed. The footer link, if it still existed
on a given page, would have 404'd through Cloudflare's own
`not_found_handling: 404-page` into a normal in-browser 404, not a
phone-native dead end.

## An alternative that was tried and reverted

An earlier draft used `hasattr(arklight, "backend")`-style introspection
to detect `alpha` vs. stable, plus a Worker script forcing
`Content-Disposition: attachment` on the download. Both were wrong in
practice: the `hasattr` check returned `False` on *both* branches (Python
doesn't bind a submodule onto a package unless something already
imported it), and forcing `attachment` reproduces the original Android
bug on purpose.

## Why it's gone now

The `.ark` bundle was a convenience for local/offline viewing, never the
thing a static host actually served -- `ARK/`'s real files always were.
Simplifying the build to just chart generation + `arklight build` drops
an entire maintenance surface (packing, header injection, the Android
workaround) for a feature that was a nice-to-have, not the deliverable.
If it's wanted back, `arklight pack` itself hasn't gone anywhere in
ARKlight -- it would just need `_headers`, the copy step, and a footer
link re-added here.
