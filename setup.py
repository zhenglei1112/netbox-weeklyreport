from setuptools import setup, find_packages

setup(
    name='netbox-weeklyreport',
    version='0.1',
    description='NetBox Weekly Report Plugin',
    install_requires=[],
    packages=find_packages(),
    package_data={
        'netbox_weeklyreport': ['templates/*/*.html', 'templates/*/*/*.html'],
    },
    include_package_data=True,
    zip_safe=False,
)
