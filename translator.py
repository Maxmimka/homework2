"""Консольный переводчик английского текста и азбуки Морзе."""

MORSE = {
    "a": ".-", "b": "-...", "c": "-.-.", "d": "-..", "e": ".",
    "f": "..-.", "g": "--.", "h": "....", "i": "..", "j": ".---",
    "k": "-.-", "l": ".-..", "m": "--", "n": "-.", "o": "---",
    "p": ".--.", "q": "--.-", "r": ".-.", "s": "...", "t": "-",
    "u": "..-", "v": "...-", "w": ".--", "x": "-..-", "y": "-.--",
    "z": "--..", "0": "-----", "1": ".----", "2": "..---",
    "3": "...--", "4": "....-", "5": ".....", "6": "-....",
    "7": "--...", "8": "---..", "9": "----.", ".": ".-.-.-",
    ",": "--..--", "?": "..--..", "!": "-.-.--", "-": "-....-",
    "/": "-..-.", "@": ".--.-.", "(": "-.--.", ")": "-.--.-",
}
REVERSE_MORSE = {code: char for char, code in MORSE.items()}


def english_to_morse(text: str) -> str:
    """Переводит поддерживаемые латинские символы и цифры в Морзе.

    Args:
        text: Английский текст для перевода.

    Returns:
        Коды Морзе, разделённые пробелами; между словами стоит '/'.
    """
    words = []
    for word in text.lower().split():
        codes = [MORSE[char] for char in word if char in MORSE]
        if codes:
            words.append(" ".join(codes))
    return " / ".join(words)


def morse_to_english(morse_text: str) -> str:
    """Декодирует коды Морзе, разделённые пробелами.

    Args:
        morse_text: Коды Морзе; '/' разделяет слова.

    Returns:
        Расшифрованный текст в нижнем регистре.
    """
    words = morse_text.strip().split("/")
    decoded = []
    for word in words:
        letters = [REVERSE_MORSE[code] for code in word.split()
                   if code in REVERSE_MORSE]
        decoded.append("".join(letters))
    return " ".join(decoded)


def main() -> None:
    """Запускает интерактивное меню режимов перевода."""
    name = input("Добрый день! Введите ваше имя: ").strip() or "друг"
    print(f"Отлично, {name}! Выберите режим работы:")
    while True:
        print("1 - английский -> Морзе\n2 - Морзе -> английский\n3 - Выход")
        choice = input("> ").strip()
        if choice == "1":
            print(english_to_morse(input("Введите английский текст: ")))
        elif choice == "2":
            print(morse_to_english(input("Введите код Морзе: ")))
        elif choice == "3":
            print(f"До свидания, {name}!")
            break
        else:
            print("Неверный выбор. Введите 1, 2 или 3.")


if __name__ == "__main__":
    main()
