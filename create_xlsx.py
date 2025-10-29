import csv
from datetime import datetime
from openpyxl import Workbook

CSV_FILE = "employees.csv"
XLSX_FILE = "employees.xlsx"

def calculate_age(birthdate_str):
    try:
        birthdate = datetime.strptime(birthdate_str, "%d.%m.%Y")  
        today = datetime.today()
        age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
        return age
    except:
        return None

def get_category(age):
    if age is None:
        return None
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 46 <= age <= 70:
        return "45-70"
    else:
        return "older_70"

try:
    with open(CSV_FILE, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=';')
        headers = next(reader)  
        data = list(reader)

except Exception:
    print("Помилка читання CSV файлу!")
    exit()

try:
    wb = Workbook()

    sheets = {
        "all": wb.active,
        "younger_18": wb.create_sheet("younger_18"),
        "18-45": wb.create_sheet("18-45"),
        "45-70": wb.create_sheet("45-70"),
        "older_70": wb.create_sheet("older_70"),
    }
    sheets["all"].title = "all"

    columns = ["№", "Прізвище", "Ім’я", "По батькові", "Дата народження", "Вік"]

    for sheet in sheets.values():
        sheet.append(columns)

    for index, row in enumerate(data, start=1):
        lastname, firstname, patronymic, gender, birthdate, *_ = row
        age = calculate_age(birthdate)
        category = get_category(age)

        excel_row = [index, lastname, firstname, patronymic, birthdate, age]

        sheets["all"].append(excel_row)
        if category:
            sheets[category].append(excel_row)

    wb.save(XLSX_FILE)
    print("Ok")

except Exception as e:
    print("Помилка створення XLSX:", e)
