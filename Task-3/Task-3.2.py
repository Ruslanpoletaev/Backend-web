

from pathlib import Path

from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, String, Integer, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    sessionmaker
)
import uvicorn


# ==========================================
# Подключение к существующей базе данных
# ==========================================

DATABASE_PATH = Path(__file__).resolve().parent / "salon.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    echo=True
)


# ==========================================
# Модель Master из задания 3.1
# ==========================================

class Base(DeclarativeBase):
    pass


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


# Создание таблицы, если она еще не существует
Base.metadata.create_all(bind=engine)


# ==========================================
# Создание сессий
# ==========================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


app = FastAPI()


# ==========================================
# Добавление тестовых мастеров
# Только если таблица пустая
# ==========================================

with SessionLocal() as session:
    existing_masters = session.scalars(
        select(Master)
    ).first()

    if existing_masters is None:
        session.add_all([
            Master(
                name="Анна",
                specialization="Парикмахер"
            ),
            Master(
                name="Мария",
                specialization="Визажист"
            )
        ])

        session.commit()


# ==========================================
# Задание 3.2.1 и 3.2.2
# GET /masters
# GET /masters?specialization=Парикмахер
# ==========================================

@app.get("/masters")
def get_masters(specialization: str | None = None):

    with SessionLocal() as session:

        query = select(Master)

        if specialization is not None:
            query = query.where(
                Master.specialization == specialization
            )

        masters = session.scalars(query).all()

        return [
            {
                "id": master.id,
                "name": master.name,
                "specialization": master.specialization
            }
            for master in masters
        ]


# ==========================================
# Задание 3.2.3
# GET /masters/{master_id}
# ==========================================

@app.get("/masters/{master_id}")
def get_master(master_id: int):

    with SessionLocal() as session:

        master = session.get(Master, master_id)

        if master is None:
            raise HTTPException(
                status_code=404,
                detail="Master not found"
            )

        return {
            "id": master.id,
            "name": master.name,
            "specialization": master.specialization
        }


# ==========================================
# Запуск сервера
# ==========================================

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )
