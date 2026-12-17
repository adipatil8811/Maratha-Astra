import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


def _load_dotenv(path: str) -> None:
    if not os.path.isfile(path):
        return
    with open(path, "r", encoding="utf-8") as fh:
        for raw_line in fh:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key:
                os.environ.setdefault(key, val)


_load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:
    SECRET_KEY = os.environ.get("MARATHA_SECRET_KEY", "maratha-astra-museum-dev-key-change-in-prod")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'maratha_astra.db')}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 64 * 1024 * 1024  # 64 MB for local GLB/GLTF models & high-res photos

    UPLOAD_ROOT = os.path.join(BASE_DIR, "static", "uploads")
    MODEL_UPLOAD_FOLDER = os.path.join(UPLOAD_ROOT, "models")
    PHOTO_UPLOAD_FOLDER = os.path.join(UPLOAD_ROOT, "photos")
    HERITAGE_UPLOAD_FOLDER = os.path.join(UPLOAD_ROOT, "heritage")

    ALLOWED_MODEL_EXTENSIONS = {"glb", "gltf"}
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

    DEFAULT_ADMIN_USERNAME = os.environ.get("MARATHA_ADMIN_USER", "admin")
    DEFAULT_ADMIN_PASSWORD = os.environ.get("MARATHA_ADMIN_PASSWORD", "8811")

    CARTO_API_KEY = os.environ.get("CARTO_API_KEY", "")
