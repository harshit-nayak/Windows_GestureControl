import os
import torch

MODELS_DIR = "models"
ACTIVE_MODEL_FILE = "models/active_model.txt"


def list_models():
    """
    Returns list of saved model versions
    """
    if not os.path.exists(MODELS_DIR):
        return []

    return [
        f for f in os.listdir(MODELS_DIR)
        if f.endswith(".pt")
    ]


def get_active_model():
    if os.path.exists(ACTIVE_MODEL_FILE):
        with open(ACTIVE_MODEL_FILE, "r") as f:
            return f.read().strip()
    return None


def select_model(model_name: str):
    """
    Sets active model version
    """
    model_path = os.path.join(MODELS_DIR, model_name)

    if not os.path.exists(model_path):
        raise Exception("Model not found")

    with open(ACTIVE_MODEL_FILE, "w") as f:
        f.write(model_name)

    return {"status": "model_selected", "model": model_name}
