import random
import string
import datetime
import os
Common_passwords = ["123456", "password", "qwerty", "12345678", "admin", "name", "135790"]

def generate_password(length, use_lower, use_upper, use_digits, use_symbols):   #Объявление функции с 5ю параметрами
    pool = ''
    if use_lower:
        pool += string.ascii_lowercase  # Строчные буквы
    
    if use_upper:                       
        pool += string.ascii_uppercase  # Заглавные буквы

    if use_digits:                      
        pool += string.digits           # Цифры

    if use_symbols:
        pool += string.punctuation      # Пунктуация

    if pool == '':                      # Если в pool лежит пустая строка.
        return None                     # То генерация не возможна завершаем функцию
    
    required = []                       #Список для добавления указанных параметров
    if use_lower:
        required.append(random.choice(string.ascii_lowercase))

    if use_upper:
        required.append(random.choice(string.ascii_uppercase))

    if use_digits:
        required.append(random.choice(string.digits))

    if use_symbols:
        required.append(random.choice(string.punctuation)) #Блок обязательного добавления выбраного параметра

    if length < len(required):                           #Если заданная длина пароля меньше числа заданых 
        return None                                      #параметров - Генерация не возможна
                                                           
    remaining = length - len(required)                     
    rest = []                                              
    for _ in range(remaining):                          
        rest.append(random.choice(pool))                 #Узнаем сколько рандомных генераций остается после 
                                                         #обязательного учета каждого параметра
    password_final = required + rest
    random.shuffle(password_final)

    password = "".join(password_final)

    return password

   

# КОД ДЛЯ ПРОВЕРКИ ГЕНЕРАЦИИ 
# test_pass = generate_password(12, True, True, True, True)
# print("Тестовый пароль:", test_pass)



def check_strength(password):                            # В данную функцию закидываем сгенерированный пароль
    score = 0
    problems = []

    if len(password) >= 8:
        score += 1
    else:
        problems.append('Длина меньше 8 символов')
    if len(password) >= 12:
        score += 1                                       #Проверка длины пароля



    if any(c.islower() for c in password):
        score += 1
    else:
        problems.append('Нет строчных букв')

    if any(c.isupper() for c in password):
        score += 1
    else:
        problems.append('Нет заглавных букв')

    if any(c.isdigit() for c in password):
        score += 1
    else:
        problems.append('Нет цифр')

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        problems.append('Нет пунктуации')                #Проверка на наличие каждого параметра      



    if ' ' in password:                                  
        problems.append('Содержит пробелы')              
    else:                                                
        score += 1                                       #Проверка на наличие пробелов


    if password.lower() in Common_passwords:
        problems.append('Входит в список частых паролей')
    else:
        score += 1                                       #Проверка на частый пароль

    return score, problems


def strength_label(score):
    if score <= 3:
        return ' Слабый 🔴'
    elif score <= 6:
        return 'Средний 🟡'
    else:
        return 'Надёжный 🟢'                            #Вывод оценки надёжности


def save_history(length, label,action):
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d %H:%M")            #Форматируем дату 
    with open("passwords.txt", "a", encoding="utf-8") as file:                #открытие файла сохранение или создание
        file.write(f"{date_str} | {action} | длина={length} | надежность={label}\n")     #Запись строки


def show_history():
    try:
        with open("passwords.txt", "r", encoding="utf-8") as file:
            content = file.read()
            if content:
                print(content)
            else:
                print("История пуста (файл создан, но записей нет)!")
    except FileNotFoundError:
        print("История пуста (файл ещё не создан)!")


def ask_yes_no(prompt):                                  #Создаём функцию для возможности ответов на двух языках
    while True:
        answer = input(prompt).lower().strip()
        if answer in ["да", "yes"]:
            return True
        elif answer in ["нет", "no"]:
            return False
        else:
            print("Ответ непонятный.")



def main ():
    while True:
        os.system('cls')
        print('1. Сгенерировать пароль.')
        print('2. Проверить свой пароль.')
        print('3. Показать историю генераций.')
        print('4. Выйти.')
        try:                                             #Начало блока защиты от неправильного ввода
            choice = int(input("Выберите пункт: "))
        except ValueError:
            print("Нужно ввести число!")
            continue                                     #Конец блока

        if choice == 1:
            length = int(input("Задайте длину пароля: "))
            if length <= 3:
                print("ОШИБКА: Слишком короткая длина пароля! " 
                "Минимальная длина 4 символа!")
                continue
            if length > 64:
                print("ОШИБКА: Слишком большая длина пароля!" \
                "Максимальная длина 64 символа!")
                continue
            count = int(input("Сколько паролей хотите сгенерировать: "))
            use_lower =  ask_yes_no("Включать строчные буквы в ваш пароль? (да/нет): ")
            use_upper = ask_yes_no("Включать заглавные буквы в ваш пароль? (да/нет): ")
            use_digits = ask_yes_no("Включать цифры в ваш пароль? (да/нет): ")
            use_symbols = ask_yes_no("Включать пунктуацию в ваш пароль? (да/нет): ")
            for _ in range(count):
                password = generate_password(length, use_lower, use_upper, use_digits, use_symbols)
                if password is None:
                    print('ОШИБКА: неверная длина выбранных параметров')
                else:
                    print(f"Ваш пароль: {password}")
                    score, problems = check_strength(password)
                    label = strength_label(score)
                    print(f"Оценка: {label} ({score} из 8)")
                    if problems:
                        print("Замечания: ")
                        for p in problems:
                            print(p)    
                    save_history(length, label, "сгенерирован")  
            input("Нажмите Enter, чтобы вернуться в меню.")

        elif choice == 2:
            password = input('Пришлите ваш пароль: ')
            score, problems = check_strength(password)  
            label = strength_label(score)
            print(f"Оценка: {label} ({score} из 8)")
            if problems:
                print("Замечания: ")
                for p in problems:
                    print(p)
            save_history(len(password), label, "проверен")

              
        elif choice == 3:
            show_history()


        elif choice == 4:
            print('Выход.')
            break
        else:
            print('Такого пункта нет')


if __name__ == "__main__":
    main()

            
    



         


