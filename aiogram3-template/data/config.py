import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

ADMINS_RAW = os.getenv("ADMINS", "")
ADMINS = list(map(int, ADMINS_RAW.split(","))) if ADMINS_RAW else []

DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "password")
DB_NAME = os.getenv("DB_NAME", "aiogram_db")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")

DEBUG = os.getenv("DEBUG", "True") == "True"