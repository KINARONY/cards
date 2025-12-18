import json
import os
import time
import random

# регистрация и вход 
if not os.path.exists("users.json"):
    with open("users.json", "w") as f:
        json.dump({}, f)

with open("users.json", "r") as f:
    users = json.load(f)

choice = input("Вы хотите войти [1] или зарегистрироваться [2]? ")

username = ""
if choice == "1":
    username = input("Введите имя пользователя: ")
    password = input("Введите пароль: ")
    if username in users and users[username] == password:
        print("Вход успешный!")
    else:
        print(" Неверный логин или пароль.")
        exit()
elif choice == "2":
    username = input("Придумайте логин: ")
    password = input("Придумайте пароль (мин. 5 символов): ")
    if username in users:
        print(" Такой пользователь уже существует.")
        exit()
    if len(password) < 5 or not password.isalnum():
        print(" Пароль должен быть не короче 5 символов и содержать только латинские буквы и цифры.")
        exit()
    users[username] = password
    with open("users.json", "w") as f:
        json.dump(users, f)
    print(" Регистрация прошла успешно!")

# файлы юзера
cards_file = f"cards_{username}.json"
notes_file = f"notes_{username}.json"

for file in [cards_file, notes_file]:
    if not os.path.exists(file):
        with open(file, "w") as f:
            json.dump({}, f)

# менюшка
def main_menu():
    while True:
        print("\n Главное меню:")
        print("1. Учебные карточки")
        print("2. Викторина")
        print("3. Заметки")
        print("4. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            flashcards_menu()
        elif choice == "2":
            quiz_mode()
        elif choice == "3":
            notes_menu()
        elif choice == "4":
            print("До свидания!")
            break
        else:
            print("Неверный выбор.")

# карточки
def flashcards_menu():
    while True:
        print("\n Карточки:")
        print("1. Просмотреть")
        print("2. Добавить")
        print("3. Удалить")
        print("4. Назад")
        choice = input("Выберите действие: ")

        with open(cards_file, "r") as f:
            cards = json.load(f)

        if choice == "1":
            if not cards:
                print("Нет карточек.")
            else:
                for q, a in cards.items():
                    print(f"- {q} → {a}")
        elif choice == "2":
            q = input("Введите вопрос: ")
            a = input("Введите ответ: ")
            cards[q] = a
            with open(cards_file, "w") as f:
                json.dump(cards, f)
            print(" Карточка добавлена.")
        elif choice == "3":
            q = input("Введите вопрос карточки для удаления: ")
            if q in cards:
                del cards[q]
                with open(cards_file, "w") as f:
                    json.dump(cards, f)
                print(" Удалено.")
            else:
                print(" Карточка не найдена.")
        elif choice == "4":
            break
        else:
            print("Неверный выбор.")

# викторина
def quiz_mode():
    with open(cards_file, "r") as f:
        cards = list(json.load(f).items())

    if not cards:
        print("Нет карточек для викторины.")
        return

    random.shuffle(cards)
    correct = 0

    for q, a in cards:
        print(f"\nВопрос: {q}")
        print(" У вас 30 секунд на ответ.")
        start = time.time()
        answer = input("Ваш ответ: ")
        elapsed = time.time() - start

        if elapsed > 30:
            print(" Время вышло!")
        elif answer.strip().lower() == a.strip().lower():
            print(" Правильно!")
            correct += 1
        else:
            print(f" Неверно. Правильный ответ: {a}")

    print(f"\n Ваш результат: {correct}/{len(cards)} правильных ответов.")

# нотес 
def notes_menu():
    while True:
        print("\n Заметки:")
        print("1. Просмотреть")
        print("2. Добавить")
        print("3. Удалить")
        print("4. Назад")
        choice = input("Выберите действие: ")

        with open(notes_file, "r") as f:
            notes = json.load(f)

        if choice == "1":
            if not notes:
                print("Нет заметок.")
            else:
                for title, content in notes.items():
                    print(f"\n {title}:\n{content}")
        elif choice == "2":
            title = input("Заголовок заметки: ")
            content = input("Текст заметки: ")
            notes[title] = content
            with open(notes_file, "w") as f:
                json.dump(notes, f)
            print("Заметка сохранена.")
        elif choice == "3":
            title = input("Введите название заметки для удаления: ")
            if title in notes:
                del notes[title]
                with open(notes_file, "w") as f:
                    json.dump(notes, f)
                print(" Удалено.")
            else:
                print(" Заметка не найдена.")
        elif choice == "4":
            break
        else:
            print("Неверный выбор.")

# запуск
main_menu()
