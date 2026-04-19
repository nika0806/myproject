import threading

time_up = False

def timeout():
    global time_up
    time_up = True
    print("\n Час вийшов!")


def ask_question(question, options, correct, time_limit):
    global time_up
    time_up = False

    print("\n" + question)
    for key, value in options.items():
        print(f"{key}) {value}")

    # запускаємо таймер (5 секунд)
    timer = threading.Timer(5, timeout)
    timer.start()

    answer = input("Твоя відповідь: ").upper()

    timer.cancel()

    if time_up:
        print(f"Неправильно! Правильна відповідь: {correct}")
        return 0

    if answer == correct:
        print("Правильно!")
        return 1
    else:
        print(f"Неправильно! Правильна відповідь: {correct}")
        return 0


print("Викторина з таймером")
print("У тебе є 5 секунд на кожне питання!")

print("\nВыбери рівень:")
print("1 - Легкий")
print("2 - Складний")

level = input("Твій вибір: ")

score = 0
1
#  Легкий рівень
if level == "1":
    print("\n Легкий рівень")

    score += ask_question("Столия України?",
                          {"А": "Львів", "B": "Київ", "C": "Одесса"},
                          "В", 30)

    score += ask_question("Скільки матереків на землі?",
                          {"A": "8", "B": "5", "C": "6"},
                          "С", 30)

    score += ask_question("Cкільки океанів на землі",
                          {"A": "4", "В": "5", "C": "7"},
                          "В", 30)

    score += ask_question("На якому материку знаходиться Україна?",
                          {"A": "Ффріка", "В": "Євразія", "C": "Антарктида"},
                          "В", 30)

    score += ask_question("Який найбільший материк?",
                          {"A": "Афріка", "B": "Євразія", "C": "Південна америка"},
                          "В", 30)

    score += ask_question("Столиця США?",
                          {"A": "Нью-Йорк", "B": "Лос-Анджеліс", "C": "Вашингтон"},
                          "С", 30)


# Складний рівень
elif level == "2":
    print("\n Складний рівень")

    score += ask_question("Найбільша пустиня світу?",
                          {"A": "Антарктида", "B": "Сахара", "C": "Гобі"},
                          "А", 25)

    score += ask_question("Найдовша річка світу",
                          {"A": "Амазонка", "B": "Ніл", "C": "Місісіпі"},
                          "В", 25)

    score += ask_question("Столиця Австралії?",
                          {"A": "Сідней", "B": "Мальбурн", "C": "Канберра"},
                          "С", 25)

    score += ask_question("Найбільше озеро у світі?",
                          {"A": "Каспійське море", "B": "Байкал", "C": "Синєвір"},
                          "А", 25)

    score += ask_question("Яка країна повністю оточена ішною країною?",
                          {"A": "Непал", "B": "Монголія", "C": "Лесото"},
                          "С", 25)

    score += ask_question("Який океан найбільщий в світі по площі?",
                          {"A": "Атлантичний", "B": "Індійський", "C": "Тихий"},
                          "С", 25)

else:
    print("Невірний рівень")
    exit()


print("\n Гра закінченна!")
print("Твій результат:", score, "із 6")