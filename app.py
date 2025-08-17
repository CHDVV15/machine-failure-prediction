from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
import os

app = Flask(__name__)

# Load the trained model and scaler
try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
except FileNotFoundError:
    print("Model files not found. Please run train_model.py first.")
    model = None
    scaler = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        data = request.get_json()
        
        # Extract features
        features = [
            int(data['footfall']),
            int(data['tempMode']),
            int(data['AQ']),
            int(data['USS']),
            int(data['CS']),
            int(data['VOC']),
            int(data['RP']),
            int(data['IP']),
            int(data['Temperature'])
        ]
        
        # Convert to numpy array and reshape
        features_array = np.array(features).reshape(1, -1)
        
        # Scale features
        features_scaled = scaler.transform(features_array)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0]
        
        # Format result
        result = {
            'prediction': 'Machine Failure Detected' if prediction == 1 else 'No Failure Detected',
            'confidence': f"{max(probability) * 100:.2f}%",
            'failure_probability': f"{probability[1] * 100:.2f}%",
            'success_probability': f"{probability[0] * 100:.2f}%"
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
