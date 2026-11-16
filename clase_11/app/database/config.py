from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.pool import StaticPool

DATABASE_URL = "sqlite+pysqlite:///:memory:"

# StaticPool mantiene una sola conexión para que todas las sesiones
# trabajen sobre la misma base de datos en memoria.
engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


class Base(DeclarativeBase):
    pass


SessionLocal = sessionmaker(bind=engine)
