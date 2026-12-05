"""
/getting-started content: the commands a newcomer actually runs.

Everything here was run against ARKlight 0.70.6 (the alpha build this
site is compiled with) and cross-checked with the PyPI release, 0.70.2.
Commands are shown verbatim -- an equivalent-looking paraphrase would be
the real inaccuracy.
"""

GETTING_STARTED_STEPS = [
    (
        "1. Install",
        "pip install arklight",
        "Needs Python 3.10 or newer. The first arklight command asks you "
        "to accept the license once (GPLv3 plus ARKlight's additional "
        "terms). In CI or any non-interactive shell, set "
        "ARKLIGHT_ACCEPT_LICENSE=1 after reading the LICENSE file.",
    ),
    (
        "2. Write a site",
        "arklight new mysite --template simple",
        "Scaffolds a starter project. Or write site.py by hand: it needs "
        "# include <stdlib.ARKlight> as its first line, a Site(), and "
        "at least one @site.page(\"/route\") function that returns a "
        "Page(...).",
    ),
    (
        "3. Build it",
        "arklight build site.py -o ARK --no-open",
        "Writes plain HTML, CSS and JavaScript into ARK/. Add "
        "--verbose to see each compiler stage, or --narrate to have "
        "the compiler describe what it is doing in sentences.",
    ),
    (
        "4. Look up a component",
        "arklight search Picture",
        "Prints required props and what the component may contain. "
        "Typo-tolerant: arklight search pictur suggests Picture and "
        "PictureSource.",
    ),
    (
        "5. Ship it",
        "arklight deploy cloudflare site.py",
        "Builds, then hands the output to Wrangler (Cloudflare Workers). "
        "It never installs Wrangler or touches credentials itself. "
        "Prefer a single file you can open from disk? "
        "arklight pack ARK -o mysite.ark seals the build into one "
        ".ark bundle and arklight unpack reverses it.",
    ),
]

CLI_REFERENCE = [
    (
        "Try the alpha channel without touching your install",
        "arklight --upgrade-alpha",
        "After a y/N confirmation, clones the separate ARKlight-Alpha "
        "repository into ./ARKlight-Alpha and installs it, editable, "
        "into its own ./ARKlight-Alpha-venv. Your existing arklight "
        "is left alone. This site is built that way.",
    ),
    (
        "Read ARKlight's own docs from the terminal",
        "arklight search --retrieve-doc",
        "Prints the documentation index when run from a source checkout; "
        "add --file NAME to print one document in full. A plain "
        "pip install does not ship the docs/ folder.",
    ),
    (
        "Scaffold a larger project",
        "arklight new myproject --template production --explain-architecture",
        "--template simple|production picks the starting layout; "
        "--explain-architecture prints the separation-of-concerns "
        "module split this very repository follows.",
    ),
    (
        "Turn a build into an installable PWA",
        "arklight pwa ARK --name \"My Site\" --icon assets/icon-192.png:192x192",
        "Adds a manifest and service worker to the build directory. "
        "--install-button additionally injects a browser install "
        "prompt and is flagged experimental (see the FAQ).",
    ),
    (
        "Override theme values for one build",
        "arklight build site.py --bg \"#0f0f1a\" --max-width 90rem --lang es",
        "--bg, --max-width, --font-family, --button-text and "
        "--lang take precedence over the matching Site(...) options "
        "without touching source.",
    ),
    (
        "Rebuild and reload while you edit (alpha)",
        "arklight live-streaming site.py",
        "A development helper: rebuilds on file changes and reloads the "
        "browser. Alpha only.",
    ),
]
