import platform
import re

from importlib.metadata import PackageNotFoundError, version

python_version = platform.python_version()
print(f"Python: {python_version}")
print(f"re: {re.__version__}")
print(f"argparse, collections, pathlib, unittest: bundled with Python {python_version}")
try:
    print(f"pip: {version('pip')}")
except PackageNotFoundError:
    print("pip: not installed")
