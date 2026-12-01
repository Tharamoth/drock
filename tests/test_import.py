"""Smoke Test: the package installs and imports correctly"""

from importlib.metadata import version

import drock

def test_version_is_single_source():
    """The version installed with pip is the same as the one in the code
    
    pyproject.toml reads the version of drock.__version__(dynamic version)
    If someone writes by hand in another place and do not match the test fails
    """

    installed = version("drock")
    in_code = drock.__version__
    assert installed == in_code, f"the versions do not match, Installed {installed} and in code {in_code}" 