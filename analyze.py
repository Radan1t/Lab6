import csv
from datetime import datetime
import matplotlib.pyplot as plt
from collections import Counter

CSV_FILE = "employees.csv"

age_categories = {
    "0-18": (0, 18),
    "19-30": (19, 30),
    "31-45": (31, 45),
    "46-60": (46, 60),
    "61+": (61, 150)
}

def get_age(birthdate_str):
    dob = datetime.strptime(birthdate_str, "%d.%m.%Y")
    today = datetime.today()
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

# Дані
data = []
try:
    with open(CSV_FILE, encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=";")
        data = list(reader)
        print("Файл знайдено і успішно відкрито!")
except FileNotFoundError:
    print("Помилка: CSV файл не знайдено!")
    exit()
except Exception as e:
    print("Помилка відкриття файлу:", e)
    exit()

gender_counts = Counter(emp["Стать"] for emp in data)
print("\nКількість співробітників за статтю:")
for gender, count in gender_counts.items():
    print(f"{gender}: {count}")

plt.figure()
plt.bar(gender_counts.keys(), gender_counts.values())
plt.title("Розподіл за статтю")
plt.xlabel("Стать")
plt.ylabel("Кількість")
plt.show()

age_category_counts = {cat: 0 for cat in age_categories}

for emp in data:
    age = get_age(emp["Дата народження"])
    for cat, (start, end) in age_categories.items():
        if start <= age <= end:
            age_category_counts[cat] += 1
            break

print("\n Кількість співробітників за віковими категоріями:")
for cat, count in age_category_counts.items():
    print(f"{cat}: {count}")

plt.figure()
plt.bar(age_category_counts.keys(), age_category_counts.values())
plt.title("Розподіл за віковими категоріями")
plt.xlabel("Категорія віку")
plt.ylabel("Кількість")
plt.show()

gender_age_counts = {
    cat: {"Чоловіча": 0, "Жіноча": 0} for cat in age_categories
}

for emp in data:
    gender = emp["Стать"]
    age = get_age(emp["Дата народження"])
    for cat, (start, end) in age_categories.items():
        if start <= age <= end:
            gender_age_counts[cat][gender] += 1
            break

print("\n Статево-віковий розподіл:")
for cat, stats in gender_age_counts.items():
    print(f"{cat} -> Чоловіча: {stats['Чоловіча']}, Жіноча: {stats['Жіноча']}")

for cat, stats in gender_age_counts.items():
    plt.figure()
    plt.bar(stats.keys(), stats.values())
    plt.title(f"Стать у віковій категорії {cat}")
    plt.xlabel("Стать")
    plt.ylabel("Кількість")
    plt.show()
