from pathlib import Path

import setuptools
import sys

version = float(open('version.txt', 'r').read())
if 'increment_version' in sys.argv:
    version = round(version + 0.1, 1)
    print('incrementing version to', version)
    open('version.txt', 'w').write(str(version))
    sys.argv.remove('increment_version')

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setuptools.setup(
    name='django_reusable',
    version=str(version),
    author='Naved Rangwala',
    author_email='naved@ecarone.com',
    description='Agnostic and easy to use reusable library for django',
    url='https://github.com/navedr/django-reusable',
    license='BSD',
    packages=setuptools.find_packages(exclude=['tests', 'tests.*', 'scripts', 'scripts.*', 'example', 'example.*']),
    include_package_data=True,
    long_description=long_description,
    long_description_content_type='text/markdown',
    install_requires=[
        'Django>=5.2,<6.2',
        'django-tables2>=3.0',
        'django-crispy-forms>=2.3',
        'crispy-bootstrap4>=2024.10',
    ],
    python_requires='>=3.12',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Environment :: Web Environment',
        'Framework :: Django',
        'Framework :: Django :: 5.2',
        'Framework :: Django :: 6.0',
        'Framework :: Django :: 6.1',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: BSD License',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Topic :: Utilities'
    ]
)
