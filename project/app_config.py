import os
from pydantic_settings import BaseSettings
from flask.cli import load_dotenv

load_dotenv()


class MailConfig:
    MAIL_SERVER = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.getenv('MAIL_PORT', 587))
    MAIL_USE_TLS = os.getenv('MAIL_USE_TLS', True)
    MAIL_USERNAME = os.getenv('MAIL_USERNAME', 'your@email.com')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD', 'your-password')
    MAIL_DEFAULT_SENDER = os.getenv('MAIL_DEFAULT_SENDER', 'noreply@example.com')
    MAIL_TOKEN_EXPIRE_HOURS = 24


class Settings(BaseSettings):
    USER: str
    PASSWORD: str
    HOST_NAME: str
    DB_NAME: str

    class Config:
        env_file = "../.env"
        env_file_encoding = "utf-8"
        case_sensitive = True


settings = Settings()
