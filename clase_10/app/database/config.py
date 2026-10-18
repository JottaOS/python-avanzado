import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "Falta la variable de entorno DATABASE_URL, "
        "por ejemplo: mysol+pymysql://root:admin@localhost:3306/clase_10"
    )

engine = create_engine(DATABASE_URL, echo=False)


class Base(DeclarativeBase):
    pass


SessionLocal = sessionmaker(bind=engine)
