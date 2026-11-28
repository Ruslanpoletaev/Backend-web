
from datetime import datetime


appointments = []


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


class Appointment:
    def __init__(
        self,
        appointment_id: int,
        client_name: str,
        master_id: int,
        service_id: int,
        time: str
    ):
        self.id = appointment_id
        self.client_name = client_name
        self.master_id = master_id
        self.service_id = service_id
        self.time = time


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

    # Проверяем формат времени
    try:
        appointment_time = datetime.strptime(time, "%H:%M").time()

        if appointment_time.strftime("%H:%M") != time:
            return None

    except ValueError:
        return None

    # Рабочее время салона
    work_start = datetime.strptime("08:00", "%H:%M").time()
    work_end = datetime.strptime("20:00", "%H:%M").time()

    # Проверяем, входит ли время записи в рабочий график
    if not (work_start <= appointment_time <= work_end):
        return None

    # Создаем запись
    appointment = Appointment(
        len(appointments) + 1,
        client_name,
        master.master_id,
        service.service_id,
        time
    )

    appointments.append(appointment)

    return appointment


# Проверка 1. Создание двух корректных записей

first_appointment = create_appointment(
    "Иванова А.А.", 1, 1, "10:00"
)

second_appointment = create_appointment(
    "Петрова А.А.", 1, 1, "11:00"
)

print("Список записей:")

for appointment in appointments:
    print(appointment.client_name, appointment.time)


# Проверка 2. Создание записи в нерабочее время

appointments.clear()

no_correct_appointment = create_appointment(
    "Сидорова А.А.", 1, 1, "00:00"
)

print(len(appointments))
