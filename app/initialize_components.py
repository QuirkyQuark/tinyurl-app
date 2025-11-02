from components.url_shortener.url_shortener_factory import UUID, URLShortenerFactory
from dotenv import load_dotenv
import os
from database import Database

load_dotenv()

DATABASE_USER = os.getenv("DATABASE_USER")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD")
DATABASE_HOST = os.getenv("DATABASE_HOST")
DATABASE_PORT = os.getenv("DATABASE_PORT")
DATABASE_NAME = os.getenv("DATABASE_NAME")

DATABASE_URL = f"postgresql+psycopg://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"

database = Database(DATABASE_URL)
try:
    print("Creating database tables...")
    database.create_tables()
    print("Database tables created successfully!")
except Exception as e:
    print(f"Warning: could not create tables: {e}")

url_shortener = URLShortenerFactory.get_url_shortener(UUID)