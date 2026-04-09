from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Tumhari working details yahan combine kar di hain
USER = "postgres"
PASS = "1234"
HOST = "localhost"
PORT = "5432"
DB_NAME = "postgres"

SQLALCHEMY_DATABASE_URL = f"postgresql://{USER}:{PASS}@{HOST}:{PORT}/{DB_NAME}"

# 2. Engine create karna (Isse DB se connection banta hai)
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Session factory (Isse hum queries chalayenge)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base class (Models banane ke liye)
Base = declarative_base()

# 5. Dependency (FastAPI endpoints mein use karne ke liye)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
