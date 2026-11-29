import os

basedir = os.path.abspath(os.path.dirname(__file__))


def load_mail_env():
    env_file = os.path.join(basedir, "mail.env")
    if not os.path.isfile(env_file):
        return
    with open(env_file, "r", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


load_mail_env()


class Config:
    APP_NAME = os.environ.get("APP_NAME", "RepairDesk")  # nombre comercial pendiente de definir
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-cambiar-en-produccion")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///" + os.path.join(basedir, "instance", "repair.db")
    )
    UPLOAD_FOLDER = os.path.join(basedir, "instance", "uploads")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB por archivo
    ALLOWED_EXT = {"png", "jpg", "jpeg", "webp"}
    BASE_URL = os.environ.get("BASE_URL", "http://localhost:5000")
    # Correo electrónico automático mediante SMTP.
    MAIL_ENABLED = os.environ.get("MAIL_ENABLED", "0") == "1"
    MAIL_HOST = os.environ.get("MAIL_HOST", "")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME", "")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "")
    MAIL_FROM = os.environ.get("MAIL_FROM", "")
    MAIL_USE_TLS = os.environ.get("MAIL_USE_TLS", "1") == "1"
    MAIL_USE_SSL = os.environ.get("MAIL_USE_SSL", "0") == "1"
    MAIL_TIMEOUT = int(os.environ.get("MAIL_TIMEOUT", "20"))
    # En desarrollo el código de verificación del portal puede mostrarse en pantalla.
    DEV_SHOW_OTP = os.environ.get("DEV_SHOW_OTP", "1") == "1"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "0") == "1"  # poner 1 con HTTPS
