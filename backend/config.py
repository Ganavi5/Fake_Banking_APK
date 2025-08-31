"""
Configuration file for BankGuard-AI
This file centralizes all important paths and settings.
Update these values as needed.
"""

import os

# ---------------------------
# Base Project Paths
# ---------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------
# Dataset & Model Paths
# ---------------------------
DATASET_PATH = os.path.join(BASE_DIR, "data", "datasets", "good_banker_API.csv")

MODEL_PATH = os.path.join(BASE_DIR, "data", "trained_models", "rf_model.pkl")
LABEL_ENCODER_PATH = os.path.join(BASE_DIR, "data", "trained_models", "label_encoder.pkl")

# ---------------------------
# Flask App Settings
# ---------------------------
APP_NAME = "BankGuard AI"
DEBUG = True  # Turn off (False) in production

# ---------------------------
# Database Settings
# ---------------------------
# Using SQLite (local file DB). You can switch to PostgreSQL/MySQL later.
DB_PATH = os.path.join(BASE_DIR, "data", "bankguard.db")
DB_URI = f"sqlite:///{DB_PATH}"

# ---------------------------
# Analysis Settings
# ---------------------------
MAX_FEATURES = 38   # Based on Gain Ratio selection from research paper
CLASS_NAMES = ["Goodware", "Banking Trojan"]
