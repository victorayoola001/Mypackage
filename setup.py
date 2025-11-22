from setuptools import setup, find_packages

setup(name='Mypackage',
    version='0.1',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='A sample Python package',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    install_requires=['numpy'],
    url='https://github.com/victorayoola001/Mypackage',
    author='Victor Ayoola',
    author_email='ayoolavictor91@gmail.com'
)
       
