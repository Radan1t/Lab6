import csv
import random
from faker import Faker
from datetime import datetime

fake = Faker('uk_UA')

male_middle_names = [
    "Олександрович", "Іванович", "Петрович", "Сергійович", "Андрійович",
    "Володимирович", "Миколайович", "Богданович", "Романович", "Дмитрович",
    "Юрійович", "Васильович", "Тарасович", "Євгенович", "Степанович",
    "Русланович", "Ігорович", "Олегович", "Михайлович", "Григорович"
]

female_middle_names = [
    "Олександрівна", "Іванівна", "Петрівна", "Сергіївна", "Андріївна",
    "Володимирівна", "Миколаївна", "Богданівна", "Романівна", "Дмитрівна",
    "Юріївна", "Василівна", "Тарасівна", "Євгенівна", "Степанівна",
    "Русланівна", "Ігорівна", "Олегівна", "Михайлівна", "Григорівна"
]

positions = [
    "Менеджер", "Інженер", "Програміст", "Бухгалтер", "Аналітик",
    "Охоронець", "Водій", "Оператор", "Консультант", "Кур'єр"
]

def generate_employee(gender):
    if gender == "Чоловіча":
        first_name = fake.first_name_male()
        patronymic = random.choice(male_middle_names)
        last_name = fake.last_name_male()
    else:
        first_name = fake.first_name_female()
        patronymic = random.choice(female_middle_names)
        last_name = fake.last_name_female()

    dob = fake.date_between_dates(date_start=datetime(1938, 1, 1), date_end=datetime(2008, 12, 31))

    return [
        last_name, first_name, patronymic, gender, dob.strftime("%d.%m.%Y"),
        random.choice(positions),
        fake.city(),
        fake.address().replace("\n", ", "),
        fake.phone_number(),
        fake.email()
    ]

employees = []
total = 500
male_count = int(total * 0.6)
female_count = total - male_count

employees += [generate_employee("Чоловіча") for _ in range(male_count)]
employees += [generate_employee("Жіноча") for _ in range(female_count)]
random.shuffle(employees)

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow([
        "Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження",
        "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"
    ])
    writer.writerows(employees)

print("employees.csv успішно створено!")
