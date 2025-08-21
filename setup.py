#this is build script for the setuptools,a tool used to package  and distribute Python projects.it like a blueprint that tells python  hot to install your project
from setuptools import find_packages,setup
setup(
    name="Green Vision",
    version=1.1,
    author="Abhishek Baradwaj",
    author_email='abhishekbaradwaj06@gmail.com',
    packages=find_packages(),
    install_requires=()
)