import os
from pathlib import Path
import logging

# Standard logging to see progress in terminal
logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

project_name = "cnnClassifier"

list_of_files = [
    ".github/workflows/.gitkeep", # For CI/CD automation
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py", # Stage logic (Ingestion, Training)
    f"src/{project_name}/utils/__init__.py",      # Helper functions
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",# Config manager
    f"src/{project_name}/pipeline/__init__.py",   # Training/Prediction pipelines
    f"src/{project_name}/entity/__init__.py",     # Data classes (inputs/outputs)
    f"src/{project_name}/constants/__init__.py",  # Fixed paths
    "config/config.yaml",  # Path configurations
    "dvc.yaml",            # Pipeline orchestration
    "params.yaml",         # Hyperparameters (learning rate, etc.)
    "requirements.txt",
    "setup.py",
    "research/trials.ipynb", # For experimentation
    "templates/index.html"   # For the web app UI
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory; {filedir} for the file: {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"file already exists: {filename}")