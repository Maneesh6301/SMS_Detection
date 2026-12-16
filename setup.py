from setuptools import find_packages,setup
from typing import List

Hypen="-e ."


def requirements(file_path:str)->List[str]:
    """
    This function read requirements from a file
    """
    requirements=[]

    with open(file_path,"r") as file_obj:
        requirements=file_obj.readlines()

    requirements=[req.strip() for req in requirements if req.stri()]
    requirements=[req for req in requirements if req!=Hypen]
    return requirements

setup(
    name="SMS_Detection",
    version="0.0.0.1",
    author="Maneesh",
    e_mail="maneesh6301@gmail.com",
    packages=find_packages(),
    install_requires=requirements()
)