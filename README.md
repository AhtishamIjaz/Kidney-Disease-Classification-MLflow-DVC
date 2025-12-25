Kidney Disease Classification - MLOps & DVC
📋 Project Overview
This is a comprehensive End-to-End Deep Learning application for classifying Kidney CT scan images into Normal or Tumor categories. This project emphasizes MLOps principles by utilizing DVC (Data Version Control) for pipeline management, ensuring reproducibility, and modular code architecture for scalability.

Key Features:
MLOps Integration: Automated pipeline management using DVC to track data and model versions.

Modular Architecture: Clean separation of concerns between Data Ingestion, Model Preparation, Training, and Evaluation.

Transfer Learning: Powered by the VGG16 architecture for high-accuracy feature extraction.

Robust Data Ingestion: Automated scripts to pull data directly from Google Drive.

Interactive Web UI: A Flask-based interface for real-time predictions.

🛠️ Tech Stack
MLOps: DVC (Data Version Control)

Deep Learning: TensorFlow, Keras, VGG16

Web Framework: Flask

Environment Management: Conda/Python Venv

Utilities: Gdown, PyYAML, Loguru

📂 Project Structure
Plaintext

.
├── artifacts/           # Versioned data, base models, and trained weights
├── config/              # Configuration files (config.yaml)
├── src/                 # Source code
│   └── cnnClassifier/
│       ├── components/  # Modular logic (Ingestion, Training, etc.)
│       ├── pipeline/    # Stage orchestration & Prediction logic
│       └── utils/       # Common helper functions (IO/Image processing)
├── template/            # HTML/CSS for Flask Web App
├── app.py               # Flask application entry point
├── main.py              # Central pipeline executor
├── dvc.yaml             # DVC pipeline orchestration
└── params.yaml          # Hyperparameters and constants
🚀 How to Run
1. Clone the Repository
Bash

git clone https://github.com/your-username/Kidney-Disease-Classification.git
cd Kidney-Disease-Classification
2. Set Up Environment
Bash

python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
# Install requirements:
pip install -r requirements.txt
3. Execute the MLOps Pipeline (DVC)
To run all stages (Ingestion → Base Model → Training → Evaluation) automatically:

Bash

dvc repro
4. Launch the Application
Start the web server to test the model:

Bash

python app.py
Open your browser and navigate to: http://localhost:8000

🧠 Model Summary
The project uses the VGG16 model as a base, with custom layers added for binary classification.

Input Shape: (224, 224, 3)

Activation: Softmax

Optimizer: SGD (Stochastic Gradient Descent)

Data Augmentation: Included in the training pipeline to prevent overfitting.

📄 License
Distributed under the MIT License.