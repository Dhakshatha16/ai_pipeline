import torch
import torch.nn as nn
from feature_engineering import extract_features
from database import get_connection


# Simple CNN Model (same architecture used while saving model.pth)
class SimpleCNN(nn.Module):
    def __init__(self):
        super(SimpleCNN, self).__init__()
        self.flatten = nn.Flatten()
        self.fc = nn.Linear(128 * 128 * 3, 1)

    def forward(self, x):
        x = self.flatten(x)
        return torch.sigmoid(self.fc(x))


# Load trained model
model = SimpleCNN()
model.load_state_dict(torch.load("model/model.pth", map_location=torch.device("cpu")))
model.eval()


def run_inference(image_id, file_path):
    # Extract features
    features = extract_features(file_path)
    features = torch.tensor(features, dtype=torch.float32)

    # Run model prediction
    with torch.no_grad():
        output = model(features)
        confidence = output.item()

    # Decide prediction
    prediction = "AI Generated" if confidence > 0.5 else "Real"
    risk_level = "High" if confidence > 0.8 else "Low"

    # Store in database
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions 
        (image_id, prediction, confidence)
        VALUES (%s, %s, %s)
    """, (image_id, prediction, confidence))

    conn.commit()
    cursor.close()
    conn.close()

    return prediction, confidence
