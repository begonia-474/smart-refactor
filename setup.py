from setuptools import setup, find_packages

setup(
    name="smart-refactor",
    version="0.1.0",
    description="AI-powered code refactoring agent",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "openai>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "smart-refactor=smart_refactor.cli:main",
        ],
    },
)
