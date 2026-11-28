
appointments = []


class Master:
    def __init__(self, master_id):
        self.master_id = master_id


class Service:
    def __init__(self, service_id):
        self.service_id = service_id


masters = {
    1: Master(1)
}

services = {
    1: Service(1)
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

    if not client_name or not master_id or not service_id or not time:
        return None

    master = get_master(master_id)
    service = get_service(service_id)

    if master is None or service is None:
        return None

    appointment = Appointment(
        len(appointments) + 1,
        client_name,
        master.master_id,
        service.service_id,
        time
    )

    appointments.append(appointment)

    return appointment


# Проверка создания двух записей
first_appointment = create_appointment(
    "Иванова А.А.", 1, 1, "10:00"
)

second_appointment = create_appointment(
    "Петрова А.А.", 1, 1, "11:00"
)

print("Список записей:")

for appointment in appointments:
    print(appointment.client_name, appointment.time)


# Проверка незаполненного поля
no_correct_appointment = create_appointment(
    "", 1, 1, "12:00"
)

print("Количество записей:", len(appointments))
