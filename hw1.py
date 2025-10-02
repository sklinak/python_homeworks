def problem1():
    year = int(input("Введите год события:"))
    diff = 2025 - year

    if diff % 10 == 1 and diff % 100 != 11:
        end = "года"
    elif 2 <= diff % 10 == 4 and (diff % 100 < 10 or diff % 100 >= 20):
        end = "года"
    else:
        end = "лет"

    print(f'Этому событию {diff} {end}')
    pass

def problem2():
    words = input("Введите строку:")
    l_string = len(words)
    print("Длина строки:", l_string)
    upper_words = words.upper()
    print("Верхний регистр:", upper_words)
    tabs_count = words.count(" ")
    print("Колличество пробелов:", tabs_count)
    pass

def problem3():
    temperature = float(input("Введите температуру в °C:"))
    f_temperature = (temperature * 9/5) + 32
    c_temperature = temperature + 273.15
    print(f'{temperature}°C = {f_temperature}°F = {c_temperature} K')
    pass


def problem4():
    seconds = int(input("Введите колличество секунд:"))
    days = seconds // 86400
    seconds %= 86400
    hours = seconds // 3600
    seconds %= 3600
    minutes = seconds // 60
    seconds %= 60

    print(f"{days} дней, {hours} часов, {minutes} минут, {seconds} секунд")
    pass

def problem_5():
    number = int(input("Введите число: "))
    num = abs(number)
    sum_digits = 0
    product_digits = 1

    if num == 0:
        sum_digits = 0
        product_digits = 0
    else:
        digits_str = str(num)

        for digit_char in digits_str:
            digit = int(digit_char)
            sum_digits += digit
            product_digits *= digit

    print(f"Сумма цифр: {sum_digits}")
    print(f"Произведение цифр: {product_digits}")
    pass

def problem_6():
    email = input("Введите e-mail: ").strip()
    if "@" not in email:
        print("Отсутствует символ '@'")
    else:
        username, sep, domain = email.partition("@")
        print("Имя пользователя:", username)
        print("Домен:", domain)
    pass

def problem_7():
    def problem_heron(a, x_0, eps):
        x = x_0
        iterations = 0

        while True:
            x_new = 0.5 * (x + a / x)
            iterations += 1
            if abs(x_new - x) < eps:
                break
            x = x_new

        return x_new, iterations

    a = float(input("Введите число: "))
    x0 = float(input("Введите начальное приближение: "))
    eps = float(input("Введите точность: "))

    root, k = problem_heron(a, x0, eps)
    print(f"√{a:.0f} ≈ {root:.15f} (достигнуто за {k} итерации)")


def problem_8():
    def prime_factorization(a):
        n = a
        factors = []
        d = 2
        while n > 1:
            while n % d == 0:
                factors.append(d)
                n //= d
            d+=1

        decomposition = " x ".join(map(str, factors))
        print(f'Каноническое разложение: {a} = {decomposition}')
        print(f'Количество простых чисел в разложении: {len(factors)}')

    number = int(input("Введите натуральное число: "))
    prime_factorization(number)
    pass

def problem_9():
    def calculator():
        history = []

        def calculate(a, b, operation):
            nonlocal history
            if operation == '+':
                result = a + b
            elif operation == '-':
                result = a - b
            elif operation == '*':
                result = a * b
            elif operation == '/':
                if b == 0:
                    print("Ошибка: Нельзя делить на 0")
                    exit()
                result = a / b

            history.append(f"{a} {operation} {b} = {result}")
            print(f"Результат: {result}")
            print("История операций:")
            for item in history:
                print(item)
            return result

        cont = 'да'
        while cont.lower() == 'да':
            a = float(input("Введите первое число: "))
            operation = input("Введите операцию (+, -, *, /): ").strip()
            b = float(input("Введите второе число: "))

            calculate(a, b, operation)
            cont = input("\nПродолжить? (да/нет): ").strip().lower()
    calculator()
    pass

def problem_10():
    def caesar_cipher(text, shift, mode):
        result = " "
        if mode == "decrypt":
            shift = -shift

        for char in text:
            if char == " ":
                result += char
            else:
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        return result

    text = input("Введите текс:").lower()
    shift = int(input("Введите сдвиг:"))
    mode = input("Выберите режим (encrypt/decrypt):").strip().lower()

    output = caesar_cipher(text, shift, mode)
    if mode == "encrypt":
        print("Зашифрованный текст:", output)
    else:
        print("Расшифроманный текст:", output)
    pass

if __name__ == "__main__":
    problem_7()








