from .base import *  # noqa: F403

DEBUG = True
SECRET_KEY = os.getenv("SECRET_KEY", "unsafe-local-development-key")  # noqa: F405
DATABASES["default"]["HOST"] = os.getenv("POSTGRES_HOST", "localhost")  # noqa: F405
DATABASES["default"]["PORT"] = int(os.getenv("POSTGRES_PORT", str(DATABASES["default"]["PORT"])))  # noqa: F405
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")  # noqa: F405
