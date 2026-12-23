from pathlib import Path

# Project root
ROOT_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Results
RESULTS_DIR = ROOT_DIR / "results"
FIGURES_DIR = RESULTS_DIR / "figures"
METRICS_DIR = RESULTS_DIR / "metrics"
MODELS_DIR = RESULTS_DIR / "models"

# Dataset files
CSV_FILES = list(RAW_DATA_DIR.glob("*.csv"))

# Project settings
RANDOM_STATE = 42
TEST_SIZE = 0.20
TRAIN_SAMPLES = 219523
PCA_COMPONENTS = 11