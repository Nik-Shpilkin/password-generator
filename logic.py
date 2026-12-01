import random
import string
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
        return 'Надёжный 🟢'   