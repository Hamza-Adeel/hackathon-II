"""
Setup file for Todo Console App
"""
from setuptools import setup, find_packages

setup(
    name="todo-console-app",
    version="1.0.0",
    description="A simple in-memory todo console application",
    author="Agentic AI SDK",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'todo=src.cli.todo_cli:main',
        ],
    },
    python_requires='>=3.13',
    install_requires=[],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)