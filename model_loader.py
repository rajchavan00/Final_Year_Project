# utils/model_loader.py
import os
import pickle
import config

_model = None

def load_model():
    """
    Load and cache the ML model. Returns single model object.
    """
    global _model
    if _model is not None:
        return _model

    model_path = os.path.join(os.path.dirname(__file__), "..", config.MODEL_PATH)
    model_path = os.path.normpath(model_path)

    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found at: {model_path}")

    with open(model_path, "rb") as f:
        _model = pickle.load(f)

    print("✅ ML model loaded from:", model_path)
    return _model
