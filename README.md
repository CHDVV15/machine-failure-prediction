# Machine Failure Prediction Web Application

A web-based machine learning application that predicts machine failures based on various sensor parameters using Logistic Regression.

## Features

- **Machine Learning Model**: Logistic Regression model trained on machine sensor data
- **Web Interface**: Beautiful, responsive web form for inputting machine parameters
- **Real-time Predictions**: Instant failure predictions with confidence scores
- **Modern UI**: Bootstrap-based design with smooth animations

## Model Input Parameters

The application takes the following 9 parameters as input:

1. **Footfall** - Number of people/objects detected
2. **Temperature Mode** - Operating temperature mode (0-7)
3. **AQ (Air Quality)** - Air quality level (1-7)
4. **USS** - Ultrasonic sensor level (1-7)
5. **CS** - Control system level (1-7)
6. **VOC** - Volatile organic compounds level (0-6)
7. **RP** - Response parameter (numeric value)
8. **IP** - Input parameter level (1-6)
9. **Temperature** - Temperature level (1-7)

## Model Performance

- **Accuracy**: 91%
- **Algorithm**: Logistic Regression
- **Data Size**: 944 samples
- **Features**: 9 input parameters
- **Target**: Binary classification (Failure/No Failure)

## Local Development Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd machine-failure-prediction
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the model**
   ```bash
   python train_model.py
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000`

## Deployment on Render

### Step 1: Push to Git Repository

1. **Initialize Git repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Machine failure prediction web app"
   ```

2. **Create a new repository on GitHub/GitLab**
   - Go to GitHub.com and create a new repository
   - Copy the repository URL

3. **Add remote and push**
   ```bash
   git remote add origin <your-repo-url>
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Render

1. **Sign up/Login to Render**
   - Go to [render.com](https://render.com)
   - Sign up with your GitHub account

2. **Create a new Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the repository you just created

3. **Configure the service**
   - **Name**: `machine-failure-prediction` (or your preferred name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt && python train_model.py`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Choose Free plan

4. **Deploy**
   - Click "Create Web Service"
   - Render will automatically build and deploy your application
   - Wait for the build to complete (usually 5-10 minutes)

5. **Access your application**
   - Once deployed, you'll get a URL like: `https://your-app-name.onrender.com`
   - Your application is now live on the internet!

## Project Structure

```
machine-failure-prediction/
├── app.py                 # Main Flask application
├── train_model.py         # Model training script
├── templates/
│   └── index.html        # Web interface template
├── requirements.txt       # Python dependencies
├── Procfile              # Render deployment configuration
├── README.md             # This file
├── data (1).csv          # Training dataset
├── model.pkl             # Trained model (generated after training)
├── scaler.pkl            # Feature scaler (generated after training)
└── confusion_matrix.png   # Model evaluation plot (generated after training)
```

## API Endpoints

- `GET /` - Main web interface
- `POST /predict` - Prediction endpoint (expects JSON with 9 parameters)
- `GET /health` - Health check endpoint

## Example API Usage

```bash
curl -X POST https://your-app.onrender.com/predict \
  -H "Content-Type: application/json" \
  -d '{
    "footfall": 100,
    "tempMode": 3,
    "AQ": 4,
    "USS": 5,
    "CS": 6,
    "VOC": 2,
    "RP": 45,
    "IP": 4,
    "Temperature": 2
  }'
```

## Model Training Details

The model is trained using:
- **Algorithm**: Logistic Regression
- **Data Split**: 80% training, 20% testing
- **Feature Scaling**: StandardScaler
- **Random State**: 15 (for reproducibility)
- **Evaluation Metrics**: Accuracy, Precision, Recall, F1-Score

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues:
1. Check the Render logs in your dashboard
2. Ensure all dependencies are properly installed
3. Verify the model files are generated after training
4. Check the browser console for JavaScript errors

## Future Enhancements

- Add more machine learning algorithms
- Implement model retraining capabilities
- Add data visualization dashboard
- Support for batch predictions
- API rate limiting and authentication
