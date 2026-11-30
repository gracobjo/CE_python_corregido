import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

load_dotenv(Path(__file__).resolve().parent / ".env")

url_conexion = URL.create(
    drivername="mysql+mysqlconnector",
    username=os.getenv("BIBLIOTECA_DB_USER"),
    password=os.getenv("BIBLIOTECA_DB_PASSWORD") or "",
    host=os.getenv("BIBLIOTECA_DB_HOST", "localhost"),
    port=int(os.getenv("BIBLIOTECA_DB_PORT", 3306)),
    database=os.getenv("BIBLIOTECA_DB_NAME", "biblioteca"),
    query={"charset": "utf8mb4"},
)

engine = create_engine(url_conexion, echo=False, pool_recycle=3600, pool_pre_ping=True)