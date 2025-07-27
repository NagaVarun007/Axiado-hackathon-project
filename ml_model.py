from sklearn.ensemble import IsolationForest
import joblib
import numpy as np

MODEL_FILE = "iforest.joblib"

def train_model(normal_data):
    """Train and save the Isolation Forest model."""
    model = IsolationForest(contamination=0.05, random_state=0)
    model.fit(normal_data)
    joblib.dump(model, MODEL_FILE)
    print("Model trained and saved to", MODEL_FILE)
    return model

def load_model():
    """Load the trained model from disk."""
    try:
        return joblib.load(MODEL_FILE)
    except FileNotFoundError:
        print("Model file not found. Please train the model first.")
        return None

def is_anomaly(features):
    """Check if features represent an anomaly."""
    model = load_model()
    if model is None:
        return False
    prediction = model.predict(features)
    return prediction[0] == -1  # -1 for anomaly, 1 for normal

class AnomalyDetector:
    def __init__(self):
        self.model = None
        self.trained = False

    def fit(self, X):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.model.fit(X)
        self.trained = True

    def predict(self, X):
        if not self.trained:
            raise RuntimeError("Model not trained yet.")
        return self.model.predict(X)  # -1 for anomaly, 1 for normal

if __name__ == "__main__":
    # Generate more realistic training data
    print("Generating realistic training data...")
    
    # Normal temperature range (30-40°C = 0.3-0.4 normalized)
    # Normal flash_write = 0, occasional beacon = 1
    normal_samples = []
    for _ in range(200):
        temp = np.random.uniform(0.3, 0.4)  # Normal temp range
        flash_write = 0  # Normal - no flash writes
        beacon = np.random.choice([0, 1], p=[0.9, 0.1])  # 10% chance of beacon
        normal_samples.append([temp, flash_write, beacon])
    
    normal_data = np.array(normal_samples)
    
    # Train and save the model
    train_model(normal_data)
    
    # Test the model
    test_features = np.array([[0.35, 0, 0]])  # Normal
    anomaly_features = np.array([[0.9, 1, 1]])  # Anomalous
    
    print("Testing normal sample:", is_anomaly(test_features))
    print("Testing anomaly sample:", is_anomaly(anomaly_features)) 