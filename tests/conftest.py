"""
Shared fixtures for this repo's test suite.

Nothing here is an ARKlight module and none of it ships -- same status
as generate_assets.py and tools/check_type_checking_data.py (see their
own docstrings): a project-local tool, not something `arklight build`
or the site itself ever imports.

These tests need ARKlight's `alpha` channel actually installed (see
README.md, "Which ARKlight this needs") and the license-acceptance env
var set -- both already required to build this site at all, so CI's
"Install ARKlight-Alpha" step (see .github/workflows/deploy.yml and
.github/workflows/tests.yml) covers both. Running locally: the same
`ARKLIGHT_ACCEPT_LICENSE=1` you'd set for `arklight build` applies
here too.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

# Make `import content.*`, `import site_config`, etc. work the same way
# tools/check_type_checking_data.py already does, regardless of the
# directory pytest was invoked from.
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _license_env() -> dict[str, str]:
    env = dict(os.environ)
    env.setdefault("ARKLIGHT_ACCEPT_LICENSE", "1")
    return env


@pytest.fixture(scope="session")
def arklight_available() -> bool:
    """True if `arklight` is importable at all -- skip build-dependent
    tests with a clear reason instead of erroring when a contributor
    runs just `pytest tests/test_content_data.py` without installing
    ARKlight-Alpha first."""
    try:
        import arklight  # noqa: F401
        return True
    except ImportError:
        return False


@pytest.fixture(scope="session")
def built_site(tmp_path_factory, arklight_available):
    """Build this repo's real site.py once per test session (building
    once and sharing it is a lot cheaper than one `arklight build` per
    test) and hand back the output directory. Skips, rather than
    fails, when ARKlight itself isn't installed -- see
    `arklight_available` above."""
    if not arklight_available:
        pytest.skip("ARKlight (alpha) is not installed in this environment")

    out_dir = tmp_path_factory.mktemp("ARK-test-build")
    log_path = out_dir.parent / "build.log"

    result = subprocess.run(
        ["arklight", "build", "site.py", "-o", str(out_dir), "--no-open"],
        cwd=ROOT,
        env=_license_env(),
        capture_output=True,
        text=True,
    )
    log_path.write_text(
        f"$ arklight build site.py -o {out_dir} --no-open\n"
        f"exit code: {result.returncode}\n\n"
        f"--- stdout ---\n{result.stdout}\n"
        f"--- stderr ---\n{result.stderr}\n"
    )

    assert result.returncode == 0, (
        f"arklight build failed (see {log_path}):\n{result.stdout}\n{result.stderr}"
    )
    return out_dir
