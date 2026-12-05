# Native wrappers (`arklight android` / `arklight desktop`) investigation

Both backends are listed `IN PROGRESS` in [`content/changelog.py`](../../content/changelog.py)
(v0.080 Android, v0.100 Desktop) and are explicitly excluded from
upstream's own `main` branch -- see `ARKlight-Alpha`'s root README,
"Android and Desktop packaging". This project's own `alpha` install
(0.70.6) has both commands, so this log records a real pass through
each, against this site's own `arklight build` output, on a clean
Ubuntu 24.04 container with no prior Android/desktop toolchain
installed. [`/native-wrappers`](../../pages/native_wrappers.py) is the
reader-facing, condensed version of this same pass.

## Desktop -- scaffold, build, and launch all confirmed

```bash
arklight desktop scaffold ARK -o my-desktop-app
```

Produced a 9-file project: `main.c` (a GTK3 + WebKit2GTK host loading
the site from memory through an in-process `ark:` resource scheme),
generated `assets.gen.c`/`assets.gen.h` (the packaged build output,
embedded as C byte arrays), a `Makefile`, a `.desktop` launcher entry,
and a GitHub Actions workflow (`.github/workflows/desktop-build.yml`)
with its own smoke-test script.

Installing the build dependencies and building was clean, no friction:

```bash
apt install build-essential pkg-config libgtk-3-dev libwebkit2gtk-4.1-dev
make
```

-- resolved with no missing packages or version conflicts, and `make`
produced `bin/arklight-app`, a real linked ELF binary, with no errors.

The generated CI workflow's own smoke-test script
(`.github/scripts/desktop-smoke-test.sh`) launches the binary, waits
five seconds, and confirms it's still running (a crash-on-startup
check, not a visual one). Run directly it failed as expected --
`cannot open display` with no X server -- so it was re-run exactly as
the CI job does, under a virtual display:

```bash
xvfb-run -a bash .github/scripts/desktop-smoke-test.sh
# Launching bin/arklight-app
# libEGL warning: DRI3 error: Could not get DRI3 device
# bin/arklight-app launched and is still running -- smoke test passed.
```

Passed. The `libEGL`/DRI3 warning is Mesa falling back to software
rendering under Xvfb (no GPU in this container) -- expected here, not a
bug in the scaffold.

**One real finding:** unlike the Android scaffold below, `arklight
desktop scaffold` has no flag to set the app's display name --
confirmed by reading its own `--help` (`build_dir`, `-o/--output`,
`--target {linux}` only). Every scaffold produces an app named
"ARKlight App" / `com.arklight.app` regardless of the build output's
own `<title>`.

## Android -- scaffold confirmed, local APK build not attempted

```bash
arklight android scaffold ARK -o my-android-app
```

Produced a real 55-file Android Studio / Gradle project. The app name
(`ARKlight vs. Traditional Frontend Frameworks`), a derived package ID
(`com.arklight.arklight_vs_traditional_frontend_framewo`), and the
system-bar color (`#0C0C0E`, read from the build's own stylesheet
`--ark-bg`) were all picked up automatically from the build output --
not placeholders, and a real difference from the desktop scaffold
above. The command's own output also warned, correctly, that no
`--debug-keystore` was given, so debug builds will sign with whatever
machine builds them.

**Not confirmed on this pass:** a local `./gradlew assembleDebug`.
This container has a JDK (OpenJDK 21) but no system-installed Gradle,
no Android SDK, and the scaffold itself vendors no Gradle wrapper
(`gradlew`) -- building locally would mean fetching the Android SDK
and a Gradle distribution, neither reachable from this sandbox's
network allowlist. The scaffold's own recommended path for exactly
this situation -- push the generated project, let
`.github/workflows/android-build.yml` build a debug APK and smoke-test
it on a GitHub-hosted runner and emulator -- was not exercised either,
since that needs a real GitHub remote. Both are left as documented
upstream behavior, not independently confirmed here, and the
`/native-wrappers` page says so rather than implying otherwise.

## Net effect

Neither backend is in upstream's own stable branch yet, and the
Changelog's `IN PROGRESS` label is accurate -- the Android side in
particular still has real, confirmed-missing pieces (no local build
command, no release signing). But "in progress" in this case did not
mean broken: the desktop path scaffolded, compiled, and ran correctly
on the first real attempt, with its own CI-equivalent smoke test
passing too.
