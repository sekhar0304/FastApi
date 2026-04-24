from sqlalchemy import text
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import urllib

params = urllib.parse.quote_plus(
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=LAPTOP-58I9LB0M\\SQLEXPRESS;"
    "Database=Infinite;"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

engine = create_engine(DATABASE_URL)

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# try:
#     with engine.connect() as conn:
#         result = conn.execute(text("SELECT 1"))
#         print("✅ Connection successful:", result.scalar())
# except Exception as e:
#     print("❌ Connection failed:", e)
