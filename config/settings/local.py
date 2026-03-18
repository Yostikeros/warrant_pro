from .base import *  # noqa: F403,F401


DEBUG = env_bool("DJANGO_DEBUG", True)  # type: ignore[name-defined]
SECRET_KEY = env("DJANGO_SECRET_KEY", "django-insecure-local-dev-only")  # type: ignore[name-defined]
ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost")  # type: ignore[name-defined]

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

INTERNAL_IPS = [
    "127.0.0.1",
]
