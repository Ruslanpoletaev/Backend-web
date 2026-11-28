

from pathlib import Path

from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


# Путь к базе данных SQLite
DATABASE_PATH = Path(__file__).resolve().parent / "salon.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"


# Создание подключения к базе данных
engine = create_engine(
    DATABASE_URL,
    echo=True
)


# Базовый класс для моделей
class Base(DeclarativeBase):
    pass


# Модель Master — таблица мастеров
class Master(Base):
    __tablename__ = "masters"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    specialization: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )


# Создание таблиц в базе данных
Base.metadata.create_all(bind=engine)


# Создание фабрики сессий
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


if __name__ == "__main__":
    print("База данных SQLite успешно подключена!")
    print("Таблица masters создана!")
    print(f"Путь к базе данных: {DATABASE_PATH}")
