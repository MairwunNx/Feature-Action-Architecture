from shared.infra.config import load_config
from shared.infra.db import database

SECRET_KEY = "faa-example"
DEBUG = False
ALLOWED_HOSTS = ["*"]
ROOT_URLCONF = "app.urls"
INSTALLED_APPS = ["entities.link"]
MIDDLEWARE = ["app.errors.ErrorMiddleware"]
DATABASES = {"default": database(load_config())}
USE_TZ = True
