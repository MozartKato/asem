#!/usr/bin/env python3
"""
Setup script for ASEM Assembler
"""

from setuptools import setup, find_packages
import os

# Read README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read version from source
def get_version():
    version_file = os.path.join("src", "asem.py")
    with open(version_file, "r") as f:
        for line in f:
            if line.startswith("__version__"):
                return line.split('"')[1]
    return "1.0.0"

setup(
    name="asem-assembler",
    version=get_version(),
    author="ASEM Development Team",
    author_email="dev@asem-assembler.org",
    description="Educational x86-64 assembler with descriptive syntax and case insensitivity",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/asem-assembler",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/asem-assembler/issues",
        "Source": "https://github.com/yourusername/asem-assembler",
        "Documentation": "https://github.com/yourusername/asem-assembler/blob/main/docs/DOCUMENTATION.md",
    },
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    py_modules=["asem"],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: Education", 
        "Topic :: Software Development :: Assemblers",
        "Topic :: Software Development :: Compilers",
        "Topic :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Assembly",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Environment :: Console",
    ],
    keywords="assembler, assembly, nasm, x86-64, compiler, elf",
    python_requires=">=3.8",
    install_requires=[
        # No runtime dependencies - self-contained
    ],
    extras_require={
        "build": ["pyinstaller>=5.0"],
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.900",
        ],
        "docs": [
            "mkdocs>=1.4",
            "mkdocs-material>=8.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "asem=asem:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["examples/*.asem"],
    },
    zip_safe=False,
)
