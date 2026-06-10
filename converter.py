import json
import os

FILE_NAME = "students.json"


# ===== ФАЙЛДАН ОҚУ =====
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


# ===== ФАЙЛҒА ЖАЗУ =====
def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4, ensure_ascii=False)


# ===== СТУДЕНТ ҚОСУ =====
def add_student(students):
    name = input("Аты: ").strip()
    if not name:
        print(" Аты бос болмауы керек!")
        return

    try:
        age = int(input("Жасы: "))
        if age <= 0:
            print(" Жас 0-ден үлкен болуы керек!")
            return
    except:
        print(" Жасты дұрыс енгізіңіз!")
        return

    try:
        grade = float(input("Бағасы: "))
        if grade < 0 or grade > 100:
            print(" Баға 0-100 аралығында болуы керек!")
            return
    except:
        print(" Бағаны дұрыс енгізіңіз!")
        return

    student = {
        "name": name,
        "age": age,
        "grade": grade
    }

    students.append(student)
    save_students(students)

    print(" Студент сәтті қосылды!\n")


# ===== ТІЗІМ КӨРУ =====
def show_students(students):
    if not students:
        print("❗ Студенттер жоқ\n")
        return

    print("\n===== Студенттер тізімі =====")
    for i, s in enumerate(students, 1):
        print(f"{i}. {s['name']} | Жасы: {s['age']} | Бағасы: {s['grade']}")
    print()


# ===== СТАТИСТИКА =====
def show_statistics(students):
    if not students:
        print("❗ Мәлімет жоқ\n")
        return

    total = len(students)
    avg = sum(s["grade"] for s in students) / total
    best = max(students, key=lambda x: x["grade"])

    print("\n===== Статистика =====")
    print(f"Студенттер саны: {total}")
    print(f"Орташа баға: {avg:.2f}")
    print("Ең жоғары баға:")
    print(f"{best['name']} - {best['grade']}\n")


# ===== НЕГІЗГІ МЕНЮ =====
def main():
    students = load_students()

    while True:
        print("===== Студенттер базасы =====")
        print("1. Студент қосу")
        print("2. Студенттер тізімін көру")
        print("3. Статистика")
        print("0. Шығу")

        choice = input("Таңдау: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            show_statistics(students)
        elif choice == "0":
            print(" Бағдарлама жабылды")
            break
        else:
            print(" Қате таңдау!\n")


# ===== БАҒДАРЛАМАНЫ ІСКЕ ҚОСУ =====
if __name__ == "__main__":
    main()