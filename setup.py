# setup.py
from setuptools import setup, find_packages

setup(
    name='planparser',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'typing',
    ],
    entry_points={
        # This creates a command-line script called 'chair_counter'
        # that executes the main() function in planparser.plan_parser
        'console_scripts': [
            'chair_counter = planparser.plan_parser:main',
        ],
    },
    author='Your Name',
    description='A package to parse 2D floor plans and count items.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/ChristianPacifici/chair-counter.git',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)