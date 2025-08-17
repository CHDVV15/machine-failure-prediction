import requests
import json

def test_prediction():
    """Test the prediction endpoint with sample data"""
    
    # Sample data for testing
    test_data = {
        "footfall": 100,
        "tempMode": 3,
        "AQ": 4,
        "USS": 5,
        "CS": 6,
        "VOC": 2,
        "RP": 45,
        "IP": 4,
        "Temperature": 2
    }
    
    try:
        # Test local endpoint
        response = requests.post('http://localhost:5000/predict', 
                               json=test_data,
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Prediction successful!")
            print(f"Result: {result['prediction']}")
            print(f"Confidence: {result['confidence']}")
            print(f"Failure Probability: {result['failure_probability']}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection error: Make sure the Flask app is running on localhost:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_health():
    """Test the health endpoint"""
    try:
        response = requests.get('http://localhost:5000/health')
        if response.status_code == 200:
            print("✅ Health check passed!")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error: Make sure the Flask app is running on localhost:5000")

if __name__ == "__main__":
    print("Testing Machine Failure Prediction Web App...")
    print("=" * 50)
    
    test_health()
    print()
    test_prediction()
