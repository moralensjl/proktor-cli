from setuptools import setup, find_packages

setup(
    name='proktor-cli',
    version='0.1.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'click',
        'requests',
        'tqdm',
        'psutil',
    ],
    entry_points={
        'console_scripts': [
            'proktor=proktor.main:cli',
        ],
    },
)