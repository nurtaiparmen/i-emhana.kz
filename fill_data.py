import os
import django
import random
from faker import Faker

# Настройка окружения
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Импорты только ПОСЛЕ django.setup()
from emhana.models import Patient, Doctor, Appointment
from django.contrib.auth.models import User

fake = Faker('ru_RU')


def generate_data(n=100):
    specialties = ['Терапевт', 'Хирург', 'Кардиолог', 'Невролог', 'Офтальмолог']

    # Получаем или создаем врачей
    doctors = list(Doctor.objects.all())
    if not doctors:
        print("Врачей нет, создаем...")
        for _ in range(5):
            u = User.objects.create_user(username=fake.user_name() + str(random.randint(1, 999)),
                                         first_name=fake.first_name(), last_name=fake.last_name())
            d = Doctor.objects.create(user=u, specialty=random.choice(specialties))
            doctors.append(d)

    print(f"Генерируем {n} записей...")
    for _ in range(n):
        p = Patient.objects.create(
            full_name=fake.name(),
            iin=str(random.randint(100000000000, 999999999999)),
            phone=fake.phone_number()[:20]
        )
        Appointment.objects.create(
            patient=p,
            doctor=random.choice(doctors),
            date_time=fake.date_time_between(start_date='-7d', end_date='+7d'),
            status=random.choice(['pending', 'completed', 'cancelled'])
        )
    print("Готово!")


if __name__ == '__main__':
    generate_data(100)