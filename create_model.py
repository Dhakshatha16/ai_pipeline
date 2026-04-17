import torch
import torch.nn as nn
import os

# Define same model architecture used in inference_service.py
class SimpleCNN(nn.Module):
    def __init__(self):
        super(SimpleCNN, self).__init__()
        self.flatten = nn.Flatten()
        self.fc = nn.Linear(128 * 128 * 3, 1)

    def forward(self, x):
        x = self.flatten(x)
        return torch.sigmoid(self.fc(x))


# Create model object
model = SimpleCNN()

# Create model folder if not exists
os.makedirs("model", exist_ok=True)

# Save model weights
torch.save(model.state_dict(), "model/model.pth")

print("model.pth created successfully!")
