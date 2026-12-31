"""
Configuration file for the project
"""

import os
import re
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import dotenv_values, load_dotenv

ROOT = Path(__file__).resolve().parent.parent

SERVER_DIR = ROOT / "backend"
load_dotenv(SERVER_DIR / ".env", interpolate=False)
load_dotenv(ROOT / ".env", interpolate=False)  # Older local installations
load_dotenv(SERVER_DIR / ".env.example", interpolate=False)


def positive_int(value, name):
    number = int(value)
    if number <= 0:
        raise ValueError(f"{name} must be positive")
    return number


def browser_settings():
    # Only this explicit list can reach the browser. Disable dotenv expansion
    # so public values cannot interpolate private process variables.
    directory = ROOT / "frontend"
    values = {**dotenv_values(directory / ".env.example", interpolate=False),
              **dotenv_values(directory / ".env", interpolate=False)}

    def public(name):
        return os.environ.get(name, values.get(name) or "").strip()

    prefix = public("PUBLIC_API_PREFIX").rstrip("/")
    if prefix and not re.fullmatch(r"(/[A-Za-z0-9_-]+)+", prefix):
        raise ValueError("PUBLIC_API_PREFIX must be a same-origin path")
    react = public("PUBLIC_REACT_URL")
    if react and (urlsplit(react).scheme not in ("http", "https") or not urlsplit(react).hostname):
        raise ValueError("PUBLIC_REACT_URL must be an HTTP(S) URL")
    result = {"API_PREFIX": prefix, "REACT_URL": react}
    for key in ("DASHBOARD_REFRESH_MS", "UPLOAD_POLL_MS", "STATUS_POLL_MS", "STATUS_RETRIES"):
        result[key] = positive_int(public("PUBLIC_" + key), key)
    return result


SESSION_TTL = positive_int(os.environ["SESSION_TTL_SECONDS"], "SESSION_TTL_SECONDS")
AI_TIMEOUT = positive_int(os.environ["AI_TIMEOUT_SECONDS"], "AI_TIMEOUT_SECONDS")

# Data paths
RAW_DATA_PATH = str(ROOT / "data/raw")
PROCESSED_DATA_PATH = str(ROOT / "data/processed")
GRAPH_DATA_PATH = str(ROOT / "data/processed/graphs")
MODELS_PATH = str(ROOT / "models")

# Data generation
SAMPLE_DATA_CONFIG = {
    "num_companies": int(os.environ["SAMPLE_COMPANIES"]),
    "num_invoices": int(os.environ["SAMPLE_INVOICES"]),
    "fraud_ratio": float(os.environ["SAMPLE_FRAUD_RATIO"]),
}

if (SAMPLE_DATA_CONFIG["num_companies"] < 2 or SAMPLE_DATA_CONFIG["num_invoices"] < 1
        or not 0 <= SAMPLE_DATA_CONFIG["fraud_ratio"] <= 1):
    raise ValueError("Sample data requires at least two companies, one invoice and a ratio in [0, 1]")

# Graph construction
GRAPH_CONFIG = {
    "min_company_id": 1,
    "max_company_id": 10000,
    "node_features": ["turnover", "sent_invoices", "received_invoices"],
    "edge_features": ["amount"]
}

# Model training
MODEL_CONFIG = {
    "model_type": "gcn",  # or "graphsage"
    "in_channels": 3,
    "hidden_channels": 64,
    "out_channels": 2,
    "epochs": 100,
    "learning_rate": 0.001,
    "weight_decay": 5e-4,
    "early_stopping_patience": 20,
    "train_ratio": 0.6,
    "val_ratio": 0.2,
    "test_ratio": 0.2,
    "batch_size": None,  # None for full-batch training
    "device": "auto"  # "cuda" or "cpu" or "auto"
}

# Dashboard config
DASHBOARD_CONFIG = {
    "theme": "light",
    "fraud_threshold": 0.5,
    "high_risk_threshold": 0.7,
    "medium_risk_threshold": 0.3
}

# API config
API_CONFIG = {
    "host": os.environ["NETRATAX_HOST"],
    "port": positive_int(os.environ["PORT"], "PORT"),
    "debug": False
}

# Logging
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
}
