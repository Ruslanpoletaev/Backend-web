

from fastapi import FastAPI

app = FastAPI()


categories = [
    {
        "id": 1,
        "name": "Стрижки и укладки",
        "servicesCount": 5
    },
    {
        "id": 2,
        "name": "Маникюр и педикюр",
        "servicesCount": 5
    },
    {
        "id": 3,
        "name": "Брови и ресницы",
        "servicesCount": 4
    },
    {
        "id": 4,
        "name": "Спа-процедуры",
        "servicesCount": 4
    }
]


@app.get("/categories")
def get_categories():
    return categories




if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )