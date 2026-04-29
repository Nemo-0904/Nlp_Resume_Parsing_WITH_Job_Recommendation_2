"""
Configuration file for Resume Parser + Job Recommendation System
"""

import os

# File paths
DATA_DIR = "data"
OUTPUT_DIR = "output"
MODELS_DIR = "models"
UTILS_DIR = "utils"

# Job dataset path
JOBS_CSV_PATH = os.path.join(DATA_DIR, "indeed_data.csv")
SAMPLE_RESUMES_PATH = os.path.join(DATA_DIR, "sample_resumes")

# Output paths
EXTRACTED_DATA_PATH = os.path.join(OUTPUT_DIR, "extracted_data")
TFIDF_MODEL_PATH = os.path.join(MODELS_DIR, "tfidf_model.pkl")

# Skill keywords file
SKILL_KEYWORDS_PATH = os.path.join(UTILS_DIR, "skill_keywords.txt")

# TF-IDF Parameters
TFIDF_MAX_FEATURES = 1000
TFIDF_MIN_DF = 1
TFIDF_MAX_DF = 0.95

# Recommendation settings
TOP_N_RECOMMENDATIONS = 5
SIMILARITY_THRESHOLD = 0.0  # Return all jobs (0.0) or filter by threshold

# Create directories if they don't exist
os.makedirs(EXTRACTED_DATA_PATH, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
