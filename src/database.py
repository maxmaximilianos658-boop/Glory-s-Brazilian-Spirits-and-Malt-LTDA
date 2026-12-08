import os
from pathlib import Path
from dotenv import load_dotenv
import pyodbc

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_connection():
    server = os.getenv("SQL_SERVER", ".")
    database = os.getenv("SQL_DATABASE", "MASTER")
    driver = os.getenv("SQL_DRIVER", "ODBC Driver 17 for SQL Server")

    conn_str = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    return pyodbc.connect(conn_str)


def run_query_file(sql_filename: str = "tudo.sql"):
    sql_path = BASE_DIR / "sql" / sql_filename
    query = sql_path.read_text(encoding="utf-8")

    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()


if __name__ == "__main__":
    for linha in run_query_file("tudo.sql"):
        print(linha)