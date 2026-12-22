# КЛАСС
class CaesarCipher:
    def __init__(self, shift):
        self.shift = shift

    # Сдвиг букв в тексте
    def shift_text(self, text, shift):
        result = ""
        for char in text:
            if 'A' <= char <= 'Z':
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            elif 'a' <= char <= 'z':
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            else:
                result += char
        return result

    # Шифрование
    def encrypt(self, text):
        return self.shift_text(text, self.shift)

    # Дешифрование
    def decrypt(self, text):
        return self.shift_text(text, -self.shift)


# ВВОД С КЛАВИАТУРЫ И СОХРАНЕНИЕ В TXT
def main():
    print("Шифр Цезаря")

    # 1. Спрашиваем сдвиг (с защитой от пустого ввода и букв)
    while True:
        raw = input("Введите сдвиг : ").strip()
        if raw == "":
            print("Вы ничего не ввели.")
            continue
        try:
            shift = int(raw)
            break
        except ValueError:
            print("Ошибканужно целое число .")

    cipher = CaesarCipher(shift)

    # 2. Спрашиваем действие
    print("1 - зашифровать")
    print("2 - расшифровать")
    choice = input("Ваш выбор: ").strip()

    # 3. Спрашиваем текст
    if choice == '1':
        text = input("Введите текст для шифрования: ")
        result = cipher.encrypt(text)
        title = "ШИФРОВАНИЕ"
    else:
        text = input("Введите текст для расшифровки: ")
        result = cipher.decrypt(text)
        title = "ДЕШИФРОВАНИЕ"

    # 4. Выводим на экран
    print("\nРезультат:", result)

    # 5. Сохраняем в два файла
    with open("input.txt", "w", encoding="utf-8") as f:
        f.write(text)

    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(result)

    print("\nТекст сохранён в файлы:")
    print("  input.txt  — исходный текст")
    print("  output.txt — результат (" + title + ")")


# ЗАПУСК
if __name__ == '__main__':
    main()
