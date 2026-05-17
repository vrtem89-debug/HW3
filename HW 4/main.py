users = {
    "Oleg": "18-25 years",
    "Mariya": "26-35 years",
    "Ivan": "36-45 years",
    "Anna": "46+ years"
}

name = input("Введіть ім'я користувача: ")

if name in users:
    print(f"Вікова група користувача {name}: {users[name]}")
else:
    print("Користувача не знайдено у словнику")
    