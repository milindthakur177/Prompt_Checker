from setuptools import setup, find_packages

setup(
    name="prompt_checker",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "transformers",
        "sentence-transformers",
        "pytest",
        "pytest-cov",
    ],
    entry_points={
        'console_scripts': [
            'checker=prompt_checker.checker:main',
        ],
    },
    author="Milind Thakur",
    description="A tool to check contradictions, redundancy, sensitive info, and prompt completeness.",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
)
