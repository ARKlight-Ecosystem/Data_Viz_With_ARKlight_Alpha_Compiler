"""
/native-wrappers content: ARKlight's Android and Desktop packaging
backends -- both listed `IN PROGRESS` in `content/changelog.py`
(v0.080, v0.100). Upstream's own root README says its `main` branch
only ships what's stable, so `arklight android`/`arklight desktop`
aren't documented there yet; this page exists because this project's
own `ARKlight-Alpha` install *does* have them, both commands were
actually run against this site's own `arklight build` output, and the
desktop path was built and launched for real. Every row below is
marked confirmed or not -- nothing here states a result that wasn't
observed in a real run, the same rule `docs/build-log/
ARKLIGHT-COMPATIBILITY-LOG.md` follows.
"""

NATIVE_WRAPPERS_INTRO = (
    "Beyond the browser, ARKlight's alpha channel can package this same "
    "build output as a native Linux desktop app or an Android app. "
    "Neither is part of ARKlight's stable `main` branch yet -- see the "
    "upstream README's own \"Android and Desktop packaging\" note -- so "
    "treat this page the way the rest of this site treats a work in "
    "progress: shown honestly, including what wasn't finished."
)

# Each entry: (title, command, note, confirmed). `confirmed=True` means
# this exact command was run against this repo's own build output
# during this pass; `confirmed=False` means it's documented upstream
# behavior that wasn't exercised here (and the note says why).
WRAPPERS = [
    {
        "name": "Desktop (Linux)",
        "status": "IN PROGRESS -- scaffold, build, and launch all confirmed",
        "summary": (
            "`arklight desktop scaffold` generates a native GTK3 + "
            "WebKit2GTK host project that loads the packaged site from "
            "memory, through an in-process `ark:` resource scheme -- not "
            "a second application framework."
        ),
        "steps": [
            (
                "1. Scaffold",
                "arklight desktop scaffold ARK -o my-desktop-app",
                "Templating + asset-embedding only -- no C toolchain "
                "needed for this step itself. Produced 9 files, "
                "including a GitHub Actions workflow and a .desktop "
                "launcher entry.",
                True,
            ),
            (
                "2. Install dev headers",
                "apt install build-essential pkg-config libgtk-3-dev "
                "libwebkit2gtk-4.1-dev",
                "Confirmed on a clean Ubuntu 24.04 install: both "
                "packages resolved and installed with no missing "
                "dependencies or version conflicts.",
                True,
            ),
            (
                "3. Build",
                "make",
                "Produced bin/arklight-app, a real linked ELF binary "
                "against GTK3/WebKit2GTK -- a clean build, no errors.",
                True,
            ),
            (
                "4. Smoke-test",
                "xvfb-run -a bash .github/scripts/desktop-smoke-test.sh",
                "The exact script the generated CI workflow runs: "
                "launches the binary, waits five seconds, confirms "
                "it's still alive. Passed under Xvfb here -- the same "
                "headless check the real GitHub Actions job performs.",
                True,
            ),
        ],
        "caveats": [
            "Linux only for now -- `--target` accepts no other value "
            "yet; macOS/Windows are documented as future work upstream, "
            "not something this scaffold can produce today.",
            "No installer or packaging step beyond the bare binary plus "
            "a .desktop launcher entry.",
            "The scaffold names the app \"ARKlight App\" / "
            "com.arklight.app unconditionally -- unlike the Android "
            "scaffold below, it has no flag or config file to read the "
            "app name from the build output's own <title>, confirmed "
            "by running it with no further options available.",
        ],
    },
    {
        "name": "Android",
        "status": "IN PROGRESS -- scaffold confirmed, local APK build not attempted here",
        "summary": (
            "`arklight android scaffold` generates a normal Android "
            "Studio / Gradle project (Application mode) plus a CI "
            "workflow that builds and smoke-tests a debug APK on "
            "GitHub's own runners -- no local JDK or Android SDK needed "
            "for that path."
        ),
        "steps": [
            (
                "1. Scaffold",
                "arklight android scaffold ARK -o my-android-app",
                "Produced a real Gradle project (55 files). The app "
                "name, package ID, and system-bar color were all "
                "derived automatically from the build output's own "
                "index.html <title> and --ark-bg stylesheet value -- "
                "not placeholders.",
                True,
            ),
            (
                "2. Build locally",
                "./gradlew assembleDebug",
                "Not run here -- this environment has a JDK but no "
                "Gradle or Android SDK, and the scaffold doesn't vendor "
                "a Gradle wrapper of its own. Documented upstream, not "
                "confirmed on this pass.",
                False,
            ),
            (
                "3. Build + smoke-test in CI",
                "git push",
                "The generated .github/workflows/android-build.yml "
                "builds a debug APK on a GitHub-hosted runner, then "
                "installs and launches it on a throwaway emulator to "
                "confirm it doesn't crash on startup -- the path the "
                "scaffold's own output recommends in place of a local "
                "toolchain.",
                False,
            ),
        ],
        "caveats": [
            "`arklight android build`, `--install`, and `--release` "
            "(doing the same steps locally, rather than in CI) are not "
            "implemented yet -- Stages 5-7 of the upstream design "
            "ladder; only `scaffold` and `sync` exist today.",
            "No pinned debug-signing key by default: a debug APK built "
            "in CI won't share a signature with one built on your own "
            "machine unless you re-run scaffold with "
            "--debug-keystore.",
            "No release-build job is generated at all -- an unsigned "
            "release APK isn't installable, and a signed one needs a "
            "keystore only the project owner should hold.",
        ],
    },
]
