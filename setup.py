from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="commitai",
    version="1.0.0",
    author="Namit Sood",
    author_email="soodnamit08.com",
    description="🤖 AI-powered git commit message generator using Gemini",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/NamitSood-stack/commitai",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[],
    entry_points={
        "console_scripts": [
            "commitai=commitai.main:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Version Control :: Git",
    ],
    keywords=["git", "commit", "ai", "gemini", "cli", "developer-tools"],
)