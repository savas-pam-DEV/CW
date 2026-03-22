while True:
    print("===== МЕНЮ =====")
    print("1 - Копировать файл")
    print("2 - Зашифровать файл")
    print("3 - Добавить альбом")
    print("4 - Показать все альбомы")
    print("5 - Поиск по исполнителю")
    print("6 - Удалить альбом")
    print("7 - Выход")

    choice = input("Выбор: ")

    if choice == "1":
        try:
            with open("data.txt", "r", encoding="utf-8") as file:
                text  = file.read()

            with open("backup.txt", "w", encoding="utf-8") as file:
                file.write(text)

            print("Файл скопирован!\n")
        except:
            print("Ошибка\n")

    elif choice == "2":
        try:
            with open("data.txt", "r", encoding="utf-8") as file:
                text = file.read()

            result = ""

            for char in text:
                if char.isalpha():
                    if char == "z":
                        result += "a"
                    elif char == "Z":
                        result += "A"
                    else:
                        result += chr(ord(char) + 1)
                else:
                    result += char

            with open("encrypted.txt", "w", encoding="utf-8") as file:
                file.write(result)

            print("Файл зашифрован!\n")
        except:
            print("Ошибка!\n")
    elif choice == "3":
        name = input("Название альбома: ")
        artist = input("Исполнитель: ")
        year = input("Год: ")

        with open("music_collection.txt", "a", encoding="utf-8") as file:
            file.write(name + "|" + artist + "|" + year + "\n")

        print("Добавлено!\n")
    elif choice == "4":
        try:
            with open("music_collection.txt", "r", encoding="utf-8") as file:
                data = file.readlines()

            if len(data) == 0:
                print("Пусто\n")
            else:
                for line in data:
                    parts = line.strip().split("|")
                    print(parts[0], "-", parts[1], "(", parts[2], ")")
                print()
        except:
            print("Файл не найден\n")
    elif choice == "5":
        name = input("Введите исполнителя: ")

        try:
            with open("music_collection.txt", "r", encoding="utf-8") as file:
                data = file.readlines()

            found = False

            for line in data:
                parts = line.strip().split("|")
                if name.lower() in parts[1].lower():
                    print(parts[0], "-", parts[1], "(", parts[2], ")")
                    found = True

            if not found:
                print("Не найдено")

            print()
        except:
            print("Ошибка\n")
    elif choice == "6":
        name = input("Введите название альбома: ")

        try:
            with open("music_collection.txt", "r", encoding="utf-8") as file:
                data = file.readlines()

            with open("music_collection.txt", "w", encoding="utf-8") as file:
                deleted = False

                for line in data:
                    parts = line.strip().split("|")
                    if parts[0].lower() != name.lower():
                        file.write(line)
                    else:
                        deleted = True

            if deleted:
                print("Удалено!\n")
            else:
                print("Не найдено\n")

        except:
            print("Ошибка\n")
    elif choice == "7":
        print("Пока!")
        break

    else:
        print("Неправильный выбор\n")