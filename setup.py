#! /usr/bin/env python

import sys
import sysconfig

try:
    from Cython.Build import cythonize
except ImportError:
    print("\nPlease install Cython before building cesium.\n")
    sys.exit(1)

try:
    import setuptools_scm  # noqa: F401
except ImportError:
    print("\nPlease install setuptools_scm before building cesium.")
    sys.exit(1)

from setuptools import Extension, find_namespace_packages, setup
from setuptools.command.build_ext import build_ext

# Free-threaded builds do not support the Limited API before Python 3.15
LIMITED_API = not sysconfig.get_config_var("Py_GIL_DISABLED")
LIMITED_API_VERSION = 0x030D0000  # Python 3.13


def extensions():
    limited_api_kwargs = {}
    if LIMITED_API:
        limited_api_kwargs = dict(
            py_limited_api=True,
            define_macros=[("Py_LIMITED_API", LIMITED_API_VERSION)],
        )
    cython_exts = cythonize(
        Extension(
            "cesium.features._lomb_scargle",
            sources=["cesium/features/_lomb_scargle.pyx"],
            **limited_api_kwargs,
        ),
    )
    return cython_exts


if __name__ == "__main__":
    metadata = dict(
        name="cesium",
        packages=find_namespace_packages(
            include=["cesium*"],
        ),
        cmdclass={"build_ext": build_ext},
        ext_modules=extensions(),
    )
    if LIMITED_API:
        metadata["options"] = {"bdist_wheel": {"py_limited_api": "cp313"}}

    setup(**metadata)
