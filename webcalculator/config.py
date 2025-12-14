"""
Configuration loader for webcalculator.
Loads environment variables using python-dotenv and validates required settings.
"""
from dataclasses import dataclass
from dotenv import load_dotenv
import os
from typing import Optional

load_dotenv()  # load .env if present

@dataclass
class Config:
    SECRET_KEY: str
    FLASK_ENV: str
    LOG_LEVEL: str
    LOG_FILE: str
    DECIMAL_PRECISION: int


def load_config() -> Config:
    """Load config from environment and validate values.

    Returns:
        Config: populated configuration dataclass

    Raises:
        ValueError: if required env vars are missing or invalid
    """
    secret = os.getenv("SECRET_KEY")
    if not secret or secret == "change-me-to-a-secret":
        raise ValueError("SECRET_KEY environment variable must be set to a non-default value.")

    env = os.getenv("FLASK_ENV", "development")
    log_level = os.getenv("LOG_LEVEL", "INFO")
    log_file = os.getenv("LOG_FILE", "logs/webcalculator.log")
    precision_str = os.getenv("DECIMAL_PRECISION", "28")
    try:
        precision = int(precision_str)
    except (TypeError, ValueError) as exc:
        raise ValueError("DECIMAL_PRECISION must be an integer") from exc
    if not (1 <= precision <= 50):
        raise ValueError("DECIMAL_PRECISION must be between 1 and 50")

    return Config(
        SECRET_KEY=secret,
        FLASK_ENV=env,
        LOG_LEVEL=log_level,
        LOG_FILE=log_file,
        DECIMAL_PRECISION=precision,
    )
