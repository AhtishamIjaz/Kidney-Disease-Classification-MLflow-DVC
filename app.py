import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS, cross_origin
from cnnClassifier.utils.common import decodeImage
from cnnClassifier.pipeline.prediction import PredictionPipeline

# Initializing the Flask app with the specific folder name 'template'
app = Flask(__name__, template_folder='template')
CORS(app)

class ClientApp:
    def __init__(self):
        self.filename = "inputImage.jpg"
        # AUTOMATION LOGIC: If model doesn't exist, run the training pipeline
        if not os.path.exists("artifacts/training/model.h5"):
            os.system("python main.py")
            
        self.classifier = PredictionPipeline(self.filename)

# Route for the Home Page
@app.route("/", methods=['GET'])
@cross_origin()
def home():
    return render_template('index.html')

# Route for Training (Optional: can be triggered via URL /train)
@app.route("/train", methods=['GET','POST'])
@cross_origin()
def trainRoute():
    os.system("python main.py")
    return "Training done successfully!"

# Route for Prediction
@app.route("/predict", methods=['POST'])
@cross_origin()
def predictRoute():
    image = request.json['image']
    decodeImage(image, clApp.filename)
    result = clApp.classifier.predict()
    return jsonify(result)

if __name__ == "__main__":
    clApp = ClientApp()
    # Ensure port matches what you are typing in the browser
    app.run(host='0.0.0.0', port=8000)