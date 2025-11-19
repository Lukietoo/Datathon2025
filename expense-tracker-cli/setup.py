"""Setup script for expense tracker CLI"""

from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='expense-tracker-cli',
    version='1.0.0',
    author='Your Name',
    description='A command-line tool for tracking personal expenses',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/expense-tracker-cli',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    python_requires='>=3.8',
    install_requires=[
        'tabulate>=0.9.0',
    ],
    entry_points={
        'console_scripts': [
            'expense-tracker=expense_tracker:main',
        ],
    },
)
