
from setuptools import setup, find_packages

setup(
    name="mlops-recommender",
    version="0.1.0",
    description="MLOps Movie Recommendation System",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "scikit-learn",
        "mlflow",
        "pyyaml"
    ],
    python_requires=">=3.10",
)
