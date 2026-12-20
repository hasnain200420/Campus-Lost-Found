"""Central configuration. Values can be overridden with environment variables (.env file)."""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _float(name, default):
    try:
        return float(os.getenv(name, default))
    except ValueError:
        return float(default)


def _int(name, default):
    try:
        return int(os.getenv(name, default))
    except ValueError:
        return int(default)


def _bool(name, default=False):
    return os.getenv(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


class Config:
    # --- Flask / database ---
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", f"sqlite:///{(BASE_DIR / 'campus_lost_found.db').as_posix()}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # --- Uploads ---
    UPLOAD_FOLDER = str(BASE_DIR / "uploads")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

    # --- Pages ---
    ITEMS_PER_PAGE = 9

    # --- Accounts ---
    ALLOWED_EMAIL_DOMAIN = os.getenv("ALLOWED_EMAIL_DOMAIN", "").strip().lower()
    ADMIN_NAME = os.getenv("ADMIN_NAME", "Portal Admin")
    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "").strip().lower()
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")

    # --- Machine learning: category classifier ---
    CATEGORY_MODEL_PATH = str(BASE_DIR / "trained_models" / "category_model.joblib")
    CATEGORY_MIN_CONFIDENCE = _float("CATEGORY_MIN_CONFIDENCE", 0.50)  # below this, auto-category becomes "Other"

    # --- Machine learning: matching engine (heuristic ranking, NOT probabilities) ---
    MATCH_WEIGHT_TEXT = _float("MATCH_WEIGHT_TEXT", 0.50)
    MATCH_WEIGHT_CATEGORY = _float("MATCH_WEIGHT_CATEGORY", 0.20)
    MATCH_WEIGHT_LOCATION = _float("MATCH_WEIGHT_LOCATION", 0.15)
    MATCH_WEIGHT_DATE = _float("MATCH_WEIGHT_DATE", 0.15)
    MATCH_THRESHOLD = _float("MATCH_THRESHOLD", 0.40)           # minimum combined score to suggest
    MATCH_MIN_TEXT_SIMILARITY = _float("MATCH_MIN_TEXT_SIMILARITY", 0.10)  # text must overlap at least a bit
    MATCH_DATE_WINDOW_DAYS = _int("MATCH_DATE_WINDOW_DAYS", 14)  # beyond this, date score is 0
    MATCH_TOP_N = _int("MATCH_TOP_N", 5)                         # max suggestions saved per item
    ALLOW_SELF_MATCH = _bool("ALLOW_SELF_MATCH", False)          # match a user's own lost/found reports?

    # --- Optional image similarity ---
    ENABLE_IMAGE_MATCHING = _bool("ENABLE_IMAGE_MATCHING", False)
    IMAGE_SIMILARITY_THRESHOLD = _float("IMAGE_SIMILARITY_THRESHOLD", 0.70)
    IMAGE_SIMILAR_TOP_N = _int("IMAGE_SIMILAR_TOP_N", 4)


DEFAULT_CATEGORIES = [
    ("Electronics", "Phones, laptops, chargers, earbuds, calculators, USB drives"),
    ("Bags", "Backpacks, handbags, laptop bags, pouches"),
    ("Books", "Textbooks, notebooks, diaries, stationery"),
    ("Documents", "ID cards, certificates, papers, licences, fee slips"),
    ("Clothing", "Jackets, hoodies, scarves, shoes, caps"),
    ("Accessories", "Wallets, keys, watches, glasses, jewellery, water bottles"),
    ("Other", "Anything that does not fit the categories above"),
]
