import os
import psycopg
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

def obtener_conexion():
    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="recetas_app_db",
        user="postgres",
        password=os.environ["PGPASSWORD"],
    )
