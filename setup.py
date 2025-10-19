from mypyc.build import mypycify
from setuptools import setup

setup(
    ext_modules=mypycify(["src/exc_error/_example.py", "src/exc_error/errors.py"]),
)
