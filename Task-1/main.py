
from datetime import datetime
from appointment import Appointment


appointments = []


# Пример данных мастеров и услуг
class Master:
    def __init__(self, master_id):
        self.master_id = master_id


class Service:
    def __init__(self, service_id):
        self.service_id = service_id


masters = {
    1: Master(1),
    2: Master(2)
}

services = {
    1: Service(1),
    2: Service(2)
}


def get_master(master_id: int):
    return masters.get(master_id)


def get_service(service_id: int):
    return services.get(service_id)


def create_appointment(
    client_name: str,
    master_id: int,
    service_id: int,
    time: str
) -> Appointment | None:

    # Проверяем заполнение всех полей
    if not client_name or not master_id or not service_id or not time:
        return None

    # Проверяем существование мастера и услуги
    master = get_master(master_id)
    service = get_service(service_id)

    if master is None or service is None:
        return None

    # Проверяем правильность формата времени
    try:
        appointment_time = datetime.strptime(time, "%H:%M").time()

        if appointment_time.strftime("%H:%M") != time:
            return None

    except ValueError:
        return None

    # Проверяем рабочее время салона: с 08:00 до 20:00
    work_start = datetime.strptime("08:00", "%H:%M").time()
    work_end = datetime.strptime("20:00", "%H:%M").time()

    if not (work_start <= appointment_time <= work_end):
        return None

    # Создаем объект записи
    appointment = Appointment(
        len(appointments) + 1,
        client_name,
        master.master_id,
        service.service_id,
        time
    )

    appointments.append(appointment)

    return appointment


# Проверка работы программы
appointment = create_appointment(
    "Иванова А.А.",
    1,
    1,
    "10:00"
)

print("Список записей:")

for appointment in appointments:
    print(appointment.client_name, appointment.time)


# Проверяем попытку записи в нерабочее время
appointments.clear()

incorrect_appointment = create_appointment(
    "Петрова А.А.",
    1,
    1,
    "00:00"
)

print("Количество записей:", len(appointments))
