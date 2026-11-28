

from pydantic import BaseModel, ConfigDict, Field


class ServiceCreate(BaseModel):
    # Убираем пробелы в начале и конце строк
    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    # Идентификатор категории
    categoryId: int

    # Название услуги: от 1 до 100 символов
    title: str = Field(
        min_length=1,
        max_length=100
    )

    # Описание услуги: от 1 до 100 символов
    desc: str = Field(
        min_length=1,
        max_length=100
    )

    # Продолжительность: от 30 до 180 минут
    duration: int = Field(
        ge=30,
        le=180
    )

    # Стоимость должна быть больше нуля
    price: float = Field(
        gt=0
    )


if __name__ == "__main__":
    service = ServiceCreate(
        categoryId=1,
        title="Женская стрижка",
        desc="Стрижка и укладка волос",
        duration=60,
        price=1500
    )

    print("Модель услуги успешно создана:")
    print(service.model_dump())
