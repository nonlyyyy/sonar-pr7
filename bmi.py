"""Калькулятор ІМТ (варіант 6). Черкасов М. Д., група З-41."""

ADULT_AGE = 18
CATEGORIES = (
    (18.5, "Недостатня вага"),
    (25, "Норма"),
    (30, "Надлишкова вага"),
    (35, "Ожиріння I ступеня"),
    (40, "Ожиріння II ступеня"),
)
HIGHEST_CATEGORY = "Ожиріння III ступеня"


def calculate_bmi(weight, height):
    if height <= 0:
        raise ValueError("Зріст має бути більшим за нуль")
    return weight / (height * height)


def get_category(bmi, age):
    if bmi <= 0:
        return "Помилка"
    if age < ADULT_AGE:
        return "Для дітей потрібні окремі таблиці"
    for upper_limit, name in CATEGORIES:
        if bmi < upper_limit:
            return name
    return HIGHEST_CATEGORY


def main():
    height = 1.80
    for weight in [50, 70, 85, 100, 115, 140]:
        bmi = calculate_bmi(weight, height)
        print(weight, "кг:", round(bmi, 1), get_category(bmi, 20))


if __name__ == "__main__":
    main()
