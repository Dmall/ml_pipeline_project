from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = "-e."

def get_requirements(filepath: str) -> List[str]:
    requirements = []

    with open(filepath) as file_obj:
        requirements = file_obj.readlines()
        requirements = [ i.replace("\n", "") for i in requirements]

        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)



setup(
    name='ML_PIPELINE_PROJECT',
    version='0.0.1',
    author='Nunu Nunu',
    author_email='your.email@example.com',
    description="Machine Learning Pipeline Project",
    url='https://github.com/yourusername/your-repo',
    packages=find_packages(),
    install_requeries = get_requirements("requirements.txt")

)