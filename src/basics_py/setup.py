from setuptools import find_packages, setup

package_name = "basics_py"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="arian",
    maintainer_email="a.arian26150@gmail.com",
    description="TODO: Package description",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "starter_node = basics_py.starter_node:main",
            "sensor = basics_py.sensor:main",
            "monitor = basics_py.monitor:main",
            "calculator = basics_py.calculator:main",
            "user_simple = basics_py.user_simple:main",
            "user_oop = basics_py.user_oop:main",
        ],
    },
)
