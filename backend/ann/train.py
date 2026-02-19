import os
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATASET_PATH = os.path.join(BASE_DIR, "dataset")

MODEL_PATH = "models/gesture_model.pt"
LABEL_PATH = "models/label_classes.npy"

class GestureANN(nn.Module):
    def __init__(self, input_size=63, num_classes=2):
        super(GestureANN, self).__init__()
        self.fc1 = nn.Linear(input_size, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, num_classes)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x)
        return x


def load_dataset():
    X = []
    y = []

    labels = sorted(os.listdir(DATASET_PATH))
    label_map = {label: idx for idx, label in enumerate(labels)}

    for label in labels:
        folder = os.path.join(DATASET_PATH, label)
        for file in os.listdir(folder):
            data = np.load(os.path.join(folder, file))
            X.append(data)
            y.append(label_map[label])

    return np.array(X), np.array(y), labels


def train_model():
    print("🚀 Training started...")

    X, y, labels = load_dataset()

    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    X_train = torch.tensor(X_train, dtype=torch.float32)
    y_train = torch.tensor(y_train, dtype=torch.long)

    X_val = torch.tensor(X_val, dtype=torch.float32)
    y_val = torch.tensor(y_val, dtype=torch.long)

    model = GestureANN(input_size=63, num_classes=len(labels))

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    for epoch in range(30):
        model.train()
        outputs = model(X_train)
        loss = criterion(outputs, y_train)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        print(f"Epoch {epoch+1}/30 - Loss: {loss.item():.4f}")

    os.makedirs("models", exist_ok=True)
    torch.save(model.state_dict(), MODEL_PATH)
    np.save(LABEL_PATH, labels)

    print("✅ Training complete!")
