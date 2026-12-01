import os
import shutil
import tempfile

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
IS_VERCEL = bool(os.environ.get('VERCEL') or os.environ.get('VERCEL_ENV'))
TEMP_DIR = tempfile.gettempdir()


def _copy_to_temp(src_path, filename):
    os.makedirs(TEMP_DIR, exist_ok=True)
    dst_path = os.path.join(TEMP_DIR, filename)
    if not os.path.exists(dst_path) and os.path.exists(src_path):
        shutil.copy2(src_path, dst_path)
    return dst_path


def _get_database_uri():
    db_url = os.environ.get('DATABASE_URL', '').strip()
    if db_url:
        if db_url.startswith('postgres://'):
            db_url = db_url.replace('postgres://', 'postgresql://', 1)
        return db_url

    src_db = os.path.join(BASE_DIR, 'data', 'dropout_system.db')
    if IS_VERCEL:
        return f"sqlite:///{_copy_to_temp(src_db, 'dropout_system.db')}"

    return f"sqlite:///{src_db}"


def _get_model_path():
    src_model = os.path.join(BASE_DIR, 'models', 'dropout_models.pkl')
    if IS_VERCEL:
        return _copy_to_temp(src_model, 'dropout_models.pkl')
    return src_model


class Config:
    BASE_DIR = BASE_DIR
    SECRET_KEY = os.environ.get('SECRET_KEY', 'sanskriti-dropout-prediction-secret-key-2026')
    SQLALCHEMY_DATABASE_URI = _get_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(TEMP_DIR, 'uploads') if IS_VERCEL else os.path.join(BASE_DIR, 'data', 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload
    MODEL_PATH = _get_model_path()
