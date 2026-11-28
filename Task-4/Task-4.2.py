
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import create_engine, Integer, String, Float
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

DATABASE_PATH = (
    Path(__file__).resolve().parent.parent
    / "Task-3"
    / "salon.db"
)

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    echo=True
)


# ==========================================
# Модель базы данных
# ==========================================

class Base(DeclarativeBase):
    pass


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    category_id: Mapped[int] = mapped_column(
        "categoryId",
        Integer,
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        "desc",
        String(100),
        nullable=False
    )

    duration: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    price: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )


# Создание таблицы services, если её ещё нет
Base.metadata.create_all(bind=engine)


# ==========================================
# Создание сессий
# ==========================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# ==========================================
# Существующие категории из задания 2
# ==========================================

categories = [
    {
        "id": 1,
        "name": "Стрижки и укладки"
    },
    {
        "id": 2,
        "name": "Маникюр и педикюр"
    },
    {
        "id": 3,
        "name": "Брови и ресницы"
    },
    {
        "id": 4,
        "name": "Спа-процедуры"
    }
]


# ==========================================
# Pydantic-модель ServiceCreate
# ==========================================

class ServiceCreate(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    categoryId: int

    title: str = Field(
        min_length=1,
        max_length=100
    )

    desc: str = Field(
        min_length=1,
        max_length=100
    )

    duration: int = Field(
        ge=30,
        le=180
    )

    price: float = Field(
        gt=0
    )


# ==========================================
# Модель ответа
# ==========================================

class ServiceResponse(BaseModel):

    id: int
    categoryId: int
    title: str
    desc: str
    duration: int
    price: float


app = FastAPI()


# ==========================================
# Задание 4.2
# POST /services
# Создание новой услуги
# ==========================================

@app.post(
    "/services",
    response_model=ServiceResponse,
    status_code=201
)
def create_service(service_data: ServiceCreate):

    # Проверяем существование категории
    category_exists = any(
        category["id"] == service_data.categoryId
        for category in categories
    )

    if not category_exists:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    # Создаем новую услугу
    with SessionLocal() as session:

        new_service = Service(
            category_id=service_data.categoryId,
            title=service_data.title,
            description=service_data.desc,
            duration=service_data.duration,
            price=service_data.price
        )

        session.add(new_service)
        session.commit()
        session.refresh(new_service)

        return {
            "id": new_service.id,
            "categoryId": new_service.category_id,
            "title": new_service.title,
            "desc": new_service.description,
            "duration": new_service.duration,
            "price": new_service.price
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
