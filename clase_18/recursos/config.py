from os import getenv
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).with_name("variables.env"))

class Config:
    SQLALCHEMY_DATABASE_URI = getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
