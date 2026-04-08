from setuptools import setup, find_packages

setup(
    name="code_debug_env",
    version="1.0.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "server=server.app:main",
        ]
    },
)
